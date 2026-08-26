#!/usr/bin/env python3
"""v3 -- directed sailing under SYNOPTIC (6-hourly) winds, atlas-wide.

The kaus experiment proved monthly-mean forcing is structurally blind to
corridors that live on weather windows (control exactly 0, daily wind
P=0.011 on the up-Gulf leg). This generalizes its machinery to the whole
domain: same crude vessel as v2 (fixed heading, 80 deg no-go, 2.5 m/s cap)
plus ANCHORING -- hold station when the wind is unusable (kaus config A;
waiting at anchor was a 5x multiplier and is the defensible crew model).

Forcing: ERA5 6-hourly 10m winds 2000-2005 concatenated (data/era5_6h_*.nc),
trilinear-sampled (bilinear space x linear time) on a per-boat clock.
Currents stay monthly GLORYS climatology. Launches: per segment x 16
headings x N_PER_HEADING boats per calendar month, each boat on a random
(year 2000-2004, day-of-month) -- 2005 is runway for voyages crossing
year-end. P[i,j] therefore pools weather-window luck: it is the probability
that a voyage launched in that month (random year/day) arrives.

Output: data/connectivity_synoptic.npz (P, T, Xmax, Xmean), same shape as
v2 -- corridor_score.py and the atlas consume it unchanged.
"""

from pathlib import Path

import numpy as np
import xarray as xr
from scipy.spatial import cKDTree

from pipeline_real import (
    DT_H, DT_S, KM_PER_DEG, LAT_MAX, LAT_MIN, LEEWAY, LON_MAX, LON_MIN,
    MASK_RES, N_STEPS, SIGMA_KM, build_land_raster, build_offshore_raster,
    load_inputs, make_interp,
)
from pipeline_sail import MAX_BOAT_MS, NO_GO_DEG, sail_speed  # noqa: F401

RNG = np.random.default_rng(23)
DATA = Path(__file__).parent / "data"

N_HEADINGS = 16
N_PER_HEADING = 64          # raised 25->64 (referee round 2, item 6):
                            # split-half betweenness must clear ~0.97;
                            # boats are cheap, site segments are not
LAUNCH_YEARS = (2000, 2004)  # inclusive; 2005 kept as runway
WIND_DT_H = 6.0
DAYS_IN = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]  # non-leap floor


def load_wind_6h():
    """Concatenate the yearly 6-hourly files into one (T, ny, nx) pair."""
    us, vs = [], []
    lon = lat = None
    for y in range(2000, 2006):
        d = xr.open_dataset(DATA / f"era5_6h_{y}.nc")
        u = d["u10"].values.astype(np.float32)
        v = d["v10"].values.astype(np.float32)
        la = d["latitude"].values
        if la[0] > la[-1]:          # ERA5 ships lat descending
            u, v, la = u[:, ::-1, :], v[:, ::-1, :], la[::-1]
        us.append(u)
        vs.append(v)
        lon, lat = d["longitude"].values, la
        d.close()
    U = np.concatenate(us)
    V = np.concatenate(vs)
    print(f"  wind: {U.shape[0]} six-hour slices "
          f"({U.nbytes * 2 / 1e6:.0f} MB), grid {len(lat)}x{len(lon)}")
    return {"lon": lon, "lat": lat, "u": U, "v": V}


def make_wind_sampler(wind):
    """Trilinear: bilinear in space, linear in time, per-particle clock.

    t6 is a float index into the 6-hour axis (may differ per particle)."""
    lon, lat = wind["lon"], wind["lat"]
    U, V = wind["u"], wind["v"]
    dlon = lon[1] - lon[0]
    dlat = lat[1] - lat[0]
    tmax = U.shape[0] - 1.001

    def sample(t6, plon, plat):
        ft = np.clip(t6, 0, tmax)
        k0 = ft.astype(int)
        tt = ft - k0
        fx = np.clip((plon - lon[0]) / dlon, 0, len(lon) - 1.001)
        fy = np.clip((plat - lat[0]) / dlat, 0, len(lat) - 1.001)
        i0 = fx.astype(int)
        j0 = fy.astype(int)
        tx = fx - i0
        ty = fy - j0

        def tri(W):
            out = 0.0
            for dk, wt in ((0, 1 - tt), (1, tt)):
                k = k0 + dk
                out = out + wt * (
                    (W[k, j0, i0] * (1 - tx) + W[k, j0, i0 + 1] * tx) * (1 - ty)
                    + (W[k, j0 + 1, i0] * (1 - tx) + W[k, j0 + 1, i0 + 1] * tx) * ty)
            return out

        return tri(U), tri(V)

    return sample


def month_t0_6h(month, n):
    """Random (year, day) start indices for n boats, as 6-hour-axis floats."""
    y0, y1 = LAUNCH_YEARS
    years = RNG.integers(y0, y1 + 1, n)
    days = RNG.integers(0, DAYS_IN[month - 1], n)
    # days since 2000-01-01 for the 1st of (year, month)
    month_start = np.array(
        [(np.datetime64(f"{y}-{month:02d}-01") - np.datetime64("2000-01-01"))
         .astype(int) for y in range(y0, y1 + 1)])
    return ((month_start[years - y0] + days) * (24.0 / WIND_DT_H)).astype(float)


def run_month(month, seg, landr, offshore, cur, sample_cur, wsample):
    glon, glat, lmask = landr
    n_seg = len(seg["seg_lon"])
    n_tot = n_seg * N_HEADINGS * N_PER_HEADING

    src = np.repeat(np.arange(n_seg), N_HEADINGS * N_PER_HEADING)
    hidx = np.tile(np.repeat(np.arange(N_HEADINGS), N_PER_HEADING), n_seg)
    bearings = np.radians(np.arange(N_HEADINGS) * (360.0 / N_HEADINGS))
    he = np.sin(bearings)[hidx]
    hn = np.cos(bearings)[hidx]
    t0 = month_t0_6h(month, n_tot)

    plon = np.repeat(seg["launch_lon"], N_HEADINGS * N_PER_HEADING).astype(float)
    plat = np.repeat(seg["launch_lat"], N_HEADINGS * N_PER_HEADING).astype(float)

    alive = np.ones(n_tot, dtype=bool)
    landed = np.full(n_tot, -1, dtype=int)
    transit = np.full(n_tot, np.nan)
    dmax = np.zeros(n_tot)
    dsum = np.zeros(n_tot)
    nstp = np.zeros(n_tot, dtype=int)

    tree = cKDTree(np.column_stack([
        seg["seg_lon"] * np.cos(np.radians(seg["seg_lat"])), seg["seg_lat"]]))
    um, vm = cur["u"][month - 1], cur["v"][month - 1]

    def on_land(x, y):
        ix = np.clip(((x - LON_MIN) / MASK_RES).astype(int), 0, len(glon) - 1)
        iy = np.clip(((y - LAT_MIN) / MASK_RES).astype(int), 0, len(glat) - 1)
        return lmask[iy, ix]

    for step in range(1, N_STEPS + 1):
        if not alive.any():
            break
        ax, ay = plon[alive], plat[alive]

        ox = np.clip(((ax - LON_MIN) / MASK_RES).astype(int), 0, len(glon) - 1)
        oy = np.clip(((ay - LAT_MIN) / MASK_RES).astype(int), 0, len(glat) - 1)
        d = offshore[oy, ox]
        dmax[alive] = np.maximum(dmax[alive], d)
        dsum[alive] += d
        nstp[alive] += 1

        u = sample_cur(um, ax, ay)
        v = sample_cur(vm, ax, ay)
        t6 = t0[alive] + step * DT_H / WIND_DT_H
        uw, vw = wsample(t6, ax, ay)

        sp = sail_speed(he[alive], hn[alive], uw, vw)
        anchored = sp <= 0.0        # hold station: no drift, no noise
        uu = np.where(anchored, 0.0, u + LEEWAY * uw + sp * he[alive])
        vv = np.where(anchored, 0.0, v + LEEWAY * vw + sp * hn[alive])
        noise = np.where(anchored, 0.0, 1.0)

        coslat = np.cos(np.radians(ay))
        dx_km = uu * DT_S / 1000.0 + noise * RNG.normal(0, SIGMA_KM, ax.shape)
        dy_km = vv * DT_S / 1000.0 + noise * RNG.normal(0, SIGMA_KM, ay.shape)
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


def connectivity(src, hidx, landed, transit, dmax, xmean, n_seg, boat_sel=None):
    """P[i,j] = best-over-headings arrival fraction; T/X = its medians.

    boat_sel: optional boolean mask over boats (same length as src) to
    compute connectivity from a subset -- used for the pre-registered
    split-half stability check (referee finding 14). The denominator is
    the subset size per group."""
    P = np.zeros((n_seg, n_seg))
    T = np.full((n_seg, n_seg), np.nan)
    Xmax = np.full((n_seg, n_seg), np.nan)
    Xmean = np.full((n_seg, n_seg), np.nan)
    key = src * N_HEADINGS + hidx
    if boat_sel is not None:
        key = key[boat_sel]
        landed, transit = landed[boat_sel], transit[boat_sel]
        dmax, xmean = dmax[boat_sel], xmean[boat_sel]
    for i in range(n_seg):
        for h in range(N_HEADINGS):
            m = key == i * N_HEADINGS + h
            denom = m.sum()
            if denom == 0:
                continue
            li, ti, dxi, xmi = landed[m], transit[m], dmax[m], xmean[m]
            for j in np.unique(li[li >= 0]):
                if j == i:
                    continue
                sel = li == j
                p = sel.sum() / denom
                if p > P[i, j]:
                    P[i, j] = p
                    T[i, j] = np.median(ti[sel])
                    Xmax[i, j] = np.median(dxi[sel])
                    Xmean[i, j] = np.median(xmi[sel])
    return P, T, Xmax, Xmean


def main():
    print("Loading inputs...")
    seg, land, cur, _ = load_inputs()
    n_seg = len(seg["seg_lon"])
    wind = load_wind_6h()
    wsample = make_wind_sampler(wind)
    print(f"  {n_seg} segments x {N_HEADINGS} headings x {N_PER_HEADING} "
          f"boats/month, launches {LAUNCH_YEARS[0]}-{LAUNCH_YEARS[1]}")
    landr = build_land_raster(land)
    offshore = build_offshore_raster(landr)
    sample_cur = make_interp(cur)

    P_all, T_all, Xmax_all, Xmean_all = [], [], [], []
    Ph1_all, Ph2_all = [], []   # split halves (finding 14 stability check)
    for m in range(1, 13):
        src, hidx, landed, transit, dmax, xmean = run_month(
            m, seg, landr, offshore, cur, sample_cur, wsample)
        P, T, Xmax, Xmean = connectivity(
            src, hidx, landed, transit, dmax, xmean, n_seg)
        boat_pos = np.tile(np.arange(N_PER_HEADING),
                           n_seg * N_HEADINGS)   # index within (seg, heading)
        half = boat_pos < N_PER_HEADING // 2
        Ph1, *_ = connectivity(src, hidx, landed, transit, dmax, xmean,
                               n_seg, boat_sel=half)
        Ph2, *_ = connectivity(src, hidx, landed, transit, dmax, xmean,
                               n_seg, boat_sel=~half)
        P_all.append(P)
        T_all.append(T)
        Xmax_all.append(Xmax)
        Xmean_all.append(Xmean)
        Ph1_all.append(Ph1)
        Ph2_all.append(Ph2)
        print(f"  month {m:2d}: {(landed >= 0).sum()}/{len(landed)} landed, "
              f"mean transit {np.nanmean(transit):.1f} d, "
              f"mean dmax {np.nanmean(dmax[landed >= 0]):.0f} km")

    np.savez_compressed(DATA / "connectivity_synoptic.npz",
                        P=np.stack(P_all), T=np.stack(T_all),
                        Xmax=np.stack(Xmax_all), Xmean=np.stack(Xmean_all),
                        P_half1=np.stack(Ph1_all), P_half2=np.stack(Ph2_all))
    print("Wrote data/connectivity_synoptic.npz")


if __name__ == "__main__":
    main()
