#!/usr/bin/env python3
"""Fetch ERA5 daily-mean 10 m winds (sample years) for the variance experiment.

Daily resolution preserves synoptic structure -- shamal breaks, kaus
reversals -- that monthly climatology erases. Years 2000-2005 as a sample;
launches use 2000-2004 with 60-day windows running into the next year.

Output: data/wind_daily.npz -- lon, lat, u[nt, ny, nx], v[nt, ny, nx],
day0 = "2000-01-01" (daily means, contiguous).
"""

from pathlib import Path

import numpy as np

LON_MIN, LON_MAX = 45.0, 70.0
LAT_MIN, LAT_MAX = 12.0, 31.0
YEARS = list(range(2000, 2006))

DATA = Path(__file__).parent / "data"
OUT = DATA / "wind_daily.npz"


def fetch_month(year, month):
    """One request per month -- the daily-statistics dataset computes on the
    fly and rejects year-sized requests with 'cost limits exceeded'."""
    import cdsapi

    path = DATA / f"era5_daily_{year}{month:02d}.nc"
    if path.exists():
        return path
    c = cdsapi.Client(quiet=True)
    c.retrieve(
        "derived-era5-single-levels-daily-statistics",
        {
            "product_type": "reanalysis",
            "variable": ["10m_u_component_of_wind", "10m_v_component_of_wind"],
            "year": str(year),
            "month": [f"{month:02d}"],
            "day": [f"{d:02d}" for d in range(1, 32)],
            "daily_statistic": "daily_mean",
            "time_zone": "utc+00:00",
            "frequency": "1-hourly",
            "area": [LAT_MAX, LON_MIN, LAT_MIN, LON_MAX],
        },
        str(path),
    )
    print(f"  {year}-{month:02d} done")
    return path


def main():
    import io
    import zipfile

    import xarray as xr

    DATA.mkdir(exist_ok=True)
    paths = [fetch_month(y, m) for y in YEARS for m in range(1, 13)]

    # each download is a zip holding separate u10/v10 netCDFs -- unpack and merge
    monthly = []
    for p in paths:
        with zipfile.ZipFile(p) as z:
            parts = [xr.open_dataset(io.BytesIO(z.read(n))) for n in z.namelist()]
        monthly.append(xr.merge(parts).load())
    ds = xr.concat(monthly, dim="valid_time" if "valid_time" in monthly[0].dims else "time")
    tdim = "valid_time" if "valid_time" in ds.dims else "time"
    ds = ds.sortby(tdim)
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
    main()
