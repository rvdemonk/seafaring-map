#!/usr/bin/env python3
"""The v3 no-go clause: is 80% power reachable at n <= 80?

DESIGN WORK ONLY -- synthetic site processes on the frozen 499-segment
world. No real site record is read; the real record enters only through the
texture parameters, which were fitted to published anchor COUNTS (free under
Amendment 1) and are carried in unchanged from the artifacts named below.

The journal's v3 no-go clause targets 80% power at n = 60-80 clusters and
says v3 does not proceed if no candidate statistic reaches it. Every power
artifact so far stops at n = 65, so the clause is undecidable. This script
extends the two honest textures to n in {70, 80} and answers it.

Two textures are measured, bracketing the record:

  quantile-optimal  (frac 0.40, geom_p 0.55), k* = 2.9104
      from data/texture_quantile_retune.json. Tuned under the registered
      quantile-band convention: the DGP for which the real record is a
      TYPICAL draw (every anchor statistic inside the central 80% band,
      three of four within 0.07 of the median). This is the primary row.

  mean-matched      (frac 0.30, geom_p 0.40), k = 4.1199
      from data/texture_k_sensitivity.json. Tuned by matching the anchor
      statistics as expectations, which overtunes toward clumpiness; it is
      admissible under the band test but further from the median, so it
      serves as the pessimistic arm of the bracket.

Both k values were tuned, on their own texture, to realize mean event-AUC
0.750 at n = 50 -- the declared minimum interesting effect. The realized
eAUC is re-reported at every n here, because it drifts slightly with n.

The registered texture (0.6, 0.5) is deliberately NOT extended: the band
test puts the real record's occupied-segment count in its bottom 8%
(q = 0.084), so it does not describe the record and its higher power
figures are not available to the no-go decision.

Output: data/power_075_n70_80.json
"""

import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

from test_preregistered import resid_rank, load_world, load_predictors
from power_study_v3 import (ShiftEngine, minp_from_engine, wtrans,
                            B_DRAWS, ALPHA, TRANSFORMS)
from texture_k_check import event_counts_p

DATA = Path(__file__).parent / "data"
RNG_SEED = 20260816
TRIALS = 1000
N_NEW = [70, 80]
POWER_BAR = 0.80

TEXTURES = {
    "quantile_optimal": {
        "frac": 0.40, "geom_p": 0.55, "k": 2.9104,
        "source": "data/texture_quantile_retune.json",
        "convention": ("quantile-band: every anchor statistic inside the "
                       "DGP's central 80% band at k=0, n=35, optimum "
                       "minimising sum|q-0.5| -- the DGP under which the "
                       "observed record is jointly most typical"),
        "role": "primary"},
    "mean_matched": {
        "frac": 0.30, "geom_p": 0.40, "k": 4.1199,
        "source": "data/texture_k_sensitivity.json (retuned_k_at_075)",
        "convention": ("mean-matched: anchor statistics matched as target "
                       "expectations under k=0; admissible under the band "
                       "test but further from the median, and biased toward "
                       "clumpiness because the anchor is one realization"),
        "role": "pessimistic bracket"},
}


def load_prior_tier2():
    """Existing n = 50..65 rows for the two textures, for the merged table."""
    prior = {t: {} for t in TEXTURES}
    p = DATA / "texture_quantile_retune.json"
    if p.exists():
        with open(p) as f:
            for c in json.load(f)["power"]["cells"]:
                if c["dgp"] == "phys":
                    prior["quantile_optimal"][c["n_ev"]] = {
                        "event_auc_mean": c["event_auc_mean"],
                        "tier1": c["tier1"], "tier2": c["tier2"]}
    p = DATA / "texture_k_sensitivity.json"
    if p.exists():
        with open(p) as f:
            for c in json.load(f).get("retuned_power", {}).get("cells", []):
                if c.get("basis") == "retuned_k_at_075":
                    prior["mean_matched"][c["n_ev"]] = {
                        "event_auc_mean": c["event_auc_mean"],
                        "tier1": {"capped3": c["tier1_capped3"]},
                        "tier2": {"capped3": c["tier2_capped3"]}}
    return prior


def main():
    seg, labels, strata_idx = load_world()
    pred, geo, _ = load_predictors()
    resid = {m: resid_rank(pred[m], geo[m]) for m in pred}
    coast_flat = np.concatenate(strata_idx)
    stratum_of_pos = np.concatenate(
        [np.full(len(idx), i) for i, idx in enumerate(strata_idx)])
    n_seg = len(labels)

    eng1 = ShiftEngine(strata_idx, {m: rankdata(pred[m]) for m in pred})
    eng2 = ShiftEngine(strata_idx, resid)
    names = sorted(pred)
    wvec = pred["betweenness"]
    rankpct = (rankdata(wvec) - 0.5) / n_seg

    rng = np.random.default_rng(RNG_SEED)
    cells = []

    for tag, spec in TEXTURES.items():
        for n_ev in N_NEW:
            fire1 = {t: 0 for t in TRANSFORMS}
            fire2 = {t: 0 for t in TRANSFORMS}
            eauc = []
            for _ in range(TRIALS):
                c = event_counts_p(n_ev, n_seg, coast_flat, stratum_of_pos,
                                   rng, wvec, spec["k"], spec["frac"],
                                   spec["geom_p"])
                eauc.append(float(rankpct[np.repeat(np.arange(n_seg),
                                                    c)].mean()))
                for t in TRANSFORMS:
                    w = wtrans(c, t)
                    o1, nl1 = eng1.obs_and_null(w, rng)
                    if minp_from_engine(o1, nl1, names) < ALPHA:
                        fire1[t] += 1
                    o2, nl2 = eng2.obs_and_null(w, rng)
                    if minp_from_engine(o2, nl2, names) < ALPHA:
                        fire2[t] += 1
            cell = {"texture": tag, "dgp": "phys", "k": spec["k"],
                    "frac": spec["frac"], "geom_p": spec["geom_p"],
                    "n_ev": n_ev, "trials": TRIALS,
                    "event_auc_mean": round(float(np.mean(eauc)), 4),
                    "tier1": {t: round(fire1[t] / TRIALS, 3)
                              for t in TRANSFORMS},
                    "tier2": {t: round(fire2[t] / TRIALS, 3)
                              for t in TRANSFORMS}}
            cells.append(cell)
            print(f"{tag:17s} n={n_ev:3d} eAUC={cell['event_auc_mean']:.4f}  "
                  f"t1 {cell['tier1']}  t2 {cell['tier2']}", flush=True)

    # ---- merged tier-2 tables and the no-go answer ----------------------
    prior = load_prior_tier2()
    merged, verdict = {}, {}
    for tag in TEXTURES:
        rows = dict(prior[tag])
        for c in cells:
            if c["texture"] == tag:
                rows[c["n_ev"]] = {"event_auc_mean": c["event_auc_mean"],
                                   "tier1": c["tier1"], "tier2": c["tier2"]}
        merged[tag] = {str(n): rows[n] for n in sorted(rows)}

        reach = {}
        for t in TRANSFORMS:
            hits = [n for n in sorted(rows)
                    if t in rows[n]["tier2"]
                    and rows[n]["tier2"][t] >= POWER_BAR]
            reach[t] = min(hits) if hits else None
        best_n = [v for v in reach.values() if v is not None]
        max_t2 = max((rows[n]["tier2"].get("capped3", 0.0)
                      for n in rows), default=0.0)
        verdict[tag] = {
            "tier2_reaches_080_at_n_by_transform": reach,
            "any_transform_reaches_080_at_or_below_80":
                bool(best_n),
            "smallest_n_any_transform": min(best_n) if best_n else None,
            "max_tier2_capped3_observed": max_t2,
            "max_n_measured": max(rows)}

    print()
    for tag in TEXTURES:
        print(f"{tag} tier2 capped3 by n: "
              + "  ".join(f"{n}:{merged[tag][n]['tier2'].get('capped3')}"
                          for n in merged[tag]))
        v = verdict[tag]
        print(f"  reaches 0.80 at n <= 80: "
              f"{'YES at n=' + str(v['smallest_n_any_transform']) if v['any_transform_reaches_080_at_or_below_80'] else 'NO'}"
              f"   (by transform: {v['tier2_reaches_080_at_n_by_transform']})")

    any_pass = any(verdict[t]["any_transform_reaches_080_at_or_below_80"]
                   for t in TEXTURES)
    primary = verdict["quantile_optimal"]
    answer = (
        f"Under the primary (quantile-optimal) texture at the declared "
        f"minimum interesting effect of event-AUC 0.750, Tier-2 power "
        f"{'REACHES' if primary['any_transform_reaches_080_at_or_below_80'] else 'DOES NOT REACH'} "
        f"0.80 at any n <= 80"
        + (f" (smallest n = {primary['smallest_n_any_transform']})."
           if primary["any_transform_reaches_080_at_or_below_80"]
           else f"; the maximum Tier-2 capped3 observed is "
                f"{primary['max_tier2_capped3_observed']} at n = 80.")
        + " Under the pessimistic mean-matched texture, Tier-2 power "
        + (f"reaches 0.80 at n = "
           f"{verdict['mean_matched']['smallest_n_any_transform']}."
           if verdict["mean_matched"][
               "any_transform_reaches_080_at_or_below_80"]
           else f"does not reach 0.80 at any n <= 80; its maximum Tier-2 "
                f"capped3 is "
                f"{verdict['mean_matched']['max_tier2_capped3_observed']} "
                f"at n = 80.")
        + " Tier 1 is reported per cell and is far stronger; the no-go "
          "clause is quoted here on Tier 2, the tier that carries the "
          "registered verdict.")
    print()
    print(answer)

    report = {
        "purpose": ("Extend the eAUC-0.750 power basis to n in {70, 80} so "
                    "the v3 no-go clause (80% power at n = 60-80, else v3 "
                    "does not proceed) is decidable. Synthetic throughout; "
                    "no real mask touched."),
        "no_go_clause": ("journal: targeting 80% power at n = 60-80 "
                         "clusters; if no candidate reaches power, v3 does "
                         "not proceed"),
        "convention": {
            "statement": ("Texture parameters are carried in unchanged from "
                          "the artifacts named per texture. The primary "
                          "texture is tuned under the quantile-band "
                          "convention: for each anchor statistic the anchor "
                          "value's quantile position in the DGP's sampling "
                          "distribution at k=0, n=35 (mid-quantile "
                          "q = (P(X<a)+P(X<=a))/2) must lie in [0.10, 0.90], "
                          "and the optimum minimises sum|q-0.5|. The DGP "
                          "must make the real record a TYPICAL draw, not "
                          "sit at its mean."),
            "registered_texture_excluded": (
                "(frac 0.6, geom_p 0.5) is not extended: the band test puts "
                "the record's occupied-segment count at q = 0.084 in its "
                "sampling distribution, so it does not describe the record "
                "and its higher power figures are unavailable to the no-go "
                "decision."),
            "effect_ruler": ("Tier-1 raw-physics event-AUC, matching "
                             "event_auc_mean in every power artifact; k was "
                             "tuned per texture to realize 0.750 at n = 50")},
        "seeds": {"rng_seed": RNG_SEED,
                  "lineage": ("20260810 parent study, 20260812 matched 0.75, "
                              "20260813 k-orthogonality, 20260814 harsh "
                              "0.75, 20260815 quantile re-tune, 20260816 "
                              "these cells -- no shared draw sequence")},
        "b_draws": B_DRAWS, "alpha": ALPHA, "trials": TRIALS,
        "transforms": TRANSFORMS, "n_new": N_NEW, "power_bar": POWER_BAR,
        "textures": TEXTURES,
        "new_cells": cells,
        "merged_by_texture": merged,
        "merged_note": ("n = 50..65 rows are carried from the source "
                        "artifacts for context and were measured under "
                        "seeds 20260813/20260815; only n = 70 and 80 are "
                        "new here. The mean-matched rows below n = 70 "
                        "recorded capped3 only. Because the merged row "
                        "mixes seeds, it is not monotone in n: mean-matched "
                        "capped3 reads 0.761 at n = 65 and 0.743 at n = 70. "
                        "At 1000 trials the Monte Carlo SE is about 0.014, "
                        "so that dip is within noise and the n = 65 value "
                        "should not be read as a local peak."),
        "verdict": verdict,
        "answer": answer,
        "sha256_prediction_vectors": hashlib.sha256(
            (DATA / "prediction_vectors.json").read_bytes()).hexdigest(),
        "sha256_sites": hashlib.sha256(
            (DATA / "sites.json").read_bytes()).hexdigest(),
    }

    out = DATA / "power_075_n70_80.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"-> {out}")


if __name__ == "__main__":
    main()
