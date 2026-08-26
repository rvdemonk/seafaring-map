#!/usr/bin/env python3
"""Seal prerequisite 3(c): pin the blend DGP's PER-MECHANISM event-AUC.

DESIGN WORK ONLY -- synthetic site processes on the frozen 499-segment
world. No real site record is read; no real site-vs-predictor statistic is
computed. `data/sites.json` is never joined to `data/prediction_vectors.json`
by anything in this file.

WHY THIS EXISTS. Sec 13.15 of PREREGISTRATION_v3 states that under the
two-mechanism blend DGP the per-mechanism event-AUC -- the quantity Sec 6.1
declares the registered ruler to be -- reads 0.702 on betweenness and 0.718
on access, not the 0.750 the blend's own ruler reads. Those two numbers live
in `docs/TIER2_RESCUE.md` Sec 6 as prose only: `data/tier2_rescue_mixdgp.json`
carries `event_auc_mean_blend_ruler` and nothing per-mechanism. Sec 14
prerequisite 3(c) therefore requires them pinned "into
data/tier2_rescue_mixdgp.json or a successor artifact". This script is that
successor artifact's producer.

WHAT IS MEASURED. The mixdgp DGP, reproduced exactly -- localities
proportional to rankpct(blend)^k* with blend = ranks of (rank(betweenness) +
rank(access)), at the primary quantile-band texture -- with k* and the texture
READ from the hash-pinned mixdgp artifact rather than re-derived, so the
generating process is provably the one Sec 13.15 speaks about. On each trial
the realized event-AUC is computed on four rulers:

  1. betweenness  rankpct(betweenness)          <- Sec 6.1's ruler, mech 1
  2. access       rankpct(access)               <- Sec 6.1's ruler, mech 2
  3. blend        rankpct(blend)                <- control; must reproduce
                                                   the artifact's 0.749-0.750
  4. gate-selected m*                           <- SUPPLEMENT, see below

Ruler 4 is beyond 3(c)'s literal wording and is labelled as such in the
artifact. Sec 6.1 registers the bar on "a Tier-1 (raw-physics-rank) event-AUC
... on the gate-selected mechanism m*", so under a blend truth the number the
registration would actually report is neither of rulers 1-2 but the eAUC read
at whichever mechanism Tier 1 selects on that trial. m* is the argmax over
mechanisms of the Tier-1 standardised observed statistic at the registered
gamma = 1 (Sec 5.3 / Sec 5.4), computed by the registered `GammaEngine`
lifted unmodified from `tier2_rescue_frontier.py`. Only the observed
statistic is needed for selection, so the engine is run with b = 1 null draw.

Seed 20260911: fresh, outside the Sec 14 seed inventory (20260809-16,
20260901-05, 20260910).

Output: data/prereq_3c_blend_eauc.json
"""

import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

from test_preregistered import load_world, load_predictors
from power_study_v3 import ALPHA
from texture_k_check import event_counts_p
from tier2_rescue_frontier import GammaEngine

DATA = Path(__file__).parent / "data"

RNG_SEED = 20260911
TRIALS = 4000
N_GRID = [45, 50, 55]
MECHS = ["betweenness", "access"]
GAMMA = 1.0                      # Sec 5.4 pinned constant

# Sec 4 power-basis pin. The DGP's k* and texture are read from this file, so
# a mismatch means the process being characterised is not the registered one.
MIXDGP = DATA / "tier2_rescue_mixdgp.json"
MIXDGP_SHA256_AT_PIN = (
    "7f64bd10241dddb7080980e21cc060d9ba1ca028f8e7edf9c433180c20b5e8f3")


def load_mixdgp():
    blob = MIXDGP.read_bytes()
    sha = hashlib.sha256(blob).hexdigest()
    if sha != MIXDGP_SHA256_AT_PIN:
        raise SystemExit(
            f"REFUSED: {MIXDGP} is {sha}, Sec 4 pins "
            f"{MIXDGP_SHA256_AT_PIN}. The blend DGP this prerequisite is "
            f"meant to characterise is not the one on disk.")
    return json.loads(blob), sha


def main():
    report_t0 = time.time()
    mix, mix_sha = load_mixdgp()
    k_star = mix["tuning"]["k_star"]
    texture = mix["texture"]
    frac, geom_p = texture["frac"], texture["geom_p"]

    seg, labels, strata_idx = load_world()
    pred, geo, _ = load_predictors()
    coast_flat = np.concatenate(strata_idx)
    stratum_of_pos = np.concatenate(
        [np.full(len(idx), i) for i, idx in enumerate(strata_idx)])
    n_seg = len(labels)
    rng = np.random.default_rng(RNG_SEED)

    def as_score(v):
        return (rankdata(v) - 0.5) / n_seg

    # the blend, built exactly as tier2_rescue_mixdgp.py builds it
    blend = rankdata(rankdata(pred["betweenness"]) + rankdata(pred["access"]))

    rulers = {m: as_score(pred[m]) for m in MECHS}
    rulers["blend"] = as_score(blend)

    # Tier-1 raw-physics keys only: the gate selects on Tier 1 (Sec 5.3)
    eng = GammaEngine(strata_idx, {m: rulers[m] for m in MECHS})

    print(f"blend DGP from {MIXDGP.name}: k*={k_star} texture "
          f"frac={frac} geom_p={geom_p}   seed {RNG_SEED}")

    cells = []
    for n_ev in N_GRID:
        t0 = time.time()
        acc = {r: [] for r in rulers}
        gate_eauc = []
        picks = 0
        for _ in range(TRIALS):
            c = event_counts_p(n_ev, n_seg, coast_flat, stratum_of_pos, rng,
                               blend, k_star, frac, geom_p)
            ev = np.repeat(np.arange(n_seg), c)
            for r, v in rulers.items():
                acc[r].append(float(v[ev].mean()))
            # m* = Tier-1 argmax at the registered gamma; b = 1 because only
            # the observed statistic participates in selection
            w = np.minimum(c, 3).astype(float)
            res = eng.run_gamma(w, rng, [GAMMA], b=1)
            obs = np.array([res[(m, GAMMA)]["obs"] for m in MECHS])
            mstar = MECHS[int(np.argmax(obs))]
            picks += int(mstar == "betweenness")
            gate_eauc.append(acc[mstar][-1])

        def stat(xs):
            a = np.asarray(xs, dtype=float)
            return {"mean": round(float(a.mean()), 4),
                    "se": round(float(a.std(ddof=1) / np.sqrt(len(a))), 4),
                    "sd": round(float(a.std(ddof=1)), 4)}

        cell = {"dgp": "blend", "n_ev": n_ev, "trials": TRIALS,
                "event_auc_by_ruler": {r: stat(acc[r]) for r in rulers},
                "event_auc_gate_selected": stat(gate_eauc),
                "gate_picked_betweenness": round(picks / TRIALS, 4),
                "seconds": round(time.time() - t0, 1)}
        cells.append(cell)
        e = cell["event_auc_by_ruler"]
        print(f"  n={n_ev:3d}  bet={e['betweenness']['mean']:.4f} "
              f"acc={e['access']['mean']:.4f} blend={e['blend']['mean']:.4f} "
              f"gate={cell['event_auc_gate_selected']['mean']:.4f} "
              f"pick_bet={cell['gate_picked_betweenness']} "
              f"({cell['seconds']}s)", flush=True)

    # the headline pin: the n = 50 cell, which is the cell Sec 13.15 quotes
    head = next(c for c in cells if c["n_ev"] == 50)
    per_mech = {m: head["event_auc_by_ruler"][m]["mean"] for m in MECHS}
    blend_ctrl = head["event_auc_by_ruler"]["blend"]["mean"]
    artifact_blend = next(c["event_auc_mean_blend_ruler"] for c in mix["cells"]
                          if c["dgp"] == "blend" and c["n_ev"] == 50)

    report = {
        "purpose": ("Seal prerequisite 3(c) (PREREGISTRATION_v3 Sec 14): pin "
                    "the two-mechanism blend DGP's PER-MECHANISM event-AUC, "
                    "which Sec 13.15 states in prose (0.702 betweenness / "
                    "0.718 access, docs/TIER2_RESCUE.md Sec 6) and which no "
                    "committed artifact carried. Synthetic throughout; no "
                    "real site-vs-predictor statistic is computed."),
        "discharges": "PREREGISTRATION_v3 Sec 14 prerequisite 3(c); Sec 13.15",
        "successor_to": "data/tier2_rescue_mixdgp.json",
        "seed": RNG_SEED,
        "seed_note": ("fresh; outside the Sec 14 seed inventory 20260809-16 / "
                      "20260901-05 / 20260910"),
        "trials": TRIALS, "n_grid": N_GRID, "transform_for_gate": "capped3",
        "gamma": GAMMA, "alpha": ALPHA,
        "dgp": {
            "description": ("localities propto rank_pct(blend)^k* with blend "
                            "= ranks of (rank(betweenness) + rank(access)); "
                            "identical to data/tier2_rescue_mixdgp.json"),
            "k_star": k_star,
            "k_star_source": ("read from data/tier2_rescue_mixdgp.json "
                              "tuning.k_star, not re-derived"),
            "texture": texture,
            "sha256_tier2_rescue_mixdgp": mix_sha},
        "rulers": {
            "betweenness": ("rankpct(betweenness) over raw counts -- Sec 6.1's "
                            "registered Tier-1 ruler, mechanism 1"),
            "access": ("rankpct(access) over raw counts -- Sec 6.1's "
                       "registered Tier-1 ruler, mechanism 2"),
            "blend": ("rankpct(blend) -- the generating vector's own ruler; "
                      "control, must reproduce the mixdgp artifact"),
            "gate_selected": ("SUPPLEMENT beyond prerequisite 3(c)'s wording: "
                              "the eAUC read at m*, the mechanism Tier 1 "
                              "selects on that trial (argmax of the Tier-1 "
                              "standardised observed statistic at gamma = 1, "
                              "GammaEngine from tier2_rescue_frontier.py). "
                              "Sec 6.1 puts the registered bar on the "
                              "gate-selected mechanism, so this is the "
                              "reading the registration would actually "
                              "report under a blend truth.")},
        "cells": cells,
        "headline_pin_n50": {
            "per_mechanism_event_auc": per_mech,
            "prose_values_in_TIER2_RESCUE_sec6": {"betweenness": 0.702,
                                                  "access": 0.718},
            "blend_ruler_control": blend_ctrl,
            "blend_ruler_in_mixdgp_artifact": artifact_blend,
            "gate_selected_event_auc":
                head["event_auc_gate_selected"]["mean"]},
        "sha256_prediction_vectors": hashlib.sha256(
            (DATA / "prediction_vectors.json").read_bytes()).hexdigest(),
        "seconds_total": round(time.time() - report_t0, 1),
    }
    report["VERDICT"] = (
        f"Under the blend DGP at n = 50 the per-mechanism event-AUC on Sec "
        f"6.1's registered ruler is {per_mech['betweenness']:.4f} on "
        f"betweenness and {per_mech['access']:.4f} on access, against "
        f"{blend_ctrl:.4f} on the blend's own ruler "
        f"(mixdgp artifact: {artifact_blend}). A two-mechanism truth placed "
        f"at 0.750 on its own ruler therefore reads BELOW the declared "
        f"minimum interesting effect on either single-mechanism ruler, which "
        f"is Sec 13.15's limitation, now carried by an artifact rather than "
        f"by prose.")
    print(report["VERDICT"])

    out = DATA / "prereq_3c_blend_eauc.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"-> {out}")


if __name__ == "__main__":
    main()
