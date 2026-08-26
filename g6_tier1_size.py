#!/usr/bin/env python3
"""Referee G6: the Tier-1 arm of the Sec 9.1 size tripwire, at gamma = 1.

DESIGN WORK ONLY -- synthetic site processes on the frozen 499-segment
world under the k = 0 NULL DGP. No real site record is read; no real
site-vs-predictor statistic is computed. The real record enters only
through the primary texture parameters (frac 0.40, geom_p 0.55), which
were tuned at k = 0 against published anchor COUNTS and are free under
Amendment 1.

THE GAP G6 FOUND. Sec 9.1 is a freeze-blocking tripwire: the null fire
rate must lie in [0.03, 0.07] at alpha = 0.05. Every cell it cites for
the standardised statistic is a TIER-2 cell (R0 and R1 at n = 50/55 in
data/tier2_rescue_stack.json, extended in data/tier2_rescue_frontier.json).
Sec 5.2 makes the per-stratum standardised statistic "the statistic at
BOTH tiers", so the Tier-1 min-p combination will run over standardised
inputs whose size has never been measured -- and Sec 13.17's concession
covers Tier-1 POWER under gamma = 1, not Tier-1 SIZE. Size is the arm
that blocks the freeze.

WHAT IS MEASURED HERE. Both tiers, exactly as registered, on the same
draws (Sec 5.1's shared-draw amendment):

  Tier 1  z = raw physics ranks, gamma = 1, min-p over
          {betweenness, access} calibrated against the per-draw minimum
          (Sec 5.3) -- the registered Tier-1 procedure.
  Tier 2  z = rank-residualized physics (lambda = 1), gamma = 1, read at
          the mechanism Tier 1 selects, selection recomputed inside every
          null draw -- the registered Tier-2 procedure ("R1").

The Tier-2 arm is re-measured rather than assumed from the stack pass:
it is a free by-product of the shared draws, it extends the Tier-2 cells
to n = 65 (the Sec 8.2 branch threshold, previously unmeasured for size),
and an independent seed on an already-measured arm is the cheapest
available check that the harness reproduces.

Output: data/g6_tier1_size.json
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

RNG_SEED = 20260910          # fresh stream; no lineage with 20260809-16 or
                             # 20260901-905 (verified absent from data/ and *.py)
TRIALS = 4000                # MC SE ~ 0.0034 at p = 0.05
N_GRID = [50, 55, 65]
TRANSFORM = "capped3"
MECHS = ["betweenness", "access"]
GAMMA = 1.0                  # the registered aggregation exponent (Sec 5.2)
LAMBDA = 1.0                 # the registered residualization (Sec 5)
SIZE_BAND = [0.03, 0.07]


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

    # Tier-1 vectors keyed (1, m); Tier-2 vectors keyed ("L1.0", m). One
    # engine over both so run_gamma draws (u, r) ONCE per stratum per trial
    # and every tier/mechanism series is read off the same permutation --
    # Sec 5.1's shared-draw amendment, which is what makes the Sec 5.3 gate
    # coherent inside a null draw.
    vecs = {}
    for m in pred:
        vecs[(1, m)] = as_score(pred[m])
        vecs[(f"L{LAMBDA}", m)] = as_score(
            resid_rank_lambda(pred[m], geo[m], LAMBDA))
    eng = GammaEngine(strata_idx, vecs)

    def run_cell(n_ev):
        fire1 = fire2 = picks = 0
        for _ in range(TRIALS):
            # k = 0, weight = None: the null DGP. The predictor is absent
            # from the generating process entirely.
            c = event_counts_p(n_ev, n_seg, coast_flat, stratum_of_pos, rng,
                               None, 0.0, TEXTURE["frac"], TEXTURE["geom_p"])
            res = eng.run_gamma(wtrans(c, TRANSFORM), rng, [GAMMA], B_DRAWS)
            z1 = {m: res[((1, m), GAMMA)] for m in MECHS}
            z2 = {m: res[((f"L{LAMBDA}", m), GAMMA)] for m in MECHS}

            p1 = minp({m: z1[m]["obs"] for m in MECHS},
                      {m: z1[m]["null"] for m in MECHS}, B_DRAWS)

            o1 = np.array([z1[m]["obs"] for m in MECHS])
            n1 = np.stack([z1[m]["null"] for m in MECHS])
            o2 = np.array([z2[m]["obs"] for m in MECHS])
            n2 = np.stack([z2[m]["null"] for m in MECHS])
            pick = int(np.argmax(o1))
            picks += int(MECHS[pick] == "betweenness")
            p2 = perm_p(o2[pick],
                        n2[np.argmax(n1, axis=0), np.arange(n1.shape[1])],
                        B_DRAWS)

            fire1 += p1 < ALPHA
            fire2 += p2 < ALPHA
        se = lambda p: round((p * (1 - p) / TRIALS) ** 0.5, 4)
        s1, s2 = fire1 / TRIALS, fire2 / TRIALS
        return {"dgp": "null", "n_ev": n_ev, "trials": TRIALS,
                "b_draws": B_DRAWS, "alpha": ALPHA, "transform": TRANSFORM,
                "gamma": GAMMA, "lambda": LAMBDA,
                "tier1_minp_size": round(s1, 4), "tier1_se": se(s1),
                "tier1_in_band": bool(SIZE_BAND[0] <= s1 <= SIZE_BAND[1]),
                "tier2_gate_size": round(s2, 4), "tier2_se": se(s2),
                "tier2_in_band": bool(SIZE_BAND[0] <= s2 <= SIZE_BAND[1]),
                "gate_picked_betweenness": round(picks / TRIALS, 4)}

    cells = []
    print(f"Sec 9.1 size, k=0 null DGP, texture "
          f"({TEXTURE['frac']}, {TEXTURE['geom_p']}), gamma={GAMMA}, "
          f"{TRIALS} trials, B={B_DRAWS}, seed {RNG_SEED}")
    print(f"{'n':>5s}{'tier1':>10s}{'se':>8s}{'tier2':>10s}{'se':>8s}"
          f"{'gate_bet':>10s}")
    for n_ev in N_GRID:
        t0 = time.time()
        c = run_cell(n_ev)
        cells.append(c)
        print(f"{n_ev:5d}{c['tier1_minp_size']:10.4f}{c['tier1_se']:8.4f}"
              f"{c['tier2_gate_size']:10.4f}{c['tier2_se']:8.4f}"
              f"{c['gate_picked_betweenness']:10.4f}"
              + ("" if c["tier1_in_band"] and c["tier2_in_band"]
                 else "   <-- OUTSIDE THE SEC 9.1 BAND")
              + f"   ({time.time() - t0:.0f}s)", flush=True)

    breaches = [f"tier{t} n={c['n_ev']} "
                f"{c[f'tier{t}_' + ('minp' if t == 1 else 'gate') + '_size']}"
                for c in cells for t in (1, 2)
                if not c[f"tier{t}_in_band"]]
    all_ok = not breaches
    verdict = (
        f"Sec 9.1 size tripwire: all {2 * len(N_GRID)} cells "
        f"(Tier 1 and Tier 2, n in {N_GRID}) lie inside {SIZE_BAND} at "
        f"alpha = {ALPHA}. The Tier-1 arm at gamma = 1 -- the arm G6 found "
        f"unmeasured, and the arm that blocks the freeze -- is now measured "
        f"and passes: "
        + ", ".join(f"n={c['n_ev']} {c['tier1_minp_size']:.4f}"
                    for c in cells)
        + ". The min-p combination over per-stratum standardised inputs is "
          "therefore calibrated, not merely argued to be exact."
        if all_ok else
        "SEC 9.1 BREACH -- THE FREEZE IS BLOCKED. Outside "
        f"{SIZE_BAND}: " + "; ".join(breaches))
    print("\n" + verdict)

    report = {
        "purpose": ("Referee G6: the Tier-1 arm of the Sec 9.1 null-DGP size "
                    "tripwire, measured for the REGISTERED procedure "
                    "(per-stratum standardised statistic at gamma = 1, min-p "
                    "over both mechanisms). Sec 9.1's existing standardised "
                    "cells are Tier-2 only; Sec 13.17 concedes the gap for "
                    "Tier-1 power but not for Tier-1 size, and size is the "
                    "arm that blocks the freeze. The Tier-2 arm is measured "
                    "on the same draws, which extends it to n = 65 and "
                    "reproduces the stack pass on an independent seed. "
                    "Synthetic throughout; the registered shift+reflection "
                    "null is unchanged."),
        "lineage": ["data/tier2_rescue_stack.json",
                    "data/tier2_rescue_frontier.json",
                    "data/texture_quantile_retune.json"],
        "registers": {
            "tier1": ("z = raw physics ranks; gamma = 1 per-stratum "
                      "standardisation (Sec 5.2); min-p over "
                      "{betweenness, access} calibrated against the per-draw "
                      "minimum (Sec 5.3)"),
            "tier2": ("z = rank-residualized physics at lambda = 1; gamma = 1; "
                      "read at the mechanism Tier 1 selects, selection "
                      "recomputed inside every null draw (Sec 5.3), ties to "
                      "betweenness"),
            "shared_draws": ("one (lag, reflection) draw per stratum per "
                             "trial, used by both tiers and both mechanisms "
                             "(Sec 5.1 as amended)")},
        "dgp": {"name": "k = 0 null", "k": 0.0, "weight": None,
                "note": ("localities drawn uniformly over coast positions; "
                         "the predictor is absent from the generating "
                         "process, so any rejection is a type-I error")},
        "seed": RNG_SEED,
        "seed_note": ("fresh stream; distinct from 20260809/810/812/813/814/"
                      "815/816 and from 20260901/902/903/904/905, verified "
                      "absent from data/*.json and *.py before use"),
        "trials": TRIALS, "b_draws": B_DRAWS, "alpha": ALPHA,
        "n_grid": N_GRID, "transform": TRANSFORM,
        "gamma": GAMMA, "lambda": LAMBDA,
        "texture": dict(TEXTURE, k_used_here=0.0,
                        k_note=("TEXTURE['k'] = 2.9104 is the physics-DGP "
                                "calibration that puts eAUC on the declared "
                                "0.750 rung; it is NOT used here -- the null "
                                "DGP runs at k = 0")),
        "gates": {"size_band": SIZE_BAND},
        "cells": cells,
        "all_cells_in_band": bool(all_ok),
        "breaches": breaches,
        "VERDICT": verdict,
        "sha256_prediction_vectors": hashlib.sha256(
            (DATA / "prediction_vectors.json").read_bytes()).hexdigest(),
        "sha256_segments": hashlib.sha256(
            (DATA / "segments.npz").read_bytes()).hexdigest(),
    }
    out = DATA / "g6_tier1_size.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"-> {out}")


if __name__ == "__main__":
    main()
