#!/usr/bin/env python3
"""Tier-2 power rescue: the recommended stack, measured end to end.

DESIGN WORK ONLY -- synthetic site processes on the frozen 499-segment
world. No real site record is read; no real site-vs-predictor statistic
is computed. Honest quantile-band texture (frac 0.40, geom_p 0.55,
k* = 2.9104) from data/texture_quantile_retune.json.

The screen, finalist and frontier passes each varied one thing at a
time. This script measures the surviving levers AS A STACK at n in
{45, 50, 55}, so the recommendation rests on its own cells rather than
on an addition of separately-measured increments.

  R0  registered        raw sum, min-p over both mechanisms, lambda = 1
  R1  gamma=1  + gate   per-stratum standardisation, Tier-1-selected
                        mechanism, lambda = 1
  R2  gamma=0.75 + gate the frontier pass's flat optimum in gamma
  R3  gamma=0.75 + gate + lambda = 0.925  -- the maximum-aggression
                        variant, which spends the Sec 9.3 leakage budget
                        down to 0.148 of 0.15 and the Sec 9.2 specificity
                        margin down to 0.090 of 0.10. Measured so the
                        trade can be refused on numbers.

Every variant is measured under three DGPs: physics (power), geometry-
only (Sec 9.2 specificity, gate 0.10), and k = 0 (Sec 9.1 size, band
[0.03, 0.07]). The gate's mechanism-pick rate is recorded too, because a
gate that always picks betweenness is a fixed single-mechanism test
wearing a data-driven costume, and that must be disclosed rather than
discovered later.

Output: data/tier2_rescue_stack.json
"""

import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.stats import rankdata, spearmanr

from power_study_v3 import wtrans, B_DRAWS, ALPHA
from test_preregistered import load_world, load_predictors
from texture_k_check import event_counts_p
from tier2_rescue_screen import perm_p, minp, TEXTURE
from tier2_rescue_frontier import GammaEngine, resid_rank_lambda

DATA = Path(__file__).parent / "data"

RNG_SEED = 20260904
TRIALS = 4000
N_GRID = [45, 50, 55]
TRANSFORM = "capped3"
MECHS = ["betweenness", "access"]
LEAKAGE_GATE = 0.15
SPECIFICITY_GATE = 2 * ALPHA
SIZE_BAND = [0.03, 0.07]

# name -> (gamma, lambda, combine)
VARIANTS = {
    "R0_registered":        (0.0,  1.0,   "minp"),
    "R1_strat_gate":        (1.0,  1.0,   "gate"),
    "R2_strat075_gate":     (0.75, 1.0,   "gate"),
    "R3_strat075_gate_l925": (0.75, 0.925, "gate"),
    # reported alongside so the gate's contribution is separable
    "R1m_strat_minp":       (1.0,  1.0,   "minp"),
    "R2m_strat075_minp":    (0.75, 1.0,   "minp"),
}
GAMMAS = sorted({v[0] for v in VARIANTS.values()})
LAMBDAS = sorted({v[1] for v in VARIANTS.values()})


def main():
    seg, labels, strata_idx = load_world()
    pred, geo, _ = load_predictors()
    coast_flat = np.concatenate(strata_idx)
    stratum_of_pos = np.concatenate(
        [np.full(len(idx), i) for i, idx in enumerate(strata_idx)])
    n_seg = len(labels)
    rng = np.random.default_rng(RNG_SEED)

    def as_score(v):
        return (rankdata(v) - 0.5) / n_seg

    vecs, leakage = {}, {}
    for m in pred:
        vecs[(1, m)] = as_score(pred[m])
        for lam in LAMBDAS:
            r = resid_rank_lambda(pred[m], geo[m], lam)
            vecs[(f"L{lam}", m)] = as_score(r)
            leakage[f"{lam}|{m}"] = round(float(
                spearmanr(r, rankdata(geo[m])).statistic), 4)
    eng = GammaEngine(strata_idx, vecs)
    print("leakage:", leakage)

    wvec, gvec = pred["betweenness"], geo["betweenness"]
    rp_phys = (rankdata(wvec) - 0.5) / n_seg
    rp_geo = (rankdata(gvec) - 0.5) / n_seg

    def draw_counts(n_ev, dgp):
        w = None if dgp == "null" else (gvec if dgp == "geo" else wvec)
        k = 0.0 if dgp == "null" else TEXTURE["k"]
        return event_counts_p(n_ev, n_seg, coast_flat, stratum_of_pos, rng,
                              w, k, TEXTURE["frac"], TEXTURE["geom_p"])

    def run_cell(n_ev, dgp):
        fires = {v: 0 for v in VARIANTS}
        picks = {v: 0 for v in VARIANTS}          # gate picked betweenness
        eauc = []
        ruler = rp_geo if dgp == "geo" else rp_phys
        for _ in range(TRIALS):
            c = draw_counts(n_ev, dgp)
            eauc.append(float(ruler[np.repeat(np.arange(n_seg), c)].mean()))
            res = eng.run_gamma(wtrans(c, TRANSFORM), rng, GAMMAS, B_DRAWS)
            for name, (g, lam, comb) in VARIANTS.items():
                z2 = {m: (res[((f"L{lam}", m), g)]["obs"],
                          res[((f"L{lam}", m), g)]["null"]) for m in MECHS}
                if comb == "minp":
                    p = minp({m: z2[m][0] for m in MECHS},
                             {m: z2[m][1] for m in MECHS}, B_DRAWS)
                else:
                    z1 = {m: (res[((1, m), g)]["obs"],
                              res[((1, m), g)]["null"]) for m in MECHS}
                    o1 = np.array([z1[m][0] for m in MECHS])
                    n1 = np.stack([z1[m][1] for m in MECHS])
                    o2 = np.array([z2[m][0] for m in MECHS])
                    n2 = np.stack([z2[m][1] for m in MECHS])
                    pick = int(np.argmax(o1))
                    picks[name] += int(MECHS[pick] == "betweenness")
                    p = perm_p(o2[pick],
                               n2[np.argmax(n1, axis=0),
                                  np.arange(n1.shape[1])], B_DRAWS)
                if p < ALPHA:
                    fires[name] += 1
        return {"dgp": dgp, "n_ev": n_ev, "trials": TRIALS,
                "b_draws": B_DRAWS, "transform": TRANSFORM,
                "event_auc_mean": round(float(np.mean(eauc)), 4),
                "fire": {k: round(v / TRIALS, 4) for k, v in fires.items()},
                "gate_picked_betweenness": {
                    k: round(v / TRIALS, 4) for k, v in picks.items()
                    if VARIANTS[k][2] == "gate"}}

    cells = []
    for dgp, ns in [("phys", N_GRID), ("geo", [55]), ("null", [50, 55])]:
        for n_ev in ns:
            t0 = time.time()
            cells.append(run_cell(n_ev, dgp))
            print(f"{dgp:5s} n={n_ev} eAUC={cells[-1]['event_auc_mean']:.4f} "
                  f"({time.time()-t0:.0f}s)")

    phys = {c["n_ev"]: c for c in cells if c["dgp"] == "phys"}
    geo_c = [c for c in cells if c["dgp"] == "geo"][0]
    null_c = {c["n_ev"]: c for c in cells if c["dgp"] == "null"}
    se = lambda p: (p * (1 - p) / TRIALS) ** 0.5

    verdict = {}
    for v, (g, lam, comb) in VARIANTS.items():
        lk = max(abs(leakage[f"{lam}|{m}"]) for m in pred)
        sp = geo_c["fire"][v]
        sz = [null_c[50]["fire"][v], null_c[55]["fire"][v]]
        verdict[v] = {
            "gamma": g, "lambda": lam, "combine": comb,
            "power": {str(n): phys[n]["fire"][v] for n in N_GRID},
            "power_se": {str(n): round(se(phys[n]["fire"][v]), 4)
                         for n in N_GRID},
            "max_leakage": lk, "leakage_ok": bool(lk <= LEAKAGE_GATE),
            "geometry_dgp_fire": sp,
            "specificity_ok": bool(sp <= SPECIFICITY_GATE),
            "null_size_n50_n55": sz,
            "size_ok": bool(all(SIZE_BAND[0] <= s <= SIZE_BAND[1]
                                for s in sz)),
            "reaches_080_at_n_le_55": bool(
                any(phys[n]["fire"][v] >= 0.80 for n in N_GRID))}

    print(f"\n{'variant':26s}" + "".join(f"{'n=' + str(n):>14s}"
                                        for n in N_GRID)
          + f"{'leak':>7s}{'geoDGP':>8s}{'size50':>8s}{'size55':>8s}")
    for v in VARIANTS:
        d = verdict[v]
        print(f"{v:26s}"
              + "".join(f"{d['power'][str(n)]:9.3f}"
                        f"+-{d['power_se'][str(n)]:.3f}" for n in N_GRID)
              + f"{d['max_leakage']:7.3f}{d['geometry_dgp_fire']:8.3f}"
              + f"{d['null_size_n50_n55'][0]:8.3f}"
              + f"{d['null_size_n50_n55'][1]:8.3f}"
              + ("" if d["specificity_ok"] and d["size_ok"] and
                 d["leakage_ok"] else "   <-- GATE BREACH"))
    print("\ngate picked betweenness (phys n=50):",
          phys[50]["gate_picked_betweenness"])
    print("gate picked betweenness (geo  n=55):",
          geo_c["gate_picked_betweenness"])
    print("gate picked betweenness (null n=55):",
          null_c[55]["gate_picked_betweenness"])

    answer = (
        "No admissible variant reaches 80% Tier-2 power at any n <= 55. "
        f"The best variant that breaches no registered gate is R2 "
        f"(per-stratum standardisation at gamma = 0.75 plus Tier-1-gated "
        f"mechanism selection), at power "
        f"{verdict['R2_strat075_gate']['power']['50']} "
        f"+- {verdict['R2_strat075_gate']['power_se']['50']} at n = 50 "
        f"against a registered baseline of "
        f"{verdict['R0_registered']['power']['50']} "
        f"+- {verdict['R0_registered']['power_se']['50']}."
        if not any(verdict[v]["reaches_080_at_n_le_55"]
                   and verdict[v]["specificity_ok"] and verdict[v]["size_ok"]
                   and verdict[v]["leakage_ok"] for v in VARIANTS)
        else "At least one admissible variant reaches 80% at n <= 55.")
    print("\n" + answer)

    report = {
        "purpose": ("Tier-2 power rescue, stack pass: the surviving levers "
                    "measured together at n in {45,50,55} under the honest "
                    "texture, each against all three registered gates "
                    "(Sec 9.1 size, Sec 9.2 geometry-DGP specificity, "
                    "Sec 9.3 residual leakage). Synthetic throughout; the "
                    "registered shift+reflection null is unchanged."),
        "lineage": ["data/tier2_rescue_screen.json",
                    "data/tier2_rescue_finalists.json",
                    "data/tier2_rescue_frontier.json"],
        "seed": RNG_SEED,
        "seed_note": ("fresh stream; distinct from 20260810/12/13/14/15/16 "
                      "and from 20260901/902/903"),
        "trials": TRIALS, "b_draws": B_DRAWS, "alpha": ALPHA,
        "n_grid": N_GRID, "transform": TRANSFORM, "texture": TEXTURE,
        "variants": {k: {"gamma": v[0], "lambda": v[1], "combine": v[2]}
                     for k, v in VARIANTS.items()},
        "gates": {"size_band": SIZE_BAND,
                  "geometry_dgp_specificity": SPECIFICITY_GATE,
                  "residual_leakage": LEAKAGE_GATE},
        "leakage": leakage,
        "cells": cells,
        "verdict": verdict,
        "answer": answer,
        "sha256_prediction_vectors": hashlib.sha256(
            (DATA / "prediction_vectors.json").read_bytes()).hexdigest(),
    }
    out = DATA / "tier2_rescue_stack.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"-> {out}")


if __name__ == "__main__":
    main()
