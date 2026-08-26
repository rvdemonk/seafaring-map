#!/usr/bin/env python3
"""Fetch Marine20 ΔR points from the 14CHRONO Marine Reservoir Database
(calib.org/marine) for the pre-registered test's Marine20 calibration
(docs/PREREGISTRATION_p3k14c.md: "Marine20 with ΔR from the nearest
Marine Reservoir Database point").

Queries nearest-60 points from centers tiling the frozen box
(45-73 E / 12-32 N) plus margins, dedups by MapNo, writes
data/sites_raw/mrd_deltar.json with full provenance.
"""

import html
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(__file__).parent / "data" / "sites_raw" / "mrd_deltar.json"

CENTERS = [  # (lat, lon) tiling the box coastlines + margins
    (29, 49), (27, 51), (25, 53), (24, 56),   # Gulf
    (24, 59), (25, 62), (25, 65), (24, 68),   # Gulf of Oman + Makran
    (21, 70), (18, 71), (14, 72),             # Gujarat / west India
    (17, 55), (14, 50), (12, 45),             # south Arabia / Gulf of Aden
]
NPOINTS = 60

COLS = ["Subregion", "CollectionYear", "C14age", "C14err", "LabID",
        "Genus", "Species", "Feeding", "Name"]


def fetch(lat, lon):
    q = [("npoints", NPOINTS), ("clat", lat), ("clon", lon)]
    q += [("Columns[]", c) for c in COLS]
    url = "http://calib.org/marine/index.html?" + urllib.parse.urlencode(q)
    req = urllib.request.Request(url, headers={"User-Agent":
        "seafaring-map pre-registered test (lewisthompson96@gmail.com)"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read().decode("utf-8", "replace")


def parse(text):
    i = text.find("<td>DeltaR</td>")
    if i < 0:
        return []
    seg = text[i:]
    header = ["MapNo", "Lon", "Lat", "DeltaR", "DeltaRErr", "Reference",
              "Locality", "Subregion", "CollectionYear", "C14age", "C14err",
              "LabID", "Genus", "Species", "Feeding", "Name", "distance_km"]
    rows = []
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>", seg, re.S):
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip()
                 for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)]
        if len(cells) == len(header) + 1 and cells[1].isdigit():
            rows.append(dict(zip(header, cells[1:])))  # drop checkbox col
    return rows


def main():
    points = {}
    for lat, lon in CENTERS:
        rows = parse(fetch(lat, lon))
        fresh = sum(1 for r in rows if r["MapNo"] not in points)
        for r in rows:
            points[r["MapNo"]] = r
        print(f"center ({lat},{lon}): {len(rows)} rows, {fresh} new "
              f"-> {len(points)} total")
        time.sleep(1.0)

    recs = []
    for r in sorted(points.values(), key=lambda x: int(x["MapNo"])):
        recs.append({
            "map_no": int(r["MapNo"]),
            "lon": float(r["Lon"]), "lat": float(r["Lat"]),
            "delta_r": float(r["DeltaR"]), "delta_r_err": float(r["DeltaRErr"]),
            "reference": r["Reference"], "locality": r["Locality"],
            "genus": r["Genus"], "species": r["Species"],
            "feeding": r["Feeding"], "taxon_group": r["Name"],
        })
    out = {
        "source": "14CHRONO Marine Reservoir Database, calib.org/marine "
                  "(Marine20 ΔR values; Reimer & Reimer 2001)",
        "fetched": "2026-08-09",
        "query": f"nearest-{NPOINTS} from {len(CENTERS)} centers tiling "
                 "the frozen box 45-73E/12-32N",
        "n_points": len(recs),
        "points": recs,
    }
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(f"wrote {OUT} ({len(recs)} unique ΔR measurements)")


if __name__ == "__main__":
    main()
