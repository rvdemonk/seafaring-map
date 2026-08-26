---
created: 2026-08-13
status: ROUND 3 FINDINGS
tags: [seafaring-map, preregistration, v3, referee, audit, blind, seal]
source: "Independent adversarial audit of docs/PREREGISTRATION_v3.md revision 3 (9fd2759) against docs/REFEREE_v3_round2.md (G1-G32), docs/REFEREE_v3_round1.md, docs/TIER2_RESCUE.md, the diff dfa7c5f..9fd2759, and the artifacts data/{coordinate_authority,g6_tier1_size,hunt_list_at_seal,event_ledger,sites,texture_quantile_retune,texture_k_sensitivity,tier2_rescue_*,power_*,calibration_report}.json plus the event_ledger.py / texture_*.py / g6_tier1_size.py / freeze_hunt_list.py / tier2_rescue_*.py sources and test_engine_identity.py"
purpose: Final pre-seal referee findings on pre-registration v3 revision 3
---

# Referee round 3: pre-registration v3, revision 3

Revision 3 implements the round-2 minimal set. I checked every claim in
Appendix A's round-2 column against the document text and, where numbers are
involved, against the artifacts, and **twenty-nine of the thirty-two round-2
findings verify exactly as the disposition table describes them**. The three
that do not verify cleanly are G1 (implemented, but the discharged pass is
joined to the rest of the design by a chain that is broken in one link — H1),
G20 (implemented, with a case the two new templates do not cover — H4) and G22
(implemented in words, with the number pair that justifies it mis-cited — H2).

All thirty-two SHA-256 values in §4 match the files on disk, including the six
that revision 3 changed or added. `test_engine_identity.py` exits 0. Every
count in §2 reproduces from the regenerated `data/event_ledger.json`, and the
ledger's `sha256_sites` now matches §4 row 6. The pooled 0.6347 ± 0.0046 over
11,000 trials recomputes to the digit from the four named cells, and each of
those four cells exists at the artifact path and key the document gives.

**The two new design decisions hold.** §3.3's freeze rule pins `n` to a
mechanically detectable, predictor-blind event, and I could find no reader of
`n` anywhere in §8 that still points at a moving corpus: §8's quantity list,
§8.2's threshold sentence, §8.4's filling rule 1, §8.1's `K`, §8.1 branch 0 and
§12.1 all name the frozen snapshot explicitly. The G11 resolution is coherent:
T2-3 and T2-4 gate on `CI_tier1`, §8.3's T2-4 sentence names that ruler in the
claim itself, the absence of a registered interval on the physics-specific
component is stated verbatim in the same sentence, and the refusal of the
residual-ruler bar is consistent with §6.1 at every place §6.1 is invoked.

What I did find is one structural gap that the round-2 remedies opened without
noticing (H1) and one recurrence of the G13 pattern — quoting the higher of two
measurements of the same cell, across artifacts, in favour of the claim being
made — in text that revision 3 rewrote in response to G22 (H2). Neither
invalidates anything. Both are fixable by a supervisor without another drafter
round.

**Verification method.** No site-vs-predictor statistic was computed.
`data/sites.json` was joined only to `data/segments.npz` (pure geometry),
`data/strata.json` (region labels) and `data/coordinate_authority.json`
(coordinates) to re-derive the ledger under both coordinate sets.
`data/prediction_vectors.json` was opened only to hash it.

---

## Summary

| severity | count |
|---|---|
| BLOCKER | 0 |
| MAJOR | 2 |
| MINOR | 7 |
| NOTE (sound, no action) | 4 |
| **total findings** | **13** |

---

## MAJOR

### H1 — MAJOR — §3.1, §3.2, §3.3 freeze rule, §7.1, `event_ledger.py:110–123`. The discharged coordinate pass is not wired to the artifact that now defines `n`.

G1 was discharged by executing the pass and pinning
`data/coordinate_authority.json` (144 clusters, `3d311c38…`, verified). G2 was
discharged by making `data/event_ledger.json` the object that freezes the
corpus and fixes `n` for every threshold in §8. Each remedy is right. Together
they leave the adopted coordinates outside the chain:

- `data/coordinate_authority.json` carries `adopted_lat` / `adopted_lon` per
  cluster. **`data/sites.json` was not updated by the pass** — its last commit
  is `37dcf96`, before the pass at `c64b0ac`, and its digest is unchanged at
  `b4e40581…`.
- `event_ledger.py` reads `c["lon"]`, `c["lat"]` from `data/sites.json`
  (lines 110–123) and never opens `data/coordinate_authority.json`. So the
  ledger — the artifact §3.3 elevates to the sole authority on `n`, and whose
  run is the freeze event — computes `n` from the **ingested** coordinates.
- §3.2 says `c` is defined by recomputation against the adopted coordinates
  (§14 prerequisite 6: "by direct haversine against the adopted coordinates in
  `data/coordinate_authority.json`"), written to
  `data/event_assignments.json`. So `n` (thresholds, grid lookup, `K`) and `c`
  (the statistic) are registered against two different coordinate sets.
- §7.1 compounds it: the trigger is to be evaluated "after the coordinate pass
  (§3.1) and the assignment re-verification (§3.2)", but the freeze event is a
  ledger run that consults neither, and §3.2's artifact is a seal artifact
  (§4 row 8, prerequisite 6) that lands after the freeze.

**Nothing is wrong today, and I verified that rather than assuming it.**
Recomputing the ledger under the adopted coordinates gives r15 35/21/32,
K = 14; **r30 38/23/34, K = 16**; r50 42/27/38, K = 20 — identical to the
committed ledger at every radius. The boundary trio moves by metres
(Khirsara 29.61614 km unchanged; Lothal 30.21852 → 30.21522; Surkotada
30.70387 → 30.70749) and the largest coordinate-induced distance change
anywhere in the corpus is 3.445 km, on inland Rojdi. §3.1's "38 events / 34
weight at r30 — unchanged" is **true**.

But it is true as an empirical coincidence of a shallow pass, cited to a
workorder manifest (`aa8205b`) rather than to an artifact — which is the F5 /
F9 / G3 failure class the document has now stamped out three times — and the
mechanism that is supposed to guarantee it cannot see the coordinates the
registration says define the count. Forward-looking, this is the live case:
§3.1 clause 5b exists precisely for a cluster ingested after the pass whose
**adopted** coordinate lands within 1 km of a radius line, and the ledger that
fires the freeze would evaluate that cluster at its **ingested** coordinate.

**Required** (supervisor-applicable, no drafter round):

1. Register in §3.3, as clause 6, that from the pass forward the coordinate
   used by `event_ledger.py` is the adopted coordinate in
   `data/coordinate_authority.json` where one exists — either by writing the
   adopted coordinates back into `data/sites.json` in the same commit (which
   clause 5 then forces a ledger re-run on), or by having the ledger read the
   authority file. Add the code change to §14 prerequisite 3 as item (f), to be
   discharged before the freeze; re-running the ledger now would move its
   digest and cascade into the two texture artifacts that pin
   `sha256_event_ledger`, which is a reason to sequence it at the freeze, not a
   reason to skip it.
2. Record the equivalence as a fact with a computation behind it, not as a
   manifest citation: the counts above are reproducible from
   `data/coordinate_authority.json` + `data/segments.npz` and belong in an
   artifact or, at minimum, in §3.1 with the recomputation named.
3. Resolve §7.1's ordering in one sentence: the trigger is evaluated on the
   ledger, and the ledger's own haversine recomputation is what §7.1 means by
   "after §3.2" (see H3).

### H2 — MAJOR — §11.3, closing paragraph. The number pair that justifies the pessimistic arm is mis-cited, and is the higher of two measurements of the same cell.

§11.3, rewritten in response to G22, ends:

> What makes it the pessimistic arm is the property that matters — **it costs
> power**: Tier-2 capped3 R0 at n = 50 reads **.603** there against **.644** at
> the primary texture (`data/power_075_n70_80.json`, `merged_by_texture`).

`merged_by_texture` does not contain .644. Its two n = 50 cells are
`mean_matched.50.tier2.capped3 = 0.603` and
`quantile_optimal.50.tier2.capped3 = **0.611**`, both at 1000 trials
(`trials: 1000`, seeds 20260813/20260815 per the artifact's own
`merged_note`). The .644 is `tier2_rescue_stack.json`'s
`R0_registered` at n = 50 — a different artifact, a different seed (20260904)
and four times the trials.

Two consequences:

- **The document's own G13 rule is broken in the text that answers G22.**
  §7.2's re-derivation states explicitly that 0.611 and 0.6438 are two
  measurements of the *identical* cell (R0, γ = 0, min-p, capped3, n = 50,
  Tier 2, primary texture) and pools them. §11.3 quotes one of the pair,
  without saying the other exists, and it is the one that makes the gap look
  larger. That is the pattern G13 was written about, recurring in new text.
- **On the like-for-like comparison the claim is much weaker than it reads.**
  Within `merged_by_texture` the gap at n = 50 is .603 against .611 —
  0.008, against a Monte Carlo SE of ≈ 0.0155 per cell and ≈ 0.022 on the
  difference. The pessimistic arm is *not* distinguishably lower in power at
  n = 50. It is lower at n = 55 (.635 vs .692) and n = 60 (.667 vs .745),
  where the gaps are real; it is **higher** at n = 65 (.761 vs .750); and
  lower again at 70 and 80. The arm assignment is defensible on the n = 55/60
  cells and on the artifact's own `verdict` (mean-matched reaches 0.80 at no
  n ≤ 80, quantile-optimal reaches it at 80), but not on the sentence as
  written.

Nothing decisional turns on which arm is labelled pessimistic — §7.2 and §8.4
quote the mean-matched row's own measured cells, which I verified are correct
— so this is a provenance and evidence-weight defect, not an arithmetic one.

**Required.** Replace the parenthetical with the like-for-like pair from the
named artifact (.603 against .611 at 1000 trials, difference inside noise),
state the stack's .644 beside it as the second measurement of that cell with
its trial count and the §7.2 pool, and justify the arm assignment on the cells
that carry it — n = 55 and n = 60 — and on the artifact's `verdict` field
rather than on the n = 50 pair.

---

## MINOR

### H3 — MINOR — §3.2, §7.1, §14 prerequisites 6 and 10. The recomputation that defines `c` is not tied to the frozen snapshot, and its ordering against the freeze is unstated.

§3.2 still reads "Before the corpus hash-pin, every cluster→segment assignment
is recomputed" and "Committed at seal: `data/event_assignments.json`". Under
the new freeze rule the corpus hash-pin happens at the freeze and the artifact
is pinned at seal, so the two halves of the sentence now name different
moments, and §3.2 nowhere says the recomputation runs against the frozen
snapshot. §3.3's freeze paragraph says it in terms ("ingestion after the freeze
… does not enter `c`"), so the intent is unambiguous — but §3.2 is the clause
that defines `c`, and it is the clause a run script will be written from.
**Required**: one clause in §3.2 stating that the recomputation is against the
§3.3 frozen snapshot, and one sentence resolving whether prerequisite 6
precedes prerequisite 10 (it must, if §7.1's "after §3.2" is to mean anything;
alternatively state that the ledger's own haversine recomputation discharges
§7.1's requirement and prerequisite 6 only re-commits it).

### H4 — MINOR — §8.4 rules 2–3, templates 2a and 3a. The two new templates are joint across both power arms, and the arms have different grids.

The primary arm is measured at n ∈ {45, 50, 55, 60, 65, 70}; the pessimistic
arm at n ∈ {50, 55, 60, 65, 70, 80}. Template 2a assumes both arms bracket;
template 3a assumes both arms are off-grid. For observed n in **46–49** the
primary arm brackets (2a) while the pessimistic arm is below its smallest cell
(3a), and both templates rewrite the same clause. That window is not
hypothetical: it is on the underpowered-seal path, and §7.2 quotes the
project's own ceiling estimate as ~42–52 raw events. G20's fix is right in
kind and one case short.
**Required**: state that rules 2 and 3 are applied **per arm**, so the primary
clause and the pessimistic clause each take their own template, with an example
of the mixed sentence given verbatim.

### H5 — MINOR — §8.2, first bullet. "on identical trials" is not true of the Tier-1 range it qualifies, and the retired texture is unflagged.

> Tier-2 specificity … is **.042 (R0) / .054 (R1)** at n = 55
> (`data/tier2_rescue_stack.json` …) … against a gate of 2α = 0.10 and against
> Tier 1's own geometry-only fire rate of **0.24–0.90 on identical trials**.

0.242–0.898 is the parent study's capped3 geometry range (`power_study_v3.json`,
seed 20260810, 15 matched cells) — a different study, a different seed, and the
**retired** (0.60, 0.50) texture. §9.2 states all of that correctly; §8.2's
echo of the same range does not, and "identical trials" reads as though it
qualified the stack cells quoted three lines above. The sentence survives
round 2 unchanged (G14 corrected §9.2's scope and lifted §8.2's range to match,
but not its provenance clause).
**Required**: name the artifact and flag the retired texture, and either drop
"on identical trials" or move it inside the parenthetical where it is true
(Tier 1 and Tier 2 are the same parent-study cells).

### H6 — MINOR — Appendix A.2, G11 row. The disposition overstates what the text does.

The row says "`CI` renamed **`CI_tier1`** at every use". It is not renamed at
every use: §8.1 branch 4 reads "the **upper** bound of `CI`", and §8.2's T2-2
reads "even if `CI` lies entirely below 0.75". Both are decisional. The
document is not ambiguous — §8's quantity list defines `CI` ≡ `CI_tier1` and
§8.1's bootstrap paragraph says "Branch 4 and §8.2 use `CI_tier1`" — so this is
a disposition-table accuracy defect, in the one table a future reader will use
to check the referee rounds were honoured.
**Required**: rename the two remaining uses, or soften the row to what was
done.

### H7 — MINOR — §14 command list, `texture_k_check.py:82–89`. Two pinned artifacts stop being reproducible the moment the corpus moves, by design, and §14 does not say so.

`load_anchor()` reads the r15 row and `ANCHOR_AT_TUNING` raises `SystemExit` on
any mismatch — correct, and exactly the drift tripwire G7 asked for. The
consequence is that after the freeze (n ≥ 55, so the r15 row has certainly
moved) both `texture_k_check.py` and `texture_quantile_retune.py` **refuse to
run**, and the two artifacts whose digests §4 pins cannot be regenerated by the
commands §14 lists. The substance is handled by §11.4's re-tune path; the
reproduction section is what is wrong.
**Required**: record in §14 that the two texture scripts reproduce only against
the anchor-era ledger (`8263541591968a95…`), that they refuse by design
afterwards, and that §11.4 clause 3 is the registered successor.

### H8 — MINOR — §3.1, pass results. The one boundary cluster that is *inside* the line kept the lowest authority tier, and the rules now freeze it there.

Of the three clusters within 1 km of r30, Surkotada and Lothal were upgraded to
tier (b) (Tata Institute / PRL date lists). **Khirsara — cluster 137, the
single event that gives the indus stratum its only event at r30, in by
0.38 km — remains tier (c)**, the ingested aggregator coordinate, because the
budget cap found no tier (a)/(b) source. So does Harappa (151). Overall 133 of
144 clusters remain at tier (c).

I want to be clear that this is not a defect in the pass: the depth bound was
uniform and fixed in advance, it cannot have selected on `n`, and the outcome
is the executor's budget rather than anyone's choice. It is a defect in
disclosure. §3.1 clause 4 forbids a corpus-wide re-pass and clause 5b governs
only ingestion-time passes, so a targeted deeper search on Khirsara is now
closed — correctly, since a single-cluster re-pass aimed at a boundary cluster
is precisely the forking path clause 4 exists to shut. The registration should
say that it has knowingly frozen the most `n`-relevant coordinate in the corpus
at the lowest authority tier, and that this is the price of closing the
re-pass door.
**Required**: two sentences in §3.1's disclosed-limit bullet naming Khirsara's
tier and the fact that clause 4 now precludes improving it.

### H9 — MINOR — §7.3 clause 4. "Sealed list" is left over from the pre-G10 wording.

Clause 1 now freezes the list on 2026-08-13, before the seal; clause 4 still
reads "every target on the **sealed** list". **Required**: "frozen list", to
match clause 1 and the artifact's own `exhaustion_rule`.

---

## NOTE — sound as audited, no action

- **H10 — the freeze is mechanical, with one residual degree of freedom that is
  disciplinary rather than registered.** The freeze fires on the first
  *committed* ledger satisfying both arms, and §3.3 clause 5 forces a ledger
  run in any commit touching `data/sites.json`, which is what makes the moment
  mechanical rather than chosen. Two residuals remain, and neither is
  outcome-correlated. First, **commit granularity**: batching several
  acquisitions into one commit can carry `n` from below 55 to 65 or above in a
  single step, which is the only remaining way a scheduling choice can make
  T2-4 reachable. Second, clause 5 has no enforcement — a commit that touches
  `sites.json` without re-running the ledger simply defers the freeze to a
  later, larger snapshot. Both are predictor-blind, and I can construct no
  channel by which either correlates with the result; a pre-commit hook and a
  one-source-per-commit convention would close them at zero cost, and I record
  them so the choice not to is deliberate.

- **H11 — the underpowered-seal path's freeze moment is discretionary and
  cannot select a verdict.** Under §7.3 the corpus freezes "at that moment",
  and the moment is Lewis's within the window the date and the exhaustion rule
  open. Because that path runs below the trigger, `n < 55 < 65`, T2-4 is
  unreachable at every point in the window, so the reachable verdict set is
  invariant to the choice. Only §8.4's power blanks move with it, and they are
  read from measured cells. Sound.

- **H12 — the discharged coordinate pass is structurally blind, as claimed.**
  `data/coordinate_authority.json` carries per-cluster
  `adopted_lat/lon`, `authority_tier`, `citation`, `original_form`,
  `previous_lat/lon`, `rejected_candidates` and `tiebreak_applied`, and
  **contains no distance, no segment index and no radius flag** of any kind. 10
  of 144 rows differ from the ingested value, 9 of them precision expansions,
  1 a real move (Rojdi, inland), 8 rejected candidates recorded, 2 tiebreaks
  applied — every figure §3.1 states. The blind therefore rests on the
  executor's ignorance *and* on an output shape that could not have carried the
  boundary information back. G1's option (c) is genuinely discharged.

- **H13 — the verification record.** All 32 SHA-256 values in §4 — 9 in the
  verify-set (rows 8, 10 and 12 are correctly marked *pinned at seal* /
  *conditional*), 13 in the power basis, 5 code, 5 measurement scripts — match
  the files on disk, including the six added or re-pinned by this revision. `test_engine_identity.py` PASSES
  (8 strata, 9980 rows). The §2 ledger table reproduces exactly, including the
  new `n_localities` 14/16/20 and the per-stratum r30 row. The pooled
  0.6347 ± 0.0046 over 11,000 recomputes exactly, as do the 1.5-SE and 1.3-SE
  statements around it, the three G13 pools (.6367 / .6889 / .0563), every SE
  in §7.2's table, G6's six size cells and their SEs, G14's four ranges and
  cell counts on both scopes, G15's transform cells, G22's eight texture
  means, G23's pick rates, G24's crossing interval, §5.2's and §5.3's gains,
  §5.4's score-function sweep, and the §7.2 oracle ceiling (.774 / .878).
  `g6_tier1_size.py` implements the registered procedure faithfully — shared
  draws through one `GammaEngine`, min-p at Tier 1, per-draw argmax
  recomputation at Tier 2, ties to betweenness. The G3 correction block in
  `docs/TIER2_RESCUE.md` §1.1 is present, dated, and correct, including the
  0.6395 attribution (`transform_sweep[2]` is log1p; its
  `ols|K2|raw|minp` cell is 0.6395). **Regression check: Appendix A.1 is
  byte-identical to revision 2's round-1 table except N5, which was
  strengthened to carry G12. No round-1 disposition was weakened.**

---

## What I could not fault

The G3 remedy is the model of what this process is for. Revision 3 did not
quietly replace three unsourced numbers with three sourced ones; it named each
of the three, said where the referee found the two that exist and what they
actually measure, said the third exists nowhere, re-derived the baseline over
the four cells that do exist **including the one revision 2 had omitted because
it was low**, stated the 1.3-SE disagreement between the two honest 4000-trial
runs rather than resolving it, and then went and wrote a correction block into
`docs/TIER2_RESCUE.md` that leaves the wrong paragraph standing on the ground
that "a correction that edits its own evidence is not a correction". That last
sentence is a better statement of the principle than anything in my own two
rounds.

G6 deserves a note of its own. The exactness argument in §5.2 predicted the
answer, the drafter measured it anyway on a fresh seed, and §9.1 now says why:
"an exact test that has never been run at its registered configuration is an
argument, not a tripwire." All six cells landed in band, which is the boring
outcome, and the measurement was still owed.

And §8.2 now contains a registration telling its reader, in the section that
defines its own verdicts, that at the sample size it expects, one of those
verdicts cannot occur. Revision 2 had all four facts and left them in four
sections.

---

## Verdict

**SEAL-READY WITH MINOR FIXES.**

No finding in this round touches the blindness of the design, the validity of
the null, the exactness of the statistic, the soundness of the gate, or the
integrity of the freeze. The two MAJOR findings are a broken link in an
artifact chain whose empirical output I verified as correct (H1) and a
mis-cited number pair in a justification (H2); the seven MINOR findings are
text. All nine are fixes a supervisor can apply directly, without returning the
document to a drafter:

1. **H1** — §3.3 gains a clause tying the ledger's coordinates to
   `data/coordinate_authority.json`; the code change becomes prerequisite 3(f),
   discharged before the freeze; the recomputed-under-adopted-coordinates
   equality (38/23/34, K = 16 at r30) is recorded with its computation rather
   than cited to a manifest.
2. **H2** — §11.3's closing parenthetical is restated on the like-for-like pair
   (.603 vs .611, 1000 trials, difference inside noise), with the stack's .644
   quoted beside it per §7.2's own pool, and the arm assignment rested on
   n = 55/60 and the artifact's `verdict` field.
3. **H3** — §3.2 names the frozen snapshot; the prerequisite 6 / 10 ordering is
   stated.
4. **H4** — §8.4 rules 2 and 3 are applied per arm, with the mixed sentence
   given verbatim.
5. **H5** — §8.2's Tier-1 geometry range names its artifact and flags the
   retired texture.
6. **H6** — the two remaining bare `CI`s are renamed, or A.2's G11 row is
   softened to match.
7. **H7** — §14 records that the two texture scripts refuse once the anchor
   row moves.
8. **H8** — §3.1 discloses that Khirsara is frozen at tier (c) and that
   clause 4 precludes improving it.
9. **H9** — §7.3 clause 4 says "frozen list".

With those applied, I have no remaining objection to the seal. The instrument
is sound, the registration around it is now tight, and — the thing that matters
most in a document of this kind — every place where it is weak, it says so
itself.
