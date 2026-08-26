#!/usr/bin/env python3
"""Atlas server — serves the connectivity npz files to the front end.

    .venv/bin/python atlas/server.py         # http://localhost:8177

Endpoints (all GET, JSON):
  /api/meta                         segments, coastline, modes, defaults
  /api/view?mode&metric&month&thalf&xhalf     top edges for the flow map
  /api/reach?seg&mode&metric&month&thalf&xhalf&hops   one-to-all maximin
  /api/path?src&dst&mode&metric&month&thalf&xhalf&hops  widest path + legs

month: 1..12, or 0 = per-edge best month (crews wait for the season).
metric: "P" (raw probability) or "S" (risk-adjusted, needs Xmax in the npz).
"""

import json
from functools import lru_cache
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import numpy as np
from shapely import wkb

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
STATIC = Path(__file__).resolve().parent / "static"
PORT = 8177

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MODE_FILES = {"synoptic": "connectivity_synoptic.npz",
              "sail": "connectivity_sail.npz",
              "drift": "connectivity_real.npz"}
DEFAULTS = {"thalf": 20.0, "xhalf": 25.0, "hops": 8}
N_EDGES_VIEW = 900          # cap for the flow map


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------

def load():
    seg = np.load(DATA / "segments.npz")
    modes = {}
    for name, fn in MODE_FILES.items():
        p = DATA / fn
        if not p.exists():
            continue
        d = np.load(p)
        modes[name] = {
            "P": d["P"], "T": d["T"],
            "Xmax": d["Xmax"] if "Xmax" in d else None,
        }
    land = wkb.loads(bytes(seg["land_wkb"]))
    coast = []
    for geom in getattr(land, "geoms", [land]):
        for ring in [geom.exterior, *geom.interiors]:
            r = ring.simplify(0.01)
            xy = np.asarray(r.coords)
            if len(xy) >= 4:
                coast.append(np.round(xy, 3).tolist())
    return seg, modes, coast


SEG, MODES, COAST = load()
N = len(SEG["seg_lon"])


@lru_cache(maxsize=64)
def edge_matrix(mode, metric, month, thalf, xhalf):
    """Best (or given-month) edge score matrix + winning month per edge."""
    d = MODES[mode]
    P, T, X = d["P"], d["T"], d["Xmax"]
    if metric == "S":
        Tp = np.where(np.isfinite(T), T, 0.0)
        Xp = np.where(np.isfinite(X), X, 0.0) if X is not None else 0.0
        Sm = P * np.exp2(-Tp / thalf) * np.exp2(-Xp / xhalf)
    else:
        Sm = P
    if month == 0:
        S = Sm.max(axis=0)
        bm = np.where(S > 0, Sm.argmax(axis=0), -1)
    else:
        S = Sm[month - 1]
        bm = np.where(S > 0, month - 1, -1)
    return S, bm


@lru_cache(maxsize=64)
def maximin_layers(mode, metric, month, thalf, xhalf, hops):
    S, _ = edge_matrix(mode, metric, month, thalf, xhalf)
    layers = [S]
    W = S
    for _ in range(hops - 1):
        W = np.maximum(W, np.max(np.minimum(W[:, :, None], S[None, :, :]), axis=1))
        layers.append(W)
    return layers


def leg_detail(mode, metric, month, thalf, xhalf, a, b):
    d = MODES[mode]
    S, bm = edge_matrix(mode, metric, month, thalf, xhalf)
    m = int(bm[a, b])
    X = d["Xmax"]
    return {
        "from": a, "to": b,
        "month": MONTHS[m] if m >= 0 else None,
        "P": round(float(d["P"][m, a, b]), 3) if m >= 0 else 0.0,
        "T_days": (round(float(d["T"][m, a, b]), 1)
                   if m >= 0 and np.isfinite(d["T"][m, a, b]) else None),
        "Xmax_km": (round(float(X[m, a, b]), 1)
                    if X is not None and m >= 0 and np.isfinite(X[m, a, b]) else None),
        "S": round(float(S[a, b]), 5),
    }


# ---------------------------------------------------------------------------
# Handlers
# ---------------------------------------------------------------------------

def q_params(qs):
    mode = qs.get("mode", ["sail"])[0]
    metric = qs.get("metric", ["S"])[0]
    if MODES[mode]["Xmax"] is None and metric == "S":
        metric = "P"   # graceful: drift npz not yet instrumented
    month = int(qs.get("month", ["0"])[0])
    thalf = float(qs.get("thalf", [DEFAULTS["thalf"]])[0])
    xhalf = float(qs.get("xhalf", [DEFAULTS["xhalf"]])[0])
    hops = min(int(qs.get("hops", [DEFAULTS["hops"]])[0]), 12)
    return mode, metric, month, thalf, xhalf, hops


def api_meta(_qs):
    return {
        "segments": np.round(np.column_stack(
            [SEG["seg_lon"], SEG["seg_lat"]]), 3).tolist(),
        "coast": COAST,
        "months": MONTHS,
        "modes": {m: {"has_x": MODES[m]["Xmax"] is not None} for m in MODES},
        "defaults": DEFAULTS,
        "bbox": [45.0, 73.0, 12.0, 32.0],
    }


def api_view(qs):
    mode, metric, month, thalf, xhalf, _ = q_params(qs)
    S, bm = edge_matrix(mode, metric, month, thalf, xhalf)
    flat = S.ravel()
    k = min(N_EDGES_VIEW, int((flat > 0).sum()))
    if k == 0:
        return {"edges": [], "vmax": 0}
    idx = np.argpartition(flat, -k)[-k:]
    idx = idx[np.argsort(-flat[idx])]
    ii, jj = np.unravel_index(idx, S.shape)
    edges = [[int(i), int(j), round(float(S[i, j]), 5), int(bm[i, j])]
             for i, j in zip(ii, jj)]
    return {"edges": edges, "vmax": float(flat[idx[0]]), "metric": metric}


def api_reach(qs):
    mode, metric, month, thalf, xhalf, hops = q_params(qs)
    seg_i = int(qs["seg"][0])
    layers = maximin_layers(mode, metric, month, thalf, xhalf, hops)
    w = layers[-1][seg_i]
    return {"seg": seg_i, "values": np.round(w, 6).tolist(),
            "vmax": float(w.max()), "metric": metric}


def api_path(qs):
    mode, metric, month, thalf, xhalf, hops = q_params(qs)
    i, j = int(qs["src"][0]), int(qs["dst"][0])
    layers = maximin_layers(mode, metric, month, thalf, xhalf, hops)
    S = layers[0]
    h = len(layers) - 1
    path = [j]
    jj = j
    while h > 0:
        w = layers[h][i, jj]
        if S[i, jj] >= w:
            break
        if layers[h - 1][i, jj] >= w:  # fewer hops suffice: burn the hop
            h -= 1                     # without moving (prevents cycling)
            continue
        cand = np.minimum(layers[h - 1][i, :], S[:, jj])
        k = int(np.argmax(cand))
        if cand[k] < w:
            break
        path.append(k)
        jj, h = k, h - 1
    path.append(i)
    path = path[::-1]
    legs = [leg_detail(mode, metric, month, thalf, xhalf, a, b)
            for a, b in zip(path[:-1], path[1:])]
    return {"path": path, "score": float(layers[-1][i, j]), "legs": legs}


ROUTES = {"/api/meta": api_meta, "/api/view": api_view,
          "/api/reach": api_reach, "/api/path": api_path}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        u = urlparse(self.path)
        if u.path in ROUTES:
            try:
                body = json.dumps(ROUTES[u.path](parse_qs(u.query))).encode()
                self._send(200, "application/json", body)
            except Exception as e:  # surface errors to the client
                self._send(500, "application/json",
                           json.dumps({"error": str(e)}).encode())
            return
        # static
        name = "index.html" if u.path == "/" else u.path.lstrip("/")
        f = (STATIC / name).resolve()
        if STATIC.resolve() in f.parents and f.is_file():
            ctype = {"html": "text/html", "js": "text/javascript",
                     "css": "text/css"}.get(f.suffix[1:], "application/octet-stream")
            self._send(200, ctype, f.read_bytes())
        else:
            self._send(404, "text/plain", b"not found")

    def _send(self, code, ctype, body):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    print(f"atlas: {len(MODES)} modes, {N} segments -> http://localhost:{PORT}")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
