---
created: 2026-08-13
status: ROUND 2 FINDINGS
tags: [seafaring-map, preregistration, v3, referee, audit, blind]
source: "Independent adversarial audit of docs/PREREGISTRATION_v3.md revision 2 (dfa7c5f) against docs/REFEREE_v3_round1.md, docs/TIER2_RESCUE.md, data/tier2_rescue_{stack,frontier,mixdgp,screen,finalists}.json, data/texture_quantile_retune.json, data/texture_k_sensitivity.json, data/power_075_n70_80.json, data/power_study_v3{,_075,_075_harsh}.json, data/event_ledger.json, data/calibration_report.json, the tier2_rescue_*.py / texture_*.py / power_*.py / event_ledger.py sources, test_engine_identity.py, and git history"
purpose: Round-2 referee findings on pre-registration v3 revision 2, with required remedies, before the seal
---

# Referee round 2: pre-registration v3, revision 2

Revision 2 is a much better document than revision 1, and the improvement is
not cosmetic. I re-derived every disposition in Appendix A from the document
text and, where numbers are involved, from the artifacts. **Twenty-two of the
thirty-two round-1 findings are implemented exactly as required and verify
against the artifacts to the digit.** All twenty-two SHA-256 values quoted in
§4 match the files on disk. `test_engine_identity.py` passes. Every count in
§2 reproduces from `data/event_ledger.json`, and I independently recomputed
the ledger's own numbers from the current corpus.

I also attacked the provenance of the rescue package as instructed, and **the
blindness defence holds**. No `tier2_rescue_*.py` script reads the real event
record at all; the real record enters the design only as four scalar
predictor-free counts (21 occupied segments, max count 5, 7 adjacencies, max
run 5 at n = 35); the seeds are disjoint from every prior study; the adoption
is dated and the refused alternatives are recorded with their killing numbers.
More tellingly, the one place where the package could have flattered itself —
the R0 baseline — was corrected **upward**, which shrinks the claimed R1 gain.
That is not what outcome-motivated design looks like.

What revision 2 does not survive is the same class of attack that felled
revision 1, now relocated to the new text. The ~850 added lines carry three
defects that must be fixed before a seal: a registered blind that the
registration itself breaks in the same section; a decisional sample size that
is not pinned to a defined moment; and, in the power basis, three numbers that
exist in no artifact. Underneath those sit ten MAJOR findings, several of
which are internal contradictions between old and new sections of exactly the
kind the brief predicted.

**Verification method.** No site-vs-predictor statistic was computed. The
corpus (`data/sites.json`) was joined only to `data/segments.npz` (pure
geometry) and `data/strata.json` (region labels) to re-derive the ledger.
`data/prediction_vectors.json` was opened only to hash it.

---

## Summary

| severity | count |
|---|---|
| BLOCKER | 3 |
| MAJOR | 10 |
| MINOR | 13 |
| NOTE (sound, no action) | 6 |
| **total findings** | **32** |

**BLOCKERS**: G1 (§3.1 registers a mechanical blind and destroys it three
paragraphs earlier), G2 (the `n` the run uses is not pinned to any defined
moment, and `n` selects which verdicts are reachable), G3 (§7.2's baseline
correction cites three measurements that are in no artifact).

---

## BLOCKERS

### G1 — BLOCKER — §3.1 clause 5, §3.1 opening, §13.13. The registered mechanical blind is broken by the registration itself, for exactly the three clusters it exists to protect.

Clause 5 registers, in answer to round-1 F16:

> distance-to-nearest-midpoint and the r15/r30/r50 in/out flags are **not
> computed, not displayed, and not available** to the executor for any cluster
> until `data/coordinate_authority.json` is committed and hashed. […] A
> prohibition on intent is not a blind; this is.

Three paragraphs above it, §3.1's own opening publishes exactly that
information for the only clusters where it can change `n`:

> Khirsara (cluster 137, segment 145, **29.62 km**, in); Lothal (cluster 148,
> segment 72, **30.22 km**, out); Surkotada (cluster 142, segment 128,
> **30.70 km**, out).

§13.13 repeats all three with the boundary deltas spelled out ("Lothal is
excluded by 220 metres"). §2's ledger table and §11's texture discussion carry
the segment ids. I verified these against `data/event_ledger.json` and by
recomputation: they are correct, and that is the problem. The executor of the
coordinate pass is a Claude agent under Lewis's review; both will have read
this document. The blind therefore cannot bind for clusters 137, 142 and 148 —
the four-clusters-within-3 km problem that F16 was written about — and it
binds only for the clusters where nothing is at stake.

This is not a documentation slip that a re-read fixes. The information is
published in a committed, hash-pinned document. No procedure can un-know it.

**Required.** One of:

(a) Register that the boundary trio is **un-blindable and therefore
excluded from discretion**: their adopted coordinates are taken from the
single highest available authority tier by a mechanical rule with no
tiebreak discretion (if two tier-(a) sources disagree, the pass **fails**
and both are reported with `n` computed both ways in the run output); or

(b) Move the boundary-cluster distances out of the registration into an
appendix that the executing process and the executor are recorded as not
having read, which is weaker and I do not recommend; or

(c) Execute the coordinate pass **now, before this document is sealed**, by a
party who has not read §3.1/§13.13, and hash-pin
`data/coordinate_authority.json` into §4 as a completed artifact rather than
a promise — which is the cleanest option, costs nothing, and converts a
registered intention into a discharged fact.

Whichever is chosen, clause 5's sentence "A prohibition on intent is not a
blind; this is" must be struck or qualified, because as the document stands it
is false.

### G2 — BLOCKER — §7.1, §8.1 branch 0, §12.1, §14 prerequisite 10, §4 row 6. The `n` the test runs at is not pinned to any defined moment, and `n` decides which verdicts are reachable.

Three clauses give three different answers to "which corpus does the run use?"

- **§12.1**: "The v3 test runs exactly once, **at the first moment the trigger
  of §7.1 is satisfied** on a sealed registration."
- **§14 prerequisite 10**: the trigger must be satisfied **before** the status
  line flips — so the trigger fires strictly *before* the seal, and §12.1's
  "first moment" has already passed when the registration becomes binding.
- **§4 row 6 and §3.2**: the corpus is hash-pinned **at seal**, and §3.3
  clause 2 says "ingestion continues freely" throughout.

So between the trigger firing and the seal there is an unbounded interval —
prerequisites 1–9 include writing and committing `test_preregistered_v3.py`,
running the coordinate pass, freezing the hunt list and reconciling
`docs/DATA_HUNT.md` — during which the corpus grows and nothing in the
registration says which snapshot the run consumes.

Ordinarily an unpinned `n` would be a MINOR. Here it is not, because revision
2 made `n` **decisional**:

- **§8.2 T2-2** routes every Tier-2 non-rejection to INCONCLUSIVE
  unconditionally when `n < 65`, and only at `n ≥ 65` can T2-4 return a
  Tier-2 negative.
- **§8.4** fills the power blanks from grids indexed by `n`.

The trigger fires at `n_raw = 55`. Whether the run happens at 55 or at 65
therefore determines whether the Tier-2 Fail branch and its claim sentence
exist at all. That choice is currently made by whoever decides when to stop
discharging prerequisites. It is predictor-blind — I can construct no channel
by which it correlates with the outcome — but it is a registered one-shot test
in which the reachable verdict set is set by an unregistered scheduling
decision, and §8's own stated intent is that the run "can be executed
mechanically, with no judgement calls".

**Required.** Register one moment and one snapshot, mechanically:

1. The corpus is frozen at **the first `event_ledger.py` run whose output
   satisfies both arms of §7.1** (a predictor-blind, date-stamped, mechanically
   detectable event). That ledger's corpus SHA-256 becomes §4 row 6; ingestion
   after that instant is tracked but does not enter `c`.
2. §12.1 is restated to match: the run consumes the frozen snapshot, whenever
   the remaining prerequisites are discharged.
3. §8.1 branch 0's re-check is against the frozen snapshot's hash, not against
   a re-evaluation of the trigger on a moving corpus.
4. If Lewis prefers the seal-time corpus instead, that is defensible — but then
   §12.1's "first moment" clause must be deleted and §8.2 must state in terms
   that the reachability of T2-4 depends on a scheduling decision taken while
   blind.

### G3 — BLOCKER — §7.2, "A correction to the baseline that the registration must carry". Three of the four numbers in the correction are in no artifact, in the section that opens by declaring every number in it measured.

§7.2's first sentence: "Everything in this section is a measured cell with an
artifact, a seed and a trial count." Its baseline-correction paragraph then
states:

> Re-running the unmodified registered machinery at three fresh seeds gives
> **0.6385 / 0.6395 / 0.6450** (2000 trials each), pooling to **0.641 ± 0.006**
> over 6000 trials.

I searched every committed artifact for those values. What exists:

| value | where it actually lives | what it actually is |
|---|---|---|
| 0.6385 | `tier2_rescue_screen.json` `cells[0].rates["linear\|raw\|minp"]` | correct: capped3, K=1, R0, n=50, 2000 trials, seed 20260901 |
| 0.6395 | `tier2_rescue_finalists.json` `transform_sweep[2].tier2_fire["ols\|K2\|raw\|minp"]` | **log1p transform under a K = 2 blocked null** — neither the registered transform nor the registered null |
| 0.6450 | **nowhere in any artifact** | — |
| 0.641 ± 0.006 over 6000 | — | not derivable from any two artifact cells |

Meanwhile the *fourth* independent measurement of that exact cell — the
registered machinery, capped3, K = 1, R0, n = 50, **4000 trials**, seed
20260902 — sits in `tier2_rescue_finalists.json`
`cells[1].tier2_fire["ols|K1|raw|minp"] = 0.6295`, and §7.2 does not mention
it. Pooling the four cells that do exist (0.611 at 1000, 0.6385 at 2000,
0.6295 at 4000, 0.6438 at 4000) gives **0.6347 over 11,000 trials**, not
0.641 over 6,000.

Nothing decisional turns on the R0 baseline — no verdict reads it, and the
direction of the error is against the package's interest. But this is the F5
and F9 failure recurring verbatim in the new text: a quantitative claim in the
evidentiary base of a one-shot test, presented with a trial count, that no
committed code produced. §8.4 rule 4 forbids exactly this, and Appendix A
records F9 as "Implemented".

**Required.** Either commit the artifact those three reruns came from (with
script, seed and trial count) and cite it, or delete the paragraph and replace
it with the pooled figure over the artifacts that exist, naming all four cells
including the 0.6295 one, with the finalists and stack cells' 1.3-SE
disagreement stated. And add a sentence to §7.2 recording that two independent
4000-trial end-to-end measurements of the **registered** procedure exist
(finalists .6853, stack .6925 at n = 50), so that quoting the stack figure
alone is a disclosed choice rather than a silent one.

---

## MAJOR

### G4 — MAJOR — §5.2, second bullet. The justification given for the outer divisor is false at the registered γ = 1, where the divisor is a constant.

§5.2 offers three reasons for the registered statistic, and the second is:

> **It is why the divisor is not cosmetic.** Per-mechanism p-values are
> scale-invariant, so the outer `sqrt(Σ_s sd_s^(2−2γ))` would be irrelevant to
> a single-mechanism test. It is not irrelevant to §5.3's gate […] Without the
> divisor the gate would compare two differently-scaled quantities and
> degenerate into a near-fixed preference for whichever mechanism has the
> larger orbit variance.

At γ = 1, `sd_s^(2−2γ) = sd_s^0 = 1`, so the divisor is
`sqrt(#{s : sd_s > 10⁻¹²})`. The admitted-strata set is determined by whether
`w` is constant within a stratum, which is a property of the weight vector
alone and is therefore **identical across mechanisms and across tiers**. The
divisor is one shared constant. It cancels from every p-value and from the
gate's argmax. It is exactly cosmetic at the registered value.

I confirmed this in the implementation: `GammaEngine.run_gamma`
(`tier2_rescue_frontier.py:110`) accumulates `a["var"] += sd ** (2 - 2 * g)`,
which at `g = 1` adds 1.0 per admitted stratum. The docstring the registration
paraphrases (lines 85–91) was written for general γ, where the divisor genuinely
matters (at γ = 0 it is the exact null sd of the raw sum), and was carried into
§5.2 without being re-checked at γ = 1.

Nothing is invalidated: a shared constant scaling is harmless, and the property
that actually makes the gate's cross-mechanism comparison meaningful — that
every stratum contributes a term with orbit mean 0 and orbit sd 1 — is supplied
by the **per-stratum** division, which the first sentence of the bullet
conflates with the outer one. But a registration must not offer a false
statistical justification for its own registered statistic, and a reader who
checks this will stop trusting §5.

**Required.** Rewrite the bullet: at γ = 1 the outer divisor is
`sqrt(S_admitted)`, a constant shared by both mechanisms and both tiers, and
is retained only so the formula is continuous in γ for the §10.6 sensitivity
axis. State that cross-mechanism comparability at the gate is delivered by the
per-stratum standardisation, and that this is what makes the argmax a
comparison of like with like.

### G5 — MAJOR — §5.3, §8, §8.1. `m*` is selected by argmax of the Tier-1 statistic while `p_1` is a min-p over both mechanisms, so the reported effect may be on a different mechanism than the one that produced the Tier-1 rejection.

§8 fixes `m*` as "the mechanism, selected by §5.3's gate rule (`argmax` of the
Tier-1 standardised statistic, ties to betweenness)", and carries it into the
eAUC, the grid criterion, LOSO and the bootstrap CI. §5.3 keeps Tier 1's own
verdict as `minp_from_engine` over **both** mechanisms.

`argmax_m Z1_m` and `argmin_m p_m` are not the same selection. `p_m` is the
rank of `Z1_m` within *its own* null distribution; the two mechanisms'
standardised statistics have the same orbit-moment normalisation per stratum
but not the same null distribution shape across strata, so the mechanism with
the larger `Z1` need not have the smaller `p`. Consequently branch 2 can
return **Pass** on a `p_1` driven by access while every robustness condition,
the reported effect, the CI and branch 4's comparison against 0.75 are all
computed on betweenness.

Round 1's F17 remedy pinned the selection "by lower p" precisely to avoid this.
Appendix A names the conflict and records that the ruling wins — correctly, the
ruling governs — but the ruling was about the **Tier-2 gate**, where argmax is
required because the selection must be recomputable inside every null draw.
Extending it to the *reporting* mechanism is a drafter's extension, not a
ruling, and it introduces an incoherence the ruling did not require.

**Required.** Separate the two roles explicitly. The Tier-2 gate uses
`argmax Z1` inside every draw (unchanged — it must). For reporting, either
(a) register `m*_report = argmin_m p_m` and state that the two may differ,
with both reported; or (b) keep `m* = argmax Z1` for everything and register a
mandatory disclosure that `p_1` may be driven by the other mechanism, with
both per-mechanism `p_m` reported in the abstract whenever they disagree. I
prefer (b) for simplicity, but silence is not available: as written, two
readings of "the winning mechanism" exist in one document.

### G6 — MAJOR — §9.1, §13.17, §14 prerequisite 3(a). §9.1 is a freeze-blocking tripwire whose Tier-1 arm has never been measured for the registered statistic.

§9's preamble: "All must hold at seal; any failure **blocks the freeze**."
§9.1 requires the null fire rate in [0.03, 0.07] at α = 0.05, and lists:

- R1 Tier-2 at n = 50/55/65 (.0555 / .0517 / .0527) — verified against
  `tier2_rescue_stack.json` and `tier2_rescue_frontier.json`;
- R0 Tier-2 at the same cells (.0542 / .0537 / .0568) — verified;
- the parent study's nine null cells (0.039–0.064) — verified, but under
  textures §11.3 retires.

There is no Tier-1 cell at γ = 1 anywhere. The registration itself concedes
this for *power* (§13.17, prerequisite 3a: "Tier-1 power under γ = 1 … has not
been separately measured") but not for *size* — and size is the arm that
blocks the freeze. §5.2 says the standardised statistic "is the statistic at
**both** tiers", so the Tier-1 min-p combination will run over standardised
inputs it has never been calibrated on. The only Tier-1 size evidence in the
document is γ = 0.

The claim in §9.1 that the R1 measurement "certifies standardisation *and* the
gate *and* shared draws together, as one procedure" is true of Tier 2 and only
Tier 2.

**Required.** Add Tier-1 **size** under γ = 1 at the primary texture,
n ∈ {50, 55, 65}, to prerequisite 3(a) alongside power (synthetic, free,
minutes), and amend §9.1's certification sentence to say which tier it
certifies until that cell exists.

### G7 — MAJOR — `texture_k_check.py:56`, `data/texture_quantile_retune.json`. The anchor that determines the primary texture is hand-typed in the code, and the artifact asserts a provenance the code does not have.

§2: "No count is typed by hand into this document, into `docs/DATA_HUNT.md`,
or into any power-study prose (F4)." §11.4 clause 1: the anchor statistics
"must be *computed by committed code from the hash-pinned corpus*, not stated
in prose in a markdown file". §8.4 rule 4 repeats it.

`texture_k_check.py:56–57`:

```python
ANCHOR = {"n_ev": 35, "occupied_segments": 21, "max_count": 5,
          "adjacency_count": 7, "max_run": 5}
```

`texture_quantile_retune.py` imports `ANCHOR` from it (line 56) and writes
`"anchor": {…, "source": "data/event_ledger.json r15"}` into the artifact
(line 298–299). Neither script opens `data/event_ledger.json`. The `source`
field is an assertion, not a read.

The values are correct — I recomputed the r15 row from the current corpus and
got 35 / 21 / 5 / 7 / 5 exactly. But this is a hand-typed count at the single
most load-bearing point in the new design: these five integers select the
primary texture through §11.3's admissibility convention, and the primary
texture carries every power number in §7.2, the n = 65 crossing, and therefore
§8.2's branch threshold. The remedy F4 demanded is a mechanism, not a
coincidence of correctness, and the mechanism is absent exactly where it
matters most.

**Required.** `texture_k_check.py` reads the anchor from
`data/event_ledger.json` (r15 row) and asserts on mismatch; the artifacts
record the ledger's SHA-256 alongside the anchor. Re-run both scripts (same
seeds, deterministic) and re-pin the two hashes in §4. Until then, §11's
claim that the anchor is computed by committed code from the hash-pinned
corpus is false.

### G8 — MAJOR — §2, §4 row 6, §4 row 9, §3.3 clause 1. The registration quotes two different corpus hashes for "the snapshot", and the ledger was computed against a corpus that no longer exists.

§2: "At the corpus snapshot of §3.3 (`data/event_ledger.json`, corpus SHA-256
**`bec235b0…`**, compiled 2026-08-11)".
§4 row 6: `data/sites.json` "snapshot value
**`b4e405818e16536fe97d174ae78cae8453a0b870f5cafa65c024ba66934b875a`**".

Both are in the document; they are different files. I hashed
`data/sites.json` at HEAD: `b4e40581…`. I read `sha256_sites` out of
`data/event_ledger.json`: `bec235b0…`. Git resolves it: the ledger was written
at `7501e76` against the corpus as of `d347428` (`bec235b0…`); commit `37dcf96`
("Copenhagen IV–X: Gulf targets absent") then modified `data/sites.json` to
`b4e40581…` and **the ledger was not regenerated**.

§3.3 clause 1 registers that "every design number in this registration is
derived from a single hash-pinned corpus snapshot". As committed, the ledger's
own provenance points at a corpus the repository no longer contains, and §4
pins a different one.

I checked whether the counts moved, because that is the question that matters.
They did not: recomputing the full ledger in memory against the current
`data/sites.json` reproduces every figure exactly — r15 35/21/32, r30
38/23/34, r50 42/27/38, profiles, adjacency 7, max run 5, per-stratum counts,
v2 mask 23/25/28, and 75 of 75 stored-field agreement with a 0.868 km maximum
delta. So the §2 table is *correct*; the artifact chain that is supposed to
guarantee it is broken.

**Required.** Re-run `event_ledger.py` against the current corpus, re-commit
`data/event_ledger.json`, and update §4 row 9's snapshot hash and §2's quoted
corpus hash so that both name `b4e40581…`. Add a one-line rule to §3.3: any
commit that touches `data/sites.json` re-runs the ledger in the same commit.
That is the only version of clause 1 that is self-enforcing.

### G9 — MAJOR — §4 code table, §14. The registered statistic's implementation is not hash-pinned.

§4 pins three source files: `test_preregistered.py`, `power_study_v3.py`,
`test_engine_identity.py` (all three verify). §14 then instructs the run script
to "lift `ShiftEngine` from `power_study_v3.py` and **`GammaEngine` / `gate_p`
from `tier2_rescue_frontier.py`** unmodified".

`tier2_rescue_frontier.py` is not in the table. Nor is
`tier2_rescue_screen.py`, from which `GammaEngine`'s base class `OrbitEngine`
and the helpers `perm_p`, `minp` and `zify` are imported
(`tier2_rescue_frontier.py:54`). So the code that computes the registered
statistic, the registered gate and the registered p-values is unpinned, in a
design whose entire integrity model is hash-pinning, and whose §3.2 refuses to
trust even a derived JSON field.

A related gap, smaller but worth stating: §9.4's engine-identity tripwire
verifies `ShiftEngine` from `power_study_v3.py`, while the run will use
`OrbitEngine` from `tier2_rescue_screen.py`. I read both. The orbit-matrix
construction is line-for-line equivalent (`M[:L] = r[fwd]; M[L:] = r[fwd][:,
::-1]`), so the verification does carry over — but the registration nowhere
says so, and a reader checking §9.4 against §14 will find the tripwire pointed
at a class the test does not instantiate.

**Required.** Add `tier2_rescue_frontier.py` and `tier2_rescue_screen.py` to
§4's code table with full digests. Add one sentence to §9.4 recording that
`OrbitEngine` and `ShiftEngine` build the identical orbit matrix, so the
identity test covers the engine actually used — or, better, extend
`test_engine_identity.py` to instantiate `OrbitEngine` as well and re-pin it.

### G10 — MAJOR — §7.3 clauses 1–4 versus §14 prerequisite 7. The underpowered seal's second trigger is circular: it fires on the exhaustion of a list that does not exist until the seal.

§7.3's opening: the underpowered seal is available "if the conjunctive trigger
of §7.1 has not been satisfied by **2027-06-30**, **or if the sealed hunt list
is exhausted before that date** in the sense defined below".

The sense defined below, clause 1: "**At seal**, the Band A–D target list is
frozen into hash-pinned `data/hunt_list_at_seal.json`." §14 prerequisite 7
confirms the freezing is a seal prerequisite.

So the list is frozen at the seal, and the exhaustion of the frozen list is one
of the two events that may *open* the seal. The second disjunct is unevaluable
before the seal and vacuous after it. As registered, the only reachable route
to an underpowered seal is the date.

The defect matters because `docs/DATA_HUNT.md` is precisely the living document
F14 was written about, and it is still living: its header table currently reads
"seal condition ≥ 50 unspent events @ r30" and "gap 16 weight-units", i.e. the
pre-ruling single-arm trigger, which §14 prerequisite 9 defers to seal time. So
the list that the exhaustion clause depends on is today both unfrozen and
inconsistent with the ruled trigger.

**Required.** Freeze the hunt list **now**, at the close of this referee round,
into `data/hunt_list_at_seal.json`, hash it into §4 row 11 as a present value
rather than "*pinned at seal*", and restate §7.3 clause 1 accordingly. Move
prerequisite 9's DATA_HUNT reconciliation ahead of the freeze, so the frozen
list is denominated in the ruled conjunctive trigger. Exhaustion then becomes
an evaluable condition on a fixed object, which is what F14 asked for.

### G11 — MAJOR — §8.2 T2-3/T2-4, §8.3, §6.1. The Tier-2 branch is gated on a confidence interval measured on the Tier-1 effect, and the T2-4 claim sentence cites that interval as though it bounded the Tier-2 effect.

`CI` is defined once, in §8's fixed-quantities list, as "the 95% **locality**
bootstrap percentile interval on `eAUC`", and `eAUC` is defined in the line
above as "the **Tier-1** raw-count event-AUC on `m*`". §6.1 confirms the choice
deliberately: "§8.1 branch 4 and §8.2's Fail condition both compare the
Tier-1-ruler bootstrap CI against 0.75."

T2-4 then fires on `p_2 ≥ 0.05` **and** `n ≥ 65` **and** upper bound of the
**Tier-1** CI < 0.75, and §8.3's T2-4 claim sentence reads:

> "…the model's **physics-specific** component adds no detectable predictive
> value, **and the bootstrap interval on the effect excludes the declared
> minimum interesting effect**."

The interval named in the second clause is on the *non-residualized* effect.
The two clauses are about different quantities, and the sentence invites the
reader to take the second as evidence for the first. The failure mode is
concrete: `p_1 < 0.05` with a modest Tier-1 effect (CI upper < 0.75) and
`p_2 ≥ 0.05` at `n ≥ 65` sends §8.1 to Pass or Inconclusive and §8.2 to a
Tier-2 negative whose supporting interval says nothing about physics-specificity.

`docs/TIER2_RESCUE.md` §8 recommendation 2 actually asked for the other thing:
"Fail reserved for the case where the bootstrap CI **on the Tier-2 effect**
excludes the declared minimum". The registration adopted the branch structure
and dropped the ruler, because §6.1 (correctly, per F1) declines to put a
registered bar on the residual eAUC. The two decisions are individually right
and jointly incoherent.

**Required.** Either (a) register a Tier-2 locality bootstrap CI on the
residual eAUC as a **descriptive** interval and make T2-4's third condition
read on it — no new bar is declared, the 0.75 comparison remains a Tier-1
statement reported alongside; or (b) keep the Tier-1 CI as the gate and rewrite
§8.3's T2-4 sentence so the second clause names its ruler explicitly ("the
bootstrap interval on the **raw-physics** effect excludes 0.75") and states
that no interval on the physics-specific component is registered. (a) is
better science; (b) is honest and free.

### G12 — MAJOR — §8.2 T2-2, §7.1, §12.1, §13. At any `n` the record can realistically deliver, the Tier-2 negative branch cannot fire, and the registration does not say so.

Compose three registered facts:

- §7.1: the trigger fires at `n_raw = 55`.
- §12.1: the test runs once, at the first moment the trigger is satisfied.
- §8.2 T2-2: below `n = 65`, a Tier-2 non-rejection is **unconditionally**
  INCONCLUSIVE — "even if `CI` lies entirely below 0.75".
- §7.2, quoting `docs/DATA_HUNT.md` §6: the record's realistic ceiling is
  ~42–52 raw events, below the trigger itself.

So the run happens at `n` somewhere in [55, 64] unless a single acquisition
adds ten events at once. In that window T2-4 is unreachable by construction,
and the only Tier-2 outcomes are *positive* and *inconclusive*. The T2-4 claim
sentence in §8.3 — the one the document is proudest of, "Reported with the same
prominence as a positive" — is decorative at the sample size the design
expects.

I want to be clear that I think T2-2 is **right**. It is the correct response
to 0.74 power and it removes a judgement call at the moment of maximum
temptation, exactly as the section says. The defect is disclosure: a
registration that structurally cannot return a negative finding at its own
expected sample size must say that in the document, not leave it to be derived
by a reader who composes four sections.

There is a second-order consequence worth registering with it: because the
reachability of a negative depends on `n` crossing 65, and `n` at the run is
currently unpinned (G2), the design contains a route by which delay converts an
unreachable verdict into a reachable one.

**Required.** Add to §8.2, immediately after T2-4: a statement that at the
trigger sample size the Tier-2 branch can return only *positive* or
*inconclusive*, that T2-4 becomes reachable only if the record reaches `n ≥ 65`,
and that on the project's own published ceiling estimate this is unlikely. Add
the same sentence to §13 as a declared limitation, and to §8.4's power
paragraph, so it appears in every report rather than only in the registration.

### G13 — MAJOR — §7.2, §9.2. Where two hash-pinned artifacts measure the same quantity, the registration quotes one of them without saying the other exists.

Three instances, all verified:

| quantity | quoted in the registration | also measured, not quoted |
|---|---|---|
| R0, capped3, n = 50, Tier-2 | **.6438** (`tier2_rescue_stack.json`, 4000) | .6295 (`tier2_rescue_finalists.json` `cells[1]`, 4000, seed 20260902) |
| R1, capped3, n = 50, Tier-2 | **.6925** (stack, 4000) | .6853 (finalists `cells[1].tier2_fire["ols\|K1\|strat\|gate"]`, 4000) |
| R1 geometry-DGP fire rate (§9.2 specificity) | **.0537** (stack, geo DGP n = 55, 4000) | .0615 (`tier2_rescue_frontier.json` `part_c_verdict["1.0"].geometry_dgp_fire_rate`, 2000) |

Every pair is within ~1.3 Monte Carlo standard errors, so no gate is breached
and no number is wrong. The pattern is what concerns me: two of the three
choices favour the package (higher R1 power, lower geometry fire rate), one
runs against it, and none is disclosed. §9.2 in particular presents ".0537" as
*the* measured specificity of the registered procedure, with the sentence "One
cell each, but 4000 trials each" doing rhetorical work, while a second
hash-pinned cell reads 14% higher.

This is precisely the class of thing round 1's F26 and F32 were about: a range
over one cell and a range over two are different evidence.

**Required.** In §7.2 and §9.2, quote both measurements wherever two exist,
with their artifacts, seeds and trial counts, and state the pooled value. If
one is to be preferred (the stack is the only end-to-end run of the full
registered stack, which is a good reason), say so in one sentence and pin the
preference before the seal.

---

## MINOR

### G14 — MINOR — §9.2. The Tier-1 geometry-DGP ranges mix scopes inside one sentence.

"Tier 1 fires at **0.241–0.923** under geometry-driven sites (matched, 15
cells) and **0.257–0.615** (harsh, 8 cells)." Recomputed from
`data/power_study_v3.json`: 0.241–0.923 is the range across **all four
transforms**; 0.257–0.615 is the **capped3-only** range (all-transform harsh is
0.250–0.639). One sentence, two scopes, in the section F32 asked to make
scope-explicit. **Required**: state both ranges on the same scope, and name it.

### G15 — MINOR — §5.4, transform paragraph. Four cells are labelled with one trial count; one of them has twice as many trials.

"under the registered procedure at the primary texture, n = 50 (**2000
trials**, SE 0.011), binary .673, linear .702, capped3 .685, log1p .695."
Verified in `data/tier2_rescue_finalists.json`: binary/linear/log1p are the
2000-trial `transform_sweep` cells; capped3 .6853 is the **4000-trial**
`cells[1]` value with SE 0.0073. **Required**: give capped3's trial count and
SE separately, or re-quote the four from a common sweep.

### G16 — MINOR — §9.4 versus `test_engine_identity.py`. The registration claims more than the committed test checks.

§9.4: "the lag reversal confirmed **on both branches**". The test checks the
forward branch elementwise (`eng_rows[:L] == fwd[lags]`) but the reflected
branch only as a sorted multiset (`np.sort(eng_rows[L:]) == np.sort(ref)`), and
its own PASS line says "confirmed on the **forward** branch". The test's
docstring makes the same overclaim as the registration. No statistical
consequence — the multiset identity is what validity needs, and it holds —
but the registration should describe its artifact accurately.
**Required**: say "elementwise on the forward branch, as a multiset on the
reflected branch", in both the document and the test's docstring.

### G17 — MINOR — §6.3, first bullet. The v2-continuity measurement comes from a texture this document retires, and does not say so.

"at **matched texture**, event-AUC 0.75 maps to segment-AUC 0.7311". Verified
exactly against `v2_ruler_mapping` in `data/texture_k_sensitivity.json` (0.7325
/ 0.7310 / 0.7299 at n = 35/50/65, seed 20260813, 2000 trials). But "matched"
is the (0.60, 0.50) texture that §11.3 **retires as inadmissible**, and every
other retired-texture number in the document is flagged where it appears. A
ruler mapping is not a power claim, so the retirement rule does not forbid it —
but the omission is conspicuous in a document this careful, and the mapping is
the whole answer to the bar-lowering charge. **Required**: flag the texture and
state (or measure — it is minutes) the mapping at the primary texture.

### G18 — MINOR — §6.2, straddle rule. Undefined when a ruler lands exactly on 0.75.

"fall on **opposite sides of 0.75**" has no reading when `eAUC_w = 0.75`
exactly. Unlikely but not impossible on 38–55 events.
**Required**: define equality — I suggest treating a value equal to 0.75 as
*not* on the opposite side, so the straddle does not fire, matching the
one-sided convention used everywhere else in §8.

### G19 — MINOR — §6.2, §8.1. The straddle rule is applied to branch 1, where it is unmotivated.

"branch 1 and branch 4's Fail become **Inconclusive**". Branch 1 fires when the
grid-median Tier-1 eAUC is **≤ 0.5** — a below-chance engine, which is closer
to a sanity failure than to an effect-size judgement. Converting it to
Inconclusive because the two rulers straddle 0.75 at the primary cell couples
two unrelated quantities and removes the teeth from the only Fail that does not
depend on a p-value. **Required**: exempt branch 1; the straddle rule's stated
rationale ("binds exactly when survey intensity is doing the work") applies to
branch 4 and T2-4 only.

### G20 — MINOR — §8.4. The "verbatim" power sentence cannot accommodate its own filling rules.

The template has one blank per texture. Filling rule 2 requires that a
between-cells `n` be reported as "power .693 at n = 50 and .740 at n = 55
(observed n = 52)", and rule 3 requires a differently-shaped sentence again for
`n` outside the grid. Both require rewording a sentence declared verbatim,
which is a judgement call inside the rule written to eliminate judgement calls.
**Required**: give the two alternate templates verbatim, as rule 2a and rule 3a.

### G21 — MINOR — §8.4, §2. The power sentence requires `K`, and no committed artifact computes it.

The template asks for "K = ___ localities", and §8.1 defines a locality as a
maximal run of coast-order-adjacent occupied segments within a stratum.
`data/event_ledger.json` records `occupied_segments` and `adjacency_count` but
not the run count. `K` is derivable (23 − 7 = 16 at r30, since a run of length
L contributes L−1 adjacencies), but §8.4 rule 4 and F9's principle require it
to be computed by committed code, not derived by a reader.
**Required**: add `n_localities` and the locality table to `event_ledger.py`'s
output.

### G22 — MINOR — §11.3. The pessimistic arm is described as "deliberately clumpier" and is clumpier on only two of the four anchor statistics.

From `data/texture_quantile_retune.json`, 8000-draw means at n = 35 —
primary (0.40, 0.55): occupied 21.04, max count 5.60, adjacency 7.36, max run
3.71. Mean-matched (0.30, 0.40): occupied 22.40, max count 5.17, adjacency
8.35, max run 4.35. The mean-matched DGP spreads events over **more** segments
with a **lower** maximum count, and clumps them into longer coast-order runs.
It is pessimistic in *power* — .603 against .644 at n = 50, verified in
`data/power_075_n70_80.json` `merged_by_texture` — which is the property that
matters, but "deliberately clumpier" is not what the artifact says.
**Required**: describe the arm by what it is (lower power, longer runs, more
segments) rather than by a single word the numbers do not support.

### G23 — MINOR — §5.3 versus `docs/TIER2_RESCUE.md` §8.1. The gate's pick-rate disclosure was not placed where the recommendation asked.

The adopted recommendation says the pick rate "is disclosed **in the power
sentence's neighbourhood**". It appears in §5.3, which no report will
reproduce; §8.4's mandatory power sentence and its six filling rules do not
mention it. **Required**: add the pick-rate disclosure (94.4% single-mechanism,
66.0% blend, both verified in the artifacts) to §8.4's filling rules, so it
travels with every report.

### G24 — MINOR — §7.2, §8.2. The n = 65 threshold rests on a cell 1.5 standard errors above 0.80.

R1 at n = 65 is **.809 ± .0062** (`tier2_rescue_frontier.json` part A, 4000
trials); n = 60 is .772 ± .0066. "The measured 80% crossing for R1 is n = 65"
is defensible, but the branch threshold that decides whether a Tier-2 negative
exists is pinned to a cell whose 95% interval is [.797, .821].
**Required**: state the SE beside the crossing wherever the crossing is quoted,
including §8.2 T2-2's justification.

### G25 — MINOR — §14, `test_engine_identity.py:38`. Seed collision with a measurement artifact.

§14 states the run seed is "distinct from … every seed used by the measurement
artifacts: 20260812–16, 20260901–05". `test_engine_identity.py` uses
`SEED = 20260815`, which is `texture_quantile_retune.py`'s seed. Harmless —
the identity test is deterministic and shares no generating process — but §14's
seed inventory should be complete and correct, and the tripwire's seed is not
listed at all.

### G26 — MINOR — §4, §11.4 clause 3, §8.4 rule 6. A seal-time re-tune produces decisional numbers with no artifact slot.

If the observed record falls outside the primary texture's band, §11.4 requires
a re-tune and re-measurement of "the affected R1 power cells", and §8.4 rule 6
requires the power sentence to quote them. §4's verify-set has no row for the
resulting artifact, so the numbers that would fill the mandatory power sentence
would be unpinned. **Required**: add a conditional §4 row for
`data/texture_retune_at_seal.json` and name the script that writes it.

---

## NOTE — sound as audited, no action

- **G27 — the blindness claim survives round 2, including for the rescue
  package.** I read all five `tier2_rescue_*.py` scripts. None opens
  `data/sites.json`, `data/event_ledger.json` or any real count vector; all
  events are synthetic, from `event_counts_p`. The real record enters the
  entire design only as five scalars (n = 35, 21 occupied, max count 5, 7
  adjacencies, max run 5), all predictor-free, and the k = 0 re-tune means no
  predictor enters the generating process at the point of tuning. Seeds are
  disjoint and documented in each artifact's `seed_note`: 20260810 (parent),
  20260812–16 (drafting-window studies), 20260901–05 (rescue). The adoption is
  dated (§5.2, §8.2, Appendix B, all 2026-08-13) and the refusals are recorded
  with their killing numbers, which I verified: γ = 0.75 at .710 vs .693;
  λ = 0.925 at .734 with leakage 0.148 and geometry fire 0.091.

- **G28 — the exactness argument for per-stratum standardisation is correct.**
  `μ_s` and `sd_s` are computed from the full 2L orbit, which is invariant
  under the group being permuted, so standardising by them leaves the
  permutation distribution intact. The test is exact at any B. (The *outer*
  divisor's justification is not correct — G4 — but that is a separate,
  harmless quantity.)

- **G29 — the Tier-1-gated selection is a valid permutation test.** `gate_p`
  compares `Z2_{m*}` against `Z2_{m*(b)}(b)` with `m*(b)` recomputed from the
  same draw. The permuted object is the whole select-then-test procedure, the
  observed value is the identity element of the group, and the `(1+·)/(1+B)`
  convention is retained. No multiplicity correction is owed, and the measured
  size confirms it: .0555 / .0517 / .0527 at n = 50/55/65, all inside
  [0.03, 0.07].

- **G30 — shared draws across tiers are implemented as registered.**
  `GammaEngine.run_gamma` draws `rng.integers(2*len(idx), size=b)` **once per
  stratum** and applies it to every key, so Tier 1 and Tier 2 and both
  mechanisms see the identical `(lag, reflection)` realisation. §5.1's
  amendment describes what was measured.

- **G31 — the arithmetic of §7.2, §9.1, §9.2, §10.6, §11.2, §11.3, §13.15 and
  Appendix B checks out.** I recomputed every quoted figure against the named
  artifact and cell. All twenty-two SHA-256 values in §4 match the files on
  disk. `test_engine_identity.py` exits 0. §2's ledger table reproduces from
  the current corpus. The three binomial SEs the document computes by hand for
  n = 60/70 (.0066 / .0062 / .0060) are correct to the digit. The only
  quantitative claims I could not reproduce are the three in G3.

- **G32 — the underpowered-seal structure is sound, and the n = 65 pinning is
  not perverse.** I looked for an incentive created by "unconditional below
  65". The stopping rule cannot see the outcome; the trigger is predictor-blind;
  and under §12.1 the run's timing is not the executor's to choose in a way that
  correlates with anything outcome-relevant. The one real degree of freedom the
  rule creates is the scheduling channel described in G2 and G12, and it is a
  disclosure problem rather than a validity problem.

---

## What I could not fault

The correction of the R0 baseline is the strongest evidence in this revision
that the process is working. The drafter found a low cell, re-measured it, and
adopted a **higher** baseline — which shrinks the headline gain of the very
package it had just adopted, from +8.2 points to +4.9. A document engineering
its way to a favourable number does not do that. (That the reruns are not in an
artifact is G3, and it is a real defect; the *direction* of the correction is
still exculpatory.)

Appendix B is the best thing in the document. Recording γ = 0.75 and λ = 0.925
as refused, with their measured gains, so that a post-seal author staring at a
disappointing p-value must argue against the numbers rather than around them,
is a discipline I have not seen in a preregistration before. I verified both
refusals against `tier2_rescue_frontier.json` `part_c_verdict` and the stack's
R2/R3 rows, and the reasoning — that the λ gain comes directly out of the
specificity margin, because leakage and geometry-DGP fire are the same quantity
viewed twice — is exactly right.

And §7.2's closing paragraph, which states in the registration itself that an
oracle handed the DGP's own generating mechanism reaches only .774 at n = 50,
is a registration telling the reader that its instrument cannot do what it was
commissioned to do. That is the behaviour this process exists to produce.

---

## Verdict

**REVISE AND RESUBMIT.**

The minimal set of changes that would make revision 3 seal-ready:

1. **G1** — discharge the coordinate pass before the seal under a blind that
   the document has not already broken (option (c)), or register the
   boundary-trio exception mechanically (option (a)).
2. **G2** — pin the corpus snapshot to the first ledger run that satisfies both
   trigger arms, and restate §12.1 to match.
3. **G3** — commit the artifact behind the baseline correction, or delete the
   paragraph and re-derive the pooled baseline from the four cells that exist.
4. **G4–G13** — the ten MAJOR fixes, of which G6 (Tier-1 size at γ = 1), G7
   (anchor read from the ledger) and G10 (freeze the hunt list now) require
   work outside the document; the rest are text.
5. **G14–G26** — the MINOR fixes, all textual except G21 (add `n_localities`
   to the ledger).
6. Appendix A gains a round-2 column, and §14 prerequisite 1 is discharged
   against this document.

No finding in this round touches the blindness of the design, the validity of
the null, the exactness of the statistic, or the soundness of the gate. The
instrument is sound. The registration around it is not yet tight enough to
seal.
