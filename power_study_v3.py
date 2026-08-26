#!/usr/bin/env python3
"""Pre-registration v3 power study: cluster-level (event) statistics.

DESIGN WORK ONLY -- synthetic site processes on the frozen 499-segment
world. No real site-vs-predictor data is touched (journal constraint 2,
docs/journal/2026-08-09-postponement-and-the-v3-decision.md). The only
real-record inputs are published COUNTS (35 in-window clusters within
30 km of a segment, landing on 21 distinct segments), used to set the
realistic n grid and the clumping ratio; counting is free under
Amendment 1.

Question: does any event-level statistic reach 80% power at data we
already hold (n_ev ~ 35), where v2's binary segment statistic needed 65
site segments?

Candidate statistics (all are T = sum_j w(c_j) * rank_j, min-p combined
over {betweenness, access} exactly as v2; tier 2 uses the frozen
resid_rank vectors):
  binary : w = 1[c>0]     -- monotone-equivalent to v2's AUC (baseline)
  linear : w = c          -- full multiplicity
  capped3: w = min(c,3)   -- robust to one over-surveyed tell
  log1p  : w = log(1+c)   -- intermediate

Null: within-stratum circular shift + random reflection of w(c) (the
v2 null applied to the weight vector), draws shared across predictors.

DGP (clumpy event process):
  n_loc = max(6, round(0.6*n_ev)) localities drawn w.p. propto
  rank_pct(weight)^k; events spread over localities Dirichlet(1)-
  multinomial; each event jittered by a signed Geometric(0.5)-1 offset
  along the coast order within its stratum. k in {0(null),2,4,8} on
  betweenness (physics DGP), geo_betweenness (geometry DGP -- tier-2
  specificity), resid betweenness (residual DGP -- tier-2 alternative).

Effect ruler: event_auc = mean rank-percentile of event segments =
P(random event's segment beats a random segment on the predictor).
v3 will declare its minimum interesting effect in this unit.

Output: data/power_study_v3.json + printed tables.
"""

import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

from test_preregistered import (coast_order_by_stratum, resid_rank,
                                load_world, load_predictors)

DATA = Path(__file__).parent / "data"
RNG_SEED = 20260810          # distinct from v2's calibration seed
B_DRAWS = 1000
ALPHA = 0.05
TRIALS = 1000                # engine is ~2 ms/trial; buy tight estimates
SPEC_TRIALS = 1000           # specificity matters most; don't skimp
N_GRID = [25, 35, 50, 65, 80]
K_GRID = [2, 4, 8]
TRANSFORMS = ["binary", "linear", "capped3", "log1p"]


def wtrans(c, kind):
    if kind == "binary":
        return (c > 0).astype(float)
    if kind == "linear":
        return c.astype(float)
    if kind == "capped3":
        return np.minimum(c, 3).astype(float)
    if kind == "log1p":
        return np.log1p(c)
    raise ValueError(kind)


# ---------------------------------------------------------------------------
# Fast shift-null engine: per stratum, precompute T at every (lag,
# reflection) of the weight vector against each fixed rank vector via a
# rolled matrix; a null draw is then one row lookup per stratum.
# ---------------------------------------------------------------------------

class ShiftEngine:
    def __init__(self, strata_idx, vectors):
        """vectors: dict name -> full-length rank vector."""
        self.strata_idx = strata_idx
        self.names = sorted(vectors)
        # per stratum, per vector: matrix (2L, L); row s<L = lag s of w,
        # row L+s = lag s of reflected w. T(lag) = sum_j w[(j-s)%L]*r[j]
        # equals rolled-r dot w, so store rolls of r.
        self.mats = []
        for idx in strata_idx:
            L = len(idx)
            j = np.arange(L)
            fwd = (j[None, :] - j[:, None]) % L        # (lag, j) -> source
            per_vec = {}
            for m in self.names:
                r = vectors[m][idx]
                M = np.empty((2 * L, L))
                M[:L] = r[fwd]                          # T_fwd(s) = M[s] @ w
                M[L:] = r[fwd][:, ::-1]                 # reflected w
                per_vec[m] = M
            self.mats.append(per_vec)

    def obs_and_null(self, w, rng, b=B_DRAWS):
        """Observed T per vector + b shared-draw null Ts per vector."""
        obs = {m: 0.0 for m in self.names}
        null = {m: np.zeros(b) for m in self.names}
        for si, idx in enumerate(self.strata_idx):
            ws = w[idx]
            L = len(idx)
            draws = rng.integers(2 * L, size=b)        # lag+reflection
            for m in self.names:
                t_all = self.mats[si][m] @ ws          # (2L,)
                obs[m] += t_all[0]                     # lag 0, unreflected
                null[m] += t_all[draws]
        return obs, null


def minp_from_engine(obs, null, names, b=B_DRAWS):
    """v2's min-p combination, on engine output."""
    p = {m: float((1 + (null[m] >= obs[m]).sum()) / (1 + b)) for m in names}
    p_perm = {m: (1 + np.argsort(np.argsort(-null[m]))) / (1 + b)
              for m in names}
    p_min_obs = min(p.values())
    p_min_perm = np.minimum.reduce([p_perm[m] for m in names])
    return float((1 + (p_min_perm <= p_min_obs).sum()) / (1 + b))


# ---------------------------------------------------------------------------
# DGP: clumpy event process
# ---------------------------------------------------------------------------

def event_counts(n_ev, n_seg, coast_flat, stratum_of_pos, rng, weight=None,
                 k=0, clump="matched"):
    """Counts vector over segments. coast_flat: concatenated coast-order
    segment indices; stratum_of_pos: stratum id per coast position.
    clump='matched' reproduces the real r30 texture (35 ev -> ~21-24
    segs, max count ~4-5, ~7 adjacencies, max-run p90 = 5 = real);
    clump='harsh' concentrates harder (fewer localities, wider jitter)
    to lower-bound power against under-modeled spatial redundancy."""
    npos = len(coast_flat)
    if weight is None or k == 0:
        p = np.full(npos, 1.0 / npos)
    else:
        w = (np.argsort(np.argsort(weight[coast_flat])) + 1.0) / npos
        w = w ** k
        p = w / w.sum()
    frac, geom_p = (0.6, 0.5) if clump == "matched" else (0.35, 0.3)
    n_loc = max(6, round(frac * n_ev))
    locs = rng.choice(npos, size=n_loc, replace=False, p=p)
    alloc = rng.multinomial(n_ev, rng.dirichlet(np.ones(n_loc)))
    c = np.zeros(n_seg, dtype=int)
    for pos, cnt in zip(locs, alloc):
        for _ in range(cnt):
            off = int(rng.geometric(geom_p)) - 1
            if rng.integers(2):
                off = -off
            q = pos + off
            # clamp jitter inside the stratum (no cross-strata bleed)
            lo = pos
            while lo > 0 and stratum_of_pos[lo - 1] == stratum_of_pos[pos]:
                lo -= 1
            hi = pos
            while (hi < npos - 1
                   and stratum_of_pos[hi + 1] == stratum_of_pos[pos]):
                hi += 1
            q = min(max(q, lo), hi)
            c[coast_flat[q]] += 1
    return c


# ---------------------------------------------------------------------------
# Study
# ---------------------------------------------------------------------------

def main():
    seg, labels, strata_idx = load_world()
    pred, geo, _ = load_predictors()
    resid = {m: resid_rank(pred[m], geo[m]) for m in pred}
    coast_flat = np.concatenate(strata_idx)
    stratum_of_pos = np.concatenate(
        [np.full(len(idx), i) for i, idx in enumerate(strata_idx)])
    n_seg = len(labels)

    t1_vecs = {m: rankdata(pred[m]) for m in pred}
    t2_vecs = {m: resid[m] for m in pred}   # already ranks
    eng1 = ShiftEngine(strata_idx, t1_vecs)
    eng2 = ShiftEngine(strata_idx, t2_vecs)
    names = sorted(pred)

    # effect ruler: rank-pct of the DGP-generating predictor
    rankpct = {"phys": (rankdata(pred["betweenness"]) - 0.5) / n_seg,
               "geo": (rankdata(geo["betweenness"]) - 0.5) / n_seg,
               "resid": (rankdata(resid["betweenness"]) - 0.5) / n_seg}
    dgp_weight = {"null": (None, "phys"),
                  "phys": (pred["betweenness"], "phys"),
                  "geo": (geo["betweenness"], "geo"),
                  "resid": (resid["betweenness"], "resid")}

    rng = np.random.default_rng(RNG_SEED)
    cells = []

    def run_cell(dgp, k, n_ev, clump):
        wvec, ruler = dgp_weight[dgp]
        trials = SPEC_TRIALS if dgp == "geo" else TRIALS
        fire1 = {t: 0 for t in TRANSFORMS}
        fire2 = {t: 0 for t in TRANSFORMS}
        eauc = []
        for _ in range(trials):
            c = event_counts(n_ev, n_seg, coast_flat, stratum_of_pos,
                             rng, wvec, k, clump=clump)
            ev_segs = np.repeat(np.arange(n_seg), c)
            eauc.append(float(rankpct[ruler][ev_segs].mean()))
            for t in TRANSFORMS:
                w = wtrans(c, t)
                o1, nl1 = eng1.obs_and_null(w, rng)
                if minp_from_engine(o1, nl1, names) < ALPHA:
                    fire1[t] += 1
                o2, nl2 = eng2.obs_and_null(w, rng)
                if minp_from_engine(o2, nl2, names) < ALPHA:
                    fire2[t] += 1
        cell = {"dgp": dgp, "k": k, "n_ev": n_ev, "clump": clump,
                "trials": trials,
                "event_auc_mean": round(float(np.mean(eauc)), 4),
                "tier1": {t: round(fire1[t] / trials, 3)
                          for t in TRANSFORMS},
                "tier2": {t: round(fire2[t] / trials, 3)
                          for t in TRANSFORMS}}
        cells.append(cell)
        print(f"{clump:7s} {dgp:5s} k={k} n={n_ev:3d} "
              f"eAUC={cell['event_auc_mean']:.3f}  "
              f"t1 {cell['tier1']}  t2 {cell['tier2']}", flush=True)

    for dgp in ["null", "phys", "geo", "resid"]:
        for k in ([0] if dgp == "null" else K_GRID):
            for n_ev in N_GRID:
                run_cell(dgp, k, n_ev, "matched")

    # robustness: harsher clumping than the real record exhibits
    for dgp, ks in [("null", [0]), ("phys", K_GRID), ("geo", [4, 8]),
                    ("resid", [4])]:
        for k in ks:
            for n_ev in [25, 35, 50, 65]:
                run_cell(dgp, k, n_ev, "harsh")

    report = {
        "purpose": ("v3 power study: event-level statistics on synthetic "
                    "site processes; frozen world, no real mask touched"),
        "seed": RNG_SEED, "b_draws": B_DRAWS, "alpha": ALPHA,
        "n_grid": N_GRID, "transforms": TRANSFORMS,
        "dgp": ("localities propto rank_pct^k of betweenness (phys), "
                "geo_betweenness (geo), resid betweenness (resid); "
                "n_loc=max(6,0.6*n_ev), Dirichlet(1)-multinomial, "
                "geometric(0.5) along-coast jitter clamped to stratum"),
        "real_record_anchor": {"clusters_r30": 35, "distinct_segments": 21,
                               "clusters_r50": 39,
                               "note": "counts only; free under Amendment 1"},
        "sha256_prediction_vectors": hashlib.sha256(
            (DATA / "prediction_vectors.json").read_bytes()).hexdigest(),
        "cells": cells,
    }
    out = DATA / "power_study_v3.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"-> {out}")


if __name__ == "__main__":
    main()
