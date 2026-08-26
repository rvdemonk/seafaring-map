#!/usr/bin/env python3
"""Power grid for the two-look group-sequential amendment.

DESIGN WORK ONLY -- synthetic site processes on the frozen 499-segment
world. No real site record is read; no real site-vs-predictor statistic is
computed; data/sites.json is never joined to data/prediction_vectors.json.
The real record enters only through the texture parameters, which were tuned
at k = 0 against published anchor COUNTS (free under Amendment 1) and are
carried in unchanged from the artifacts named in TEXTURES.

WHY THIS EXISTS. The registration is being amended from a one-shot design to
a two-look group-sequential design with a per-tier Bonferroni alpha split
declared before either look (workorder prereg-v3-seal-and-run). Sec 7.2's
power basis is measured at alpha = 0.05 only, so every cell the amended Sec
7.2 / Sec 8.4 would need to quote -- Look 1 at a small alpha near today's
n, Look 2 at the complementary alpha at a fed-corpus n -- does not exist.
This script measures them.

WHAT IS MEASURED. The REGISTERED R1 stack, unchanged, exactly as
g6_tier1_size.py runs it (Sec 5.2, Sec 5.3):

  Tier 1  z = raw physics ranks; per-stratum standardised T* at gamma = 1;
          min-p over {betweenness, access} calibrated against the per-draw
          minimum.
  Tier 2  z = rank-residualized physics at lambda = 1; gamma = 1; read at
          the mechanism Tier 1 selects, selection recomputed inside every
          null draw; ties to betweenness.

Both tiers read the same shared (lag, reflection) draws (Sec 5.1). Nothing
is tuned here: gamma = 1, lambda = 1, capped3, mechanism order and the
eAUC 0.750 effect size are all frozen inputs. The only new axes are alpha,
n, and the texture arm.

Because the p-value is computed once per trial and then compared against
every alpha, the whole alpha grid is free: one cell = one (texture, n)
pair, and the alpha column costs nothing beyond a comparison.

TEXTURE ARMS. Both admissible arms of the Sec 11 bracket:
  primary      (frac 0.40, geom_p 0.55, k* = 2.9104) -- quantile-optimal,
               the arm that carries the registered power claim.
  pessimistic  (frac 0.30, geom_p 0.40, k  = 4.1199) -- mean-matched. Sec
               13.16 / seal prerequisite 3(b) records that R1 has NEVER
               been measured under this arm; Sec 7.2's pessimistic row is
               R0. Measuring it here discharges 3(b).

Seal prerequisite 3(a) -- Tier-1 POWER under gamma = 1 at the primary
texture, n in {50, 55, 60, 65} -- is discharged by the Tier-1 column of the
primary arm at alpha = 0.05 (n = 60 is carried in the grid for exactly this
reason; it is not a sequential cell).

Output: data/seq_power_grid.json
"""

import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

# Every engine below is IMPORTED, not reimplemented. The statistic that runs
# here is the same object code the rescue artifacts and the Sec 9.1 tripwire
# ran; only the driver is new.
from power_study_v3 import wtrans, B_DRAWS, ALPHA
from test_preregistered import load_world, load_predictors
from texture_k_check import event_counts_p
from tier2_rescue_screen import perm_p, minp, TEXTURE
from tier2_rescue_frontier import GammaEngine, resid_rank_lambda

DATA = Path(__file__).parent / "data"

# Fresh seeds, 202609xx series continuing from 20260910 (g6_tier1_size.py).
# One seed PER CELL rather than one stream for the run, so that any single
# cell is independently recomputable from the artifact without replaying the
# cells before it.
#
# SEEDS ARE PINNED PER (texture, n), NOT DERIVED FROM LOOP POSITION. Wave 1
# (n in {38, 40, 50, 55, 60, 65}) is committed in 0660df2 and quoted
# throughout docs/SEQ_MEASUREMENTS.md. If the seed were the enumeration
# index, inserting the n = 70/80 extension would renumber every existing
# cell and silently change every published number. Pinning makes the
# extension additive: re-running this script reproduces wave 1
# bit-identically and only appends the new cells, which is also the
# cheapest available check that the committed artifact is reproducible.
SEED_BASE = 20260911         # wave 1, 2026-08-13
SEED_BASE_EXT = 20260943     # wave 2 (n = 70, 80), 2026-08-13; 20260931-42
                             # are taken by seq_size_grid.py wave 1
TRIALS = 20000               # binomial SE <= 0.0035 anywhere on [0, 1];
                             # 0.0035 at p = 0.7, 0.0005 at p = 0.005. The
                             # contract's floor is 2000 (4000 where
                             # wall-clock permits); the engine runs at ~1.9
                             # ms/trial, so the whole grid costs minutes and
                             # the extra resolution is bought for nothing.
                             # It matters most at the small Look-1 alphas,
                             # where 4000 trials would put only ~20 fires in
                             # an alpha = .005 size cell.
B_SEQ = 4000                 # >= 4000 required for alpha <= .01; used at
                             # every alpha so one B serves the whole grid.
                             # Attainable p-floor is 1/(1+B) = 1/4001.
N_GRID_WAVE1 = [38, 40, 50, 55, 60, 65]
N_GRID_EXT = [70, 80]        # wave 2: locate the Tier-2 80% crossing at the
                             # working split's Look-2 alpha = .045, which
                             # wave 1 showed is NOT at n = 65 (.7837 +- .0029,
                             # 5.6 SE below the bar) -- docs/SEQ_MEASUREMENTS
                             # section 6. Sec 8.2's T2-2 branch threshold
                             # cannot be stated without these cells.
N_GRID = N_GRID_WAVE1 + N_GRID_EXT
ALPHAS = [0.005, 0.01, 0.02, 0.03, 0.04, 0.045, 0.05]
TRANSFORM = "capped3"        # registered decisional transform (Sec 5.4)
MECHS = ["betweenness", "access"]   # registered order; ties to betweenness
GAMMA = 1.0                  # registered aggregation exponent (Sec 5.2)
LAMBDA = 1.0                 # registered residualization (Sec 5)

TEXTURES = {
    "primary": {
        "frac": 0.40, "geom_p": 0.55, "k": 2.9104,
        "source": "data/texture_quantile_retune.json",
        "role": "primary (quantile-optimal)",
        "note": ("carried in unchanged via tier2_rescue_screen.TEXTURE; the "
                 "arm the Sec 11 admissibility convention selects")},
    "pessimistic": {
        "frac": 0.30, "geom_p": 0.40, "k": 4.1199,
        "source": ("data/texture_k_sensitivity.json (retuned_k_at_075), as "
                   "carried by power_075_n70_80.py TEXTURES['mean_matched']"),
        "role": "pessimistic bracket (mean-matched)",
        "note": ("admissible under the Sec 11.3 band test but further from "
                 "the median; k retuned on its own texture to realize eAUC "
                 "0.750 at n = 50")},
}

# The (texture, n) cells the working split actually quotes. Recorded in the
# artifact so the report cannot silently quote a cell the split does not use.
LOOK1_N = [38, 40]
LOOK2_N = [50, 55, 65, 70, 80]
WORKING_SPLIT = {"tier1": {"look1": 0.02, "look2": 0.03},
                 "tier2": {"look1": 0.005, "look2": 0.045}}
ALT_SPLIT = {"tier1": {"look1": 0.01, "look2": 0.04},
             "tier2": {"look1": 0.01, "look2": 0.04}}


def build_seed_map(textures, wave1, ext, base, base_ext):
    """(texture, n) -> seed, pinned by wave rather than by loop position.

    Wave 1 keeps the seeds it was measured under; each later wave numbers
    from its own base. Callers iterate N_GRID in any order they like without
    disturbing an already-published cell.
    """
    m = {}
    for i, (t, n) in enumerate((t, n) for t in textures for n in wave1):
        m[(t, n)] = base + i
    for i, (t, n) in enumerate((t, n) for t in textures for n in ext):
        m[(t, n)] = base_ext + i
    return m


def build_world():
    """Frozen world + the one GammaEngine both grids use.

    Vector construction is g6_tier1_size.py lines 84-89 verbatim in effect:
    Tier-1 keys (1, m) are as_score(pred[m]); Tier-2 keys ("L1.0", m) are
    as_score(resid_rank_lambda(pred[m], geo[m], 1.0)). One engine over both
    tiers so run_gamma draws (lag, reflection) ONCE per stratum per trial and
    every tier/mechanism series is read off the same permutation -- Sec 5.1's
    shared-draw amendment, which is what makes the Sec 5.3 gate coherent
    inside a null draw.
    """
    seg, labels, strata_idx = load_world()
    pred, geo, _ = load_predictors()
    coast_flat = np.concatenate(strata_idx)
    stratum_of_pos = np.concatenate(
        [np.full(len(idx), i) for i, idx in enumerate(strata_idx)])
    n_seg = len(labels)

    def as_score(v):
        return (rankdata(v) - 0.5) / n_seg

    vecs = {}
    for m in pred:
        vecs[(1, m)] = as_score(pred[m])
        vecs[(f"L{LAMBDA}", m)] = as_score(
            resid_rank_lambda(pred[m], geo[m], LAMBDA))
    eng = GammaEngine(strata_idx, vecs)

    return {
        "strata_idx": strata_idx, "coast_flat": coast_flat,
        "stratum_of_pos": stratum_of_pos, "n_seg": n_seg, "eng": eng,
        "w_phys": pred["betweenness"], "w_geo": geo["betweenness"],
        "rankpct_phys": (rankdata(pred["betweenness"]) - 0.5) / n_seg,
        "rankpct_geo": (rankdata(geo["betweenness"]) - 0.5) / n_seg,
        "n_strata": len(strata_idx),
    }


def trial_pvalues(eng, w, rng, b=B_SEQ):
    """(p_tier1, p_tier2, picked_betweenness) for one trial.

    This is the body of g6_tier1_size.py's run_cell loop (its lines 98-113),
    lifted unchanged except that it RETURNS the two p-values instead of
    thresholding them at a single ALPHA -- which is the whole point: the
    sequential grid needs the same p compared against seven alphas.
    """
    res = eng.run_gamma(w, rng, [GAMMA], b)
    z1 = {m: res[((1, m), GAMMA)] for m in MECHS}
    z2 = {m: res[((f"L{LAMBDA}", m), GAMMA)] for m in MECHS}

    p1 = minp({m: z1[m]["obs"] for m in MECHS},
              {m: z1[m]["null"] for m in MECHS}, b)

    o1 = np.array([z1[m]["obs"] for m in MECHS])
    n1 = np.stack([z1[m]["null"] for m in MECHS])
    o2 = np.array([z2[m]["obs"] for m in MECHS])
    n2 = np.stack([z2[m]["null"] for m in MECHS])
    pick = int(np.argmax(o1))
    p2 = perm_p(o2[pick],
                n2[np.argmax(n1, axis=0), np.arange(n1.shape[1])], b)
    return p1, p2, MECHS[pick] == "betweenness"


def draw_counts(world, n_ev, dgp, tex, rng):
    """One synthetic event-count vector.

    dgp = "phys" : localities driven by the physics predictor at the
                   texture's k (the DGP the power cells live under)
          "geo"  : localities driven by COASTAL GEOMETRY alone at the same
                   k -- Sec 9.2's specificity DGP
          "null" : weight None, k = 0, localities uniform over coast
                   positions -- Sec 9.1's size DGP; the predictor is absent
                   from the generating process entirely
    Mirrors tier2_rescue_frontier.draw_counts (its lines 155-163).
    """
    if dgp == "null":
        return event_counts_p(n_ev, world["n_seg"], world["coast_flat"],
                              world["stratum_of_pos"], rng, None, 0.0,
                              tex["frac"], tex["geom_p"])
    w = world["w_geo"] if dgp == "geo" else world["w_phys"]
    return event_counts_p(n_ev, world["n_seg"], world["coast_flat"],
                          world["stratum_of_pos"], rng, w, tex["k"],
                          tex["frac"], tex["geom_p"])


def se_of(p, trials):
    return round(float((p * (1 - p) / trials) ** 0.5), 4)


def run_cell(world, texture_name, n_ev, dgp, seed, trials=TRIALS, b=B_SEQ):
    """One (texture, n, dgp) cell: fire counts at every alpha, both tiers.

    Fire COUNTS are stored alongside the rates so that every rate and every
    standard error in the report is exactly recomputable from the artifact
    (G3 discipline: no number may exist only in prose, and a rounded rate is
    not a recomputable one).
    """
    tex = TEXTURES[texture_name]
    rng = np.random.default_rng(seed)
    eng = world["eng"]
    ruler = world["rankpct_geo"] if dgp == "geo" else world["rankpct_phys"]
    idx_seg = np.arange(world["n_seg"])

    fire1 = {a: 0 for a in ALPHAS}
    fire2 = {a: 0 for a in ALPHAS}
    picks = 0
    eauc = []
    t0 = time.time()
    for _ in range(trials):
        c = draw_counts(world, n_ev, dgp, tex, rng)
        eauc.append(float(ruler[np.repeat(idx_seg, c)].mean()))
        p1, p2, pb = trial_pvalues(eng, wtrans(c, TRANSFORM), rng, b)
        picks += int(pb)
        for a in ALPHAS:
            fire1[a] += p1 < a
            fire2[a] += p2 < a

    r1 = {a: fire1[a] / trials for a in ALPHAS}
    r2 = {a: fire2[a] / trials for a in ALPHAS}
    return {
        "texture": texture_name, "dgp": dgp, "n_ev": n_ev,
        "k": tex["k"], "frac": tex["frac"], "geom_p": tex["geom_p"],
        "seed": seed, "trials": trials, "b_draws": b,
        "gamma": GAMMA, "lambda": LAMBDA, "transform": TRANSFORM,
        "event_auc_mean": round(float(np.mean(eauc)), 4),
        "event_auc_se": round(float(np.std(eauc) / np.sqrt(trials)), 5),
        "gate_picked_betweenness": round(picks / trials, 4),
        "tier1_fire_count": {str(a): int(fire1[a]) for a in ALPHAS},
        "tier2_fire_count": {str(a): int(fire2[a]) for a in ALPHAS},
        "tier1_rate": {str(a): round(r1[a], 4) for a in ALPHAS},
        "tier2_rate": {str(a): round(r2[a], 4) for a in ALPHAS},
        "tier1_se": {str(a): se_of(r1[a], trials) for a in ALPHAS},
        "tier2_se": {str(a): se_of(r2[a], trials) for a in ALPHAS},
        "seconds": round(time.time() - t0, 1),
    }


def main():
    world = build_world()
    print(f"world: {world['n_strata']} strata, {world['n_seg']} segments")
    print(f"power grid: {len(TEXTURES)} textures x {len(N_GRID)} n, "
          f"{TRIALS} trials, B={B_SEQ}, alphas {ALPHAS}")

    seed_map = build_seed_map(TEXTURES, N_GRID_WAVE1, N_GRID_EXT,
                              SEED_BASE, SEED_BASE_EXT)
    cells = []
    seeds = {}
    for texture_name in TEXTURES:
        for n_ev in N_GRID:
            seed = seed_map[(texture_name, n_ev)]
            seeds[f"{texture_name}|phys|n{n_ev}"] = seed
            c = run_cell(world, texture_name, n_ev, "phys", seed)
            cells.append(c)
            print(f"  {texture_name:12s} n={n_ev:3d} seed={seed} "
                  f"eAUC={c['event_auc_mean']:.4f} "
                  f"T1@.02={c['tier1_rate']['0.02']:.4f} "
                  f"T1@.05={c['tier1_rate']['0.05']:.4f} "
                  f"T2@.005={c['tier2_rate']['0.005']:.4f} "
                  f"T2@.045={c['tier2_rate']['0.045']:.4f} "
                  f"T2@.05={c['tier2_rate']['0.05']:.4f} "
                  f"({c['seconds']:.0f}s)", flush=True)

    def look(cell):
        if cell["n_ev"] in LOOK1_N:
            return "look1"
        if cell["n_ev"] in LOOK2_N:
            return "look2"
        return "off-schedule (prerequisite 3a/3b cell only)"

    # Working-split power at the cells the split actually spends alpha at.
    split_table = []
    for cell in cells:
        lk = look(cell)
        if not lk.startswith("look"):
            continue
        for tier in (1, 2):
            for label, split in (("working", WORKING_SPLIT),
                                 ("alternative", ALT_SPLIT)):
                a = split[f"tier{tier}"][lk]
                split_table.append({
                    "split": label, "tier": tier, "look": lk,
                    "texture": cell["texture"], "n_ev": cell["n_ev"],
                    "alpha": a,
                    "power": cell[f"tier{tier}_rate"][str(a)],
                    "se": cell[f"tier{tier}_se"][str(a)],
                    "seed": cell["seed"], "trials": cell["trials"]})

    # --- where does Tier-2 power cross 0.80? ------------------------------
    # Computed by measurement, never by interpolation (Sec 7.2, Sec 8.4
    # rule 2): the crossing is the SMALLEST MEASURED n whose lower 95%
    # bound clears the bar, and the artifact also records the smallest n
    # whose point estimate clears it, because those can differ and the
    # difference is exactly what Sec 8.2's threshold turns on.
    POWER_BAR = 0.80
    crossing = {}
    for texture_name in TEXTURES:
        rows = sorted((c for c in cells if c["texture"] == texture_name),
                      key=lambda c: c["n_ev"])
        for a in ALPHAS:
            pt = [c["n_ev"] for c in rows
                  if c["tier2_rate"][str(a)] >= POWER_BAR]
            lo = [c["n_ev"] for c in rows
                  if c["tier2_rate"][str(a)] - 1.96 * c["tier2_se"][str(a)]
                  >= POWER_BAR]
            crossing[f"{texture_name}|{a}"] = {
                "smallest_measured_n_point_estimate_at_or_above_080":
                    min(pt) if pt else None,
                "smallest_measured_n_lower95_at_or_above_080":
                    min(lo) if lo else None,
                "n_measured": [c["n_ev"] for c in rows],
                "tier2_power_by_n": {str(c["n_ev"]): c["tier2_rate"][str(a)]
                                     for c in rows},
                "tier2_se_by_n": {str(c["n_ev"]): c["tier2_se"][str(a)]
                                  for c in rows},
                "reached_on_this_grid": bool(pt)}

    report = {
        "purpose": (
            "Power grid for the two-look group-sequential amendment to "
            "PREREGISTRATION_v3 (workorder prereg-v3-seal-and-run). Measures "
            "the REGISTERED R1 stack -- per-stratum standardised T* at "
            "gamma = 1, Tier-1 min-p over {betweenness, access}, Tier 2 read "
            "at the Tier-1-gated mechanism with selection recomputed inside "
            "every null draw -- against the alpha levels a per-tier "
            "Bonferroni split would spend at Look 1 and Look 2, at both "
            "admissible texture arms. Nothing is tuned: gamma, lambda, the "
            "transform, the mechanism order and the eAUC 0.750 effect size "
            "are frozen; alpha, n and the texture arm are the only axes. "
            "Synthetic throughout; the registered shift+reflection null is "
            "unchanged."),
        "blindness": (
            "SYNTHETIC ONLY. data/sites.json is never read and is never "
            "joined to data/prediction_vectors.json. The real record enters "
            "only through the texture parameters, which were tuned at k = 0 "
            "against published anchor counts (free under Amendment 1)."),
        "lineage": ["data/tier2_rescue_stack.json",
                    "data/tier2_rescue_frontier.json",
                    "data/g6_tier1_size.json",
                    "data/texture_quantile_retune.json",
                    "data/texture_k_sensitivity.json",
                    "data/power_075_n70_80.json"],
        "registers": {
            "tier1": ("z = raw physics ranks; gamma = 1 per-stratum "
                      "standardisation (Sec 5.2); min-p over "
                      "{betweenness, access} calibrated against the per-draw "
                      "minimum (Sec 5.3)"),
            "tier2": ("z = rank-residualized physics at lambda = 1; "
                      "gamma = 1; read at the mechanism Tier 1 selects, "
                      "selection recomputed inside every null draw "
                      "(Sec 5.3), ties to betweenness"),
            "shared_draws": ("one (lag, reflection) draw per stratum per "
                             "trial, used by both tiers and both mechanisms "
                             "(Sec 5.1 as amended)"),
            "code_reuse": ("GammaEngine and resid_rank_lambda imported from "
                           "tier2_rescue_frontier.py; perm_p, minp and the "
                           "primary TEXTURE from tier2_rescue_screen.py; "
                           "wtrans from power_study_v3.py; event_counts_p "
                           "from texture_k_check.py; load_world / "
                           "load_predictors from test_preregistered.py. "
                           "trial_pvalues() is g6_tier1_size.py's per-trial "
                           "body returning p-values instead of thresholding "
                           "at one alpha.")},
        "dgp": {"name": "physics", "weight": "pred['betweenness']",
                "k": "per texture arm; tuned to realize eAUC 0.750 at n = 50",
                "effect_size": "event-AUC 0.750, the declared minimum "
                               "interesting effect (Sec 6.3) -- FIXED"},
        "seed_base": SEED_BASE,
        "seed_base_extension": SEED_BASE_EXT,
        "seeds": seeds,
        "seed_note": (
            "one fresh seed per cell, 202609xx series continuing from "
            "20260910 (g6_tier1_size.py), PINNED per (texture, n) rather "
            f"than derived from loop position. Wave 1 (n in {N_GRID_WAVE1}) "
            f"uses {SEED_BASE}-{SEED_BASE + 2 * len(N_GRID_WAVE1) - 1} and is "
            "unchanged from the run committed as 0660df2; wave 2 "
            f"(n in {N_GRID_EXT}) uses {SEED_BASE_EXT}-"
            f"{SEED_BASE_EXT + 2 * len(N_GRID_EXT) - 1}. Pinning is what "
            "makes the extension additive rather than a renumbering of every "
            "published cell. Distinct from 20260809/810/811/812/813/814/815/"
            "816, 20260901-905, 20260910 and seq_size_grid.py's block. "
            "Per-cell seeding (rather than one stream) makes each cell "
            "independently recomputable from this artifact."),
        "waves": {
            "wave1": {"n": N_GRID_WAVE1, "date": "2026-08-13",
                      "seed_base": SEED_BASE,
                      "commit": "0660df2",
                      "note": "the original sequential grid"},
            "wave2": {"n": N_GRID_EXT, "date": "2026-08-13",
                      "seed_base": SEED_BASE_EXT,
                      "note": ("extension approved by the supervisor to "
                               "locate the Tier-2 80% crossing at the "
                               "working split's Look-2 alpha = .045, which "
                               "wave 1 showed is above n = 65")}},
        "tier2_080_crossing": crossing,
        "tier2_080_crossing_note": (
            "Located by measurement on the measured n grid, never by "
            "interpolation (Sec 8.4 rule 2). Two locators are recorded "
            "because they can differ and Sec 8.2's T2-2 threshold turns on "
            "which one the amendment adopts: the smallest measured n whose "
            "POINT ESTIMATE reaches 0.80, and the smallest whose LOWER 95% "
            "BOUND does. Sec 7.2 already insists the standard error travels "
            "with the crossing wherever it is quoted, for exactly this "
            "reason."),
        "trials": TRIALS, "b_draws": B_SEQ, "alphas": ALPHAS,
        "n_grid": N_GRID, "transform": TRANSFORM,
        "gamma": GAMMA, "lambda": LAMBDA, "mechs": MECHS,
        "textures": TEXTURES,
        "primary_texture_identity_check": {
            "imported_TEXTURE": TEXTURE,
            "matches_primary": bool(
                TEXTURE["frac"] == TEXTURES["primary"]["frac"]
                and TEXTURE["geom_p"] == TEXTURES["primary"]["geom_p"]
                and TEXTURE["k"] == TEXTURES["primary"]["k"])},
        "registered_alpha_reference": ALPHA,
        "b_draws_note": (
            f"B = {B_SEQ} at every alpha. The requirement is B >= 4000 for "
            "alpha <= .01 and >= 2000 otherwise; one B serves both. The "
            f"attainable p-floor is 1/(1+B) = {1/(1+B_SEQ):.6f}, well below "
            "the smallest alpha measured (.005). Sec 5.4 records that power "
            "is weakly increasing in B, so cells measured at B = 4000 are a "
            "floor for the registered B = 10,000 primary cell."),
        "look_schedule": {"look1_n": LOOK1_N, "look2_n": LOOK2_N,
                          "off_schedule_n": [n for n in N_GRID
                                             if n not in LOOK1_N + LOOK2_N],
                          "off_schedule_note": (
                              "n = 60 is not a sequential cell; it is carried "
                              "so that seal prerequisites 3(a) and 3(b), "
                              "which are stated over n in {50, 55, 60, 65}, "
                              "are covered at alpha = 0.05")},
        "splits": {"working": WORKING_SPLIT, "alternative": ALT_SPLIT},
        "split_table": split_table,
        "prereq_3a": {
            "statement": ("Tier-1 POWER under gamma = 1 at the primary "
                          "texture, n in {50, 55, 60, 65} (Sec 13.17, seal "
                          "prerequisite 3(a))"),
            "cells": {str(c["n_ev"]): {"power": c["tier1_rate"]["0.05"],
                                       "se": c["tier1_se"]["0.05"],
                                       "seed": c["seed"],
                                       "trials": c["trials"]}
                      for c in cells
                      if c["texture"] == "primary"
                      and c["n_ev"] in (50, 55, 60, 65)},
            "alpha": 0.05},
        "prereq_3b": {
            "statement": ("R1 under the pessimistic texture at n in "
                          "{50, 55, 60, 65} (Sec 13.16, seal prerequisite "
                          "3(b)). Sec 7.2's pessimistic row is R0; this is "
                          "the first measurement of R1 on that arm."),
            "cells": {str(c["n_ev"]): {"tier2_power": c["tier2_rate"]["0.05"],
                                       "tier2_se": c["tier2_se"]["0.05"],
                                       "tier1_power": c["tier1_rate"]["0.05"],
                                       "tier1_se": c["tier1_se"]["0.05"],
                                       "event_auc_mean": c["event_auc_mean"],
                                       "seed": c["seed"],
                                       "trials": c["trials"]}
                      for c in cells
                      if c["texture"] == "pessimistic"
                      and c["n_ev"] in (50, 55, 60, 65)},
            "alpha": 0.05},
        "cells": cells,
        "sha256_prediction_vectors": hashlib.sha256(
            (DATA / "prediction_vectors.json").read_bytes()).hexdigest(),
        "sha256_segments": hashlib.sha256(
            (DATA / "segments.npz").read_bytes()).hexdigest(),
    }
    out = DATA / "seq_power_grid.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"-> {out}")


if __name__ == "__main__":
    main()
