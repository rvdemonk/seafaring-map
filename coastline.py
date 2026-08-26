#!/usr/bin/env python3
"""Build coastal segments for the Gulf/Arabian Sea box from GSHHG shorelines,
with the ~4.5 ka Gulf-head paleoshoreline hand-adjustment.

Steps:
  1. Load GSHHS h-resolution L1 (land) polygons intersecting the box.
  2. Paleo adjustment: subtract a hand-drawn "Gulf head lobe" from land --
     at ~2500-2000 BC the shoreline sat far NW of today's, near Ur
     (mid-Holocene transgression maximum; Kennett & Kennett 2006-style
     reconstruction, crude on purpose -- refine later if it matters).
  3. Extract coastline arcs inside the box (dropping box-edge artefacts and
     islets shorter than one segment).
  4. Resample to ~35 km segments; midpoints + offshore normals; launch
     points 30 km offshore, validated to be in the sea (Lesson 2).

Output: data/segments.npz -- seg_lon, seg_lat (midpoints), launch_lon,
launch_lat, plus the land geometry cached as WKB for the drift run's
beaching test.
"""

from pathlib import Path

import numpy as np
import shapefile
from shapely import wkb
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

LON_MIN, LON_MAX = 45.0, 73.0
LAT_MIN, LAT_MAX = 12.0, 32.0
BOX = box(LON_MIN, LAT_MIN, LON_MAX, LAT_MAX)

SEG_KM = 35.0          # target along-coast segment spacing
LAUNCH_KM = 30.0       # offshore launch distance
MIN_ISLAND_KM = 40.0   # ignore islets with less coastline than ~1 segment
KM_PER_DEG = 111.32

DATA = Path(__file__).parent / "data"
SHP = DATA / "GSHHS_shp" / "h" / "GSHHS_h_L1.shp"
OUT = DATA / "segments.npz"

# Hand-drawn ~4.5 ka Gulf-head lobe (sea, not land): the Mesopotamian
# lowland flooded at the mid-Holocene highstand, reaching the Ur/Eridu
# region (~30.9 N, 46.2 E). Crude polygon between the Zagros-foothill (NE)
# and Arabian-shelf (SW) margins of the ancient embayment.
PALEO_LOBE = Polygon([
    (48.90, 29.90),   # near modern coast, Kuwait Bay side
    (48.80, 30.35),   # Shatt al-Arab mouth region
    (47.90, 30.70),
    (47.00, 30.95),
    (46.30, 31.10),   # NW head, near Ur/Eridu; Uruk (45.6E 31.3N) stays on land
    (46.05, 30.95),
    (46.80, 30.55),
    (47.60, 30.20),
    (48.30, 29.85),
])

# Hand-drawn ~4.5 ka Indus paleo-shoreline (sea, not land), two effects in
# one polygon (Giosan et al. 2012 PNAS fluvial-landscape reconstruction;
# marine-Rann evidence per Gaur/Vora and the Dholavira literature):
#   1. Delta deflation -- the modern lower delta below the Thatta apex is
#      Holocene progradation; at Harappan time the coast sat 30-60 km
#      landward.
#   2. The Great Rann of Kutch was a navigable marine gulf, not salt
#      desert (Dholavira's harbour world) -- drawn to its full extent now
#      the box reaches 73E. Khadir and the other Rann islands (Dholavira's
#      own island) are NOT preserved by this crude polygon; sites there
#      will sit in "water" -- tolerated by the coastline-distance filter,
#      declared as a limitation.
# Crude on purpose, same policy as PALEO_LOBE -- refine if it matters.
INDUS_PALEO = Polygon([
    (67.30, 24.72),   # Gharo creek mouth, W edge of ancient delta front
    (67.95, 24.70),   # delta apex near Thatta
    (68.35, 24.45),
    (68.75, 24.35),
    (69.60, 24.45),   # Great Rann northern margin
    (70.50, 24.50),
    (71.15, 24.40),   # NE Rann, toward Nagar Parkar
    (71.30, 24.15),
    (70.85, 23.90),
    (70.20, 23.78),   # southern margin, Kutch mainland / island fringe
    (69.40, 23.78),
    (68.90, 23.85),
    (68.45, 23.85),
    (67.95, 24.05),
    (67.55, 24.35),
])


def km_dist(lon1, lat1, lon2, lat2):
    """Local-flat-earth distance in km (fine at these scales)."""
    latm = np.radians((lat1 + lat2) / 2)
    dx = (lon2 - lon1) * KM_PER_DEG * np.cos(latm)
    dy = (lat2 - lat1) * KM_PER_DEG
    return np.hypot(dx, dy)


def load_land():
    sf = shapefile.Reader(str(SHP))
    polys = []
    for sr in sf.iterShapeRecords(bbox=[LON_MIN, LAT_MIN, LON_MAX, LAT_MAX]):
        shp = sr.shape
        parts = list(shp.parts) + [len(shp.points)]
        rings = [shp.points[parts[i]:parts[i + 1]] for i in range(len(parts) - 1)]
        outer = Polygon(rings[0], rings[1:] if len(rings) > 1 else None)
        if not outer.is_valid:
            outer = outer.buffer(0)
        clipped = outer.intersection(BOX)
        # intersection can emit GeometryCollections with stray lines/points;
        # keep only the polygonal parts or .boundary breaks downstream
        if clipped.geom_type == "GeometryCollection":
            parts_poly = [g for g in clipped.geoms if g.geom_type in ("Polygon", "MultiPolygon")]
            if not parts_poly:
                continue
            clipped = unary_union(parts_poly)
        polys.append(clipped)
    land = unary_union([p for p in polys if not p.is_empty])
    land = land.difference(PALEO_LOBE)   # flood the ancient Gulf head
    land = land.difference(INDUS_PALEO)  # deflate Indus delta, flood the Rann
    if land.geom_type == "GeometryCollection":
        # union/difference of near-degenerate clips can still emit a
        # collection; strip any zero-area residue
        land = unary_union([g for g in land.geoms if g.geom_type in ("Polygon", "MultiPolygon")])
    return land


def coastline_arcs(land):
    """Coastline = land boundary, minus stretches lying on the box edge."""
    edge = BOX.boundary.buffer(0.01)
    coast = land.boundary.difference(edge)
    arcs = list(coast.geoms) if coast.geom_type == "MultiLineString" else [coast]
    keep = []
    for a in arcs:
        xy = np.asarray(a.coords)
        d = km_dist(xy[:-1, 0], xy[:-1, 1], xy[1:, 0], xy[1:, 1])
        if d.sum() >= MIN_ISLAND_KM:
            keep.append((xy, d))
    return keep


def segment_arc(xy, d, land):
    """Resample one arc every ~SEG_KM km; return midpoints + launch points."""
    s = np.concatenate([[0.0], np.cumsum(d)])
    n = max(int(s[-1] // SEG_KM), 1)
    smid = (np.arange(n) + 0.5) * (s[-1] / n)
    lon = np.interp(smid, s, xy[:, 0])
    lat = np.interp(smid, s, xy[:, 1])
    # tangent via small arc-length offsets
    eps = 2.0
    lon2 = np.interp(smid + eps, s, xy[:, 0])
    lat2 = np.interp(smid + eps, s, xy[:, 1])
    lon1 = np.interp(smid - eps, s, xy[:, 0])
    lat1 = np.interp(smid - eps, s, xy[:, 1])
    tx = (lon2 - lon1) * np.cos(np.radians(lat))
    ty = lat2 - lat1
    norm = np.hypot(tx, ty)
    tx, ty = tx / np.maximum(norm, 1e-12), ty / np.maximum(norm, 1e-12)

    mids, launches = [], []
    off_deg = LAUNCH_KM / KM_PER_DEG
    for k in range(n):
        c = np.cos(np.radians(lat[k]))
        for sign in (+1, -1):  # try both normals; keep the seaward one
            nx, ny = sign * ty[k], -sign * tx[k]
            plon = lon[k] + nx * off_deg / c
            plat = lat[k] + ny * off_deg
            probe = Point(plon, plat)
            if BOX.contains(probe) and not land.intersects(probe):
                # midpoint of the segment on the coast; launch offshore
                mids.append((lon[k], lat[k]))
                launches.append((plon, plat))
                break
        # neither side in open water (narrow strait/lagoon): drop segment
    return mids, launches


def main():
    print("Loading GSHHG land polygons + paleo adjustment...")
    land = load_land()
    print("Extracting coastline arcs...")
    arcs = coastline_arcs(land)
    total_km = sum(d.sum() for _, d in arcs)
    print(f"  {len(arcs)} arcs, {total_km:.0f} km of coastline")

    mids, launches, arc_ids, arc_pos = [], [], [], []
    for aid, (xy, d) in enumerate(arcs):
        m, l = segment_arc(xy, d, land)
        mids.extend(m)
        launches.extend(l)
        arc_ids.extend([aid] * len(m))       # which coastline arc
        arc_pos.extend(range(len(m)))        # order along that arc
    mids = np.array(mids)
    launches = np.array(launches)
    print(f"  {len(mids)} segments (target spacing {SEG_KM} km)")

    DATA.mkdir(exist_ok=True)
    np.savez_compressed(
        OUT,
        seg_lon=mids[:, 0], seg_lat=mids[:, 1],
        launch_lon=launches[:, 0], launch_lat=launches[:, 1],
        arc_id=np.array(arc_ids), arc_pos=np.array(arc_pos),
        land_wkb=np.frombuffer(wkb.dumps(land), dtype=np.uint8),
    )
    print(f"Wrote {OUT}")

    # quick-look plot
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(13, 9))
    geoms = land.geoms if hasattr(land, "geoms") else [land]
    for g in geoms:
        for ring in [g.exterior] + list(g.interiors):
            r = np.asarray(ring.coords)
            ax.fill(r[:, 0], r[:, 1], color="0.85", lw=0)
            ax.plot(r[:, 0], r[:, 1], color="0.4", lw=0.5)
    ax.scatter(mids[:, 0], mids[:, 1], s=6, c="tab:red", label="segment midpoints")
    ax.scatter(launches[:, 0], launches[:, 1], s=4, c="tab:blue", label="launch points (30 km off)")
    ax.plot(*PALEO_LOBE.exterior.xy, c="tab:green", lw=1, ls="--", label="~4.5 ka Gulf-head lobe")
    ax.set_xlim(LON_MIN, LON_MAX)
    ax.set_ylim(LAT_MIN, LAT_MAX)
    ax.set_aspect(1 / np.cos(np.radians(22)))
    ax.legend(loc="lower right")
    ax.set_title(f"Coastal segments — {len(mids)} launch sites, ~4.5 ka Gulf head")
    fig.tight_layout()
    fig.savefig("segments_map.png", dpi=140)
    print("Wrote segments_map.png")


if __name__ == "__main__":
    main()
