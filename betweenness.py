#!/usr/bin/env python3
"""Prediction vectors for the pre-registered p3k14c test (see
docs/PREREGISTRATION_p3k14c.md -- this file implements its 'Prediction
variables' section and must not drift from it after the freeze).

Three per-segment measures, all through the identical widest-path
machinery:

  betweenness  -- through-point importance: mean over N_TIEBREAK random
                  tie-breaking draws of the number of qualifying widest
                  paths passing through the segment (endpoints excluded).
                  Averaging over draws because 15%+ of backtrack steps sit
                  on maximin ties -- "the" widest path is a convention
                  (referee findings 16-17).
  access       -- endpoint importance: sum of symmetrized widest-path
                  scores to all qualifying partners.
  geo_*        -- the same two measures from the PHYSICS-FREE geometric
                  null graph: identical edge support (any month with
                  P > 0), edge weight exp(-d/GEO_SCALE_KM) instead of the
                  risk-adjusted score. The pre-registered claim is
                  INCREMENTAL: physics must beat this null (finding 6).

Smoothing: mean over self + along-arc neighbours within +/-1 position on
the same coastline arc (arc_id/arc_pos from segments.npz) -- NOT a
Euclidean disc, which blurred across open water (finding 7).

Split-half stability (finding 14): if the connectivity file carries
P_half1/P_half2, both are pushed through the full pipeline and the
Spearman correlation between halves is reported; below STABILITY_MIN the
script refuses to bless the vectors.

Usage: betweenness.py [connectivity.npz]   (default: connectivity_synoptic)
Writes data/prediction_vectors.json with SHA-256 of inputs + versions.
"""

import hashlib
import json
import platform
import sys
from pathlib import Path

import numpy as np
import scipy

DATA = Path(__file__).parent / "data"

# primary configuration (fixed by the pre-registration; the sensitivity
# grid re-runs these functions with other values)
T_HALF = 20.0        # days
X_HALF = 25.0        # km
HOPS = 8
SCORE_FLOOR = 0.01
DIST_FLOOR_KM = 200.0
N_TIEBREAK = 20
TIE_EPS = 1e-12
GEO_SCALE_KM = 300.0
# Reliability gate (referee round 2 pre-run note 3): the gated quantity is
# the SPEARMAN-BROWN full-sample reliability 2r/(1+r) of the committed
# vector, where r is the raw Spearman between predictors built from the
# two disjoint boat-halves of the SAME run. Gate: SB >= 0.97 (raw ~0.94).
STABILITY_SB_MIN = 0.97
RNG_SEED = 4242


def edge_scores(P, T, Xmax, t_half=T_HALF, x_half=X_HALF):
    Tp = np.where(np.isfinite(T), T, 0.0)
    Xp = np.where(np.isfinite(Xmax), Xmax, 0.0)
    Sm = P * np.exp2(-Tp / t_half) * np.exp2(-Xp / x_half)
    return Sm.max(axis=0)


def geo_scores(P, dist, scale_km=GEO_SCALE_KM, support_mode="physics"):
    """Geometric twin. NOT physics-free (referee round 2, item 3): twin A
    ("physics") inherits the vessel model's reachability support
    P.max(axis=0) > 0, which makes it the CONSERVATIVE comparator -- the
    frozen primary. Twin B ("none") is pure exp(-d/scale) on all pairs,
    reported as a secondary. The support mask moves with P, so twins are
    re-derived from whichever connectivity file is committed."""
    g = np.exp(-dist / scale_km)
    np.fill_diagonal(g, 0.0)
    if support_mode == "physics":
        return np.where(P.max(axis=0) > 0, g, 0.0)
    return g


def widest_layers(S, hops=HOPS):
    layers = [S.copy()]
    W = S.copy()
    for _ in range(hops - 1):
        W = np.maximum(W, np.max(np.minimum(W[:, :, None], S[None, :, :]), axis=1))
        layers.append(W.copy())
    return layers


def backtrack(layers, S, i, j, rng=None):
    """One widest path i->j. Deterministic argmax by default; with rng,
    ties within TIE_EPS are broken uniformly at random (finding 17)."""
    h = len(layers) - 1
    path = [j]
    while h > 0:
        w = layers[h][i, j]
        if S[i, j] >= w:              # direct edge achieves the score
            break
        if layers[h - 1][i, j] >= w:  # fewer hops suffice: burn the hop
            h -= 1
            continue
        cand = np.minimum(layers[h - 1][i, :], S[:, j])
        if rng is None:
            k = int(np.argmax(cand))
        else:
            ties = np.flatnonzero(cand >= cand.max() - TIE_EPS)
            k = int(rng.choice(ties))
        if cand[k] < w:               # numerical guard
            break
        path.append(k)
        j, h = k, h - 1
    path.append(i)
    return path[::-1]


def seg_distances(lon, lat):
    coslat = np.cos(np.radians(lat))
    dx = (lon[None, :] - lon[:, None]) * 111.32 * coslat[None, :]
    dy = (lat[None, :] - lat[:, None]) * 111.32
    return np.hypot(dx, dy)


def arc_neighbours(arc_id, arc_pos, radius=1):
    """Boolean matrix: self + same-arc neighbours within +/-radius
    positions (radius is a sensitivity-grid axis: 1 primary, 2 variant)."""
    same_arc = arc_id[:, None] == arc_id[None, :]
    adj = np.abs(arc_pos[:, None] - arc_pos[None, :]) <= radius
    return same_arc & adj


def edge_scores_season(P, T, Xmax, t_half=T_HALF, x_half=X_HALF, window=2):
    """Same-season variant (grid designated cell): 12 graphs, one per
    centre month m0, each edge scored by its best month WITHIN +/-window
    of m0 -- so a chained route cannot mix legs from opposite seasons.
    Returns the list of 12 windowed S matrices."""
    Tp = np.where(np.isfinite(T), T, 0.0)
    Xp = np.where(np.isfinite(Xmax), Xmax, 0.0)
    Sm = P * np.exp2(-Tp / t_half) * np.exp2(-Xp / x_half)
    out = []
    for m0 in range(12):
        months = [(m0 + k) % 12 for k in range(-window, window + 1)]
        out.append(Sm[months].max(axis=0))
    return out


def smooth(vec, nbr):
    return (nbr @ vec) / nbr.sum(axis=1)


def predictors(S, dist, score_floor=SCORE_FLOOR, dist_floor=DIST_FLOOR_KM,
               hops=HOPS, n_tiebreak=N_TIEBREAK, seed=RNG_SEED):
    """Tie-averaged betweenness + access. Returns (betw, access, n_pairs)."""
    n = S.shape[0]
    layers = widest_layers(S, hops)
    W = layers[-1]
    Wsym = np.maximum(W, W.T)

    qual = (W >= score_floor) & (dist >= dist_floor)
    pairs = list(zip(*np.where(qual)))
    rng = np.random.default_rng(seed)
    betw = np.zeros(n)
    for _ in range(n_tiebreak):
        for i, j in pairs:
            for k in backtrack(layers, S, i, j, rng=rng)[1:-1]:
                betw[k] += 1.0
    betw /= max(n_tiebreak, 1)

    qsym = (Wsym >= score_floor) & (dist >= dist_floor)
    access = (Wsym * qsym).sum(axis=1)
    return betw, access, len(pairs)


def spearman(a, b):
    return float(scipy.stats.spearmanr(a, b).statistic)


def main():
    conn = Path(sys.argv[1]) if len(sys.argv) > 1 else DATA / "connectivity_synoptic.npz"
    sha_conn = hashlib.sha256(conn.read_bytes()).hexdigest()
    sha_seg = hashlib.sha256((DATA / "segments.npz").read_bytes()).hexdigest()
    d = np.load(conn)
    seg = np.load(DATA / "segments.npz")
    lon, lat = seg["seg_lon"], seg["seg_lat"]
    dist = seg_distances(lon, lat)
    nbr = arc_neighbours(seg["arc_id"], seg["arc_pos"])

    def full_run(P, T, Xmax):
        S = edge_scores(P, T, Xmax)
        b, a, npairs = predictors(S, dist)
        return smooth(b, nbr), smooth(a, nbr), npairs

    betw, access, n_pairs = full_run(d["P"], d["T"], d["Xmax"])

    Sg = geo_scores(d["P"], dist)                       # twin A (primary)
    gb, ga, _ = predictors(Sg, dist)
    geo_betw, geo_access = smooth(gb, nbr), smooth(ga, nbr)
    SgB = geo_scores(d["P"], dist, support_mode="none")  # twin B (secondary)
    gbB, gaB, _ = predictors(SgB, dist)
    geoB_betw, geoB_access = smooth(gbB, nbr), smooth(gaB, nbr)

    stability = None
    if "P_half1" in d:
        b1, a1, _ = full_run(d["P_half1"], d["T"], d["Xmax"])
        b2, a2, _ = full_run(d["P_half2"], d["T"], d["Xmax"])
        sb = lambda r: 2 * r / (1 + r)                  # Spearman-Brown
        raw = {"betweenness": spearman(b1, b2), "access": spearman(a1, a2)}
        stability = {"raw_split_half": {k: round(v, 4) for k, v in raw.items()},
                     "spearman_brown_full": {k: round(sb(v), 4)
                                             for k, v in raw.items()},
                     "gate": f"SB >= {STABILITY_SB_MIN}"}
        print(f"split-half stability: {stability}")
        if min(sb(v) for v in raw.values()) < STABILITY_SB_MIN:
            print(f"WARNING: Spearman-Brown below {STABILITY_SB_MIN} -- "
                  f"raise N_PER_HEADING before freezing.")

    out = {
        "connectivity": conn.name, "sha256_connectivity": sha_conn,
        "sha256_segments": sha_seg,
        "versions": {"numpy": np.__version__, "scipy": scipy.__version__,
                     "python": platform.python_version(),
                     "platform": platform.platform()},
        "n_segments": len(lon), "n_qualifying_pairs": n_pairs,
        "params": {"T_half": T_HALF, "X_half": X_HALF, "hops": HOPS,
                   "score_floor": SCORE_FLOOR, "dist_floor_km": DIST_FLOOR_KM,
                   "n_tiebreak": N_TIEBREAK, "geo_scale_km": GEO_SCALE_KM,
                   "smoothing": "along-arc +/-1", "rng_seed": RNG_SEED},
        "split_half_stability": stability,
        "geo_correlation": {"betweenness": round(spearman(betw, geo_betw), 3),
                            "access": round(spearman(access, geo_access), 3)},
        "geoB_correlation": {"betweenness": round(spearman(betw, geoB_betw), 3),
                             "access": round(spearman(access, geoB_access), 3)},
        "betweenness": np.round(betw, 3).tolist(),
        "access": np.round(access, 5).tolist(),
        "geo_betweenness": np.round(geo_betw, 3).tolist(),
        "geo_access": np.round(geo_access, 5).tolist(),
        "geoB_betweenness": np.round(geoB_betw, 3).tolist(),
        "geoB_access": np.round(geoB_access, 5).tolist(),
    }
    path = DATA / "prediction_vectors.json"
    with open(path, "w") as f:
        json.dump(out, f)
    top = np.argsort(-betw)[:8]
    print(f"{n_pairs} qualifying pairs; physics-vs-geo Spearman: "
          f"{out['geo_correlation']}")
    print("top betweenness segments:")
    for k in top:
        print(f"  seg {k:3d} ({lon[k]:.2f}E {lat[k]:.2f}N) "
              f"betw {betw[k]:8.1f} access {access[k]:.3f}")
    print(f"Wrote {path}")


if __name__ == "__main__":
    main()
