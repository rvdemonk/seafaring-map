#!/usr/bin/env python3
"""Pre-registration v3, seal prerequisite 2: MEASURED power at eAUC ~ 0.75.

DESIGN WORK ONLY -- synthetic site processes on the frozen 499-segment
world, exactly as power_study_v3.py. No real site record is read here;
the only real inputs are the frozen predictor vectors (hashed below) and
published cluster COUNTS, free under Amendment 1.

power_study_v3.py measured the physics DGP at k=2 (mean event_auc 0.703,
matched texture) and k=4 (0.769). PREREGISTRATION_v3.md Sec 7.2 quotes
power at eAUC ~ 0.75 by interpolating between those rows. This script
replaces the interpolation with a measurement:

  Step 1  tune fractional k on the MATCHED texture at n=50 until mean
          event_auc = 0.750 +- 0.005; that k* IS the definition of the
          0.75 rung (the harsh texture is then measured at the same k*
          and its realized eAUC reported, not re-tuned -- mirroring the
          parent study, which labels every row by realized mean eAUC).
  Step 2  power cells at k*: n in {50,55,60,65} x {matched,harsh},
          all four transforms, both tiers, plus a k=0 null-DGP
          calibration row at n=55 in both textures.

All machinery (ShiftEngine, min-p, the clumpy event DGP, the weight
transforms) is imported verbatim from power_study_v3.py; only this
driver is new.

Output: data/power_study_v3_075.json + printed tables.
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
# distinct from 20260809/10/11 (v2 calibration, parent power study, and the
# v3 drafting runs): a fresh stream so this measurement cannot inherit any
# lucky or unlucky draw sequence from the rows it is meant to replace.
RNG_SEED = 20260812
TRIALS = 1000
PROBE_TRIALS = 2000          # eAUC probes skip the engine; buy precision
CONFIRM_TRIALS = 5000
K_LADDER = [round(2.5 + 0.1 * i, 2) for i in range(12)]   # 2.5 .. 3.6
EAUC_TARGET = 0.750
EAUC_TOL = 0.005
N_GRID = [50, 55, 60, 65]
TUNE_N = 50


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

    # effect ruler for the physics DGP, as in the parent study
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

    # ---------------- Step 1: tune k on the matched texture -------------
    print(f"tuning k at n={TUNE_N}, matched, target eAUC={EAUC_TARGET}")
    ladder = []
    for k in K_LADDER:
        e = mean_eauc(k, TUNE_N, "matched", PROBE_TRIALS)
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

    eauc_matched = mean_eauc(k_star, TUNE_N, "matched", CONFIRM_TRIALS)
    print(f"k*={k_star}  confirmed matched eAUC={eauc_matched:.4f} "
          f"({CONFIRM_TRIALS} trials)")
    if abs(eauc_matched - EAUC_TARGET) > EAUC_TOL:
        raise SystemExit(f"REFUSED: k*={k_star} lands at {eauc_matched:.4f}, "
                         f"outside {EAUC_TARGET} +- {EAUC_TOL}")
    eauc_harsh = mean_eauc(k_star, TUNE_N, "harsh", CONFIRM_TRIALS)
    print(f"k*={k_star}  harsh eAUC={eauc_harsh:.4f} (not re-tuned)")

    # ---------------- Step 2: power cells at k* -------------------------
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

    for clump in ["matched", "harsh"]:
        for n_ev in N_GRID:
            run_cell(k_star, n_ev, clump, "phys")

    null_cells = [run_cell(0, 55, clump, "null")
                  for clump in ["matched", "harsh"]]
    null_ok = all(0.03 <= c["tier1"]["capped3"] <= 0.07
                  and 0.03 <= c["tier2"]["capped3"] <= 0.07
                  for c in null_cells)
    print(f"null calibration (capped3 in [0.03,0.07]): "
          f"{'PASS' if null_ok else 'FAIL'}")

    report = {
        "purpose": ("v3 seal prerequisite 2: measured (not interpolated) "
                    "event-level power at mean event_auc ~ 0.75; frozen "
                    "world, synthetic site process, no real mask touched"),
        "parent_study": "power_study_v3.py / data/power_study_v3.json",
        "seed": RNG_SEED,
        "seed_note": ("distinct from 20260809/10/11 used elsewhere so this "
                      "measurement shares no draw sequence with the rows it "
                      "replaces"),
        "b_draws": B_DRAWS, "alpha": ALPHA, "trials": TRIALS,
        "transforms": TRANSFORMS, "n_grid": N_GRID,
        "tuning": {"target_event_auc": EAUC_TARGET, "tol": EAUC_TOL,
                   "tune_n_ev": TUNE_N, "tune_clump": "matched",
                   "probe_trials": PROBE_TRIALS,
                   "confirm_trials": CONFIRM_TRIALS,
                   "ladder": ladder, "k_star": k_star,
                   "event_auc_matched": round(eauc_matched, 4),
                   "event_auc_harsh": round(eauc_harsh, 4),
                   "note": ("k* is defined on the matched texture; the harsh "
                            "texture is measured at the same k* and labeled "
                            "by its realized mean eAUC, not re-tuned")},
        "null_calibration": {"k": 0, "n_ev": 55, "band": [0.03, 0.07],
                             "pass": bool(null_ok)},
        "sha256_prediction_vectors": hashlib.sha256(
            (DATA / "prediction_vectors.json").read_bytes()).hexdigest(),
        "cells": cells,
    }
    out = DATA / "power_study_v3_075.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"-> {out}")


if __name__ == "__main__":
    main()
