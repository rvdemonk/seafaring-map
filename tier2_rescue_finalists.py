#!/usr/bin/env python3
"""Tier-2 power rescue: finalist measurement.

DESIGN WORK ONLY -- synthetic site processes on the frozen 499-segment
world. No real site record is read and no real site-vs-predictor
statistic is computed. The real record enters only through the honest
quantile-band texture (frac 0.40, geom_p 0.55, k* = 2.9104) carried in
unchanged from data/texture_quantile_retune.json.

Screening (data/tier2_rescue_screen.json, n = 50, 2000 trials) killed
the rank-score family (every convex score and the normal/log scores lose
to the registered linear score) and both mechanism-pooling rules (sumz,
composite -- the residualized access vector is near-noise under a
betweenness-driven DGP, so pooling dilutes). Two statistic-side changes
survived, and one diagnostic bounded the whole family:

    linear|strat|minp   0.688      per-stratum standardisation
    linear|strat|gate   0.703      + Tier-1-selected mechanism
    linear|raw|minp     0.638      REGISTERED baseline
    linear|strat|bet_only 0.795    DIAGNOSTIC CEILING (the DGP's own
                                   mechanism, known in advance)

This script measures the survivors at n in {45, 50, 55} at high
precision, and adds the two directions screening could not reach:

  * NULL-SIDE, finer stratification. Each stratum's coast order is split
    into K contiguous blocks and the circular shift + reflection is
    applied within block. K = 1 is the registered null. Smaller blocks
    cut null variance (the clump cannot travel far) but also delete
    coarse-scale signal. Both effects are measured, and every K carries
    its own k=0 null-DGP size cell, because a finer null is a DIFFERENT
    null whose validity may not be assumed.

  * TIER-2 VECTOR, matched-bin residualization. The registered Tier-2
    vector is resid_rank: OLS of rank(phys) on rank(geo), residual
    re-ranked. The nonparametric matched alternative ("bin") ranks
    physics WITHIN deciles of the geometric twin -- the matched-pair
    idea in its highest-resolution form, adjusting for geometry without
    assuming the rank-rank relation is linear.

  * CONDITIONAL POWER under Tier-1 gatekeeping. P(Tier 2 fires),
    P(Tier 1 fires), P(both), P(Tier 2 | Tier 1) are recorded per
    procedure so that a hierarchical scheme can be costed honestly:
    the joint probability, not the conditional, is what a reader who
    wants both claims actually gets.

Output: data/tier2_rescue_finalists.json
"""

import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.stats import rankdata, spearmanr

from test_preregistered import resid_rank, load_world, load_predictors
from power_study_v3 import wtrans, B_DRAWS, ALPHA
from texture_k_check import event_counts_p
from tier2_rescue_screen import OrbitEngine, perm_p, minp, zify, TEXTURE

DATA = Path(__file__).parent / "data"

RNG_SEED = 20260902          # fresh stream, distinct from the screen (…901)
TRIALS = 4000                # MC SE ~ 0.0077 at p = 0.7
N_GRID = [45, 50, 55]
TRANSFORM = "capped3"
BLOCKS = [1, 2, 4]           # 1 = the registered within-stratum shift
FLAVOURS = ["ols", "bin"]    # Tier-2 residualization
AGGS = ["raw", "strat"]
COMBINES = ["minp", "gate", "bet_only"]
MECHS = ["betweenness", "access"]
N_BINS = 10                  # geometry deciles for the matched-bin residual


def bin_resid(phys, geo, n_bins=N_BINS):
    """Matched-bin residualization: rank of physics WITHIN bins of the
    geometric twin, expressed as a within-bin rank percentile so bins of
    unequal size stay comparable. The nonparametric analogue of
    resid_rank, and the matched-pair contrast at its finest resolution."""
    g = rankdata(geo)
    edges = np.quantile(g, np.linspace(0, 1, n_bins + 1)[1:-1])
    b = np.searchsorted(edges, g)
    out = np.empty(len(phys), dtype=float)
    for k in range(n_bins):
        m = b == k
        if m.sum() == 0:
            continue
        out[m] = (rankdata(phys[m]) - 0.5) / m.sum()
    return out


def block_index(strata_idx, k):
    """Split each stratum's coast-ordered index array into k contiguous
    blocks (as even as possible). k = 1 returns the strata unchanged."""
    if k == 1:
        return list(strata_idx)
    out = []
    for idx in strata_idx:
        out.extend(np.array_split(np.asarray(idx), k))
    return out


def procedures(res, agg, b):
    """Every (flavour, combine) p-value for one block setting, from one
    shared draw set; plus the Tier-1 minp used as the gatekeeper."""
    def z(tier, m):
        return zify(res[(tier, m)], agg, b)

    z1 = {m: z(1, m) for m in MECHS}
    o1 = np.array([z1[m][0] for m in MECHS])
    n1 = np.stack([z1[m][1] for m in MECHS])
    pick_obs = int(np.argmax(o1))
    pick_null = np.argmax(n1, axis=0)
    cols = np.arange(n1.shape[1])
    p_tier1 = minp({m: z1[m][0] for m in MECHS},
                   {m: z1[m][1] for m in MECHS}, b)

    out = {"tier1|minp": p_tier1}
    for fl in FLAVOURS:
        zz = {m: z(f"2{fl}", m) for m in MECHS}
        out[f"{fl}|minp"] = minp({m: zz[m][0] for m in MECHS},
                                 {m: zz[m][1] for m in MECHS}, b)
        o2 = np.array([zz[m][0] for m in MECHS])
        n2 = np.stack([zz[m][1] for m in MECHS])
        out[f"{fl}|gate"] = perm_p(o2[pick_obs], n2[pick_null, cols], b)
        out[f"{fl}|bet_only"] = perm_p(*zz["betweenness"], b)
    return out


def main():
    seg, labels, strata_idx = load_world()
    pred, geo, _ = load_predictors()
    coast_flat = np.concatenate(strata_idx)
    stratum_of_pos = np.concatenate(
        [np.full(len(idx), i) for i, idx in enumerate(strata_idx)])
    n_seg = len(labels)

    resid_ols = {m: np.asarray(resid_rank(pred[m], geo[m]), dtype=float)
                 for m in pred}
    resid_bin = {m: bin_resid(pred[m], geo[m]) for m in pred}

    # residual-leakage tripwire (Sec 9.3): |spearman(resid, rank(geo))| <= 0.15
    leakage = {}
    for m in pred:
        leakage[f"ols|{m}"] = round(float(
            spearmanr(resid_ols[m], rankdata(geo[m])).statistic), 4)
        leakage[f"bin|{m}"] = round(float(
            spearmanr(resid_bin[m], rankdata(geo[m])).statistic), 4)
    print("residual leakage spearman(resid, rank(geo)):", leakage)

    def as_score(v):
        return (rankdata(v) - 0.5) / n_seg          # linear score, the winner

    vectors = {}
    for m in pred:
        vectors[(1, m)] = as_score(pred[m])
        vectors[("2ols", m)] = as_score(resid_ols[m])
        vectors[("2bin", m)] = as_score(resid_bin[m])

    engines = {k: OrbitEngine(block_index(strata_idx, k), vectors)
               for k in BLOCKS}
    block_sizes = {k: [len(b) for b in block_index(strata_idx, k)]
                   for k in BLOCKS}
    print("block counts/sizes:",
          {k: (len(v), min(v), max(v)) for k, v in block_sizes.items()})

    wvec = pred["betweenness"]
    rankpct = (rankdata(wvec) - 0.5) / n_seg
    rng = np.random.default_rng(RNG_SEED)

    def run_cell(n_ev, dgp, transform=TRANSFORM, trials=TRIALS):
        names = [f"{fl}|K{k}|{a}|{c}"
                 for fl in FLAVOURS for k in BLOCKS
                 for a in AGGS for c in COMBINES]
        fire2 = {nm: 0 for nm in names}
        fire1 = {f"K{k}|{a}": 0 for k in BLOCKS for a in AGGS}
        joint = {nm: 0 for nm in names}
        eauc = []
        w_dgp = None if dgp == "null" else wvec
        kk = 0.0 if dgp == "null" else TEXTURE["k"]
        for _ in range(trials):
            c = event_counts_p(n_ev, n_seg, coast_flat, stratum_of_pos, rng,
                               w_dgp, kk, TEXTURE["frac"], TEXTURE["geom_p"])
            eauc.append(float(rankpct[np.repeat(np.arange(n_seg), c)].mean()))
            w = wtrans(c, transform)
            for k in BLOCKS:
                res = engines[k].run(w, rng, B_DRAWS)
                for a in AGGS:
                    ps = procedures(res, a, B_DRAWS)
                    t1 = ps["tier1|minp"] < ALPHA
                    if t1:
                        fire1[f"K{k}|{a}"] += 1
                    for fl in FLAVOURS:
                        for cb in COMBINES:
                            nm = f"{fl}|K{k}|{a}|{cb}"
                            hit = ps[f"{fl}|{cb}"] < ALPHA
                            if hit:
                                fire2[nm] += 1
                            if hit and t1:
                                joint[nm] += 1
        cell = {"dgp": dgp, "n_ev": n_ev, "trials": trials,
                "b_draws": B_DRAWS, "transform": transform,
                "event_auc_mean": round(float(np.mean(eauc)), 4),
                "tier1_fire": {k: round(v / trials, 4)
                               for k, v in fire1.items()},
                "tier2_fire": {k: round(v / trials, 4)
                               for k, v in fire2.items()},
                "joint_t1_and_t2": {k: round(v / trials, 4)
                                    for k, v in joint.items()},
                "tier2_given_tier1": {
                    nm: (round(joint[nm]
                               / fire1[f"K{nm.split('|')[1][1:]}"
                                       f"|{nm.split('|')[2]}"], 4)
                         if fire1[f"K{nm.split('|')[1][1:]}"
                                  f"|{nm.split('|')[2]}"] else None)
                    for nm in names}}
        return cell

    cells = []
    for n_ev in N_GRID:
        t0 = time.time()
        cells.append(run_cell(n_ev, "phys"))
        print(f"phys n={n_ev} eAUC={cells[-1]['event_auc_mean']} "
              f"({time.time()-t0:.0f}s)")
    for n_ev in [45, 55]:
        t0 = time.time()
        cells.append(run_cell(n_ev, "null"))
        print(f"null n={n_ev} ({time.time()-t0:.0f}s)")

    # transform sweep for the leading procedure family, at n = 50
    sweep = []
    for tr in ["binary", "linear", "capped3", "log1p"]:
        if tr == TRANSFORM:
            continue
        t0 = time.time()
        c = run_cell(50, "phys", transform=tr, trials=2000)
        sweep.append(c)
        print(f"transform {tr} n=50 ({time.time()-t0:.0f}s)")

    se = lambda p, t: (p * (1 - p) / t) ** 0.5
    phys = {c["n_ev"]: c for c in cells if c["dgp"] == "phys"}
    null = {c["n_ev"]: c for c in cells if c["dgp"] == "null"}

    print(f"\n{'procedure':30s} " + "".join(f"{'n=' + str(n):>16s}"
                                           for n in N_GRID)
          + f"{'size n=45':>12s}{'size n=55':>12s}")
    order = sorted(phys[50]["tier2_fire"],
                   key=lambda k: -phys[50]["tier2_fire"][k])
    for nm in order:
        row = "".join(f"{phys[n]['tier2_fire'][nm]:10.3f}"
                      f"+-{se(phys[n]['tier2_fire'][nm], TRIALS):.3f}"
                      for n in N_GRID)
        print(f"{nm:30s} {row}"
              f"{null[45]['tier2_fire'][nm]:12.3f}"
              f"{null[55]['tier2_fire'][nm]:12.3f}")

    report = {
        "purpose": ("Tier-2 power rescue, finalist pass: the two surviving "
                    "statistic-side changes (per-stratum standardisation, "
                    "Tier-1-gated mechanism selection) crossed with a "
                    "finer-stratified null (K blocks per stratum) and a "
                    "matched-bin Tier-2 residualization, at n in {45,50,55} "
                    "under the honest quantile-band texture at the declared "
                    "minimum interesting effect. Synthetic throughout."),
        "screen": "data/tier2_rescue_screen.json",
        "seed": RNG_SEED,
        "seed_note": ("fresh stream; no shared draw sequence with "
                      "20260810/12/13/14/15/16 or the screen's 20260901"),
        "trials": TRIALS, "b_draws": B_DRAWS, "alpha": ALPHA,
        "n_grid": N_GRID, "transform": TRANSFORM,
        "blocks": BLOCKS, "block_sizes": {str(k): v
                                          for k, v in block_sizes.items()},
        "flavours": {"ols": "registered resid_rank (OLS on rank(geo))",
                     "bin": f"rank of physics within {N_BINS} deciles of "
                            f"rank(geo); matched-pair residualization"},
        "residual_leakage": leakage,
        "leakage_gate": 0.15,
        "texture": TEXTURE,
        "bet_only_note": ("DIAGNOSTIC CEILING, not registrable: tests the "
                          "DGP's own generating mechanism."),
        "block_validity_note": ("K > 1 is a different null and its size is "
                                "measured here, not assumed. A finer null "
                                "also conditions away coarse-scale signal."),
        "mc_se_note": f"binomial SE at {TRIALS} trials; 0.0077 at p = 0.7",
        "cells": cells,
        "transform_sweep": sweep,
        "sha256_prediction_vectors": hashlib.sha256(
            (DATA / "prediction_vectors.json").read_bytes()).hexdigest(),
    }
    out = DATA / "tier2_rescue_finalists.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"-> {out}")


if __name__ == "__main__":
    main()
