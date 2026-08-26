#!/usr/bin/env python3
"""v2 -- crude directed sailing over the same real-data world as pipeline_real.

Vessel model (deliberately crude, Bronze Age square rig / sewn-plank):
  - holds a fixed compass heading for the whole voyage (16 headings tried
    per launch point; corridor discovery stays agnostic -- no destinations)
  - makes way only with the wind abaft ~80 deg off the bow (cannot beat)
  - boat speed = point-of-sail fraction of wind speed, capped at 2.5 m/s
  - unusable wind -> bare poles: current + leeway drift only
  - currents + 3% leeway always apply; eddy diffusion kept as
    course-keeping error

Output: data/connectivity_sail.npz (12 monthly graphs, same shape as the
drift run) -- analyse with corridor_report.py data/connectivity_sail.npz.
"""

from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

from pipeline_real import (
    DT_H, DT_S, KM_PER_DEG, LAT_MAX, LAT_MIN, LEEWAY, LON_MAX, LON_MIN,
    MASK_RES, N_STEPS, SIGMA_KM, build_land_raster, build_offshore_raster,
    connectivity as _conn, load_inputs, make_interp,
)

RNG = np.random.default_rng(7)
DATA = Path(__file__).parent / "data"

N_HEADINGS = 16
N_PER_HEADING = 32          # per segment per heading per month
MAX_BOAT_MS = 2.5           # ~5 kn cap
NO_GO_DEG = 80.0            # cannot sail closer than this to the wind-from


def sail_speed(heading_e, heading_n, uw, vw):
    """Boat speed made good along heading, from a crude square-rig polar."""
    ws = np.hypot(uw, vw)
    # angle between heading and wind-FROM direction
    wf_e, wf_n = -uw, -vw
    cosa = (heading_e * wf_e + heading_n * wf_n) / np.maximum(ws, 1e-9)
    a = np.degrees(np.arccos(np.clip(cosa, -1, 1)))
    frac = np.zeros_like(ws)
    frac[a >= 135.0] = 0.35            # run / broad reach
    frac[(a >= 100.0) & (a < 135.0)] = 0.30
    frac[(a >= NO_GO_DEG) & (a < 100.0)] = 0.20   # beam reach
    return np.minimum(frac * ws, MAX_BOAT_MS)


def run_month(month, seg, landr, offshore, cur, sample, wind):
    glon, glat, lmask = landr
    n_seg = len(seg["seg_lon"])
    n_tot = n_seg * N_HEADINGS * N_PER_HEADING

    src = np.repeat(np.arange(n_seg), N_HEADINGS * N_PER_HEADING)
    hidx = np.tile(np.repeat(np.arange(N_HEADINGS), N_PER_HEADING), n_seg)
    bearings = np.radians(np.arange(N_HEADINGS) * (360.0 / N_HEADINGS))
    he = np.sin(bearings)[hidx]   # east component of heading
    hn = np.cos(bearings)[hidx]

    plon = np.repeat(seg["launch_lon"], N_HEADINGS * N_PER_HEADING).astype(float)
    plat = np.repeat(seg["launch_lat"], N_HEADINGS * N_PER_HEADING).astype(float)

    alive = np.ones(n_tot, dtype=bool)
    landed = np.full(n_tot, -1, dtype=int)
    transit = np.full(n_tot, np.nan)
    dmax = np.zeros(n_tot)      # deepest offshore commitment (km)
    dsum = np.zeros(n_tot)      # for time-mean distance-to-coast
    nstp = np.zeros(n_tot, dtype=int)

    tree = cKDTree(np.column_stack([
        seg["seg_lon"] * np.cos(np.radians(seg["seg_lat"])), seg["seg_lat"]]))

    um, vm = cur["u"][month - 1], cur["v"][month - 1]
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
        uw = wsample(uwm, ax, ay)
        vw = wsample(vwm, ax, ay)
        sp = sail_speed(he[alive], hn[alive], uw, vw)
        u = u + LEEWAY * uw + sp * he[alive]
        v = v + LEEWAY * vw + sp * hn[alive]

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
            q = np.column_stack([plon[b] * np.cos(np.radians(plat[b])), plat[b]])
            _, seg_j = tree.query(q)
            landed[b] = seg_j
            transit[b] = step * DT_H / 24.0
        moved = ~beached & ~exited
        m = idx_alive[moved]
        plon[m], plat[m] = nx[moved], ny[moved]
        alive[idx_alive[beached | exited]] = False

    xmean = dsum / np.maximum(nstp, 1)
    return src, hidx, landed, transit, dmax, xmean


def connectivity_sail(src, hidx, landed, transit, dmax, xmean, n_seg):
    """P[i,j] = best-over-headings fraction landing at j; T/X = its medians."""
    P = np.zeros((n_seg, n_seg))
    T = np.full((n_seg, n_seg), np.nan)
    Xmax = np.full((n_seg, n_seg), np.nan)   # median deepest-offshore (km)
    Xmean = np.full((n_seg, n_seg), np.nan)  # median time-mean dist-to-coast
    key = src * N_HEADINGS + hidx
    for i in range(n_seg):
        for h in range(N_HEADINGS):
            m = key == i * N_HEADINGS + h
            li, ti, dxi, xmi = landed[m], transit[m], dmax[m], xmean[m]
            for j in np.unique(li[li >= 0]):
                if j == i:
                    continue
                sel = li == j
                p = sel.sum() / N_PER_HEADING
                if p > P[i, j]:
                    P[i, j] = p
                    T[i, j] = np.median(ti[sel])
                    Xmax[i, j] = np.median(dxi[sel])
                    Xmean[i, j] = np.median(xmi[sel])
    return P, T, Xmax, Xmean


def main():
    print("Loading inputs...")
    seg, land, cur, wind = load_inputs()
    if wind is None:
        raise SystemExit("v2 needs data/wind_climatology.npz -- run fetch_winds.py")
    n_seg = len(seg["seg_lon"])
    print(f"  {n_seg} segments x {N_HEADINGS} headings x {N_PER_HEADING} boats/month")
    landr = build_land_raster(land)
    offshore = build_offshore_raster(landr)
    sample = make_interp(cur)

    P_all, T_all, Xmax_all, Xmean_all = [], [], [], []
    for m in range(1, 13):
        src, hidx, landed, transit, dmax, xmean = run_month(
            m, seg, landr, offshore, cur, sample, wind)
        P, T, Xmax, Xmean = connectivity_sail(
            src, hidx, landed, transit, dmax, xmean, n_seg)
        P_all.append(P)
        T_all.append(T)
        Xmax_all.append(Xmax)
        Xmean_all.append(Xmean)
        print(f"  month {m:2d}: {(landed >= 0).sum()}/{len(landed)} landed, "
              f"mean transit {np.nanmean(transit):.1f} d, "
              f"mean dmax {np.nanmean(dmax[landed >= 0]):.0f} km")

    np.savez_compressed(DATA / "connectivity_sail.npz",
                        P=np.stack(P_all), T=np.stack(T_all),
                        Xmax=np.stack(Xmax_all), Xmean=np.stack(Xmean_all))
    print("Wrote data/connectivity_sail.npz")


if __name__ == "__main__":
    main()
