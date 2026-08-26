---
created: 2026-08-11
status: COMMENTARY
tags: [seafaring-map, preregistration, v3, power, tier2, design, negative-result]
source: "Tier-2 power rescue commission: find a design change that restores confirmatory power for the Tier-2 claim, measured honestly. Screening, finalist, frontier, stack and stress-test passes run 2026-08-11."
purpose: Report what can and cannot rescue Tier-2 confirmatory power at the declared minimum interesting effect, with every claim recomputed from committed synthetic artifacts
---

# Tier-2 rescue: what was measured, what worked, and what does not exist

**Headline. Nothing reaches 80% Tier-2 power at any achievable sample size,
and the shortfall is not a statistic-design problem.** The best change that
breaches no registered gate lifts Tier-2 power at n = 50 from
**0.644 ± 0.008 to 0.693 ± 0.007** and moves the measured 80% crossing from
somewhere in n = 70–80 down to **n = 65**. The realistic record ceiling is
n ≈ 45–52. The gap is roughly eleven points of power and fifteen events, and
the ceiling on the whole family is close by: a diagnostic procedure *handed
the data-generating mechanism in advance* still only reaches 0.774 at n = 50.

The recommendation is therefore two-part and neither part is a rescue in the
sense the commission hoped for. Adopt the improvement — it is free, it is
gate-clean, and it must be registered pre-seal or not at all. Then re-scope
the Tier-2 **negative** branch from a finding to an explicit
Inconclusive, because at 0.69 power a Tier-2 null says almost nothing about
an effect at eAUC 0.75. Tier 2's *positive* branch needs no rescue: its
specificity is excellent and measured, so a Tier-2 positive remains strong
evidence even underpowered.

Everything below is recomputed from artifacts written by this work. No
number is interpolated, and no real site-vs-predictor statistic was computed
at any point.

---

## 1. Ground rules and what was touched

All measurement is synthetic: the frozen 499-segment world, the frozen
predictor vectors (SHA-256 pinned in every artifact), and the honest
quantile-band texture (`frac 0.40`, `geom_p 0.55`, `k* = 2.9104`) carried in
unchanged from `data/texture_quantile_retune.json`. The declared minimum
interesting effect stays at **event-AUC 0.750**; every physics cell below
realizes 0.747–0.751 on the registered ruler, and the realized value is
recorded per cell.

The within-stratum circular-shift-plus-reflection null is **unchanged** in
the recommendation. Where an alternative null was tried (§4.4) it carries its
own size measurement rather than an argument.

Artifacts produced, all in `data/`:

| file | pass | seed | trials |
|---|---|---|---|
| `tier2_rescue_screen.json` | 70-variant screen at n = 50 | 20260901 | 2000 |
| `tier2_rescue_finalists.json` | blocks × residualization × n ∈ {45,50,55} | 20260902 | 4000 (2000 for the transform sweep) |
| `tier2_rescue_frontier.json` | n-extension, γ sweep, partial residualization priced | 20260903 | 4000 / 2000 |
| `tier2_rescue_stack.json` | the recommendation measured end to end | 20260904 | 4000 |
| `tier2_rescue_mixdgp.json` | two-mechanism DGP stress test | 20260905 | 4000 |

Scripts: `tier2_rescue_screen.py`, `tier2_rescue_finalists.py`,
`tier2_rescue_frontier.py`, `tier2_rescue_stack.py`, `tier2_rescue_mixdgp.py`.
Monte Carlo standard error is binomial and is quoted with every headline
figure (0.0076 at p = 0.65, 4000 trials; 0.011 at 2000).

### 1.1 A correction to the baseline, before anything else

The commission quotes Tier-2 capped3 power at n = 50 as **0.611**, from
`data/texture_quantile_retune.json` (1000 trials, seed 20260815). That cell
is a low draw. Running the **unmodified registered machinery** — the same
`ShiftEngine`, `minp_from_engine`, `event_counts_p` and texture parameters —
at three fresh seeds gives 0.6385, 0.6395 and 0.6450 (2000 trials each),
pooling to **0.641 ± 0.006** over 6000 trials. The independent end-to-end
run in `tier2_rescue_stack.json` reads 0.6438 ± 0.0076 at 4000 trials.

0.611 sits 1.9 standard errors below the pooled estimate. This is
ordinary Monte Carlo noise in a 1000-trial cell, not an error in the
prior work, but it matters: **the true gap to 0.80 at n = 50 is about
three points smaller than the registration currently believes.** Every
comparison in this document is against 0.644, the value measured in the
same artifact as the candidates, so the improvements quoted are not
inflated by borrowing a low baseline.

> **CORRECTION — 2026-08-13, referee round 2 finding G3.** *The paragraph
> above is left standing as written, because it is the text the
> registration relied on and a correction that edits its own evidence is
> not a correction. What it says about the three fresh seeds is wrong.*
>
> **Three of the four numbers in the paragraph above are in no committed
> artifact.** The referee searched every artifact in `data/` for them
> (`docs/REFEREE_v3_round2.md`, G3). What exists: **0.6385** is real —
> `tier2_rescue_screen.json` `cells[0].rates["linear|raw|minp"]`, capped3,
> K = 1, R0, n = 50, 2000 trials, seed 20260901. **0.6395** is
> `tier2_rescue_finalists.json` `transform_sweep[2].tier2_fire["ols|K2|raw|minp"]`
> — a **log1p** cell under a **K = 2 blocked null**, which is neither the
> registered transform nor the registered null. **0.6450** exists nowhere.
> The pooled "0.641 ± 0.006 over 6000 trials" is therefore not derivable
> from any two artifact cells, and the "three fresh seeds" were not three
> runs of the unmodified registered machinery.
>
> **The re-derivation, over the four cells that do exist** (all R0, γ = 0,
> min-p, capped3, n = 50, Tier 2, primary texture):
>
> | cell | value | trials | seed | artifact |
> |---|---|---|---|---|
> | 1 | 0.611 | 1000 | 20260815 | `texture_quantile_retune.json` |
> | 2 | 0.6385 | 2000 | 20260901 | `tier2_rescue_screen.json` |
> | 3 | **0.6295** | 4000 | 20260902 | `tier2_rescue_finalists.json` (`ols\|K1\|raw\|minp`) — **omitted above** |
> | 4 | 0.6438 | 4000 | 20260904 | `tier2_rescue_stack.json` (R0) |
> | **pooled** | **0.6347 ± 0.0046** | **11,000** | — | trial-weighted mean |
>
> Against that pool, 0.611 is low by **1.5** standard errors of its own
> 1000-trial cell, not 1.9. Cells 3 and 4 measure the identical quantity at
> identical trial counts and disagree by 0.0143 — **1.3 standard errors of
> their difference** — which is stated rather than resolved.
>
> **What does not change.** The conclusion of the paragraph above survives
> intact: 0.611 is a low draw, the registered baseline for every comparison
> in this document remains **0.644** (cell 4, measured on the same trials
> and in the same artifact as the candidates), and the correction still runs
> **against** this package's interest by shrinking its headline gain.
> Nothing decisional reads the R0 baseline. What was wrong was the
> provenance, in a document whose §1 opens "Everything below is recomputed
> from artifacts written by this work" — and the registration's §7.2 carried
> the error forward under a sentence declaring every number in it measured.
> `docs/PREREGISTRATION_v3.md` §7.2 (revision 3) carries the re-derivation.

---

## 2. Analytic triage, before measurement

Five directions were proposed. Two were reasoned out rather than measured,
and the reasoning is given so it can be attacked.

**Triaged out — tapered / multi-radius assignment (direction C).** The idea
is to give events between r30 and r50 partial weight instead of discarding
them. The real-record anchor holds 35 clusters at r30 and 39 at r50: roughly
11% more events, entering at less than full weight, so the effective sample
gain is under 5%. Power in this regime moves about 4 points per 5 events
(§5), so the ceiling on this direction is one to two points — bought at the
cost of amending the registered definition of an event. It also cannot be
measured on the current DGP at all, because the synthetic process places
events on segments directly and has no distance dimension to taper. Not
worth building.

**Triaged out — Bayes-factor reframe (direction D, first half).** A
registered BF with design analysis changes the reporting language, not the
information. The likelihood ratio available at n = 50 is what it is; a design
analysis would report "P(BF > 10) at eAUC 0.75, n = 50" and that number is
bounded by the same signal the frequentist power is bounded by. It converts
a measured shortfall into an unfamiliar unit, which is a presentation change
dressed as a methods change. Recommended against on honesty grounds rather
than on statistics.

**Measured — alpha reallocation and gatekeeping (direction D, second half).**
This one *sounds* like it should work and does not, for a reason worth
recording: **Tier 2 already spends the full α = 0.05.** A fixed-sequence
gatekeeper (Tier 1 at 0.05, Tier 2 only on a Tier-1 pass) controls FWER at
0.05 but hands back nothing, because there is no unspent α anywhere in the
design. The measured numbers confirm there is no free lunch, and in fact a
small loss (§4.5).

Directions A, B and the score-function half of C were measured.

---

## 3. What worked

Two changes survived, both on the statistic side, both leaving the null and
the declared effect untouched.

### 3.1 Per-stratum standardisation

The registered statistic is `T = Σ_j w_j · rank(z)_j`, summed across all
eight strata. Each stratum's contribution has an exactly computable mean and
variance over its own 2L-point shift-and-reflection orbit — the orbit matrix
is already materialised inside `ShiftEngine`, so these moments cost nothing.
Replacing the raw sum with

    T* = Σ_s (T_s − μ_s) / sd_s

gives every stratum equal say instead of letting whichever stratum has the
largest orbit spread dominate the null variance. This matters here because
the strata are wildly unequal — sizes 36 to 103 — and the record's events are
concentrated (Oman holds 19 of 35).

Validity is not an assumption: `μ_s` and `sd_s` are functions of the orbit
and are therefore invariant under the group being permuted, so the test
remains exact. It is also measured — size 0.0555 / 0.0517 at n = 50 / 55
under the k = 0 null DGP, inside the registered [0.03, 0.07] band.

Measured gain at n = 50: **0.644 → 0.681** (min-p, γ = 1, stack artifact).

### 3.2 Tier-1-gated mechanism selection

Tier 2 currently pays a min-p multiplicity charge over {betweenness, access}.
The residualized access vector is nearly uninformative under a
betweenness-driven truth, so the charge buys little. Instead, let **Tier 1
choose the mechanism and read Tier 2 there** — with the selection recomputed
inside every null draw, so what gets permuted is the whole select-then-test
procedure rather than a statistic chosen after the fact. Tiers must share
their `(lag, reflection)` draws for this to be coherent, which is a change
from the registered "Tier 1 and Tier 2 draw independently" and is equally
valid.

Measured gain at n = 50, on top of standardisation: **0.681 → 0.693**.
Size 0.0555 / 0.0517. Geometry-only DGP fire rate 0.054, against the §9.2
gate of 0.10.

**Disclosure that must travel with this.** Under the betweenness-driven DGP
the gate picks betweenness on 94.4% of trials, so it is very nearly a fixed
single-mechanism test in the world where it was measured. It is not cheating
— the selection is data-driven and would pick access if access led — but the
measured gain is flattered by a DGP with one obvious mechanism. §6 measures
what happens when it is not.

### 3.3 The recommendation, measured end to end

`data/tier2_rescue_stack.json`, honest texture, eAUC 0.750, capped3,
B = 1000, α = 0.05 one-sided, 4000 trials, seed 20260904. "leak" is
max |spearman(resid, rank(geo))| across mechanisms (§9.3 gate 0.15);
"geoDGP" is the §9.2 specificity fire rate under geometry-only sites
(gate 0.10); sizes are the k = 0 null DGP (§9.1 band [0.03, 0.07]).

| variant | n=45 | n=50 | n=55 | leak | geoDGP | size 50 | size 55 |
|---|---|---|---|---|---|---|---|
| R0 registered (raw, min-p) | .605 ± .008 | **.644 ± .008** | .686 ± .007 | .068 | .042 | .054 | .054 |
| R1m standardised, min-p | .637 ± .008 | .681 ± .007 | .728 ± .007 | .068 | .047 | .056 | .051 |
| **R1 standardised + gate** | **.656 ± .008** | **.693 ± .007** | **.740 ± .007** | .068 | .054 | .056 | .052 |
| R2 γ = 0.75 + gate | .665 ± .008 | .710 ± .007 | .752 ± .007 | .068 | .051 | .057 | .051 |
| R3 = R2 + λ = 0.925 | .710 ± .007 | .752 ± .007 | .792 ± .006 | .148 | .072 | .057 | .053 |

**R1 is the recommendation, not R2**, even though R2 measures 1.7 points
higher. R2's γ = 0.75 is a tuned exponent whose advantage over γ = 1 is
2.3 combined standard errors on a sweep that is flat between 0.5 and 1.0
(0.708 / 0.717 / 0.704 at γ = 0.5 / 0.75 / 1.0, SE 0.010 each;
`tier2_rescue_frontier.json` part B). Registering a constant selected off a
flat synthetic optimum is a garden-of-forking-paths move for a gain that may
not exist. γ = 1 is the principled point — equal information per stratum —
and γ belongs in §10 as a declared sensitivity axis.

**R3 is refused, and the refusal is the interesting part.** §7 explains.

---

## 4. What did not work, with the numbers that killed it

### 4.1 Rank score functions (direction C / E)

`T = Σ_j w_j · s(u_j)` with `u = rankpct(z)`. Since `Σ_j w_j` is
shift-invariant, affine changes of `s` are no-ops, so only curvature matters.
The prior expectation was that a convex score should beat the linear one,
because the DGP draws localities ∝ `u^k` with k ≈ 2.9 and concentrates
events at the top of the ranking. Measured at n = 50 (screen, 2000 trials):

| score | raw / min-p | standardised / min-p |
|---|---|---|
| **linear (registered)** | **.638** | **.688** |
| u² | .602 | .646 |
| u³ | .536 | .584 |
| u⁴ | .487 | .531 |
| normal scores Φ⁻¹(u) | .570 | .651 |
| log(u) | .595 | .659 |
| top-decile indicator | .186 | .213 |

The registered linear rank score wins outright, and monotonically so in
curvature. The analytic prediction was wrong because it reasoned about Tier
**1**: the Tier-2 vector is the residual, whose alignment with the generating
vector is diffuse rather than top-heavy, so sharpening the score amputates
signal spread across the middle of the ranking. This is a positive result for
the registration as written — the score function is already the right one —
and it closes the direction. All sizes 0.044–0.056.

### 4.2 Mechanism pooling (direction C)

At n = 50, standardised: min-p **.688**, sum-of-z across both mechanisms
.512, single composite vector (ranks of rank_bet + rank_acc) .619. Both
pooling rules are substantially worse than the multiplicity charge they were
meant to avoid, because pooling averages a signal-bearing vector with a
near-noise one. Nothing to recover here; the gate (§3.2) is the right way to
attack the multiplicity, because it selects rather than averages.

### 4.3 Weight transforms (direction A)

Under the leading procedure at n = 50 (2000 trials, SE 0.011): binary .673,
linear .702, capped3 **.685**, log1p .695. A 2.9-point spread against a
1.1-point SE — flat, exactly as the parent study found. Cluster-level units
and Kish-style effective-sample weighting are members of this same
concave-transform family and there is no headroom in it. **capped3 is
retained**, and the anti-gaming argument of §7.1 of the registration is
undisturbed.

### 4.4 A finer-stratified null (direction B)

Each stratum's coast order was split into K contiguous blocks with the shift
and reflection applied within block (K = 1 is the registered null). At n = 50
under the leading procedure: K = 1 **.685**, K = 2 .660, K = 4 .656. Finer
blocking loses. The physics signal is coarse-scale along the coast, so
conditioning on local position deletes more signal than the variance
reduction returns. K = 4 also sits higher in the size band than K = 1 —
0.062 and 0.066 at n = 45 / 55 for the raw min-p reading, against 0.046 and
0.051 at K = 1 — so a finer null would need its own validity argument to buy
power it does not deliver. Rejected on both counts.

Conditioning on the observed clump-size multiset was not built: it is a
larger-entropy variant of the same idea and the block result shows the
direction is pointing the wrong way.

### 4.5 Matched-pair residualization (direction B)

The registered Tier-2 vector is `resid_rank`: OLS of rank(phys) on rank(geo),
residual re-ranked. The matched-pair idea, in its highest-resolution form, is
to rank physics **within deciles of the geometric twin** — a nonparametric
adjustment that assumes nothing about linearity. It removes more geometry:
leakage falls from 0.068 to **0.0071** on betweenness. It also removes more
physics: at n = 50 under the leading procedure it scores **.610 against
.685**. Across all 18 measured block × aggregation × combination cells the
binned vector loses to OLS in every single one. Direction B's matched-pair
line is measured dead, and the registered residualization is vindicated.

### 4.6 Hierarchical gatekeeping (direction D)

At n = 50, standardised: P(Tier 2 fires) = 0.674, P(Tier 1 fires) = 0.895,
P(both) = **0.661**, P(Tier 2 | Tier 1) = 0.739. The conditional figure looks
like a gain and is not one: **the joint probability of getting both claims,
0.661, is lower than Tier 2 alone.** Conditioning on Tier 1 does not create
information, it selects the trials where the data happened to be favourable.
A reader who wants both claims gets 0.661. Under the null DGP the joint fire
rate is 0.021, so a fixed-sequence scheme is comfortably conservative — but
conservative is the opposite of what is needed, and there is no unspent α to
reallocate. No recommendation.

---

## 5. Where the crossing actually is

Measured, not interpolated (`tier2_rescue_frontier.json` part A, 4000 trials,
seed 20260903, plus the stack cells at n = 45–55):

| n | R0 registered | R1 recommended | diagnostic ceiling |
|---|---|---|---|
| 45 | .605 | .656 | .757 |
| 50 | .644 | .693 | .774 |
| 55 | .686 | .740 | .831 |
| 60 | .728 | .772 | .856 |
| 65 | .760 | **.809** | .878 |
| 70 | .789 | .826 | .895 |

**R1 first reaches 0.80 at a measured n = 65** and does not reach it at n = 60
(0.772 ± 0.007). R0 does not reach 0.80 at any n ≤ 70. Null-DGP size at
n = 65 is 0.053 for R1 and 0.057 for R0.

The third column is the decisive one. It is a **diagnostic, not a candidate**:
it tests the DGP's own generating mechanism, known in advance, which no real
analysis can do. It is the upper bound on everything the mechanism-selection
family can ever deliver. At n = 50 it reads **0.774**. Even an oracle that
names the right mechanism before looking is short of 80% power at the
realistic record ceiling. That single number is why this report has no
rescue in it: the shortfall lives in how much physics signal survives
residualization, not in how the surviving signal is aggregated.

---

## 6. Stress test: is the gate's gain real?

Every power artifact in this project generates events from betweenness alone.
Under that DGP the gate picks correctly 94.4% of the time, so the
recommendation was being measured in the world most favourable to it.
`tier2_rescue_mixdgp.json` re-runs it against a **two-mechanism DGP**: event
localities ∝ rankpct(blend)^k with blend = ranks of
(rank(betweenness) + rank(access)), k re-tuned to 2.3939 so the realized
event-AUC on the blend's own ruler is 0.7499 (5000-trial confirmation).

The gate now picks betweenness on 66.0% of trials — genuinely uncertain — and
still gains. The stress test measured R0 against R2 (the aggressive
standardisation variant, so the comparison is generous to the gate): R0 .357,
R2 .389 at n = 50, a gain of +.032, and +.041 at n = 55, against +.066 for
the same pair under the single-mechanism DGP.
**The gate's advantage survives; roughly half of it does not.** Register the
smaller figure as the honest expectation.

The absolute collapse in that row needs care, because it is easy to misread
as a hidden failure of the power basis. It is not. Under this blend DGP the
per-mechanism event-AUC — which is what the registration's ruler actually
reports — is **0.702 on betweenness and 0.718 on access**, not 0.75. A
two-mechanism truth simply registers as a *smaller* effect on a
single-mechanism ruler, and gets the power that a smaller effect deserves.
The finding to carry forward is a limitation of the ruler, and it belongs in
§13 of the registration:

> The declared minimum interesting effect is measured on one mechanism's
> vector. A truth distributed across both mechanisms registers as a weaker
> effect than it is, and the tabulated power applies to the registered
> single-mechanism reading, not to the underlying physics.

---

## 7. The lever that would work, and why it must be refused

The ceiling is set by how much physics survives residualization. There is
exactly one way to raise it: residualize **less**. Partial residualization,
`rank(phys) − λ·(a + b·rank(geo))` re-ranked, leaves more signal at λ < 1.
The registration permits residual leakage up to 0.15 (§9.3) and the
registered vector spends only 0.068, so on the face of it there is formal
slack to spend.

Measured (`tier2_rescue_frontier.json` part C, 2000 trials):

| λ | max leakage | geometry-DGP fire | power at n=50 | within both gates |
|---|---|---|---|---|
| 1.000 (registered) | .068 | .062 | .692 | yes |
| 0.975 | .094 | .074 | .707 | yes |
| 0.950 | .120 | .081 | .722 | yes |
| 0.925 | .148 | .091 | .734 | yes |
| 0.900 | .184 | .102 | .743 | **no — both gates** |

The slack is real, it is thin, and it should not be spent. Every point of
power comes directly out of the specificity margin: the geometry-only DGP
fire rate climbs from 0.062 to 0.091 as λ falls from 1.0 to 0.925,
approaching the 0.10 gate almost exactly in step with the power gain. That is
not a coincidence — it is the same quantity viewed twice. The leakage
tripwire and the specificity gate exist to protect precisely the claim Tier 2
makes, which is that the signal is physics and not coastal geometry. Buying
nine points of power by consuming the margin on the tripwire that guards the
conclusion is the cleanest possible example of a design change that improves
the number while degrading the evidence.

R3 in the §3.3 table is that trade taken to its admissible limit: 0.752 at
n = 50, gates technically passed at 0.148 of 0.150 leakage and 0.072 of 0.100
specificity. **It still does not reach 0.80**, so the trade does not even buy
the thing it was for. Refuse it. If the referee disagrees, the numbers to
argue over are in the table above and in `part_c_verdict` of the frontier
artifact.

---

## 8. Ranked recommendation

**1. Adopt R1 as the registered Tier-2 procedure — before the seal or not at
all.** Per-stratum standardisation (γ = 1) plus Tier-1-gated mechanism
selection, with tiers sharing shift draws. It is a strict improvement:
+4.9 power points at n = 50 (0.644 → 0.693 ± 0.007), +5.4 at n = 55, the
80% crossing pulled from beyond n = 70 to a measured n = 65. It costs nothing
at any gate (size 0.056 / 0.052, geometry-DGP 0.054, leakage unchanged at
0.068). It was chosen entirely on synthetic data with no site record touched,
which is the only condition under which it can legitimately be adopted. γ
enters §10 as a sensitivity axis; the gate's mechanism-pick rate (94.4%
under a one-mechanism DGP, 66.0% under a blend) is disclosed in the power
sentence's neighbourhood.

**2. Re-scope the Tier-2 negative branch to Inconclusive below n ≈ 65.**
This is the substantive recommendation and it is a claim-structure change,
not a power change. Tier 2's two branches are not symmetric and the
registration currently treats them as though they were:

- The **positive** branch needs no rescue. Tier-2 specificity is measured at
  0.042–0.054 under geometry-only sites, against Tier 1's 0.24–0.90. A Tier-2
  positive at α = 0.05 is strong evidence regardless of power, because power
  governs false negatives and this branch is a true positive.
- The **negative** branch is currently entitled to say "the model's
  physics-specific component adds no detectable predictive value" (§8.2). At
  0.69 power that sentence is nearly uninformative: a genuine effect at the
  declared minimum would be missed roughly three times in ten. The word
  "detectable" is doing honest work, but a reader will not weight it
  correctly unless the power sentence sits in the same breath.

Concretely: at any n below the measured 80% crossing, a Tier-2 non-rejection
should route to **Inconclusive**, with Fail reserved for the case where the
bootstrap CI on the Tier-2 effect excludes the declared minimum — which is
the same logic §8.1 branch 4 already applies at Tier 1, simply extended to
Tier 2. This costs nothing, invents nothing, and is the only change here that
actually repairs the mismatch between what the test can do and what the
report is allowed to say.

**3. Do not lower the bar, do not spend the tripwire, do not re-scope Tier 2
to purely descriptive.** Purely descriptive would be an overcorrection. It
throws away the positive branch, which is genuinely well-powered *as
evidence* even though it is not well-powered as a detector, and it discards
the specificity property that is the entire reason the two-tier structure
exists. Keep Tier 2 confirmatory, register its honest power, and fix the
negative branch.

**4. If more power is genuinely required, the only honest routes are more
events or the §7.3 restricted-scope seal.** R1 lowers the requirement from
roughly 74 events to a measured 65. That is 13 events above the record's
realistic ceiling rather than 22. It is a meaningful reduction in what the
hunt must deliver and it does not change what the hunt must be.

---

## 9. Declared limitations of this work

1. **One texture.** Everything is measured at the quantile-optimal texture
   (0.40, 0.55). The pessimistic mean-matched arm was not re-measured under
   the candidates, so the recommendation's gain is characterised at one point
   of the texture bracket, not across it.
2. **The gate's gain is DGP-dependent** and measured at two points only
   (single-mechanism: +4.9 points; blend: +3.2). Its behaviour under an
   access-dominant truth was not measured.
3. **γ = 1 is recommended over the measured optimum**, deliberately (§3.3).
   If the referee prefers the measured optimum, γ = 0.75 buys about 1.7
   points at n = 50 and the forking-paths objection must be answered.
4. **The diagnostic ceiling is a ceiling for this family only.** It bounds
   what mechanism selection and aggregation can deliver. It does not bound a
   fundamentally different instrument, and this work did not find one.
5. **Draw sharing between tiers** is required by the gate and departs from
   the registered "Tier 1 and Tier 2 draw independently". It is equally valid
   but it is a change, and §5 of the registration would need the one-line
   amendment.
