#!/usr/bin/env python3
"""Fallback evidence base (docs/PREREGISTRATION_p3k14c.md, used only on
Postponed): hand-compiled attested 3rd-millennium harbour/coastal sites
from the published literature, compiled blind to model outputs.

Reads data/gazetteer_fallback.json (the frozen hand-compiled list) and
emits data/sites_fallback.json in the sites-pipeline schema, using the
IDENTICAL coastal-distance filter and unconditional nearest-midpoint
assignment as the primary pipeline.

Inclusion rule, fixed BEFORE the fallback test runs (this header is the
registration of record for it):
  - primary fallback mask = sites attested "yes" OR "marginal" for the
    3rd millennium BC (marginal = attestation begins at ~2000 BC or is
    disputed); the "yes"-only mask is reported as sensitivity.
  - the same 15/30/50 km coastline-distance radii apply; 30 km primary.
  - no radiocarbon is used; the window-variant masks are copies of the
    main mask (attestation is period-based, not date-based) and the
    date-count vectors are zero (intensity secondary is n/a).
"""

import json
from pathlib import Path

import numpy as np
from shapely import wkb
from shapely.ops import nearest_points
from shapely.geometry import Point

DATA = Path(__file__).parent / "data"
KM_PER_DEG = 111.32
RADII_KM = [15.0, 30.0, 50.0]


def main():
    seg = np.load(DATA / "segments.npz")
    land = wkb.loads(bytes(seg["land_wkb"]))
    coast = land.boundary
    slon, slat = seg["seg_lon"], seg["seg_lat"]
    nseg = len(slon)

    gaz = json.loads((DATA / "gazetteer_fallback.json").read_text())
    rows = []
    for s in gaz["sites"]:
        lon, lat = s["lon"], s["lat"]
        if not (45.0 <= lon <= 73.0 and 12.0 <= lat <= 32.0):
            print(f"  BOX-EXCLUDED: {s['name']} ({lon},{lat})")
            continue
        p = Point(lon, lat)
        q = nearest_points(coast, p)[0]
        c = np.cos(np.radians(lat))
        d_coast = float(np.hypot((q.x - lon) * KM_PER_DEG * c,
                                 (q.y - lat) * KM_PER_DEG))
        d_all = np.hypot((slon - lon) * KM_PER_DEG * c,
                         (slat - lat) * KM_PER_DEG)
        rows.append({**s, "d_coast_km": round(d_coast, 2),
                     "segment": int(d_all.argmin()),
                     "d_segment_km": round(float(d_all.min()), 2)})

    def build(att_levels, radius):
        m = np.zeros(nseg, dtype=bool)
        for r in rows:
            if r["attested"] in att_levels and r["d_coast_km"] <= radius:
                m[r["segment"]] = True
        return m

    masks = {}
    for r in RADII_KM:
        rk = f"r{int(r)}"
        primary = build(("yes", "marginal"), r)
        masks[rk] = {
            "main_dr0": primary.tolist(),
            "main_drminus": primary.tolist(),   # no ΔR axis: copies
            "main_drplus": primary.tolist(),
            "minus500_dr0": primary.tolist(),   # no date axis: copies
            "plus500_dr0": primary.tolist(),
            "yes_only_sensitivity": build(("yes",), r).tolist(),
        }

    counts = {f"r{int(r)}": [0] * nseg for r in RADII_KM}
    out = {
        "provenance": {"gazetteer": "data/gazetteer_fallback.json",
                       "compiled": gaz["compiled"],
                       "blindness": gaz["blindness_statement"]},
        "counts": {
            "sites": len(rows),
            **{f"site_segments_r{int(r)}":
               int(sum(masks[f'r{int(r)}']['main_dr0'])) for r in RADII_KM},
            **{f"site_segments_yes_only_r{int(r)}":
               int(sum(masks[f'r{int(r)}']['yes_only_sensitivity']))
               for r in RADII_KM},
        },
        "masks": masks,
        "date_counts": counts,
        "clusters": rows,
    }
    with open(DATA / "sites_fallback.json", "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(json.dumps(out["counts"], indent=1))
    for r in sorted(rows, key=lambda x: x["lon"]):
        print(f"  {r['name']:<24} {r['lon']:7.3f},{r['lat']:6.3f} "
              f"{r['attested']:<8} coast {r['d_coast_km']:6.1f} km "
              f"-> seg {r['segment']}")
    print("wrote data/sites_fallback.json")


if __name__ == "__main__":
    main()
