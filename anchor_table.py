#!/usr/bin/env python3
"""Named-type-site anchor table (pre-registration, referee finding 3).

Computed from the committed paleo geometry BEFORE any site dataset is
opened: for each named site, distance to the paleo coastline (the
registered inclusion filter) and to the nearest segment midpoint (the
registered, uncapped assignment step), and in/out status at each grid
radius. This table is frozen with the design so that no radius choice
can be made after seeing which sites it admits.

Writes data/anchor_table.json and prints the table.
"""

import json
from pathlib import Path

import numpy as np
from shapely import wkb
from shapely.geometry import Point

DATA = Path(__file__).parent / "data"
RADII_KM = [15.0, 30.0, 50.0]
KM_PER_DEG = 111.32

SITES = {  # name: (lon, lat) -- coordinates from the published literature
    "Ur":                (46.103, 30.963),
    "Eridu":             (45.996, 30.816),
    "Uruk":              (45.636, 31.322),
    "Qala'at al-Bahrain": (50.521, 26.233),
    "Ra's al-Jinz":      (59.840, 22.430),
    "Sutkagen-dor":      (62.090, 25.510),
    "Balakot":           (66.730, 25.420),
    "Dholavira":         (70.215, 23.888),
    "Lothal":            (72.249, 22.522),
}


def main():
    seg = np.load(DATA / "segments.npz")
    land = wkb.loads(bytes(seg["land_wkb"]))
    coast = land.boundary
    lon, lat = seg["seg_lon"], seg["seg_lat"]

    rows = {}
    print(f"{'site':<20} {'coast km':>9} {'seg km':>7}  " +
          "  ".join(f"r{int(r)}" for r in RADII_KM))
    for name, (slo, sla) in SITES.items():
        p = Point(slo, sla)
        # degrees -> km with local cos-lat scaling (same convention as the
        # test): scale lon by cos(lat) around the site
        c = np.cos(np.radians(sla))
        d_deg = coast.distance(p)
        # refine: sample nearest point properly in scaled space
        from shapely.ops import nearest_points
        q = nearest_points(coast, p)[0]
        d_coast = np.hypot((q.x - slo) * KM_PER_DEG * c,
                           (q.y - sla) * KM_PER_DEG)
        d_seg = float(np.min(np.hypot((lon - slo) * KM_PER_DEG * c,
                                      (lat - sla) * KM_PER_DEG)))
        nearest_seg = int(np.argmin(np.hypot((lon - slo) * KM_PER_DEG * c,
                                             (lat - sla) * KM_PER_DEG)))
        status = {f"r{int(r)}": bool(d_coast <= r) for r in RADII_KM}
        rows[name] = {"lon": slo, "lat": sla,
                      "dist_paleo_coast_km": round(float(d_coast), 1),
                      "dist_nearest_segment_km": round(d_seg, 1),
                      "nearest_segment": nearest_seg, **status}
        print(f"{name:<20} {d_coast:>9.1f} {d_seg:>7.1f}  " +
              "  ".join("IN " if status[f'r{int(r)}'] else "out"
                        for r in RADII_KM))

    with open(DATA / "anchor_table.json", "w") as f:
        json.dump({"radii_km": RADII_KM, "sites": rows}, f, indent=1)
    print("Wrote data/anchor_table.json")


if __name__ == "__main__":
    main()
