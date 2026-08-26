#!/usr/bin/env python3
"""Drift pipeline v1.5 — real data: GLORYS12 monthly current climatology,
GSHHG coastline segments, ~4.5 ka Gulf-head paleoshoreline.

Same design as the synthetic-verified v1 (drift_pipeline.py), adapted to
lon/lat: Euler advection (m/s -> degrees with cos-lat scaling) + eddy
diffusion, optional wind leeway (off until ERA5 is wired in), 60-day
window, monthly releases of 200 particles from each of the ~412 segments.

Outputs: monthly connectivity graphs, corridor report for the pilot
(Gulf head <-> Indus delta), plots, summary_real.json.
"""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import cKDTree
from shapely import contains_xy, wkb

RNG = np.random.default_rng(42)
DATA = Path(__file__).parent / "data"

LON_MIN, LON_MAX = 45.0, 73.0
LAT_MIN, LAT_MAX = 12.0, 32.0
KM_PER_DEG = 111.32

# physics (same as verified v1)
LEEWAY = 0.03          # applied only when wind climatology present
KH = 500.0             # m^2/s eddy diffusivity
DT_H = 3.0
DT_S = DT_H * 3600.0
MAX_DAYS = 60
N_STEPS = int(MAX_DAYS * 24 / DT_H)
N_PART = 200
SIGMA_KM = np.sqrt(2 * KH * DT_S) / 1000.0

# land-mask raster resolution (deg). ~1/48 deg = 2.3 km.
MASK_RES = 1.0 / 48.0


# ----------------------------------------------------------------------------
# Inputs
# ----------------------------------------------------------------------------

def load_inputs():
    seg = np.load(DATA / "segments.npz")
    land = wkb.loads(bytes(seg["land_wkb"]))

    cur = np.load(DATA / "current_climatology.npz")
    lon, lat = cur["lon"], cur["lat"]
    u, v = cur["u"], cur["v"]  # [12, ny, nx], NaN on land

    # Fill NaNs by nearest wet neighbour so the paleo lobe (and any coastal
    # sliver GLORYS calls land) has a defensible weak-flow extrapolation.
    from scipy.ndimage import distance_transform_edt
    for m in range(12):
        bad = ~np.isfinite(u[m])
        if bad.any():
            _, idx = distance_transform_edt(bad, return_indices=True)
            u[m] = u[m][tuple(idx)]
            v[m] = v[m][tuple(idx)]

    wind_path = DATA / "wind_climatology.npz"
    wind = None
    if wind_path.exists():
        w = np.load(wind_path)
        wind = {"lon": w["lon"], "lat": w["lat"], "u": w["u"], "v": w["v"]}
        print("  wind climatology found -> 3% leeway ON")
    else:
        print("  no wind climatology -> currents-only (conservative floor)")

    return seg, land, {"lon": lon, "lat": lat, "u": u, "v": v}, wind


def build_land_raster(land):
    """Rasterized land mask for fast vectorized beaching tests."""
    glon = np.arange(LON_MIN, LON_MAX + MASK_RES, MASK_RES)
    glat = np.arange(LAT_MIN, LAT_MAX + MASK_RES, MASK_RES)
    LO, LA = np.meshgrid(glon, glat)
    mask = contains_xy(land, LO.ravel(), LA.ravel()).reshape(LO.shape)
    return glon, glat, mask


def build_offshore_raster(landr):
    """Distance-to-nearest-land (km) on the mask grid, for exposure tracking.

    Anisotropic cos-lat handled with the domain's mid-latitude (+/-8% over
    12-31N) -- fine for risk scoring, not for navigation.
    """
    from scipy.ndimage import distance_transform_edt
    glon, glat, lmask = landr
    mid = np.cos(np.radians(0.5 * (LAT_MIN + LAT_MAX)))
    dy_km = MASK_RES * KM_PER_DEG
    dx_km = MASK_RES * KM_PER_DEG * mid
    return distance_transform_edt(~lmask, sampling=(dy_km, dx_km))


def make_interp(grid):
    """Bilinear sampler over the monthly climatology. Vectorized (Lesson 3)."""
    lon, lat = grid["lon"], grid["lat"]
    dlon = lon[1] - lon[0]
    dlat = lat[1] - lat[0]

    def sample(field2d, plon, plat):
        fx = np.clip((plon - lon[0]) / dlon, 0, len(lon) - 1.001)
        fy = np.clip((plat - lat[0]) / dlat, 0, len(lat) - 1.001)
        i0 = fx.astype(int)
        j0 = fy.astype(int)
        tx = fx - i0
        ty = fy - j0
        f = field2d
        return ((f[j0, i0] * (1 - tx) + f[j0, i0 + 1] * tx) * (1 - ty)
                + (f[j0 + 1, i0] * (1 - tx) + f[j0 + 1, i0 + 1] * tx) * ty)

    return sample


# ----------------------------------------------------------------------------
# Advection
# ----------------------------------------------------------------------------

def run_month(month, seg, landr, offshore, cur, sample, wind):
    glon, glat, lmask = landr
    n_seg = len(seg["seg_lon"])
    n_tot = n_seg * N_PART
    src = np.repeat(np.arange(n_seg), N_PART)
    plon = np.repeat(seg["launch_lon"], N_PART).astype(float)
    plat = np.repeat(seg["launch_lat"], N_PART).astype(float)

    alive = np.ones(n_tot, dtype=bool)
    landed = np.full(n_tot, -1, dtype=int)
    transit = np.full(n_tot, np.nan)
    dmax = np.zeros(n_tot)      # deepest offshore commitment (km)
    dsum = np.zeros(n_tot)      # for time-mean distance-to-coast
    nstp = np.zeros(n_tot, dtype=int)

    tree = cKDTree(np.column_stack([
        seg["seg_lon"] * np.cos(np.radians(seg["seg_lat"])), seg["seg_lat"]]))

    n_trace = 80
    trace_idx = RNG.choice(n_tot, n_trace, replace=False)
    traces = np.full((N_STEPS + 1, n_trace, 2), np.nan)
    traces[0, :, 0], traces[0, :, 1] = plon[trace_idx], plat[trace_idx]

    um, vm = cur["u"][month - 1], cur["v"][month - 1]
    if wind is not None:
        wsample = make_interp(wind)
        uwm, vwm = wind["u"][month - 1], wind["v"][month - 1]

    def on_land(x, y):
        ix = np.clip(((x - LON_MIN) / MASK_RES).astype(int), 0, len(glon) - 1)
        iy = np.clip(((y - LAT_MIN) / MASK_RES).astype(int), 0, len(glat) - 1)
        return lmask[iy, ix]

    for step in range(1, N_STEPS + 1):
        if not alive.any():
            break
        ax, ay = plon[alive], plat[alive]

        # exposure tracking at current position
        ox = np.clip(((ax - LON_MIN) / MASK_RES).astype(int), 0, len(glon) - 1)
        oy = np.clip(((ay - LAT_MIN) / MASK_RES).astype(int), 0, len(glat) - 1)
        d = offshore[oy, ox]
        dmax[alive] = np.maximum(dmax[alive], d)
        dsum[alive] += d
        nstp[alive] += 1

        u = sample(um, ax, ay)
        v = sample(vm, ax, ay)
        if wind is not None:
            u = u + LEEWAY * wsample(uwm, ax, ay)
            v = v + LEEWAY * wsample(vwm, ax, ay)
        coslat = np.cos(np.radians(ay))
        dx_km = u * DT_S / 1000.0 + RNG.normal(0, SIGMA_KM, ax.shape)
        dy_km = v * DT_S / 1000.0 + RNG.normal(0, SIGMA_KM, ay.shape)
        nx = ax + dx_km / (KM_PER_DEG * coslat)
        ny = ay + dy_km / KM_PER_DEG

        beached = on_land(nx, ny)
        exited = ((nx < LON_MIN) | (nx > LON_MAX) | (ny < LAT_MIN) | (ny > LAT_MAX)) & ~beached

        idx_alive = np.flatnonzero(alive)
        if beached.any():
            b = idx_alive[beached]
            q = np.column_stack([
                plon[b] * np.cos(np.radians(plat[b])), plat[b]])
            _, seg_j = tree.query(q)
            landed[b] = seg_j
            transit[b] = step * DT_H / 24.0
        moved = ~beached & ~exited
        m = idx_alive[moved]
        plon[m], plat[m] = nx[moved], ny[moved]
        alive[idx_alive[beached | exited]] = False

        t_alive = alive[trace_idx]
        traces[step, t_alive, 0] = plon[trace_idx][t_alive]
        traces[step, t_alive, 1] = plat[trace_idx][t_alive]

    xmean = dsum / np.maximum(nstp, 1)
    return src, landed, transit, dmax, xmean, traces


def connectivity(src, landed, transit, dmax, xmean, n_seg):
    P = np.zeros((n_seg, n_seg))
    T = np.full((n_seg, n_seg), np.nan)
    Xmax = np.full((n_seg, n_seg), np.nan)   # median deepest-offshore (km)
    Xmean = np.full((n_seg, n_seg), np.nan)  # median time-mean dist-to-coast
    for i in range(n_seg):
        m = src == i
        li, ti, dxi, xmi = landed[m], transit[m], dmax[m], xmean[m]
        for j in np.unique(li[li >= 0]):
            if j == i:
                continue
            sel = li == j
            P[i, j] = sel.sum() / N_PART
            T[i, j] = np.median(ti[sel])
            Xmax[i, j] = np.median(dxi[sel])
            Xmean[i, j] = np.median(xmi[sel])
    return P, T, Xmax, Xmean


def cabotage(P, hops=3):
    best = P.copy()
    step = P.copy()
    for _ in range(hops - 1):
        step = np.max(step[:, :, None] * P[None, :, :], axis=1)
        best = np.maximum(best, step)
    return best


# ----------------------------------------------------------------------------
# Pilot regions (retrodiction: Meluhha trade, ~2500-2000 BC)
# ----------------------------------------------------------------------------

def region_masks(seg):
    lon, lat = seg["seg_lon"], seg["seg_lat"]
    head = (lon < 49.5) & (lat > 29.0)                    # paleo Gulf head (Ur/Dilmun approach)
    indus = (lon > 66.0) & (lon < 68.5) & (lat > 23.5)    # Indus delta
    return head, indus


def main():
    print("Loading inputs...")
    seg, land, cur, wind = load_inputs()
    n_seg = len(seg["seg_lon"])
    print(f"  {n_seg} segments")
    print("Rasterizing land mask...")
    landr = build_land_raster(land)
    offshore = build_offshore_raster(landr)
    sample = make_interp(cur)

    P_all, T_all, traces_all = {}, {}, {}
    Xmax_all, Xmean_all = {}, {}
    for m in range(1, 13):
        src, landed, transit, dmax, xmean, traces = run_month(
            m, seg, landr, offshore, cur, sample, wind)
        P, T, Xmax, Xmean = connectivity(src, landed, transit, dmax, xmean, n_seg)
        P_all[m], T_all[m], traces_all[m] = P, T, traces
        Xmax_all[m], Xmean_all[m] = Xmax, Xmean
        print(f"  month {m:2d}: {(landed >= 0).sum()}/{len(landed)} landed, "
              f"{(landed < 0).sum()} lost, mean transit {np.nanmean(transit):.1f} d")

    np.savez_compressed(
        DATA / "connectivity_real.npz",
        P=np.stack([P_all[m] for m in range(1, 13)]),
        T=np.stack([T_all[m] for m in range(1, 13)]),
        Xmax=np.stack([Xmax_all[m] for m in range(1, 13)]),
        Xmean=np.stack([Xmean_all[m] for m in range(1, 13)]),
    )

    head, indus = region_masks(seg)
    print(f"  pilot regions: {head.sum()} head segs, {indus.sum()} indus segs")

    lonm, latm = seg["seg_lon"], seg["seg_lat"]
    monthly = {}
    for m in range(1, 13):
        P = P_all[m]
        cab = cabotage(P)
        out_p = float(P[np.ix_(head, indus)].max())
        out_cab = float(cab[np.ix_(head, indus)].max())
        back_p = float(P[np.ix_(indus, head)].max())
        back_cab = float(cab[np.ix_(indus, head)].max())
        tt = T_all[m][np.ix_(head, indus)]
        monthly[m] = {
            "head_to_indus_direct": out_p,
            "head_to_indus_3hop": out_cab,
            "indus_to_head_direct": back_p,
            "indus_to_head_3hop": back_cab,
            "median_transit_out_days": float(np.nanmedian(tt)) if np.isfinite(tt).any() else None,
        }

    # discrimination: pilot corridor 3-hop vs all long-range (>1000 km) pairs,
    # best month each way
    coslat = np.cos(np.radians(latm))
    dx = (lonm[None, :] - lonm[:, None]) * KM_PER_DEG * coslat[None, :]
    dy = (latm[None, :] - latm[:, None]) * KM_PER_DEG
    dist = np.hypot(dx, dy)
    long_range = dist > 1000.0
    best_cab = np.max(np.stack([cabotage(P_all[m]) for m in range(1, 13)]), axis=0)
    corridor = max(best_cab[np.ix_(head, indus)].max(), best_cab[np.ix_(indus, head)].max())
    bg = best_cab[long_range]
    pct = float((bg < corridor).mean() * 100)

    summary = {
        "n_segments": int(n_seg),
        "wind_leeway": wind is not None,
        "pilot_monthly": monthly,
        "discrimination": {
            "pilot_best_3hop": float(corridor),
            "percentile_vs_long_range_background": pct,
            "n_long_range_pairs": int(long_range.sum()),
        },
    }
    with open("summary_real.json", "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary["discrimination"], indent=2))

    # ---- plots -------------------------------------------------------------
    glon, glat, lmask = landr
    fig, axes = plt.subplots(2, 1, figsize=(13, 15))
    for ax, m, name in [(axes[0], 7, "July"), (axes[1], 1, "January")]:
        ax.contourf(glon, glat, lmask, levels=[0.5, 1.5], colors=["0.85"])
        ax.contour(glon, glat, lmask, levels=[0.5], colors=["0.4"], linewidths=0.5)
        tr = traces_all[m]
        for k in range(tr.shape[1]):
            ax.plot(tr[:, k, 0], tr[:, k, 1], lw=0.7, alpha=0.8)
        ax.set_title(f"Sample drift tracks — {name} (currents{'+wind' if wind else ' only'})")
        ax.set_aspect(1 / np.cos(np.radians(22)))
        ax.set_xlim(LON_MIN, LON_MAX)
        ax.set_ylim(LAT_MIN, LAT_MAX)
    fig.tight_layout()
    fig.savefig("trajectories_real.png", dpi=130)

    months = np.arange(1, 13)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(months, [monthly[m]["head_to_indus_3hop"] for m in months], "o-",
            label="Gulf head → Indus (≤3-hop)")
    ax.plot(months, [monthly[m]["indus_to_head_3hop"] for m in months], "s-",
            label="Indus → Gulf head (≤3-hop)")
    ax.set_xticks(months)
    ax.set_xlabel("month")
    ax.set_ylabel("best path probability")
    ax.set_title("Pilot corridor seasonality (drift-only)")
    ax.legend()
    fig.tight_layout()
    fig.savefig("corridor_seasonality.png", dpi=130)
    print("Wrote summary_real.json, trajectories_real.png, corridor_seasonality.png")


if __name__ == "__main__":
    main()
