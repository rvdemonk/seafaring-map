#!/usr/bin/env python3
"""The kaus experiment: does synoptic wind variance open the up-Gulf leg?

Magan (lower Gulf) -> Head (Ur) is 0.00 in all months under monthly-mean
wind, drift or sail: a no-beat vessel cannot go NW against a climatological
NW shamal, ever. Hypothesis: the leg ran on synoptic variability -- shamal
breaks and kaus (SE) reversals -- which monthly averaging erases.

Three configurations, same vessel, same launches:
  A. daily ERA5 wind + anchoring (hold station when wind unusable)
  B. daily ERA5 wind, no anchoring (adverse days push you back)
  C. monthly-mean wind + anchoring (CONTROL -- provably cannot go NW,
     so any A success over C is attributable to variance, and A over B
     shows how much waiting-at-anchor matters)

Launches: every Magan segment, 16 headings x 16 boats, 1st of each month
2000-2004 (60 dates; control uses the 12 climatological months).
Success: landing in the HEAD zone within 60 days.
"""

import json
from datetime import date
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

from pipeline_real import (
    DT_H, DT_S, KM_PER_DEG, LAT_MIN, LEEWAY, LON_MIN, LON_MAX, LAT_MAX,
    MASK_RES, N_STEPS, SIGMA_KM, build_land_raster, load_inputs, make_interp,
)
from pipeline_sail import MAX_BOAT_MS, sail_speed

RNG = np.random.default_rng(11)
DATA = Path(__file__).parent / "data"

N_HEADINGS = 16
N_BOATS = 16
YEARS = range(2000, 2005)
DAY0 = date(2000, 1, 1)


def zone(lon, lat, lo1, lo2, la1, la2):
    return (lon >= lo1) & (lon < lo2) & (lat >= la1) & (lat < la2)


def run_fleet(launch_lon, launch_lat, seg_pts, head_zone_fn, landr, cur_month,
              sample, wind_mode, anchor, wind_daily=None, wind_clim=None,
              t0_days=0.0):
    """One launch date. wind_mode: 'daily' or 'clim'. Returns per-boat
    (landed_in_head, transit_days, max_northwest_progress_lat)."""
    glon, glat, lmask = landr
    n_launch = len(launch_lon)
    n_tot = n_launch * N_HEADINGS * N_BOATS

    hidx = np.tile(np.repeat(np.arange(N_HEADINGS), N_BOATS), n_launch)
    bearings = np.radians(np.arange(N_HEADINGS) * (360.0 / N_HEADINGS))
    he, hn = np.sin(bearings)[hidx], np.cos(bearings)[hidx]

    x = np.repeat(launch_lon, N_HEADINGS * N_BOATS).astype(float)
    y = np.repeat(launch_lat, N_HEADINGS * N_BOATS).astype(float)

    alive = np.ones(n_tot, dtype=bool)
    success = np.zeros(n_tot, dtype=bool)
    transit = np.full(n_tot, np.nan)
    best_lat = y.copy()

    tree = cKDTree(seg_pts)
    um, vm = cur_month
    if wind_mode == "daily":
        wlon, wlat = wind_daily["lon"], wind_daily["lat"]
        wsample = make_interp({"lon": wlon, "lat": wlat})
        WU, WV = wind_daily["u"], wind_daily["v"]
    else:
        wsample = make_interp({"lon": wind_clim["lon"], "lat": wind_clim["lat"]})

    def on_land(px, py):
        ix = np.clip(((px - LON_MIN) / MASK_RES).astype(int), 0, len(glon) - 1)
        iy = np.clip(((py - LAT_MIN) / MASK_RES).astype(int), 0, len(glat) - 1)
        return lmask[iy, ix]

    for step in range(1, N_STEPS + 1):
        if not alive.any():
            break
        ax, ay = x[alive], y[alive]
        u = sample(um, ax, ay)
        v = sample(vm, ax, ay)
        if wind_mode == "daily":
            t = t0_days + step * DT_H / 24.0
            it = min(int(t), WU.shape[0] - 2)
            f = t - it
            uw = wsample(WU[it] * (1 - f) + WU[it + 1] * f, ax, ay)
            vw = wsample(WV[it] * (1 - f) + WV[it + 1] * f, ax, ay)
        else:
            uw = wsample(wind_clim["um"], ax, ay)
            vw = wsample(wind_clim["vm"], ax, ay)

        sp = sail_speed(he[alive], hn[alive], uw, vw)
        anchored = anchor & (sp <= 0.0)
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
            hit = head_zone_fn(x[b], y[b])
            success[b] = hit
            transit[b] = np.where(hit, step * DT_H / 24.0, np.nan)
        moved = ~beached & ~exited
        mv = idx_alive[moved]
        x[mv], y[mv] = nx[moved], ny[moved]
        best_lat[mv] = np.maximum(best_lat[mv], y[mv])
        alive[idx_alive[beached | exited]] = False

    return success, transit, best_lat


def main():
    seg, land, cur, wind_clim_raw = load_inputs()
    lon, lat = seg["seg_lon"], seg["seg_lat"]
    magan = zone(lon, lat, 53.5, 56.5, 24.0, 26.5)
    landr = build_land_raster(land)
    sample = make_interp(cur)
    seg_pts = np.column_stack([lon * np.cos(np.radians(lat)), lat])

    def in_head(px, py):
        return (px < 49.5) & (py > 29.0)

    wd = np.load(DATA / "wind_daily.npz")
    wind_daily = {k: wd[k] for k in ("lon", "lat", "u", "v")}
    n_launch = int(magan.sum())
    print(f"{n_launch} Magan launch segments; fleet {n_launch * N_HEADINGS * N_BOATS} boats/date")

    results = {"A_daily_anchor": [], "B_daily_noanchor": [], "C_clim_anchor": []}
    llon, llat = seg["launch_lon"][magan], seg["launch_lat"][magan]

    for y in YEARS:
        for m in range(1, 13):
            t0 = (date(y, m, 1) - DAY0).days
            cm = (cur["u"][m - 1], cur["v"][m - 1])
            for name, anchor in [("A_daily_anchor", True), ("B_daily_noanchor", False)]:
                s, t, bl = run_fleet(llon, llat, seg_pts, in_head, landr, cm,
                                     sample, "daily", anchor, wind_daily=wind_daily,
                                     t0_days=float(t0))
                results[name].append({"year": y, "month": m, "p": float(s.mean()),
                                      "n_success": int(s.sum()),
                                      "median_transit": float(np.nanmedian(t)) if s.any() else None,
                                      "p95_lat": float(np.percentile(bl, 95))})
        print(f"  year {y} done")

    wc = {"lon": wind_clim_raw["lon"], "lat": wind_clim_raw["lat"]}
    for m in range(1, 13):
        cm = (cur["u"][m - 1], cur["v"][m - 1])
        wc["um"], wc["vm"] = wind_clim_raw["u"][m - 1], wind_clim_raw["v"][m - 1]
        s, t, bl = run_fleet(llon, llat, seg_pts, in_head, landr, cm,
                             sample, "clim", True, wind_clim=wc)
        results["C_clim_anchor"].append({"month": m, "p": float(s.mean()),
                                         "n_success": int(s.sum()),
                                         "p95_lat": float(np.percentile(bl, 95))})

    with open("summary_variance.json", "w") as f:
        json.dump(results, f, indent=2)

    for name in results:
        rows = results[name]
        p = np.array([r["p"] for r in rows])
        n = sum(r["n_success"] for r in rows)
        by_month = {}
        for r in rows:
            by_month.setdefault(r["month"], []).append(r["p"])
        best_m = max(by_month, key=lambda k: np.mean(by_month[k]))
        print(f"{name}: mean P {p.mean():.4f}, total successes {n}, "
              f"best launch month {best_m} (P {np.mean(by_month[best_m]):.4f})")
    print("Wrote summary_variance.json")


if __name__ == "__main__":
    main()
