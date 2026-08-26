#!/usr/bin/env python3
"""Fetch ERA5 6-hourly 10 m winds (one request per year, run several in
parallel) and build data/wind_daily.npz as daily means.

The derived daily-statistics service computes on the fly and throttles to
~2 min/month; the main pre-computed hourly archive serves a whole year of
6-hourly area-subset winds in one request. 6-hourly also resolves kaus
windows better than daily means; we average to daily for the experiment.

Usage:
    python fetch_winds_6h.py fetch <year>   # one year (run these in parallel)
    python fetch_winds_6h.py build          # combine -> wind_daily.npz
"""

import sys
from pathlib import Path

import numpy as np

LON_MIN, LON_MAX = 45.0, 73.0
LAT_MIN, LAT_MAX = 12.0, 32.0
YEARS = list(range(2000, 2006))

DATA = Path(__file__).parent / "data"
OUT = DATA / "wind_daily.npz"


def fetch(year):
    import cdsapi

    path = DATA / f"era5_6h_{year}.nc"
    if path.exists():
        return
    c = cdsapi.Client(quiet=True)
    c.retrieve(
        "reanalysis-era5-single-levels",
        {
            "product_type": ["reanalysis"],
            "variable": ["10m_u_component_of_wind", "10m_v_component_of_wind"],
            "year": [str(year)],
            "month": [f"{m:02d}" for m in range(1, 13)],
            "day": [f"{d:02d}" for d in range(1, 32)],
            "time": ["00:00", "06:00", "12:00", "18:00"],
            "area": [LAT_MAX, LON_MIN, LAT_MIN, LON_MAX],
            "data_format": "netcdf",
        },
        str(path),
    )
    print(f"{year} done")


def build():
    import xarray as xr

    parts = []
    for y in YEARS:
        ds = xr.open_dataset(DATA / f"era5_6h_{y}.nc")
        tdim = "valid_time" if "valid_time" in ds.dims else "time"
        parts.append(ds.resample({tdim: "1D"}).mean().load())
    ds = xr.concat(parts, dim=tdim).sortby(tdim)
    lat = ds["latitude"].values
    u = ds["u10"].transpose(tdim, "latitude", "longitude").values
    v = ds["v10"].transpose(tdim, "latitude", "longitude").values
    if lat[0] > lat[-1]:
        lat = lat[::-1]
        u = u[:, ::-1, :]
        v = v[:, ::-1, :]
    np.savez_compressed(OUT, lon=ds["longitude"].values, lat=lat,
                        u=u.astype(np.float32), v=v.astype(np.float32))
    print(f"Wrote {OUT}: {u.shape[0]} days, grid {u.shape[1]}x{u.shape[2]}")


if __name__ == "__main__":
    if sys.argv[1] == "fetch":
        fetch(int(sys.argv[2]))
    else:
        build()
