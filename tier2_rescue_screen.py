#!/usr/bin/env python3
"""Tier-2 power rescue: screening measurement over statistic-side variants.

DESIGN WORK ONLY -- synthetic site processes on the frozen 499-segment
world, exactly as power_study_v3.py / power_075_n70_80.py. No real site
record is read and no real site-vs-predictor statistic is computed. The
real record enters only through the honest texture parameters
(frac 0.40, geom_p 0.55) carried in unchanged from
data/texture_quantile_retune.json, which were themselves tuned at k=0
against published anchor COUNTS (free under Amendment 1).

THE PROBLEM. At the registered quantile-band texture and the declared
minimum interesting effect (event-AUC 0.750), Tier-2 capped3 power is
.611 / .692 / .745 / .750 / .783 / .834 at n = 50/55/60/65/70/80
(data/texture_quantile_retune.json + data/power_075_n70_80.json). The
80% crossing sits near n = 74; the realistic record ceiling is n ~ 45-52.

WHAT IS VARIED. Everything here is a change to the STATISTIC, not to
the null and not to the declared effect. The within-stratum circular
shift + reflection null is untouched, so every variant is an exact
randomization test by construction: the statistic is a fixed function
of the shifted weight vector, and the standardising constants are
functions of the orbit (hence invariant under the group). Validity is
nevertheless MEASURED, not asserted -- every variant gets a k=0
null-DGP size cell.

  score s(u), u = (rank(z)-0.5)/499 : linear (registered), u^2, u^3,
      u^4, normal scores Phi^-1(u), log(u), and a top-decile indicator.
      T = sum_j w_j * s(u_j). Affine changes of s are no-ops because
      sum_j w_j is shift-invariant, so scale/offset are irrelevant.

  agg  : "raw"   T = sum_s T_s                (registered)
         "strat" T = sum_s (T_s - mu_s)/sd_s  (per-stratum standardised
                 against that stratum's own exact 2L-point shift orbit)

  combine over the two mechanisms:
         "minp"      registered min-p over {betweenness, access}
         "sumz"      sum of the two exactly-standardised statistics
         "composite" one vector only: ranks of (rank_bet + rank_acc)
         "gate"      per draw, take the mechanism Tier 1 prefers and
                     read Tier 2 there. Selection is recomputed inside
                     every null draw (tiers share draws), so the whole
                     select-then-test procedure is what gets permuted.
         "bet_only"  DIAGNOSTIC ONLY, not a candidate: the DGP's own
                     mechanism. Upper bound on what any combination
                     rule can recover.

Output: data/tier2_rescue_screen.json
"""

import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.stats import rankdata, norm

from test_preregistered import resid_rank, load_world, load_predictors
from power_study_v3 import wtrans, B_DRAWS, ALPHA
from texture_k_check import event_counts_p

DATA = Path(__file__).parent / "data"

RNG_SEED = 20260901          # fresh stream; no lineage with 20260810-16
TRIALS = 2000               # MC SE ~ 0.011 at p = 0.7
N_SCREEN = 50                # the decision-relevant n
TRANSFORM = "capped3"        # registered weight transform

# honest texture, carried in unchanged
TEXTURE = {"frac": 0.40, "geom_p": 0.55, "k": 2.9104,
           "source": "data/texture_quantile_retune.json",
           "convention": "quantile-band (record is a typical draw)"}

SCORES = ["linear", "sq", "cube", "quart", "normal", "log", "top10"]
AGGS = ["raw", "strat"]
COMBINES = ["minp", "sumz", "composite", "gate", "bet_only"]


def score_vec(u, kind):
    if kind == "linear":
        return u
    if kind == "sq":
        return u ** 2
    if kind == "cube":
        return u ** 3
    if kind == "quart":
        return u ** 4
    if kind == "normal":
        return norm.ppf(u)
    if kind == "log":
        return np.log(u)
    if kind == "top10":
        return (u > 0.9).astype(float)
    raise ValueError(kind)


class OrbitEngine:
    """Per stratum, per keyed vector: the full 2L x L shift+reflection
    orbit matrix, so T at every (lag, reflection) is one matvec and the
    orbit's exact mean and variance are free."""

    def __init__(self, strata_idx, vectors):
        self.strata_idx = strata_idx
        self.keys = list(vectors)
        self.mats = []
        for idx in strata_idx:
            L = len(idx)
            j = np.arange(L)
            fwd = (j[None, :] - j[:, None]) % L
            per = {}
            for k in self.keys:
                r = np.asarray(vectors[k], dtype=float)[idx]
                M = np.empty((2 * L, L))
                M[:L] = r[fwd]
                M[L:] = r[fwd][:, ::-1]
                per[k] = M
            self.mats.append(per)

    def run(self, w, rng, b=B_DRAWS):
        """Returns, per key: obs_raw, null_raw (b,), obs_strat,
        null_strat (b,), mu_tot, var_tot (exact orbit moments of the raw
        aggregate), n_valid (strata with non-degenerate orbit).
        Draws are shared across every key -- both mechanisms and both
        tiers see the identical (lag, reflection) realisation, which is
        what makes the 'gate' variant a coherent single procedure."""
        out = {k: {"obs_raw": 0.0, "null_raw": np.zeros(b),
                   "obs_strat": 0.0, "null_strat": np.zeros(b),
                   "mu_tot": 0.0, "var_tot": 0.0, "n_valid": 0}
               for k in self.keys}
        for si, idx in enumerate(self.strata_idx):
            ws = w[idx]
            L = len(idx)
            draws = rng.integers(2 * L, size=b)
            for k in self.keys:
                t = self.mats[si][k] @ ws
                mu = float(t.mean())
                var = float(t.var())
                o = out[k]
                o["obs_raw"] += t[0]
                o["null_raw"] += t[draws]
                o["mu_tot"] += mu
                o["var_tot"] += var
                if var > 1e-12:
                    sd = np.sqrt(var)
                    o["obs_strat"] += (t[0] - mu) / sd
                    o["null_strat"] += (t[draws] - mu) / sd
                    o["n_valid"] += 1
        return out


def perm_p(obs, null, b):
    return float((1 + (null >= obs).sum()) / (1 + b))


def minp(obs_by_m, null_by_m, b):
    """v2/v3 min-p, calibrated against the per-draw minimum."""
    ms = sorted(obs_by_m)
    p_obs = min(perm_p(obs_by_m[m], null_by_m[m], b) for m in ms)
    p_perm = [(1 + np.argsort(np.argsort(-null_by_m[m]))) / (1 + b) for m in ms]
    p_min_perm = np.minimum.reduce(p_perm)
    return float((1 + (p_min_perm <= p_obs).sum()) / (1 + b))


def zify(rec, agg, b):
    """Standardised (obs, null) for one key under one aggregation, using
    the EXACT orbit moments -- no estimation noise enters the scale."""
    if agg == "raw":
        sd = np.sqrt(rec["var_tot"]) if rec["var_tot"] > 1e-12 else 1.0
        return (rec["obs_raw"] - rec["mu_tot"]) / sd, \
               (rec["null_raw"] - rec["mu_tot"]) / sd
    sd = np.sqrt(rec["n_valid"]) if rec["n_valid"] else 1.0
    return rec["obs_strat"] / sd, rec["null_strat"] / sd


def pvals_for_trial(res, score, agg, b):
    """All combine rules for one (score, agg), from one shared draw set."""
    def key(tier, mech):
        return (tier, mech, score)

    out = {}
    mechs = ["betweenness", "access"]

    obs_r = {m: res[key(2, m)]["obs_raw"] for m in mechs}
    nul_r = {m: res[key(2, m)]["null_raw"] for m in mechs}
    obs_s = {m: res[key(2, m)]["obs_strat"] for m in mechs}
    nul_s = {m: res[key(2, m)]["null_strat"] for m in mechs}
    if agg == "raw":
        out["minp"] = minp(obs_r, nul_r, b)
    else:
        out["minp"] = minp(obs_s, nul_s, b)

    zs = {m: zify(res[key(2, m)], agg, b) for m in mechs}
    o_sum = sum(zs[m][0] for m in mechs)
    n_sum = sum(zs[m][1] for m in mechs)
    out["sumz"] = perm_p(o_sum, n_sum, b)

    o, n = zify(res[key(2, "composite")], agg, b)
    out["composite"] = perm_p(o, n, b)

    o, n = zs["betweenness"]
    out["bet_only"] = perm_p(o, n, b)

    # gate: Tier-1 picks the mechanism, inside every draw
    z1 = {m: zify(res[key(1, m)], agg, b) for m in mechs}
    o1 = np.array([z1[m][0] for m in mechs])
    n1 = np.stack([z1[m][1] for m in mechs])          # (2, b)
    pick_obs = int(np.argmax(o1))
    pick_null = np.argmax(n1, axis=0)                 # (b,)
    o2 = np.array([zs[m][0] for m in mechs])
    n2 = np.stack([zs[m][1] for m in mechs])
    out["gate"] = perm_p(o2[pick_obs], n2[pick_null, np.arange(n1.shape[1])],
                         b)
    return out


def build_vectors(pred, geo, n_seg):
    """Keyed score vectors: (tier, mechanism, score) -> full-length vector."""
    resid = {m: resid_rank(pred[m], geo[m]) for m in pred}
    base = {}
    for m in pred:
        base[(1, m)] = rankdata(pred[m])
        base[(2, m)] = np.asarray(resid[m], dtype=float)
    base[(1, "composite")] = rankdata(rankdata(pred["betweenness"])
                                      + rankdata(pred["access"]))
    base[(2, "composite")] = rankdata(np.asarray(resid["betweenness"])
                                      + np.asarray(resid["access"]))
    vecs = {}
    for (tier, m), v in base.items():
        u = (rankdata(v) - 0.5) / n_seg
        for s in SCORES:
            vecs[(tier, m, s)] = score_vec(u, s)
    return vecs, resid


def run_cell(engine, n_ev, dgp, wvec, rankpct, coast_flat, stratum_of_pos,
             n_seg, rng, trials, b=B_DRAWS, transform=TRANSFORM):
    fires = {(s, a, c): 0 for s in SCORES for a in AGGS for c in COMBINES}
    eauc = []
    w_dgp = None if dgp == "null" else wvec
    k = 0.0 if dgp == "null" else TEXTURE["k"]
    for _ in range(trials):
        c = event_counts_p(n_ev, n_seg, coast_flat, stratum_of_pos, rng,
                           w_dgp, k, TEXTURE["frac"], TEXTURE["geom_p"])
        eauc.append(float(rankpct[np.repeat(np.arange(n_seg), c)].mean()))
        w = wtrans(c, transform)
        res = engine.run(w, rng, b)
        for s in SCORES:
            for a in AGGS:
                ps = pvals_for_trial(res, s, a, b)
                for comb, p in ps.items():
                    if p < ALPHA:
                        fires[(s, a, comb)] += 1
    return {"dgp": dgp, "n_ev": n_ev, "trials": trials, "b_draws": b,
            "transform": transform,
            "event_auc_mean": round(float(np.mean(eauc)), 4),
            "rates": {f"{s}|{a}|{c}": round(fires[(s, a, c)] / trials, 4)
                      for s in SCORES for a in AGGS for c in COMBINES}}


def main():
    seg, labels, strata_idx = load_world()
    pred, geo, _ = load_predictors()
    coast_flat = np.concatenate(strata_idx)
    stratum_of_pos = np.concatenate(
        [np.full(len(idx), i) for i, idx in enumerate(strata_idx)])
    n_seg = len(labels)

    vecs, resid = build_vectors(pred, geo, n_seg)
    engine = OrbitEngine(strata_idx, vecs)
    wvec = pred["betweenness"]
    rankpct = (rankdata(wvec) - 0.5) / n_seg

    rng = np.random.default_rng(RNG_SEED)
    cells = []

    t0 = time.time()
    print(f"screening at n={N_SCREEN}, {TRIALS} trials, B={B_DRAWS}")
    cells.append(run_cell(engine, N_SCREEN, "phys", wvec, rankpct, coast_flat,
                          stratum_of_pos, n_seg, rng, TRIALS))
    print(f"  phys cell done in {time.time()-t0:.0f}s "
          f"(eAUC {cells[-1]['event_auc_mean']})")
    t0 = time.time()
    cells.append(run_cell(engine, N_SCREEN, "null", wvec, rankpct, coast_flat,
                          stratum_of_pos, n_seg, rng, TRIALS))
    print(f"  null cell done in {time.time()-t0:.0f}s")

    power = cells[0]["rates"]
    size = cells[1]["rates"]
    se = lambda p: (p * (1 - p) / TRIALS) ** 0.5

    rows = sorted(power, key=lambda k: -power[k])
    print(f"\n{'variant':34s} {'power':>7s} {'+-':>6s} {'size':>7s} {'+-':>6s}")
    for k in rows:
        print(f"{k:34s} {power[k]:7.3f} {se(power[k]):6.3f} "
              f"{size[k]:7.3f} {se(size[k]):6.3f}")

    baseline = power["linear|raw|minp"]
    print(f"\nregistered baseline (linear|raw|minp) = {baseline:.3f} "
          f"+- {se(baseline):.3f}; prior artifact reads 0.611 at this cell")

    report = {
        "purpose": ("Tier-2 power rescue, screening pass: statistic-side "
                    "variants (rank score function, per-stratum "
                    "standardisation, mechanism combination) measured at "
                    "n = 50 under the honest quantile-band texture at the "
                    "declared minimum interesting effect. Synthetic "
                    "throughout; the registered shift+reflection null is "
                    "unchanged, and every variant carries a k=0 size cell."),
        "seed": RNG_SEED,
        "seed_note": ("fresh stream; no shared draw sequence with "
                      "20260810/12/13/14/15/16"),
        "trials": TRIALS, "b_draws": B_DRAWS, "alpha": ALPHA,
        "n_screen": N_SCREEN, "transform": TRANSFORM,
        "texture": TEXTURE,
        "scores": SCORES, "aggs": AGGS, "combines": COMBINES,
        "bet_only_note": ("bet_only is a DIAGNOSTIC upper bound, not a "
                          "candidate: it tests the DGP's own generating "
                          "mechanism and so cannot be registered."),
        "mc_se_note": f"binomial SE at {TRIALS} trials; ~0.019 near p = 0.6",
        "cells": cells,
        "sha256_prediction_vectors": hashlib.sha256(
            (DATA / "prediction_vectors.json").read_bytes()).hexdigest(),
    }
    out = DATA / "tier2_rescue_screen.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"-> {out}")


if __name__ == "__main__":
    main()
