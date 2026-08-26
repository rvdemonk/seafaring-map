---
created: 2026-08-13
status: ROUND 4 FINDINGS
tags: [seafaring-map, preregistration, v3, referee, audit, group-sequential, blind, seal]
source: "Independent adversarial audit of docs/PREREGISTRATION_v3.md revision 4 (5c4e037), scoped to the two-look group-sequential amendment and everything it touched, against docs/REVISION4_NOTES.md, docs/SEQ_MEASUREMENTS.md, docs/PREREQ_3CDE.md, docs/REFEREE_v3_round1/2/3.md, docs/workorders/prereg-v3-seal-and-run/{spec,manifest}.md, hooks/pre-commit, and the artifacts data/{seq_power_grid,seq_size_grid,prereq_3c_blend_eauc,prereq_3d_v2_ruler_primary,g6_tier1_size,event_ledger}.json plus seq_power_grid.py / seq_size_grid.py / prereq_3c_blend_eauc.py / prereq_3d_v2_ruler_primary.py"
purpose: Referee findings on the two-look group-sequential amendment, before the seal
---

# Referee round 4: pre-registration v3, revision 4 — the two-look amendment

I approached this document cold. I did not read rounds 1–3 for their
conclusions before forming my own; I read them afterwards, to check that what
I was about to say had not already been said and answered. I treated the
one-shot design as certified through revision 3 and audited the sequential
layer, the prerequisite discharges, and every clause revision 4 moved.

**The arithmetic is clean.** I recomputed every power, size and specificity
cell the amendment quotes directly from the raw fire counts in
`data/seq_power_grid.json` and `data/seq_size_grid.json` — not from the rates
those artifacts also carry, and not from `docs/SEQ_MEASUREMENTS.md`. Thirty-two
§7.4.5 power cells, twenty-seven §9.1 size cells, seventeen §9.2 specificity
cells, the eight-point gate pick-rate series, both prereq 3(a)/3(b) blocks and
both pessimistic arms reproduce **exactly**, rate and standard error, to four
decimal places. The pooled .8007 ± .0026 recomputes to the digit from
(.809 × 4000 + .7991 × 20,000) / 24,000; the 1.45-SE difference, the lower
bounds .8069 and .7972, and the "5.6 SE below / 4.4 SE above" statements are
all correct as arithmetic on measured quantities. The
`tier2_080_crossing` field says what §7.2 says it says, at both locators and
at every α, including the α = .03 row where the two locators disagree. The
drafter's self-reported catch (the §9.1 Tier-2 n = 70 α = .005 cell, .0050 not
.0055) is correct in the committed text: the artifact reads .0050 for the null
DGP and .0055 for the geometry DGP, and the document now has each in its right
place. **I found no transcription error in revision 4.** After the G3 incident
that is worth stating plainly.

**Blindness holds in the new code.** `seq_power_grid.py`, `seq_size_grid.py`,
`prereq_3c_blend_eauc.py` and `prereq_3d_v2_ruler_primary.py` never open
`data/sites.json`. They call `load_predictors()` — the real predictor vectors —
and place **synthetic** events on them, which is the same construction every
certified power artifact in this project uses. The only real-record quantity
that enters is the r15 anchor row, read from `data/event_ledger.json` through
`texture_k_check.load_anchor()`, which is a count vector and touches no
predictor. No new code path joins the real record to a predictor value.

**What I did find is one hole that the amendment itself opens, and that no
previous round could have found, because before revision 4 it did not exist.**
The one-shot design had a single moment of contact with the record, and
everything before that moment was blind. A two-look design has an interval —
between Look 1 and Look 2 — in which the analyst has seen the predictor-vs-site
relationship and the corpus is still being built. Nothing in this registration
governs that interval. That is J1, and it is a BLOCKER.

Four further findings (J2–J6) are MAJOR and, I believe, all supervisor-
applicable: three are drafting defects in text the amendment wrote, one is a
missing measurement parameter, and one is a threshold choice I think was made
on the wrong precedent.

**Verification method.** No site-vs-predictor statistic was computed by me or
by anything I ran. I opened `data/prediction_vectors.json` only to hash it.
`data/event_ledger.json` was read for its published count fields only.

---

## Summary

| severity | count |
|---|---|
| BLOCKER | 1 |
| MAJOR | 5 |
| MINOR | 7 |
| NOTE (sound, or verified, no action) | 5 |
| **total findings** | **18** |

Verdict: **REVISE AND RESUBMIT** — see the closing section for the scope,
which is narrow.

---

## J1 — BLOCKER. The amendment unblinds the analyst in the middle of data collection, and no registered rule governs acquisition between the two looks

**The claim.** §7.4.4's type-I argument is that Bonferroni bounds each tier's
family-wise error at .05 "regardless of the dependence between the two looks".
That is true of *dependence*. It is not the whole condition. The bound
`P(fire at 1 ∪ fire at 2) ≤ α₁ + α₂` requires each look's marginal level to be
at most its own α, and Look 2's marginal level is `α₂` only if the Look-2
corpus was **not assembled using knowledge of the predictor-vs-site
relationship**. Look 1 destroys exactly that blindness, and the corpus keeps
growing afterwards. The registration nowhere closes the gap.

**The evidence, in the document's own terms.** The registration is explicit
that acquisition steering is legitimate *because* the steering criterion is
predictor-blind. §3.3, acquisition-steering disclosure:

> "The steering criterion is `min(c_j, 3)`, a function of the count vector
> alone, and is predictor-blind; the null conditions on the observed weight
> vector, so steered acquisition cannot inflate type I error."

That sentence is the guarantee, and its premise is that the steerer cannot see
the predictors' relationship to the record. §7.1 rests on the same premise
("Sealing when a predictor-blind count crosses a pre-declared line is not
optional stopping, because the stopping rule cannot see the outcome"), as does
§3.3's freeze rule and G2's disposition. Every one of those sentences was
written for a design in which nobody sees a site-vs-predictor statistic until
the single run.

Under revision 4, Look 1 runs at the seal and writes
`data/result_preregistered_v3_look1.json`, which §14 requires to contain `m*`,
both effect rulers, both bootstrap intervals, the grid summary, the LOSO signs
and the localities table. After that, ingestion continues under §3.3 clause 2
until the Look-2 freeze, §7.3 clause 3 states that **"Adding targets is always
permitted"**, and the party directing acquisition is the party holding that
result file. An analyst who knows which mechanism won, what the effect looks
like, and which localities carry it can — without a shred of bad faith, exactly
as §7.1 says of the weight arm — pursue the cheapest remaining dates at
localities that sit high on the winning vector. Under H0 those are still real
dates on real sites; they simply arrive on high-ranked segments because that
is where they were sought. The circular-shift null conditions on the observed
weight vector and permutes it within strata; it cannot see that the weight
vector was built with the ranking in hand. Look 2's realized type-I rate is
then above α₂, and no union bound repairs a marginal level that is itself
wrong.

**This is not hypothetical in this project.** The workorder manifest for this
very workorder, entry of 2026-08-13 (late night), records the acquisition plan
for the interval:

> "Lewis to send Possehl emails (carrot-less round 1; **Look-1-result carrot
> reserved for follow-ups**, with the no-site-preferences rule)."

So the Look-1 result is already scheduled to be used as an instrument of
post-Look-1 acquisition, and the only discipline named is a "no-site-
preferences rule" that appears **nowhere in the registration**. A convention
living in a manifest is the F14 problem — a rule that can be reached by editing
a markdown file — applied to the one channel that can break the amendment's
error control.

**Second limb: the discretion over *when* Look 2 happens is also now
unblinded.** §7.3 gives Lewis an option — "Lewis **may** — exactly once — seal
and run at the count then held" — on the exhaustion route, and revision 3's
H11/G32 analysis of that discretion was conducted for a blind decision-maker.
Post-Look-1 it is a choice about `n` made by someone who has seen the effect.
(See also J10, which is the textual half of the same problem.)

**Why the existing machinery does not cover it.** `hooks/pre-commit` enforces
three things: ledger regeneration against the staged corpus, the clause-6
coordinate guard, and the single-commit trigger-crossing jump. None of them is
about *which* events are acquired. §3.3 clause 7's one-source-per-commit
convention constrains batching, not selection. The frozen hunt list
(`data/hunt_list_at_seal.json`, 22 targets) would have constrained selection —
but §7.3 clause 3 explicitly permits additions, and the manifest shows the
target set moving daily.

**Remedy.** One of the following must be registered before the seal, in the
document, not in a manifest:

1. **Preferred, and cheapest: freeze the Look-2 evidence base at the seal.**
   Register that the Look-2 corpus may contain only events from targets
   identified **before the Look-1 run** — the frozen hunt list plus a
   dated, committed addendum of targets identified pre-Look-1 — and that any
   target first identified after Look 1 is excluded from `c` at Look 2 and
   reported separately as exploratory. This makes the Look-2 increment a
   function of a pre-unblinding decision set, which is the property §3.3's
   steering paragraph needs.
2. **Or: a registered acquisition blind.** The Look-1 result file's
   site-vs-predictor content (effect rulers, `m*`, per-mechanism p-values, grid
   and LOSO summaries, locality table) is committed encrypted or withheld from
   whoever directs acquisition until the Look-2 freeze; only the verdict word
   (CONTINUE / positive) is disclosed. This is the strongest fix and the least
   convenient, since Lewis is both hunter and reader.
3. **Or, weakest and probably insufficient: register the "no-site-preferences
   rule" verbatim** as a binding clause — every post-Look-1 acquisition
   contact must not name or prioritise sites, targets are pursued in a
   pre-declared order, and every post-Look-1 ingestion is disclosed in the
   Look-2 report with the date the target was first identified.

Whichever is chosen, §7.4.4's validity paragraph must be amended to state the
condition it actually depends on: **the bound holds under any dependence
between the looks, provided the Look-2 corpus is not selected using
information from Look 1.** As written, that paragraph claims more than
Bonferroni delivers.

*Note on what is not wrong.* I could construct no other channel from Look 1 to
Look 2's distribution. Seed reuse (J18) does not do it. Threshold reuse does
not: n = 70 is fixed before either look. The nesting itself does not: the
union bound is indifferent to it, and conditioning Look 2 on Look 1's
non-firing makes the bound strictly conservative. The hole is acquisition, and
only acquisition.

---

## J2 — MAJOR. The amendment's load-bearing admissibility argument is false at Tier 1, and §8.3 contradicts itself in the sentence that states it

**The claim.** §3.3's amendment block admits the Look-1 freeze — which is the
seal commit, chosen by Lewis, and not a predictor-blind trigger event — on this
ground:

> "at Look 1 the reachable verdict set is *positive or CONTINUE* at every `n`
> the corpus can hold (§8.2 as amended), so the choice of freeze moment cannot
> select a verdict. It selects only the power, which is reported as a measured
> fact."

`REVISION4_NOTES.md` choice 6 names this as the amendment's load-bearing
argument and asks for it to be attacked. Two things are wrong with it.

**First, it is an argument about Tier 2 offered as an argument about the
design.** Its citation is §8.2, which is the Tier-2 branch. At Tier 1 the
Look-1 reachable verdict set is not {positive, CONTINUE}. The document says so
itself, in §8.3:

> "**At Look 1 there is no Fail**: §8.1's branch 4 is replaced by T1-C (§8.1),
> so the Look-1 reachable verdict set is {**Fail on branch 1**, Pass,
> Inconclusive on branch 3, CONTINUE} at Tier 1 — branch 1's Fail is a sanity
> failure on the grid median and not a p-value verdict, and **it remains
> reachable at both looks**"

"At Look 1 there is no Fail" is contradicted by its own colon-clause thirteen
words later. Branch 1 fires on a grid-median Tier-1 eAUC ≤ 0.5 and returns
**Fail** — a negative verdict about the engine, reachable at Look 1, and a
function of the data and therefore of which corpus the freeze moment captures.
Branch 3's Inconclusive is likewise a Look-1 outcome. So the premise "the
freeze moment cannot select a verdict" is false as stated. It is true of
Tier 2; at Tier 1 what is true is the weaker and still useful proposition that
**the only non-firing Look-1 Tier-1 outcome is CONTINUE**, because branches 2
and 3 both require `p_1 < α₁` and branch 1 is a sanity gate evaluated before
any p-value.

**Second, "only the power" understates what is on the table by a wide margin,
and §7.4.5's presentation conceals the range.** §7.4.5 tabulates Look 1 at
n = 38 and n = 40 only, captioned "the two n the Look-1 freeze can plausibly
deliver". But the Look-1 freeze is the seal commit, the seal date is not
pinned anywhere in this document, and §8.4 filling rule 1 explicitly permits a
Look-1 report to quote any of the eight grid n at α₁. Recomputed from the
artifact's fire counts, Tier-1 power at α₁ = .02 on the primary texture runs:

| n | 38 | 40 | 50 | 55 | 60 | 65 | 70 | 80 |
|---|---|---|---|---|---|---|---|---|
| Tier 1 @ α₁ = .02 | .6638 | .6885 | .8000 | .8313 | .8689 | .8885 | .9123 | .9426 |
| Tier 2 @ α₁ = .005 | .2221 | .2410 | .3231 | .3579 | .4039 | .4453 | .4817 | .5429 |

Delaying the seal from n = 38 to n = 55 buys **16.8 points** of Look-1 Tier-1
power and more than doubles the Look-1 Tier-2 lottery ticket. That is a large
discretionary quantity, and the document neither bounds it nor displays it.
The reason it is nevertheless *acceptable* is not the argument §3.3 gives; it
is that the chooser is blind — no predictor-vs-site statistic exists — so the
freeze moment cannot correlate with the outcome. That is a good reason, and it
is the reason the document should give.

**Remedy** (supervisor-applicable, no measurement needed):

1. Restate §3.3's amendment block tier by tier: at **Tier 2** the Look-1
   verdict set is {positive, CONTINUE}; at **Tier 1** it is {Fail on branch 1,
   Pass, Inconclusive on branch 3, CONTINUE}, and the only *non-firing*
   outcome is CONTINUE.
2. Replace "cannot select a verdict" with the true ground: **the freeze moment
   is chosen by a party who has computed no site-vs-predictor statistic, so it
   cannot be correlated with the Look-1 outcome; what it selects is power, and
   the range it selects over is [.6638, .9426] at Tier 1 and [.2221, .5429] at
   Tier 2 across the measured grid.** Put that range in the document.
3. Fix §8.3's self-contradiction: "At Look 1 there is no Fail **on branch 4**".
4. Consider — I do not insist — pinning the seal to the first ledger commit
   after referee round 4 closes, which removes the discretion entirely at a
   cost of nothing, since the blindness argument already makes it harmless.

---

## J3 — MAJOR. "Exactly once per look" is not mechanically enforceable from the registered text

**The claim.** §12.1's α ledger — ".05 per tier, spent .02 + .03 at Tier 1 and
.005 + .045 at Tier 2, exhausted after Look 2" — is the amendment's central
discipline, and Appendix B item 3 exists because the drafter correctly expects
a post-seal author to reach for a re-run. The enforcement registered for it is
this, in §8.1 branch 0 and §14:

> "**At either look the run additionally refuses if that look has already been
> run**: the run script refuses to write over an existing
> `data/result_preregistered_v3_look1.json` or `..._look2.json`"

That is a file-existence check, inside a script that **does not yet exist**
(prerequisite 8), defeated by `rm`, and leaving no trace when defeated. There
is no committed α ledger, no requirement that a result file be committed at all,
no hash of a result file recorded anywhere, and no requirement that the run
refuse on a dirty working tree. Against the specific procedure Appendix B item 3
refuses — "discard the numbers, delete the output, tell no one" — the registered
guard is exactly the thing that procedure deletes.

This is the more striking because the repository **already has the mechanism**.
`hooks/pre-commit` enforces three unrelated disciplines (clause 5's ledger
regeneration with a staged-corpus hash match, clause 6's coordinate-equivalence
guard, and the trigger-crossing jump guard), and H10's residuals were closed by
extending it. The α ledger is the one discipline in the document with a
comparable claim on mechanical enforcement and it has none.

I record, in the guard's favour, that the Look-2 direction fails safe: §14
requires Look 2 to refuse unless the Look-1 file exists **and** records
CONTINUE at the tier being evaluated, so deleting the Look-1 file blocks Look 2
rather than freeing it. The unguarded direction is re-running Look 1.

**Remedy** (supervisor-applicable; it is a hook and four sentences):

1. Register an **append-only α ledger**, `data/alpha_ledger.json`: one row per
   executed look per tier, written by `test_preregistered_v3.py` before it
   computes any statistic, carrying the look index, the tier, the α spent, the
   UTC timestamp, the frozen corpus and ledger SHA-256s, and the git HEAD.
2. Register that the run **refuses if the working tree is dirty** and that the
   result file and the ledger row are **committed in the same commit as the
   run**, with the result file's SHA-256 recorded in that commit message.
3. Extend `hooks/pre-commit` with a fourth check: a commit may not **delete or
   modify** an existing `data/alpha_ledger.json` row or an existing
   `data/result_preregistered_v3_look*.json`; append only.
4. Cross-reference the hook from Appendix B item 3, so the refusal and its
   enforcement sit together.

None of this makes the discipline unbreakable — a determined author can
`--no-verify`. It makes breaking it **leave a trace**, which is all a
pre-registration ever achieves, and it is what §3.3 clause 5 already achieves
for the corpus.

---

## J4 — MAJOR. §8.4's verbatim L2 template omits the pessimistic-arm disclosure that §8.4 rule 5 declares mandatory, and the template may not be reworded to add it

**The claim.** This is G20's defect recurring in the text that replaced the
sentence G20 was about: a "verbatim" template that cannot carry its own filling
rules.

§8.4 rule 5, as rewritten by revision 4:

> "**Replacing them, one new disclosure is mandatory**: wherever a Tier-2
> negative or the n = 70 threshold is mentioned, the pessimistic-arm figure at
> that n is stated beside it, because the threshold is set on the primary
> texture and the pessimistic arm does not reach 0.80 until n = 80 (§7.2)."

§7.2 says the same thing twice ("**The pessimistic figure is disclosed wherever
the threshold is quoted**… and §8.4 rule 5 carries that disclosure into every
report"), and §8.2's T2-4 repeats it a third time. Now the template that is the
sole vehicle for it, L2:

> "**The measured 80% crossing for the registered Tier-2 procedure at this
> look's α₂ = 0.045 is n = 70, at power .8124 ± .0028 (lower 95% bound
> .8069); at n below 70 …**"

The pessimistic-arm figure at n = 70 — **.7746 ± .0030**, verified from the
artifact's fire counts — does not appear. The template's earlier pessimistic
blank is filled at the *observed* n, so it supplies .7746 only in the single
case where the observed n is exactly 70, which is the one case where the
disclosure matters least because the reader can already see it. And §8.4
forecloses the obvious repair: "No other part of either sentence may be
reworded except through templates 2a and 3a below", neither of which touches
the crossing clause.

So a Look-2 report at n = 55 — the modal expected case — states the n = 70
threshold, quotes .8124, and omits the fact that on the other admissible
texture arm that same n = 70 delivers .7746, below the bar the threshold is
named for. That is precisely the omission rule 5 was written to prevent.

**Remedy** (supervisor-applicable, one clause): amend template L2's crossing
sentence to read "…is n = 70, at power .8124 ± .0028 (lower 95% bound .8069)
under the primary texture and **.7746 ± .0030 under the pessimistic texture,
which does not reach 0.80 until n = 80**; at n below 70…". Then re-check rule 5
against both templates as amended.

---

## J5 — MAJOR. The [0.6α, 1.4α] band is adopted without registering the trial count or the cell set the seal-time tripwire is evaluated at, and at the trial count the project's own size script uses it is not evaluable at α = .005

**The claim.** `REVISION4_NOTES.md` choice 1 asks whether the four-in-a-thousand
window at α = .005 is evaluable. Measured on the amendment's own grid it is,
comfortably. Re-derived from the artifacts:

| trials per cell | SE at α = .005 | band half-width 0.4α | in SE | P(false failure per cell) |
|---|---|---|---|---|
| 2,000 | .00158 | .00200 | 1.27 | **0.205** |
| 4,000 | .00112 | .00200 | 1.79 | **0.073** |
| 20,000 | .00050 | .00200 | 4.01 | 0.0001 |

At the grid's 20,000 trials the band is a 4-SE window and the measured cells
pass with room (widest excursion .0063 against a band running to .007, the
Tier-2 n = 38 cell — verified from fire counts). **The problem is not the band;
it is that the registration pins the band and pins nothing else.**

§9 opens "All must hold at seal; any failure **blocks the seal and therefore
the run**", and §14 prerequisite 8 requires the tripwires "§9.1–9.7 re-measured
and recorded" — for Look 1 at the seal, and again for Look 2 against the
Look-2 corpus. Nothing registers **at how many trials**, or **at which (n, α)
cells**. The only committed script that measures size at a registered
configuration, `g6_tier1_size.py`, runs **4,000 trials** and measures **α = .05
only** (verified: `data/g6_tier1_size.json`, `alpha: 0.05`, `trials: 4000`). A
seal-time re-measurement at that script's parameters would run the α = .005
band at ±1.79 SE, a 7.3% false-failure rate **per cell**; across the eight or
so tier × n cells the split actually spends, the probability of at least one
spurious breach is around 20–30%, and a breach blocks the seal. That is a
tripwire more likely to fire on Monte Carlo noise than on a real defect,
attached to the arm — Look 1's Tier-2 α — that §9.1 itself calls "the arm most
exposed to a size failure and the least able to afford one".

The second half is the cell set. The Look-1 freeze delivers whatever n the seal
commit holds; the grid measures n ∈ {38, 55, 65, 70}. If Look 1 lands at n = 41
the registration does not say which cells must pass, and §8.4's no-interpolation
discipline has no counterpart in §9.

**Remedy** (supervisor-applicable, no re-measurement needed today):

1. Register the trial count: **any §9.1 size cell at α ≤ .01 is measured at
   ≥ 20,000 trials**; α ≥ .02 cells at ≥ 4,000. State the reason — that
   [0.6α, 1.4α] is a 1.8-SE window at α = .005 and 4,000 trials, and a 4.0-SE
   window at 20,000.
2. Or, better and equivalent: state the band as an **exact binomial acceptance
   region** at the registered trial count, so the false-failure rate is a
   declared number rather than a consequence of an unregistered one.
3. Register the cell set: the tripwire is evaluated at **the grid n nearest the
   look's frozen n**, at that look's two α, at both textures — the same
   bracketing discipline §8.4 rules 2–3 already use for power.

---

## J6 — MAJOR. The n = 70 threshold is set on the primary texture by a precedent written for power *reports*, in the one branch where the threshold licenses a *negative claim*

**The claim.** `REVISION4_NOTES.md` choice 2 flags the texture choice as the
live one, and it is right to. §7.2 registers:

> "**Which texture the threshold must hold on, registered: the primary.** Under
> the pessimistic arm the crossing is n = 80 at every α measured, so a threshold
> required to hold on *both* admissible arms would be 80. The threshold is set
> on the primary texture, consistent with §7.2's opening rule that the primary
> texture carries the registered power claim and the pessimistic arm is a
> reported bracket rather than a bound (§11.3)."

The precedent is real but it is about a different kind of object. "The primary
texture carries the registered power claim" governs **what number is reported**
in §8.4's sentence, where the pessimistic arm travels alongside as a bracket and
the reader sees both. T2-2's threshold is not a report; it is **the gate that
decides whether a negative finding may be stated at all**. §8.2's own
justification for having the gate is that "below the measured crossing it should
not be a finding at all". On the pessimistic arm, n = 70 is not above the
crossing — it is .7746 ± .0030, verified, a full 8 SE below 0.80 — so at n = 70
a T2-4 negative would be stated under one admissible texture at 81% power and
under the other at 77%.

Everywhere else in this document, where a choice governs whether a *claim* may
be made rather than what number accompanies it, the registration takes the
conservative branch: T2-2 is unconditional below threshold "because the
alternative is a judgement call at the moment of maximum temptation"; the
straddle rule converts Fail to Inconclusive and never the reverse; branch 4 is
one-sided on the upper bound. Setting the negative-claim gate at the *less*
conservative of two admissible textures is the one place the document breaks
that pattern, and it breaks it in favour of statability.

I record the two things that mitigate it, because they are substantial. The
mandatory disclosure of §8.4 rule 5 is designed to carry the pessimistic figure
into every report (though as J4 shows it currently does not). And §7.2 is right
that the choice is close to moot: n = 80 and n = 70 are both far above
`docs/DATA_HUNT.md` §6's ~42–52 ceiling and above the trigger, so this changes
the statability of T2-4 and not its practical reachability (§13.18 books that
honestly).

**Remedy.** Either:

1. **Set `T2_NEGATIVE_MIN_N = 80`**, the smallest n at which the crossing is
   reached on **both** admissible arms (verified: pessimistic .8220 ± .0027 at
   n = 80, both locators, `tier2_080_crossing`), and record that the negative
   branch is thereby unreachable on any realistic path — which §13.18 already
   says it is at 70; or
2. **Keep 70 and argue it properly**: state in §7.2 that the primary-texture
   precedent governs *reported power* and that its extension to a *claim gate*
   is a distinct decision, made deliberately, with the pessimistic figure at
   the threshold n disclosed in every report (J4's fix), and with the
   consequence — a T2-4 stated at 70 rests on 77% power under the pessimistic
   arm — written into §8.2's T2-4 bullet rather than left in §7.2.

Either is admissible. What is not admissible is the current form, in which a
precedent about reporting is cited as though it settled a question about
claiming.

---

## J7 — MINOR. §5.4's registered constant is now literally false, and a note is a weaker instrument than an edit

`REVISION4_NOTES.md` conflict 1 calls this "the sharpest collision in the
amendment" and asks the referee to look at it first. Having looked, I think it
is the least dangerous of the four, and the notes overstate it — but it should
still be fixed.

§5.4 reads "`α = 0.05` one-sided, at Tier 1 and Tier 2, in the primary cell and
in every grid cell", and revision 4 adds a note declaring that .05 is now the
family-wise per-tier level. The literal sentence is false: no run tests at .05,
and no grid cell tests at anything (the grid criterion is positivity). The
drafter declined to edit it because §5 is protected by the workorder's scope
bounds.

Mechanically this is harmless. §14 replaces the single `ALPHA = 0.05` with four
pinned constants; §8's look-indexing rule 1 substitutes the operative α at every
comparison; §7.4.3 is unambiguous; and the script reads the constants, not the
prose. I could construct no path by which a reader or an implementer takes .05
as an operative threshold.

But the workorder's scope bound is "NO change to: statistic T\*, null, texture
arms, gate, eAUC 0.75 floor, asymmetric branch philosophy, Appendix B refusals"
— correcting the *description* of a constant whose value is unchanged is not
a change to the statistic, and the drafter's reading of the bound was too
strict. A registration should not carry a false sentence with a true footnote
when the sentence can be made true.

**Remedy** (supervisor-applicable, one line): amend §5.4's first line to
"**`α = 0.05` one-sided, per tier, family-wise across the two looks** (§7.4.3);
each run compares against that look's registered share. The 324 grid cells
spend no α: their criterion is positivity, not significance (§8.1)." Keep the
existing note as the conflict record.

---

## J8 — MINOR. The 94.4% → 94.3% change puts the verbatim template in breach of §8.4 rule 8 (G13)

`REVISION4_NOTES.md` §5 item 3 discloses the change and its reason: the
sequential grid measures the same gate pick rate at 20,000 trials and reads
.9426 against the stack's .9443 at 4,000. Both figures verify (artifact
`gate_picked_betweenness` = 0.9426 at n = 50, primary; the stack's .9443 is a
round-3 verified figure). Preferring the higher-precision measurement is
correct, and rounding it to 94.3% is correct.

The defect is that §8.4 **rule 8** — "Where two artifacts measure a quoted cell,
both are quoted (G13)" — is a filling rule that binds the template, and template
L2 quotes only 94.3%. Rule 7's provenance paragraph says "**Both are quoted
where the n = 50 rate is quoted**, per rule 8 and G13", which is a promise the
verbatim sentence does not keep. G13 was a MAJOR finding about exactly this
pattern: quoting one of two measurements without saying the other exists.

Nothing gates on the pick rate, so the consequence is presentational. But the
mandatory sentence is the one artefact of this design that every reader sees,
and it is where G23 deliberately relocated this disclosure.

**Remedy** (supervisor-applicable): in template L2, "…picks one mechanism on
**94.3%** of trials at n = 50 (0.9426 on the sequential grid at 20,000 trials;
0.9443 on the stack at 4,000)…", or state explicitly in rule 8 that the
template quotes the preferred measurement and the second travels in the report's
methods paragraph.

**On the other verbatim change — adding Tier-1 power to both templates
(`REVISION4_NOTES.md` choice 4) — I would keep it.** See J14.

---

## J9 — MINOR. The seed-collision harmlessness argument has one false leg

§14's second collision disclosure argues that 20260911 and 20260912 are harmless
because "the colliding scripts are different generators running different
procedures **on different DGPs**". Two of the three legs are right. The third is
not, for the 3(d) pair.

`prereq_3d_v2_ruler_primary.py` (seed 20260912) reads the **primary** texture
(frac 0.40, geom_p 0.55) from `data/texture_quantile_retune.json` and generates
records with `texture_k_check.event_counts_p` — the same texture and the same
generator as `seq_power_grid.py`'s `primary|phys|n40` cell, which is also seeded
20260912. That is not a different DGP; it is the same DGP at a different k on
the k-grid and at different n.

The conclusion still holds, and for reasons the disclosure states elsewhere:
the two never share an n (3(d) runs n ∈ {35, 50, 65}; the colliding grid cell is
n = 40), the grid cells were produced by `seq_power_grid.py` and not by either
prereq script, each artifact records its own per-cell seed, and — decisively —
**no number in the document is a comparison between a colliding pair**. That
last clause is the whole argument and it is sufficient on its own.

**Remedy** (supervisor-applicable): strike "on different DGPs" from the
harmlessness sentence and let the true reasons carry it — different n, no
cross-comparison, per-cell seeds recorded, cells independently recomputable. A
disclosure that argues independence must not itself contain an inaccuracy about
what the colliding scripts do.

---

## J10 — MINOR. §7.4.2 and §7.3 disagree on whether Look 2 at the date is mandatory or optional, and post-Look-1 that discretion is unblinded

§7.4.2 registers the schedule as mechanical:

> "**Look 2** runs at the §7.1 conjunctive trigger … **or** at §7.3's date of
> **2027-06-30** or the exhaustion of the frozen hunt list, **whichever comes
> first**"

§7.3, retargeted but otherwise unamended, registers the same events as an
option:

> "Lewis **may** — exactly once — seal and run at the count then held."

Under §7.4.2 the date fires Look 2; under §7.3 it opens a door Lewis may decline
to walk through, in which case Look 2 presumably waits for the trigger — which
§13.18 and `docs/DATA_HUNT.md` §6 both say may never fire. The two readings give
different Look-2 `n`, and the choice between them is made after Look 1, by a
party who has seen the effect. This is the textual half of J1's second limb.
Under the one-shot design the same ambiguity existed and was benign (H11/G32
audited it for a blind decision-maker); the amendment makes the decision-maker
unblinded.

**Remedy** (supervisor-applicable): make §7.4.2 govern and say so — Look 2
**runs** at the first of the three events, with no discretion — and amend
§7.3's "may" to match, or state explicitly that declining the date means Look 2
does not happen and Tier α₂ is forfeited, which is at least a rule.

---

## J11 — MINOR. §11.4's per-look texture check can invalidate the texture that located the n = 70 threshold, and nothing reconciles the two

Revision 4 makes §11.4's admissibility check run **once per look**, against that
look's frozen corpus, with the rule that "a failure at either look blocks that
look's run until the texture is re-tuned under clause 3", after which the
"affected R1 power cells" are re-measured.

But §8.2 fixes `T2_NEGATIVE_MIN_N = 70` for all time — "The threshold is fixed
at 70 by this document and does not move if a later measurement moves the
crossing, unless this registration is amended before sealing" — and 70 was
located **on the primary texture** (§7.2, `tier2_080_crossing`
`primary|0.045`). If the Look-2 record falls outside the primary texture's
admissibility band, the texture is re-tuned at the observed n and the power
cells move, but the threshold that those cells justified does not. A T2-4
negative could then be stated at n ≥ 70 on the authority of a crossing measured
under a DGP the record has just been shown not to match.

This is inherited from revision 3 (the same structure held with 65), but
revision 4 is what made the check per-look and what re-derived the threshold,
so it is in scope. It is MINOR because T2-4 is unreachable on any realistic
path (§13.18) and because a texture failure at Look 1 — where drift from the
n = 35 anchor is small, as §11.4's amendment note observes — is unlikely.

**Remedy**: add one clause to §11.4 clause 3 — if the primary texture is
re-tuned at either look, the re-tune artifact must **re-locate the Tier-2 80%
crossing at α₂ = .045 under the re-tuned texture**, and if the re-located
crossing exceeds the registered threshold, **T2-4 is unavailable at that look**
and every Tier-2 non-rejection routes to T2-2's INCONCLUSIVE. That is the
conservative direction and it costs nothing that is reachable.

---

## J12 — MINOR. The asymmetric termination cases are unregistered

The amendment allows the two tiers to terminate at different looks, and three
combinations are unaddressed.

1. **Tier 1 fires at Look 1, Tier 2 CONTINUEs.** At Look 2 only Tier 2 is
   evaluated (§14: "refuse to run unless the Look-1 result file exists and
   records CONTINUE at the tier being evaluated"). But T2-3 and T2-4 gate on
   `CI_tier1`, and `m*` is the Tier-1 gate, so Tier-1 quantities must still be
   computed on the Look-2 corpus — including a Tier-1 p-value that falls out as
   a by-product and that must **not** be compared to α₂, because Tier 1's α is
   spent. The registration does not say this.
2. **Tier 2 fires at Look 1, Tier 1 CONTINUEs.** §8.3's T2-1 sentence — the
   full physics-specific claim — opens the abstract while Tier 1 has concluded
   nothing, and Tier 1 then runs at Look 2 and can return **Fail** on branch 1
   or branch 4. The registration does not say how a published Look-1
   physics-specific positive stands beside a later Tier-1 Fail, or whether the
   Look-2 report must restate it. This is improbable (Tier 2 is read at the
   mechanism Tier 1 selects, so a Tier-2 fire at .005 with `p_1 ≥ .02` is rare)
   but it is not impossible, and the combination is new to the amendment.
3. **Both CONTINUE, Look 2 never happens** (trigger never fires, date declined
   under J10). The record is spent, α₂ is unspent, and there is no registered
   terminal report.

**Remedy** (supervisor-applicable, three sentences in §12.1): register that
(a) a terminated tier's statistics are still computed at the later look because
they are inputs to the surviving tier, and are reported descriptively with an
explicit statement that no α is spent on them and no verdict attaches;
(b) a Look-1 confirmatory positive is not revisited by a later look at the other
tier, and the Look-2 report restates it verbatim beside its own result; and
(c) if Look 2 never runs, the Look-1 report is the registration's terminal
output and the unspent α lapses.

---

## J13 — MINOR. §7.4.5's Look-1 table understates the freeze's reach

"**Look 1, at α₁** — the two n the Look-1 freeze can plausibly deliver" tables
n = 38 and n = 40 only, while §8.4 filling rule 1 gives the Look-1 sentence the
whole eight-point grid at α₁ and the artifact carries every cell. The caption is
a forecast, not a measurement, and it is the same forecast the manifest is less
sure of ("Corpus may not grow much past ~40–44"). A reader checking whether the
freeze moment matters is shown two adjacent cells three points apart and not the
range J2 computes.

**Remedy**: table the α₁ column at all eight n for both textures — the cells
exist and cost nothing to print — or re-caption honestly as "the two n the
current board and the drafter's expectation suggest; filling rule 1 permits any
grid n".

---

## J14 — NOTE. Adding Tier-1 power to both templates is right; keep it

`REVISION4_NOTES.md` choice 4 offers this for reversion. Do not revert it.
Revision 3's sentence reported Tier 2 only because the one-shot design's binding
constraint was Tier 2. Under the amendment Look 1 exists **for** Tier 1 —
§7.4.3's whole justification for the .02/.03 split is a Tier-1 argument, and
§7.4's own text says "Look 1 is a Tier-1 look" — so a mandatory power sentence
that omitted Tier-1 power would omit the number the early look is about. The
addition is supported by discharged prerequisite 3(a), the cells are on the same
grid at the same trials, and both templates quote both textures at both tiers.
This is the amendment improving the registration rather than accommodating it.

## J15 — NOTE. The 65 → 70 move is licensed, and licensed for the right reason

Revision 3's clause — "it is fixed at 65 by this document; it does not move if a
later measurement moves the crossing, **unless this registration is amended
before sealing**" — is satisfied on its own terms: revision 4 is an amendment,
the document is a DRAFT, the status line has not flipped, and no
site-vs-predictor statistic exists. I checked for the failure mode the clause
exists to prevent — a threshold moved *toward* statability after seeing
something — and it is absent in both directions. The move is **against** the
package's interest: it widens the window in which no Tier-2 negative can be
stated from [55, 64] to [55, 69], which §8.2 and §13.18 both book explicitly as
a cost. And it is over-determined: the 20,000-trial re-measurement puts n = 65
at .7991 ± .0028 even at α = .05, so the threshold would have moved to 70
without any amendment. §8.2 says exactly that, and it is true.

The pessimistic-arm question is a separate matter and is J6.

## J16 — NOTE. Blindness of the new code paths, verified independently

I read all four new measurement scripts. None opens `data/sites.json`. All four
call `load_predictors()` and place synthetic events on the real predictor
vectors, which is the construction every certified power artifact in this
project uses and which round 2 verified for the rescue package (G27). The real
record enters only as the r15 anchor row, read from `data/event_ledger.json`
through `texture_k_check.load_anchor()` — a count vector, joined to no
predictor. `seq_size_grid.py` imports `ALPHAS`, `B_SEQ`, `TRIALS`, `TEXTURES`,
`build_world` and `run_cell` from `seq_power_grid.py`, so the size cells and the
power cells are the same procedure by construction, as §4 claims. The artifacts
pin `sha256_prediction_vectors` and `sha256_segments` and both match §4 rows 3
and 1.

The H7 reproduction-horizon extension to four scripts is correct and correctly
reasoned: all four import `texture_k_check.event_counts_p`, importing it
executes the anchor assertion, and all four will refuse once the r15 row moves.
That refusal is the G7 tripwire working.

## J17 — NOTE. Every quoted cell reproduces from raw fire counts

Recomputed independently of both the artifacts' own rate fields and
`docs/SEQ_MEASUREMENTS.md`: all 32 §7.4.5 power cells (both tiers, both
textures, eight n); all 27 §9.1 size cells including the four dashes, which are
genuinely unmeasured (n, α) pairs and not suppressed failures; all 17 §9.2
specificity cells at both textures plus the five realized geo-eAUC values
(0.7631 / 0.7625 / 0.7619 / 0.7613 / 0.7605) and the Tier-1 geometry contrast
(.2287 / .3248 / .3695 at α = .02; .3884 / .4976 / .5548 at α = .05; .5788 and
.6286 at n = 70/80); the eight-point gate pick-rate series
(.9180 / .9252 / .9426 / .9521 / .9564 / .9637 / .9696 / .9772) and both
pessimistic values (.9434, .9553); `prereq_3a` and `prereq_3b` including the
+5.6 / +5.6 / +6.8 / +1.0 gain row; §13.15's 0.7030 / 0.7192 / 0.7505 / 0.7278
and the 0.644 pick rate; §6.3's 0.7277 with 0.7289 / 0.7276 / 0.7266 and the
0.0777 margin. The size artifact's `verdict` block is `true` on all four flags
with both breach lists empty across 140 null-DGP tier-cells and 70 geometry-DGP
Tier-2 cells, which is what §9.1 and §9.2 claim. **No discrepancy of any size.**

## J18 — NOTE. Reusing run seed 20260811 at both looks is harmless, and mildly worse than two declared seeds

`REVISION4_NOTES.md` choice 5. The run seed governs the `(u, r)` permutation
draws, which are generated independently of the data, so each look's p-value is
exact at its own α whatever the seed. Reusing it means the two looks draw the
**identical** lag/reflection sequence per stratum (stratum sizes are fixed by
the 499-segment frozen geometry), so their Monte Carlo error is perfectly
shared. For Bonferroni that is neutral: the bound is dependence-free.

Two small observations, neither a defect. It maximises the correlation between
`p_1` and `p_2` in the case where the Look-2 corpus barely exceeds Look 1's,
which slightly reduces what the second look adds beyond the larger α — worth a
sentence in §13.20, which already limits what may be claimed about the family.
And the drafter's stated reason for reuse (reproducibility from one pinned
constant) is fully served by pinning two constants, which §14 already does four
times over for α. If a supervisor wants two declared seeds, `RNG_SEED_V3_LOOK1 =
20260811` and a fresh unused value for Look 2, that is a strict improvement at
zero cost; if not, the reuse should be disclosed as a deliberate choice that
shares Monte Carlo error across the looks, rather than only as a convenience.

---

## Verdict: REVISE AND RESUBMIT

Not because the amendment is unsound. The group-sequential construction is the
right instrument for what Lewis asked for, Bonferroni is the right choice given
that the joint distribution on nested corpora is uncharacterised, the split is
justified on measured cells rather than asserted, the CONTINUE verdicts are
correctly built as uninformative, §13.20 refuses the family-power number it
cannot support, and Appendix B item 3 records the refusal a post-seal author
will reach for. The measurement campaign underneath it is the best-evidenced
work in this repository.

**It cannot seal because of J1.** A two-look design creates an interval in which
the analyst is unblinded and the corpus is still being assembled, and this
registration governs that interval with nothing. Every guarantee the document
gives about steered acquisition — §3.3's disclosure, §7.1's stopping-rule
argument, G2's freeze — has "the steerer cannot see the outcome" as its premise,
and revision 4 falsifies that premise for the second half of the design without
noticing. The workorder manifest shows the Look-1 result already earmarked as an
acquisition instrument, governed by a rule that exists only in a manifest. J1
requires registered text, so it needs a drafter pass and a targeted re-check;
it does not need a fourth full round.

**J2–J6 I designate supervisor-applicable.** J2 is a restatement of an argument
plus a self-contradiction fix; J3 is an append-only ledger and a fourth hook
check; J4 is one clause inside a template; J5 is a trial count and a cell rule;
J6 is a threshold choice that needs either 80 or a paragraph. J7–J13 are minor
and likewise supervisor-applicable. None of them requires new measurement — the
grid already carries every cell any of these remedies would quote.

Resubmission scope, if it is useful: **J1's registered text and J6's decision**
are the two that need Lewis. Everything else is editing.

---

## Praise, where it is earned

Three things in this revision are better than the standard the previous rounds
set, and I record them because a hostile audit that finds only faults is not
reporting accurately.

**The drafter's confession document did its job, and it did it against the
drafter's interest.** `REVISION4_NOTES.md` names four collisions with certified
text and six choices as the drafter's own, and points at the load-bearing
argument with the instruction to attack it. Three of my six most serious
findings (J5, J6, J8) start from something that document volunteered, and J2
starts from the argument it flagged. A drafter who wanted an easy round would
have written none of it. The single transcription error in 109 cells was caught
by the drafter's own programmatic check and disclosed — which is the G3 lesson
learned rather than recited.

**The re-measurement of the n = 65 crossing was reported against the package.**
Revision 3 had a threshold resting on a single 4,000-trial cell at .809 ± .0062
and a claim of 1.5 SE of margin. The sequential grid measured the same cell at
20,000 trials, got .7991, pooled honestly to .8007 — *on* the bar — struck the
margin sentence, and moved the threshold five events further out, widening the
window in which the design's own negative verdict is unreachable and booking
that as a cost in three places. Nothing forced this. The measuring agent found
it, flagged it as "the finding that needs a decision, not just a table",
recommended the extension that would settle it, and the supervisor approved
n = 70/80 rather than letting the amendment inherit a threshold its own α
invalidated.

**The wave-2 seed pinning.** Wave 1's seeds came from loop position, so
extending `N_GRID` would have silently renumbered and changed every published
cell. `build_seed_map()` was rewritten to assign per (texture, n) from separate
bases, which made the extension additive — and turned the regeneration into a
free bit-identity reproduction test of the committed artifact, which passed on
every fire *count*, not merely every rate. That is the kind of thing that is
invisible when it works and catastrophic when it does not, and someone thought
about it before it mattered.

---

# Resubmission check — 2026-08-13, against commit `28a4682`

The original findings above are unedited. This section is the bounded re-check
of the fixes, conducted the same way round 2's was: I re-derived each
disposition against the document's actual text rather than reading the
disposition table and agreeing with it, and I recomputed every number the fixes
quote from the raw fire counts in `data/seq_power_grid.json` and
`data/seq_size_grid.json` — not from those artifacts' own rate fields and not
from `docs/SEQ_MEASUREMENTS.md`.

**Headline.** Seventeen of the eighteen findings are closed, several of them
better than I asked. J1's acquisition channel is genuinely shut at the point
that mattered — the *decision set* is now a pre-unblinding object, and the
verdict-word-only disclosure rule cuts the carrot the manifest had scheduled.
**But the clause that shuts it is drafted too wide, and as written it does not
say what it means.** In three of the four places where the rule is made
operative — including §8.1's branch-0 guard, which a script will implement —
the Look-2 confirmatory `c` is restricted to events from targets carried by
§4 rows 11 and 13, and most of the corpus that already exists comes from
neither. Taken literally the rule *shrinks* the Look-2 confirmatory corpus
below Look 1's. That is J19, MAJOR, and it must be fixed before the seal
because the addendum freezes at the seal and the text goes BINDING with it.

**Arithmetic.** All 32 §7.4.5 power cells (both tiers, both textures, all
eight n, both looks) reproduce exactly from fire counts, rate and standard
error, including the six cells the J13 widening added to the Look-1 table. All
ten §9.1 primary null-DGP tier-rows reproduce, **including the five values the
fixer filled into the n = 70 dashes** (Tier 1 .0049 / .0192 / .0285; Tier 2
.0208 / .0309), and all five sit inside [0.6α, 1.4α]. All 140 null-DGP
tier-cells are in band at all seven α with an empty breach list, and all 20
size-grid cells are measured at 20,000 trials, which is what §9.1's new trial-
count clause claims of them. The eight-point gate series and both pessimistic
values reproduce. **I found no transcription error in the round-4 fixes.**

**A correction to my own round-4 text.** J17 said §9.1's n = 70 row carried
"four dashes". It carried **five** (three at Tier 1, two at Tier 2). The
fixer's "five values are filled in" is right and my count was wrong. The
substantive half of J17 stands: no dashed cell hid a breach.

---

## Per-finding status

| # | status | note |
|---|---|---|
| **J1** | **INCOMPLETE** — closed in substance, defective in drafting | Remedies 1 + 3 are registered in the document, verbatim and unreachable by editing a manifest, and the §7.4.4 condition, §7.3 clause 3 amendment and §12.1 disclosure all land. But the rule's operative form is wrong (**J19**) and one residual channel survives it (**J20**). See the re-attack below. |
| J2 | CONFIRMED-CLOSED | §3.3's argument is restated tier by tier exactly as the finding required, re-grounded on the chooser's blindness, and the discretionary range [.6638, .9426] / [.2221, .5429] is printed in §3.3 *and* §7.4.5. §8.3 line 2531 now reads "At Look 1 there is no Fail **on branch 4**". Remedy 4's non-adoption is recorded as a ruling with its ground, which is the right way to decline an optional remedy. |
| J3 | CONFIRMED-CLOSED | All four remedies, and one improvement I did not ask for: §12.1 clause 1 states that *writing the row is the act that spends the α*, which is the correct conceptual place to put it. The hook's fourth check is described in the clause and sequenced at prerequisite 8 as the supervisor's edit, and Appendix B item 3 now carries the cross-reference. `data/alpha_ledger.json`'s exclusion from the verify-set is reasoned in §4 rather than left as an omission. |
| J4 | CONFIRMED-CLOSED | Reconciled with J6 correctly. Template L2 now carries both arms at n = 80 (.8534 ± .0025 / .8220 ± .0027, lower bounds .8484 / .8167) **and** both arms at n = 70 (.8124 ± .0028 / .7746 ± .0030, lower bound .8069) inside the mandatory sentence, so the disclosure no longer depends on the observed n landing on the threshold — which was the defect. All six figures verify from fire counts. Rule 5 is re-checked against both templates and L1's exemption is reasoned (no threshold is mentioned in a Look-1 report). |
| J5 | CONFIRMED-CLOSED, **and the fixer's own addition is accurate** | Trial counts and cell set registered as asked; remedy 2 declined with the reason recorded, which is a legitimate disposition. The SE arithmetic in the clause checks: at α = .005, SE = .00112 at 4,000 trials (1.79-SE window, 7.3% per-cell false failure) and .00050 at 20,000 (4.01 SE, ~6 in 100,000). **The unflagged correction is correct**: revision 4's "the dashes are cells the grid did not measure" was false — `data/seq_size_grid.json` carries a fire count for every cell at all seven α — and the five filled values match the artifact. Finding a false sentence about your own artifact while applying an unrelated remedy, and striking it rather than quietly filling the cells, is the behaviour this process is for. |
| J6 | CONFIRMED-CLOSED | `T2_NEGATIVE_MIN_N = 80` propagates completely (below). §7.2's crossing table verifies on both locators: primary 70/70, pessimistic 80/80 at α₂ = .045. The 70-threshold reasoning is retained as the primary-texture crossing record, which is the right place for it, and §8.2 states the consequence — that a T2-4 at 70 would have rested on 77% power under one admissible arm — inside the branch rather than in §7.2. |
| J7 | CONFIRMED-CLOSED | §5.4's first line is now true, the constant's value is unmoved, the old note is kept as the conflict record, and the too-strict scope reading is recorded rather than defended. |
| J8 | CONFIRMED-CLOSED — **and the divergence is an improvement on my remedy** | See the ruling below. |
| J9 | CONFIRMED-CLOSED | "on different DGPs" struck; the true reasons carry the disclosure. The colliding pair verifies: `prereq_3d` runs n ∈ {35, 50, 65} and the 20260912 grid cell is `primary|phys|n40`, so no n is shared. |
| J10 | CONFIRMED-CLOSED | §7.4.2 governs and says so; §7.3's "may" is now "runs", with the reason for removing rather than disclosing the discretion stated (the decision-maker is unblinded post-Look-1). §12.1(c) catches the case where Look 2 nevertheless does not happen. |
| J11 | CONFIRMED-CLOSED | §11.4 clause 3 gains the re-location requirement, the "exceeds 80 → T2-4 unavailable at that look" rule, and the explicit statement that the clause can only remove reachability. |
| J12 | CONFIRMED-CLOSED | All three cases registered in §12.1, with (a) naming the specific trap — the Look-2 Tier-1 p-value must not be compared to α₂ — that made the case worth registering. |
| J13 | CONFIRMED-CLOSED, with one stale sentence | The α₁ table is widened to all 32 cells and every one reproduces. The caption's live-board claim is now out of date — see **J21**. |
| J14 | CONFIRMED-CLOSED | Kept, untouched. |
| J15 | CONFIRMED-CLOSED | The direction test is applied to the 70 → 80 move as well, in §8.2 and §7.2, and it holds: the move is again against the package's interest. |
| J16 | CONFIRMED-CLOSED | No new code path was added by the fixes; nothing to re-verify. |
| J17 | CONFIRMED-CLOSED | Every number the fixes wrote was verified here from fire counts. My own dash count is corrected above. |
| J18 | CONFIRMED-CLOSED | §13.20 now records the reuse as a deliberate choice with its consequence, which is what the finding's closing sentence asked for. |

---

## Re-attack on J1: what the fix closes, and what it does not

I tried to find a path by which post-Look-1 information can shape the Look-2
confirmatory corpus. The fix closes the main one and one I had not named; two
remain.

**Closed, and closed well.** The channel J1 was written about was *target
selection*: an unblinded analyst chasing dates at localities that sit high on
the winning vector. Remedy 1 removes the decision set from the unblinded
interval entirely, and — this is the part that makes it robust rather than
merely stated — membership is fixed by **two hash-pinned artifacts frozen in
the seal commit**, so at Look 2 nobody adjudicates whether a target was
"identified before Look 1". The judgement was made while blind and is
recorded. This also closes the mirror-image channel I did not raise in round 4:
an unblinded analyst cannot *deflate* by declaring an inconvenient target
post-Look-1 either, because the artifacts, not a Look-2 judgement, decide.
§4 row 13's "not a blank cheque" paragraph, naming the addendum's known
contents while blind, is the right instinct — it makes the seal-time write
auditable against something.

The verdict-word-only rule is the other real bite. J1's evidence was the
manifest's scheduled use of the Look-1 result as a follow-up carrot; §3.3 now
registers that the effect rulers, `m*`, per-mechanism p-values, grid summary,
LOSO signs and localities table **may not travel with an acquisition request**.
That is the specific plan, named and forbidden in the registration.

I confirm §7.4.4 now states the condition the bound actually depends on, and
claims it "on their authority and on nothing else" — which is the right
epistemic posture, since it makes the Bonferroni claim fail loudly if the
clauses are ever weakened.

**I also confirm the corpus movement is consistent with the new rules.**
Commit `a3c7bcb` ingested Qala'at al-Bahrain, Barbar and Failaka F6 from
Højlund & Andersen 1994, moving the r30 board from 38/34 to **41/36** (verified
against `data/event_ledger.json`: r30 = 41 events, 24 occupied segments,
weight 36, K = 17). Højlund & Andersen 1994 is frozen-list target **C2**, the
ingestion is pre-seal and pre-Look-1, and the entire post-Look-1 regime is
therefore inapplicable to it: acquisition before the Look-1 run is blind and
free, which is the premise the whole design rests on. §4 row 13's paragraph
anticipates these very sites by name. No inconsistency.

### The residual paths

**Residual 1 — the drafting is wider than the intent, and inverts it. This is
J19 and it is the reason this check is not a clean pass.** See below.

**Residual 2 — which of the pre-approved events land *inside* the frozen `c`
is still chosen by an unblinded party. This is J20.** Remedy 1 froze the
target set. It did not freeze the realized subset. Post-Look-1 the analyst
still controls (i) which obtained-but-unextracted material gets mined first,
and (ii) when a source's dates are committed — and the Look-2 corpus freezes
at the *first ledger run* crossing the trigger, or at whatever is committed by
2027-06-30. Deferring one source's commit past that moment excludes its events
from `c`; committing it first includes them. The analyst holds the Look-1
localities table and the ledger is a public coordinate lookup, so the
information needed to exploit this exists. Nothing registered requires prompt
ingestion of received material; §3.3 clause 2 says only that ingestion
"continues freely", and the no-site-preferences clause governs *contacts* and
*pursuit order*, not extraction order or commit timing.

I rate this MINOR rather than MAJOR because the exploitable increment is small
and the likely route narrows it further: the §7.1 trigger needs 55 raw and 50
weight against a board of 41 and a published ceiling of ~42–52, so the
operative Look-2 event is probably the fixed calendar date, where the only
lever is withholding a commit across a date that is pinned in this document.
But it is the last live remnant of J1's channel and it costs one sentence to
close, so it should be closed in the same pass as J19.

**What I could not construct.** No path through seed reuse, threshold reuse,
the nesting itself, the exhaustion definition, or the addendum's seal-time
authorship. The §7.4.2 schedule is now mechanical at all three events, which
closes J1's second limb (the *when* of Look 2) as J10 required.

---

## New findings

### J19 — MAJOR. The Look-2 evidence-base rule, as drafted, excludes most of the corpus that already exists, and the wrong half of it is what the run's guard implements

**The claim.** §3.3's ruled block states the rule in two sentences. The first
is right:

> "The count vector `c` at Look 2 may contain **only events from targets
> identified before the Look-1 run**."

The second is not:

> "The set of such targets is exactly: the frozen hunt list
> `data/hunt_list_at_seal.json` (§4 row 11, §7.3 clause 1, 22 targets)
> **plus** a dated, committed, hash-pinned pre-Look-1 addendum,
> `data/hunt_list_addendum_prelook1.json` (§4 row 13)…"

Those two sentences describe different sets. "Targets identified before the
Look-1 run" includes every site already in the corpus. Rows 11 and 13 do not:
row 11 is the *hunt* list frozen on 2026-08-13 — the things still being chased
at that date, of which only three were obtained-and-ingested — and §4 row 13
defines the addendum as targets identified **after the 2026-08-13 hunt-list
freeze** and before Look 1. **Everything identified and ingested before
2026-08-13 that was not still on the hunt list falls through the gap.**

That gap is most of the record. I checked the frozen list's 22 targets
directly: Kanmer and Bhagatrav — the Tier-2 first wave, 30 dates, ingested at `af88d8c`
— appear nowhere in it, by name or by carrier.
Neither does Khirsara, which is the single most `n`-relevant coordinate in the
corpus (H8). The list names Dholavira, Kalba, Ras al-Hadd and Failaka; it does
not name the rest of a 41-event corpus assembled over months.

**Why it is not merely infelicitous.** The wrong sentence, not the right one,
is what the document makes operative, in three of four places:

- **§8.1 branch 0** (the run's guard, which a script implements): "At Look 2
  the guard also checks §4 row 13, the pre-Look-1 target addendum, since that
  row and row 11 **determine which events may enter `c`**".
- **§14, governing Look 2**: "`c` at Look 2 **admits only events from targets
  carried by §4 row 11 or row 13**. … The §7.1 trigger's two arms are
  evaluated on the **confirmatory** count vector."
- **§7.4.4**: "`c` at Look 2 admits only events from targets carried by
  `data/hunt_list_at_seal.json` or by the pre-Look-1 addendum…".

Only §3.3 carries the correct sentence, and it carries the incorrect one
immediately after it as a definition.

**The consequence, taken literally.** At Look 2 the confirmatory `c` would
contain only events traceable to the 22 frozen targets and the addendum —
fewer than the 41 events Look 1 will freeze on. Look 2's corpus would be
*smaller* than Look 1's. That breaks the nesting §7.4.4 and §13.20 both rest
their reasoning on, makes §7.1's trigger (now evaluated on the confirmatory
vector) harder to satisfy than it was before the amendment, changes `n` for
§8.2's threshold comparison, §8.4's grid lookup and the bootstrap's `K`, and
would put the registered procedure on a corpus no power cell in this document
describes. It is not a reading anyone intends — §3.3 itself says the point is
that "the Look-2 **increment** is a function of a pre-unblinding decision set",
and §12.1's disclosure clause is scoped to "every ingestion committed between
the Look-1 run and the Look-2 freeze". The intent is unambiguous and is about
the increment. The drafting is about the whole vector.

**Why this must be fixed before the seal rather than at Look 2.** Both frozen
artifacts and this text go BINDING at the seal commit. After that, "the
addendum should have listed Kanmer" is not a repair available to anyone.

**Remedy** (supervisor-applicable, no ruling and no measurement; one clause,
propagated to the four sites). State the rule on the increment, which is what
it is about:

> The Look-2 confirmatory count vector `c` consists of **(i)** every event in
> the Look-1 frozen corpus (§4 row 6 as pinned at the Look-1 freeze),
> **plus** **(ii)** events ingested after the Look-1 run from targets carried
> by `data/hunt_list_at_seal.json` or `data/hunt_list_addendum_prelook1.json`.
> An event ingested after the Look-1 run from a target on neither artifact is
> excluded from `c`, reported separately as exploratory, and enters neither
> `n`, nor the §7.1 trigger's evaluation, nor §8.2's threshold comparison, nor
> §8.4's grid lookup.

Then replace the "admits only events from targets carried by row 11 or row 13"
formulation at §7.4.4, §8.1 branch 0 and §14 with a citation to that clause.
This makes `c` monotone across the looks by construction, which is the property
§7.4.4's nesting argument needs, and it leaves remedy 1's actual work — the
pre-unblinding decision set governing the increment — exactly as ruled.

### J20 — MINOR. The frozen target set does not freeze the realized subset: extraction order and commit timing between the looks are unregistered, and they select which pre-approved events land inside `c`

Set out in the re-attack above. The channel is: post-Look-1, the party who has
seen the Look-1 result chooses which obtained material to extract and when to
commit it, and the Look-2 freeze fires on the first crossing ledger run (or on
whatever is committed by 2027-06-30). Withholding a commit across that moment
excludes its events. `data/hunt_list_at_seal.json` does carry a determinate
order (stable ids A1–A4, B1–B5, C1–C9, D1–D4), so the pre-declared-order clause
is enforceable as far as it goes — but it governs *pursuit*, and the operative
post-Look-1 decisions are extraction and commit timing, which nothing governs.
There is no promptness or receipt-recording rule anywhere in the document.

**Remedy** (supervisor-applicable, one clause in §3.3's ruled block): register
that from the Look-1 run to the Look-2 freeze, **every date received or
extracted is ingested in the next ingestion commit and in no case later than a
pinned interval from its receipt** (14 days is ample and is not load-bearing —
what matters is that it is a number); that the **receipt date** of each source
is recorded alongside the target's identification date in the §12.1 disclosure;
and that **no received-and-verified date may be held uncommitted across a
Look-2 freeze event**. That converts a discretionary channel into a documented
one, which is the same instrument remedy 3 already uses.

### J21 — MINOR. Three live-board statements are stale, and one of them now misstates which cells §8.4 will select

The corpus moved to 41/36 at `a3c7bcb`, **before** the fix commit, and three
sentences that describe the live board (rather than the frozen design snapshot)
were left at 38:

- §3.3, amendment block: "At the current board the ledger reads 38 events / 34
  weight at r30 (§2), so the Look-1 `n` is 38 unless the hunt moves it before
  the seal."
- §7.4.5, the J13-widened caption: "**n = 38 and n = 40 remain the expected
  cells** — the current board is 38 (§2)".
- §8.4 rule 3: "the smallest measured cell is n = 38, which is the current
  board".

§2's own table staying at 38 is *correct* and registered — clause 1 pins design
numbers to the snapshot and clause 4 regenerates them at seal. These three are
not design numbers; they are claims about the live board, and they are wrong
today.

One of them is more than cosmetic. §3.3 continues: "Every power figure quoted
for Look 1 in §7.4 and §8.4 is quoted from the **measured** n = 38 and n = 40
cells under §8.4's filling rules." At the board as it now stands that is false:
n = 41 falls between measured cells, so §8.4 rule 2 fires and the report quotes
n = 40 and n = 50 through template 2a. The sentence asserts an outcome the
filling rules do not produce.

**Remedy**: restate as "from whichever measured cells §8.4's filling rules
select at the frozen `n`", refresh the three live-board figures to 41/36 (and
K = 17), and note that prerequisite 10's clause-4 regeneration will refresh
them again at the seal. The J13 bolding of n = 38/40 as "the expected cells"
should follow the board.

---

## On the reconciliations

**J4 with J6 — sound.** The referee's remedy was written against a threshold of
70; the ruling moved it to 80; rewriting the sentence around the n = 80 cells
and demoting the n = 70 pair to the record of why 70 was refused is the correct
composition of the two, not a dilution of either. Both figures I required are
present, and the disclosure now sits in the sentence rather than in a filling
rule the template could not carry — which is a stronger fix than the one I
asked for.

**§7.4.3 reason (iii) — the withdrawal is correct and necessary, and I verified
the fact it turns on.** Reason (iii) argued that α₂ = .045 was the α on which
the negative branch was statable at all, since the primary crossing is n = 70
at .045 and n = 80 at .04. Under a both-arms threshold that distinction
vanishes: I recomputed the crossing from fire counts at both α on both arms —
at α = .045 the pessimistic crossing is n = 80 on both the point-estimate and
lower-95% locators, and at α = .04 both arms give n = 80 — so the symmetric
split would have yielded the identical threshold. Reason (iii) genuinely no
longer separates the splits and had to go. Withdrawing it explicitly, and
telling a reader to treat the split as a two-reason argument, is better conduct
than silently rewriting the paragraph, which is what would have hidden a
weakened justification behind an unchanged conclusion. Reasons (i) and (ii)
stand untouched and are sufficient.

**J8's divergence — I rule that the substance satisfies rule 8, and that the
supervisor's choice is better than my remedy.** My wording quoted 94.3% with
both figures beside it. The instruction restores 94.4% with both figures beside
it. What rule 8 and G13 require is that where two artifacts measure a quoted
cell, **both are quoted** — a disclosure requirement, not a rounding rule — and
template L2 now reads "94.4% of trials at n = 50 (0.9443 on the stack at 4,000
trials and 0.9426 on the sequential grid at 20,000 — both are quoted, per rule
8 and G13)". Rule 7's promise is kept by the sentence itself. Both figures
verify: `gate_picked_betweenness` = 0.9426 at the primary n = 50 grid cell, and
0.9443 is round-3's certified stack figure.

Further: G13's disposition **pinned the preference for the stack**, "because it
is the only end-to-end run of the full registered stack". My remedy quietly
promoted the higher-precision grid measurement to the headline digit, which
cuts against that pinned preference; the instruction does not. It is also the
conservative move on a "verbatim" template, since it restores a digit revision
4 had changed. The attribution to a supervisor's instruction rather than a
Lewis ruling is correctly recorded. **CONFIRMED-CLOSED, with the divergence
endorsed.**

---

## Threshold-80 propagation

Complete. I grepped every numeric threshold statement in the document. The
operative branch conditions (§8.2 T2-2/T2-3/T2-4), the constant (§14, §7.2,
§3.3 clause 7), the unreachable window (§13.18, §8.2: [55, 79]), the template
(§8.4 L2), rule 5's mandatory disclosure, §11.4 clause 3's re-location rule,
§9.1's registered cell set ({38, 55, 65, 70, 80} — n = 80 is measured on both
textures and passes at every α), and the §7.4.3 reason-(iii) withdrawal all
read 80. **No residual statement treats 70 or 65 as the operative negative-
branch threshold.**

The surviving 65s and 70s are all correctly quarantined: the §7.2 primary-
texture crossing record (which is what §8.4 quotes as power and is labelled as
such), §8.2's history of why the threshold moved twice, and the A.1/A.2
disposition rows for N5, G12 and G32 — which are retained historical records,
and which the A.4 preamble explicitly flags as superseded rather than editing
in place. That is the right handling.

One deliberate non-propagation is worth recording because it looks like an
inconsistency and is not: §3.3 clause 7's installed pre-commit jump guard still
tests `events ≥ 65` while the registered condition is now stated in terms of
`T2_NEGATIVE_MIN_N = 80`. The document states plainly that the installed hook
blocks a strict superset of what the registered condition requires and is
retained deliberately as the conservative side. That reasoning is correct: a
guard calibrated at 65 blocks every jump a guard calibrated at 80 would block,
and more.

---

## Verdict: **SEAL-READY AFTER ONE SUPERVISOR EDIT** — not a fifth round

J1's ruling is the right one and it is executed with more care than the finding
asked for. J2–J18 are closed, three of them (J4, J5, J8) with dispositions
better than the remedies I wrote. The document is arithmetically clean at every
cell I can check, and the one number the fixer corrected on his own initiative
was a real false statement about the project's own artifact.

**It should not seal tonight**, for one reason: **J19**. The clause that
implements the blocker's remedy says something other than what it means, in the
places where a script and a run guard will read it, and it goes BINDING with
the seal. The repair needs no ruling from Lewis, no measurement, and no new
argument — the intent is stated correctly in §3.3's own first sentence and in
§7.4.4's "increment" framing; what is needed is one clause scoping the
exclusion to the post-Look-1 increment, and the replacement of three
"row 11 or row 13" formulations with a citation to it.

Fold **J20** (one clause on extraction and commit timing, closing J1's last
residual) and **J21** (three stale live-board sentences, one of which misstates
which cells §8.4 selects at the board as it now stands) into the same pass.

All three are supervisor-applicable. **I do not need to see the document
again**: if J19's clause says that the Look-2 confirmatory `c` is the Look-1
frozen corpus plus post-Look-1 events from row-11/row-13 targets, and the three
downstream formulations cite it, the blocker is closed and the registration can
seal.

**Summary of the resubmission check**

| | count |
|---|---|
| CONFIRMED-CLOSED | 17 |
| INCOMPLETE | 1 (J1, on drafting rather than substance) |
| NEW-DEFECT | 0 introduced by a fix in the sense of breaking working text |
| new findings | 3 — J19 MAJOR, J20 MINOR, J21 MINOR |

*Verification method, unchanged from round 4.* No site-vs-predictor statistic
was computed by me or by anything I ran. `data/event_ledger.json` was read for
its published count fields only; `data/hunt_list_at_seal.json` was read for
target identities and dispositions, which are predictor-free.
