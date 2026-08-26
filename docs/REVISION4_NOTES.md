---
created: 2026-08-13
status: DRAFTER'S NOTE
tags: [seafaring-map, preregistration, v3, revision4, group-sequential, referee]
source: "Workorder prereg-v3-seal-and-run, Approach step 3: the drafter's amendment of docs/PREREGISTRATION_v3.md to revision 4 (two-look group-sequential). Written for referee round 4."
purpose: Record every section of PREREGISTRATION_v3.md touched by revision 4, why, and which choices are the drafter's rather than a ruling's or a measurement's
---

# Revision 4 — what was touched, and why

Revision 4 is the **two-look group-sequential amendment**. It was drafted
against a document that had already survived three referee rounds, so the
governing discipline was: change exactly what the amendment requires, name every
conflict rather than resolving it silently, renumber nothing, and quote no
number that does not exist in a committed artifact.

**Nothing changed in**: §1, §2, §3.1, §5.1, §5.2, §5.3, §6.1, §6.2, §10, §11.1
(except one factual clause), §11.2, §11.3, §11.5, §11.6, §12.3 (the v2 re-arm
lapse), Appendix A's tables, or Appendix B items 1 and 2. The statistic, the
null, the rulers, the 0.75 floor, the textures and the existing refusals are
untouched.

---

## 1. Sections edited, and why

| section | what changed | why |
|---|---|---|
| **frontmatter** | revision 4, DRAFT, status line, source list | the seal is still Lewis's status flip; the amendment does not seal anything |
| **intro** | new "What changed in revision 4" block, six numbered items | the document's own convention for every revision |
| **§3.3** | **amendment block added after the G2 ruled block**: two freezes, one per look | the ruled freeze machinery is *retargeted to Look 2*, not deleted. §3.3 clauses 1–7 are untouched |
| **§4** | `test_engine_identity.py` digest re-pinned `78c6b692…` → `1fd693d0…`; four power-basis rows added (`seq_power_grid.json`, `seq_size_grid.json`, `prereq_3c…`, `prereq_3d…`); four measurement-script rows added | prereq 3(e) discharge; every new quoted cell needs a pinned artifact |
| **§5.4** | **note added; the constant's value unchanged** | α = 0.05 is now the *family-wise per-tier* level; a single run tests at the look's share. Named as a conflict, see §3 below |
| **§6.3** | G17 texture-disclosure bullet rewritten | prereq 3(d) discharged: primary-texture mapping is 0.7277 |
| **§7.1** | amendment note at the head; trigger text unchanged | the trigger now fires **Look 2** |
| **§7.2** | crossing correction (three-artifact cell, pooled .8007); threshold relocated to n = 70; locator and texture rules registered; 3(a) discharge table; 3(b) discharge; honest-summary sentence corrected | the sealed n = 65 crossing did not survive re-measurement at **either** α |
| **§7.3** | retargeted to Look 2; the walked-back 90-day proposal recorded | exhaustion machinery conditions the second look only |
| **§7.4** | **NEW subsection** — schedule, pinned split, validity argument, measured cells per look, cost against one-shot | the amendment itself |
| **§8 preamble** | look-indexing rule (three substitutions); `n` definition made per-look | §8 is executed once per look |
| **§8.1** | branch 0 look-aware + re-run guard; branches 2–4 read the look's α; **T1-C registered** | the CONTINUE verdict |
| **§8.2** | Look-1 branch (T2-1 / **T2-C**); Look-2 branch with threshold 65 → **70**; G12 paragraph widened to [55, 69]; the G11 failure-mode paragraph's constants updated | the amendment's core decision layer |
| **§8.3** | **T2-C claim sentence added**; "no Fail at Look 1" stated; underpowered-seal sentence amended (pessimistic arm is now R1) | every branch needs a verbatim sentence |
| **§8.4** | **two look-indexed templates (L1, L2)**; rule 1 retargeted at §7.4.5's grid with the revision-3 conflict named; 2a / 3a / mixed-case retargeted; rule 5 rewritten; rule 7 look-indexed with a pick-rate table | the mandatory sentence must be fillable at both looks and quote only that look's α |
| **§9.1** | **band registered as [0.6α, 1.4α]**; size table at the split alphas | four new α values the registered band did not cover |
| **§9.2** | gate restated as ≤ 2α generally; specificity table at the split alphas incl. n = 70/80; Tier-1 contrast at α = .02 | the gate is applied at four new α |
| **§9.4** | item 4 rewritten in the past tense: 19960 rows, docstring corrected, `OrbitEngine` instantiated and asserted equal | prereq 3(e) discharged |
| **§11.1** | one clause: "the n = 65 crossing" → the located crossing, n = 70 under revision 4 | the anchor's load-bearing chain terminates at a different number now |
| **§11.4** | amendment note; clauses 1–4 run once per look | the "trigger will not fire until n ≥ 55" premise is now Look-2-only |
| **§12** | title restated; clause 1 registers two looks and the α ledger; clause 2 per-look | "one-shot" was the title of a design that now has two looks |
| **§13.15–13.19** | 3(c) provenance discharged; **§13.16 and §13.17 RETIRED**; §13.18 widened to [55, 69]; **§13.19 RETIRED** | four prerequisite discharges |
| **§13.20** | **NEW limitation**: family power is not measured; only the bound may be stated | the honest counterpart to the Bonferroni validity claim |
| **§14** | two-look script contract and result files; four new α constants; `T2_NEGATIVE_MIN_N = 70`; seed inventory + **second collision disclosed**; H7 horizon extended to four scripts; four commands added; **prerequisites restructured into a Look-1 / Look-2 gating table without renumbering**; 3(a)–(e) marked DISCHARGED; 3(f) sequenced at the Look-1 freeze; item 10 retargeted; a Look-2 governance paragraph added | the seal path is now two-staged |
| **Appendix A** | **preamble note only; no row edited** | six rows now describe superseded text and are listed; rewriting the record would destroy what it exists to preserve |
| **Appendix B** | **item 3 added: the run-wipe-rerun refusal**; old item 3 renumbered to 4 with the renumbering announced | the refusal a post-seal author will reach for after a disappointing Look 1 |

---

## 2. Every number quoted, verified

All 109 power / size / specificity cells quoted in revision 4 were checked
programmatically against `data/seq_power_grid.json` and
`data/seq_size_grid.json` (rate and standard error, to four decimal places).
**One drafting error was found and fixed**: the §9.1 table's Tier-2 n = 70
α = .005 null cell read .0055 and the artifact says .0050 (I had transcribed
the *geometry*-DGP cell, which is .0055). Everything else matched exactly.

The four SHA-256 digests added to §4 were recomputed from the committed files.
The `test_engine_identity.py` re-pin was recomputed and matches
`docs/PREREQ_3CDE.md`.

The only numbers in revision 4 that are **arithmetic rather than measurement**
are marked as such in place: the pooled .8007 ± .0026 at n = 65 (trial-weighted
mean of two artifact cells, both quoted beside it, per G13), and the lower-95%
bounds .8069 / .7972, which are `rate − 1.96 × se` on artifact quantities.

---

## 3. Conflicts with the registered text — named, not resolved silently

Four places where the amendment collides with text three referee rounds
approved. Each is flagged in the document at the point of collision.

1. **§5.4's `α = 0.05`.** As literally written — "one-sided, at Tier 1 and
   Tier 2, in the primary cell and in every grid cell" — a single run tests at
   .05, which no run now does. Revision 4 does **not** edit the constant; it
   adds a note declaring that .05 is the family-wise per-tier level and that
   §7.4.3 and §8's look-indexing govern any one run. *This is the sharpest
   collision in the amendment and the referee should look at it first.* The
   alternative — rewriting §5.4's constant — was refused because §5 is
   protected by the workorder's scope bounds.

2. **§8.4 filling rule 1.** Revision 3 filled the power blanks from §7.2's
   grids, all at α = .05. Those cells are at neither look's α and are therefore
   no longer quotable in the mandatory sentence. The rule now reads §7.4.5's
   grid. §7.2's tables remain as the power basis and as the record of what the
   one-shot design would have had. **The n = 45 cell has no counterpart on the
   new grid and drops out of the filling rules entirely** — a real loss of a
   measured cell, disclosed rather than papered over.

3. **§8.2's threshold, 65 → 70.** Revision 3 wrote that the 65 threshold "is
   fixed at 65 by this document; it does not move if a later measurement moves
   the crossing, unless this registration is amended before sealing." **This is
   that amendment, before sealing**, so the clause is satisfied on its own
   terms — but a referee should confirm it reads that way and not as a
   violation. The threshold moved for two independent reasons and only one is
   the amendment's: the Look-2 α of .045, and a 20,000-trial re-measurement
   that puts n = 65 at .7991 even at α = .05.

4. **Appendix B's renumbering.** The run-wipe-rerun refusal is inserted as item
   3 and revision 3's "directions measured and closed" becomes item 4. No text
   in it changes. Announced in Appendix B's preamble.

---

## 4. Drafter's choices the referee should test

These are mine, not a ruling's and not a measurement's.

1. **The [0.6α, 1.4α] band is adopted as the registered §9.1 band.** The
   measurement flagged it as *its own* reporting convention and explicitly left
   the decision to the drafter (`docs/SEQ_MEASUREMENTS.md` §4). I adopted it on
   two grounds: it reproduces the registered [0.03, 0.07] exactly at α = .05,
   and a multiplicative band is the only form stateable at every α without a
   second arbitrary choice. It is strict at α = .005 ([.003, .007]) and I chose
   that strictness deliberately.

2. **The T2-2 locator is the lower 95% bound, and the threshold is set on the
   primary texture.** The measurement recorded two locators and both textures
   and said the choice was drafting, not measurement. At α = .045 both locators
   give 70, so the locator choice is currently inert; the texture choice is
   **not** inert — requiring the threshold to hold on both admissible arms
   would make it 80. I set it on the primary, consistent with §7.2's standing
   rule that the primary carries the registered power claim, and made the
   pessimistic figure a mandatory disclosure wherever the threshold is quoted.

3. **The §4 placement of `prereq_3c` / `prereq_3d` in the power-basis table.**
   Neither is a power cell. The measuring agent proposed the placement and
   declined to own it; I carried the proposal and flagged it in §4.

4. **§8.4's templates now quote Tier-1 power as well as Tier-2.** Revision 3's
   sentence reported Tier 2 only. Under a two-look design Tier 1 is the tier
   Look 1 exists for, and a power sentence that omitted it would omit the arm
   the amendment is about. This is an addition to a "verbatim" template and the
   referee may want it justified or reverted.

5. **The run seed 20260811 is re-used at both looks.** The alternative is a
   second, unregistered seed. I chose re-use so Look 2's draws are reproducible
   from the same pinned constant; a referee may prefer two declared seeds.

6. **The Look-1 freeze is the seal commit**, which is *not* a predictor-blind
   trigger event the way the Look-2 freeze is. §3.3's amendment block argues
   this is admissible because the Look-1 reachable verdict set is {positive,
   CONTINUE} at every n, so the freeze moment cannot select a verdict — only
   the power, which is reported. **This is the amendment's load-bearing
   argument against the G2 finding recurring at Look 1, and it should be
   attacked directly.**

---

## 5. What I found unusable, or had to work around

Nothing in either measurement report was unusable. Three things constrained
what could be written:

1. **Family power is not measurable from the grid** and the measurement says so
   in terms (`docs/SEQ_MEASUREMENTS.md` §5.1, §8): the two looks run on nested
   corpora and nothing simulates that dependence. So §7.4.4 states the type-I
   *bound* (which is unconditional) and explicitly refuses to state a family
   power, and §13.20 registers that refusal as a declared limitation. **A
   referee wanting a family power number cannot be given one without a new
   joint simulation.**

2. **No two-mechanism blend cell exists at n = 38**, so §8.4 rule 7's Look-1
   clause quotes the blend pick rate at n = 50 (0.6603) alongside the
   single-mechanism rate at n = 38 (0.9180). The mismatch in n is disclosed in
   the rule.

3. **The gate pick rate at n = 50 is measured twice** — 0.9443 (stack, 4000
   trials) and 0.9426 (this grid, 20,000). Both are quoted per G13; the
   template rounds to 94.3% because the grid is the higher-precision
   measurement, and revision 3's 94.4% was the stack's. Neither gates anything,
   but the change to a "verbatim" template's digits is disclosed in rule 7.

One further item is **not** a measurement problem but the referee should see
it: the seed collision. `prereq_3c_blend_eauc.py` (20260911) and
`prereq_3d_v2_ruler_primary.py` (20260912) collide with `seq_power_grid.py`'s
`primary|phys|n38` and `primary|phys|n40` cells. Two agents worked in parallel,
each checked the revision-3 inventory in which neither seed appeared, and
neither could see the other's choice. §14 discloses it explicitly, in the same
form as the existing 20260815 disclosure, and argues harmlessness on the ground
that the colliding scripts are different generators running different
procedures on different DGPs, that the grid cells were produced by
`seq_power_grid.py` and not by either prereq script, and that no number in the
document is a comparison *between* a colliding pair.

---

## 6. Not done, deliberately

- **No commit.** The working tree carries the amended document and this note.
- **No Appendix A.4.** Referee round 4 has not happened; the slot is named.
- **No Look 2, and no Look 1.** Look 1 runs after prerequisites 4, 6, 8, 9, 10
  and Lewis's read and status flip (§14).
- **`test_preregistered_v3.py` is still unwritten.** Revision 4 extends its
  registered contract (`--look`, per-look result files, the re-run refusal, the
  four α constants, `T2_NEGATIVE_MIN_N = 70`) but the script is prerequisite 8.
  *(Round 4: the constant is now **80**, and the contract gains a dirty-tree
  refusal, an α-ledger append before any statistic, and a row-13 hash check at
  Look 2.)*

---

# Addendum — referee round 4 fixes, applied 2026-08-13

Referee round 4 (`docs/REFEREE_v3_round4.md`) returned **1 BLOCKER, 5 MAJOR,
7 MINOR, 5 NOTE** (J1–J18) and the verdict **REVISE AND RESUBMIT** on J1 alone.
It found **no transcription error** in the 109 cells revision 4 quotes and
verified the blindness of all four new measurement scripts independently. Two
findings needed Lewis and were ruled on 2026-08-13 (J1, J6); the rest were
applied as the referee worded them. The document's own disposition table is
**Appendix A.4**; this addendum lists every edit made, in document order, so a
reader of the diff can see what moved.

## Every edit, in document order

| where | what changed | finding |
|---|---|---|
| frontmatter | status line: "round-4 fixes applied"; source line names round 4 and the two rulings | — |
| intro | new "What changed after referee round 4" block (four numbered items); item 4 of the revision-4 block marked superseded on the threshold | J1, J2, J3, J6 |
| §3.3 amendment block | the "cannot select a verdict" argument **struck** and restated tier by tier; re-grounded on the freeze-chooser's blindness; the discretionary power ranges printed as a table ([.6638, .9426] Tier 1, [.2221, .5429] Tier 2); the referee's optional seal-pinning remedy explicitly **not adopted**, by ruling | J2 |
| §3.3, new ruled block | **the Look-2 confirmatory evidence base frozen at the Look-1 seal** (frozen hunt list + `data/hunt_list_addendum_prelook1.json`; post-Look-1 targets excluded from `c` and reported as exploratory) and **the no-site-preferences rule registered verbatim** (no contact may name or prioritise sites; pre-declared order; per-ingestion disclosure; the Look-1 result file may not travel with an acquisition request). Remedy 2 (acquisition blind) refused, with the reason | J1 |
| §3.3 steering paragraph | scope stated exactly: the criterion is blind, the *steerer* is not after Look 1; this paragraph governs up to the Look-1 run, the ruled block governs afterwards | J1 |
| §3.3 clause 7 | the trigger-jump guard's constant restated as `events ≥ T2_NEGATIVE_MIN_N`; the installed hook's stricter 65 retained deliberately as a conservative superset rather than loosened to 80 | J6 (consequence) |
| §4 | **row 13 added**: `data/hunt_list_addendum_prelook1.json`, pinned in the seal commit; its known contents named (Possehl *Kulli* 1986; Qala'at / Barbar / Failaka via Højlund & Andersen 1994); a note that `data/alpha_ledger.json` is an output and cannot be verify-set | J1, J3 |
| §5.4 | first line amended to the true statement (family-wise per tier, per-look share, grid cells spend no α); value unchanged; the existing note kept as the conflict record | J7 |
| §7.2 | "which texture the threshold must hold on" **rewritten**: registered on **both** admissible arms, `T2_NEGATIVE_MIN_N = 80`, with the both-arms crossing table (primary .8534 ± .0025, pessimistic .8220 ± .0027 at n = 80, both locators); the reporting-vs-claiming distinction stated; the 70 reasoning retained as the primary-texture crossing record; the honest-summary sentence qualified | J6 |
| §7.3 | "Lewis **may** — exactly once — seal and run" → "Look 2 **runs** — exactly once"; the removal of discretion recorded with its reason. Clause 3 amended: adding targets is still permitted but a post-Look-1 addition cannot enter `c` | J10, J1 |
| §7.4.2 | the schedule stated as mechanical and governing; the confirmatory-`c` restriction cross-referenced | J10, J1 |
| §7.4.3 | reason **(iii) withdrawn** — at α = .04 the both-arms crossing is also n = 80, so the split no longer buys statability; the split stands on (i) and (ii) | J6 (reconciliation) |
| §7.4.4 | the validity paragraph rewritten to state the condition it depends on: the bound holds under any dependence **provided the Look-2 corpus is not selected using information from Look 1**, and the §3.3 clauses are cited as what secures it | J1 |
| §7.4.5 | the Look-1 α₁ table widened from 4 rows to **16** (all eight grid n, both textures), caption corrected, discretionary range stated, the "no Tier-2 crossing at α₁ anywhere on this grid" fact recorded | J13, J2 |
| §8.1 branch 0 | the re-run guard extended: dirty-tree refusal, α-ledger row written before any statistic, row-13 check at Look 2 | J3, J1 |
| §8.2 | T2-2 / T2-3 / T2-4 thresholds 70 → **80**; T2-2's justification restated on the both-arms crossing; T2-4's pessimistic disclosure now reports an arm that *reaches* the bar; "why the threshold moved" rewritten for two moves, the second a ruling not a measurement; the G12 paragraph's window [55, 69] → **[55, 79]** and "fifteen events" → "twenty-five"; the G11 failure-mode paragraph's `n ≥ 70` → `n ≥ 80`; the threshold comparison now names the confirmatory count | J6, J1 |
| §8.3 | "At Look 1 there is no Fail" → "**no Fail on branch 4**", with the contradiction recorded | J2 |
| §8.4 template L2 | gate pick rate **94.4%** restored with both artifacts quoted; the crossing sentence **rewritten for threshold 80** (n = 80 both arms with lower bounds .8484 / .8167; the n = 70 pair carried as the record of why 70 was refused; "at n below 80"); the alternate clause's trigger 70 → 80 | J8, J4, J6 |
| §8.4 rule 5 | disclosure restated for a both-arms threshold; a re-check of rule 5 against **both** templates recorded (L1 needs no clause) | J4 |
| §8.4 rule 7 | provenance paragraph corrected — revision 4's 94.3% breached rule 8's own promise; the pick-rate table's Look-2 row now carries both measurements | J8 |
| §9.1 | the false "the dashes are cells the grid did not measure" sentence **struck** and the five n = 70 cells filled in from fire counts; **trial count registered** (≥ 20,000 at α ≤ .01, ≥ 4,000 at α ≥ .02) with the SE reasoning; **cell set registered** (nearest size-grid n, both α, both textures, both tiers, bracketing per §8.4); the exact-binomial remedy recorded as considered and declined | J5 |
| §9.2 | the threshold sentence retargeted at n = 80; a pointer to §9.1's dashes correction | J6, J5 |
| §11.1 | the anchor's load-bearing chain now terminates at n = 80, with 70 and 65 named as the earlier readings | J6 |
| §11.4 cl.3 | a re-tune at either look must **re-locate the crossing** under the re-tuned texture; if the re-located crossing exceeds 80, **T2-4 is unavailable at that look** | J11 |
| §12.1 | the **α ledger registered as an append-only artifact** (schema, pre-statistic write, dirty-tree refusal, same-commit result + digest in the message, fourth hook check sequenced at prerequisite 8); **the three asymmetric termination cases registered** (a) descriptive computation with no α spent, (b) a Look-1 positive restated verbatim and never revisited, (c) Look 2 never running → terminal Look-1 report and lapsed α; the post-Look-1 acquisition disclosure | J3, J12, J1 |
| §13.18 | window [55, 69] → **[55, 79]**; the two moves attributed (five events to re-measurement, ten to the ruling); T2-4 recorded as unreachable on any realistic path, knowingly | J6 |
| §13.20 | the shared run seed disclosed as a deliberate choice that shares Monte Carlo error across the looks; the validity sentence carries J1's condition | J18, J1 |
| §14 | script contract gains the dirty-tree refusal, the α-ledger append, the row-13 check and the confirmatory-`c` construction; **`T2_NEGATIVE_MIN_N = 80`**; "on different DGPs" **struck** from the seed-collision argument and replaced by the true reasons; the seed constant cross-references §13.20; prerequisite 8 gains the fourth hook check; prerequisite 10 freezes the addendum; the Look-2 governance paragraph gains J10's mandatory schedule and J1's corpus filter | J3, J6, J9, J10, J18, J1 |
| Appendix A | preamble's superseded-row table updated (G12, G23, G24) and N5 / G32 listed as affected; **A.4 added** — the full J1–J18 disposition table | — |
| Appendix B item 3 | the α-ledger mechanism cross-referenced as what now stands between a post-seal author and the refused procedure | J3 |

## What I had to reconcile, rather than apply

1. **J4 against J6.** The referee's J4 remedy amended the n = 70 crossing
   sentence to add the pessimistic figure and an n = 80 clause. J6's ruling made
   80 the threshold, so applying J4 verbatim would have registered a sentence
   about a threshold that no longer exists. The sentence was **rewritten around
   the n = 80 cells**, with the n = 70 pair retained as the reason 70 was
   refused — which satisfies both findings, since every figure J4 required to
   appear does appear.
2. **J6 against §7.4.3's reason (iii).** The α split was justified partly on the
   ground that α₂ = .045 was the α on which the Tier-2 negative branch is
   statable at all — true when the threshold was located on the primary texture
   (crossing 80 at α = .04, 70 at α = .045). Under a both-arms threshold the
   crossing is **80 at both α**, so reason (iii) no longer separates the splits.
   The split is unchanged; reason (iii) is **withdrawn in place** rather than
   quietly re-worded.
3. **J8 against the referee's own wording.** The referee's remedy quoted
   **94.3%** with both measurements; the supervisor's fix brief instructed
   **94.4%** with both
   measurements, restoring the verbatim digit revision 4 changed. Rule 8 and G13
   require the disclosure of both, not a particular rounding, so both readings
   satisfy the rule; the divergence is named in A.4's J8 row.

## Found while applying, not in any finding

**§9.1's dashes.** Revision 4 wrote that the dashed cells in the §9.1 table
"are cells the grid did not measure at that (n, α) pair, not failures". That is
**false**: `seq_size_grid.py` measures every cell at all seven α, and
`data/seq_size_grid.json` carries a fire count for each. The five values are
now printed (Tier-1 n = 70 at .005 / .02 / .03 = .0049 / .0192 / .0285;
Tier-2 n = 70 at .02 / .03 = .0208 / .0309), all inside the band, and the
sentence is struck. Nothing was suppressed — the referee verified that
independently (J17) — but J5's registered cell set requires those cells to be
readable, and a registration may not describe its own artifact inaccurately.
The same dashes appear in §9.2's table and are flagged there as display
omissions rather than filled, since no false claim attached to them.

## Not done

- **No commit.** The working tree carries the amended document and this
  addendum.
- **No `hooks/pre-commit` edit.** §12.1 clause 4 describes the fourth check;
  writing it is the supervisor's, sequenced at prerequisite 8.
- **No `data/hunt_list_addendum_prelook1.json`.** The artifact's name, contents
  rule and freeze moment are registered (§4 row 13, §14 prerequisite 10); it is
  created in the seal commit.
- **No revision bump.** The document remains revision 4 with round-4 fixes
  applied. The `T2_NEGATIVE_MIN_N` move and the new §3.3 ruled block are
  substantive enough that a supervisor may prefer to call this revision 5; that
  is a labelling decision, deliberately left to Lewis.
