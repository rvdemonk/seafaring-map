#!/usr/bin/env python3
"""Seal prerequisite 3(d): the v2-ruler mapping at the PRIMARY texture.

DESIGN WORK ONLY -- synthetic site processes on the frozen 499-segment
world. No real site record is read; no real site-vs-predictor statistic is
computed. `data/sites.json` is never joined to `data/prediction_vectors.json`
by anything in this file.

WHY THIS EXISTS. Sec 6.3 of PREREGISTRATION_v3 answers the bar-lowering
charge by mapping v3's event-level ruler onto v2's segment-level one:
event-AUC 0.75 maps to segment-AUC 0.7311, above v2's sealed bar of 0.65.
That mapping was measured by `texture_k_check.py` (F23) at the MATCHED
(0.60, 0.50) texture, which Sec 11.3 retires as inadmissible. Sec 6.3's
texture disclosure (G17) and Sec 13.19 record the gap and Sec 14 prerequisite
3(d) requires the mapping measured at the primary texture. This script is
that measurement.

WHAT CHANGES FROM texture_k_check.py's F23 BLOCK, AND WHAT DOES NOT.

  changes:  (frac, geom_p) = the primary quantile-band texture (0.40, 0.55),
            read from data/texture_quantile_retune.json's `optimum` rather
            than typed; and the k row that sits on the declared rung becomes
            that texture's own k* = 2.9104, read from the same artifact,
            in place of the matched texture's K_STAR = 3.1907.

  unchanged: the generating vector (betweenness), the two ruler definitions,
            the k grid shape [2, k*, 4, 8], the n grid [35, 50, 65], 2000
            trials per cell, and the estimator -- linear interpolation of
            segment-AUC against event-AUC across the k rows at each n,
            averaged over n. The procedure is deliberately identical so the
            two mappings are comparable as a texture contrast and nothing
            else.

Seed 20260912: fresh, outside the Sec 14 seed inventory (20260809-16,
20260901-05, 20260910).

Output: data/prereq_3d_v2_ruler_primary.json
"""

import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

from test_preregistered import load_world, load_predictors
from texture_k_check import event_counts_p

DATA = Path(__file__).parent / "data"

RNG_SEED = 20260912
MAP_N = [35, 50, 65]
MAP_TRIALS = 2000
V2_BAR = 0.65
EVENT_AUC_TARGET = 0.75

# Sec 4 power-basis pin: the primary texture and its k* are read from here.
RETUNE = DATA / "texture_quantile_retune.json"
RETUNE_SHA256_AT_PIN = (
    "85f86befe1a17ccbcc8f2650fc172e99d04933f0fb7bf52b139e092c16e2d6e1")

# Sec 4 power-basis pin: the retired-texture mapping this one replaces.
KSENS = DATA / "texture_k_sensitivity.json"
KSENS_SHA256_AT_PIN = (
    "319daf1b092fa970b9e6dc0daf0f10363a8017df1f0c72cf442055e7dbe7826c")


def load_pinned(path, expected):
    blob = path.read_bytes()
    sha = hashlib.sha256(blob).hexdigest()
    if sha != expected:
        raise SystemExit(f"REFUSED: {path} is {sha}, Sec 4 pins {expected}.")
    return json.loads(blob), sha


def main():
    t_all = time.time()
    retune, retune_sha = load_pinned(RETUNE, RETUNE_SHA256_AT_PIN)
    ksens, ksens_sha = load_pinned(KSENS, KSENS_SHA256_AT_PIN)

    frac = retune["optimum"]["frac"]
    geom_p = retune["optimum"]["geom_p"]
    k_star = retune["power"]["tuning"]["k_star"]
    map_k = [2, k_star, 4, 8]

    seg, labels, strata_idx = load_world()
    pred, geo, _ = load_predictors()
    coast_flat = np.concatenate(strata_idx)
    stratum_of_pos = np.concatenate(
        [np.full(len(idx), i) for i, idx in enumerate(strata_idx)])
    n_seg = len(labels)
    wvec = pred["betweenness"]
    rankpct = (rankdata(wvec) - 0.5) / n_seg

    rng = np.random.default_rng(RNG_SEED)

    def draw(k, n_ev):
        return event_counts_p(n_ev, n_seg, coast_flat, stratum_of_pos, rng,
                              wvec, k, frac, geom_p)

    print(f"primary texture frac={frac} geom_p={geom_p} k*={k_star} "
          f"(read from {RETUNE.name})   seed {RNG_SEED}")

    mapping = []
    for k in map_k:
        for n_ev in MAP_N:
            t0 = time.time()
            ea, sa = [], []
            for _ in range(MAP_TRIALS):
                c = draw(k, n_ev)
                ea.append(float(rankpct[np.repeat(np.arange(n_seg), c)].mean()))
                sa.append(float(rankpct[c > 0].mean()))
            ea, sa = np.asarray(ea), np.asarray(sa)
            row = {"clump": "primary_quantile_band", "k": k, "n_ev": n_ev,
                   "trials": MAP_TRIALS,
                   "event_auc_mean": round(float(ea.mean()), 4),
                   "event_auc_se": round(
                       float(ea.std(ddof=1) / np.sqrt(len(ea))), 4),
                   "segment_auc_mean": round(float(sa.mean()), 4),
                   "segment_auc_se": round(
                       float(sa.std(ddof=1) / np.sqrt(len(sa))), 4),
                   "delta": round(float(ea.mean() - sa.mean()), 4),
                   "seconds": round(time.time() - t0, 1)}
            mapping.append(row)
            print(f"  k={k:<7} n={n_ev:3d} eAUC={row['event_auc_mean']:.4f} "
                  f"segAUC={row['segment_auc_mean']:.4f} "
                  f"delta={row['delta']:+.4f}", flush=True)

    interp = {}
    for n_ev in MAP_N:
        rows = sorted((r for r in mapping if r["n_ev"] == n_ev),
                      key=lambda r: r["event_auc_mean"])
        xs = [r["event_auc_mean"] for r in rows]
        ys = [r["segment_auc_mean"] for r in rows]
        if not (xs[0] <= EVENT_AUC_TARGET <= xs[-1]):
            raise SystemExit(
                f"REFUSED: event-AUC {EVENT_AUC_TARGET} is not bracketed by "
                f"the k grid at n = {n_ev} (range {xs[0]}-{xs[-1]}); "
                f"np.interp would clamp and the mapping would be a "
                f"boundary value, not an interpolation.")
        interp[f"n{n_ev}"] = round(
            float(np.interp(EVENT_AUC_TARGET, xs, ys)), 4)
    seg_at_075 = float(np.mean(list(interp.values())))

    retired = ksens["v2_ruler_mapping"]
    retired_value = retired["segment_auc_at_event_auc_075"]

    report = {
        "purpose": ("Seal prerequisite 3(d) (PREREGISTRATION_v3 Sec 14): the "
                    "event-AUC <-> v2 segment-AUC mapping of Sec 6.3, "
                    "measured at the PRIMARY quantile-band texture. The "
                    "committed mapping in data/texture_k_sensitivity.json is "
                    "measured at the matched (0.60, 0.50) texture that Sec "
                    "11.3 retires (Sec 6.3 texture disclosure, G17; Sec "
                    "13.19). Synthetic throughout; no real site-vs-predictor "
                    "statistic is computed."),
        "discharges": ("PREREGISTRATION_v3 Sec 14 prerequisite 3(d); "
                       "Sec 6.3 texture disclosure; Sec 13.19"),
        "seed": RNG_SEED,
        "seed_note": ("fresh; outside the Sec 14 seed inventory 20260809-16 / "
                      "20260901-05 / 20260910"),
        "texture": {"name": "primary quantile-band", "frac": frac,
                    "geom_p": geom_p, "k_star": k_star,
                    "source": "data/texture_quantile_retune.json optimum",
                    "provenance": ("frac, geom_p and k* read at runtime from "
                                   "the pinned artifact; not typed here"),
                    "sha256_texture_quantile_retune": retune_sha},
        "method": {
            "generating_vector": "betweenness",
            "event_auc": ("mean rank-pct over EVENTS (a segment hosting c "
                          "events counts c times) -- v3's declared ruler"),
            "segment_auc": ("mean rank-pct over OCCUPIED SEGMENTS = "
                            "P(random occupied segment out-ranks a random "
                            "segment) -- v2's quantity, sealed bar 0.65"),
            "k_grid": map_k, "n_grid": MAP_N, "trials": MAP_TRIALS,
            "estimator": ("linear interpolation of segment-AUC against "
                          "event-AUC across the k rows at each n, then the "
                          "mean over n -- identical to texture_k_check.py's "
                          "F23 block, so the only difference from the "
                          "committed mapping is the texture")},
        "cells": mapping,
        "segment_auc_at_event_auc_075_by_n": interp,
        "segment_auc_at_event_auc_075": round(seg_at_075, 4),
        "v2_bar": V2_BAR,
        "margin_over_v2_bar": round(seg_at_075 - V2_BAR, 4),
        "retired_texture_comparison": {
            "note": ("the mapping this one replaces as the load-bearing "
                     "figure; retained for contrast, not superseded as a "
                     "record"),
            "texture": "matched (0.60, 0.50), retired by Sec 11.3",
            "segment_auc_at_event_auc_075": retired_value,
            "by_n": retired["segment_auc_at_event_auc_075_by_n"],
            "source": "data/texture_k_sensitivity.json v2_ruler_mapping",
            "sha256_texture_k_sensitivity": ksens_sha,
            "difference_primary_minus_retired": round(
                seg_at_075 - retired_value, 4)},
        "sha256_prediction_vectors": hashlib.sha256(
            (DATA / "prediction_vectors.json").read_bytes()).hexdigest(),
        "seconds_total": round(time.time() - t_all, 1),
    }
    by_n = " / ".join("%.4f" % interp["n%d" % n] for n in MAP_N)
    n_list = " / ".join(str(n) for n in MAP_N)
    report["VERDICT"] = (
        f"At the primary quantile-band texture (frac {frac}, geom_p "
        f"{geom_p}), event-AUC 0.75 maps to segment-AUC {seg_at_075:.4f} "
        f"({by_n} at n = {n_list}), "
        f"{'ABOVE' if seg_at_075 > V2_BAR else 'BELOW'} v2's sealed bar of "
        f"{V2_BAR} by {abs(seg_at_075 - V2_BAR):.4f} of AUC. The retired "
        f"matched texture gave {retired_value}; the difference is "
        f"{seg_at_075 - retired_value:+.4f}. Sec 6.3's continuity claim no "
        f"longer rests on a retired texture.")
    print(report["VERDICT"])

    out = DATA / "prereq_3d_v2_ruler_primary.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"-> {out}")


if __name__ == "__main__":
    main()
