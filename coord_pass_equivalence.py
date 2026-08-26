#!/usr/bin/env python3
"""H1 (referee round 3): record, as a computation rather than a citation,
that the event ledger is identical whether computed from the ingested
coordinates in data/sites.json or the adopted coordinates in
data/coordinate_authority.json (the discharged Sec 3.1 pass).

Joins coordinates to data/segments.npz (pure geometry) only. Never loads
predictors. Output: data/coord_pass_equivalence.json.
"""
import hashlib
import json
from pathlib import Path

import numpy as np

from event_ledger import (DATA, RADII, WINDOW, haversine_km,
                          coast_order_by_stratum)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ledger_counts(lon, lat, slon, slat, cluster_ids):
    d = haversine_km(lon[:, None], lat[:, None], slon[None, :], slat[None, :])
    nearest = d.argmin(axis=1)
    dmin = d[np.arange(len(lon)), nearest]
    out = {}
    for r in RADII:
        sel = dmin <= r
        segs = nearest[sel]
        counts = {}
        for s in segs:
            counts[int(s)] = counts.get(int(s), 0) + 1
        out[f"r{r}"] = {
            "events": int(sel.sum()),
            "occupied_segments": len(counts),
            "weight_capped3": int(sum(min(v, 3) for v in counts.values())),
            "counts_by_segment": {str(k): v for k, v in sorted(counts.items())},
        }
    return out, {int(c): (int(n), float(dm))
                 for c, n, dm in zip(cluster_ids, nearest, dmin)}


def main():
    seg = np.load(DATA / "segments.npz")
    slon, slat = seg["seg_lon"], seg["seg_lat"]
    with open(DATA / "sites.json") as f:
        sites = json.load(f)
    with open(DATA / "coordinate_authority.json") as f:
        auth = json.load(f)
    adopted = {int(r["cluster_id"]): (r["adopted_lon"], r["adopted_lat"])
               for r in auth["clusters"]}

    clusters = [c for c in sites["clusters"] if c["window_hit"][WINDOW]]
    ids = [int(c["cluster"]) for c in clusters]
    ing_lon = np.array([c["lon"] for c in clusters])
    ing_lat = np.array([c["lat"] for c in clusters])
    ado_lon = np.array([adopted[i][0] if i in adopted else c["lon"]
                        for i, c in zip(ids, clusters)])
    ado_lat = np.array([adopted[i][1] if i in adopted else c["lat"]
                        for i, c in zip(ids, clusters)])
    missing = [i for i in ids if i not in adopted]

    ing, ing_assign = ledger_counts(ing_lon, ing_lat, slon, slat, ids)
    ado, ado_assign = ledger_counts(ado_lon, ado_lat, slon, slat, ids)

    # per-cluster deltas between the two coordinate sets
    coord_delta_km = haversine_km(ing_lon, ing_lat, ado_lon, ado_lat)
    seg_changed = [i for i in ids if ing_assign[i][0] != ado_assign[i][0]]
    radius_flips = {}
    for r in RADII:
        flips = [i for i in ids
                 if (ing_assign[i][1] <= r) != (ado_assign[i][1] <= r)]
        radius_flips[f"r{r}"] = flips

    identical = all(
        ing[k]["events"] == ado[k]["events"]
        and ing[k]["occupied_segments"] == ado[k]["occupied_segments"]
        and ing[k]["weight_capped3"] == ado[k]["weight_capped3"]
        and ing[k]["counts_by_segment"] == ado[k]["counts_by_segment"]
        for k in ing
    )

    out = {
        "purpose": ("Referee round-3 H1: the ledger computed from the "
                    "ingested coordinates (data/sites.json) and from the "
                    "adopted coordinates (data/coordinate_authority.json) "
                    "is compared cell by cell. Predictor-free: geometry "
                    "only."),
        "sha256_sites": sha256(DATA / "sites.json"),
        "sha256_coordinate_authority": sha256(DATA / "coordinate_authority.json"),
        "sha256_segments": sha256(DATA / "segments.npz"),
        "in_window_clusters": len(clusters),
        "clusters_missing_from_authority_file": missing,
        "max_coord_delta_km": float(coord_delta_km.max()),
        "argmax_coord_delta_cluster": int(ids[int(coord_delta_km.argmax())]),
        "segment_assignment_changes": seg_changed,
        "radius_membership_flips": radius_flips,
        "ledger_from_ingested": ing,
        "ledger_from_adopted": ado,
        "identical_at_every_radius": identical,
    }
    with open(DATA / "coord_pass_equivalence.json", "w") as f:
        json.dump(out, f, indent=1)
    for r in RADII:
        k = f"r{r}"
        print(f"{k}: ingested {ing[k]['events']}/{ing[k]['occupied_segments']}"
              f"/{ing[k]['weight_capped3']}  adopted {ado[k]['events']}/"
              f"{ado[k]['occupied_segments']}/{ado[k]['weight_capped3']}")
    print("segment changes:", seg_changed, "flips:", radius_flips)
    print("max coord delta km:", round(float(coord_delta_km.max()), 4),
          "IDENTICAL:", identical)


if __name__ == "__main__":
    main()
