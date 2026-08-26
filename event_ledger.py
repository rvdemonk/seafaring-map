#!/usr/bin/env python3
"""Referee F4/F9: the single source of truth for every "current record" count.

PREDICTOR-FREE BY CONSTRUCTION. This script opens data/sites.json,
data/segments.npz and data/strata.json and nothing else; it never imports
or reads data/prediction_vectors.json, and it computes no site-vs-predictor
quantity. Counting the record against pure geometry is free under
Amendment 1; ranking it against the physics is not, and is not done here.

Every count the registration, docs/DATA_HUNT.md and the power-study prose
quote must be regenerated from data/event_ledger.json and cited to it. No
count is typed by hand into a document again (F4).

What is counted, at each of r15 / r30 / r50, on the main_dr0 window:
  events              in-window clusters with d_segment <= r
  occupied_segments   distinct segments hosting >= 1 event
  weight_capped3      sum_j min(c_j, 3), the trigger's effective weight
  count_profile       the full multiset of per-segment counts, sorted desc
  adjacency_count     pairs of occupied segments adjacent in coast order
  max_run             longest run of consecutive occupied coast positions
  n_localities        K -- number of such runs; the resampling unit of the
                      Sec 8.1 locality bootstrap, with the run table beside it
  events_by_stratum   event counts per stratum label

Distances are recomputed here by haversine from cluster coordinates to
segment midpoints -- the `segment`/`d_segment_km` fields stored on clusters
are derived and no hash guards them (PREREGISTRATION_v3 Sec 3.2). Both the
recomputed assignment and its agreement with the stored field are reported.

Also recorded for reference: v2's segment-mask count, read as stored in
sites.json's `masks` field (v2's rule is d_coast <= r, a different and
non-interchangeable quantity -- Sec 2 exists to say so).

Output: data/event_ledger.json
"""

import hashlib
import json
from collections import Counter
from datetime import date
from pathlib import Path

import numpy as np

from test_preregistered import coast_order_by_stratum  # geometry only

DATA = Path(__file__).parent / "data"
RADII = [15, 30, 50]
WINDOW = "main_dr0"
R_EARTH = 6371.0088


def haversine_km(lon1, lat1, lon2, lat2):
    """Great-circle distance, arrays broadcast."""
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dp = p2 - p1
    dl = np.radians(lon2 - lon1)
    a = np.sin(dp / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2
    return 2 * R_EARTH * np.arcsin(np.sqrt(a))


def texture(counts, strata_idx):
    """Texture statistics of a count vector over segments. Adjacency and
    runs are measured in coast order WITHIN a stratum; the strata are
    disjoint stretches of coast, so a run never crosses a stratum join."""
    occupied = np.flatnonzero(counts > 0)
    c = counts[occupied]
    adj, runs, localities = 0, [], []
    for si, idx in enumerate(strata_idx):
        occ = counts[idx] > 0
        adj += int((occ[:-1] & occ[1:]).sum())
        cur = []
        for pos, o in enumerate(occ):
            if o:
                cur.append(int(idx[pos]))
            else:
                if cur:
                    runs.append(len(cur))
                    localities.append((si, cur))
                cur = []
        if cur:
            runs.append(len(cur))
            localities.append((si, cur))
    return {
        "events": int(counts.sum()),
        "occupied_segments": int(len(occupied)),
        "weight_capped3": int(np.minimum(c, 3).sum()),
        "count_profile": sorted((int(x) for x in c), reverse=True),
        "max_count": int(c.max()) if len(c) else 0,
        "adjacency_count": int(adj),
        "max_run": int(max(runs)) if runs else 0,
        # K for Sec 8.1's locality bootstrap and Sec 8.4's power sentence: a
        # locality is a maximal run of coast-order-adjacent occupied segments
        # within a stratum, so K = number of runs (F9/G21).
        "n_localities": int(len(runs)),
        "localities": [{"stratum": si, "segments": segs,
                        "events": int(counts[segs].sum())}
                       for si, segs in localities],
        "occupied_segment_ids": [int(s) for s in occupied],
        "counts_by_segment": {str(int(s)): int(counts[s]) for s in occupied},
    }


def main():
    seg = np.load(DATA / "segments.npz")
    with open(DATA / "strata.json") as f:
        strata = json.load(f)
    labels = np.array(strata["labels"])
    names = strata["names"]
    with open(DATA / "sites.json") as f:
        sites = json.load(f)

    strata_idx = coast_order_by_stratum(labels, seg["arc_id"], seg["arc_pos"])
    n_seg = len(labels)
    slon, slat = seg["seg_lon"], seg["seg_lat"]

    clusters = [c for c in sites["clusters"] if c["window_hit"][WINDOW]]
    lon = np.array([c["lon"] for c in clusters])
    lat = np.array([c["lat"] for c in clusters])

    # nearest segment midpoint, recomputed (F5/Sec 3.2: never trust the
    # stored derived field in a one-shot test)
    d = haversine_km(lon[:, None], lat[:, None], slon[None, :], slat[None, :])
    nearest = d.argmin(axis=1)
    dmin = d[np.arange(len(clusters)), nearest]

    stored_seg = np.array([c["segment"] for c in clusters])
    stored_d = np.array([c["d_segment_km"] for c in clusters])
    agree = int((stored_seg == nearest).sum())
    max_abs_d = float(np.abs(stored_d - dmin).max())

    per_radius = {}
    for r in RADII:
        sel = dmin <= r
        counts = np.zeros(n_seg, dtype=int)
        np.add.at(counts, nearest[sel], 1)
        t = texture(counts, strata_idx)
        by_stratum = Counter(labels[nearest[sel]].tolist())
        t["events_by_stratum"] = {names[k]: int(v)
                                  for k, v in sorted(by_stratum.items())}
        t["v2_mask_segments_as_stored"] = int(
            sum(sites["masks"][f"r{r}"][WINDOW]))
        per_radius[f"r{r}"] = t

    report = {
        "purpose": ("F4/F9: predictor-free ledger of the in-window event "
                    "record; the single source for every count quoted in "
                    "PREREGISTRATION_v3, DATA_HUNT and the power studies"),
        "compiled": date.today().isoformat(),
        "window": WINDOW,
        "rule": ("event = in-window cluster whose haversine distance to the "
                 "nearest segment MIDPOINT is <= r (v3's rule). v2's rule is "
                 "d_coast <= r on the segment mask -- a different quantity, "
                 "never interchangeable."),
        "predictor_free": True,
        "sha256_sites": hashlib.sha256(
            (DATA / "sites.json").read_bytes()).hexdigest(),
        "sha256_segments": hashlib.sha256(
            (DATA / "segments.npz").read_bytes()).hexdigest(),
        "sha256_strata": hashlib.sha256(
            (DATA / "strata.json").read_bytes()).hexdigest(),
        "n_clusters_total": len(sites["clusters"]),
        "n_clusters_in_window": len(clusters),
        "stored_field_check": {
            "clusters_checked": len(clusters),
            "nearest_segment_agrees": agree,
            "mismatches": len(clusters) - agree,
            "max_abs_distance_delta_km": round(max_abs_d, 3),
            "earth_radius_km": R_EARTH,
        },
        "radii": per_radius,
    }

    out = DATA / "event_ledger.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)

    for r in RADII:
        t = per_radius[f"r{r}"]
        print(f"r{r:<3d} events={t['events']:3d}  segs={t['occupied_segments']:3d}"
              f"  weight={t['weight_capped3']:3d}  max_c={t['max_count']}"
              f"  adj={t['adjacency_count']}  max_run={t['max_run']}"
              f"  K={t['n_localities']}"
              f"  v2_mask={t['v2_mask_segments_as_stored']}")
        print(f"     profile {t['count_profile']}")
        print(f"     strata  {t['events_by_stratum']}")
    print(f"stored-field check: {agree}/{len(clusters)} nearest-segment "
          f"agreement, max |dd| = {max_abs_d:.3f} km")
    print(f"-> {out}")


if __name__ == "__main__":
    main()
