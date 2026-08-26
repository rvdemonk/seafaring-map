#!/usr/bin/env python3
"""Risk-weighted corridor scoring — the discrimination lever after v2.

P alone cannot discriminate under sail (pilot corridor = 61st pctile:
sail makes everything reachable). But P ignores what a skipper weighs:
voyage duration (provisions, opportunity cost, weather-window risk) and
open-water commitment (no refuge, no anchoring, navigation out of sight
of land). Score each edge:

    S = P * 2^(-T / T_half) * 2^(-Xmax / X_half)

  T     median transit days (winning heading)
  Xmax  median deepest offshore excursion, km (winning heading)

then per-edge best month (crews wait for the season) and the same
bottleneck/widest-path closure as corridor_report.py. Both half-lives are
swept over a grid including infinity (no penalty — the P-only control
cell), so discrimination must EMERGE across the grid, not be tuned in.

Falsifiable prediction: if the pilot corridor is real, its percentile
climbs as X_half tightens while the direct S-Arabia<->India open-ocean
crossings (proto-Hippalus) fall away. If not, that is a finding too.

Reads data/connectivity_sail.npz (needs Xmax — re-run pipeline_sail.py).
Writes summary_corridor_score.json.
"""

import json
import sys
from pathlib import Path

import numpy as np

from corridor_report import HOPS, MONTHS, zones

DATA = Path(__file__).parent / "data"
CONN = Path(sys.argv[1]) if len(sys.argv) > 1 else DATA / "connectivity_sail.npz"

T_HALVES = [np.inf, 40.0, 20.0, 10.0]   # days
X_HALVES = [np.inf, 50.0, 25.0, 10.0]   # km
HEADLINE = (20.0, 25.0)                 # (T_half, X_half) for detailed report


def edge_scores(P, T, Xmax, t_half, x_half):
    """Best-over-months risk-adjusted score per edge; returns S and the
    winning month index per edge (-1 where S == 0)."""
    Tp = np.where(np.isfinite(T), T, 0.0)
    Xp = np.where(np.isfinite(Xmax), Xmax, 0.0)
    Sm = P * np.exp2(-Tp / t_half) * np.exp2(-Xp / x_half)
    S = Sm.max(axis=0)
    best_m = np.where(S > 0, Sm.argmax(axis=0), -1)
    return S, best_m


def widest_layers(S, hops):
    """Hop-limited maximin closure, keeping each layer for path backtrack."""
    layers = [S.copy()]
    W = S.copy()
    for _ in range(hops - 1):
        W = np.maximum(W, np.max(np.minimum(W[:, :, None], S[None, :, :]), axis=1))
        layers.append(W.copy())
    return layers


def backtrack(layers, S, i, j):
    """Reconstruct one widest path i->j from the DP layers."""
    h = len(layers) - 1
    path = [j]
    while h > 0:
        w = layers[h][i, j]
        if S[i, j] >= w:          # direct edge already achieves the score
            break
        if layers[h - 1][i, j] >= w:  # achievable in fewer hops: burn the
            h -= 1                    # hop without moving (prevents cycling)
            continue
        cand = np.minimum(layers[h - 1][i, :], S[:, j])
        k = int(np.argmax(cand))
        if cand[k] < w:           # numerical guard: accept best available
            break
        path.append(k)
        j, h = k, h - 1
    path.append(i)
    return path[::-1]


def main():
    seg = np.load(DATA / "segments.npz")
    dat = np.load(CONN)
    if "Xmax" not in dat:
        raise SystemExit(f"{CONN} has no Xmax — re-run pipeline_sail.py")
    P, T, Xmax = dat["P"], dat["T"], dat["Xmax"]
    lon, lat = seg["seg_lon"], seg["seg_lat"]
    Z = zones(lon, lat)
    head, indus = Z["HEAD"], Z["INDUS"]

    coslat = np.cos(np.radians(lat))
    dx = (lon[None, :] - lon[:, None]) * 111.32 * coslat[None, :]
    dy = (lat[None, :] - lat[:, None]) * 111.32
    dist = np.hypot(dx, dy)
    dcorr = float(dist[np.ix_(head, indus)].mean())
    band = (dist > 0.8 * dcorr) & (dist < 1.2 * dcorr)

    # ---- sensitivity grid --------------------------------------------------
    grid = {}
    print(f"pilot outbound percentile vs {int(band.sum())} distance-matched pairs")
    print("            " + "".join(f"X½={x:>5g}km" for x in X_HALVES))
    for th in T_HALVES:
        row = []
        for xh in X_HALVES:
            S, _ = edge_scores(P, T, Xmax, th, xh)
            W = widest_layers(S, HOPS)[-1]
            Wsym = np.maximum(W, W.T)
            corr = float(W[np.ix_(head, indus)].max())
            pct = float((Wsym[band] < corr).mean() * 100)
            row.append(round(pct, 1))
            grid[f"T{th:g}_X{xh:g}"] = {
                "outbound_bottleneck": corr,
                "outbound_percentile": round(pct, 1),
                "return_percentile": round(
                    float((Wsym[band] < W[np.ix_(indus, head)].max()).mean() * 100), 1),
            }
        print(f"T½={th:>4g}d   " + "".join(f"{p:>9.1f}" for p in row))

    # ---- headline config: paths, legs, outrankers --------------------------
    th, xh = HEADLINE
    S, best_m = edge_scores(P, T, Xmax, th, xh)
    layers = widest_layers(S, HOPS)
    W = layers[-1]
    Wsym = np.maximum(W, W.T)

    def pair_report(mask_a, mask_b):
        sub = W[np.ix_(mask_a, mask_b)]
        ia, jb = np.unravel_index(np.argmax(sub), sub.shape)
        i = np.flatnonzero(mask_a)[ia]
        j = np.flatnonzero(mask_b)[jb]
        path = backtrack(layers, S, i, j)
        legs = []
        for a, b in zip(path[:-1], path[1:]):
            m = int(best_m[a, b])
            legs.append({
                "from": [round(float(lon[a]), 2), round(float(lat[a]), 2)],
                "to": [round(float(lon[b]), 2), round(float(lat[b]), 2)],
                "month": MONTHS[m] if m >= 0 else None,
                "P": round(float(P[m, a, b]), 3) if m >= 0 else 0.0,
                "T_days": round(float(T[m, a, b]), 1) if m >= 0 else None,
                "Xmax_km": round(float(Xmax[m, a, b]), 1) if m >= 0 else None,
                "S": round(float(S[a, b]), 4),
            })
        return {"score": float(W[i, j]), "n_legs": len(legs), "legs": legs}

    outbound = pair_report(head, indus)
    ret = pair_report(indus, head)

    # who still outranks the pilot in the matched band?
    corr = outbound["score"]
    bi, bj = np.where(band & (Wsym > corr))
    order = np.argsort(-Wsym[bi, bj])[:10]
    outrankers = [{
        "from": [round(float(lon[bi[k]]), 2), round(float(lat[bi[k]]), 2)],
        "to": [round(float(lon[bj[k]]), 2), round(float(lat[bj[k]]), 2)],
        "score": round(float(Wsym[bi[k], bj[k]]), 4),
    } for k in order]

    summary = {
        "metric": (f"S = P * 2^(-T/T_half) * 2^(-Xmax/X_half), per-edge best "
                   f"month, widest path <={HOPS} hops"),
        "connectivity": CONN.name,
        "corridor_distance_km": round(dcorr),
        "matched_band_pairs": int(band.sum()),
        "sensitivity_grid": grid,
        "headline": {
            "T_half_days": th, "X_half_km": xh,
            "outbound": outbound, "return": ret,
            "outbound_percentile": grid[f"T{th:g}_X{xh:g}"]["outbound_percentile"],
            "outrankers_in_band": outrankers,
        },
    }
    with open("summary_corridor_score.json", "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\nheadline (T½={th:g}d, X½={xh:g}km): outbound "
          f"{outbound['score']:.4f} via {outbound['n_legs']} legs, "
          f"{grid[f'T{th:g}_X{xh:g}']['outbound_percentile']}th pctile; "
          f"{len(outrankers)} outrankers listed")
    print("Wrote summary_corridor_score.json")


if __name__ == "__main__":
    main()
