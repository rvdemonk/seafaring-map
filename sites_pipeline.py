#!/usr/bin/env python3
"""Evidence-base pipeline for the pre-registered test
(docs/PREREGISTRATION_p3k14c.md, "Evidence base" section — BINDING).

Implements, mechanically and in registered order:
  1. Union of p3k14c (Bird et al. 2022; package .rda, scrubbed/fuzzed
     public release) and XRONOS (Zenodo dump 10.5281/zenodo.14850157,
     data_2025-02-11.csv), records with coordinates inside the frozen box
     45-73 E / 12-32 N and a usable 14C age.
  2. Marine/terrestrial from material+species text; unrecorded material
     = terrestrial (registered). Marine -> Marine20 + ΔR of the nearest
     Marine Reservoir Database point (data/sites_raw/mrd_deltar.json);
     terrestrial -> IntCal20. Sensitivity: ΔR ± its stated uncertainty.
  3. Date filter: >= 1 date whose 95% HPD calibrated interval intersects
     5500-3500 cal BP (variants: window shifted ±500 y for secondary 5).
  4. Dedup: 3-decimal coordinate rounding, then single-linkage clustering
     at 1 km; one site per cluster, union of (deduplicated) dates.
  5. Inclusion: site within 30 km (grid: 15/50 km) of the paleo coastline
     (`land.boundary` after both paleo subtractions — the frozen geometry
     cached in segments.npz), distance in the anchor-table convention
     (nearest_points, cos-lat scaling).
  6. Assignment: unconditional nearest segment midpoint, NO distance cap.

Output data/sites.json: per-radius site masks (and ΔR± sensitivity
masks), per-segment in-window date counts, cluster table, provenance
hashes, and an anchor-table cross-check.

This file reads site data but never touches predictor values; every
decision it takes is pinned in the registration.
"""

import hashlib
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from shapely import wkb
from shapely.ops import nearest_points
from shapely.geometry import Point

from calibrate_c14 import hpd_intersects

DATA = Path(__file__).parent / "data"
RAW = DATA / "sites_raw"

LON_MIN, LON_MAX = 45.0, 73.0
LAT_MIN, LAT_MAX = 12.0, 32.0
KM_PER_DEG = 111.32
RADII_KM = [15.0, 30.0, 50.0]
WINDOWS = {"main": (3500.0, 5500.0),        # cal BP
           "minus500": (3000.0, 5000.0),    # secondary 5
           "plus500": (4000.0, 6000.0)}
# Compute guards only (wide margins, cannot affect inclusion): a 14C age
# outside [1200, 9000] BP cannot place 95% HPD mass in any window above
# even with err ~500 and |ΔR| ~500.
AGE_LO, AGE_HI = 1200.0, 9000.0

# Marine iff material/species text says so; unrecorded = terrestrial
# (registered). Exception list: known freshwater/brackish taxa that
# appear as "shell" in this region.
MARINE_PAT = re.compile(
    r"shell|mollus|coral|barnacle|gastropod|bivalve|oyster|seashell|"
    r"pinctada|anadara|marcia|terebralia|saccostrea|bullia|fish\b|marine",
    re.I)
FRESHWATER_PAT = re.compile(r"melanoides|unio\b|freshwater", re.I)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load_dates():
    """Both datasets -> one dataframe: lon, lat, age, err, marine,
    labkey, site_name, source."""
    import pyreadr
    p3k = pyreadr.read_r(RAW / "p3k14c_data.rda")["p3k14c_data"]
    p3k = p3k.rename(columns={"Long": "lon", "Lat": "lat", "Age": "age",
                              "Error": "err", "LabID": "labnr",
                              "SiteName": "site_name"})
    p3k["mat"] = (p3k["Material"].fillna("") + " " +
                  p3k["Taxa"].fillna(""))
    p3k["source"] = "p3k14c"
    xr = pd.read_csv(RAW / "xronos_data_2025-02-11.csv", low_memory=False)
    xr = xr.rename(columns={"lng": "lon", "bp": "age", "std": "err",
                            "site": "site_name"})
    xr["mat"] = (xr["material"].fillna("") + " " + xr["species"].fillna(""))
    xr["source"] = "xronos"
    cols = ["lon", "lat", "age", "err", "labnr", "site_name", "mat", "source"]
    frames = [p3k[cols], xr[cols]]
    # Amendment 1: verified printed date lists (data/datelists/), ingested
    # through the identical pipeline. Only image-verified records load.
    dl_path = RAW.parent / "datelists" / "extracted_dates.json"
    if dl_path.exists():
        with open(dl_path) as f:
            dl = json.load(f)
        rows = [r for r in dl["dates"]
                if str(r.get("verified", "")).startswith("confirmed")]
        dlf = pd.DataFrame({
            "lon": [r["lon"] for r in rows], "lat": [r["lat"] for r in rows],
            "age": [float(r["bp"]) for r in rows],
            "err": [float(r["err"]) for r in rows],
            "labnr": [r["lab"] for r in rows],
            "site_name": [r["site"] for r in rows],
            "mat": [r["material"] for r in rows],
            "source": "datelists"})
        frames.append(dlf)
    df = pd.concat(frames, ignore_index=True)

    df = df[np.isfinite(df.lon) & np.isfinite(df.lat)
            & np.isfinite(df.age) & np.isfinite(df.err) & (df.err > 0)]
    df = df[(df.lon >= LON_MIN) & (df.lon <= LON_MAX)
            & (df.lat >= LAT_MIN) & (df.lat <= LAT_MAX)].copy()

    df["marine"] = df["mat"].str.contains(MARINE_PAT) & \
        ~df["mat"].str.contains(FRESHWATER_PAT)
    # date identity for union-dedup: normalized lab number when present,
    # else (rounded coord, age, err)
    lk = df["labnr"].fillna("").str.upper().str.replace(r"[^A-Z0-9]", "",
                                                        regex=True)
    fallback = ("XY" + df["lon"].round(3).astype(str) + "_"
                + df["lat"].round(3).astype(str) + "_"
                + df["age"].astype(int).astype(str) + "_"
                + df["err"].astype(int).astype(str))
    # identity = (lab number, age): the same measurement listed in both
    # databases (or repeatedly within XRONOS) dedups; lab-number reuse
    # across distinct measurements (10 groups observed, e.g. BLN-3644I at
    # two different sites) does not collapse
    df["labkey"] = np.where(lk == "", fallback,
                            lk + "@" + df["age"].astype(int).astype(str))
    return df


def cluster_sites(df):
    """3-decimal rounding then single-linkage at 1 km -> cluster ids."""
    pts = df[["lon", "lat"]].round(3)
    keys = list(map(tuple, pts.values))
    uniq = sorted(set(keys))
    k2i = {k: i for i, k in enumerate(uniq)}
    parent = list(range(len(uniq)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    arr = np.array(uniq)
    for i in range(len(uniq)):
        c = np.cos(np.radians(arr[i, 1]))
        dx = (arr[:, 0] - arr[i, 0]) * KM_PER_DEG * c
        dy = (arr[:, 1] - arr[i, 1]) * KM_PER_DEG
        for j in np.flatnonzero((np.hypot(dx, dy) <= 1.0)):
            if j > i:
                union(i, int(j))
    roots = {i: find(i) for i in range(len(uniq))}
    return np.array([roots[k2i[k]] for k in keys])


def main():
    seg = np.load(DATA / "segments.npz")
    land = wkb.loads(bytes(seg["land_wkb"]))
    coast = land.boundary
    slon, slat = seg["seg_lon"], seg["seg_lat"]
    nseg = len(slon)

    mrd = json.loads((RAW / "mrd_deltar.json").read_text())
    mlon = np.array([p["lon"] for p in mrd["points"]])
    mlat = np.array([p["lat"] for p in mrd["points"]])
    mdr = np.array([p["delta_r"] for p in mrd["points"]])
    mdre = np.array([p["delta_r_err"] for p in mrd["points"]])

    df = load_dates()
    n_raw = {s: int((df.source == s).sum()) for s in ("p3k14c", "xronos")}
    # union-dedup identical dates (same lab measurement in both databases)
    df = df.sort_values("source")  # keep p3k14c copy on ties (arbitrary, recorded)
    df = df.drop_duplicates("labkey", keep="first").reset_index(drop=True)
    print(f"dates in box: {n_raw} -> {len(df)} after labkey dedup "
          f"({int(df.marine.sum())} marine)")

    # nearest ΔR point per date (marine only, but compute for all)
    c = np.cos(np.radians(df.lat.values))[:, None]
    dm = np.hypot((mlon[None, :] - df.lon.values[:, None]) * KM_PER_DEG * c,
                  (mlat[None, :] - df.lat.values[:, None]) * KM_PER_DEG)
    nearest = dm.argmin(axis=1)
    df["delta_r"] = mdr[nearest]
    df["delta_r_err"] = mdre[nearest]

    # calibrate: window flags per date, per window, per ΔR variant
    variants = {"dr0": 0.0, "drminus": -1.0, "drplus": +1.0}
    flags = {(w, v): np.zeros(len(df), dtype=bool)
             for w in WINDOWS for v in variants}
    plausible = (df.age >= AGE_LO) & (df.age <= AGE_HI)
    print(f"calibrating {int(plausible.sum())} dates in age guard band...")
    for i in np.flatnonzero(plausible.values):
        r = df.iloc[i]
        if r.marine:
            for v, sgn in variants.items():
                dr = r.delta_r + sgn * r.delta_r_err
                for w, (lo, hi) in WINDOWS.items():
                    flags[(w, v)][i] = hpd_intersects(
                        r.age, r.err, lo, hi, "marine20",
                        delta_r=dr, delta_r_err=r.delta_r_err)
        else:
            for w, (lo, hi) in WINDOWS.items():
                hit = hpd_intersects(r.age, r.err, lo, hi, "intcal20")
                for v in variants:
                    flags[(w, v)][i] = hit
    for k, v in flags.items():
        df[f"win_{k[0]}_{k[1]}"] = v

    # dedup -> clusters (sites)
    df["cluster"] = cluster_sites(df)
    clusters = []
    for cid, g in df.groupby("cluster"):
        lon, lat = float(g.lon.mean()), float(g.lat.mean())
        p = Point(lon, lat)
        q = nearest_points(coast, p)[0]
        cc = np.cos(np.radians(lat))
        d_coast = float(np.hypot((q.x - lon) * KM_PER_DEG * cc,
                                 (q.y - lat) * KM_PER_DEG))
        d_seg_all = np.hypot((slon - lon) * KM_PER_DEG * cc,
                             (slat - lat) * KM_PER_DEG)
        clusters.append({
            "cluster": int(cid), "lon": round(lon, 5), "lat": round(lat, 5),
            "names": sorted(set(g.site_name.dropna().astype(str)))[:4],
            "n_dates": int(len(g)),
            "n_window_dates": int(g.win_main_dr0.sum()),
            "window_hit": {f"{w}_{v}": bool(g[f"win_{w}_{v}"].any())
                           for w in WINDOWS for v in variants},
            "d_coast_km": round(d_coast, 2),
            "segment": int(d_seg_all.argmin()),
            "d_segment_km": round(float(d_seg_all.min()), 2),
        })
    print(f"{len(clusters)} site clusters")

    # masks per radius x ΔR variant (main window), + window variants at 30
    out_masks = {}
    for r in RADII_KM:
        rk = f"r{int(r)}"
        out_masks[rk] = {}
        for v in variants:
            m = np.zeros(nseg, dtype=bool)
            for cl in clusters:
                if cl["d_coast_km"] <= r and cl["window_hit"][f"main_{v}"]:
                    m[cl["segment"]] = True
            out_masks[rk][f"main_{v}"] = m
        for w in ("minus500", "plus500"):
            m = np.zeros(nseg, dtype=bool)
            for cl in clusters:
                if cl["d_coast_km"] <= r and cl["window_hit"][f"{w}_dr0"]:
                    m[cl["segment"]] = True
            out_masks[rk][f"{w}_dr0"] = m

    # per-segment in-window date counts at each radius (secondary 3)
    date_counts = {}
    for r in RADII_KM:
        cnt = np.zeros(nseg, dtype=int)
        for cl in clusters:
            if cl["d_coast_km"] <= r:
                cnt[cl["segment"]] += cl["n_window_dates"]
        date_counts[f"r{int(r)}"] = cnt

    # anchor-table cross-check: named sites present in the record must sit
    # on the anchor table's segment
    anchor = json.loads((DATA / "anchor_table.json").read_text())
    checks = {}
    for name, a in anchor["sites"].items():
        cc = np.cos(np.radians(a["lat"]))
        best, bestd = None, 1e9
        for cl in clusters:
            d = float(np.hypot((cl["lon"] - a["lon"]) * KM_PER_DEG * cc,
                               (cl["lat"] - a["lat"]) * KM_PER_DEG))
            if d < bestd:
                best, bestd = cl, d
        checks[name] = {
            "nearest_cluster_km": round(bestd, 1),
            "in_record_5km": bestd <= 5.0,
            "cluster_segment": best["segment"] if best else None,
            "anchor_segment": a["nearest_segment"],
            "segment_match": (best is not None and bestd <= 5.0 and
                              best["segment"] == a["nearest_segment"]),
        }

    counts = {
        "raw_in_box": n_raw,
        "after_labkey_dedup": int(len(df)),
        "marine_dates": int(df.marine.sum()),
        "clusters": len(clusters),
        "clusters_window_main": sum(1 for c in clusters
                                    if c["window_hit"]["main_dr0"]),
        **{f"site_segments_r{int(r)}":
           int(out_masks[f"r{int(r)}"]["main_dr0"].sum()) for r in RADII_KM},
    }
    print("counts:", json.dumps(counts, indent=1))
    print("anchor check:", json.dumps(checks, indent=1))

    out = {
        "provenance": {
            "p3k14c_rda_sha256": sha(RAW / "p3k14c_data.rda"),
            "xronos_csv_sha256": sha(RAW / "xronos_data_2025-02-11.csv"),
            "xronos_doi": "10.5281/zenodo.14850157",
            "mrd_deltar_sha256": sha(RAW / "mrd_deltar.json"),
            "intcal20_sha256": sha(RAW / "intcal20.14c"),
            "marine20_sha256": sha(RAW / "marine20.14c"),
            "segments_sha256": sha(DATA / "segments.npz"),
        },
        "counts": counts,
        "anchor_check": checks,
        "masks": {rk: {k: v.tolist() for k, v in d.items()}
                  for rk, d in out_masks.items()},
        "date_counts": {k: v.tolist() for k, v in date_counts.items()},
        "clusters": clusters,
    }
    with open(DATA / "sites.json", "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print("wrote data/sites.json")


if __name__ == "__main__":
    main()
