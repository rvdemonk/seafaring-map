#!/usr/bin/env python3
"""Referee F24: MEASURED harsh-texture power at eAUC ~ 0.75.

DESIGN WORK ONLY -- synthetic site processes on the frozen 499-segment
world, exactly as power_study_v3.py and power_study_v3_075.py. No real site
record is read; the only real inputs are the frozen predictor vectors
(hashed below) and published cluster COUNTS, free under Amendment 1.

The gap F24 names: the registration declares a minimum interesting effect of
event-AUC 0.75, but under the harsh texture it has never measured power AT
that effect. `power_study_v3_075.py` tunes k on the MATCHED texture and then
reports the harsh cells at that same k*, where they realize only eAUC 0.70
(data/power_study_v3_075.json). The parent grid's harsh rows top out at
0.7613. So Sec 8.3's harsh blank has to be filled by interpolating across
rows, and Sec 7.2's harsh figure at the declared minimum is an estimate.

This script closes it by applying the 0.75 study's method to the harsh
texture directly:

  Step 1  tune fractional k on the HARSH texture at n=50 until mean
          event_auc = 0.750 +- 0.005. That k*_harsh is the definition of
          the 0.75 rung under harsh clumping. (Under harsh clumping the
          same k buys less effect -- wider jitter smears events off the
          high-ranked localities -- so k*_harsh > the matched k* = 3.1907.)
  Step 2  power cells at k*_harsh: n in {50,55,60,65}, all four transforms,
          both tiers, plus a k=0 null-DGP calibration row at n=55.

Machinery is imported verbatim from power_study_v3.py; only the driver and
the tuning texture are new.

Output: data/power_study_v3_075_harsh.json + printed tables.
"""

import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

from test_preregistered import resid_rank, load_world, load_predictors
from power_study_v3 import (ShiftEngine, minp_from_engine, event_counts,
                            wtrans, B_DRAWS, ALPHA, TRANSFORMS)

DATA = Path(__file__).parent / "data"
# distinct from 20260809/10/11/12/13 (v2 calibration, parent study, drafting
# runs, the matched 0.75 study, the k-orthogonality check): a fresh stream so
# this measurement inherits no draw sequence from the rows it fills in.
RNG_SEED = 20260814
TRIALS = 1000
PROBE_TRIALS = 2000
CONFIRM_TRIALS = 5000
# harsh at k=4 realizes eAUC 0.719 and at k=8 realizes 0.762 in the parent
# grid, so the 0.75 rung sits high; ladder from 4.0 up.
K_LADDER = [round(4.0 + 0.25 * i, 2) for i in range(21)]   # 4.00 .. 9.00
EAUC_TARGET = 0.750
EAUC_TOL = 0.005
N_GRID = [50, 55, 60, 65]
TUNE_N = 50
CLUMP = "harsh"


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

    rankpct = (rankdata(pred["betweenness"]) - 0.5) / n_seg
    wvec = pred["betweenness"]

    rng = np.random.default_rng(RNG_SEED)

    def mean_eauc(k, n_ev, clump, trials):
        acc = []
        for _ in range(trials):
            c = event_counts(n_ev, n_seg, coast_flat, stratum_of_pos,
                             rng, wvec, k, clump=clump)
            acc.append(float(rankpct[np.repeat(np.arange(n_seg), c)].mean()))
        return float(np.mean(acc))

    # ---------------- Step 1: tune k on the HARSH texture ----------------
    print(f"tuning k at n={TUNE_N}, {CLUMP}, target eAUC={EAUC_TARGET}")
    ladder = []
    for k in K_LADDER:
        e = mean_eauc(k, TUNE_N, CLUMP, PROBE_TRIALS)
        ladder.append({"k": k, "event_auc_mean": round(e, 4)})
        print(f"  k={k:.2f}  eAUC={e:.4f}", flush=True)
        if e >= EAUC_TARGET:
            break

    if len(ladder) < 2 or ladder[-1]["event_auc_mean"] < EAUC_TARGET:
        raise SystemExit("REFUSED: target eAUC not bracketed by the k ladder")
    lo, hi = ladder[-2], ladder[-1]
    span = hi["event_auc_mean"] - lo["event_auc_mean"]
    frac = 0.0 if span == 0 else (EAUC_TARGET - lo["event_auc_mean"]) / span
    k_star = round(lo["k"] + frac * (hi["k"] - lo["k"]), 4)

    eauc_harsh = mean_eauc(k_star, TUNE_N, CLUMP, CONFIRM_TRIALS)
    print(f"k*_harsh={k_star}  confirmed harsh eAUC={eauc_harsh:.4f} "
          f"({CONFIRM_TRIALS} trials)")
    if abs(eauc_harsh - EAUC_TARGET) > EAUC_TOL:
        raise SystemExit(f"REFUSED: k*={k_star} lands at {eauc_harsh:.4f}, "
                         f"outside {EAUC_TARGET} +- {EAUC_TOL}")
    # reported for contrast only: the same k on the matched texture
    eauc_matched = mean_eauc(k_star, TUNE_N, "matched", CONFIRM_TRIALS)
    print(f"k*_harsh={k_star}  matched-texture eAUC at the same k="
          f"{eauc_matched:.4f} (contrast only, not the tuning target)")

    # ---------------- Step 2: power cells at k*_harsh --------------------
    cells = []

    def run_cell(k, n_ev, clump, dgp):
        fire1 = {t: 0 for t in TRANSFORMS}
        fire2 = {t: 0 for t in TRANSFORMS}
        eauc = []
        w_dgp = None if dgp == "null" else wvec
        for _ in range(TRIALS):
            c = event_counts(n_ev, n_seg, coast_flat, stratum_of_pos,
                             rng, w_dgp, k, clump=clump)
            ev_segs = np.repeat(np.arange(n_seg), c)
            eauc.append(float(rankpct[ev_segs].mean()))
            for t in TRANSFORMS:
                w = wtrans(c, t)
                o1, nl1 = eng1.obs_and_null(w, rng)
                if minp_from_engine(o1, nl1, names) < ALPHA:
                    fire1[t] += 1
                o2, nl2 = eng2.obs_and_null(w, rng)
                if minp_from_engine(o2, nl2, names) < ALPHA:
                    fire2[t] += 1
        cell = {"dgp": dgp, "k": k, "n_ev": n_ev, "clump": clump,
                "trials": TRIALS,
                "event_auc_mean": round(float(np.mean(eauc)), 4),
                "tier1": {t: round(fire1[t] / TRIALS, 3) for t in TRANSFORMS},
                "tier2": {t: round(fire2[t] / TRIALS, 3) for t in TRANSFORMS}}
        cells.append(cell)
        print(f"{clump:7s} {dgp:5s} k={k} n={n_ev:3d} "
              f"eAUC={cell['event_auc_mean']:.3f}  "
              f"t1 {cell['tier1']}  t2 {cell['tier2']}", flush=True)
        return cell

    for n_ev in N_GRID:
        run_cell(k_star, n_ev, CLUMP, "phys")

    null_cell = run_cell(0, 55, CLUMP, "null")
    null_ok = (0.03 <= null_cell["tier1"]["capped3"] <= 0.07
               and 0.03 <= null_cell["tier2"]["capped3"] <= 0.07)
    print(f"null calibration (capped3 in [0.03,0.07]): "
          f"{'PASS' if null_ok else 'FAIL'}")

    # the sentence Sec 8.3's harsh blank needs: smallest n whose Tier-2
    # capped3 power reaches 0.80
    reach = [c for c in cells if c["dgp"] == "phys"
             and c["tier2"]["capped3"] >= 0.80]
    n_at_80 = min((c["n_ev"] for c in reach), default=None)
    print(f"smallest n with tier2 capped3 >= 0.80 (harsh, eAUC 0.75): "
          f"{n_at_80 if n_at_80 else 'none in {50,55,60,65}'}")

    report = {
        "purpose": ("F24: measured (not interpolated) HARSH-texture "
                    "event-level power at mean event_auc ~ 0.75, the "
                    "declared minimum interesting effect; frozen world, "
                    "synthetic site process, no real mask touched"),
        "companion_studies": ["power_study_v3.py / data/power_study_v3.json",
                              "power_study_v3_075.py / "
                              "data/power_study_v3_075.json"],
        "seed": RNG_SEED,
        "seed_note": ("distinct from 20260809/10/11/12/13 used elsewhere so "
                      "this measurement shares no draw sequence with the "
                      "rows it fills in"),
        "b_draws": B_DRAWS, "alpha": ALPHA, "trials": TRIALS,
        "transforms": TRANSFORMS, "n_grid": N_GRID, "clump": CLUMP,
        "tuning": {"target_event_auc": EAUC_TARGET, "tol": EAUC_TOL,
                   "tune_n_ev": TUNE_N, "tune_clump": CLUMP,
                   "probe_trials": PROBE_TRIALS,
                   "confirm_trials": CONFIRM_TRIALS,
                   "ladder": ladder, "k_star_harsh": k_star,
                   "event_auc_harsh": round(eauc_harsh, 4),
                   "event_auc_matched_at_same_k": round(eauc_matched, 4),
                   "matched_k_star_for_reference": 3.1907,
                   "note": ("k is re-tuned ON the harsh texture here, "
                            "mirroring what power_study_v3_075.py did on "
                            "the matched texture; the harsh rows of that "
                            "study realize only 0.70 and cannot fill "
                            "Sec 8.3's harsh blank at the declared minimum")},
        "null_calibration": {"k": 0, "n_ev": 55, "clump": CLUMP,
                             "band": [0.03, 0.07], "pass": bool(null_ok),
                             "tier1_capped3": null_cell["tier1"]["capped3"],
                             "tier2_capped3": null_cell["tier2"]["capped3"]},
        "tier2_capped3_reaches_080_at_n": n_at_80,
        "sha256_prediction_vectors": hashlib.sha256(
            (DATA / "prediction_vectors.json").read_bytes()).hexdigest(),
        "cells": cells,
    }
    out = DATA / "power_study_v3_075_harsh.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"-> {out}")


if __name__ == "__main__":
    main()
