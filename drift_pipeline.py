#!/usr/bin/env python3
"""Seafaring corridor mapper — v1 drift-only pipeline (synthetic verification build).

A toy monsoon world: an east-west channel closed at the west (gulf head),
open at the east (domain exit = lost at sea), with a wiggly north coast and
a seasonally reversing coast-following current + wind.

Pipeline stages (all data-agnostic except `field()` and the coastline defs):
  1. Coastline -> ~50 km segments -> launch points 30 km offshore (validated
     against the land mask -- segments that fall on land are skipped).
  2. Monthly particle releases: 200 particles/segment, Euler advection with
     current + 3% wind leeway + eddy-diffusion random walk, 60-day window.
  3. Landing detection against the land mask; landings binned to nearest
     coastal segment. Domain exits are lost at sea.
  4. Output: twelve monthly directed graphs (probability + median transit),
     <=3-hop cabotage metric, sensitivity/discrimination metrics, plots.

Design invariant: sailing seasons / one-way corridors must EMERGE from
physics + geometry, never be programmed in.
"""

import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

RNG = np.random.default_rng(42)

# ----------------------------------------------------------------------------
# Geometry (km). West gulf head at x = X_HEAD, east open at x = X_EAST.
# ----------------------------------------------------------------------------
X_HEAD, X_EAST = 50.0, 1600.0
KM = 1000.0  # metres per km


def coast_north(x):
    x = np.asarray(x, dtype=float)
    return 400.0 + 60.0 * np.sin(2 * np.pi * x / 400.0) + 30.0 * np.sin(2 * np.pi * x / 173.0 + 1.0)


def coast_south(x):
    x = np.asarray(x, dtype=float)
    return 100.0 + 20.0 * np.sin(2 * np.pi * x / 500.0 + 2.0)


def is_land(x, y):
    """Vectorized land mask. True on land (or past the gulf-head wall)."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    return (x <= X_HEAD) | (y >= coast_north(x)) | (y <= coast_south(x))


def is_exit(x):
    return np.asarray(x, dtype=float) >= X_EAST


# ----------------------------------------------------------------------------
# Fields. THE single data-agnostic swap point: replace `field()` with real
# CMEMS/OSCAR currents + ERA5 winds for v1.5. Returns (u_cur, v_cur, u_wind,
# v_wind) in m/s at (x, y) km for a given month (1-12). Fully vectorized.
# ----------------------------------------------------------------------------
U_CURRENT = 0.40  # m/s peak along-channel current
U_WIND = 8.0      # m/s peak monsoon wind
LEEWAY = 0.03     # 3% wind leeway
KH = 500.0        # m^2/s eddy diffusivity


def _season(month):
    """+1 at July (eastward, 'SW monsoon'), -1 at January (westward)."""
    return -np.cos(2 * np.pi * (month - 1) / 12.0)


def _channel_tangent(x):
    """Unit tangent along the channel midline -- makes the flow
    coast-following. (Lesson 1: purely zonal flow over a crenulated coast
    beaches every drifter at the first headland.)"""
    x = np.asarray(x, dtype=float)
    h = 1.0
    ym_p = ((coast_north(x + h) + coast_south(x + h)) - (coast_north(x - h) + coast_south(x - h))) / (4 * h)
    norm = np.sqrt(1.0 + ym_p**2)
    return 1.0 / norm, ym_p / norm


def field(x, y, month):
    """Current + wind at (x, y) km, month 1-12. Vectorized; m/s."""
    tx, ty = _channel_tangent(x)
    s = _season(month)
    # Current decays toward the coasts (no-slip-ish), keeps direction coast-following.
    yn, ys = coast_north(x), coast_south(x)
    frac = np.clip((np.asarray(y, dtype=float) - ys) / np.maximum(yn - ys, 1e-6), 0.0, 1.0)
    profile = np.sin(np.pi * frac) ** 0.5  # broad mid-channel maximum
    uc = s * U_CURRENT * profile * tx
    vc = s * U_CURRENT * profile * ty
    uw = s * U_WIND * tx
    vw = s * U_WIND * ty
    return uc, vc, uw, vw


# ----------------------------------------------------------------------------
# Coastal segments + launch points (agnostic: entire coastline every ~50 km)
# ----------------------------------------------------------------------------
SEG_SPACING = 50.0   # km along-coast
LAUNCH_OFFSET = 30.0  # km offshore


def _sample_curve(xs, ys, spacing):
    """Resample a polyline at ~`spacing` km arc-length intervals.
    Returns midpoints and unit tangents."""
    d = np.hypot(np.diff(xs), np.diff(ys))
    s = np.concatenate([[0.0], np.cumsum(d)])
    n = max(int(s[-1] // spacing), 1)
    smid = (np.arange(n) + 0.5) * (s[-1] / n)
    xm = np.interp(smid, s, xs)
    ym = np.interp(smid, s, ys)
    xt = np.interp(smid + 1.0, s, xs) - np.interp(smid - 1.0, s, xs)
    yt = np.interp(smid + 1.0, s, ys) - np.interp(smid - 1.0, s, ys)
    norm = np.hypot(xt, yt)
    return xm, ym, xt / norm, yt / norm


def build_segments():
    """Segments along the full coastline: gulf head + north + south coasts.
    Returns dict with midpoints, launch points, labels; launch points are
    validated against the land mask (Lesson 2) and invalid ones dropped."""
    xs_dense = np.linspace(X_HEAD, X_EAST, 4000)

    mids, launches, labels = [], [], []

    # Gulf head (west wall): vertical line, inward normal = +x
    yh = np.linspace(coast_south(X_HEAD) + 5, coast_north(X_HEAD) - 5, 200)
    xm, ym, _, _ = _sample_curve(np.full_like(yh, X_HEAD), yh, SEG_SPACING)
    for mx, my in zip(xm, ym):
        mids.append((mx, my))
        launches.append((mx + LAUNCH_OFFSET, my))
        labels.append("HEAD")

    # North coast: inward normal points into water (negative-y side)
    xm, ym, tx, ty = _sample_curve(xs_dense, coast_north(xs_dense), SEG_SPACING)
    for mx, my, ntx, nty in zip(xm, ym, ty, -tx):  # normal = (ty, -tx)
        mids.append((mx, my))
        launches.append((mx + LAUNCH_OFFSET * ntx, my + LAUNCH_OFFSET * nty))
        labels.append("N")

    # South coast: inward normal = (-ty, tx)
    xm, ym, tx, ty = _sample_curve(xs_dense, coast_south(xs_dense), SEG_SPACING)
    for mx, my, ntx, nty in zip(xm, ym, -ty, tx):
        mids.append((mx, my))
        launches.append((mx + LAUNCH_OFFSET * ntx, my + LAUNCH_OFFSET * nty))
        labels.append("S")

    mids = np.array(mids)
    launches = np.array(launches)
    labels = np.array(labels)

    valid = ~is_land(launches[:, 0], launches[:, 1]) & ~is_exit(launches[:, 0])
    n_dropped = int((~valid).sum())
    if n_dropped:
        print(f"  dropped {n_dropped} launch points that fell on land/exit (validated against mask)")
    return {
        "mid": mids[valid],
        "launch": launches[valid],
        "label": labels[valid],
        "n": int(valid.sum()),
    }


# ----------------------------------------------------------------------------
# Advection
# ----------------------------------------------------------------------------
DT_H = 3.0                      # hours per Euler step
DT_S = DT_H * 3600.0
MAX_DAYS = 60
N_STEPS = int(MAX_DAYS * 24 / DT_H)
N_PART = 200                    # particles per segment per monthly release
SIGMA_KM = np.sqrt(2 * KH * DT_S) / KM  # eddy random-walk step, km


def run_month(segs, month):
    """Release N_PART particles from every launch point; advect 60 days.
    Returns (landed_seg[i_particle] or -1, transit_days, source_seg,
    sample trajectories)."""
    n_seg = segs["n"]
    n_tot = n_seg * N_PART
    src = np.repeat(np.arange(n_seg), N_PART)
    x = np.repeat(segs["launch"][:, 0], N_PART).astype(float)
    y = np.repeat(segs["launch"][:, 1], N_PART).astype(float)

    alive = np.ones(n_tot, dtype=bool)
    landed_seg = np.full(n_tot, -1, dtype=int)   # -1 = lost at sea / never landed
    transit = np.full(n_tot, np.nan)

    # keep a handful of full tracks for plotting
    n_trace = min(60, n_tot)
    trace_idx = RNG.choice(n_tot, n_trace, replace=False)
    traces = np.full((N_STEPS + 1, n_trace, 2), np.nan)
    traces[0, :, 0], traces[0, :, 1] = x[trace_idx], y[trace_idx]

    mid = segs["mid"]
    km_per_step = DT_S / KM

    for step in range(1, N_STEPS + 1):
        if not alive.any():
            break
        ax, ay = x[alive], y[alive]
        uc, vc, uw, vw = field(ax, ay, month)
        u = uc + LEEWAY * uw
        v = vc + LEEWAY * vw
        nx = ax + u * km_per_step + RNG.normal(0.0, SIGMA_KM, ax.shape)
        ny = ay + v * km_per_step + RNG.normal(0.0, SIGMA_KM, ay.shape)

        beached = is_land(nx, ny)
        exited = is_exit(nx) & ~beached

        idx_alive = np.flatnonzero(alive)
        if beached.any():
            b = idx_alive[beached]
            # bin landing to nearest segment midpoint (use pre-beach position)
            px, py = x[b], y[b]
            d2 = (px[:, None] - mid[None, :, 0]) ** 2 + (py[:, None] - mid[None, :, 1]) ** 2
            landed_seg[b] = np.argmin(d2, axis=1)
            transit[b] = step * DT_H / 24.0
        # move survivors; kill beached + exited
        moved = ~beached & ~exited
        m = idx_alive[moved]
        x[m], y[m] = nx[moved], ny[moved]
        alive[idx_alive[beached | exited]] = False

        t_alive = alive[trace_idx]
        traces[step, t_alive, 0] = x[trace_idx][t_alive]
        traces[step, t_alive, 1] = y[trace_idx][t_alive]

    return src, landed_seg, transit, traces


# ----------------------------------------------------------------------------
# Graphs + metrics
# ----------------------------------------------------------------------------

def connectivity(src, landed, transit, n_seg):
    """P[i, j] = fraction of i's particles landing at j (excluding trivial
    self-landings), plus median transit days."""
    P = np.zeros((n_seg, n_seg))
    T = np.full((n_seg, n_seg), np.nan)
    for i in range(n_seg):
        m = src == i
        li = landed[m]
        ti = transit[m]
        for j in np.unique(li[li >= 0]):
            if j == i:
                continue
            sel = li == j
            P[i, j] = sel.sum() / N_PART
            T[i, j] = np.median(ti[sel])
    return P, T


def cabotage(P, hops=3):
    """Best <=`hops`-hop path probability between all pairs (max-product)."""
    best = P.copy()
    step = P.copy()
    for _ in range(hops - 1):
        # max-product relaxation
        step = np.max(step[:, :, None] * P[None, :, :], axis=1)
        best = np.maximum(best, step)
    return best


def main():
    print("Building segments...")
    segs = build_segments()
    n_seg = segs["n"]
    print(f"  {n_seg} segments ({dict(zip(*np.unique(segs['label'], return_counts=True)))})")

    months = list(range(1, 13))
    P_all, T_all, traces_all = {}, {}, {}
    for m in months:
        src, landed, transit, traces = run_month(segs, m)
        P, T = connectivity(src, landed, transit, n_seg)
        P_all[m], T_all[m], traces_all[m] = P, T, traces
        n_landed = (landed >= 0).sum()
        print(f"  month {m:2d}: {n_landed}/{len(landed)} landed "
              f"({(landed < 0).sum()} lost), mean transit "
              f"{np.nanmean(transit):.1f} d")

    # ---- verification metrics ----------------------------------------------
    xmid = segs["mid"][:, 0]
    west = xmid < X_HEAD + 300      # gulf-head end
    east = xmid > X_EAST - 400      # far-east coast

    def block(P, a, b):
        return float(P[np.ix_(a, b)].mean())

    jul, jan = P_all[7], P_all[1]
    sens = {
        "W_to_E_july": block(jul, west, east),
        "W_to_E_january": block(jan, west, east),
        "E_to_W_july": block(jul, east, west),
        "E_to_W_january": block(jan, east, west),
    }
    # directionality: fraction of July edge mass that is eastward
    ii, jj = np.nonzero(jul)
    east_mass = jul[ii, jj][xmid[jj] > xmid[ii]].sum() / max(jul[ii, jj].sum(), 1e-12)
    ii, jj = np.nonzero(jan)
    west_mass = jan[ii, jj][xmid[jj] < xmid[ii]].sum() / max(jan[ii, jj].sum(), 1e-12)

    # discrimination: rank of the W->E July corridor against all same-length+
    # candidate long-range pairs in July
    dx = np.abs(xmid[None, :] - xmid[:, None])
    long_range = dx > 800.0
    corridor_p = jul[np.ix_(west, east)].max()
    background = jul[long_range]
    pct = float((background < corridor_p).mean() * 100)

    cab_jul = cabotage(jul)
    cab_jan = cabotage(jan)

    # median transit for the W->E July corridor
    tt = T_all[7][np.ix_(west, east)]
    med_transit = float(np.nanmedian(tt)) if np.isfinite(tt).any() else None

    summary = {
        "n_segments": n_seg,
        "sensitivity": sens,
        "directionality": {
            "july_edge_mass_eastward": float(east_mass),
            "january_edge_mass_westward": float(west_mass),
        },
        "discrimination": {
            "best_W_to_E_direct_p_july": float(corridor_p),
            "percentile_vs_long_range_background": pct,
        },
        "multi_hop": {
            "best_W_to_E_cabotage_p_july": float(cab_jul[np.ix_(west, east)].max()),
            "best_E_to_W_cabotage_p_january": float(cab_jan[np.ix_(east, west)].max()),
        },
        "median_W_to_E_transit_days_july": med_transit,
    }
    with open("summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))

    # ---- plots -------------------------------------------------------------
    order = np.argsort(xmid)
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))
    for ax, m, name in [(axes[0], 7, "July"), (axes[1], 1, "January")]:
        Pm = P_all[m][np.ix_(order, order)]
        im = ax.imshow(Pm, cmap="viridis", vmin=0, vmax=max(P_all[7].max(), P_all[1].max()),
                       origin="lower", interpolation="nearest")
        ax.set_title(f"{name} connectivity (segments W→E)")
        ax.set_xlabel("landing segment")
        ax.set_ylabel("launch segment")
        fig.colorbar(im, ax=ax, shrink=0.8, label="P(land)")
    fig.tight_layout()
    fig.savefig("connectivity_seasonal.png", dpi=140)

    fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
    xs = np.linspace(X_HEAD, X_EAST, 1200)
    for ax, m, name in [(axes[0], 7, "July"), (axes[1], 1, "January")]:
        ax.fill_between(xs, coast_north(xs), 560, color="0.82")
        ax.fill_between(xs, 0, coast_south(xs), color="0.82")
        ax.axvspan(0, X_HEAD, color="0.82")
        tr = traces_all[m]
        for k in range(tr.shape[1]):
            ax.plot(tr[:, k, 0], tr[:, k, 1], lw=0.6, alpha=0.7)
        ax.set_title(f"Sample drift tracks — {name}")
        ax.set_ylabel("y (km)")
        ax.set_xlim(0, X_EAST)
        ax.set_ylim(0, 560)
    axes[1].set_xlabel("x (km)")
    fig.tight_layout()
    fig.savefig("trajectories.png", dpi=140)
    print("Wrote summary.json, connectivity_seasonal.png, trajectories.png")


if __name__ == "__main__":
    main()
