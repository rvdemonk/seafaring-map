#!/usr/bin/env python3
"""Size / specificity grid for the two-look group-sequential amendment.

DESIGN WORK ONLY -- synthetic site processes on the frozen 499-segment
world. No real site record is read; data/sites.json is never joined to
data/prediction_vectors.json.

WHY THIS EXISTS. Sec 9's tripwires are stated at alpha = 0.05: the Sec 9.1
null-DGP size band [0.03, 0.07], and the Sec 9.2 geometry-only specificity
gate "Tier-2 fire rate <= 2*alpha = 0.10". A two-look Bonferroni split
spends alpha at .005/.045 (Tier 2) and .02/.03 (Tier 1) instead, and those
levels have never been measured. An exact permutation test's type-I control
is exact at any alpha by construction (Sec 5.2), but Sec 9.1 exists because
"an exact test that has never been run at its registered configuration is an
argument, not a tripwire" (G6). The same sentence applies to the new alphas.

TWO DGPs, and they answer different questions:

  null  (weight = None, k = 0)   Sec 9.1 SIZE. Localities drawn uniformly
        over coast positions; the predictor is absent from the generating
        process, so any rejection at either tier is a type-I error. The
        band test generalises to [0.6*alpha, 1.4*alpha], which reproduces
        [0.03, 0.07] at alpha = 0.05.

  geo   (weight = geo['betweenness'], k = the texture's k)   Sec 9.2
        SPECIFICITY. Sites driven by coastal geometry ALONE. Tier 2 must
        stay at alpha; the registered gate is a Tier-2 fire rate <= 2*alpha.
        Tier 1 is expected to fire hard here -- that contrast is what
        justifies the two-tier structure (Sec 9.2), and it is reported, not
        gated.

The workorder names "the geometry-only null DGP", which reads onto either;
both are measured so the amended Sec 9 has its tripwire at every alpha it
will spend, whichever is meant.

The statistic, the engine, the seeds discipline and the alpha grid are
imported from seq_power_grid.py, so the size cells and the power cells are
the same procedure by construction rather than by inspection.

Output: data/seq_size_grid.json
"""

import hashlib
import json
from pathlib import Path

from power_study_v3 import ALPHA
from seq_power_grid import (ALPHAS, B_SEQ, GAMMA, LAMBDA, MECHS, TEXTURES,
                            TRANSFORM, TRIALS, WORKING_SPLIT, ALT_SPLIT,
                            build_world, run_cell)

DATA = Path(__file__).parent / "data"

# Fresh seeds, 202609xx series, disjoint from seq_power_grid.py's
# 20260911-20260922 (wave 1) and 20260943-20260946 (wave 2) blocks.
#
# As in seq_power_grid.py, seeds are PINNED per (texture, dgp, n) by wave,
# not derived from loop position: wave 1 is committed in 0660df2 and quoted
# in docs/SEQ_MEASUREMENTS.md, so the n = 70/80 extension must append rather
# than renumber.
SEED_BASE = 20260931         # wave 1, 2026-08-13
SEED_BASE_EXT = 20260947     # wave 2 (n = 70, 80), 2026-08-13
N_GRID_WAVE1 = [38, 55, 65]
N_GRID_EXT = [70, 80]        # so no power cell lacks a size counterpart at
                             # its n. The geometry-only arm is extended too:
                             # if the Tier-2 crossing lands at n = 70 or 80,
                             # the drafter will quote a Look-2 cell there and
                             # Sec 9.2's specificity gate must exist at that n.
N_GRID = N_GRID_WAVE1 + N_GRID_EXT
DGPS = ["null", "geo"]

SIZE_BAND_AT_05 = [0.03, 0.07]        # Sec 9.1, stated at alpha = 0.05
BAND_MULT = [0.6, 1.4]                # the same band as a multiple of alpha
SPECIFICITY_MULT = 2.0                # Sec 9.2 gate: Tier-2 <= 2*alpha


def band_for(alpha):
    return [round(BAND_MULT[0] * alpha, 5), round(BAND_MULT[1] * alpha, 5)]


def main():
    world = build_world()
    print(f"size grid: {len(TEXTURES)} textures x {len(DGPS)} dgps x "
          f"{len(N_GRID)} n, {TRIALS} trials, B={B_SEQ}, alphas {ALPHAS}")

    seed_map = {}
    for i, key in enumerate((t, d, n) for t in TEXTURES for d in DGPS
                            for n in N_GRID_WAVE1):
        seed_map[key] = SEED_BASE + i
    for i, key in enumerate((t, d, n) for t in TEXTURES for d in DGPS
                            for n in N_GRID_EXT):
        seed_map[key] = SEED_BASE_EXT + i

    cells = []
    seeds = {}
    for texture_name in TEXTURES:
        for dgp in DGPS:
            for n_ev in N_GRID:
                seed = seed_map[(texture_name, dgp, n_ev)]
                seeds[f"{texture_name}|{dgp}|n{n_ev}"] = seed
                c = run_cell(world, texture_name, n_ev, dgp, seed)
                # Verdicts are attached per alpha, per tier, per gate.
                c["size_band_by_alpha"] = {str(a): band_for(a)
                                           for a in ALPHAS}
                c["tier1_in_band"] = {
                    str(a): bool(band_for(a)[0] <= c["tier1_rate"][str(a)]
                                 <= band_for(a)[1]) for a in ALPHAS}
                c["tier2_in_band"] = {
                    str(a): bool(band_for(a)[0] <= c["tier2_rate"][str(a)]
                                 <= band_for(a)[1]) for a in ALPHAS}
                c["tier2_specificity_ok"] = {
                    str(a): bool(c["tier2_rate"][str(a)]
                                 <= SPECIFICITY_MULT * a) for a in ALPHAS}
                cells.append(c)
                print(f"  {texture_name:12s} {dgp:5s} n={n_ev:3d} "
                      f"seed={seed} eAUC={c['event_auc_mean']:.4f} "
                      f"T1@.02={c['tier1_rate']['0.02']:.4f} "
                      f"T1@.05={c['tier1_rate']['0.05']:.4f} "
                      f"T2@.005={c['tier2_rate']['0.005']:.4f} "
                      f"T2@.045={c['tier2_rate']['0.045']:.4f} "
                      f"T2@.05={c['tier2_rate']['0.05']:.4f} "
                      f"({c['seconds']:.0f}s)", flush=True)

    # --- verdicts ---------------------------------------------------------
    null_cells = [c for c in cells if c["dgp"] == "null"]
    geo_cells = [c for c in cells if c["dgp"] == "geo"]

    split_alphas = sorted({a for s in (WORKING_SPLIT, ALT_SPLIT)
                           for t in s.values() for a in t.values()})

    size_breaches = [
        {"texture": c["texture"], "n_ev": c["n_ev"], "tier": t, "alpha": a,
         "rate": c[f"tier{t}_rate"][str(a)], "band": band_for(a),
         "se": c[f"tier{t}_se"][str(a)], "seed": c["seed"]}
        for c in null_cells for t in (1, 2) for a in ALPHAS
        if not c[f"tier{t}_in_band"][str(a)]]

    spec_breaches = [
        {"texture": c["texture"], "n_ev": c["n_ev"], "alpha": a,
         "tier2_rate": c["tier2_rate"][str(a)],
         "gate": SPECIFICITY_MULT * a, "se": c["tier2_se"][str(a)],
         "seed": c["seed"]}
        for c in geo_cells for a in ALPHAS
        if not c["tier2_specificity_ok"][str(a)]]

    split_size_breaches = [b for b in size_breaches
                           if b["alpha"] in split_alphas]
    split_spec_breaches = [b for b in spec_breaches
                           if b["alpha"] in split_alphas]

    verdict = {
        "size_all_in_band": not size_breaches,
        "size_in_band_at_split_alphas": not split_size_breaches,
        "specificity_all_ok": not spec_breaches,
        "specificity_ok_at_split_alphas": not split_spec_breaches,
        "split_alphas_tested": split_alphas,
        "size_breaches": size_breaches,
        "specificity_breaches": spec_breaches,
    }

    print("\nSec 9.1 size (null DGP), band = [0.6a, 1.4a]: "
          f"{'ALL IN BAND' if verdict['size_all_in_band'] else str(len(size_breaches)) + ' BREACH(ES)'}"
          f"  |  at split alphas only: "
          f"{'clean' if verdict['size_in_band_at_split_alphas'] else str(len(split_size_breaches)) + ' breach(es)'}")
    print("Sec 9.2 specificity (geometry-only DGP), Tier-2 gate <= 2a: "
          f"{'ALL OK' if verdict['specificity_all_ok'] else str(len(spec_breaches)) + ' BREACH(ES)'}")
    for b in size_breaches:
        print(f"  size breach: {b['texture']} n={b['n_ev']} tier{b['tier']} "
              f"a={b['alpha']} rate={b['rate']} band={b['band']} "
              f"(+-{b['se']})")
    for b in spec_breaches:
        print(f"  spec breach: {b['texture']} n={b['n_ev']} a={b['alpha']} "
              f"tier2={b['tier2_rate']} gate={b['gate']} (+-{b['se']})")

    report = {
        "purpose": (
            "Empirical size and specificity of the REGISTERED R1 stack at "
            "the alpha levels a two-look per-tier Bonferroni split would "
            "spend, for the group-sequential amendment to "
            "PREREGISTRATION_v3 (workorder prereg-v3-seal-and-run). Sec 9's "
            "tripwires are stated at alpha = 0.05 only; the split spends "
            ".005/.045 at Tier 2 and .02/.03 at Tier 1. Synthetic "
            "throughout; the registered shift+reflection null is unchanged."),
        "blindness": (
            "SYNTHETIC ONLY. data/sites.json is never read and is never "
            "joined to data/prediction_vectors.json."),
        "lineage": ["data/g6_tier1_size.json",
                    "data/tier2_rescue_stack.json",
                    "data/tier2_rescue_frontier.json",
                    "data/seq_power_grid.json"],
        "dgps": {
            "null": ("Sec 9.1 SIZE. weight = None, k = 0: localities drawn "
                     "uniformly over coast positions, the predictor absent "
                     "from the generating process, so any rejection at "
                     "either tier is a type-I error."),
            "geo": ("Sec 9.2 SPECIFICITY. weight = geo['betweenness'] at "
                    "the texture's k: sites driven by coastal geometry "
                    "alone. Tier 2 must stay at alpha (gate <= 2*alpha). "
                    "Tier 1 is expected to fire hard and is reported, not "
                    "gated -- that contrast is what justifies the two-tier "
                    "structure.")},
        "gates": {
            "size_band_at_alpha_05": SIZE_BAND_AT_05,
            "size_band_multipliers": BAND_MULT,
            "size_band_note": (
                "Sec 9.1 states the band as [0.03, 0.07] at alpha = 0.05. "
                "Generalised here as [0.6*alpha, 1.4*alpha], which "
                "reproduces the registered band exactly at alpha = 0.05. "
                "This generalisation is a REPORTING convention chosen by "
                "this measurement, not a registered gate; the amendment's "
                "drafter decides what Sec 9.1 says at the new alphas. It is "
                "a demanding convention at small alpha -- at alpha = .005 "
                "it is [.003, .007], a 4-in-1000 window."),
            "specificity_multiplier": SPECIFICITY_MULT,
            "specificity_note": ("Sec 9.2's gate is already written as a "
                                 "multiple of alpha (2*alpha), so it "
                                 "transfers to the new alphas without any "
                                 "reinterpretation.")},
        "registers": {
            "tier1": ("z = raw physics ranks; gamma = 1 per-stratum "
                      "standardisation (Sec 5.2); min-p over "
                      "{betweenness, access} calibrated against the per-draw "
                      "minimum (Sec 5.3)"),
            "tier2": ("z = rank-residualized physics at lambda = 1; "
                      "gamma = 1; read at the mechanism Tier 1 selects, "
                      "selection recomputed inside every null draw"),
            "code_reuse": ("ALPHAS, B_SEQ, TRIALS, TEXTURES, build_world and "
                           "run_cell are imported from seq_power_grid.py, so "
                           "the size cells and the power cells are the same "
                           "procedure by construction. run_cell in turn calls "
                           "trial_pvalues, which is g6_tier1_size.py's "
                           "per-trial body over GammaEngine from "
                           "tier2_rescue_frontier.py.")},
        "seed_base": SEED_BASE,
        "seed_base_extension": SEED_BASE_EXT,
        "seeds": seeds,
        "seed_note": (
            "one fresh seed per cell, 202609xx series, PINNED per "
            "(texture, dgp, n) by wave rather than derived from loop "
            f"position. Wave 1 (n in {N_GRID_WAVE1}) uses {SEED_BASE}-"
            f"{SEED_BASE + 4 * len(N_GRID_WAVE1) - 1} and is unchanged from "
            f"the run committed as 0660df2; wave 2 (n in {N_GRID_EXT}) uses "
            f"{SEED_BASE_EXT}-{SEED_BASE_EXT + 4 * len(N_GRID_EXT) - 1}. "
            "Disjoint from seq_power_grid.py's 20260911-20260922 and "
            "20260943-20260946 blocks and from 20260809-816, 20260901-905 "
            "and 20260910."),
        "waves": {
            "wave1": {"n": N_GRID_WAVE1, "date": "2026-08-13",
                      "seed_base": SEED_BASE, "commit": "0660df2"},
            "wave2": {"n": N_GRID_EXT, "date": "2026-08-13",
                      "seed_base": SEED_BASE_EXT,
                      "note": ("size counterparts for the n = 70/80 power "
                               "extension; the geometry-only arm is carried "
                               "too so Sec 9.2 has a cell at whatever n the "
                               "Tier-2 crossing lands on")}},
        "trials": TRIALS, "b_draws": B_SEQ, "alphas": ALPHAS,
        "n_grid": N_GRID, "transform": TRANSFORM,
        "gamma": GAMMA, "lambda": LAMBDA, "mechs": MECHS,
        "textures": TEXTURES,
        "registered_alpha_reference": ALPHA,
        "reproduction_check": (
            "The primary-texture null cells at n = 55 and n = 65, alpha = "
            "0.05, measure the same quantity as data/g6_tier1_size.json "
            "(seed 20260910, 4000 trials, B = 1000) on fresh seeds and at "
            "5x the trials and 4x the B. Agreement is a check that the "
            "harness reproduces; disagreement beyond Monte Carlo error "
            "would be a finding."),
        "verdict": verdict,
        "cells": cells,
        "sha256_prediction_vectors": hashlib.sha256(
            (DATA / "prediction_vectors.json").read_bytes()).hexdigest(),
        "sha256_segments": hashlib.sha256(
            (DATA / "segments.npz").read_bytes()).hexdigest(),
    }
    out = DATA / "seq_size_grid.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"-> {out}")


if __name__ == "__main__":
    main()
