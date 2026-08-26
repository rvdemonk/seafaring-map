---
created: 2026-08-13
status: MEASUREMENT REPORT
tags: [seafaring-map, preregistration, v3, group-sequential, power, size, tier1, tier2, measurement]
source: "Workorder prereg-v3-seal-and-run, Approach step 1: measure the power/size grid for a two-look group-sequential amendment with a per-tier Bonferroni alpha split. Run 2026-08-13."
purpose: Supply every (n, alpha) power and size cell the sequential amendment needs, measured on synthetic DGPs from committed artifacts with persisted per-cell seeds
---

# Sequential-design measurements: the power and size grid for two looks

**Headline. The split is affordable at Tier 1 and nearly free at Tier 2 —
but the amendment breaks §8.2's Tier-2 branch threshold.** At the working
split, Look 1 (n = 38) has Tier-1 power **.6638 ± .0033** at α = .02 and
Tier-2 power **.2221 ± .0029** at α = .005: Look 1 is, for practical
purposes, a Tier-1-only look. At Look 2 the Bonferroni cost is small —
Tier 2 loses **1.5 points** against the sealed one-shot α = .05, Tier 1
loses **4.3 points** at n = 55. Size and specificity hold at every α on the
grid: all 84 null-DGP cells lie inside [0.6α, 1.4α] and all 42
geometry-only Tier-2 cells clear the §9.2 gate of 2α.

The finding that needs a decision, not just a table: **§7.2's "measured 80%
crossing for R1 is n = 65" does not survive the split.** At the working
Look-2 α = .045, Tier-2 power at n = 65 is **.7837 ± .0029** — 5.6 standard
errors *below* 0.80. Even at α = .05, an independent 20,000-trial
measurement reads **.7991 ± .0028**, which pools with the frontier's .809 to
**.8007 ± .0026** over 24,000 trials: the crossing sits *on* the bar, not
1.5 SE above it as §7.2 currently says. §8.2's T2-2 branch and §8.4's power
sentence both hang off that number.

Two seal prerequisites fall out as by-products and are discharged below:
**3(a)** (Tier-1 power at γ = 1) and **3(b)** (R1 under the pessimistic
texture).

Everything below is read from `data/seq_power_grid.json` and
`data/seq_size_grid.json`. No number in this document exists only in prose.

---

## 1. What was measured, and what was not touched

**Blindness.** Synthetic throughout. `data/sites.json` is never read and is
never joined to `data/prediction_vectors.json`. The real record enters only
through the texture parameters, which were tuned at k = 0 against published
anchor counts and are free under Amendment 1. This is the G3 discipline
recorded in `docs/TIER2_RESCUE.md` §1.1's correction block: every number
here is recomputable from a committed artifact, and no cell was measured
that is not persisted.

**The procedure is the registered R1 stack, unchanged.** γ = 1, λ = 1,
capped3, mechanism order `[betweenness, access]` with ties to betweenness,
effect size fixed at event-AUC 0.750. Tier 1 is per-stratum standardised
`T*` with min-p over both mechanisms calibrated against the per-draw
minimum (§5.2, §5.3); Tier 2 is the rank-residualized statistic read at the
mechanism Tier 1 selects, selection recomputed inside every null draw. Both
tiers read the same shared draws (§5.1). **Nothing was tuned.** The only new
axes are α, n, and the texture arm.

**Code reuse, so the statistic is the same object code the rescue artifacts
ran.** `seq_power_grid.py` imports `GammaEngine` and `resid_rank_lambda`
from `tier2_rescue_frontier.py`; `perm_p`, `minp` and the primary `TEXTURE`
from `tier2_rescue_screen.py`; `wtrans` from `power_study_v3.py`;
`event_counts_p` from `texture_k_check.py`; `load_world` /
`load_predictors` from `test_preregistered.py`. Nothing is reimplemented.

One function is *lifted* rather than imported, because the original is
nested inside `main()` and cannot be imported: `trial_pvalues()` in
`seq_power_grid.py` is the body of `g6_tier1_size.py`'s per-trial loop
(its lines 98–113), changed in exactly one respect — it **returns** the two
p-values instead of thresholding them at a single `ALPHA`. That is the whole
point of the grid: one p-value, compared against seven α levels, so the α
column costs nothing beyond a comparison. Vector construction
(`build_world()`) reproduces `g6_tier1_size.py` lines 84–89; `draw_counts()`
reproduces `tier2_rescue_frontier.py` lines 155–163.

`seq_size_grid.py` imports `ALPHAS`, `B_SEQ`, `TRIALS`, `TEXTURES`,
`build_world` and `run_cell` from `seq_power_grid.py`, so the size cells and
the power cells are the same procedure **by construction rather than by
inspection** — they differ only in the DGP argument.

**Measurement parameters.** 20,000 trials per cell, B = 4000 null draws per
trial, at every α. The contract's floor is 2000 trials (4000 where
wall-clock permits) and B ≥ 4000 for α ≤ .01; the engine runs at ~1.9
ms/trial, so the whole 24-cell campaign costs 16 minutes of CPU and the
extra resolution is bought for nothing. It matters most at the small Look-1
α: at 4000 trials an α = .005 size cell would contain only ~20 fires. The
attainable p-floor is 1/(1+B) = 0.00025, well below the smallest α measured.
Per §5.4, power is weakly increasing in B, so cells at B = 4000 are a floor
for the registered B = 10,000 primary cell.

**Seeds.** One fresh seed **per cell**, not one stream for the run, so any
single cell is independently recomputable from the artifact without
replaying the cells before it. Power grid: **20260911–20260922**. Size grid:
**20260931–20260942**. Both continue the 202609xx series from 20260910
(`g6_tier1_size.py`) and are disjoint from 20260809–816, 20260901–905 and
20260910. Every seed is written into its cell in the artifact.

**Two textures**, both admissible arms of the §11 bracket:

| arm | frac | geom_p | k | role |
|---|---|---|---|---|
| primary | 0.40 | 0.55 | 2.9104 | quantile-optimal; carries the registered power claim |
| pessimistic | 0.30 | 0.40 | 4.1199 | mean-matched bracket (§11.3) |

Realized event-AUC is reported per cell, because a row label is not a
measurement (F26). Every physics cell lands in **0.7487–0.7514**, on the
declared 0.750 rung.

---

## 2. Power — primary texture, physics DGP

Realized eAUC and per-cell seed are carried in each row. All cells: 20,000
trials, B = 4000, `data/seq_power_grid.json`.

### 2.1 Tier 1

| n | realized eAUC | α=.005 | α=.01 | α=.02 | α=.03 | α=.04 | α=.045 | α=.05 | seed |
|---|---|---|---|---|---|---|---|---|---|
| 38 | 0.7501 | .4140 ± .0035 | .5407 ± .0035 | **.6638 ± .0033** | .7341 ± .0031 | .7815 ± .0029 | .7992 ± .0028 | .8158 ± .0027 | 20260911 |
| 40 | 0.7504 | .4436 ± .0035 | .5698 ± .0035 | **.6885 ± .0033** | .7575 ± .0030 | .8027 ± .0028 | .8202 ± .0027 | .8354 ± .0026 | 20260912 |
| 50 | 0.7498 | .5706 ± .0035 | .6911 ± .0033 | .8000 ± .0028 | **.8540 ± .0025** | .8852 ± .0023 | .8966 ± .0022 | .9055 ± .0021 | 20260913 |
| 55 | 0.7497 | .6265 ± .0034 | .7368 ± .0031 | .8313 ± .0026 | **.8799 ± .0023** | .9060 ± .0021 | .9153 ± .0020 | .9233 ± .0019 | 20260914 |
| 60 | 0.7491 | .6772 ± .0033 | .7816 ± .0029 | .8689 ± .0024 | .9067 ± .0021 | .9287 ± .0018 | .9379 ± .0017 | .9448 ± .0016 | 20260915 |
| 65 | 0.7487 | .7195 ± .0032 | .8176 ± .0027 | .8885 ± .0022 | **.9205 ± .0019** | .9420 ± .0017 | .9495 ± .0015 | .9554 ± .0015 | 20260916 |

Bold = the working split's cells (Look 1 α = .02 at n = 38/40; Look 2
α = .03 at n = 50/55/65). **n = 60 is not a sequential cell** — it is
carried only because prerequisites 3(a) and 3(b) are stated over
n ∈ {50, 55, 60, 65}.

### 2.2 Tier 2

| n | realized eAUC | α=.005 | α=.01 | α=.02 | α=.03 | α=.04 | α=.045 | α=.05 | seed |
|---|---|---|---|---|---|---|---|---|---|
| 38 | 0.7501 | **.2221 ± .0029** | .3106 ± .0033 | .4234 ± .0035 | .4953 ± .0035 | .5483 ± .0035 | .5696 ± .0035 | .5895 ± .0035 | 20260911 |
| 40 | 0.7504 | **.2410 ± .0030** | .3342 ± .0033 | .4489 ± .0035 | .5208 ± .0035 | .5733 ± .0035 | .5957 ± .0035 | .6145 ± .0034 | 20260912 |
| 50 | 0.7498 | .3231 ± .0033 | .4238 ± .0035 | .5374 ± .0035 | .6087 ± .0035 | .6612 ± .0033 | **.6821 ± .0033** | .6998 ± .0032 | 20260913 |
| 55 | 0.7497 | .3579 ± .0034 | .4677 ± .0035 | .5831 ± .0035 | .6532 ± .0034 | .7003 ± .0032 | **.7207 ± .0032** | .7365 ± .0031 | 20260914 |
| 60 | 0.7491 | .4039 ± .0035 | .5108 ± .0035 | .6240 ± .0034 | .6925 ± .0033 | .7401 ± .0031 | .7597 ± .0030 | .7741 ± .0030 | 20260915 |
| 65 | 0.7487 | .4453 ± .0035 | .5544 ± .0035 | .6646 ± .0033 | .7256 ± .0032 | .7671 ± .0030 | **.7837 ± .0029** | .7991 ± .0028 | 20260916 |

**Look 1 is not a Tier-2 event.** At the working split's α = .005 and the
corpus the trigger can deliver now, Tier-2 power is .22–.24. A Tier-2
positive at Look 1 would be real evidence (specificity holds — §4), but the
design should not be described as giving Tier 2 an early shot. It gives
Tier 1 an early shot and buys a Tier-2 lottery ticket for half a point of α.

---

## 3. Power — pessimistic texture (prerequisite 3(b))

Same procedure, same seeds discipline, texture (0.30, 0.40) at k = 4.1199.
**This is the first measurement of R1 on the pessimistic arm** — §7.2's
pessimistic row is R0, and §13.16 / prerequisite 3(b) record the gap.

### 3.1 Tier 1

| n | realized eAUC | α=.005 | α=.01 | α=.02 | α=.03 | α=.04 | α=.045 | α=.05 | seed |
|---|---|---|---|---|---|---|---|---|---|
| 38 | 0.7512 | .3601 ± .0034 | .4819 ± .0035 | **.6100 ± .0034** | .6866 ± .0033 | .7385 ± .0031 | .7581 ± .0030 | .7759 ± .0029 | 20260917 |
| 40 | 0.7514 | .3978 ± .0035 | .5246 ± .0035 | **.6524 ± .0034** | .7260 ± .0032 | .7721 ± .0030 | .7894 ± .0029 | .8060 ± .0028 | 20260918 |
| 50 | 0.7509 | .5198 ± .0035 | .6464 ± .0034 | .7562 ± .0030 | **.8182 ± .0027** | .8560 ± .0025 | .8698 ± .0024 | .8812 ± .0023 | 20260919 |
| 55 | 0.7511 | .5541 ± .0035 | .6777 ± .0033 | .7830 ± .0029 | **.8360 ± .0026** | .8679 ± .0024 | .8814 ± .0023 | .8939 ± .0022 | 20260920 |
| 60 | 0.7505 | .6214 ± .0034 | .7341 ± .0031 | .8309 ± .0027 | .8771 ± .0023 | .9062 ± .0021 | .9175 ± .0019 | .9250 ± .0019 | 20260921 |
| 65 | 0.7504 | .6784 ± .0033 | .7826 ± .0029 | .8647 ± .0024 | **.9046 ± .0021** | .9280 ± .0018 | .9370 ± .0017 | .9440 ± .0016 | 20260922 |

### 3.2 Tier 2

| n | realized eAUC | α=.005 | α=.01 | α=.02 | α=.03 | α=.04 | α=.045 | α=.05 | seed |
|---|---|---|---|---|---|---|---|---|---|
| 38 | 0.7512 | **.1935 ± .0028** | .2764 ± .0032 | .3841 ± .0034 | .4530 ± .0035 | .5058 ± .0035 | .5307 ± .0035 | .5521 ± .0035 | 20260917 |
| 40 | 0.7514 | **.2162 ± .0029** | .3038 ± .0033 | .4123 ± .0035 | .4827 ± .0035 | .5365 ± .0035 | .5583 ± .0035 | .5779 ± .0035 | 20260918 |
| 50 | 0.7509 | .2887 ± .0032 | .3892 ± .0034 | .5009 ± .0035 | .5705 ± .0035 | .6207 ± .0034 | **.6409 ± .0034** | .6587 ± .0034 | 20260919 |
| 55 | 0.7511 | .3251 ± .0033 | .4246 ± .0035 | .5372 ± .0035 | .6043 ± .0035 | .6522 ± .0034 | **.6726 ± .0033** | .6908 ± .0033 | 20260920 |
| 60 | 0.7505 | .3656 ± .0034 | .4717 ± .0035 | .5847 ± .0035 | .6532 ± .0034 | .6998 ± .0032 | .7187 ± .0032 | .7347 ± .0031 | 20260921 |
| 65 | 0.7504 | .4062 ± .0035 | .5125 ± .0035 | .6246 ± .0034 | .6941 ± .0033 | .7390 ± .0031 | **.7559 ± .0030** | .7709 ± .0030 | 20260922 |

**The pessimistic arm costs 3–5 points of Tier-2 power and does not change
any decision on this grid.** At the working split's cells the primary-minus-
pessimistic gap is 2.9 points at n = 38 (.2221 vs .1935), 4.1 at n = 50
(.6821 vs .6409), 4.8 at n = 55 (.7207 vs .6726) and 2.8 at n = 65 (.7837 vs
.7559). Neither arm reaches 0.80 at any n ≤ 65 at the Look-2 α.

**Prerequisite 3(b), discharged.** R1 on the pessimistic arm at α = .05:
n = 50 **.6587 ± .0034**, n = 55 **.6908 ± .0033**, n = 60 **.7347 ± .0031**,
n = 65 **.7709 ± .0030** (artifact field `prereq_3b`). Against §7.2's R0
pessimistic row (.603 / .635 / .667 / .761) the R1 gain is **+5.6 / +5.6 /
+6.8 / +1.0** points. Three of those four match the ~5-point R1 gain
measured on the primary arm; the n = 65 comparison is the odd one, and the
reason is on the R0 side — §7.2 itself discloses that the pessimistic row
mixes seeds and is not monotone (.761 at n = 65 against .743 at n = 70, at
1000 trials, SE ≈ .014). The R1 row measured here is single-procedure,
single-trial-count and monotone in n, so it is the better row.

**§7.2's second disclosure on the pessimistic row can now be retired**: the
row no longer has to be R0, and "the registered procedure's power there is
unknown" (§13.16, limitation 16) is no longer true.

---

## 4. Size and specificity

Two DGPs, answering two different questions. The workorder names "the
geometry-only null DGP", which reads onto either, so both were measured.

- **null** (weight `None`, k = 0): §9.1 SIZE. The predictor is absent from
  the generating process, so any rejection at either tier is a type-I error.
- **geo** (weight `geo['betweenness']` at the texture's k): §9.2
  SPECIFICITY. Sites driven by coastal geometry alone. Tier 2 must stay at
  α; the registered gate is a Tier-2 fire rate ≤ 2α. Tier 1 is expected to
  fire hard here and is reported, not gated.

**Band convention, and it is mine not the registration's.** §9.1 states the
size band as [0.03, 0.07] at α = 0.05. I generalised it to **[0.6α, 1.4α]**,
which reproduces the registered band exactly at α = 0.05. This is a
*reporting* convention chosen by this measurement; the amendment's drafter
decides what §9.1 says at the new α. It is demanding at small α — at
α = .005 it is [.003, .007], a 4-in-1000 window. §9.2's gate needs no such
choice: it is already written as a multiple of α.

**Verdict: everything passes.** `verdict.size_all_in_band` is `true`,
`verdict.specificity_all_ok` is `true`, and both breach lists are empty
across 84 null-DGP tier-cells and 42 geometry-DGP Tier-2 cells (2 textures ×
3 n × 7 α × 2 tiers, and × 1 tier respectively).

### 4.1 Size — null DGP, primary texture (§9.1)

| tier | n | α=.005 | α=.01 | α=.02 | α=.03 | α=.04 | α=.045 | α=.05 | seed |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 38 | .0054 ± .0005 | .0109 ± .0007 | .0215 ± .0010 | .0311 ± .0012 | .0425 ± .0014 | .0479 ± .0015 | .0539 ± .0016 | 20260931 |
| 1 | 55 | .0050 ± .0005 | .0109 ± .0007 | .0215 ± .0010 | .0338 ± .0013 | .0454 ± .0015 | .0504 ± .0015 | .0546 ± .0016 | 20260932 |
| 1 | 65 | .0053 ± .0005 | .0104 ± .0007 | .0207 ± .0010 | .0300 ± .0012 | .0411 ± .0014 | .0457 ± .0015 | .0512 ± .0016 | 20260933 |
| 2 | 38 | .0063 ± .0006 | .0126 ± .0008 | .0233 ± .0011 | .0332 ± .0013 | .0417 ± .0014 | .0459 ± .0015 | .0500 ± .0015 | 20260931 |
| 2 | 55 | .0046 ± .0005 | .0102 ± .0007 | .0217 ± .0010 | .0318 ± .0012 | .0418 ± .0014 | .0478 ± .0015 | .0532 ± .0016 | 20260932 |
| 2 | 65 | .0057 ± .0005 | .0101 ± .0007 | .0198 ± .0010 | .0299 ± .0012 | .0403 ± .0014 | .0456 ± .0015 | .0505 ± .0015 | 20260933 |

Realized eAUC on these cells is 0.5004–0.5005 — the null DGP is neutral on
the ruler, as it must be.

### 4.2 Size — null DGP, pessimistic texture

| tier | n | α=.005 | α=.01 | α=.02 | α=.03 | α=.04 | α=.045 | α=.05 | seed |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 38 | .0052 ± .0005 | .0112 ± .0007 | .0216 ± .0010 | .0334 ± .0013 | .0428 ± .0014 | .0483 ± .0015 | .0534 ± .0016 | 20260937 |
| 1 | 55 | .0054 ± .0005 | .0107 ± .0007 | .0215 ± .0010 | .0323 ± .0012 | .0435 ± .0014 | .0495 ± .0015 | .0552 ± .0016 | 20260938 |
| 1 | 65 | .0046 ± .0005 | .0120 ± .0008 | .0221 ± .0010 | .0336 ± .0013 | .0442 ± .0015 | .0495 ± .0015 | .0546 ± .0016 | 20260939 |
| 2 | 38 | .0065 ± .0006 | .0120 ± .0008 | .0232 ± .0011 | .0338 ± .0013 | .0456 ± .0015 | .0514 ± .0016 | .0570 ± .0016 | 20260937 |
| 2 | 55 | .0063 ± .0006 | .0124 ± .0008 | .0250 ± .0011 | .0350 ± .0013 | .0459 ± .0015 | .0520 ± .0016 | .0573 ± .0016 | 20260938 |
| 2 | 65 | .0056 ± .0005 | .0115 ± .0008 | .0215 ± .0010 | .0336 ± .0013 | .0449 ± .0015 | .0505 ± .0015 | .0546 ± .0016 | 20260939 |

### 4.3 Specificity — geometry-only DGP, Tier 2 (§9.2 gate ≤ 2α)

| texture | n | realized geo-eAUC | α=.005 | α=.01 | α=.02 | α=.03 | α=.04 | α=.045 | α=.05 | seed |
|---|---|---|---|---|---|---|---|---|---|---|
| primary | 38 | 0.7631 | .0052 ± .0005 | .0099 ± .0007 | .0205 ± .0010 | .0324 ± .0013 | .0432 ± .0014 | .0480 ± .0015 | .0533 ± .0016 | 20260934 |
| primary | 55 | 0.7625 | .0051 ± .0005 | .0105 ± .0007 | .0231 ± .0011 | .0342 ± .0013 | .0464 ± .0015 | .0534 ± .0016 | .0592 ± .0017 | 20260935 |
| primary | 65 | 0.7619 | .0056 ± .0005 | .0109 ± .0007 | .0226 ± .0011 | .0345 ± .0013 | .0476 ± .0015 | .0527 ± .0016 | .0587 ± .0017 | 20260936 |
| pessimistic | 38 | 0.7756 | .0050 ± .0005 | .0103 ± .0007 | .0207 ± .0010 | .0327 ± .0013 | .0423 ± .0014 | .0479 ± .0015 | .0530 ± .0016 | 20260940 |
| pessimistic | 55 | 0.7756 | .0046 ± .0005 | .0102 ± .0007 | .0220 ± .0010 | .0328 ± .0013 | .0442 ± .0015 | .0498 ± .0015 | .0560 ± .0016 | 20260941 |
| pessimistic | 65 | 0.7747 | .0055 ± .0005 | .0114 ± .0007 | .0238 ± .0011 | .0349 ± .0013 | .0474 ± .0015 | .0528 ± .0016 | .0583 ± .0017 | 20260942 |

Every cell is at α, not merely under 2α — the gate is cleared with a factor
of roughly two in hand at every α on the grid. **This is the result that
makes the small Look-1 α tolerable**: a Tier-2 positive at Look 1, however
unlikely under the alternative, remains specific.

### 4.4 The Tier-1 contrast, reported not gated (§9.2)

Tier 1 under geometry-driven sites, primary texture: **.2287 / .3248 /
.3695** at α = .02 (n = 38 / 55 / 65) and **.3884 / .4976 / .5548** at
α = .05. Tier 1 alone cannot distinguish physics from coastal geometry;
Tier 2 can, and it declines to claim physics when there is none. Shrinking
Tier 1's α to .02 shrinks the false-geometry rate too — from ~.39–.55 to
~.23–.37 — but it does not change the qualitative fact, and it must not be
read as a specificity improvement.

### 4.5 Reproduction check against `g6_tier1_size.json`

The primary-texture null cells at n = 55 and n = 65, α = .05 measure the
same quantity as `data/g6_tier1_size.json` (seed 20260910, 4000 trials,
B = 1000) on fresh seeds, at 5× the trials and 4× the B:

| cell | g6 | this grid | difference |
|---|---|---|---|
| Tier 1, n = 55 | .0485 ± .0034 | .0546 ± .0016 | +.0061 (1.6 SE of the difference) |
| Tier 1, n = 65 | .0553 ± .0036 | .0512 ± .0016 | −.0041 (1.0 SE) |
| Tier 2, n = 55 | .0498 ± .0034 | .0532 ± .0016 | +.0034 (0.9 SE) |
| Tier 2, n = 65 | .0592 ± .0037 | .0505 ± .0015 | −.0087 (2.2 SE) |

The harness reproduces. The n = 65 Tier-2 pair is the widest at 2.2 SE,
which is unremarkable across four comparisons, and both values are inside
the band.

---

## 5. What the split choice trades

Compared: the **working split** (Tier 1 .02 / .03; Tier 2 .005 / .045)
against **one alternative**, the symmetric split (Tier 1 .01 / .04; Tier 2
.01 / .04). Both spend exactly .05 per tier. Every figure below is a
measured cell from §2 — nothing is interpolated, and the two splits are
compared only at α levels that were measured.

### 5.1 The two splits, side by side (primary texture)

| tier | look | n | working α | power | alt α | power | working − alt |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 38 | .02 | .6638 | .01 | .5407 | **+.1231** |
| 1 | 1 | 40 | .02 | .6885 | .01 | .5698 | **+.1187** |
| 1 | 2 | 50 | .03 | .8540 | .04 | .8852 | −.0312 |
| 1 | 2 | 55 | .03 | .8799 | .04 | .9060 | −.0261 |
| 1 | 2 | 65 | .03 | .9205 | .04 | .9420 | −.0215 |
| 2 | 1 | 38 | .005 | .2221 | .01 | .3106 | **−.0885** |
| 2 | 1 | 40 | .005 | .2410 | .01 | .3342 | **−.0932** |
| 2 | 2 | 50 | .045 | .6821 | .04 | .6612 | +.0209 |
| 2 | 2 | 55 | .045 | .7207 | .04 | .7003 | +.0204 |
| 2 | 2 | 65 | .045 | .7837 | .04 | .7671 | +.0166 |

**A caveat that limits every row above, and it is not a small one.** These
are *marginal, per-look* powers. The family power — the chance of rejecting
at *either* look — is not measurable from this grid, because the two looks
run on **nested corpora** (Look 2's record contains Look 1's), and nothing
here simulates that dependence. What can be said without measuring it: the
family power is at least the larger of the two marginals and at most their
sum. Any statement in the amendment about "the power of the sequential
design as a whole" needs either a joint simulation or a bound, and this
artifact supports only the bound.

### 5.2 Reading it

**Tier 1: the working split is the right one, decisively.** Moving Look-1 α
from .01 to .02 buys **+12.3 points** of Look-1 power at n = 38 and costs
**−2.6 points** at Look 2 (n = 55). That is a five-to-one trade in favour of
the early look, and it is the trade the whole amendment exists to make.
The asymmetry is structural rather than lucky: at n = 38 Tier-1 power sits
on the steep part of its α-curve (.54 → .66 → .73 across .01/.02/.03), while
at n = 55 it is already flattening near .88–.91, so α bought at Look 1 comes
out of a cheap part of the Look-2 curve.

**Tier 2: the working split is right for a different reason, and the reason
is not power.** The symmetric split gives Tier 2 **+8.9 points** at Look 1
(.3106 against .2221 at n = 38) for **−2.0 points** at Look 2. Read as a
power trade alone, that favours the alternative. It should still be refused:

- **Neither number is a real shot.** .22 and .31 are both far below anything
  that would license reading a Look-1 Tier-2 null as evidence. Buying 9
  points of power in a régime where the test is uninformative either way
  purchases nothing decisional; it purchases a slightly better lottery.
- **Look 2 is where the Tier-2 verdict actually lives.** The Tier-2 80%
  crossing is at n ≈ 65 and the record ceiling is n ≈ 42–52
  (`docs/DATA_HUNT.md` §6), so Tier 2's entire realistic case is the fed
  corpus. Spending 90% of the Tier-2 budget there is spending it where the
  design can still cross a threshold.
- **The Tier-2 negative branch is α-sensitive in a way Tier 1's is not.**
  §8.2's T2-2 branch only exists at n where power ≥ .80. The alternative
  split's Look-2 α = .04 puts n = 65 at .7671 ± .0030; the working split's
  .045 puts it at .7837 ± .0029. Both are below .80, but the working split
  is closer, and the difference is in the direction of keeping the negative
  branch reachable at a larger corpus.

**The honest summary of the split choice**: the working split trades Tier-2
Look-1 power it could not have used for Tier-1 Look-1 power it can, and
concentrates the Tier-2 budget where the Tier-2 threshold is. The
alternative is not indefensible; it is simply optimising the wrong tier's
early look.

### 5.3 What the split costs against the sealed one-shot design

The relevant baseline for "what did the sequential amendment cost" is the
one-shot α = .05 test at the Look-2 corpus, since that is what the
registration would otherwise have run.

| tier | n | one-shot α=.05 | working Look-2 | cost |
|---|---|---|---|---|
| 1 | 50 | .9055 | .8540 | −.0515 |
| 1 | 55 | .9233 | .8799 | −.0434 |
| 1 | 65 | .9554 | .9205 | −.0349 |
| 2 | 50 | .6998 | .6821 | −.0177 |
| 2 | 55 | .7365 | .7207 | −.0158 |
| 2 | 65 | .7991 | .7837 | −.0154 |

**Tier 2 pays 1.5–1.8 points for the early look. Tier 1 pays 3.5–5.2.**
Bonferroni's conservatism is cheap here precisely because both tiers are on
flat parts of their α-curves at Look-2 n. Against that, Look 1 delivers
Tier-1 power of .66–.69 at a corpus the registration currently has, which
the one-shot design delivers at no point before the trigger fires.

---

## 6. The finding the drafter has to act on

**§7.2's Tier-2 80% crossing at n = 65 does not survive, and the amendment
makes it worse.**

The registration says: "The measured 80% crossing for R1 is n = 65 — at
.809 ± .0062", and pins §8.2's T2-2 branch and §8.4's mandatory power
sentence to it, with the disclosure that the threshold "sits about 1.5
standard errors above 0.80". Three measured facts now bear on that:

1. **At α = .05, this grid reads .7991 ± .0028 at n = 65** (20,000 trials,
   seed 20260916) against the frontier's .809 ± .0062 (4000 trials, seed
   20260903). The two differ by .0099, which is **1.45 SE of the difference**
   — ordinary Monte Carlo disagreement, not an error in the prior work, and
   the same situation §7.2 already handles for three other cells under G13.
2. **Pooled over 24,000 trials the cell reads .8007 ± .0026.** The crossing
   is therefore *at* 0.80, not 1.5 SE above it. §7.2's "about 1.5 standard
   errors above 0.80" was true of the frontier cell alone and is not true of
   the pooled evidence. Under G13's own rule — where two artifacts measure a
   cell, both are quoted — this is now a three-artifact cell.

   *That pooled figure is the only number in this document that is not read
   directly from an artifact.* It is the trial-weighted mean of .809 (4000,
   `tier2_rescue_frontier.json`, seed 20260903) and .7991 (20,000,
   `seq_power_grid.json`, seed 20260916), with a binomial SE at 24,000 —
   arithmetic on measured quantities, not a measurement, and marked as such,
   the same treatment §7.2 gives its own pooled rows. Both inputs are
   quoted beside it so the arithmetic is checkable.
3. **At the working split's Look-2 α = .045, n = 65 measures .7837 ± .0029
   — 5.6 SE below 0.80.** This is not a noise question. Under the amendment,
   the Look-2 test is run at .045, and at .045 the 80% crossing is **above
   n = 65**. This grid does not locate it; the largest n measured is 65.

The consequence is structural, not cosmetic. §8.2's Tier-2 negative branch
(T2-4) is reachable only at n where the registered procedure has ≥ 80%
power, and §8.4's power sentence carries the clause "at n below 65 the
Tier-2 branch of §8.2 can return only *positive* or *inconclusive*". If the
amendment sets Look-2 α = .045, that clause's threshold is no longer 65, and
**the amendment cannot state a Tier-2 negative threshold at all without
measuring n = 70 and above at α = .045**.

I did not measure n > 65 because it is outside the cells the workorder
specified, and extending the grid is a scope decision for the supervisor,
not a measurement decision for me. It is one script argument and about 45
seconds per cell. **Recommended: add n ∈ {70, 80} at both textures to
`seq_power_grid.py`'s `N_GRID` before the drafter writes §8.2.** Without it
the amendment either inherits a threshold that its own α invalidates, or
declares the Tier-2 negative branch unreachable at every n it can measure.

---

## 7. Prerequisite 3(a), discharged

**Tier-1 power under γ = 1 at the primary texture** (§13.17, seal
prerequisite 3(a)), α = .05, 20,000 trials, artifact field `prereq_3a`:

| n | Tier-1 power at γ = 1 | SE | seed | §7.2's γ = 0 row | change |
|---|---|---|---|---|---|
| 50 | **.9055** | .0021 | 20260913 | .862 | **+.0435** |
| 55 | **.9233** | .0019 | 20260914 | .918 | +.0053 |
| 60 | **.9448** | .0016 | 20260915 | .926 | +.0188 |
| 65 | **.9554** | .0015 | 20260916 | .952 | +.0034 |

**There is no loss, and the declared gap closes in the package's favour.**
§7.2 said "there is no reason to expect a loss — but 'no reason to expect'
is not a measurement". It is now a measurement: γ = 1 is at least as good as
γ = 0 at every n, by between 0.3 and 4.4 points.

Two cautions on the comparison. The γ = 0 row is 1000 trials at seed
20260815 (SE ≈ .011), so the +.0053 and +.0034 rows are inside noise and
only the n = 50 and n = 60 gains are individually resolved; and the two rows
come from different seeds, so this is a cross-seed comparison, unlike the
within-artifact R0/R1 comparisons §7.2 prefers. The direction is consistent
across all four n, which is the substance of the claim. **§7.2's "Declared
gap in the Tier-1 figures" paragraph can be replaced by these cells**, and
limitation §13.17 retired.

---

## 8. Cells not completed, and why

**None of the specified cells failed.** Every cell in the workorder's grid
was measured, at 5× the required trial floor.

Three things are absent, each deliberately:

1. **n > 65 at any α.** Outside the specified grid. §6 argues this is now
   the highest-value extension, and it is cheap.
2. **Joint / family power across the two looks.** Not measurable from
   marginal cells on nested corpora; see §5.1. It needs a DGP that draws
   the Look-2 corpus as a superset of the Look-1 corpus, which is a design
   question (what is the joint distribution of the increment?) rather than a
   measurement one, and it was not in scope.
3. **α = .05 was measured at every cell although the split never spends it.**
   This was free — the p-value is computed once and compared against the
   whole α list — and it is what makes §4.5, §6 and §7 possible. It is
   labelled as a reference column, not a sequential cell.

---

## 9. Reproduction

```
.venv/bin/python seq_power_grid.py     # -> data/seq_power_grid.json
.venv/bin/python seq_size_grid.py      # -> data/seq_size_grid.json  (imports the power script)
```

Both are deterministic given their per-cell seeds. Wall-clock: **474 s**
(power, 12 cells) and **475 s** (size, 12 cells), run concurrently, ~8
minutes elapsed on the M3; ~16 minutes of CPU. Total campaign including
reading the registration and writing the scripts: about 35 minutes.

Artifacts pin `sha256_prediction_vectors` and `sha256_segments` and carry,
per cell: texture name and its (frac, geom_p, k), DGP, n, seed, trials,
B, γ, λ, transform, realized eAUC with its SE, the gate's betweenness pick
rate, and — for every α — the raw **fire count**, the rate and the binomial
SE. Fire counts are stored alongside rates so that every rate and every
standard error in this document is exactly recomputable from the artifact,
rather than merely re-readable at four decimal places.

One incidental measurement worth recording, from
`gate_picked_betweenness`: the Tier-1 gate picks betweenness on **.9180** of
trials at n = 38 under the single-mechanism physics DGP, rising to **.9426 /
.9521 / .9637** at n = 50 / 55 / 65. §8.4 rule 7 requires the n = 50 pick
rate to travel with the power sentence and quotes .9443 from
`tier2_rescue_stack.json`; this grid's independent .9426 at 20,000 trials
agrees. If the amendment's power sentence is to quote a Look-1 pick rate, it
is **.9180 at n = 38**, and it is measured here rather than extrapolated.

---

## 10. Addendum, 2026-08-13 — wave 2: the crossing, located

**Everything in §1–§9 above stands unchanged and unedited.** This section is
additive. It records the n = 70 / 80 extension the supervisor approved after
reading §6, run the same day, into the same two artifacts.

**Headline. At the working split's Look-2 α = .045 the Tier-2 80% crossing
is n = 70 under the primary texture — .8124 ± .0028, a lower 95% bound of
.8069, 4.4 SE above the bar — and n = 80 under the pessimistic texture
(.8220 ± .0027).** §8.2's T2-2 threshold is therefore statable under the
amendment: it is **70**, not the 65 the sealed one-shot document carries.
The Tier-2 negative branch is reachable, just five events further out than
§7.2 believes.

### 10.1 What was added, and why wave 1 did not move

n ∈ {70, 80}, physics DGP, both textures (4 new power cells); and the size
counterparts at the same n — null DGP at both textures, plus the
geometry-only arm, which was not required but was carried because if the
crossing lands at n = 70 the drafter will quote a Look-2 cell there and
§9.2's specificity gate must exist at that n (8 new size cells). Same
procedure, same 20,000 trials, same B = 4000, same frozen γ/λ/transform/
effect size. Nothing was tuned.

**Seeds are now pinned per cell rather than derived from loop position**, and
that change is the load-bearing one. Wave 1's seeds came from the
enumeration index, so inserting n = 70 and 80 into `N_GRID` would have
renumbered every existing cell and silently changed every number committed
in 0660df2 and quoted above. `build_seed_map()` now assigns wave 1
(20260911–20260922 power, 20260931–20260942 size) and wave 2
(20260943–20260946 power, 20260947–20260954 size) from separate bases, so
the extension appends instead of renumbering.

**The re-run therefore doubles as a reproduction test of the committed
artifact, and it passes exactly.** All 24 wave-1 cells reproduce
**bit-identically** — seed, trials, B, realized eAUC, gate pick rate, and
every one of the 14 per-α fire *counts* per cell are equal, not merely close.
Checked by diffing the regenerated artifacts against `git show 0660df2`. The
committed numbers are reproducible from the committed scripts.

### 10.2 New power cells (physics DGP, 20,000 trials, B = 4000)

Primary texture, **Tier 2**:

| n | realized eAUC | α=.005 | α=.01 | α=.02 | α=.03 | α=.04 | α=.045 | α=.05 | seed |
|---|---|---|---|---|---|---|---|---|---|
| 70 | 0.7486 | .4817 ± .0035 | .5906 ± .0035 | .6972 ± .0032 | .7569 ± .0030 | .7971 ± .0028 | **.8124 ± .0028** | .8257 ± .0027 | 20260943 |
| 80 | 0.7476 | .5429 ± .0035 | .6502 ± .0034 | .7484 ± .0031 | .8027 ± .0028 | .8398 ± .0026 | **.8534 ± .0025** | .8650 ± .0024 | 20260944 |

Primary texture, **Tier 1**:

| n | α=.005 | α=.01 | α=.02 | α=.03 | α=.04 | α=.045 | α=.05 | seed |
|---|---|---|---|---|---|---|---|---|
| 70 | .7621 ± .0030 | .8467 ± .0025 | .9123 ± .0020 | **.9409 ± .0017** | .9575 ± .0014 | .9634 ± .0013 | .9680 ± .0012 | 20260943 |
| 80 | .8257 ± .0027 | .8944 ± .0022 | .9426 ± .0016 | **.9635 ± .0013** | .9749 ± .0011 | .9780 ± .0010 | .9810 ± .0010 | 20260944 |

Pessimistic texture, **Tier 2**:

| n | realized eAUC | α=.005 | α=.01 | α=.02 | α=.03 | α=.04 | α=.045 | α=.05 | seed |
|---|---|---|---|---|---|---|---|---|---|
| 70 | 0.7498 | .4345 ± .0035 | .5425 ± .0035 | .6514 ± .0034 | .7166 ± .0032 | .7588 ± .0030 | **.7746 ± .0030** | .7887 ± .0029 | 20260945 |
| 80 | 0.7492 | .5089 ± .0035 | .6126 ± .0034 | .7133 ± .0032 | .7708 ± .0030 | .8065 ± .0028 | **.8220 ± .0027** | .8355 ± .0026 | 20260946 |

Pessimistic texture, **Tier 1**:

| n | α=.005 | α=.01 | α=.02 | α=.03 | α=.04 | α=.045 | α=.05 | seed |
|---|---|---|---|---|---|---|---|---|
| 70 | .7130 ± .0032 | .8124 ± .0028 | .8868 ± .0022 | **.9217 ± .0019** | .9415 ± .0017 | .9486 ± .0016 | .9545 ± .0015 | 20260945 |
| 80 | .7773 ± .0029 | .8620 ± .0024 | .9242 ± .0019 | **.9492 ± .0016** | .9644 ± .0013 | .9697 ± .0012 | .9735 ± .0011 | 20260946 |

Realized eAUC stays on the declared rung throughout (0.7476–0.7498).

### 10.3 The crossing, located by measurement

Artifact field `tier2_080_crossing`, computed on the measured n grid and
never by interpolation (§8.4 rule 2). **Two locators are recorded**, because
they can differ and §8.2's threshold turns on which the amendment adopts:
the smallest measured n whose *point estimate* reaches 0.80, and the
smallest whose *lower 95% bound* does.

| texture | α | point estimate | lower 95% | the deciding cell |
|---|---|---|---|---|
| primary | **.045** (working Look 2) | **n = 70** | **n = 70** | .8124 ± .0028, CI [.8069, .8179] |
| primary | .05 (one-shot reference) | n = 70 | n = 70 | .8257 ± .0027 |
| primary | .04 (alternative Look 2) | n = 80 | n = 80 | .8398 ± .0026 |
| primary | .03 (Tier-1 Look-2 α) | n = 80 | **none** | .8027 ± .0028, CI [.7972, .8082] |
| pessimistic | **.045** | **n = 80** | **n = 80** | .8220 ± .0027 |
| pessimistic | .05 | n = 80 | n = 80 | .8355 ± .0026 |
| pessimistic | .04 | n = 80 | n = 80 | .8065 ± .0028 |

Three readings follow.

**1. The working split's threshold is n = 70, and it is not marginal.** At
α = .045, n = 65 sits at .7837 (5.6 SE *below* the bar) and n = 70 at .8124
(4.4 SE *above* it). The crossing is bracketed tightly between two measured
cells, both locators agree, and no interpolation is needed to state it. This
is a firmer number than the one it replaces: §7.2's n = 65 crossing rested
on a single 4000-trial cell reading .809 ± .0062.

**2. §6's finding is confirmed at α = .05 as well, and is not a
split artifact.** On this grid the crossing is n = 70 even at the sealed
α = .05, because n = 65 reads .7991 ± .0028. The amendment does not *create*
the problem with §7.2's n = 65 crossing; it inherits it and makes it visible.
The drafter should treat the "80% crossing = 65" claim as superseded at both
α, and §7.2's own G13 rule — where two artifacts measure a cell, both are
quoted — applies to the n = 65 cell in either case.

**3. The α = .03 row is the reason both locators are recorded.** There the
point estimate crosses at n = 80 (.8027) but the lower bound does not
(.7972). A threshold stated on point estimates alone would claim a crossing
the evidence does not support at 95%. §7.2 already insists the standard
error travels with the crossing wherever it is quoted; this row is what that
insistence is for. The working split's Tier-2 α is .045, where the question
does not arise — but the drafter should state which locator §8.2 uses.

**What the pessimistic arm does to the threshold.** Under the pessimistic
texture the crossing is n = 80 at every α measured. If §8.2's threshold is
required to hold on *both* admissible texture arms, it is **80**, not 70.
That is a drafting decision, not a measurement one, and the cells for either
choice now exist. Note that n = 80 is far above `docs/DATA_HUNT.md` §6's
~42–52 record ceiling under either reading, so this changes the *statability*
of the Tier-2 negative branch, not its practical reachability.

### 10.4 New size and specificity cells

All pass. **Null DGP** (§9.1 size), Tier 1 / Tier 2 at α = .045 and α = .05:

| texture | n | T1 @.045 | T1 @.05 | T2 @.045 | T2 @.05 | seed |
|---|---|---|---|---|---|---|
| primary | 70 | .0447 ± .0015 | .0495 ± .0015 | .0456 ± .0015 | .0501 ± .0015 | 20260947 |
| primary | 80 | .0452 ± .0015 | .0503 ± .0015 | .0435 ± .0014 | .0483 ± .0015 | 20260948 |
| pessimistic | 70 | .0501 ± .0015 | .0554 ± .0016 | .0496 ± .0015 | .0549 ± .0016 | 20260951 |
| pessimistic | 80 | .0471 ± .0015 | .0526 ± .0016 | .0492 ± .0015 | .0551 ± .0016 | 20260952 |

At the small Look-1 α these cells read .0049–.0063 at α = .005 and
.0097–.0119 at α = .01 — on nominal at both.

**Geometry-only DGP** (§9.2 specificity), Tier 2, which is the gated arm:

| texture | n | geo-eAUC | α=.005 | α=.045 | α=.05 | seed |
|---|---|---|---|---|---|---|
| primary | 70 | 0.7613 | .0055 ± .0005 | .0546 ± .0016 | .0604 ± .0017 | 20260949 |
| primary | 80 | 0.7605 | .0050 ± .0005 | .0541 ± .0016 | .0617 ± .0017 | 20260950 |
| pessimistic | 70 | 0.7753 | .0056 ± .0005 | .0512 ± .0016 | .0570 ± .0016 | 20260953 |
| pessimistic | 80 | 0.7743 | .0058 ± .0005 | .0534 ± .0016 | .0588 ± .0017 | 20260954 |

Every cell sits at α, clearing the 2α gate with a factor of about two in
hand — the same margin wave 1 found, now confirmed at the n where the
Tier-2 crossing actually lands. Tier 1 under geometry-driven sites keeps
climbing with n (primary: .5788 at n = 70 and .6286 at n = 80, α = .05),
which is the §9.2 contrast doing what it always does.

**Updated totals, superseding the counts in §4's verdict paragraph** (which
were correct for wave 1 and are left unedited): the size artifact now holds
**20 cells — 140 null-DGP tier-cells and 70 geometry-DGP Tier-2 cells**, and
`verdict.size_all_in_band`, `verdict.size_in_band_at_split_alphas`,
`verdict.specificity_all_ok` and `verdict.specificity_ok_at_split_alphas`
are all `true` with both breach lists empty.

### 10.5 Reproduction, wave 2

Same two commands; the extension is a change to `N_GRID`, not a new script
and not a new artifact:

```
.venv/bin/python seq_power_grid.py     # -> data/seq_power_grid.json  (16 cells)
.venv/bin/python seq_size_grid.py      # -> data/seq_size_grid.json   (20 cells)
```

Wall-clock for the full regeneration: **642 s** (power, 16 cells) and
**816 s** (size, 20 cells), run concurrently — about 14 minutes elapsed,
24 minutes of CPU. That covers re-measuring wave 1 as well as wave 2, which
is what makes the bit-identity check in §10.1 available for free.

The gate's betweenness pick rate continues to climb with n under the
single-mechanism DGP: primary **.9696** at n = 70 and **.9772** at n = 80
(pessimistic .9434 and .9553). At the n where the Tier-2 crossing sits, the
gate is very nearly a fixed single-mechanism test, which is exactly the
disclosure §8.4 rule 7 and §5.3 require to travel with any quoted gain.
