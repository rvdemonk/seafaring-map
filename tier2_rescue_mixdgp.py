#!/usr/bin/env python3
"""Tier-2 power rescue: is the gate's gain an artifact of a one-mechanism DGP?

DESIGN WORK ONLY -- synthetic site processes on the frozen 499-segment
world. No real site record is read; no real site-vs-predictor statistic
is computed.

Every power artifact in this project generates events from betweenness
alone. Under that DGP the Tier-1 gate picks betweenness on 95.6% of
trials (data/tier2_rescue_stack.json), so the recommended rescue is
being measured in the most favourable world available to it: one where
the right mechanism is obvious. If the truth were a blend of the two
mechanisms, the gate would pick the wrong one more often and its
advantage over min-p would shrink -- possibly to nothing.

This script measures that. The DGP weight becomes the rank-average of
betweenness and access; k is re-tuned on the blend so the realized
event-AUC (on the blend's own rank-percentile ruler, the same
generating-vector convention the parent study uses) is again 0.750.
R0 (registered) and R2 (the recommendation) are then re-measured, with
their k = 0 size cells.

Output: data/tier2_rescue_mixdgp.json
"""

import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

from power_study_v3 import wtrans, B_DRAWS, ALPHA
from test_preregistered import load_world, load_predictors
from texture_k_check import event_counts_p
from tier2_rescue_screen import perm_p, minp, TEXTURE
from tier2_rescue_frontier import GammaEngine, resid_rank_lambda

DATA = Path(__file__).parent / "data"

RNG_SEED = 20260905
TRIALS = 4000
PROBE_TRIALS = 2000
CONFIRM_TRIALS = 5000
N_GRID = [45, 50, 55]
TRANSFORM = "capped3"
MECHS = ["betweenness", "access"]
K_LADDER = [round(2.0 + 0.25 * i, 2) for i in range(12)]
EAUC_TARGET, EAUC_TOL = 0.750, 0.005
VARIANTS = {"R0_registered": (0.0, "minp"), "R2_strat075_gate": (0.75, "gate")}
GAMMAS = sorted({v[0] for v in VARIANTS.values()})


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

    vecs = {}
    for m in pred:
        vecs[(1, m)] = as_score(pred[m])
        vecs[("L1.0", m)] = as_score(resid_rank_lambda(pred[m], geo[m], 1.0))
    eng = GammaEngine(strata_idx, vecs)

    # the blend: equal-weight rank average of the two physics mechanisms
    blend = rankdata(rankdata(pred["betweenness"]) + rankdata(pred["access"]))
    rankpct = (rankdata(blend) - 0.5) / n_seg

    def mean_eauc(k, n_ev, trials):
        acc = []
        for _ in range(trials):
            c = event_counts_p(n_ev, n_seg, coast_flat, stratum_of_pos, rng,
                               blend, k, TEXTURE["frac"], TEXTURE["geom_p"])
            acc.append(float(rankpct[np.repeat(np.arange(n_seg), c)].mean()))
        return float(np.mean(acc))

    ladder = []
    for k in K_LADDER:
        e = mean_eauc(k, 50, PROBE_TRIALS)
        ladder.append({"k": k, "event_auc_mean": round(e, 4)})
        print(f"  k={k:.2f} eAUC={e:.4f}", flush=True)
        if e >= EAUC_TARGET:
            break
    if len(ladder) < 2 or ladder[-1]["event_auc_mean"] < EAUC_TARGET:
        raise SystemExit("REFUSED: target eAUC not bracketed")
    lo, hi = ladder[-2], ladder[-1]
    span = hi["event_auc_mean"] - lo["event_auc_mean"]
    frac = 0.0 if span == 0 else (EAUC_TARGET - lo["event_auc_mean"]) / span
    k_star = round(lo["k"] + frac * (hi["k"] - lo["k"]), 4)
    conf = mean_eauc(k_star, 50, CONFIRM_TRIALS)
    print(f"k*={k_star} confirmed blend eAUC={conf:.4f} ({CONFIRM_TRIALS})")
    if abs(conf - EAUC_TARGET) > EAUC_TOL:
        raise SystemExit(f"REFUSED: k*={k_star} lands at {conf:.4f}")

    def run_cell(n_ev, dgp):
        fires = {v: 0 for v in VARIANTS}
        picks = 0
        eauc = []
        w = None if dgp == "null" else blend
        k = 0.0 if dgp == "null" else k_star
        for _ in range(TRIALS):
            c = event_counts_p(n_ev, n_seg, coast_flat, stratum_of_pos, rng,
                               w, k, TEXTURE["frac"], TEXTURE["geom_p"])
            eauc.append(float(rankpct[np.repeat(np.arange(n_seg), c)].mean()))
            res = eng.run_gamma(wtrans(c, TRANSFORM), rng, GAMMAS, B_DRAWS)
            for name, (g, comb) in VARIANTS.items():
                z2 = {m: (res[(("L1.0", m), g)]["obs"],
                          res[(("L1.0", m), g)]["null"]) for m in MECHS}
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
                    picks += int(MECHS[int(np.argmax(o1))] == "betweenness")
                    p = perm_p(o2[int(np.argmax(o1))],
                               n2[np.argmax(n1, axis=0),
                                  np.arange(n1.shape[1])], B_DRAWS)
                if p < ALPHA:
                    fires[name] += 1
        return {"dgp": dgp, "n_ev": n_ev, "trials": TRIALS,
                "event_auc_mean_blend_ruler": round(float(np.mean(eauc)), 4),
                "fire": {k_: round(v / TRIALS, 4) for k_, v in fires.items()},
                "gate_picked_betweenness": round(picks / TRIALS, 4)}

    cells = []
    for dgp, ns in [("blend", N_GRID), ("null", [55])]:
        for n_ev in ns:
            t0 = time.time()
            cells.append(run_cell(n_ev, dgp))
            c = cells[-1]
            print(f"{dgp:5s} n={n_ev} eAUC={c['event_auc_mean_blend_ruler']} "
                  f"{c['fire']} pick_bet={c['gate_picked_betweenness']} "
                  f"({time.time()-t0:.0f}s)")

    ph = {c["n_ev"]: c for c in cells if c["dgp"] == "blend"}
    se = lambda p: (p * (1 - p) / TRIALS) ** 0.5
    gain = {str(n): round(ph[n]["fire"]["R2_strat075_gate"]
                          - ph[n]["fire"]["R0_registered"], 4)
            for n in N_GRID}
    print("\nR2 - R0 gain under the blend DGP:", gain)

    report = {
        "purpose": ("Stress test of the recommended Tier-2 rescue against a "
                    "two-mechanism DGP. Every other power artifact generates "
                    "events from betweenness alone, where the Tier-1 gate "
                    "picks correctly 95.6% of the time; this measures the "
                    "gate's gain when the truth is a rank-average blend of "
                    "betweenness and access and the gate is genuinely "
                    "uncertain. Synthetic throughout."),
        "lineage": ["data/tier2_rescue_stack.json"],
        "seed": RNG_SEED, "trials": TRIALS, "b_draws": B_DRAWS,
        "alpha": ALPHA, "transform": TRANSFORM, "texture": TEXTURE,
        "dgp": ("localities propto rank_pct(blend)^k with blend = ranks of "
                "(rank(betweenness) + rank(access)); k re-tuned on the blend "
                "so realized event-AUC on the blend's own ruler is 0.750, "
                "the same generating-vector ruler convention as the parent "
                "study"),
        "tuning": {"ladder": ladder, "k_star": k_star,
                   "event_auc_confirmed": round(conf, 4),
                   "confirm_trials": CONFIRM_TRIALS},
        "variants": {k: {"gamma": v[0], "combine": v[1]}
                     for k, v in VARIANTS.items()},
        "cells": cells,
        "r2_minus_r0_gain": gain,
        "power_se": {str(n): {k: round(se(ph[n]["fire"][k]), 4)
                              for k in VARIANTS} for n in N_GRID},
        "sha256_prediction_vectors": hashlib.sha256(
            (DATA / "prediction_vectors.json").read_bytes()).hexdigest(),
    }
    out = DATA / "tier2_rescue_mixdgp.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"-> {out}")


if __name__ == "__main__":
    main()
