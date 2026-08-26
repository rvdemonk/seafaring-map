#!/usr/bin/env python3
"""Fetch CMEMS GLORYS12 surface currents for the Gulf/Arabian Sea box and
build a 12-month climatology.

Requires a (free) Copernicus Marine account. One-time login:
    copernicusmarine login          # stores credentials in ~/.copernicusmarine

Output:
    data/glorys_monthly.nc      raw monthly-mean surface uo/vo (1993-2020)
    data/current_climatology.npz  lon, lat, u[12, ny, nx], v[12, ny, nx] (m/s)

The climatology is what drift_pipeline's `field()` will interpolate from.
"""

from pathlib import Path

import numpy as np

# Domain: Persian Gulf + Gulf of Oman + Makran + NW Arabian Sea + Indus delta
LON_MIN, LON_MAX = 45.0, 73.0
LAT_MIN, LAT_MAX = 12.0, 32.0  # 31 N: don't clip the Gulf head (Shatt al-Arab ~30.4 N; ~4.5 ka shoreline near Ur ~31 N)

DATASET = "cmems_mod_glo_phy_my_0.083deg_P1M-m"  # GLORYS12V1 monthly means
START, END = "1993-01-01", "2020-12-31"

DATA = Path(__file__).parent / "data"
RAW = DATA / "glorys_monthly.nc"
OUT = DATA / "current_climatology.npz"


def fetch():
    import copernicusmarine

    DATA.mkdir(exist_ok=True)
    copernicusmarine.subset(
        dataset_id=DATASET,
        variables=["uo", "vo"],
        minimum_longitude=LON_MIN,
        maximum_longitude=LON_MAX,
        minimum_latitude=LAT_MIN,
        maximum_latitude=LAT_MAX,
        start_datetime=START,
        end_datetime=END,
        minimum_depth=0.0,
        maximum_depth=1.0,  # surface layer only (0.49 m)
        output_filename=str(RAW),
    )


def build_climatology():
    import xarray as xr

    ds = xr.open_dataset(RAW)
    if "depth" in ds.dims:
        ds = ds.isel(depth=0)
    clim = ds.groupby("time.month").mean("time")
    np.savez_compressed(
        OUT,
        lon=ds["longitude"].values,
        lat=ds["latitude"].values,
        u=clim["uo"].transpose("month", "latitude", "longitude").values,
        v=clim["vo"].transpose("month", "latitude", "longitude").values,
    )
    print(f"Wrote {OUT}: u/v shape {clim['uo'].shape}")


if __name__ == "__main__":
    if not RAW.exists():
        fetch()
    build_climatology()
