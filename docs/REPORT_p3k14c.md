---
created: 2026-08-09
status: FINAL — one-shot report of the pre-registered test
tags: [seafaring-map, preregistration, p3k14c, xronos, results, report]
source: "docs/PREREGISTRATION_p3k14c.md (BINDING at 669fef0); run commits 8abffe8 (primary) and the fallback run following d61f33d"
purpose: Report the pre-registered out-of-sample test of the corridor engine against the Bronze Age site record, exactly as the frozen protocol dictates
---

# Result: does maritime network position predict the Bronze Age site record?

**Abstract.** Maritime network position is associated with the distribution
of Bronze Age coastal settlement in the Gulf and Arabian Sea; whether the
association reflects sailing physics specifically or coastal geometry
generally is unresolved at this sample size. *(Verbatim Tier-2 branch
sentence, `tier2_positive_not_significant`; the registration requires it as
the abstract's first sentence — see caveats: the association itself is
below conventional significance on this evidence base, and the verdict is
Inconclusive, not Pass.)*

## Verdicts

| run | evidence base | n site segments | verdict |
|---|---|---|---|
| primary | p3k14c ∪ XRONOS radiocarbon | **20** (r30) | **POSTPONED** |
| fallback | pre-registered gazetteer | **23** (r30) | **INCONCLUSIVE** |

**Primary — POSTPONED.** 20 site-hosting segments against the frozen
threshold of 65. The cascade stopped at step 1: **no predictor-vs-site
statistic was computed against the radiocarbon record**, which remains
unspent for a future, better-powered test. Postponement is robust to every
registered sensitivity axis: match radius (19/20/22 at 15/30/50 km) and
ΔR ± its uncertainty (20/20/20). A postponement is not a null result and
must not be reported as evidence against H1.

**Fallback — INCONCLUSIVE** (cascade step 5): Tier-1 primary-cell
p = 0.258 ≥ 0.05, but the 95% bootstrap CI on the winning mechanism's
rank-biserial, [−0.118, +0.381], still includes the declared minimum
interesting effect +0.30 — the data cannot exclude an effect the design
declared interesting, so Fail is not available.

**Mandatory power sentence (both runs):** at the observed n (20 and 23
site-hosting segments), NO effect expressible under the frozen clustering
model reaches 80% power (power at the rbc ≈ 0.48 ceiling is well below the
0.697 measured at n = 50; the 80% crossing sits at ~65). The test cannot
inform anywhere in the plausible effect range at this n.

## Why the primary postponed

The union of p3k14c and XRONOS contains 1,882 in-box dated records
(346 + 1,536), 749 after deduplication, 131 coordinate clusters, 64 with a
date whose 95% HPD interval intersects 5500–3500 cal BP — but the
Makran/Indus littoral is nearly empty in both databases: the nearest dated
cluster to Sutkagen-dor is 403 km away, to Lothal 330 km, and Pakistan
contributes one usable coastal date. This is declared limitation 1
(survey bias) realized at full strength: the radiocarbon record of this
coast cannot yet carry a 65-segment test. What the record does contain
(Ras al-Hamra, the Ja'alan middens, Tell Abraq, Saar, Ur) is captured
correctly — the anchor cross-check passes wherever the record has data.

## Fallback result in full (n = 23; gazetteer of 33 attested sites)

| tier | statistic | AUC (betw / access) | p (min-p combined) |
|---|---|---|---|
| Tier 1 | raw physics predictors | 0.566 / 0.582 | **0.258** |
| Tier 2 | rank-residualized physics (geometry removed) | **0.645** / 0.633 | **0.079** (betweenness alone 0.042) |

**The geometry comparison (mandatory figure for this branch):** the
physics-specific residual — what remains of the physics predictors after
coastal geometry is regressed out — outperforms the raw predictors:
Tier-2 grid-median rbc **+0.254** vs Tier-1 **+0.117**; 87% of the 324
sensitivity cells positive; leave-one-stratum-out sign positive for all 8
strata; season variant rbc +0.109 (p = 0.39); grid p-quartiles
0.041 / 0.244 / 0.342 / 0.589 / 0.973. Whatever signal is here is *more*
physics-specific than geometric — the opposite of the failure mode Tier 2
was built to catch — but at n = 23 it clears no registered bar.

**Negative controls.** Reversed-coast placebo: p = 0.109, null —
the pipeline does not manufacture signal. Modern-port placebo: the seven
named modern ports sit at high physics access, p = 0.042 — registered as
informative in both directions; descriptively, the network metric finds
today's harbours.

**Secondaries.** Unstratified p = 0.125; per-stratum rank-biserials are
heterogeneous (−0.79 to +0.64), as expected at ~3 sites/stratum; date-window
shifts ±500 y move nothing (p = 0.254 both); the intensity secondary is
n/a on the gazetteer base (no date counts).

## Disclosures

1. **Box-edge artifact.** The registered inclusion filter reads
   `land.boundary` literally, which includes the box clip edges; on the
   primary base this admits Harappa (9.8 km from the 73°E clip line,
   +1 segment) and Shuruppak (lat-32 edge, no segment change). Primary
   count 20 with, 19 without. Immaterial at threshold 65; disclosed.
2. **Gazetteer epistemics.** The fallback base is the registration's
   declared weaker instrument: hand-compiled, survey-biased toward
   excavated/famous sites, attestation-based rather than dated. Compiled
   blind to model outputs (blindness statement and per-site sources in
   `data/gazetteer_fallback.json`); coordinates independently verified;
   Al Khor corrected to LBA and excluded; Failaka held at "marginal"
   (a "no" reading is defensible and would remove one segment).
3. **Sutkagen-dor coordinate.** The frozen anchor coordinate (62.090°E)
   sits 14 km east of the literature-verified position (61.951°E); the
   anchor value was used as pinned. At the anchor value the site falls at
   33.3 km from the paleo coast — outside the 30 km primary radius.
4. **ΔR-error handling.** For marine dates the calibration adds the ΔR
   uncertainty in quadrature *and* runs the registered ΔR ± uncertainty
   endpoints; the double-counting at the endpoints is conservative and
   moved no count.
5. **Quick self-check overwrite (fixed).** The first `--run` invocation's
   quick calibration self-check briefly overwrote the frozen calibration
   report; restored from git and patched in the same session (commit
   8abffe8). The frozen power table was never lost.

**Pilot corridor note (fixed wording, may not be strengthened):** the
Ur–Indus pilot sits at the ~99th percentile under the frozen engine,
unchanged within Monte Carlo error across fleet sizes. This is an
engineering sanity check on the engine and is not evidence for the
pre-registered hypothesis — the metric was tuned on this corridor.

## What this licenses, and what it does not

- It does **not** license "the model predicts the Bronze Age site record."
  Tier 1 did not reach significance on any base.
- It does **not** license "the model fails to predict the record." The
  primary test was postponed unspent; the fallback cannot exclude rbc
  +0.30; Fail was reached on no branch.
- It **does** license: the pre-registered machinery ran to completion,
  chose its own verdicts, and the physics-residual direction (Tier 2 ≈
  0.08, effect larger than raw physics) plus the modern-port positive are
  registered observations worth designing the next test around.
- The registered next step for the primary hypothesis is **more data,
  not more analysis**: the test re-arms when the dated coastal record
  reaches 65 site-hosting segments (Makran and Gujarat are the binding
  gaps), or via experiment two (PMIP4-delta-corrected forcing) with its
  own registration.

All analysis of this record beyond this document is exploratory,
permanently.
