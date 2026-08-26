#!/usr/bin/env python3
"""Fetch ERA5 10 m monthly-mean winds and build a 12-month climatology.

One-time setup (free CDS account at cds.climate.copernicus.eu):
  1. Log in -> your profile page -> copy the Personal Access Token
  2. Write ~/.cdsapirc:
        url: https://cds.climate.copernicus.eu/api
        key: <YOUR-TOKEN>
  3. Accept the ERA5 licence once in the web UI (the API errors with a
     licence URL if you haven't).

Output: data/wind_climatology.npz -- lon, lat, u[12, ny, nx], v[12, ny, nx]
(m/s). pipeline_real.py picks it up automatically and turns leeway ON.
"""

from pathlib import Path

import numpy as np

LON_MIN, LON_MAX = 45.0, 73.0
LAT_MIN, LAT_MAX = 12.0, 32.0
YEARS = [str(y) for y in range(1993, 2021)]  # match GLORYS climatology window

DATA = Path(__file__).parent / "data"
RAW = DATA / "era5_wind_monthly.nc"
OUT = DATA / "wind_climatology.npz"


def fetch():
    import cdsapi

    DATA.mkdir(exist_ok=True)
    c = cdsapi.Client()
    c.retrieve(
        "reanalysis-era5-single-levels-monthly-means",
        {
            "product_type": "monthly_averaged_reanalysis",
            "variable": ["10m_u_component_of_wind", "10m_v_component_of_wind"],
            "year": YEARS,
            "month": [f"{m:02d}" for m in range(1, 13)],
            "time": "00:00",
            "area": [LAT_MAX, LON_MIN, LAT_MIN, LON_MAX],  # N, W, S, E
            "format": "netcdf",
        },
        str(RAW),
    )


def build_climatology():
    import xarray as xr

    ds = xr.open_dataset(RAW)
    tdim = "valid_time" if "valid_time" in ds.dims else "time"
    clim = ds.groupby(f"{tdim}.month").mean(tdim)
    lat = clim["latitude"].values
    u = clim["u10"].transpose("month", "latitude", "longitude").values
    v = clim["v10"].transpose("month", "latitude", "longitude").values
    if lat[0] > lat[-1]:  # ERA5 ships latitude descending; pipeline wants ascending
        lat = lat[::-1]
        u = u[:, ::-1, :]
        v = v[:, ::-1, :]
    np.savez_compressed(OUT, lon=clim["longitude"].values, lat=lat, u=u, v=v)
    print(f"Wrote {OUT}: u/v shape {u.shape}")


if __name__ == "__main__":
    if not RAW.exists():
        fetch()
    build_climatology()
