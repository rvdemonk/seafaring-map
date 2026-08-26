#!/usr/bin/env python3
"""Sensitivity-grid runner for the pre-registered test (referee final
pass, finding 1: the registered primary effect is the GRID MEDIAN, so
the grid is the primary statistic and must have a committed
implementation with frozen computational settings).

FROZEN GRID SETTINGS (pre-registered; deliberately lower than the
primary cell's, chosen now rather than under time pressure later):
  - grid cells: n_tiebreak = 3 (seeded), B = 2,000 permutation draws
  - primary cell: n_tiebreak = 20, B = 10,000 (as in betweenness.py /
    test_preregistered.py)

Predictor-side axes (54 builds, x2 smoothings = 108 predictor cells):
  T_half {10,20,40} x X_half {10,25,50} x dist_floor {100,200,300} x
  score_floor {0, 0.01}; smoothing {arc+/-1, arc+/-2} applied post-hoc.
Match radius {15,30,50} varies the SITE SET against these vectors at
test time -> 324 evaluated cells. Season {same-season +/-2 mo} is a
DESIGNATED VARIANT of the primary configuration (12 windowed graphs,
betweenness = mean over windows, access = max over windows), reported
alongside the corner cells rather than crossed factorially -- crossing
it would double compute for a stress test that finding 15 requires only
once; pinned here so the choice is visible.

Writes data/grid_vectors.npz: per-cell betweenness/access + geometric
twins (twin A re-derived per (dist_floor, score_floor, smoothing) since
those enter its predictors() call), plus cell parameter table and the
sha256 of the connectivity file. Runtime ~30-60 min.
"""

import hashlib
import itertools
import json
import time
from pathlib import Path

import numpy as np

from betweenness import (GEO_SCALE_KM, HOPS, arc_neighbours, edge_scores,
                         edge_scores_season, geo_scores, predictors,
                         seg_distances, smooth)

DATA = Path(__file__).parent / "data"
N_TIEBREAK_GRID = 3
B_GRID = 2000          # consumed by the test at run time
GRID_SEED = 777

T_HALVES = [10.0, 20.0, 40.0]
X_HALVES = [10.0, 25.0, 50.0]
DIST_FLOORS = [100.0, 200.0, 300.0]
SCORE_FLOORS = [0.0, 0.01]
SMOOTH_RADII = [1, 2]


def main(smoke=False):
    conn = DATA / "connectivity_synoptic.npz"
    sha = hashlib.sha256(conn.read_bytes()).hexdigest()
    d = np.load(conn)
    seg = np.load(DATA / "segments.npz")
    lon, lat = seg["seg_lon"], seg["seg_lat"]
    dist = seg_distances(lon, lat)
    nbrs = {r: arc_neighbours(seg["arc_id"], seg["arc_pos"], r)
            for r in SMOOTH_RADII}
    P, T, X = d["P"], d["T"], d["Xmax"]

    combos = list(itertools.product(T_HALVES, X_HALVES, DIST_FLOORS,
                                    SCORE_FLOORS))
    if smoke:
        combos = combos[:2] + combos[-2:]

    cells, vecs = [], {"betw": [], "acc": [], "geo_b": [], "geo_a": []}
    geo_cache = {}
    t0 = time.time()
    for k, (th, xh, df, sf) in enumerate(combos):
        S = edge_scores(P, T, X, th, xh)
        b, a, npairs = predictors(S, dist, score_floor=sf, dist_floor=df,
                                  hops=HOPS, n_tiebreak=N_TIEBREAK_GRID,
                                  seed=GRID_SEED + k)
        gk = (df, sf)
        if gk not in geo_cache:
            Sg = geo_scores(P, dist)
            geo_cache[gk] = predictors(Sg, dist, score_floor=sf,
                                       dist_floor=df, hops=HOPS,
                                       n_tiebreak=N_TIEBREAK_GRID,
                                       seed=GRID_SEED - 1)[:2]
        gb, ga = geo_cache[gk]
        for r in SMOOTH_RADII:
            cells.append({"T_half": th, "X_half": xh, "dist_floor": df,
                          "score_floor": sf, "smooth": r,
                          "n_qualifying_pairs": npairs})
            vecs["betw"].append(smooth(b, nbrs[r]))
            vecs["acc"].append(smooth(a, nbrs[r]))
            vecs["geo_b"].append(smooth(gb, nbrs[r]))
            vecs["geo_a"].append(smooth(ga, nbrs[r]))
        el = time.time() - t0
        print(f"  build {k+1}/{len(combos)} (th={th} xh={xh} df={df} "
              f"sf={sf}) {el:.0f}s elapsed, "
              f"eta {el/(k+1)*(len(combos)-k-1):.0f}s", flush=True)

    # designated same-season variant of the primary configuration
    print("  season variant (12 windowed graphs)...", flush=True)
    bs, as_ = [], []
    for m0, Sw in enumerate(edge_scores_season(P, T, X)):
        bw, aw, _ = predictors(Sw, dist, n_tiebreak=1, seed=GRID_SEED + 500 + m0)
        bs.append(bw)
        as_.append(aw)
    season = {"betw": smooth(np.mean(bs, axis=0), nbrs[1]),
              "acc": smooth(np.max(as_, axis=0), nbrs[1])}

    np.savez_compressed(
        DATA / "grid_vectors.npz",
        betw=np.array(vecs["betw"]), acc=np.array(vecs["acc"]),
        geo_b=np.array(vecs["geo_b"]), geo_a=np.array(vecs["geo_a"]),
        season_betw=season["betw"], season_acc=season["acc"],
        cells=json.dumps(cells), sha256_connectivity=sha,
        settings=json.dumps({"n_tiebreak_grid": N_TIEBREAK_GRID,
                             "B_grid": B_GRID, "seed": GRID_SEED,
                             "smoke": smoke}))
    print(f"Wrote data/grid_vectors.npz: {len(cells)} predictor cells "
          f"(x3 match radii at test time), {time.time()-t0:.0f}s total")


if __name__ == "__main__":
    import sys
    main(smoke="--smoke" in sys.argv)
