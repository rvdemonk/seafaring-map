---
created: 2026-08-09
status: BINDING PLAN        # frozen 2026-08-09 on Lewis's read + approval; the commit hash of this flip is the seal
tags: [seafaring-map, preregistration, p3k14c, xronos, betweenness, validation, weak-hypothesis]
source: "Sessions: scoring+atlas; Bennett 2024 amendments; adversarial referee audit (3-part review, findings adopted) — all with Lewis"
purpose: Pre-register the out-of-sample test of the corridor engine against the archaeological site record, before any site data is seen
---

# Pre-registration v2: does maritime network position predict the Bronze Age site record?

The corridor engine has so far been scored only against knowns that shaped it
(the Ur–Indus pilot tuned the metric; it is spent as evidence). This document
pre-registers the first genuinely out-of-sample test. Everything
decision-relevant is fixed here **before any site data is downloaded or
inspected**; after freezing, the analysis runs once and the answer is taken.

v2 incorporates an adversarial audit (independent referee agent; review
archived in the session transcript of 2026-08-09). Its measured findings were
reproduced independently before adoption: the v1 free-shuffle permutation
rejects at 0.28–0.43 on clustered null sites (audit, 432-segment world;
our replications: 0.417 on that world, **0.305** on the frozen 499-segment
64-boat world — the frozen figure); the
circular-shift null is calibrated (~0.05). Design principle unchanged
(Bennett 2024): **claim the weakest hypothesis the evidence forces; test it
strictly.**

---

## Hypothesis

**H1 (weak, primary)**: Coastal segments occupying strong *positions* in the
risk-adjusted synoptic sailing network — as through-points (betweenness) or
endpoints (access) — are associated with dated Bronze Age human activity
**beyond what coastal geometry alone predicts** and beyond region-level
research intensity.

**H0**: After controlling for region, spatial clustering, and coastal
geometry, site placement is independent of physics-derived network position.

The claim is incremental by construction: each physics predictor is tested
against its **geometric twin** — the identical machinery run on a
physics-free graph (same edge support, weights `exp(−d/300 km)`). The
mechanism split (transit vs terminal) is not claimed; the winning mechanism
is reported descriptively.

## Frozen inputs (all committed with SHA-256 before any site data)

| artifact | file | content |
|---|---|---|
| world | `data/segments.npz` | 499 segments, 45–73 E / 12–32 N, paleo Gulf head + paleo Indus/Rann |
| connectivity | `data/connectivity_synoptic.npz` | v3: 6-hourly ERA5 2000–2005, anchoring vessel, split-half arrays |
| strata | `data/strata.json` | 8 region strata from `strata.py` (explicit lon/lat rules; merge + degenerate rules in code) |
| predictors | `data/prediction_vectors.json` | betweenness, access, geo twins (`betweenness.py`) |
| test code | `test_preregistered.py` | statistic, null, p-convention; refuses to run pre-freeze |
| grid | `grid_runner.py` + `data/grid_vectors.npz` | 108 predictor cells + season variant at frozen grid settings |
| calibration | `data/calibration_report.json` | type I, specificity, leakage, power tables, threshold measurements |

Predictor construction (`betweenness.py`, primary configuration): edge score
`S = P·2^(−T/20 d)·2^(−Xmax/25 km)`, per-edge best month; hop-limited maximin
(≤8); qualifying pairs `W ≥ 0.01` and distance ≥ 200 km; betweenness averaged
over 20 seeded random tie-breaking draws; smoothing = mean over self +
along-arc ±1 neighbours; access = sum of symmetrized widest-path scores over
qualifying partners. Numpy/scipy/platform versions recorded; the
deterministic seed is a convention, not a claim of path uniqueness.

**Predictor stability gate**: the gated quantity is the **Spearman–Brown
full-sample reliability** `2r/(1+r)`, where r is the raw Spearman between
predictors built from the two disjoint boat-halves of the same seeded run
(a split of boats, not of runs). Gate: SB ≥ 0.97 per physics predictor.
Passed at `N_PER_HEADING = 64`: betweenness **0.9808**, access **0.9963**
(the 25-boat vectors, SB ≈ 0.964, failed this gate and were discarded).

**Geometric twins**: twin A (primary) is geometry on the physics graph's
reachability support — deliberately *not* physics-free; it inherits the
vessel model's support mask and is therefore the conservative comparator.
Twin B (secondary, reported) is pure `exp(−d/300 km)` with no support mask.
Frozen correlations (64-boat vectors): twin A ρ = 0.714 (betweenness) /
0.818 (access) — both *fell* from the 25-boat values (0.724 / 0.868) under
better sampling; recorded here explicitly rather than silently banked.

## Evidence base (fixed now; nothing fetched until BINDING)

**Union of p3k14c (Bird et al. 2022) and XRONOS**, deduplicated together.
Deciding the union now — rather than after seeing either dataset's counts —
closes the escape hatch of dataset-shopping. Filters:

- ≥1 date whose **95% HPD calibrated interval intersects 5500–3500 cal BP**.
  Calibration: IntCal20 (terrestrial), Marine20 with ΔR from the nearest
  Marine Reservoir Database point (sensitivity: ΔR ± its stated uncertainty)
  for marine samples; unrecorded material treated as terrestrial and counted.
- Coordinates within the box and within **30 km of the paleo coastline
  geometry** (`land.boundary` after both paleo subtractions). This is the
  *inclusion* filter only; assignment to a segment is a separate,
  unconditional nearest-midpoint step with **no distance cap**. (The two
  readings differ materially: under midpoint-distance ≤ 30 km, Ur and Eridu
  fall out; under coastline-distance they are in. Coastline-distance is the
  registered reading.)
- Deduplication key: coordinate cluster within 1 km (3-decimal rounding then
  single-linkage), union of dates per cluster; one site per cluster.
- Named-type-site anchor table, committed at freeze: for each grid radius
  (15/30/50 km) the in/out status of Ur, Eridu, Uruk, Dholavira, Lothal,
  Sutkagen-dor, Balakot, Ra's al-Jinz, Qala'at al-Bahrain — computed from
  the committed geometry, before any dataset is opened.

**Fallback evidence base (pre-registered now, used only on Postponed):** a
hand-compiled list of attested 3rd-millennium harbour/coastal sites from the
published literature (compiled blind to model outputs by listing sites from
regional syntheses before looking at any predictor map), tested with the
identical statistic. EAMENA may inform the list; its survey bias is declared.

## Test statistics and decision rule (tiered; referee round 2)

Implemented and frozen in `test_preregistered.py`. Shared machinery: AUC by
Mann–Whitney with mid-ranks; **null** = within-stratum **circular shift** of
the site-label vector along the coast ordering (lexsort by arc id, arc
position) with random reflection, B = 10,000 — preserves the site pattern's
spatial clustering exactly (free shuffling measured anticonservative at
**0.305** on the frozen artifacts — data/calibration_report.json — and
0.37–0.42 across earlier worlds; appears only in the calibration
demonstration); combination
over the two mechanisms by **min-p** calibrated against the per-draw
minimum; `p = (1 + #{extreme}) / (1 + B)`; α = 0.05 one-sided. Degenerate
strata: zero-site harmless; all-site dropped from observed and permuted
alike; sub-15-segment strata were merged before freezing (`strata.py`).

**TIER 1 — the verdict tier.** Do the physics predictors predict
site-hosting segments? AUC of {betweenness, access} vs the shift null,
min-p combined.

**TIER 2 — the claim-scope tier (mandatory in every report, never
droppable).** Does physics survive removal of coastal geometry? Statistic:
the **rank-residualized physics predictor** — Spearman ranks of physics and
of twin A, OLS with intercept of `rank(phys)` on `rank(geo)` fitted over
**all** segments (the fit never sees the site mask; residualization occurs
before any mask exists), residual re-ranked, then the identical
AUC/min-p/shift-null machinery. The linear fit is pinned; residual leakage
`spearman(resid, rank(geo))` is a reported diagnostic with a **seal
tripwire** (leakage > 0.15 on either mechanism, or Tier-2 geometry-only
specificity > 2α, blocks the freeze); the operative guard on leakage is the
measured specificity row.

Design justification (measured, `data/calibration_report.json`): under
sites driven by geometry alone, Tier 1 fires at **0.37** while Tier 2
stays at **0.07** (double-sourced: the audit independently measured
0.36/0.06 on the 25-boat world) — Tier 1 alone cannot distinguish physics from coastal
geometry; Tier 2 can, and it declines to claim physics when there is none.

**Robustness is part of the claim.** Registered effects are the **grid
medians** (Tier 1 rank-biserial and Tier 2 residual rank-biserial, winning
mechanism) across the sensitivity grid — not the primary-configuration
cell, which inherits tuning from the pilot corridor. **The registered
p-value is the primary cell's** (n_tiebreak 20, B = 10,000); the grid
supplies the effect and robustness, with the full across-cell p
distribution reported. Grid implementation and computational settings are
frozen in `grid_runner.py` (full-run average 27.4 s/build; the ~50 s smoke observation included cold-cache startup): grid cells run at
**n_tiebreak = 3, B = 2,000** — deliberately below the primary cell,
chosen now rather than under time pressure later. Predictor-side axes
`T½ ∈ {10,20,40} d` × `X½ ∈ {10,25,50} km` × `dist_floor ∈ {100,200,300}
km` × `score_floor ∈ {0, 0.01}` × `smooth ∈ {arc±1, arc±2}` (108 cells),
crossed with `match_km ∈ {15,30,50}` at test time → **324 evaluated
cells**. `season = same-season ±2 mo` is a **designated variant** of the
primary configuration (12 windowed graphs; betweenness = mean over
windows — the natural pooling of a path count; access = max over windows,
preserving its best-over-months semantics at the edge level), reported alongside the corner cells
rather than crossed factorially — crossing would double compute for a
stress test needed once; pinned here so the choice is visible. Corner
cells reported individually. The 80%-of-cells criterion is **positive**,
not positive-and-significant: per-cell power at grid settings is 0.4–0.7,
so demanding per-cell significance in 80% of cells would be unreachable
under a true effect — this is a deliberate, disclosed softening of the
audit's round-1 phrasing, made for power reasons before any data.

**Verdicts — ordered cascade, first match wins (exhaustive and mutually
exclusive by construction):**

1. Site-hosting segments < 65 → **Postponed**.
2. Else grid-median effect ≤ 0 → **Fail**.
3. Else Tier-1 primary-cell p < 0.05 AND effect positive in ≥ 80% of the
   324 cells AND sign survives leave-one-stratum-out for every stratum →
   **Pass**.
4. Else Tier-1 primary-cell p < 0.05 → **Inconclusive**, naming which
   robustness condition failed.
5. Else (p ≥ 0.05): 95% bootstrap CI on the winning mechanism's
   rank-biserial includes **+0.30** (declared minimum interesting effect)
   → **Inconclusive**; otherwise → **Fail**.
- **Postponed**: fewer than **65 site-hosting segments** — in which case
  the pre-registered fallback base is compiled and the identical test run
  once. **A postponement is not a null result and must not be reported as
  evidence against H1.** Threshold rationale and disclosures below.

**Postponed threshold: rationale and disclosures** (all effects in
rank-biserial correlation, rbc = 2·AUC − 1, the unit of the verdict rules;
measurements in `data/calibration_report.json`, 300 trials/cell for the
frozen crossing):

- *Semantics.* Postponement's sole job is data conservation: do not spend
  a one-shot held-out record on a test that cannot inform anywhere in the
  plausible effect range. The **Inconclusive** verdict — added in audit
  round 1 precisely so an underpowered null is never reported as Fail —
  carries every case above the threshold. The threshold is therefore the
  **large-effect 80% power crossing**: below it, even the largest effect
  the site-clustering model can express is undetectable and running is
  waste; above it the test informs on the upper effect range and
  Inconclusive labels the rest.
- *The frozen number.* DGP: contiguous 5-segment runs placed with
  probability ∝ (betweenness rank)^8 — the largest effect this clustering
  can express, realized median **rbc ≈ 0.48** (this is a *ceiling of the
  clustering assumption*, not of the statistic: 5-segment runs necessarily
  sweep in mid-ranked neighbours; rbc 0.60 is not expressible at run
  length 5; run length and exponent are pinned here for
  reconstructibility). Measured Tier-1 power: 0.697 @ 50, 0.773 @ 60,
  0.827 @ 70, 0.880 @ 80 (SE ≈ 0.024) → 80% crossing ≈ **65**.
- *The conservative figure, disclosed not adopted:* detecting the declared
  minimum interesting effect (rbc +0.30; realized 0.345 at the closest
  expressible DGP) would require **n ≈ 150+** site segments, which the
  record will not supply. Powering the threshold there would guarantee
  postponement and thereby promote the fallback gazetteer to primary
  evidence — an *epistemically weaker* instrument (hand-compiled,
  bias-prone, untested protocol) than radiocarbon. A high threshold does
  not buy caution; it trades a clean small sample for a dirty large one.
- *Mandatory report sentence:* every report states "at the observed n,
  the test was powered at 80% to detect rbc ≥ X", with X read from the
  frozen power table — making Inconclusive quantitative.
- *Provenance.* This threshold was contested: the analyst first computed a
  crossing of ~130, discovered it was powered at rbc 0.38 rather than the
  declared 0.30 minimum (a specification error, not a conservative
  choice), and proposed a permissive alternative anchored to a stale
  audit-round-1 figure; the independent referee rejected **both** — the
  conservative option as misspecified, the permissive one as unpinned —
  and imposed the large-effect-crossing semantics above, before any site
  data was seen. The full exchange is preserved in the session transcript
  of 2026-08-09 and is part of this document's audit trail.

**Claim sentences (verbatim; the abstract's first sentence is the one
matching the Tier-2 branch, and no report may omit Tier 2):**

- *Tier 2 significant positive* — abstract opens: "Physics-specific
  maritime network position — beyond what coastal geometry alone predicts —
  is associated with the distribution of Bronze Age coastal settlement in
  the Gulf and Arabian Sea." Claim: physics-specific network position
  predicts the site record beyond coastal geometry.
- *Tier 2 positive, not significant* — abstract opens: "Maritime network
  position is associated with the distribution of Bronze Age coastal
  settlement in the Gulf and Arabian Sea; whether the association reflects
  sailing physics specifically or coastal geometry generally is unresolved
  at this sample size." Claim: network position predicts the site record;
  the physics-vs-geometry attribution is unresolved. The geometry
  comparison table is a mandatory figure.
- *Tier 2 negative* — abstract opens: "Coastal geometry predicts the
  distribution of Bronze Age coastal settlement in the Gulf and Arabian Sea
  as well as or better than a physics-based sailing model; the model's
  physics-specific component adds no detectable predictive value." Claim:
  a finding about the engine — the physics layer underperforms its
  geometric scaffold, and the engine's added value is not supported at this
  sample size. Reported with the same prominence as a positive.

A fail is reported as a fail. All post-data analysis is labeled
exploratory, permanently.

**Pilot corridor note (fixed wording, may not be strengthened in any
report):** the Ur–Indus pilot sits at the ~99th percentile under the frozen
engine, unchanged within Monte Carlo error across fleet sizes (99.7/99.0 on
disjoint half-fleets; 98.7 at 25 boats; absolute bottleneck deflated −14%
under better sampling while the percentile held). This is an engineering
sanity check on the engine and is **not evidence for the pre-registered
hypothesis** — the metric was tuned on this corridor.

## Pre-registered secondaries (reported; no bearing on the verdict)

1. Unstratified version of the primary (what cross-region counts would say).
2. Physics-vs-P-only comparison (does risk adjustment add predictive value).
3. Spearman of predictor vs log(1 + date count) on matched segments (the
   intensity signal presence discards), same shift null.
4. Per-stratum rank-biserial correlations.
5. Date window shifted ±500 y.
6. **Negative controls**: (a) reversed-coast placebo — primary re-run with
   within-stratum coast order reversed; expected null; a positive means the
   pipeline is broken; (b) modern-port placebo — the identical test on
   modern major ports (Jebel Ali, Bandar Abbas, Karachi, Salalah, Sohar,
   Umm Qasr, Duqm); informative in both directions.
7. Bitumen table (qualitative): model rank of the segments hosting the
   sourced-bitumen sites (Ra's al-Jinz corpus).

## Declared limitations (known before; not excuses after)

1. Within-stratum survey bias only partly controlled; direction unknown.
   No survey-intensity covariate exists for this coast; building one is
   future work, not part of this test.
2. No human geography: fresh water, harbours, hinterland. The Makran problem
   biases against H1.
3. Modern forcing: 2000–2005 winds under-sample interannual variability
   (ENSO/IOD) and differ from the mid-Holocene monsoon; paleo shorelines
   only at the Gulf head and Indus/Rann. The Ubaid era is excluded for this
   validity reason and declared as experiment two (delta-corrected forcing:
   PMIP4 mid-Holocene anomalies over ERA5 synoptics — not raw PMIP4, whose
   resolution cannot carry the weather windows this corridor runs on).
4. Submerged/silted sites invisible; Gulf-head lobe and drowned Rann shores
   especially. Biases against H1 where the model is strongest.
5. Radiocarbon presence ≠ maritime activity; inland-facing coastal sites
   count as hits. Accepted noise.
6. Paleo shorelines are hand-drawn judgment polygons (Kennett-style;
   Giosan-informed). Khadir island (Dholavira's own) is not preserved by the
   Rann polygon; sites there sit in model "water" and are handled by the
   coastline-distance filter. Published reconstruction geometry (Lambeck
   Gulf curves; Giosan GIS layers if obtainable) supersedes these polygons
   in any future version.
7. Vessel model: **fixed heading for the whole voyage**, no tacking, no
   pilotage, no coasting strategy; anchoring only when wind is unusable.
8. Widest paths chain legs from different months; T counts sailing days,
   not waiting. The same-season grid variant stress-tests this; declared here.
9. Monte Carlo: P is a max over 16 headings of a 64-boat fraction (winner's
   curse on weak edges); the split-half gate bounds, but does not remove,
   this noise.
10. Strata axis-side split misclassifies some mid-Gulf islands (Lavan,
    Kish); mainland shores classify correctly.

## Freeze protocol

1. Pipelines complete on the extended box; `betweenness.py` runs; split-half
   gate passes (else raise N and re-run); vectors + strata + named-site
   anchor table committed.
2. Full calibration run (`test_preregistered.py --calibrate`, non-quick)
   passes; power table committed; the Postponed threshold is filled in from
   it, replacing "indicatively ~40".
3. Lewis reads this document once more; amendments end.
4. Status flips to BINDING PLAN; the commit hash is the seal.
5. Only then: fetch p3k14c and XRONOS; run `test_preregistered.py --run`;
   report the verdict.

---

## Amendment 1 (2026-08-09, post-verdict; commits 8abffe8/2bcf70c): re-arm protocol

Added AFTER the Postponed/Inconclusive verdicts and BEFORE any new date is
ingested; it changes nothing decision-relevant upstream — it only pins how
the postponed primary test re-arms as the evidence base grows.

1. The evidence base may be extended with published radiocarbon dates
   (aggregator databases and digitized printed date lists), ingested with
   per-date source provenance through the identical pipeline
   (sites_pipeline.py; same filters, dedup, calibration, assignment).
2. Counting site-hosting segments does not spend the record: the seal
   breaks only when a predictor-vs-site statistic touches the mask.
   Segment counts may be monitored freely as the corpus grows.
3. The frozen test runs ONCE, when the count first reaches >= 65
   site-hosting segments at the registered 30 km radius — no repeated
   runs, no threshold shopping, no re-running at intermediate counts.
4. Date extraction from print requires a verification layer: every
   extracted date carries its source (publication + page/list entry) and
   is checked against the source image before ingestion.
5. Predictors, strata, geometry, statistics, thresholds and verdict
   cascade remain exactly as frozen at 669fef0.
