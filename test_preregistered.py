#!/usr/bin/env python3
"""The pre-registered p3k14c∪XRONOS test (docs/PREREGISTRATION_p3k14c.md).

Tiered design (referee rounds 1-2, all remedies adopted):

  TIER 1 (pass/fail): do the physics predictors {betweenness, access}
    predict site-hosting segments? Mann-Whitney AUC (mid-ranks) per
    mechanism vs the within-stratum CIRCULAR-SHIFT null (preserves site
    clustering; free shuffling measured anticonservative 0.37-0.42),
    combined by min-p calibrated against the per-draw minimum.

  TIER 2 (claim scope, mandatory in any report): does physics survive
    removal of coastal geometry? Statistic = rank-residualized physics:
    Spearman ranks of physics and its geometric twin, OLS (with
    intercept) of rank(phys) on rank(geo) over ALL segments, residual
    re-ranked, then the identical AUC/min-p/shift-null machinery.
    (Replaces the z-difference statistic D, whose power was measured
    non-monotone and 2-5x lower; referee round 2, item 1.)

  p-convention: p = (1 + #{extreme}) / (1 + B), B = 10,000, alpha 0.05.

Modes:
  --calibrate [--quick]  self-checks, no site data touched:
      type I for both tiers under clustered null sites (target ~0.05,
      free-shuffle comparison shown for the record), the SPECIFICITY row
      (geometry-driven sites: Tier 1 may fire — that is why Tier 2
      exists — Tier 2 must not), and power tables under BOTH DGPs, each
      labelled with the tier whose alternative it represents.
  --run FILE   real test. REFUSES unless the doc says BINDING and the
      calibration self-check passes in the same invocation.
"""

import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

DATA = Path(__file__).parent / "data"
DOC = Path(__file__).parent / "docs" / "PREREGISTRATION_p3k14c.md"
B_DRAWS = 10_000
ALPHA = 0.05
RNG_SEED = 20260809


# ---------------------------------------------------------------------------
# Core machinery
# ---------------------------------------------------------------------------

def coast_order_by_stratum(labels, arc_id, arc_pos):
    out = []
    for s in np.unique(labels):
        idx = np.flatnonzero(labels == s)
        order = np.lexsort((arc_pos[idx], arc_id[idx]))
        out.append(idx[order])
    return out


def mw_auc(pred, mask):
    r = rankdata(pred)                       # mid-ranks
    n1 = int(mask.sum())
    n0 = len(pred) - n1
    if n1 == 0 or n0 == 0:
        return 0.5
    u = r[mask].sum() - n1 * (n1 + 1) / 2.0
    return float(u / (n1 * n0))


def resid_rank(phys, geo):
    """Rank-residualized physics (referee round 2, pinned exactly):
    Spearman ranks, OLS with intercept over ALL segments, residual
    re-ranked."""
    rp, rg = rankdata(phys), rankdata(geo)
    slope, intercept = np.polyfit(rg, rp, 1)
    return rankdata(rp - (intercept + slope * rg))


def shift_draw(mask, strata_idx, rng):
    """Within-stratum circular shift + random reflection (the null)."""
    out = np.zeros_like(mask)
    for idx in strata_idx:
        v = mask[idx]
        if rng.integers(2):
            v = v[::-1]
        out[idx] = np.roll(v, rng.integers(len(idx)))
    return out


def free_draw(mask, strata_idx, rng):
    """Free shuffle -- WRONG null, calibration demonstration only."""
    out = np.zeros_like(mask)
    for idx in strata_idx:
        v = mask[idx].copy()
        rng.shuffle(v)
        out[idx] = v
    return out


def minp_test(preds, mask, strata_idx, draw_fn, rng, b=B_DRAWS):
    """AUC per predictor vs the permutation null; min-p combination
    calibrated against the per-draw minimum. preds: dict name->vector."""
    names = sorted(preds)
    obs = {m: mw_auc(preds[m], mask) for m in names}
    perm = {m: np.empty(b) for m in names}
    for k in range(b):
        pm = draw_fn(mask, strata_idx, rng)
        for m in names:
            perm[m][k] = mw_auc(preds[m], pm)
    p = {m: float((1 + (perm[m] >= obs[m]).sum()) / (1 + b)) for m in names}
    p_perm = {m: (1 + np.argsort(np.argsort(-perm[m]))) / (1 + b) for m in names}
    p_min_obs = min(p.values())
    p_min_perm = np.minimum.reduce([p_perm[m] for m in names])
    p_comb = float((1 + (p_min_perm <= p_min_obs).sum()) / (1 + b))
    return {"auc": {m: round(obs[m], 4) for m in names},
            "p_each": {m: round(p[m], 5) for m in names},
            "p_combined": round(p_comb, 5),
            "winner": min(p, key=p.get)}


def tier1(preds, mask, strata_idx, rng, b=B_DRAWS):
    return minp_test(preds, mask, strata_idx, shift_draw, rng, b)


def tier2(preds, geo_preds, mask, strata_idx, rng, b=B_DRAWS):
    resid = {m: resid_rank(preds[m], geo_preds[m]) for m in preds}
    return minp_test(resid, mask, strata_idx, shift_draw, rng, b)


# ---------------------------------------------------------------------------
# Calibration / power self-checks (synthetic site masks; no site data)
# ---------------------------------------------------------------------------

def clustered_sites(n, strata_idx, rng, n_runs=8, run_len=5, weight=None):
    mask = np.zeros(n, dtype=bool)
    allidx = np.concatenate(strata_idx)
    for _ in range(n_runs):
        if weight is None:
            s = rng.integers(len(allidx) - run_len)
        else:
            w = np.argsort(np.argsort(weight[allidx])) + 1.0
            w = w ** 3
            s = rng.choice(len(allidx), p=w / w.sum())
            s = min(s, len(allidx) - run_len)
        mask[allidx[s:s + run_len]] = True
    return mask


def rate(fn, trials):
    return round(sum(fn() for _ in range(trials)) / trials, 3)


def calibrate_and_power(strata_idx, n, pred, geo, quick=False):
    rng = np.random.default_rng(RNG_SEED)
    trials = 60 if quick else 200
    b = 400 if quick else 1000
    resid = {m: resid_rank(pred[m], geo[m]) for m in pred}
    report = {}

    # --- type I (unweighted clustered sites) --------------------------------
    def t1_null():
        m = clustered_sites(n, strata_idx, rng)
        return tier1(pred, m, strata_idx, rng, b)["p_combined"] < ALPHA

    def t1_free():
        m = clustered_sites(n, strata_idx, rng)
        return minp_test(pred, m, strata_idx, free_draw, rng, b)["p_combined"] < ALPHA

    def t2_null():
        m = clustered_sites(n, strata_idx, rng)
        return tier2(pred, geo, m, strata_idx, rng, b)["p_combined"] < ALPHA

    report["type_I"] = {"tier1_shift": rate(t1_null, trials),
                        "tier1_free_shuffle_DEMO": rate(t1_free, trials),
                        "tier2_shift": rate(t2_null, trials)}
    print("type I (targets: shift ~0.05, free >> 0.05):", report["type_I"])
    ok = (report["type_I"]["tier1_shift"] <= ALPHA * 2.2
          and report["type_I"]["tier2_shift"] <= ALPHA * 2.2)

    # --- specificity: geometry-driven sites ---------------------------------
    spec_trials = max(trials // 2, 30)

    def t1_geo():
        m = clustered_sites(n, strata_idx, rng, 12, 5, weight=geo["betweenness"])
        return tier1(pred, m, strata_idx, rng, b)["p_combined"] < ALPHA

    def t2_geo():
        m = clustered_sites(n, strata_idx, rng, 12, 5, weight=geo["betweenness"])
        return tier2(pred, geo, m, strata_idx, rng, b)["p_combined"] < ALPHA

    report["specificity_geometry_only_sites"] = {
        "tier1_fires": rate(t1_geo, spec_trials),
        "tier2_fires": rate(t2_geo, spec_trials)}
    print("specificity (geometry-only DGP; tier2 must stay ~alpha):",
          report["specificity_geometry_only_sites"])
    ok = ok and report["specificity_geometry_only_sites"]["tier2_fires"] <= ALPHA * 2.4

    # --- power, both DGPs ---------------------------------------------------
    pw_trials = max(trials // 3, 30)
    for dgp_name, weight, target in [
            ("raw_physics (tier1 alternative)", pred["betweenness"], "tier1"),
            ("physics_residual (tier2 alternative)", resid["betweenness"], "tier2")]:
        rows = []
        for n_runs in [4, 8, 12, 16]:
            def t1p():
                m = clustered_sites(n, strata_idx, rng, n_runs, 5, weight=weight)
                return tier1(pred, m, strata_idx, rng, b)["p_combined"] < ALPHA

            def t2p():
                m = clustered_sites(n, strata_idx, rng, n_runs, 5, weight=weight)
                return tier2(pred, geo, m, strata_idx, rng, b)["p_combined"] < ALPHA

            rows.append({"site_segments": n_runs * 5,
                         "tier1_power": rate(t1p, pw_trials),
                         "tier2_power": rate(t2p, pw_trials)})
            print(f"  DGP {dgp_name} ~{n_runs*5} segs: "
                  f"t1 {rows[-1]['tier1_power']} t2 {rows[-1]['tier2_power']}")
        report[f"power_{dgp_name.split(' ')[0]}"] = {"target_tier": target,
                                                     "rows": rows}

    # residual-leakage diagnostic + tripwire (referee round 2 final item):
    # linear rank-OLS can leave a monotone remnant of geometry in the
    # residual. The operative guard is the measured specificity row; the
    # leakage figure is reported, and the tripwire blocks the seal if
    # leakage > 0.15 on either mechanism or tier2 specificity > 2*alpha.
    from scipy.stats import spearmanr
    leakage = {m: round(float(spearmanr(resid[m], rankdata(geo[m])).statistic), 4)
               for m in pred}
    report["residual_leakage_spearman"] = leakage
    tripwire = (max(abs(v) for v in leakage.values()) <= 0.15 and
                report["specificity_geometry_only_sites"]["tier2_fires"]
                <= 2 * ALPHA)
    report["leakage_tripwire_ok"] = bool(tripwire)
    print(f"residual leakage: {leakage}, tripwire "
          f"{'OK' if tripwire else 'TRIPPED -- revisit before seal'}")
    ok = ok and tripwire

    report["calibration_ok"] = bool(ok)
    # pin the exact vectors these tables were derived from (referee final-
    # pass check 1: a stale power table must not survive invisibly)
    import hashlib
    report["sha256_prediction_vectors"] = hashlib.sha256(
        (DATA / "prediction_vectors.json").read_bytes()).hexdigest()
    # quick-mode self-checks must NOT clobber the frozen full-run report
    # (the power table the verdict machinery reads)
    out_name = ("calibration_selfcheck.json" if quick
                else "calibration_report.json")
    with open(DATA / out_name, "w") as f:
        json.dump(report, f, indent=1)
    print("calibration:", "PASS" if ok else "FAIL", f"-> data/{out_name}")
    return ok, report


# ---------------------------------------------------------------------------
# The real, one-shot test (post-freeze; docs/PREREGISTRATION_p3k14c.md)
# ---------------------------------------------------------------------------

MIN_SITE_SEGMENTS = 65        # frozen Postponed threshold (referee ruling)
MIN_INTERESTING_RBC = 0.30    # declared minimum interesting effect


def rbc(auc):
    return 2.0 * auc - 1.0


def load_sites(path, radius="r30"):
    """Site masks + date counts from the sites pipeline output."""
    with open(path) as f:
        s = json.load(f)
    masks = {k: np.array(v, dtype=bool) for k, v in s["masks"][radius].items()}
    counts = {k: np.array(v) for k, v in s["date_counts"].items()}
    return s, masks, counts


def power_sentence(cal_report, n_obs):
    """Mandatory report sentence: 'at the observed n, the test was powered
    at 80% to detect rbc >= X', X read from the frozen power table (raw-
    physics DGP rows, tier1). Below the smallest tabulated n with power
    >= 0.8 under the ceiling effect (rbc ~= 0.48), no expressible effect
    reaches 80% power."""
    rows = (cal_report.get("postponed_threshold_measurements", {})
            .get("large_effect_exponent8_300trials")
            or cal_report["power_raw_physics"]["rows"])
    ns = [r["site_segments"] for r in rows]
    pw = [r["tier1_power"] for r in rows]
    if n_obs >= max(ns) or np.interp(n_obs, ns, pw) >= 0.8:
        return (f"At the observed n = {n_obs} site-hosting segments, the "
                f"test was powered at 80% to detect rbc >= 0.48 (the "
                f"largest effect expressible under the frozen clustering "
                f"model); smaller effects down to the declared minimum "
                f"interesting rbc 0.30 remain under-powered.")
    p_here = float(np.interp(n_obs, ns, pw)) if n_obs >= min(ns) else None
    est = (f"~{p_here:.2f}" if p_here is not None
           else f"well below the {min(pw)} measured at n={min(ns)}")
    return (f"At the observed n = {n_obs} site-hosting segments, NO effect "
            f"expressible under the frozen clustering model reaches 80% "
            f"power (power at the rbc~0.48 ceiling is {est}; the 80% "
            f"crossing sits at ~{MIN_SITE_SEGMENTS}). The test cannot "
            f"inform anywhere in the plausible effect range at this n.")


def grid_eval(masks_by_radius, strata_idx, rng, b=2000):
    """324 evaluated cells: 108 predictor cells x 3 match radii.
    Registered per-cell quantities: tier-1 rbc and tier-2 residual rbc of
    the winning (higher-AUC) mechanism, plus tier-1 p at grid settings."""
    g = np.load(DATA / "grid_vectors.npz")
    n_cells = g["betw"].shape[0]
    out = []
    for r_key, mask in masks_by_radius.items():
        for c in range(n_cells):
            pred = {"betweenness": g["betw"][c], "access": g["acc"][c]}
            geo = {"betweenness": g["geo_b"][c], "access": g["geo_a"][c]}
            res = minp_test(pred, mask, strata_idx, shift_draw, rng, b)
            t1_win = res["winner"]
            t1_rbc = rbc(res["auc"][t1_win])
            resid = {m: resid_rank(pred[m], geo[m]) for m in pred}
            t2_auc = {m: mw_auc(resid[m], mask) for m in resid}
            t2_win = max(t2_auc, key=t2_auc.get)
            out.append({"cell": c, "radius": r_key,
                        "t1_rbc": round(t1_rbc, 4),
                        "t1_p": res["p_combined"],
                        "t1_winner": t1_win,
                        "t2_rbc": round(rbc(t2_auc[t2_win]), 4),
                        "t2_winner": t2_win})
    return out


def season_eval(mask, strata_idx, rng, b=2000):
    g = np.load(DATA / "grid_vectors.npz")
    pred = {"betweenness": g["season_betw"], "access": g["season_acc"]}
    res = minp_test(pred, mask, strata_idx, shift_draw, rng, b)
    return {"auc": res["auc"], "p_combined": res["p_combined"],
            "winner": res["winner"],
            "rbc": round(rbc(res["auc"][res["winner"]]), 4)}


def loso_signs(preds, mask, labels, seg, winner):
    """Tier-1 rbc sign of the winning mechanism, leaving out each stratum."""
    out = {}
    for s in np.unique(labels):
        keep = labels != s
        out[str(int(s))] = round(rbc(mw_auc(preds[winner][keep],
                                            mask[keep])), 4)
    return out


def bootstrap_rbc_ci(pred, mask, rng, n_boot=10_000):
    """Two-sample bootstrap 95% CI on rbc of one predictor."""
    x1, x0 = pred[mask], pred[~mask]
    stats = np.empty(n_boot)
    for i in range(n_boot):
        b1 = rng.choice(x1, len(x1))
        b0 = rng.choice(x0, len(x0))
        r = rankdata(np.concatenate([b1, b0]))
        u = r[:len(b1)].sum() - len(b1) * (len(b1) + 1) / 2.0
        stats[i] = rbc(u / (len(b1) * len(b0)))
    return [round(float(np.percentile(stats, q)), 4) for q in (2.5, 97.5)]


def secondaries(pred, geo, mask, masks_all, counts, labels, strata_idx,
                seg, rng):
    """Pre-registered secondaries 1-6 (bitumen table is qualitative,
    reported in the writeup)."""
    out = {}
    # 1. unstratified primary
    one = [np.arange(len(mask))[np.lexsort((seg["arc_pos"], seg["arc_id"]))]]
    out["unstratified"] = tier1(pred, mask, one, rng)
    # 2. physics-vs-P-only is a predictor-construction variant: covered in
    # the grid's score_floor/T-half axes; noted, not recomputed here.
    # 3. intensity: spearman(predictor, log1p(date count)) on site segments
    from scipy.stats import spearmanr
    m = mask
    if m.sum() >= 3 and counts["r30"][mask].sum() > 0:  # n/a on fallback base
        cnt = counts["r30"].astype(float)

        def shift_pair(mask_, vec, rng_):
            """Shift mask and count vector together (one spatial object,
            same within-stratum roll + reflection)."""
            om, ov = np.zeros_like(mask_), np.zeros_like(vec)
            for idx in strata_idx:
                vm, vv = mask_[idx], vec[idx]
                if rng_.integers(2):
                    vm, vv = vm[::-1], vv[::-1]
                r = rng_.integers(len(idx))
                om[idx], ov[idx] = np.roll(vm, r), np.roll(vv, r)
            return om, ov

        inten = {}
        for name, v in pred.items():
            obs = float(spearmanr(v[m], np.log1p(cnt[m])).statistic)
            perm = np.empty(B_DRAWS)
            for k in range(B_DRAWS):
                pm, pc = shift_pair(m, cnt, rng)
                perm[k] = float(spearmanr(v[pm], np.log1p(pc[pm])).statistic)
            p = float((1 + (perm >= obs).sum()) / (1 + B_DRAWS))
            inten[name] = {"spearman": round(obs, 4), "p": round(p, 5)}
        out["intensity"] = inten
    # 4. per-stratum rbc (winning mechanism defined by tier1 on full)
    full = tier1(pred, mask, strata_idx, rng, 1000)
    win = full["winner"]
    per = {}
    for s in np.unique(labels):
        i = labels == s
        if mask[i].sum() > 0 and (~mask[i]).sum() > 0:
            per[str(int(s))] = round(rbc(mw_auc(pred[win][i], mask[i])), 4)
    out["per_stratum_rbc"] = {"winner": win, "rbc": per}
    # 5. date window +/- 500 y
    for wname, key in [("window_minus500", "minus500_dr0"),
                       ("window_plus500", "plus500_dr0")]:
        wm = masks_all[key]
        out[wname] = {"n_site_segments": int(wm.sum()),
                      "tier1": tier1(pred, wm, strata_idx, rng, 2000)}
    # 6a. reversed-coast placebo (expected null; positive = broken pipeline)
    rev_idx = [idx[::-1] for idx in strata_idx]
    rev_mask = np.zeros_like(mask)
    for idx, ridx in zip(strata_idx, rev_idx):
        rev_mask[idx] = mask[ridx]
    out["placebo_reversed_coast"] = tier1(pred, rev_mask, strata_idx, rng,
                                          2000)
    return out


MODERN_PORTS = {  # secondary 6b, coordinates from the registration's list
    "Jebel Ali": (55.06, 25.01), "Bandar Abbas": (56.28, 27.15),
    "Karachi": (66.98, 24.80), "Salalah": (54.00, 16.95),
    "Sohar": (56.74, 24.36), "Umm Qasr": (47.92, 30.03),
    "Duqm": (57.70, 19.66),
}


def modern_port_mask(seg, n):
    KM = 111.32
    mask = np.zeros(n, dtype=bool)
    for name, (lo, la) in MODERN_PORTS.items():
        c = np.cos(np.radians(la))
        d = np.hypot((seg["seg_lon"] - lo) * KM * c,
                     (seg["seg_lat"] - la) * KM)
        mask[int(np.argmin(d))] = True
    return mask


def run_real(sites_path, fallback=False):
    """The one-shot pre-registered test. Ordered verdict cascade; first
    match wins. On the primary evidence base, Postponed (step 1) stops
    BEFORE any predictor-vs-site statistic is computed -- the record is
    conserved, not spent."""
    seg, labels, strata_idx = load_world()
    n = len(labels)
    pred, geo, v = load_predictors()
    with open(DATA / "calibration_report.json") as f:
        cal = json.load(f)

    sdata, masks, counts = load_sites(sites_path, "r30")
    mask = masks["main_dr0"]
    n_sites = int(mask.sum())
    result = {"sites_file": str(sites_path), "fallback": bool(fallback),
              "n_site_segments_r30": n_sites,
              "n_site_segments_r15": int(sum(sdata["masks"]["r15"]["main_dr0"])),
              "n_site_segments_r50": int(sum(sdata["masks"]["r50"]["main_dr0"])),
              "delta_r_sensitivity_r30": {
                  k: int(sum(sdata["masks"]["r30"][k]))
                  for k in ("main_dr0", "main_drminus", "main_drplus")},
              "power_sentence": power_sentence(cal, n_sites)}

    # ---- verdict cascade, step 1 (primary base only) ----------------------
    if not fallback and n_sites < MIN_SITE_SEGMENTS:
        result["verdict"] = "POSTPONED"
        result["reason"] = (
            f"{n_sites} site-hosting segments < {MIN_SITE_SEGMENTS} "
            f"(frozen threshold). Per the registration, the pre-registered "
            f"fallback evidence base is compiled (blind to model outputs) "
            f"and the identical test run once. A postponement is not a "
            f"null result and must not be reported as evidence against H1.")
        print("VERDICT: POSTPONED --", result["reason"])
        print(result["power_sentence"])
        with open(DATA / "result_preregistered.json", "w") as f:
            json.dump(result, f, indent=1)
        print("wrote data/result_preregistered.json "
              "(no predictor-vs-site statistic was computed)")
        return result

    # ---- full test (fallback base, or n >= threshold) ---------------------
    rng = np.random.default_rng(RNG_SEED)
    print(f"TIER 1 (primary cell, B={B_DRAWS})...")
    t1 = tier1(pred, mask, strata_idx, rng)
    print(" ", t1)
    print("TIER 2 (rank-residualized physics, mandatory)...")
    t2 = tier2(pred, geo, mask, strata_idx, rng)
    print(" ", t2)
    result["tier1"], result["tier2"] = t1, t2

    print("grid: 324 cells at frozen grid settings (B=2000)...")
    grid = grid_eval({r: np.array(sdata["masks"][r]["main_dr0"], bool)
                      for r in ("r15", "r30", "r50")}, strata_idx, rng)
    t1_effects = np.array([c["t1_rbc"] for c in grid])
    t2_effects = np.array([c["t2_rbc"] for c in grid])
    frac_pos = float((t1_effects > 0).mean())
    result["grid"] = {
        "cells": grid,
        "t1_rbc_median": round(float(np.median(t1_effects)), 4),
        "t2_rbc_median": round(float(np.median(t2_effects)), 4),
        "frac_cells_positive": round(frac_pos, 4),
        "p_distribution_quartiles": [round(float(q), 4) for q in
            np.percentile([c["t1_p"] for c in grid], [0, 25, 50, 75, 100])],
    }
    print(f"  grid medians: t1 rbc {result['grid']['t1_rbc_median']}, "
          f"t2 rbc {result['grid']['t2_rbc_median']}, "
          f"{frac_pos:.0%} cells positive")
    result["season_variant"] = season_eval(mask, strata_idx, rng)
    print("  season variant:", result["season_variant"])

    loso = loso_signs(pred, mask, labels, seg, t1["winner"])
    result["loso_rbc"] = loso
    loso_ok = all(x > 0 for x in loso.values())
    ci = bootstrap_rbc_ci(pred[t1["winner"]], mask, rng)
    result["bootstrap_rbc_ci95"] = ci

    # ---- cascade steps 2-5 -------------------------------------------------
    med = result["grid"]["t1_rbc_median"]
    if med <= 0:
        verdict = "FAIL"
        why = f"grid-median effect {med} <= 0"
    elif t1["p_combined"] < ALPHA and frac_pos >= 0.80 and loso_ok:
        verdict = "PASS"
        why = (f"tier-1 p {t1['p_combined']} < 0.05, {frac_pos:.0%} of "
               f"cells positive, LOSO sign survives all strata")
    elif t1["p_combined"] < ALPHA:
        fails = []
        if frac_pos < 0.80:
            fails.append(f"only {frac_pos:.0%} of cells positive (< 80%)")
        if not loso_ok:
            bad = [s for s, x in loso.items() if x <= 0]
            fails.append(f"LOSO sign flips dropping strata {bad}")
        verdict = "INCONCLUSIVE"
        why = f"tier-1 p < 0.05 but robustness failed: {'; '.join(fails)}"
    elif ci[1] >= MIN_INTERESTING_RBC:
        verdict = "INCONCLUSIVE"
        why = (f"p >= 0.05 but bootstrap CI {ci} still includes the "
               f"declared minimum interesting effect +0.30")
    else:
        verdict = "FAIL"
        why = f"p >= 0.05 and bootstrap CI {ci} excludes rbc +0.30"
    result["verdict"], result["reason"] = verdict, why

    # tier-2 claim scope (mandatory in every report)
    t2_pos = rbc(t2["auc"][t2["winner"]]) > 0
    if t2["p_combined"] < ALPHA and t2_pos:
        branch = "tier2_significant_positive"
    elif t2_pos:
        branch = "tier2_positive_not_significant"
    else:
        branch = "tier2_negative"
    result["claim_branch"] = branch

    print("secondaries...")
    result["secondaries"] = secondaries(
        pred, geo, mask, masks, counts, labels, strata_idx, seg, rng)
    result["placebo_modern_ports"] = tier1(
        pred, modern_port_mask(seg, n), strata_idx, rng, 2000)

    print(f"VERDICT: {verdict} -- {why}")
    print(f"claim branch: {branch}")
    print(result["power_sentence"])
    out_name = ("result_preregistered_fallback.json" if fallback
                else "result_preregistered.json")
    with open(DATA / out_name, "w") as f:
        json.dump(result, f, indent=1)
    print(f"wrote data/{out_name}")
    return result


# ---------------------------------------------------------------------------

def load_world():
    seg = np.load(DATA / "segments.npz")
    with open(DATA / "strata.json") as f:
        strata = json.load(f)
    labels = np.array(strata["labels"])
    strata_idx = coast_order_by_stratum(labels, seg["arc_id"], seg["arc_pos"])
    return seg, labels, strata_idx


def load_predictors():
    """Load vectors AND verify they were derived from the artifacts on
    disk (referee: segment-count alone waves through a stale-vector
    state; the hash comparison is the only guard that cannot)."""
    import hashlib
    with open(DATA / "prediction_vectors.json") as f:
        v = json.load(f)
    for stored_key, path in [("sha256_connectivity", DATA / "connectivity_synoptic.npz"),
                             ("sha256_segments", DATA / "segments.npz")]:
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if v.get(stored_key) != actual:
            raise SystemExit(
                f"REFUSED: prediction_vectors.json is stale -- {stored_key} "
                f"does not match {path.name} on disk. Re-run betweenness.py.")
    pred = {"betweenness": np.array(v["betweenness"]),
            "access": np.array(v["access"])}
    geo = {"betweenness": np.array(v["geo_betweenness"]),
           "access": np.array(v["geo_access"])}
    return pred, geo, v


def main():
    seg, labels, strata_idx = load_world()
    n = len(labels)
    quick = "--quick" in sys.argv

    if "--calibrate" in sys.argv:
        pred, geo, v = load_predictors()
        if v.get("n_segments") != n:
            raise SystemExit("prediction_vectors.json segment count mismatch "
                             "-- re-run betweenness.py first")
        ok, _ = calibrate_and_power(strata_idx, n, pred, geo, quick=quick)
        sys.exit(0 if ok else 1)

    if "--run" in sys.argv:
        if "status: BINDING" not in DOC.read_text():
            raise SystemExit("REFUSED: pre-registration is not BINDING.")
        pred, geo, v = load_predictors()
        print("calibration self-check before touching data...")
        ok, _ = calibrate_and_power(strata_idx, n, pred, geo, quick=True)
        if not ok:
            raise SystemExit("REFUSED: calibration self-check failed.")
        fallback = "--fallback" in sys.argv
        sites = (DATA / ("sites_fallback.json" if fallback else "sites.json"))
        run_real(sites, fallback=fallback)
        sys.exit(0)

    print(__doc__)


if __name__ == "__main__":
    main()
