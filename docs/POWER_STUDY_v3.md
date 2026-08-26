---
created: 2026-08-09
status: COMPLETE — inputs to the v3 draft; supersedes nothing
tags: [seafaring-map, preregistration, v3, power, design]
source: power_study_v3.py (seed 20260810) -> data/power_study_v3.json
purpose: Measure whether an event-level (cluster) statistic reaches 80% power at data we already hold, per the journal's first work item
---

# v3 power study: event-level statistics on the frozen world

Journal constraint 2 honoured throughout: **synthetic site processes
only** — no statistic touched real site-vs-predictor data. The only
real-record inputs are counts and *site-location texture* (spatial
clumping of dated clusters), both predictor-blind; their use is
disclosed below for the referee to interrogate.

## The design under test

Unit of evidence: a dated cluster ("event") assigned to its nearest
segment (r30 primary). Statistic: `T = Σ_j w(c_j)·rank(z_j)` over the
499 segments, where `c` is the event-count vector, `z` the predictor;
min-p combined over {betweenness, access} exactly as v2; Tier 2 uses
the frozen rank-residualized vectors. Null: v2's within-stratum
circular shift + reflection, applied to `w(c)`, draws shared across
predictors. Four candidate weight transforms: binary (v2-equivalent),
linear, capped-at-3, log1p.

Effect ruler (v3 units): **event-AUC** = P(a random event's segment
out-ranks a random segment on the predictor). v2's minimum interesting
effect (rbc 0.30) corresponds to AUC 0.65 in its own units; event-AUC
is the analogous quantity at event level.

DGP: clumpy event process — localities drawn ∝ rank_pct^k of the
generating predictor, Dirichlet-multinomial allocation, geometric
along-coast jitter clamped to stratum. Two textures:

- **matched**: reproduces the measured texture of the real r30 record
  (real: 35 events → 21 segments, counts [5,4,3,3,2,2,2,1×14], 7
  coast-order adjacencies, max run 5; DGP: 24.3 segs, max count 4.3,
  7.4 adjacencies, max-run p90 = 5). Texture is site-location-only
  information — predictor-blind, same status as the strata themselves.
- **harsh**: deliberately clumpier than the real record (fewer
  localities, wider jitter), to lower-bound power against
  under-modelled spatial redundancy.

1000 trials/cell, 1000 null draws, α=0.05. Engine verified against
brute force (exact lag-set identity with v2's `shift_draw`).

## Results (data/power_study_v3.json)

**Calibration**: null-DGP fire rates 0.039–0.064 across every
transform × tier × n × texture. Clean.

**Specificity** (geometry-driven sites, the v2 tripwire): Tier 2 stays
at α (0.023–0.062) at every n up to 80 and every effect size up to
event-AUC 0.85, both textures. The residualization discipline survives
the move to event level fully intact.

**Power** (physics-driven sites; capped3 shown; other transforms
within a few points — see grid):

| texture | eAUC | tier | n=25 | n=35 | n=50 | n=65 | n=80 |
|---|---|---|---|---|---|---|---|
| matched | 0.70 | t1 | .54 | .64 | .80 | .89 | .95 |
| matched | 0.77 | t1 | .80 | .92 | .97 | 1.0 | 1.0 |
| matched | 0.70 | t2 | .36 | .38 | .55 | .68 | .74 |
| matched | 0.77 | t2 | .57 | .69 | .85 | .91 | .96 |
| matched | 0.82 | t2 | .80 | .90 | .97 | 1.0 | 1.0 |
| harsh | 0.72 | t1 | .52 | .66 | .81 | .88 | — |
| harsh | 0.76 | t1 | .70 | .84 | .93 | .98 | — |
| harsh | 0.76 | t2 | .50 | .63 | .76 | .85 | — |

Transform comparison: under matched texture all four are within ~2
points (multiplicity is mostly locality noise). Under harsh clumping,
count-bearing transforms beat binary by 5–6 points. **capped3 is the
robust choice**: near-best under both textures, bounded influence of
any single over-surveyed tell.

## What this means

1. **The redesign works.** The event statistic needs roughly **3×
   less data** than v2's binary segment statistic for the same power:
   v2's 65 site segments ≈ 108 events at the real record's texture;
   the event design reaches the same power territory at 35–50 events.
   The gap is not magic — v2's calibration DGP (runs of 5 adjacent
   segments) assumed far more spatial redundancy than the real record
   exhibits (measured max run 5, most events isolated or in pairs).
2. **Tier 1 is powered now.** At n=35 (current unspent record), 80%
   power for event-AUC ≥ ~0.74 (matched) / ~0.76 (harsh).
3. **Tier 2 — the claim-scope tier — is the constraint.** At n=35 it
   is powered only for large effects (eAUC ≥ 0.80 matched; not robust
   under harsh). At **n ≈ 50–55** it is powered at eAUC 0.75 under
   matched texture (marginal, ~0.76, under harsh).
4. **The gazetteer cannot rescue n.** Union with the blind-frozen
   gazetteer would give 55 events today, but the v2 fallback test RAN
   on the gazetteer — its relationship to the predictors is known
   (t2 grid-median rbc +0.254). It is spent. Folding known-positive
   data into a confirmatory evidence base is cherry-picking; excluded.
5. **The unspent radiocarbon record is the only legitimate evidence
   base**, currently 35 events (r30) / 39 (r50). Every new coastal
   in-window cluster now buys ~3× the leverage it bought under v2.

## Decision points for the v3 draft (Lewis + referee)

- **Minimum interesting effect (v3 units)**: recommend **event-AUC
  0.75** ("3:1 odds a settled segment out-ranks a random one") —
  comparable in spirit to v2's rbc 0.30 bar but honestly reachable;
  declaring 0.80 would be transparently bar-set-at-power and the
  referee should refuse it.
- **Seal condition**: with eAUC 0.75 declared, 80% Tier-2 power needs
  **≥ 50 unspent events @ r30** (matched texture; disclose harsh row).
  Current count 35; gap ~15. Alternatively seal now with the claim
  scope honestly restricted to large effects — power sentence would
  say so verbatim.
- **Statistic to freeze**: capped3 weights, min-p over
  {betweenness, access}, v2 null, v2 tier structure and tripwires.
- **Texture-matching disclosure**: the matched DGP is calibrated to
  the real record's site-location texture. Referee charge: confirm
  this is predictor-blind information (it is: locations, not
  location-vs-predictor relationships) and that the harsh row bounds
  the risk of texture misestimation.

## Reproduction

```
.venv/bin/python power_study_v3.py   # ~4 min, writes data/power_study_v3.json
```

Vectors hash-pinned in the output (sha256_prediction_vectors matches
the frozen calibration report).
