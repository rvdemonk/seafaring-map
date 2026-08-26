---
created: 2026-08-11
revised: 2026-08-13
revision: 4
status: DRAFT (revision 4, referee round-4 fixes applied 2026-08-13) — implements referee rounds 1–4 in full and adds the two-look group-sequential amendment; NOT sealed; not binding until sealed at a commit
tags: [seafaring-map, preregistration, v3, events, capped3, event-auc, power, blind, group-sequential]
source: "Revision 3 drafted under workorder docs/workorders/prereg-v3-road/. Revision 4 drafted under workorder docs/workorders/prereg-v3-seal-and-run/. Inputs: revision 2 (dfa7c5f), revision 3 (b6ea1c3), docs/REFEREE_v3_round1.md (32 findings), docs/REFEREE_v3_round2.md (32 findings, G1–G32) and docs/REFEREE_v3_round3.md (H1–H13), Lewis's rulings of 2026-08-11 (F2/F13/F22), 2026-08-13 (the Tier-2 rescue package; the G1/G2/G3 blocker dispositions; the two-look group-sequential amendment and the refusal of run-wipe-rerun), docs/TIER2_RESCUE.md, docs/SEQ_MEASUREMENTS.md, docs/PREREQ_3CDE.md, and the measurement artifacts listed in §4. Round-4 fixes applied 2026-08-13 from docs/REFEREE_v3_round4.md (18 findings, J1–J18) under Lewis's rulings of 2026-08-13 on J1 and J6; disposition table at Appendix A.4"
purpose: Pre-register the event-level out-of-sample test of the corridor engine against the unspent radiocarbon record, before any site-vs-predictor statistic is computed
---

# Pre-registration v3: does maritime network position predict where Bronze Age dated activity actually is?

v2 (`docs/PREREGISTRATION_p3k14c.md`, sealed `669fef0`) ran once and
**POSTPONED** at 20 site-hosting segments against a threshold of 65. The
cascade stopped at step 1: **no predictor-vs-site statistic ever touched the
radiocarbon mask, and the record is therefore unspent.** The v2 fallback
(hand-compiled gazetteer) returned INCONCLUSIVE and *is* spent.

v3 is a **new instrument on the same unspent record**, not a re-run of v2 at
a friendlier bar. Its justification is a power argument constructed entirely
before unblinding: v2's binary segment-presence statistic collapses the
in-window dated clusters into binary segments and discards most of the
information; an event-level statistic recovers a substantial part of it. How
much it recovers is now measured rather than asserted, and the measurement is
less flattering than revision 1 believed — §7.2 states the whole of it. v2's
own threshold, frozen vectors and calibration report are **untouched** by this
document; the one v2-adjacent decision this document makes is recorded in
§12.3 and touches no sealed v2 text.

Design principle unchanged (Bennett 2024): **claim the weakest hypothesis
the evidence forces; test it strictly.**

**Blindness statement.** As of this draft, nobody and nothing has computed,
inspected, or estimated any relationship between the predictors and the
radiocarbon site record. Site *locations* have been seen — unavoidably, and
disclosed (§11) — but never their relationship to predictor values. No
target in `docs/DATA_HUNT.md` is ranked or annotated by a predictor value.
Every design number in this document comes from synthetic-world artifacts or
from predictor-free counts, and every one of them is now traceable to a
committed artifact with a seed and a trial count (§4).

**What changed in revision 2.** Revision 1 was audited by an independent
referee (`docs/REFEREE_v3_round1.md`: 3 BLOCKER, 21 MAJOR, 8 MINOR, 5 NOTE).
The referee could not find a design choice traceable to a predictor-vs-site
observation, and confirmed independently that no such observation exists. What
it did find was that the document's numbers did not reproduce from the
artifacts it named, and that several load-bearing quantities were
underdetermined. Revision 2 implements every finding or records the ruling
that supersedes it; **Appendix A is the finding-by-finding disposition table.**
Four substantive things moved:

1. **The trigger is now conjunctive**: `n_raw ≥ 55` **and** `Σ min(c,3) ≥ 50`
   at r30 (§7.1, ruled).
2. **The texture that carries the power basis was refuted and replaced.** The
   original DGP texture put the real record at the 8.4th percentile of its own
   sampling distribution. A registered admissibility convention now governs
   which textures may carry a power claim, the original is retired, and the
   power numbers fell substantially as a result (§7.2, §11).
3. **The Tier-2 procedure changed** to per-stratum standardisation plus
   Tier-1-gated mechanism selection ("R1"), adopted on synthetic evidence
   before the seal (§5), and **the Tier-2 branch structure is now asymmetric**
   (§8.2).
4. **The 0.80 fallback is deleted.** The minimum interesting effect is 0.75
   permanently; a stalled record may seal underpowered and say so with a
   number (§7.3).

**What changed in revision 3.** Revision 2 was audited by the same independent
referee (`docs/REFEREE_v3_round2.md`: 3 BLOCKER, 10 MAJOR, 13 MINOR, 6 NOTE,
numbered G1–G32). The referee re-derived every round-1 disposition, verified
twenty-two of the thirty-two as implemented to the digit, and confirmed a
second time that no design choice in this document is traceable to a
predictor-vs-site observation — including for the Tier-2 rescue package, whose
scripts it read in full. **Appendix A now carries both rounds.** What it broke
was the new text. Four things moved, three of them outside this document:

1. **The coordinate pass of §3.1 is discharged, not promised.** The referee
   showed that this document had published the boundary distances the pass's
   own blind was written to protect, so the blind could not bind for the three
   clusters that matter (G1). The pass was therefore executed **before the
   seal** by an agent that had never read this repository's documents, and
   `data/coordinate_authority.json` is pinned in §4 as a completed artifact.
   `n` was unchanged by it. §3.1 is rewritten around that fact and adds a
   no-discretion rule for boundary-adjacent clusters at ingestion time.
2. **The corpus snapshot the run consumes is pinned to a mechanically
   detectable moment** — the first `event_ledger.py` run whose output satisfies
   both arms of §7.1 (G2). `n` selects which verdicts are reachable, so leaving
   it to the scheduling of the remaining prerequisites was a registered
   one-shot test with an unregistered degree of freedom. §12.1, §8.1 branch 0,
   §8.2 and §8.4 are restated against the frozen snapshot.
3. **Three numbers in §7.2's baseline correction existed in no artifact and are
   deleted** (G3). The baseline is re-derived from the four cells that do
   exist, pooling to **0.6347 over 11,000 trials**, and the disagreement
   between the two 4000-trial measurements is stated rather than resolved by
   choosing one. `docs/TIER2_RESCUE.md` §1.1 carries a dated correction block.
4. **Two measurement gaps the referee found are closed**: Tier-1 *size* under
   the registered γ = 1 statistic is now measured at n = 50/55/65 and all six
   cells lie inside the tripwire band (G6, `data/g6_tier1_size.json`), and the
   texture anchor is now read from the ledger by committed code rather than
   typed into a script (G7). The hunt list is frozen (G10), the ledger is
   regenerated against the current corpus and now computes `K` (G8, G21).

**What changed in revision 4 — the two-look group-sequential amendment.**
Revision 3 closed referee round 3 as a seal-ready **one-shot** registration
(`b6ea1c3`). Lewis then ruled, on 2026-08-13, that he wants an early look at
the corpus the record holds now (38 events / 34 weight at r30) without
forfeiting the later shot at a fed corpus. A one-shot design cannot give him
that, and the honest form of what he wants is the planned interim analysis.
Revision 4 registers it. Six things move, and **nothing in §5 (the statistic),
§6.1 (the rulers and the 0.75 floor), §11 (the textures) or Appendix B's
existing refusals changes at all**:

1. **Two looks, with a per-tier Bonferroni α split, declared before either
   look** (§7.4, new). Tier 1 spends α₁ = .02 at Look 1 and α₂ = .03 at
   Look 2; Tier 2 spends α₁ = .005 and α₂ = .045. Each tier's family-wise
   total is exactly .05, unchanged. **No new α is spent anywhere.**
2. **A third verdict exists at Look 1: CONTINUE** (§8.1, §8.2, §8.3). A tier
   that fires at its Look-1 α terminates with a positive; a tier that does not
   fire returns CONTINUE, which is **explicitly uninformative** — not evidence
   of absence — by exactly the logic §8.2's T2-2 already applies one level
   down.
3. **The freeze machinery of §3.2 / §7.1 and the underpowered-seal machinery
   of §7.3 are RETARGETED to Look 2, not deleted.** The §7.1 conjunctive
   trigger and the 2027-06-30 date now schedule the *second* look. Look 1 runs
   against a corpus frozen at seal time (§3.3, amendment block).
4. **§8.2's Tier-2 negative threshold moves from n = 65 to n ≥ 70**, at
   Look 2 only, because the amendment's Look-2 α is .045 and the 80% crossing
   at .045 is n = 70 (`data/seq_power_grid.json`; §7.2 as amended). The
   sealed one-shot document's n = 65 crossing did not survive re-measurement
   at either α, and §7.2's "about 1.5 standard errors above 0.80" is corrected.
   **Superseded by the round-4 ruling on J6: the threshold is 80**, the
   smallest n at which the crossing is reached on *both* admissible texture
   arms. See the round-4 block below, §7.2 and §8.2.
5. **The tripwire band is registered at the split alphas** as [0.6α, 1.4α]
   (§9.1), which reproduces the registered [0.03, 0.07] exactly at α = .05.
6. **Seal prerequisites 3(a)–(e) are discharged** (§14), from
   `data/seq_power_grid.json`, `data/prereq_3c_blend_eauc.json`,
   `data/prereq_3d_v2_ruler_primary.json` and the amended
   `test_engine_identity.py`; 3(f) is sequenced at the Look-1 corpus freeze.

The refused alternative is recorded where refusals live: **run, wipe, and
re-run later as though the first run never happened** is refused in
Appendix B item 3, with its reasoning, so it cannot be re-proposed after a
disappointing Look 1.

**What changed after referee round 4.** Revision 4 was audited by the same
independent referee (`docs/REFEREE_v3_round4.md`: 1 BLOCKER, 5 MAJOR, 7 MINOR,
5 NOTE, numbered J1–J18), scoped to the sequential layer and the prerequisite
discharges. The referee recomputed all 109 quoted power, size and specificity
cells from raw fire counts and **found no transcription error**, and verified
independently that none of the four new measurement scripts opens
`data/sites.json`. What it found was a hole the amendment itself opened.
**Appendix A.4 is the finding-by-finding disposition table.** Four things move:

1. **The Look-2 confirmatory evidence base is frozen at the Look-1 seal**
   (J1, BLOCKER; §3.3, ruled). A two-look design creates an interval in which
   the analyst has seen the predictor-vs-site relationship *and the corpus is
   still being assembled*, and revision 4 governed that interval with nothing —
   falsifying the premise ("the steerer cannot see the outcome") on which §3.3's
   acquisition-steering disclosure, §7.1's stopping-rule argument and G2's
   freeze all rest. Registered: Look 2's `c` may contain only events from
   targets identified **before the Look-1 run**, and a binding
   no-site-preferences clause governs every post-Look-1 acquisition contact.
2. **§8.2's Tier-2 negative threshold moves again, from 70 to
   `T2_NEGATIVE_MIN_N = 80`** (J6, ruled). 70 was set on the primary texture by
   a precedent written for power *reports*, in the one branch where the
   threshold licenses a *negative claim*; 80 is the smallest n at which the
   0.80 crossing is reached on **both** admissible arms (pessimistic
   .8220 ± .0027 at n = 80, both locators). This makes T2-4 unreachable on any
   realistic path, which §13.18 books as a cost.
3. **The α ledger becomes an artifact rather than a sentence** (J3):
   append-only `data/alpha_ledger.json`, written before any statistic, a
   dirty-tree refusal, result file and ledger row committed together, and a
   fourth `hooks/pre-commit` check (§12.1, §14, Appendix B item 3).
4. **§3.3's admissibility argument for the Look-1 freeze is restated on its
   true ground** (J2): not "the freeze moment cannot select a verdict" — false
   at Tier 1, where branch 1's Fail is reachable — but the blindness of the
   party choosing it, with the power range that choice spans printed rather
   than concealed.

**This document is a DRAFT.** Nothing here binds until the status line flips
to BINDING and the commit hash of that flip is recorded as the seal.

---

## 1. Hypothesis

**H1 (weak, primary).** Coastal segments occupying strong *positions* in the
risk-adjusted synoptic sailing network — as through-points (betweenness) or
endpoints (access) — host **more dated Bronze Age activity** than coastal
geometry alone predicts and than region-level research intensity predicts.

**H0.** After controlling for region, spatial clustering, and coastal
geometry, the placement of dated activity is independent of physics-derived
network position.

Substantively identical to v2's H1. The change is in the *measure* of "dated
activity": v2 asked whether a segment hosts any dated site; v3 asks how many
dated events it hosts, with multiplicity capped (§5). The claim is
incremental by construction — each physics predictor is tested against its
**geometric twin**, the identical machinery on a physics-free graph with the
same edge support and weights `exp(−d/300 km)`. The mechanism split (transit
vs terminal) is not claimed; the mechanism the Tier-1 gate selects is reported
descriptively (§5, §8.1).

## 2. Unit of evidence: the event

An **event** is a dated coordinate cluster satisfying all of:

1. **Dedup key.** Coordinates rounded to 3 decimals, single-linkage
   clustering at 1 km; the union of dates at a cluster is one cluster. This
   is v2's key, unchanged.
2. **Window.** At least one date whose 95% HPD calibrated interval
   intersects **5500–3500 cal BP**. Calibration: IntCal20 (terrestrial),
   Marine20 with ΔR from the nearest Marine Reservoir Database point at
   calib.org for marine samples; unrecorded material is treated as
   terrestrial and counted. ΔR ± its stated uncertainty is a sensitivity
   axis (§10), never the primary.
3. **Assignment.** The cluster is assigned to the **nearest** of the 499
   segment midpoints by haversine distance (earth radius 6371.0088 km). It is
   an event at radius r iff that nearest-midpoint distance ≤ r. **r30 is
   primary**; r15 and r50 are sensitivity axes.

Note the deliberate divergence from v2. v2's inclusion filter was distance to
the *paleo-coastline geometry* with assignment to the nearest midpoint at any
distance; v3's filter is the *nearest-midpoint distance itself*. The two rules
light different segment sets and **neither number may be quoted for the
other test.** At the corpus snapshot of §3.3 (`data/event_ledger.json`,
corpus SHA-256 `b4e40581…`, compiled 2026-08-13): v2's stored r30 mask lights
**25** segments; the v3 rule occupies **23**. Both figures are regenerated
from the ledger and are not typed by hand (F4, F29). v3's rule is chosen
because the event statistic weights segments by their own event counts, so an
event assigned to a segment 700 km away would be a pure error term; the v2
rule tolerated that because presence was binary and the mask was built from
coastline proximity.

The count vector is `c ∈ Z^499`, `c_j` = number of events whose nearest
segment is `j` at the operative radius. `n = Σ_j c_j`.

**The live record, from the ledger and only from the ledger.** Every count in
this document is regenerated from `data/event_ledger.json`, written by the
predictor-free `event_ledger.py`. No count is typed by hand into this
document, into `docs/DATA_HUNT.md`, or into any power-study prose (F4).

| radius | events `n` | occupied segments | `Σ min(c,3)` | count profile | adjacencies | max run | localities `K` |
|---|---|---|---|---|---|---|---|
| r15 | 35 | 21 | 32 | [5,4,3,3,2,2,2,1×14] | 7 | 5 | 14 |
| **r30 (primary)** | **38** | **23** | **34** | **[5,4,4,3,2,2,2,1×16]** | **7** | **5** | **16** |
| r50 | 42 | 27 | 38 | [5,4,4,3,2,2,2,1×20] | 7 | 5 | 20 |

Per-stratum at r30: gulf_head 2, gulf_arabia 10, gulf_iran **0**,
oman_peninsula 19, s_arabia 3, makran **0**, indus 1, gujarat 3.

The locality count `K` is the quantity §8.1's bootstrap resamples and §8.4's
power sentence must report. It was previously derivable by a reader (occupied
segments minus adjacencies, since a run of length L contributes L−1
adjacencies) but computed by nothing; it is now computed by `event_ledger.py`
and carried in the ledger as `n_localities`, together with the full locality
table — stratum, segment ids and event count per locality (G21). Deriving it
by hand in a report is exactly the prose-sourced number §8.4 rule 4 forbids.

A trap for the next reader, recorded because it is invisible on inspection:
today's **r15** row (35 / 21 / 32, profile [5,4,3,3,2,2,2,1×14]) is
numerically identical on all four statistics to the **r30** row as it stood
before the three ingestions of 2026-08-11 (Dholavira, Ras al-Hadd HD-1,
Kalba). A radius mislabel between those two rows would not be detectable from
the numbers. Wherever this document quotes a texture statistic, the radius is
named explicitly.

## 3. Evidence base

**The unspent radiocarbon record only**: the Amendment-1 corpus produced by
`sites_pipeline.py` from the p3k14c ∪ XRONOS union plus provenance-tracked
ingested print/journal dates, at whatever count it holds at seal. Amendment 1
(`19e17ee`, reproduced at the foot of `docs/PREREGISTRATION_p3k14c.md`) is
incorporated here **by reference and in full**: per-date source provenance,
double-entry verification of every OCR-extracted date against its source
image, identical pipeline filters and calibration, and the rule that counting
is free while any statistic on real site-vs-predictor data is not.

**The gazetteer is excluded, and the exclusion is the point.** Union with the
frozen gazetteer would reach the trigger far sooner and satisfy it easily. It
is nevertheless forbidden as v3 evidence, at any weight, in any capacity: the
v2 fallback test **ran** on the gazetteer and its relationship to the
predictors is known (Tier-2 grid-median rbc **+0.254**,
`docs/REPORT_p3k14c.md`). Folding a known-positive dataset into a
confirmatory evidence base is cherry-picking regardless of how it is
described. The gazetteer may appear in v3 reporting only as an explicitly
labelled exploratory comparison, never in the cascade.

### 3.1 Coordinate authority — the one-pass rule, discharged

Coordinate precision is a live lever on `n`. Recomputed from the snapshot,
three in-window clusters sit within 1 km of the r30 line: Khirsara
(cluster 137, segment 145, **29.62 km**, in); Lothal (cluster 148, segment 72,
**30.22 km**, out); Surkotada (cluster 142, segment 128, **30.70 km**, out).
Better coordinates could move existing clusters across the line with no new
dates at all. Revising coordinates only for sites currently just outside the
line, and stopping when the count improves, is a garden-of-forking-paths move
that selects on `n` even though no predictor is involved.

**The pass has been executed. It is a fact, not a promise** (G1, option (c)).
Revision 2 registered a mechanical blind — distances and in/out flags withheld
from the executor — three paragraphs *below* the paragraph that published
those very distances for the only three clusters where they can change `n`.
The referee's finding is correct and cannot be repaired by re-reading:
information published in a committed, hash-pinned document cannot be un-known
by anyone who has read it, so the blind bound only where nothing was at stake.

Lewis therefore ruled on 2026-08-13 that the pass be discharged **before the
seal**, by an agent that had never read this repository's documents. It was:

- **Executor**: `claude-agent coord-pass`, 2026-08-13, working from
  `data/sites.json` and published sources only. It did not read this
  document, `docs/REFEREE_v3_round*.md`, `docs/DATA_HUNT.md` or
  `docs/TIER2_RESCUE.md`; it did not load `data/prediction_vectors.json` or
  import `load_predictors`; and **it computed no distance to any segment
  midpoint and no in/out flag at any radius**. The blind of clause 5 was
  therefore real for this pass, because the executing party did not hold the
  information this document had published.
- **Output**: `data/coordinate_authority.json`, 144 clusters, SHA-256
  `3d311c387c88765c31c78886ac8404ed54a11986477813e98be874d3b8817820`, pinned
  in §4 as row 7, a **completed** artifact.
- **Result**: 10 of 144 adopted coordinates differ from the ingested value.
  **Nine of the ten are decimal-precision expansions** — the same
  degree-and-minute reading carried to full precision (Lothal 22.5167 →
  22.51667; Surkotada 23.6167 → 23.61667; Ras al-Hadd HD-1 to six places from
  a stated DMS reading, and so on). **One is a real move**: Rojdi (clusters
  143 and 145) from 21.85, 70.85 to 21.86667, 70.91667, on the tiebreak of
  clause 1, and Rojdi is inland. Malvan's single rejected candidate was a
  homonymous Maharashtra locality 560 km away, recorded and refused.
- **Consequence for `n`, recomputed after the pass**: **38 events / 34 weight
  at r30 — unchanged**, and this equality is recorded as a computation, not a
  citation (H1): `coord_pass_equivalence.py` recomputes the full ledger from
  both coordinate sets — ingested (`data/sites.json`) and adopted
  (`data/coordinate_authority.json`) — and compares cell by cell.
  `data/coord_pass_equivalence.json`: identical at every radius
  (r15 35/21/32, r30 38/23/34, r50 42/27/38), zero segment-assignment
  changes, zero radius-membership flips, maximum coordinate displacement
  7.13 km (Rojdi, inland). Clause 3's "the count is accepted wherever it
  lands" was not tested by this pass because the pass moved nothing across a
  radius line. That is the outcome, not a claim about what the rule would
  have done.
- **Disclosed limit on the pass's depth.** The search was budget-capped at
  roughly two to three source searches per cluster. Where no tier (a) or (b)
  source was located inside that budget, the ingested aggregator coordinate
  stands at tier (c) and the citation field says so verbatim. A deeper pass
  would find more tier-(a) coordinates; this one is exhaustive in **coverage**
  (every cluster passed, in cluster-id order) and bounded in **depth**. The
  bound is uniform across clusters and was fixed before the pass ran, so it
  does not select on `n`; it is recorded here because a reader must be able to
  see what "the highest available authority" meant in practice. The sharpest
  instance is disclosed by name (H8): **Khirsara — cluster 137, the single
  event carrying the indus stratum at r30, inside the line by 0.38 km —
  remains at tier (c)**, the ingested aggregator coordinate, because the
  budget found no higher-tier source; and clause 4's ban on re-passes now
  **precludes improving it**, since a targeted deeper search on a boundary
  cluster is precisely the forking path clause 4 exists to shut. The
  registration knowingly freezes the most `n`-relevant coordinate in the
  corpus at the lowest authority tier; that is the price of closing the
  re-pass door, and it is paid in the open.

The registered rule below governed that pass and continues to govern
ingestion-time passes for clusters ingested after it.

Registered rule:

1. **Declared authority hierarchy**, highest first:
   (a) the primary excavation report or the peer-reviewed publication
   reporting the excavation; (b) *Indian Archaeology — A Review* or the
   equivalent national survey notice; (c) the coordinate as ingested from
   p3k14c / XRONOS; (d) a general gazetteer (GeoNames, Wikidata) as last
   resort. Where two sources of equal rank disagree, the tiebreak is
   **stated coordinate precision first** — an explicit GPS reading, or more
   significant decimal places, wins — and **later publication second**
   (F28). Both candidate coordinates are recorded in the output artifact
   whatever the outcome, so the choice is auditable after the fact (F16c).
2. **One pass, corpus-wide, before the trigger is evaluated.** Every cluster
   in the corpus is passed through the hierarchy exactly once, in cluster-id
   order. No cluster is exempted because "its coordinate is already good".
   The pass may not be ordered, filtered, or prioritised by distance to any
   radius boundary. **Discharged 2026-08-13**, as recorded above.
3. **The count is accepted wherever it lands, up or down.** If the pass
   pushes the count below the trigger, the seal does not happen and the hunt
   continues. If it pushes the count above, that is the count.
4. **Coordinates adopted in pass 1 are frozen for those clusters. There is no
   corpus-wide re-pass, ever** (F15). Newly ingested clusters receive their
   own single pass **at ingestion time**, under the same hierarchy, recorded
   in the same artifact with the ingestion date. Revision 1's clause
   permitting a re-pass "if new dates are ingested afterwards" is deleted: the
   hunt ingests continuously by design, so that clause made the whole pass
   re-runnable at the cost of one date, which is the forking path this section
   exists to close. If a genuine authority error in a frozen coordinate is
   later discovered, it is corrected, disclosed as a **named exception** in
   `data/coordinate_authority.json`, and the correction together with its
   consequence for `n` is reported in the run output whatever the verdict.
5. **Executor and mechanical blind** (F16, as corrected by G1). The pass is
   executed by a Claude agent under Lewis's review. The executing process
   **does not load `data/prediction_vectors.json`** and does not import
   `load_predictors`. Further, the pass is blind to the boundary:
   distance-to-nearest-midpoint and the r15/r30/r50 in/out flags are **not
   computed, not displayed, and not available** to the executor for any
   cluster until `data/coordinate_authority.json` is committed and hashed.
   §3.2's assignment recomputation runs strictly afterwards, against the
   committed file.

   Revision 2 closed this clause with the sentence "A prohibition on intent is
   not a blind; this is." **That sentence is struck.** It was false as this
   document stood: §3.1's own opening, §13.13, §2's ledger table and §11's
   texture discussion together published the boundary distances and segment
   ids for exactly the three clusters the blind existed to protect, so for
   those clusters the clause was a prohibition on intent and nothing more. The
   corpus-wide pass of clause 2 was discharged under a genuine blind only
   because it was handed to a party that had not read those sections
   (above). For every future pass the correct statement is the weaker and true
   one: **the blind binds to the extent that the executing party has not read
   this document, and clause 5b governs the case where it has.**

   **5b — No-discretion rule for boundary-adjacent clusters** (G1, option (a),
   registered alongside the discharged pass). For any cluster passed at
   **ingestion time** under clause 4 whose adopted or candidate coordinate
   places it within **1 km of any of the r15/r30/r50 lines**, discretion is
   removed rather than blinded, because a blind cannot be guaranteed for an
   executor who may have read this document:

   - the adopted coordinate is taken from the **single highest available
     authority tier** by the mechanical hierarchy of clause 1, with **no
     tiebreak discretion**;
   - **if two sources of the equal top tier disagree**, and the precision
     tiebreak does not separate them mechanically, **the pass fails for that
     cluster**. The failure is recorded in
     `data/coordinate_authority.json`, both candidates are carried, and
     **`n` is reported both ways in the run output**, with the verdict
     evaluated at the coordinate that yields the *smaller* `n` and the
     alternative reported beside it;
   - the boundary-adjacency test is applied by §3.2's recomputation **after**
     the coordinate is adopted, never before, so it cannot order or steer the
     search.
6. **Output committed**: `data/coordinate_authority.json` — one row per
   cluster giving cluster id, site name, adopted coordinate, authority tier,
   citation, the coordinate's original stated form (DMS or decimal), every
   rejected candidate coordinate with its source and tier, the previous
   coordinate, and whether a tiebreak was applied. **Committed and hash-pinned
   2026-08-13** (§4 row 7). Clusters ingested after that date are appended by
   their clause 4 ingestion-time pass, under clause 5b, and the file is
   re-pinned at seal.

Rationale for one pass rather than "leave coordinates alone": leaving them
alone is not neutral, because the ingested coordinates are themselves a
mixture of authorities of unknown quality. A single declared, exhaustive,
outcome-blind pass is the only version that neither selects on `n` nor bakes
in whatever bias the aggregator coordinates carry.

### 3.2 Corpus integrity at seal — mandatory re-verification

Registered rule: **the `segment` field stored on clusters in `data/sites.json`
is advisory and may not be used by the test.** Before the corpus hash-pin,
every cluster→segment assignment is recomputed by direct haversine against
the midpoints in `data/segments.npz`, and the recomputation — not the stored
field — defines `c`. **The recomputation runs against the §3.3 frozen
snapshot** (H3): the clusters it assigns are the frozen ledger's clusters, at
the coordinates §3.3 clause 6 prescribes, and nothing ingested after the
freeze enters it. Ordering resolved in one sentence: **the freeze-firing
ledger run's own haversine recomputation is what §7.1 means by "after
§3.2"** — `event_ledger.py` recomputes every assignment from coordinates on
every run and never reads the stored field — and §14 prerequisite 6 does not
precede the freeze; it re-commits that same recomputation as
`data/event_assignments.json` for the seal record.

**The rule's justification, corrected (F5).** Revision 1 justified this rule
by asserting that the stored field is "unreliable for merged or
coordinate-collided clusters (cluster 148, Harappa, is stored against segment
131 at 705 km)". That sentence was wrong and is withdrawn. Recomputed against
the snapshot: cluster 148 is **Lothal**, stored against segment 72 at 30.22 km,
and recomputation agrees. Across all **75** in-window clusters, stored-versus-
recomputed nearest-segment mismatches: **0 of 75**; maximum
|stored − recomputed| distance **0.868 km** (`stored_field_check` in
`data/event_ledger.json`). The stored field is currently entirely reliable.

For the record, the origin of the false claim is identifiable and is itself
worth keeping: **Harappa is cluster 151, stored against segment 131 at
706.14 km** — a real and correct assignment of an inland site to its nearest
coastal midpoint, misattributed in revision 1 to cluster 148. What the example
actually demonstrates is not an unreliable field but why §2's radius filter
exists: without it, Harappa would carry weight on a segment 706 km away.

The rule stands on its own footing rather than on a defect: the stored field
is *derived*, no hash guards it, recomputation costs nothing, and a one-shot
test must not depend on a field nothing verifies.

Committed at seal: `data/event_assignments.json`, one row per in-window
cluster giving cluster id, adopted coordinate, nearest segment index,
haversine distance in km, and in/out flags at r15/r30/r50; plus the SHA-256 of
`data/sites.json`, of `data/coordinate_authority.json`, and of the assignment
table itself. The run refuses to start if any hash in the §4 verify-set does
not match the sealed value, in the same spirit as `load_predictors()`'s
stale-vector guard.

### 3.3 Corpus snapshot and the drafting-window rule

Revision 1 was written while the corpus moved under it: three events were
ingested between the power study and the draft (Dholavira `0dc283f`, Ras
al-Hadd HD-1 `c52fb48`, Kalba `d347428`), and the draft quoted a pre-ingestion
state throughout. That is the concrete cost of an unregulated drafting window
(F21).

Registered rule, in force from the opening of referee round 1 until the seal:

1. **Every design number in this registration is derived from a single
   hash-pinned corpus snapshot**, named in §4 and committed alongside this
   document. Design numbers do not move when the corpus moves.
2. **Ingestion continues freely** under Amendment 1 and is tracked only in
   `docs/DATA_HUNT.md` and in `data/event_ledger.json`. Counting is free; it
   does not spend the record.
3. **Any design change made in response to an observed ingestion is logged**
   with the date, the observation, and the change. §7.1's ruling record is the
   template and the first instance; from here it is the rule.
4. At seal, `event_ledger.py` is re-run, the ledger is re-committed against
   the sealed corpus, and every count in this document, in
   `docs/DATA_HUNT.md` and in `docs/POWER_STUDY_v3.md` is regenerated from it.
5. **Any commit that touches `data/sites.json` re-runs `event_ledger.py` in
   the same commit** (G8). Clause 1 is only self-enforcing in this form.
   Revision 2 quoted two different corpus hashes for "the snapshot": §2 named
   `bec235b0…`, the corpus the ledger had been written against, while §4 row 6
   named `b4e40581…`, the corpus on disk. Commit `37dcf96` had modified
   `data/sites.json` without regenerating the ledger. The counts had not in
   fact moved — the referee recomputed the entire ledger against the current
   corpus and reproduced every figure — but the artifact chain that is
   supposed to *guarantee* they had not was broken, which is the only thing
   clause 1 is for. The ledger has been regenerated (`data/event_ledger.json`,
   SHA-256 `82635415…`, `sha256_sites` `b4e40581…`, compiled 2026-08-13) and
   §2 and §4 now name one corpus. **Enforced mechanically since 2026-08-13**
   (closing round-3 H10's second residual, on Lewis's instruction):
   `hooks/pre-commit` blocks any commit that stages `data/sites.json` without
   a regenerated `data/event_ledger.json` whose `sha256_sites` matches the
   staged corpus byte-for-byte. Installed via `git config core.hooksPath
   hooks`; a fresh clone must re-run that one command, which is recorded here
   because local git config does not travel with the repository.
6. **From the discharged pass forward, the coordinate that defines `n` and
   `c` is the adopted coordinate** (H1). `event_ledger.py` currently reads
   `data/sites.json`'s ingested coordinates and does not open
   `data/coordinate_authority.json`; today that is harmless —
   `data/coord_pass_equivalence.json` records, by computation, that the two
   coordinate sets give an identical ledger at every radius, cell by cell —
   but the case clause 5b of §3.1 exists for is a post-pass ingestion whose
   *adopted* coordinate sits within reach of a radius line, and the
   freeze-firing ledger must see that cluster at its adopted coordinate.
   Registered: before the freeze, `event_ledger.py` is amended to use the
   adopted coordinate from `data/coordinate_authority.json` wherever one
   exists (§14 prerequisite 3(f)); the amendment is sequenced at the freeze
   rather than now because re-running the ledger moves its digest and
   cascades into the two texture artifacts that pin `sha256_event_ledger`
   (§14 records this). Until 3(f) is discharged, any ingestion-time pass
   under §3.1 clause 4 that adopts a coordinate differing from the ingested
   one re-runs `coord_pass_equivalence.py` in the same commit, and a
   non-identical result blocks the freeze until 3(f) lands. This interim
   guard is likewise enforced by `hooks/pre-commit`: staging
   `data/coordinate_authority.json` requires a re-run
   `data/coord_pass_equivalence.json` whose input hash matches the staged
   authority file and which reports `identical_at_every_radius: true`.
7. **One source per commit** (closing round-3 H10's first residual, on
   Lewis's instruction, 2026-08-13). Each ingestion commit carries the dates
   of a single publication or archive source, so the freeze-firing snapshot
   is reached in small steps rather than chosen by batching. The convention
   is behavioural — sources are not machine-identifiable in
   `data/sites.json` — but the one channel through which granularity could
   touch a verdict is closed mechanically: `hooks/pre-commit` blocks any
   single commit that carries the r30 board from below the freeze trigger
   (`events ≥ 55` and `weight_capped3 ≥ 50`) to `events ≥ 65` in one step,
   the jump that could make T2-4 reachable by a scheduling choice (§8.2, G12).

   *Amended 2026-08-13, round 4 — the constant the guard is calibrated
   against has moved and the installed hook has not.* Under J6's ruling
   `T2_NEGATIVE_MIN_N = 80` (§8.2, §14), so the jump that could now make T2-4
   reachable by batching is one carrying the board to `events ≥ 80`, not
   `≥ 65`. **The installed hook's 65 is retained deliberately and is not
   loosened**: it blocks a strict superset of the commits the registered
   condition requires blocking, so it remains correct as an enforcement of this
   clause and is conservative in the only direction that matters. The
   registered condition is stated in terms of the constant —
   `events ≥ T2_NEGATIVE_MIN_N` — so that it tracks §8.2 if this document is
   ever amended again before sealing.

**The frozen snapshot: which corpus the run consumes** (G2)
**[RULED — Lewis, 2026-08-13, adopting the referee's remedy 1–3]**.

Revision 2 gave three different answers to "which corpus does the test run
against?" — §12.1 said the corpus at the first moment the trigger fires, §14
prerequisite 10 put the trigger strictly before the seal, and §4 row 6 pinned
the corpus at seal, with §3.3 clause 2 letting ingestion continue throughout.
Between the trigger firing and the seal lies an unbounded interval containing
eight other prerequisites. Ordinarily an unpinned `n` would be a minor defect.
Here it is not, because revision 2 made `n` **decisional**: §8.2's T2-2 routes
every Tier-2 non-rejection to INCONCLUSIVE below `n = 65`, so whether the run
happens at 55 or at 65 decides whether a Tier-2 negative verdict exists at
all, and §8.4's power blanks are filled from grids indexed by `n`. That choice
would otherwise be made by whoever decides when to stop discharging
prerequisites. It is predictor-blind, and the referee could construct no
channel by which it correlates with the outcome — but a registered one-shot
test must not leave the reachable verdict set to an unregistered scheduling
decision.

Registered:

> **The corpus freezes at the first `event_ledger.py` run whose committed
> output satisfies both arms of §7.1** (`n_raw ≥ 55` and `Σ min(c_j,3) ≥ 50`
> at r30). That is a predictor-blind, date-stamped, mechanically detectable
> event. **That ledger's `sha256_sites` becomes §4 row 6 and the ledger's own
> SHA-256 becomes §4 row 9**, and `n` for every purpose in §8 — T2-2's and
> T2-3's and T2-4's threshold comparisons, §8.4's grid lookup, the bootstrap's
> `K` — is **that snapshot's `n`**, not the count at seal and not the count at
> the moment of the run.

Ingestion after the freeze continues under clause 2 and is tracked in
`docs/DATA_HUNT.md` and in later ledger runs, but **does not enter `c`**. The
remaining seal prerequisites are then discharged against a fixed object, and
§8.1's branch 0 re-checks the frozen snapshot's hash rather than re-evaluating
the trigger on a moving corpus. The coordinate pass of §3.1 precedes the
freeze; ingestion-time passes under clause 4 that land after it move nothing
in `c`.

**AMENDED 2026-08-13 — two freezes, one per look** **[RULED — Lewis,
2026-08-13, the two-look amendment; see §7.4]**.

The ruled block above is **retargeted, not deleted**. Under the two-look
schedule of §7.4 there are two runs and therefore two frozen snapshots, and
the machinery above governs the second one:

> **Look-2 freeze — the block above, unchanged in every particular.** The
> corpus freezes for Look 2 at the first `event_ledger.py` run whose committed
> output satisfies both arms of §7.1 (`n_raw ≥ 55` **and** `Σ min(c_j,3) ≥ 50`
> at r30), or at the moment §7.3's underpowered-seal option is exercised.
>
> **Look-1 freeze — registered here.** The corpus freezes for Look 1 at the
> `event_ledger.py` run committed **at the seal**, i.e. the last ledger
> committed before the status line flips to BINDING. **The exact Look-1 `n` is
> therefore fixed by the freeze commit and is not fixed by this document**:
> ingestion continues freely under clause 2 until that commit, and finds that
> land before it ride along. At the last committed ledger the live board
> reads **41 events / 36 weight at r30** (`a3c7bcb`; §2's table stays at the
> design snapshot per clause 1 and regenerates at the seal per clause 4), so
> the Look-1 `n` is 41 unless the hunt moves it before the seal. Every power
> figure quoted for Look 1 in §7.4 and §8.4 is quoted **from whichever
> measured cells §8.4's filling rules select at the frozen `n`** (at n = 41,
> rule 2 brackets with the n = 40 and n = 50 cells via template 2a), which is
> what makes the sentence fillable whatever the freeze commit delivers (J21).

Two consequences, both registered. **First**, the Look-1 freeze is *not* a
predictor-blind trigger event the way the Look-2 freeze is — it is the seal
itself, chosen by Lewis.

**Why that is admissible — restated on its true ground**
**[AMENDED 2026-08-13, round 4, adopting J2's remedy 1–3].** Revision 4
admitted the Look-1 freeze on the ground that "at Look 1 the reachable verdict
set is *positive or CONTINUE* at every `n` the corpus can hold, so the choice
of freeze moment cannot select a verdict. It selects only the power." **That
argument is false as stated, and it is struck.** It is an argument about
Tier 2 offered as an argument about the design, and its citation is §8.2,
which is the Tier-2 branch. Stated tier by tier, which is how it must be
stated:

- **At Tier 2** the Look-1 reachable verdict set is **{positive, CONTINUE}**
  (§8.2), and the freeze moment genuinely cannot select a verdict there.
- **At Tier 1** it is **{Fail on branch 1, Pass, Inconclusive on branch 3,
  CONTINUE}** (§8.1, §8.3). Branch 1 fires on a grid-median Tier-1 eAUC ≤ 0.5
  and returns **Fail** — a negative verdict about the engine, reachable at
  Look 1, and a function of the data and therefore of which corpus the freeze
  captures. What is true at Tier 1 is the weaker and still useful proposition
  that **the only *non-firing* Look-1 Tier-1 outcome is CONTINUE**, because
  branches 2 and 3 both require `p_1 < α₁` and branch 1 is a sanity gate
  evaluated before any p-value.

**The ground the registration relies on is blindness, not unreachability.**
The freeze moment is chosen by a party who has computed **no site-vs-predictor
statistic** — none exists, at Look 1, for anyone (the blindness statement at
the head of this document, G27, J16) — so the choice cannot be correlated with
the Look-1 outcome, whatever verdicts are reachable. That is the reason, and it
is the reason this document gives.

**What the choice does select is power, and the range is printed here rather
than left to be discovered.** The seal date is not pinned in this document, and
§8.4 filling rule 1 permits a Look-1 report to quote any of the eight grid n at
α₁. Across the measured grid (`data/seq_power_grid.json`, primary texture,
20,000 trials per cell; the full table is §7.4.5) Look-1 power runs:

| n | 38 | 40 | 50 | 55 | 60 | 65 | 70 | 80 |
|---|---|---|---|---|---|---|---|---|
| Tier 1 @ α₁ = .02 | .6638 | .6885 | .8000 | .8313 | .8689 | .8885 | .9123 | .9426 |
| Tier 2 @ α₁ = .005 | .2221 | .2410 | .3231 | .3579 | .4039 | .4453 | .4817 | .5429 |

So the discretionary power range the freeze moment spans is **[.6638, .9426] at
Tier 1 and [.2221, .5429] at Tier 2** — delaying the seal from n = 38 to n = 55
would buy 16.8 points of Look-1 Tier-1 power and more than double the Look-1
Tier-2 lottery ticket. That is a large quantity and it is disclosed as one.
**The referee's optional remedy 4 — pinning the seal to the first ledger commit
after round 4 closes — is NOT adopted** [RULED — Lewis, 2026-08-13]: the seal
moment stays at Lewis's discretion, on the blindness ground stated above, and
the range above is the disclosure that makes that discretion visible.

**Second**, prerequisite 3(f) (§3.3 clause 6 — the
adopted-coordinate amendment to `event_ledger.py`) is sequenced at the
**Look-1** freeze, since that is now the first freeze that happens; the
Look-2 freeze inherits it as already discharged (§14).

**AMENDED 2026-08-13, round 4 — what governs acquisition BETWEEN the two
looks** **[RULED — Lewis, 2026-08-13, adopting the referee's remedies 1 AND 3
together; J1, BLOCKER]**.

Every guarantee this registration gives about steered acquisition has the same
premise: **the party steering cannot see the relationship between the
predictors and the record.** That premise is what makes the steering paragraph
below true, what makes §7.1's "the stopping rule cannot see the outcome" true,
and what G2's freeze rests on. Each of those sentences was written for a design
in which nobody sees a site-vs-predictor statistic until the single run.

**The two-look amendment falsifies that premise for the second half of the
design.** Look 1 runs at the seal and writes
`data/result_preregistered_v3_look1.json`, which §14 requires to contain `m*`,
both effect rulers, both bootstrap intervals, the grid summary, the LOSO signs
and the localities table. After that, ingestion continues under clause 2 until
the Look-2 freeze, §7.3 clause 3 states that adding targets is always
permitted, and the party directing acquisition is the party holding that result
file. An analyst who knows which mechanism won, what the effect looks like and
which localities carry it can — with no bad faith at all, exactly as §7.1 says
of the weight arm — pursue the cheapest remaining dates at localities sitting
high on the winning vector. Under H0 those are still real dates on real sites;
they simply arrive on high-ranked segments **because that is where they were
sought**. The circular-shift null conditions on the observed weight vector and
permutes it within strata; it cannot see that the weight vector was built with
the ranking in hand. Look 2's realized type-I rate would then exceed α₂, and no
union bound repairs a marginal level that is itself wrong (§7.4.4, as amended).

This was not hypothetical: the workorder manifest for this workorder records
the Look-1 result as a reserved instrument of post-Look-1 acquisition,
disciplined only by a "no-site-preferences rule" that lived in a manifest —
which is the F14 problem (a rule reachable by editing a markdown file) applied
to the one channel that can break the amendment's error control. Both remedies
are therefore registered here, in the document, and neither may be reached by
editing anything else.

> **1. The Look-2 confirmatory evidence base is FROZEN at the Look-1 seal.**
> **[Restated per round-4 resubmission finding J19, 2026-08-13: the rule is
> stated on the increment, which is what it is about.]** The Look-2
> confirmatory count vector `c` consists of **(i)** every event in the
> **Look-1 frozen corpus** (§4 row 6 as pinned at the Look-1 freeze), **plus**
> **(ii)** events ingested after the Look-1 run **from targets carried by
> `data/hunt_list_at_seal.json`** (§4 row 11, §7.3 clause 1, 22 targets) **or
> by the dated, committed, hash-pinned pre-Look-1 addendum
> `data/hunt_list_addendum_prelook1.json`** (§4 row 13), which is created and
> frozen **in the seal commit** and carries, per target, the target's identity,
> the date it was first identified, and the source that identified it. This
> makes `c` monotone across the looks by construction — the property §7.4.4's
> nesting argument needs.
>
> **An event ingested after the Look-1 run from a target on neither artifact
> is excluded from `c` at Look 2**, whatever it yields. Events from such
> targets are ingested, committed and tracked as usual under clause 2 —
> counting is still free — and are reported in the Look-2 report **separately
> and explicitly as exploratory**, with their own count, beside the
> confirmatory `c`. They do not enter `n`, they do not enter the §7.1
> trigger's evaluation for the Look-2 freeze, they do not enter §8.2's
> threshold comparison, and they do not enter §8.4's grid lookup.
>
> **Promptness and receipt (J20).** From the Look-1 run to the Look-2 freeze:
> every date received or extracted is ingested in the next ingestion commit,
> and in no case later than **14 days** after its receipt (the number is not
> load-bearing; that it is pinned is). The **receipt date** of each source is
> recorded alongside the target's identification date in the §12.1
> disclosure. **No received-and-verified date may be held uncommitted across
> a Look-2 freeze event.** Extraction and commit timing are thereby
> documented decisions, not discretionary ones.
>
> This is what makes the Look-2 increment a function of a **pre-unblinding
> decision set**, which is the property the steering paragraph below needs and
> the condition §7.4.4's bound actually depends on.
>
> **2. The no-site-preferences rule, registered verbatim as a binding clause.**
> From the Look-1 run until the Look-2 freeze:
>
> - **No post-Look-1 acquisition contact may name or prioritise sites.** No
>   email, letter, request, query or instruction issued to any archive,
>   author, library, institution or agent in pursuit of dates may identify
>   particular sites as wanted, rank sites, or convey any preference among
>   sites. Requests are for **sources** — publications, archives, date lists —
>   not for sites.
> - **Targets are pursued in the pre-declared order** of the frozen hunt list
>   and its pre-Look-1 addendum: Band A, then B, then C, then D, and within a
>   band in the order the frozen artifacts record. Departures from that order
>   are permitted only for reasons recorded at the time and independent of any
>   predictor or Look-1 quantity (a source becoming unobtainable, a
>   correspondent replying out of order), and each departure is disclosed in
>   the Look-2 report with its recorded reason.
> - **Every post-Look-1 ingestion is disclosed in the Look-2 report**, with the
>   date its target was first identified, the frozen artifact (list or
>   addendum) that carries it, and whether it entered the confirmatory `c` or
>   the exploratory set.
>
> The Look-1 result file is **not** an instrument of acquisition. The only
> Look-1 content that may be disclosed to any party in the course of
> post-Look-1 acquisition is the verdict word at each tier (positive /
> CONTINUE / Pass / Inconclusive / Fail); the effect rulers, `m*`, the
> per-mechanism p-values, the grid summary, the LOSO signs and the localities
> table may not travel with an acquisition request.

*Why remedy 2 (a registered acquisition blind, withholding the Look-1 result
from whoever directs acquisition) was not chosen, with the conflict named.* It
is the strongest fix and the referee said so. It is refused because Lewis is
both hunter and reader and this is a one-person project: a blind that the same
person administers to himself is the prohibition-on-intent that §3.1 clause 5
was struck for calling a blind. Remedies 1 and 3 together do not depend on
anyone's ignorance — remedy 1 removes the *decision set* from the unblinded
interval entirely, and remedy 3 constrains the conduct of acquisition in a form
that leaves a documentary trace in every contact. What they cost is the
inability to chase a target that occurs to anyone after Look 1, which is a real
cost and is paid.

**Acquisition-steering disclosure** (F21a). From 2026-08-11 the hunt is
explicitly steered toward segments with cap headroom: the trigger's weight arm
rewards events on segments holding fewer than three events, and
`docs/DATA_HUNT.md` §3 is denominated accordingly. The steering criterion is
`min(c_j, 3)`, a function of the count vector alone, and is predictor-blind;
the null conditions on the observed weight vector, so steered acquisition
cannot inflate type I error. It nevertheless changes the estimand from "the
record" to "the record as steered", and it is the direct cause of the texture
drift that §11's seal-time check exists to catch. Target dispositions in
`docs/DATA_HUNT.md` are committed so a reader can see the steering rather than
take this paragraph's word for it.

**The scope of that guarantee, stated exactly** (round 4, J1). "The steering
criterion is predictor-blind" is a statement about the *criterion*. It carries
the type-I argument only while the *steerer* is also blind, which is true up to
the Look-1 run and false afterwards. **This paragraph therefore governs
acquisition up to the Look-1 run; the ruled block above governs it from the
Look-1 run to the Look-2 freeze**, and the two together are what §7.4.4's
validity condition cites.

## 4. Frozen inputs

Predictor construction, the split-half stability gate (SB ≥ 0.97; betweenness
0.9808, access 0.9963 at 64 boats) and the geometric-twin definitions are
exactly as in `docs/PREREGISTRATION_p3k14c.md` §"Frozen inputs" and are not
restated.

**The verify-set.** These are the artifacts `test_preregistered_v3.py --verify`
checks, by full SHA-256, and there are no others (F27). The run refuses to
start on any mismatch.

| # | artifact | SHA-256 |
|---|---|---|
| 1 | `data/segments.npz` | `29b71c79f7f5fb7808ea4531a18f6bd3bffdf4fd70883443e09d305a162c3895` |
| 2 | `data/connectivity_synoptic.npz` | `078778f687ed17742981d7d7187ddc63fac9be0b4af6952d29394228cc87f3c2` |
| 3 | `data/prediction_vectors.json` | `1875f47156fc8594bc6d9d3a793dda61ac54694c4bb7acbfd1b4d292ff3066e2` |
| 4 | `data/strata.json` | `57bc015499a6fc0067976f1ad4a4ef1ecc32c2ad810e5a35bd0270879823de71` |
| 5 | `data/grid_vectors.npz` | `d87a52dbe1ae4bd89a2ee62f01b8a9c18e2251a36294fd42858ddcc8da41b635` |
| 6 | `data/sites.json` (frozen corpus) | *pinned at the §3.3 freeze* — snapshot value `b4e405818e16536fe97d174ae78cae8453a0b870f5cafa65c024ba66934b875a` |
| 7 | `data/coordinate_authority.json` | **COMPLETED 2026-08-13** — `3d311c387c88765c31c78886ac8404ed54a11986477813e98be874d3b8817820` (§3.1; re-pinned at seal only if clause 4 appends an ingestion-time pass) |
| 8 | `data/event_assignments.json` | *pinned at seal* (§3.2) |
| 9 | `data/event_ledger.json` | *re-pinned at the §3.3 freeze* — snapshot value `8263541591968a95f2d7c38531d9aaf181d11f28491f2702a85660d14710030f` |
| 10 | `data/real_record_texture_at_seal.json` | *pinned at seal* (§11) |
| 11 | `data/hunt_list_at_seal.json` | **FROZEN 2026-08-13** — `f0711bea1c65fd72f2e74f712f5ffaa4e1050af1c4113c5636b208c27b724003` (§7.3) |
| 12 | `data/texture_retune_at_seal.json` | **conditional** — required only if §11.4 clause 3's band test fails at seal; *pinned then* (§11.4, §8.4 rule 6) |
| 13 | `data/hunt_list_addendum_prelook1.json` | **ADDED round 4 (J1)** — the pre-Look-1 addendum of targets identified after the 2026-08-13 hunt-list freeze and before the Look-1 run; *created and pinned in the seal commit* (§3.3, ruled block; §7.3 clause 1). Together with row 11 it **defines the Look-2 confirmatory evidence base**. At Look 2 the run additionally refuses if this row's hash does not match |

**Row 13's contents at the time of this amendment**, recorded so the addendum
is not a blank cheque written at the seal: the targets identified since the
2026-08-13 freeze and known to this document are the Possehl *Kulli* 1986
volume and the Qala'at al-Bahrain / Barbar / Failaka sites reachable through
Højlund & Andersen 1994. Anything else identified before the Look-1 run is
appended with its identification date and its identifying source; anything
identified after it is not, and is exploratory at Look 2 (§3.3).

**`data/alpha_ledger.json` is not in the verify-set and could not be** (round 4,
J3): it is written *by* the run, before any statistic, and is therefore an
output whose hash cannot be pinned in advance. Its discipline is append-only
enforcement in `hooks/pre-commit` plus the commit-message record of the result
file's digest, registered at §12.1 and §14.

**The power basis** — read by the reporting rules of §7.2 and §8.4, hashed and
recorded in the run output but not gating the run:

| artifact | role | SHA-256 |
|---|---|---|
| `data/tier2_rescue_stack.json` | R1 power at n = 45/50/55; sizes; geometry-DGP specificity | `fb0f22d133b510b23f7f5d05db119d47b107a11cdd3fb99909c8d82367701c25` |
| `data/tier2_rescue_frontier.json` | R1 power at n = 60/65/70; γ sweep; λ pricing | `199925110f3cee84f6d1b5bc16147d7cf6cf9b942a5e8cfefc389b13fe1c2d10` |
| `data/tier2_rescue_mixdgp.json` | two-mechanism DGP stress test | `7f64bd10241dddb7080980e21cc060d9ba1ca028f8e7edf9c433180c20b5e8f3` |
| `data/tier2_rescue_screen.json` | 70-variant screen (score functions, pooling, blocking) | `beb7f943ad70976914b527df73433249d94b42dcc7cad5f78a9b0891cec00319` |
| `data/tier2_rescue_finalists.json` | blocks × residualization × n | `0b32099310844057a31445c4d711667ead41c4c179e4ac24743e64f417b1e1e0` |
| `data/g6_tier1_size.json` | **Tier-1 and Tier-2 size under the registered γ = 1 statistic**, n = 50/55/65 | `606c20c380a5cb00e5ddebe51c78488debb2d7509e0f6c31172f71d984c59881` |
| `data/texture_quantile_retune.json` | texture admissibility convention; primary texture | `85f86befe1a17ccbcc8f2650fc172e99d04933f0fb7bf52b139e092c16e2d6e1` |
| `data/texture_k_sensitivity.json` | F8 k-orthogonality; F23 v2-ruler mapping; mean-matched arm | `319daf1b092fa970b9e6dc0daf0f10363a8017df1f0c72cf442055e7dbe7826c` |
| `data/power_075_n70_80.json` | n = 70/80 cells, both textures, R0 | `544a33b248417c2a39cf35a02a066dc7950b8cdc7fb1da25daf3d4473f68c010` |
| `data/power_study_v3.json` | parent study (retired textures; retained as record) | `7b6cb369f12d30d55578403817196162bc829a3bf22002b135449d5d94865ab0` |
| `data/power_study_v3_075.json` | matched-texture 0.75 cells (retired texture; record) | `cc8e7738a898a7d9af23bf4321d5c4b4b16d123e46a041804827df62d9127211` |
| `data/power_study_v3_075_harsh.json` | harsh-texture 0.75 cells (retired texture; record) | `802a1866d8e496b555b9db15b0a4c8b353feaa58bddaf918d11c2cb8a56edc38` |
| `data/calibration_report.json` | v2 leakage / calibration (unchanged vectors) | `583ca49c1947c2ff6b01f768f8c62c555e78c55d7988b21cd84f006656df34f5` |
| `data/seq_power_grid.json` | **the two-look power grid**: Tier-1 and Tier-2 power at n ∈ {38,40,50,55,60,65,70,80} × α ∈ {.005,.01,.02,.03,.04,.045,.05}, both textures, physics DGP, 20,000 trials and B = 4000 per cell; the located Tier-2 80% crossing (`tier2_080_crossing`); prerequisites 3(a) and 3(b) (§7.2, §7.4, §8.2, §8.4) | `14b5413ea94ba2e284b5b7a58f0a827d9ad7c4fd54545e80b26cf3062c10ca24` |
| `data/seq_size_grid.json` | **size and specificity at the split alphas**: null-DGP size and geometry-only-DGP Tier-2 fire rate at the same n × α grid, both textures (§9.1, §9.2) | `937c1d0361e8f94644b4493ed844ed9a306e74d075a8c4b12f3ba7ad0066c45f` |
| `data/prereq_3c_blend_eauc.json` | blend DGP per-mechanism event-AUC (§13.15, prereq 3(c)) | `a590f31fd6955855793260c9e741ed1ab51226529e5b8ba9082e904fa55adb39` |
| `data/prereq_3d_v2_ruler_primary.json` | v2-ruler mapping at the primary texture (§6.3, prereq 3(d)) | `418866e78136534c6b42138e05cabe09400966ca02c19f8530e91be1583758e0` |

*Placement note, flagged rather than resolved silently.* The last two rows are
neither power cells nor verify-set members: 3(c) is an effect-size
characterisation and 3(d) a ruler mapping. They are placed in the power basis
because that is where recorded-but-non-gating artifacts live, following the
measuring agent's proposal (`docs/PREREQ_3CDE.md`, interpretation 8, which
declines to own the placement). Neither gates the run. **Round-4 referee: this
is the drafter's choice, not a measurement's.**

**Code pinned by hash and imported unmodified:**

| file | what the run takes from it | SHA-256 |
|---|---|---|
| `test_preregistered.py` | `load_world`, `load_predictors`, `resid_rank`, `coast_order_by_stratum` | `17c025114804c9d4540c453292e60b59dcd94148fc3ae2fad606da210e2cb157` |
| `power_study_v3.py` | `ShiftEngine` | `32b6f0dae9f02517f3e8b0976a4738920a0c3b255d17941d173c35178a97b2da` |
| `tier2_rescue_frontier.py` | **`GammaEngine.run_gamma` — the registered statistic — and `gate_p`, the registered gate** | `100bd732b1586cad0a4a59bfc9fd83493200366220b92c9ddfd797db4c949de6` |
| `tier2_rescue_screen.py` | **`OrbitEngine` (`GammaEngine`'s base class) and `perm_p`, `minp`, `zify` — the registered p-values** | `0498498e4089969e2c6f275c5075fec73d7e1cb9eb1d5f9dca9241981d1dd9c0` |
| `test_engine_identity.py` | §9.4's tripwire | `1fd693d0d6a74f54c04badf8ee60d6a75ff55834a40e3d8224a561d40c05b906` |

**`test_engine_identity.py`'s digest is re-pinned in revision 4** (prerequisite
3(e), discharged). The old value `78c6b692…` is recorded here so the change is
visible rather than silent: the file's docstring was corrected to "elementwise
forward, multiset reflected", `OrbitEngine` was instantiated alongside
`ShiftEngine`, checks 1–3 now run against both engines' rows (9980 → **19960**
rows compared), and `OrbitEngine.run`'s `obs_raw` / `null_raw` are checked the
way `ShiftEngine.obs_and_null`'s already were. The test re-runs **PASS, exit
0** (`docs/PREREQ_3CDE.md` §3(e); §9.4 item 4).

The last two rows are added in revision 3 (G9). Revision 2 pinned three source
files and then instructed §14's run script to lift the registered statistic,
the registered gate and the registered p-value machinery from two files that
were in no table — in a design whose entire integrity model is hash-pinning,
and whose §3.2 refuses to trust even a derived JSON field.

**Measurement scripts — recorded, not imported by the run.** These produce the
power basis and the predictor-free counts. They gate nothing at run time; they
are pinned so that a reader can verify that the artifacts above were produced
by the code this document describes.

| file | writes | SHA-256 |
|---|---|---|
| `event_ledger.py` | `data/event_ledger.json` (§2, the anchor, `K`) | `c71dee2ab700cc9a8de2ee799aa52798b55e83a28d44d4641f93a417caa1530f` |
| `texture_k_check.py` | `data/texture_k_sensitivity.json`; exports `load_anchor` | `26070c1d895c409313f174d8cc4565a6d6d080b9f9658162ff551c0cc1c72a57` |
| `texture_quantile_retune.py` | `data/texture_quantile_retune.json` (the primary texture) | `021c9b5d5f5c466c969cb9b7eaec4caeec5474dc804dd87be1604d69e969be07` |
| `g6_tier1_size.py` | `data/g6_tier1_size.json` (§9.1's Tier-1 arm) | `3955a6e858216064c35086cca2c286bdc03f3bc639de7f70a9b37690bc31365b` |
| `freeze_hunt_list.py` | `data/hunt_list_at_seal.json` (§7.3) | `f2c6458b3c67d4d9ed793b8ad39749ebaacea1f075c678da59751673cc387703` |
| `coord_pass_equivalence.py` | `data/coord_pass_equivalence.json` (§3.1, H1: ledger identical under ingested vs adopted coordinates; artifact SHA-256 `47fe646baec9947b2caaa999d8cf69693f6169bba961b3355e01bc79d455d981`) | `bdbe3c901ffd3b721f404a531ea699eb169ad67411063b665b28448c3dbbdeca` |
| `seq_power_grid.py` | `data/seq_power_grid.json` — **pins every (n, α) power cell the two-look amendment quotes**, the per-cell seed map, and the measured Tier-2 80% crossing at each α | `00e68c94b66c189f7c03954400f141953b4cb4d22bd528a2e1fbcf93b9cd6113` |
| `seq_size_grid.py` | `data/seq_size_grid.json` — **pins the size and specificity cells at the split alphas**; imports `ALPHAS`, `B_SEQ`, `TRIALS`, `TEXTURES`, `build_world` and `run_cell` from `seq_power_grid.py`, so the size cells and the power cells are the same procedure by construction rather than by inspection | `dca121a04923e92f5026f08579cc296da94ac5c692cc2d10ba3d264f309ed81b` |
| `prereq_3c_blend_eauc.py` | `data/prereq_3c_blend_eauc.json` | `440a45db94be765e299ff83afa2beb7af8645b45ceca3da83d848e2d25bb7d14` |
| `prereq_3d_v2_ruler_primary.py` | `data/prereq_3d_v2_ruler_primary.json` | `84ccaf3197ebb17d1b1654f2bdc22919b1dd3d7292165d2111a66daeb498520f` |

`data/prediction_vectors.json` carries `sha256_connectivity` and
`sha256_segments`; `load_predictors()` refuses to run if either fails to match
the file on disk. That guard is retained verbatim.

## 5. Statistic and null

Let `z` be a predictor vector over the 499 segments and `rank(z)` its
mid-ranks (`scipy.stats.rankdata`).

**Weights.** `w_j = min(c_j, 3)` — **capped3**.

**Mechanisms.** `M = {betweenness, access}`.

**Tier 1 — the verdict tier for network position.** `z` = the raw physics
predictors.

**Tier 2 — the claim-scope tier, mandatory in every report, never
droppable.** `z` = the **rank-residualized** physics predictor,
`resid_rank(phys, geo)` in `test_preregistered.py`: Spearman ranks of physics
and of twin A, OLS with intercept of `rank(phys)` on `rank(geo)` fitted over
**all** segments, residual re-ranked. λ = 1 exactly; partial residualization
is refused and the refusal is recorded in Appendix B. The fit never sees the
event counts; residualization happens before any count vector exists.

### 5.1 The null

v2's within-stratum circular shift with random reflection, applied to the
weight vector `w` rather than to a binary mask, **unchanged**. Per stratum
`s`, with segment indices `I_s` in coast order (`lexsort` by `arc_id`,
`arc_pos`, `coast_order_by_stratum`), draw a lag `u ~ Uniform{0,…,L_s−1}` and
a reflection bit `r ~ Bernoulli(1/2)`; the stratum's weights are reflected if
`r = 1` and then rolled by `u`. This preserves the event pattern's spatial
clustering and its multiplicity structure exactly. Free shuffling is the wrong
null and is used only in calibration demonstrations (measured anticonservative
at 0.305 on the frozen artifacts). Finer blocking within strata was measured
and rejected: it loses power (K=1 .685, K=2 .660, K=4 .656 at n=50) and sits
higher in the size band (`data/tier2_rescue_screen.json`,
`docs/TIER2_RESCUE.md` §4.4).

**Draw sharing — amended (F-package, item E1).** Within a tier, one set of
`(u, r)` draws per stratum is used for **both** mechanisms, so the
combination sees correlated mechanism statistics exactly as it will in the
data. **Tier 1 and Tier 2 now share the same draws** — revision 1's "Tier 1
and Tier 2 draw independently" is amended here, in one line, because the
Tier-1 gate of §5.3 reads Tier 2 at the mechanism Tier 1 selects *inside every
null draw*, and that is only coherent if both tiers see the same permutation.
The amendment is equally valid: the permuted object is the whole
select-then-test procedure, and the shared draw is what makes the selection
part of what is permuted. Size under shared draws is measured, not assumed
(§9.1).

### 5.2 The statistic: per-stratum standardisation, γ = 1

For each stratum `s`, the `ShiftEngine` orbit matrix materialises all
`2L_s` values of the stratum statistic
`T_s = Σ_{j ∈ I_s} w_j · rank(z)_j` over the full (lag × reflection) family.
Let `μ_s` and `sd_s` be the mean and the population standard deviation of the
stratum statistic **over that orbit** — exact quantities, computed from the
orbit itself, not estimated. The registered statistic is

    T*(z) = [ Σ_s (T_s − μ_s) / sd_s^γ ] / sqrt( Σ_s sd_s^(2 − 2γ) ),   γ = 1

**with the sums taken over the strata for which `sd_s > 10⁻¹²`; strata with
`sd_s ≤ 10⁻¹²` contribute nothing to either sum.** This is
`GammaEngine.run_gamma` in `tier2_rescue_frontier.py`, evaluated at γ = 1, and
it is the statistic at **both** tiers.

Three things about it, in order of how much they matter:

- **It is exact.** `μ_s` and `sd_s` are functions of the orbit and are
  therefore invariant under the group being permuted, so standardising by them
  does not disturb the permutation distribution. The test remains an exact
  permutation test at any `B`. Validity here is a fact about the construction,
  not an assumption — and it is measured anyway (§9.1).
- **At γ = 1 the outer divisor is a constant, and the registration says so**
  (G4). Revision 2 justified the divisor by arguing that §5.3's gate compares
  *statistic values* across mechanisms, so an unnormalised comparison would
  degenerate into a fixed preference for whichever mechanism has the larger
  orbit variance. **That argument is false at the registered γ.** At γ = 1,
  `sd_s^(2−2γ) = sd_s^0 = 1`, so the divisor is `sqrt(S_admitted)` where
  `S_admitted = #{s : sd_s > 10⁻¹²}`. Which strata are admitted depends only
  on whether `w` is constant within a stratum — a property of the weight
  vector alone — so `S_admitted` is **identical across both mechanisms and
  both tiers**. It is one shared constant. It cancels from every p-value and
  from the gate's argmax, and it is therefore exactly cosmetic at γ = 1. The
  divisor is retained only so that the formula stays continuous in γ for
  §10.6's sensitivity axis, where at γ = 0 it is the exact null standard
  deviation of the raw sum and does real work.

  **What actually makes the gate's cross-mechanism comparison meaningful is
  the *per-stratum* division**, which the previous bullet's first sentence
  conflated with the outer one: after standardisation every stratum
  contributes a term with orbit mean 0 and orbit standard deviation 1, so
  `Z1_betweenness` and `Z1_access` are sums of the same number of
  identically-scaled terms and the argmax compares like with like. Nothing in
  the design is invalidated by the correction — a shared constant scaling is
  harmless — but a registration may not offer a false statistical
  justification for its own registered statistic. *Provenance of the error,
  recorded because the source is hash-pinned and will be read*: the paraphrase
  came from `GammaEngine.run_gamma`'s docstring in `tier2_rescue_frontier.py`,
  which was written for general γ, where it is correct, and was carried into
  §5.2 without being re-checked at γ = 1. That docstring is unchanged (the
  file's digest is pinned in §4 and its artifacts depend on it); this
  paragraph is the correction of record.
- **It buys power because the strata are unequal.** Stratum sizes run 36 to
  103 and the record's events are concentrated (19 of 38 in
  oman_peninsula). The unstandardised sum lets whichever stratum has the
  largest orbit spread dominate the null variance; γ = 1 gives every stratum
  equal say. Measured gain at n = 50, Tier 2, min-p, holding everything else
  fixed: **0.644 → 0.681** (`data/tier2_rescue_stack.json`).

γ = 1 is the principled point (equal information per stratum), not a fitted
one. **γ = 0.75 measured 1.7 points higher and is refused**; the refusal and
its reasoning are recorded in Appendix B so it cannot be re-proposed after the
seal, and γ enters §10 as a declared sensitivity axis with no bearing on the
verdict.

### 5.3 Combination: Tier-1 min-p; Tier 2 read at the Tier-1-gated mechanism

Write `Z1_m` for the observed `T*` of mechanism `m` at Tier 1 and `Z1_m(b)`
for its value in null draw `b`; likewise `Z2_m`, `Z2_m(b)` at Tier 2. All four
series come from the **same** shared draws (§5.1).

**Tier 1** pays its own multiplicity, exactly as v2: per mechanism
`p_m = (1 + #{b : Z1_m(b) ≥ Z1_m}) / (1 + B)`; min-p combination calibrated
against the per-draw minimum, exactly `minp_from_engine` — each null draw's
per-mechanism p is its rank among the null draws, the per-draw minimum is
taken, and `p_1 = (1 + #{b : p_min(b) ≤ p_min,obs}) / (1 + B)`.

**Tier 2 is read at the mechanism Tier 1 selects, and the selection is
recomputed inside every null draw:**

    m*      = argmax_{m ∈ M} Z1_m                       (observed)
    m*(b)   = argmax_{m ∈ M} Z1_m(b)                    (null draw b)
    p_2     = (1 + #{b : Z2_{m*(b)}(b) ≥ Z2_{m*}}) / (1 + B)

Ties in either argmax are broken in favour of **betweenness**, matching the
measured implementation (`numpy.argmax` over the declared mechanism order
`[betweenness, access]`). Because the selection is inside the permuted
procedure, no multiplicity correction is owed and none is applied; the size of
the whole select-then-test procedure is measured directly (§9.1).

Rationale: the residualized *access* vector is nearly uninformative under a
betweenness-driven truth, so Tier 2's min-p multiplicity charge bought little.
Letting Tier 1 choose recovers **0.681 → 0.693** at n = 50 on top of
standardisation. `m*` is also the mechanism carried into the grid criterion,
LOSO and the bootstrap CI (§8.1), so the document has exactly one
mechanism-selection rule.

**Two selectors, one document — the disclosure that must travel with them**
(G5). `m* = argmax_m Z1_m` and Tier 1's own verdict `p_1 = minp_from_engine`
over both mechanisms are **not the same selection**. `p_m` is the rank of
`Z1_m` within *its own* null distribution; the two mechanisms' standardised
statistics carry the same per-stratum orbit normalisation but not the same
null distribution shape across strata, so the mechanism with the larger `Z1`
need not be the mechanism with the smaller `p`. Consequently §8.1's branch 2
can return **Pass** on a `p_1` driven by access while the reported effect, the
grid criterion, LOSO, the bootstrap interval and branch 4's comparison against
0.75 are all computed on betweenness.

Registered resolution — the referee's option (b), chosen for simplicity and
because the alternative introduces a second `m*` into a document whose §8
depends on there being exactly one:

1. **`m* = argmax_m Z1_m` for everything** — the Tier-2 gate (where argmax is
   *required*, because the selection must be recomputable inside every null
   draw), and reporting, the grid, LOSO and the CI alike. Unchanged.
2. **Mandatory disclosure.** The run output records **both** per-mechanism
   Tier-1 p-values `p_betweenness` and `p_access` alongside `p_1` and `m*`.
   **Whenever `argmin_m p_m ≠ m*`, both per-mechanism p-values are stated in
   the abstract**, with the sentence that the Tier-1 rejection may be driven
   by the mechanism that is not the one carried into the reported effect.

*Conflict named* (the same discipline as Appendix A): round 1's F17 remedy
pinned mechanism selection "by lower p" to avoid this, and Appendix A recorded
the ruling as superseding it. The ruling was about the **Tier-2 gate**, where
argmax is forced. Extending it to the *reporting* mechanism was a drafter's
extension of the ruling, not the ruling, and revision 3 does not undo it — it
discloses it, because both readings of "the winning mechanism" would otherwise
sit unlabelled in one document.

**Mandatory disclosure travelling with the gate** (F-package, item E4i). Under
the single-mechanism (betweenness-driven) DGP in which the gain was measured,
the gate picks betweenness on **94.4%** of trials at n = 50
(`data/tier2_rescue_stack.json`, R1). It is very nearly a fixed
single-mechanism test in that world. Under the two-mechanism blend DGP
(`data/tier2_rescue_mixdgp.json`) the gate is genuinely uncertain — it picks
betweenness on **66.0%** of trials at n = 50 — and it still gains, but roughly
half as much: **+.032** at n = 50 and **+.041** at n = 55, against **+.066**
for the same variant pair under the single-mechanism DGP. Two cautions on
those figures: the stress test measured the pair (R0, **R2**) rather than
(R0, R1), which is generous to the gate; and the gate's behaviour under an
*access-dominant* truth was not measured at all.

### 5.4 Pinned constants

**`α = 0.05` one-sided, per tier, family-wise across the two looks**
(§7.4.3); each run compares against that look's registered share. The 324 grid
cells spend no α: their criterion is positivity, not significance (§8.1).

*Amended 2026-08-13, round 4 (J7).* This line read "`α = 0.05` one-sided, at
Tier 1 and Tier 2, in the primary cell and in every grid cell" through revision
4. **The constant's value does not move** — each tier still spends exactly
0.05 in total — but the sentence as written was literally false under the
amendment: no run tests at .05, and no grid cell tests at anything. Revision 4
declined to edit it because §5 is protected by the workorder's scope bounds;
the referee found that reading too strict, since correcting the *description*
of a constant whose value is unchanged is not a change to the statistic. The
note below is kept unedited as the conflict record.

**Read under the amendment** (§7.4; **conflict named, not silently resolved**).
Revision 4 does not change this constant's *value* — each tier still spends
exactly 0.05 in total — but it does change what the sentence above denotes at
a single run. **`α = 0.05` is now the family-wise, per-tier level across the
two looks**, and the α any one run compares against is that look's registered
share: Tier 1 .02 then .03, Tier 2 .005 then .045. As literally written, "at
Tier 1 and Tier 2, in the primary cell" would have a single run test at .05,
which no run now does; that reading is superseded by §7.4.3 and by §8's
look-indexing rule 1. The statistic, the null, the min-p calibration, the gate
and every other pinned constant in this section are **untouched** — the
amendment moves the threshold a p-value is compared against and nothing else
about how that p-value is computed. The grid cells are unaffected in substance
because their criterion is positivity rather than significance (§8.1), so they
spend no α at either look.

**`B = 10,000` at the primary cell** (Tier 1 and Tier 2), matching v2;
**`B = 1000` in the 324 grid cells** (F11). Revision 1's argument for
B = 1000 everywhere — that it makes "the registered α behaviour the measured α
behaviour" — inverted the relationship and is withdrawn: a permutation test's
type-I control is exact at any B, and what B buys is resolution. At B = 1000
the standard error on a p-value near 0.05 is ≈ 0.0069, which is a coin-flip
band around a hard one-shot verdict boundary, purchased for nothing when the
primary cell is one cell and `ShiftEngine` costs milliseconds. The grid keeps
B = 1000 because its criterion is positivity rather than significance and its
cost is 324×.

**The power basis was measured at B = 1000 and is therefore a floor for the
registered configuration**, since power is weakly increasing in B. Raising B
cannot make the tabulated power optimistic.

**Attainable p-floors** (F25). At Tier 2 the statistic is a single
permutation p, so the floor is `1/(1+B)` = `1/10001`. At Tier 1 the min-p
combination cannot attain `1/(1+B)`: exactly one null draw per mechanism
attains rank 1, so the per-draw minimum attains `1/(1+B)` for one or two
draws, and `p_1` floors at `2/10001` and will usually floor at `3/10001`.
Revision 1's "the achievable minimum p is 1/1001" was wrong in both the value
and the B.

**Degenerate strata.** No stratum is dropped from the design. A stratum with
zero events, or with uniform weights, has a constant orbit, `sd_s = 0`, and is
excluded from both sums in §5.2 — the same treatment observed and null alike.
Unlike v2, there is no all-site degenerate case to remove, because weights are
counts and not a mask.

**Transform.** capped3 is frozen as the decisional transform. Measured twice
and by two different studies: under the parent study's textures all four
candidate transforms fall within ~2 points of each other under matched
clumping while the count-bearing transforms beat binary by 5–6 points under
harsh clumping; and under the registered procedure at the primary texture,
n = 50, all from `data/tier2_rescue_finalists.json`, seed 20260902: binary
**.673**, linear **.702** (recorded as .7015), log1p **.695** (recorded as
.6945) — the three `transform_sweep` cells, **2000 trials each, SE ≈ 0.010** —
and capped3 **.685** (recorded as .6853) from `cells[1]`, **4000 trials,
SE 0.0073**. The trial counts differ and revision 2 labelled all four with one
of them (G15). The comparison survives the correction: a 2.9-point spread
against standard errors of 0.010 and 0.007 is flat
(`docs/TIER2_RESCUE.md` §4.3). Capping bounds the influence of any single
over-surveyed tell, which is why the flat family is resolved in its favour.
The other three transforms are reported as a sensitivity axis and have **no
bearing on the verdict** (§10).

**Score function.** The linear rank score is registered and was measured
against six alternatives at n = 50 (screen, 2000 trials, standardised): linear
**.688**, u² .646, u³ .584, u⁴ .531, normal scores .651, log(u) .659,
top-decile indicator .213. Linear wins outright and monotonically in
curvature. The direction is closed.

## 6. Effect ruler and minimum interesting effect

**Ruler.** `rankpct_j = (rank(z)_j − 0.5) / 499`, and

    event-AUC (eAUC) = (1/n) · Σ_j c_j · rankpct_j

— the probability that a random dated event's segment out-ranks a random
segment on `z`. **The ruler uses raw counts `c`, not the capped weights `w`.**
This asymmetry is deliberate and is exactly what every power artifact measures
(`event_auc_mean` = `rankpct[ev_segs].mean()` over
`ev_segs = repeat(arange, c)`), so the declared effect size and the tabulated
power refer to the same quantity. The capping lives in the test statistic,
where its job is robustness, not in the effect ruler, where its job would be
to make the reported effect depend on survey intensity.

### 6.1 Which ruler carries the registered bar

**The declared minimum interesting effect is a Tier-1 (raw-physics-rank)
event-AUC, computed with raw counts on the gate-selected mechanism `m*`,
identical in definition to `event_auc_mean` in every power artifact. The
Tier-2 residual eAUC is descriptive and carries no registered bar.** (F1.)

This sentence is load-bearing and revision 1 omitted it. The document defines
two eAUCs — Tier-1 on raw physics ranks and Tier-2 on residual ranks — and
declared a single bar of 0.75 without saying which. They are not
interchangeable: at n = 50 under the parent study, a raw-physics eAUC of 0.749
produced by a physics DGP carried Tier-2 power **0.755**, while a residual
eAUC of 0.754 produced by a residual DGP carried Tier-2 power **0.981** — the
same nominal number, 23 points of power apart. Left unpinned, the choice would
have been made after unblinding by whoever held the result.

Two consequences, both registered:

- **Every tabulated power figure in this document is a Tier-2 rejection rate
  under a physics-driven DGP at the stated Tier-1 eAUC.** It is a statement
  about a world, not about an observation. Under a *geometry*-driven world
  producing the identical Tier-1 eAUC, Tier 2 fires at α by construction
  (§9.2) — that is the whole point of the two-tier design, and it means "Tier
  2 is powered at 0.75" must never be read as "Tier 2 detects an observed eAUC
  of 0.75".
- **§8.1 branch 4 and §8.2's Fail condition both compare the Tier-1-ruler
  bootstrap CI — `CI_tier1` — against 0.75**, and both name the tier and the
  mechanism explicitly where they are stated, as does §8.3's T2-4 claim
  sentence (G11). A locality interval on the Tier-2 residual eAUC,
  `CI_tier2`, is reported descriptively; it carries no bar, and registering
  one would be the F1 defect in a new place, since the same nominal value on
  the two rulers describes two different worlds.

### 6.2 Co-reported capped-weight effect, and the straddle rule

Registered alongside the primary ruler, as a **mandatory co-reported figure**
in every claim sentence and every power sentence (F12):

    eAUC_w = ( Σ_j w_j · rankpct_j ) / ( Σ_j w_j )

The raw-count ruler must stay primary because it is what the power basis
measured. But it is an inflation channel on the *real* record in a way it is
not on the synthetic one: the DGP spreads its events over ~21 segments with a
max count near 5, while the real r30 record puts 19 of 38 events in one
stratum with segments at 5, 4 and 4. A single over-excavated tell on a
high-ranked segment moves the reported effect with full multiplicity while
contributing only 3 units to the statistic that gates significance. §13.11
names survey intensity as the leading threat and the cap as its mitigation;
the mitigation must not be switched off exactly where the effect is reported
and a verdict boundary sits.

**Straddle rule.** If `eAUC` and `eAUC_w` (point estimates, gate-selected
mechanism, primary cell) fall on **opposite sides of 0.75**, then **§8.1's
branch 4 and §8.2's T2-4**, if they would otherwise return **Fail**, return
**Inconclusive** instead, and the report states which ruler gave which value.
The straddle rule can only convert Fail to Inconclusive; it never disturbs a
rejection, because a rejection is driven by the test and not by the ruler.
This costs nothing when the record is well spread and binds exactly when
survey intensity is doing the work.

Two boundary conditions, both registered in revision 3:

- **Equality** (G18). A value **exactly equal to 0.75 is not on the opposite
  side**, so the straddle does not fire. `eAUC` and `eAUC_w` straddle only if
  one is strictly above 0.75 and the other strictly below. This matches the
  one-sided `≥ / <` convention used everywhere in §8, and 0.75 exactly is not
  impossible on 38–55 events.
- **Branch 1 is exempt** (G19). Revision 2 applied the straddle rule to §8.1's
  branch 1 as well. Branch 1 fires when the grid-median Tier-1 eAUC is
  **≤ 0.5** — a below-chance engine, which is a sanity failure rather than an
  effect-size judgement. Converting it to Inconclusive because two rulers
  straddle 0.75 at the primary cell couples unrelated quantities and takes the
  teeth out of the one Fail that does not depend on a p-value. The rule's own
  stated rationale — that it binds where survey intensity is doing the work —
  applies to branch 4 and T2-4 and to nothing else.

### 6.3 Minimum interesting effect: event-AUC 0.75

In words: *three-to-one odds that a random dated event's segment out-ranks a
random coastal segment on network position.* Declared before any real
site-vs-predictor computation, permanent, and not a function of sample size.

Anchoring — argued, and where it can be measured, measured:

- **Continuity with v2, now measured rather than asserted** (F23). v2's
  declared minimum interesting effect was segment-level AUC 0.65 (rank-biserial
  0.30), a different quantity from v3's event-level ruler. Revision 1 argued
  "comparison of spirit". The mapping is now measured on the same synthetic
  trials that generate the count vector: **event-AUC 0.75 maps to
  segment-AUC 0.7311** (0.7325 / 0.7310 / 0.7299 at n = 35 / 50 / 65;
  `v2_ruler_mapping` in `data/texture_k_sensitivity.json`, seed 20260813, 2000
  trials per cell, all four figures computed by `texture_k_check.py` and not
  by arithmetic here). 0.731 is **above** v2's 0.65 bar, so v3's declared
  minimum is the stricter bar on v2's own ruler, by 0.081 of AUC. The claim a
  redesign accused of bar-lowering must be able to demonstrate is
  demonstrated.

  **Texture disclosure** (G17). That mapping was measured at the **matched
  (0.60, 0.50) texture, which §11.3 retires as inadmissible**, and revision 2
  flagged the retirement on every other number drawn from a retired texture
  but not on this one. The retirement rule governs *power claims*, and a ruler
  mapping is not a power claim — the quantity being mapped is a geometric
  relationship between two ways of averaging rank percentiles over the same
  simulated record — so the rule does not forbid quoting it. It is flagged
  here because the omission was conspicuous, and because this mapping is the
  whole answer to the bar-lowering charge.

  **The mapping at the primary texture — MEASURED, prerequisite 3(d)
  discharged 2026-08-13.** At the primary (0.40, 0.55) texture, **event-AUC
  0.75 maps to segment-AUC 0.7277** (0.7289 / 0.7276 / 0.7266 at
  n = 35 / 50 / 65; `data/prereq_3d_v2_ruler_primary.json`, seed 20260912,
  2000 trials per cell), which is **0.0777 above** v2's sealed bar of 0.65.
  The retired matched texture's 0.7311 stays quoted above as the prior
  measurement; the primary-texture figure is **0.0034 lower**. The direction
  of the continuity claim is unchanged and its magnitude barely moves, and it
  now rests on the texture this registration actually uses rather than on a
  retired one. The measuring script reproduces `texture_k_check.py`'s F23
  procedure exactly and changes one thing — the texture, read at runtime from
  the §4-pinned `data/texture_quantile_retune.json` after a hash check, with
  the primary texture's own `k* = 2.9104` substituted for the retired
  texture's `K_STAR = 3.1907` in the k grid. *That substitution is the
  measuring agent's reading of "the v2-ruler mapping", flagged by it and
  carried here rather than resolved silently* (`docs/PREREQ_3CDE.md`,
  interpretation 5): holding `K_STAR` fixed at the new texture would have put
  the grid off the declared rung and made the two mappings differ in two ways
  at once.
- **Benchmark convention.** 0.70–0.80 is the conventional "acceptable / fair
  discrimination" band for an AUC-type statistic (Hosmer–Lemeshow and
  successors). 0.75 sits at its midpoint. A model whose discrimination fell
  below that band would not be worth the engine.
- **Declared blind.** No statistic relating the predictors to the radiocarbon
  record has been computed by anyone. The bar cannot have been
  reverse-engineered from an observed effect because no observed effect exists.
- **0.80 was rejected as bar-set-at-power, and stays rejected.** The power
  study said so in terms: "declaring 0.80 would be transparently
  bar-set-at-power and the referee should refuse it." Revision 1 nevertheless
  registered 0.80 as a delayed fallback. That is deleted (§7.3): a minimum
  interesting effect that moves with sample size is not a minimum interesting
  effect, and disclosure does not convert a power-determined bar into a
  scientific one.

## 7. Seal condition and trigger

### 7.1 The trigger — conjunctive **[RULED — Lewis, 2026-08-11, accepting F2]**

**AMENDED 2026-08-13: this trigger now schedules Look 2** (§7.4). Everything
in this subsection stands word for word — the conjunctive form, both arms,
their separate justifications, the ruling record and the cost paragraph — and
the single change is what the trigger *fires*. In the one-shot design it fired
the run; under the two-look amendment it fires the **second** look, whose
corpus freezes when it fires (§3.3, amendment block). Look 1 does not consult
this trigger at all and needs no exhaustion condition: it runs at the seal,
against the corpus frozen there.

**Registered trigger, both arms required:**

    n_raw ≥ 55   AND   Σ_j min(c_j, 3) ≥ 50

both at r30, on the unspent radiocarbon record, after the coordinate pass
(§3.1) and the assignment re-verification (§3.2).

**The raw arm carries the power guarantee. The weight arm carries the
anti-gaming guarantee.** They are separate objectives and one number cannot
serve both, which is what the referee established and what revision 1 got
wrong.

*Why the weight arm exists.* Events landing on a segment already holding three
events add `+1` to a raw count and `+0` to the statistic. At the snapshot four
segments are at or over the cap (411 with 5, 383 with 4, 419 with 4, 414 with
3), and the hunter knows which. A raw-count trigger can therefore be advanced
by acquisitions that do not advance the test's power — no bad faith required,
just picking the cheapest paper on the list. The failure mode is not inflated
type I error (saturated events dilute, they do not bias); it is that the
trigger stops guaranteeing the thing it exists to guarantee. `min(c_j, 3)` is
a function of the count vector alone, exactly as predictor-blind as a raw
count, which is what makes free monitoring legitimate under Amendment 1.

*Why the raw arm exists.* Nothing in any power artifact is indexed by weight;
the power grid is indexed by `n_ev`. Revision 1 projected "effective weight 50
≈ 54–55 raw events" off the snapshot's cap-loss ratio and treated the
projection as a guarantee. The ratio is not fixed — it is a function of where
the hunt sends its acquisitions, and the weight arm itself steers them. If
every remaining acquisition lands on an empty segment, which is precisely what
`docs/DATA_HUNT.md` Band A is built to do, then each event adds +1 raw and +1
weight and weight 50 is reached at raw n = 54. **The weight trigger fires
earliest exactly when the hunt is most disciplined.** That projection is
deleted; the conjunctive form makes it unnecessary.

*Ruling record* (§3.3 clause 3). The workorder's originally approved wording
was "≥ 50 unspent events @ r30" (raw). On 2026-08-11 Lewis re-expressed it in
effective weight, following the measurement in §7.2 and the same day's
ingestion of Ras al-Hadd HD-1 (+1 raw, +0 weight onto cap-saturated segment
419), which demonstrated the gaming failure mode on real data. Referee finding
F2 then showed that the weight arm alone does not deliver the power it was
sold as delivering, and on 2026-08-11 Lewis accepted the conjunctive form. Both
changes are dated, evidence-driven, pre-seal, and predictor-blind: trigger form
selects how many events are required, not which events exist.

*Cost.* From the snapshot (38 raw, 34 weight) the gap is **17 raw events and
16 units of weight**, and every weight unit must land on a segment with cap
headroom. `docs/DATA_HUNT.md` §3 is denominated this way; its Band A targets
(Dholavira → segment 126, Balakot → 172, Kalba → 402) were chosen to carry
full weight.

Counting the trigger is free and may be monitored continuously (Amendment 1
§2). Sealing when a predictor-blind count crosses a pre-declared line is not
optional stopping, because the stopping rule cannot see the outcome.

### 7.2 The power basis, in full, with nothing interpolated

Everything in this section is a measured cell with an artifact, a seed and a
trial count. **No number in this section is interpolated**, and §8.4's
reporting rule forbids interpolation in the published power sentence.

**The texture underneath it all.** Every row below is measured at the
**primary texture** — `frac = 0.40`, `geom_p = 0.55`, physics exponent
`k* = 2.9104` — which is the texture the registered admissibility convention
selects (§11). The textures used by revision 1 are **retired as inadmissible**
and their (higher) power figures are unavailable to this registration. That
retirement is the single largest reason the numbers below are worse than
revision 1's.

**Tier 2, capped3, R1 (the registered procedure), physics DGP at the declared
minimum effect.** Realized Tier-1 eAUC is given per cell, because a row label
is not a measurement (F26).

| n | realized eAUC | Tier-2 power (R1) | SE | R0 baseline | artifact / seed / trials |
|---|---|---|---|---|---|
| 45 | 0.7501 | **.656** | .0075 | .605 | `tier2_rescue_stack.json` / 20260904 / 4000 |
| 50 | 0.7492 | **.693** | .0073 | .644 | `tier2_rescue_stack.json` / 20260904 / 4000 |
| 55 | 0.7486 | **.740** | .0069 | .686 | `tier2_rescue_stack.json` / 20260904 / 4000 |
| 60 | 0.7486 | **.772** | .0066 | .728 | `tier2_rescue_frontier.json` / 20260903 / 4000 |
| 65 | 0.7499 | **.809** | .0062 | .760 | `tier2_rescue_frontier.json` / 20260903 / 4000 |
| 70 | 0.7485 | **.826** | .0060 | .789 | `tier2_rescue_frontier.json` / 20260903 / 4000 |

Standard errors at n = 45–55 are recorded in the stack artifact
(`power_se`); at n = 60–70 the frontier artifact records the fire rate and the
trial count but not the SE, so the three values there are binomial standard
errors computed as `sqrt(p(1−p)/4000)` from the artifact's own numbers. They
are arithmetic on measured quantities, not measurements, and are marked as
such here.

Revision 3 read this table as: "**The measured 80% crossing for R1 is n = 65 —
at .809 ± .0062**, i.e. with a 95% interval of [.797, .821] (G24). It is not
reached at n = 60 (.772 ± .0066). R0 does not reach it at any n ≤ 70." The
first sentence **does not survive revision 4's measurement campaign and is
corrected below**; the second and third stand.

**The n = 65 cell is now a three-artifact cell, and the crossing is at 0.80
rather than above it** **[AMENDED 2026-08-13; G13's rule applied to a third
artifact]**. Three measurements of Tier-2 R1 power at n = 65, α = .05, capped3,
primary texture, physics DGP:

| measurement | value | trials | seed | artifact |
|---|---|---|---|---|
| A | **.809** ± .0062 | 4000 | 20260903 | `tier2_rescue_frontier.json` |
| B | **.7991** ± .0028 | 20,000 | 20260916 | `seq_power_grid.json` |
| **pooled** | **.8007 ± .0026** | **24,000** | — | trial-weighted mean of A and B |

A and B differ by .0099, which is **1.45 standard errors of the difference** —
ordinary Monte Carlo disagreement, not an error in the prior work, and exactly
the situation G13's rule was written for. **The pooled figure is arithmetic on
measured quantities, not a measurement**, and is marked as such: it is the
trial-weighted mean `(.809 × 4000 + .7991 × 20,000) / 24,000`, with a binomial
standard error taken at 24,000, and both inputs are quoted beside it so the
arithmetic is checkable — the same treatment this section already gives its
other pooled rows.

**The correction that follows, stated plainly.** Revision 3 wrote that the
threshold "sits about 1.5 standard errors above 0.80". That was true of
measurement A alone and **is not true of the pooled evidence**: at 24,000
trials the crossing sits *on* the bar, .8007 against .8000, a quarter of one
standard error. **That sentence is struck.** Wherever the crossing is quoted in
this document — §8.2's Tier-2 branch, §8.4's power sentence — the standard
error still travels with it, for the reason G24 gave; what may no longer travel
with it is the claim of margin.

**Under the amendment the threshold is not 65 at all — it is 70 on the primary
texture, and 80 on both** **[AMENDED 2026-08-13; §7.4; the 70 → 80 move is the
round-4 ruling on J6, recorded after the crossing table below]**. Look 2 runs
Tier 2 at α₂ = .045, not at .05,
and the crossing was located there by measurement on the extended grid
(`data/seq_power_grid.json`, field `tier2_080_crossing`, computed on the
measured n grid and never by interpolation, per §8.4 rule 2):

| texture | α | Tier-2 power at n = 65 | at n = 70 | crossing |
|---|---|---|---|---|
| primary | **.045** (Look 2) | .7837 ± .0029 | **.8124 ± .0028**, CI [.8069, .8179] | **n = 70** |
| primary | .05 (one-shot reference) | .7991 ± .0028 | .8257 ± .0027 | n = 70 |
| pessimistic | **.045** | .7559 ± .0030 | .7746 ± .0030 | n = 80 (.8220 ± .0027) |

At α = .045 the primary-texture crossing is bracketed tightly between two
measured cells — n = 65 sits 5.6 SE *below* the bar and n = 70 sits 4.4 SE
*above* it — and **both locators agree**: the smallest measured n whose point
estimate reaches 0.80 and the smallest whose lower 95% bound does are both 70.
No interpolation is needed to state it, and this is a firmer number than the
one it replaces, which rested on a single 4000-trial cell.

**Which locator §8.2 uses, registered: the lower 95% bound.** The two can
differ — on this grid the α = .03 row crosses at n = 80 on the point estimate
(.8027 ± .0028) but **not at any measured n** on the lower bound (.7972) — and
a threshold stated on point estimates alone would claim a crossing the evidence
does not support at 95%. At the registered Look-2 α = .045 the question does
not arise, because both locators give 70; the rule is registered anyway so that
it cannot be chosen later.

**Which texture the threshold must hold on — REGISTERED: BOTH admissible
arms, so the threshold is n = 80** **[RULED — Lewis, 2026-08-13, round 4,
adopting the referee's J6 remedy 1]**.

*What revision 4 registered, and why it was wrong.* Revision 4 set the
threshold on the primary texture, "consistent with §7.2's opening rule that the
primary texture carries the registered power claim and the pessimistic arm is a
reported bracket rather than a bound (§11.3)". **That precedent is real but it
is about a different kind of object.** "The primary texture carries the
registered power claim" governs *what number is reported* in §8.4's sentence,
where the pessimistic arm travels alongside as a bracket and the reader sees
both. T2-2's threshold is not a report; it is **the gate that decides whether a
negative finding may be stated at all**, and §8.2's own justification for
having the gate is that "below the measured crossing it should not be a finding
at all". On the pessimistic arm n = 70 is not above the crossing — it is
.7746 ± .0030, a full 8 standard errors below 0.80 — so at n = 70 a T2-4
negative would have been stated under one admissible texture at 81% power and
under the other at 77%. Everywhere else in this document, where a choice
governs whether a *claim* may be made rather than what number accompanies it,
the registration takes the conservative branch (T2-2 unconditional below
threshold; the straddle rule converting Fail to Inconclusive and never the
reverse; branch 4 one-sided on the upper bound). Citing a precedent about
reporting as though it settled a question about claiming was the one place the
document broke that pattern, and it broke it in favour of statability.

*Registered.* **`T2_NEGATIVE_MIN_N = 80`** (§8.2, §14) — the smallest measured
n at which the 80% crossing is reached on **both** admissible arms at the
registered Look-2 α₂ = .045, **on both locators**:

| texture | Tier-2 power at n = 70, α = .045 | at n = 80 | crossing (point estimate / lower 95%) |
|---|---|---|---|
| primary | .8124 ± .0028 | **.8534 ± .0025** | n = 70 / n = 70 |
| pessimistic | .7746 ± .0030 | **.8220 ± .0027** | n = 80 / n = 80 |

(`data/seq_power_grid.json`, field `tier2_080_crossing`, seeds 20260943 /
20260944 / 20260945 / 20260946, 20,000 trials per cell; located on the measured
n grid and never by interpolation, per §8.4 rule 2.)

**The reasoning that located 70 is retained above, as the primary-texture
crossing record**, because it is the measurement §8.4's power sentence quotes
and the record of what the primary arm delivers; what it no longer is, is the
claim gate. The locator rule registered above — the lower 95% bound — is
unchanged and gives 80 on both arms here too.

*What this costs, booked here and in §13.18.* The threshold now sits 25 events
above the §7.1 trigger and roughly 30 above `docs/DATA_HUNT.md` §6's ~42–52
record ceiling. **T2-4 is therefore unreachable on any realistic path** —
which §13.18 already said of 70, and says more strongly of 80 — so this ruling
changes the *statability* of the Tier-2 negative branch and not its practical
reachability. The pessimistic figure is still disclosed wherever the threshold
is quoted (§8.4 rule 5), but the disclosure now reports an arm that **reaches**
the bar at the threshold rather than one that misses it.

**Where two artifacts measure the same cell, both are quoted** (G13). Three
quantities in this document were measured twice on hash-pinned artifacts, and
revision 2 quoted one of each without saying the other existed. Every pair
agrees inside ~1.3 Monte Carlo standard errors, so no gate is breached and no
number is wrong — but two of the three choices happened to favour the package,
and a range over one cell and a range over two are different evidence:

| quantity | measurement A | measurement B | pooled |
|---|---|---|---|
| R0, capped3, n = 50, Tier 2 | **.6438** ± .0076 (`tier2_rescue_stack.json`, seed 20260904, 4000) | **.6295** (`tier2_rescue_finalists.json` `cells[1].tier2_fire["ols\|K1\|raw\|minp"]`, seed 20260902, 4000) | .6367 over 8000 |
| R1, capped3, n = 50, Tier 2 | **.6925** ± .0073 (stack, 20260904, 4000) | **.6853** (finalists `cells[1].tier2_fire["ols\|K1\|strat\|gate"]`, 20260902, 4000) | .6889 over 8000 |
| R1 geometry-DGP fire rate (§9.2) | **.0537** (stack, geo DGP n = 55, 20260904, 4000) | **.0615** (`tier2_rescue_frontier.json` `part_c_verdict["1.0"].geometry_dgp_fire_rate`, geo DGP n = 55, 20260903, 2000) | .0563 over 6000 |

**The preference is pinned here, before the seal, and it is the stack**: it is
the only end-to-end run of the full registered stack — the same trials, the
same seed and the same artifact carry R0, R1, the sizes and the specificity,
so the differences quoted are within-artifact differences rather than
cross-seed ones. The §7.2 table's R0 column and R1 column are therefore both
the stack's, and the R1 gain is a comparison of two variants on identical
trials. The second measurement is quoted beside it wherever the first appears.

**A correction to the baseline that the registration must carry — re-derived**
(F-package item E5, as corrected by G3). Revision 2 stated that re-running the
unmodified registered machinery at three fresh seeds gave 0.6385 / 0.6395 /
0.6450 at 2000 trials each, pooling to 0.641 ± 0.006 over 6000. **Those three
numbers are in no committed artifact and that paragraph is deleted.** The
referee traced them: 0.6385 is `tier2_rescue_screen.json`'s R0 cell (2000
trials, seed 20260901) and is correct; 0.6395 is a *log1p* cell under a K = 2
blocked null in `tier2_rescue_finalists.json` — neither the registered
transform nor the registered null; 0.6450 exists nowhere. That is the F5/F9
failure recurring verbatim in new text, in the evidentiary base of a one-shot
test, and §8.4 rule 4 forbids it.

Re-derived from the four cells that exist, all R0 (γ = 0, min-p), capped3,
n = 50, Tier 2, at the primary texture:

| cell | value | trials | seed | artifact |
|---|---|---|---|---|
| 1 | 0.611 | 1000 | 20260815 | `texture_quantile_retune.json` |
| 2 | 0.6385 | 2000 | 20260901 | `tier2_rescue_screen.json` (`linear\|raw\|minp`) |
| 3 | 0.6295 | 4000 | 20260902 | `tier2_rescue_finalists.json` (`ols\|K1\|raw\|minp`) |
| 4 | 0.6438 | 4000 | 20260904 | `tier2_rescue_stack.json` (R0) |
| **pooled** | **0.6347 ± 0.0046** | **11,000** | — | trial-weighted mean of rows 1–4 |

The pooled figure is arithmetic on measured quantities, not a measurement, and
is marked as such — the same treatment §7.2 gives its binomial standard
errors. Two things follow, and the registration carries both. **First**, the
original 0.611 cell is a low draw at **1.5 standard errors** below the pooled
estimate, measured against that cell's own binomial SE of 0.0154 at 1000
trials: ordinary Monte Carlo noise, not an error in the prior work. Revision
2's "1.9 standard errors" was the same calculation against the withdrawn 0.641
pool. **Second**, cells 3 and 4 measure the identical
quantity at identical trial counts and disagree by 0.0143, which is **1.3
standard errors of their difference** — visible disagreement between two
honest 4000-trial runs on different seeds, stated rather than resolved.

**The registered baseline for the comparisons in the table above is .644 at
n = 50** — cell 4, measured in the same artifact and on the same trials as the
R1 candidates, which is what makes the +4.9-point gain a within-artifact
comparison. Nothing decisional reads the R0 baseline: no verdict, no branch
and no claim sentence consults it. It exists so that the gain attributed to
the rescue package is not inflated by borrowing a low baseline, and the
direction of revision 2's error was **against** the package's interest —
correcting 0.611 upward shrank the headline gain from +8.2 points to +4.9.

**Two independent end-to-end measurements of the registered procedure exist,
and quoting the stack is a disclosed choice** (G3, closing requirement). At
n = 50 the registered procedure (R1: γ = 1, λ = 1, Tier-1-gated) measures
**.6925** in the stack and **.6853** in the finalists, both at 4000 trials on
disjoint seeds. This document quotes .693 throughout, for the reason pinned
above. A reader preferring the finalists cell should read the §7.2 table's
n = 50 row as .685, which moves no threshold and no verdict.

**Tier 1, capped3, min-p, primary texture** (`data/texture_quantile_retune.json`,
seed 20260815, 1000 trials; n = 70/80 from `data/power_075_n70_80.json`, seed
20260816):

| n | 50 | 55 | 60 | 65 | 70 | 80 |
|---|---|---|---|---|---|---|
| Tier-1 power | .862 | **.918** | .926 | .952 | .966 | .987 |

**Tier 1 is powered at the trigger and is not the constraint. Tier 2 is.**

**The declared gap in the Tier-1 figures is CLOSED — prerequisite 3(a)
discharged 2026-08-13.** Those cells were measured with the γ = 0
(unstandardised) aggregation, which was the registered statistic at the time,
while §5.2 standardises at both tiers. Tier-1 power under the registered γ = 1
is now measured (`data/seq_power_grid.json`, field `prereq_3a`, α = .05,
primary texture, 20,000 trials per cell):

| n | Tier-1 power at γ = 1 | SE | seed | the γ = 0 row above | change |
|---|---|---|---|---|---|
| 50 | **.9055** | .0021 | 20260913 | .862 | **+.0435** |
| 55 | **.9233** | .0019 | 20260914 | .918 | +.0053 |
| 60 | **.9448** | .0016 | 20260915 | .926 | +.0188 |
| 65 | **.9554** | .0015 | 20260916 | .952 | +.0034 |

**There is no loss, and the declared gap closes in the package's favour**: γ = 1
is at least as good as γ = 0 at every n, by between 0.3 and 4.4 points. Two
cautions travel with the comparison and are stated rather than buried. The
γ = 0 row is 1000 trials at seed 20260815 (SE ≈ .011), so the +.0053 and
+.0034 rows are inside noise and only the n = 50 and n = 60 gains are
individually resolved; and the two rows come from different seeds, so this is a
cross-seed comparison, unlike the within-artifact R0/R1 comparisons this
section prefers. What is claimed is the direction, which is consistent across
all four n. Limitation §13.17 is retired.

**The pessimistic bracket arm.** The second admissible texture,
`frac = 0.30`, `geom_p = 0.40` (mean-matched; `k = 4.1199`), is carried as the
pessimistic arm of a two-point texture bracket (§11). Tier-2 capped3 under the
**R0** procedure (`data/power_075_n70_80.json`, `merged_by_texture`):

| n | 50 | 55 | 60 | 65 | 70 | 80 |
|---|---|---|---|---|---|---|
| Tier-2 (R0, pessimistic arm) | .603 | .635 | .667 | .761 | .743 | .799 |
| Tier-1 (R0, pessimistic arm) | .873 | .882 | .903 | .954 | .949 | .966 |

Two disclosures travelled with this row in revision 3. **The first is now
retired by measurement; the second stands.**

**Retired — prerequisite 3(b) discharged 2026-08-13.** Revision 3 said "R1 was
never measured under the pessimistic texture — the rescue study's own declared
limitation 1 — so the row is R0 and the registered procedure's power there is
unknown". **R1 on the pessimistic arm is now measured**
(`data/seq_power_grid.json`, field `prereq_3b`, α = .05, 20,000 trials per
cell): n = 50 **.6587 ± .0034** (seed 20260919), n = 55 **.6908 ± .0033**
(20260920), n = 60 **.7347 ± .0031** (20260921), n = 65 **.7709 ± .0030**
(20260922). Against the R0 row above the R1 gain is **+5.6 / +5.6 / +6.8 /
+1.0** points. Three of the four match the ~5-point R1 gain measured on the
primary arm; the n = 65 comparison is the odd one, and the reason is on the R0
side — the second disclosure below. **The R1 row is the better row** and
supersedes the R0 row for the registered procedure: it is single-procedure,
single-trial-count and monotone in n. Limitation §13.16 is retired.

**Standing.** The R0 row above mixes seeds across n and is therefore not
monotone (.761 at n = 65 against .743 at n = 70); at 1000 trials the Monte
Carlo SE is ≈ 0.014, so the dip is noise and the n = 65 value must not be read
as a local peak. This disclosure travels with the R0 row wherever it is quoted.

**The Look-indexed pessimistic cells the amendment actually quotes** are at the
split alphas, not at α = .05, and are tabulated in §7.4.

**The honest summary of the whole power basis.** No admissible design reaches
80% Tier-2 power at any n the record can realistically deliver.
`docs/DATA_HUNT.md` §6 estimates a ceiling of **~42–52 raw events** — below
the trigger itself, which is the fact §7.3, §8.2 and §13.18 are the response
to. *Two caveats on that estimate, disclosed because this document leans on
it*: it is a bucket-by-bucket projection, not a measurement, and it was
computed when the record held 35 events, whereas the ledger now reads 38, so
the arithmetic of its "gap" row is stale even though its bucket totals are
not. Prerequisite 9's reconciliation regenerates it from the ledger; the
frozen hunt list records the same inconsistency in its
`caveats_at_freeze` field. R1's measured crossing **on the primary texture** is
**n = 70** (the registered claim gate is **80**, the both-arms crossing —
§8.2, §14) — at the
amendment's Look-2 α = .045 it is .8124 ± .0028 there against .7837 ± .0029 at
n = 65, and even at α = .05 the pooled n = 65 cell reads .8007 ± .0026, on the
bar rather than above it (amended above; revision 3 read this crossing as
n = 65 at .809 ± .0062). The ceiling on the entire family is close by and
was measured: a **diagnostic procedure handed the DGP's own generating
mechanism in advance** — which no real analysis can be — reaches only **.774**
at n = 50 (`data/tier2_rescue_finalists.json`, seed 20260902, 4000 trials) and
**.878** at n = 65 (`data/tier2_rescue_frontier.json`). The shortfall lives in how much physics
signal survives residualization, not in how the surviving signal is
aggregated, and no aggregation change can retrieve it. §7.3 and §8.2 are the
registration's response, and neither of them is a way of making the number
look better.

### 7.3 If the record stalls: the underpowered seal **[RULED — Lewis, 2026-08-11, accepting F13]**

**AMENDED 2026-08-13: everything in this subsection now governs Look 2 only**
(§7.4). The exhaustion machinery of clauses 1–4, the frozen hunt list, the
2027-06-30 date and the underpowered-seal option are **retargeted, not
deleted**: they schedule and condition the *second* look. Look 1 needs no
exhaustion condition at all, because it does not wait for anything — it runs at
the seal, on whatever the corpus then holds, and its declared α does not move
with `n`.

*Ruling record* (§3.3 clause 3). On 2026-08-13 Lewis first proposed shortening
the "≥ 90 days" arm of clause 2's documented-unobtainable disposition, and then
**walked that proposal back**, which was his to do while this document is a
DRAFT. The two-look amendment supersedes the question rather than answering it:
the pressure the shortening was meant to relieve — a long wait before *any*
look at the record — is relieved by Look 1 instead, and clause 2's 90-day
requirement stands unamended. Recorded because H11 established that sub-65
discretion must not be able to select a verdict, and because a walked-back
proposal that leaves no trace is indistinguishable from one that was never
made.

Under the amendment the **underpowered seal is an underpowered Look 2**: if it
is exercised, Look 2 runs at the count then held, at its α₂, with the power
sentence of §8.4 filled from the Look-2 template. Look 1 will already have run
and will already have returned its verdict, and a Look-1 CONTINUE does not
license re-reading Look 1's numbers at Look 2's α (§8.2, T2-C and T1-C).

Revision 1 registered a "restricted-scope seal" that re-declared the minimum
interesting effect at 0.80 if the record stalled. **That is deleted in full.**
The declared minimum interesting effect is **event-AUC 0.75, permanently**, and
does not move with the sample size. Registering the value the power study
explicitly refused, as a delayed option, with a stall date chosen while already
knowing the record's estimated ceiling sits below the trigger, would have made
the refused bar the *probable* path.

**Registered replacement — the underpowered seal.** If the conjunctive trigger
of §7.1 has not been satisfied by **2027-06-30**, or if the **frozen** hunt
list of clause 1 — frozen 2026-08-13, before this document is sealed, so that
it can be exhausted before the seal rather than only after it (G10) — is
exhausted before that date in the sense defined below, Look 2 **runs** —
exactly once — at the count then held.

**"May" is amended to "runs"** **[RULED — Lewis, 2026-08-13, round 4, with the
referee; J10]**. This clause read "Lewis **may** — exactly once — seal and run
at the count then held", which contradicted §7.4.2's mechanical schedule
("whichever comes first") and, more seriously, left a post-Look-1 decision
about `n` in the hands of a party who has seen the effect. Under the one-shot
design the same ambiguity was benign and was audited as such for a blind
decision-maker (H11, G32); the amendment makes the decision-maker unblinded, so
the discretion is **removed**, not disclosed. §7.4.2 governs: Look 2 runs at the
first of the three events, with no discretion, and this subsection now says the
same thing. Declining to run Look 2 is not an option the registration offers;
if Look 2 nevertheless does not run for a reason outside the registration's
control, §12.1's terminal-report clause governs and the unspent α₂ lapses. Everything in this document is
unchanged: the minimum interesting effect stays 0.75, branch 4 and §8.2 still
compare against 0.75, the cascade is untouched. What changes is that the
report must state, verbatim and in every claim sentence and in the abstract,
that the test was run below the sample size registered for the declared
minimum interesting effect, **with the measured power at the observed n stated
as a number** taken from §8.4's filling rule. Nothing is retreated except the
power, which is a fact rather than a choice.

The date is pinned now precisely so that "the record stalled" cannot be
declared after watching the count's trajectory.

**"Exhausted", defined so it cannot be reached by editing a markdown file**
(F14). `docs/DATA_HUNT.md` is a living document and its Band A–D list can be
shortened. Therefore:

1. **The Band A–D target list is frozen — as of 2026-08-13, at the close of
   referee round 2** — into hash-pinned `data/hunt_list_at_seal.json` (§4,
   row 11; SHA-256 `f0711bea…`; **22 targets**, 4 Band A / 5 B / 9 C / 4 D;
   at the freeze, 3 obtained-and-ingested, 1 obtained-and-yielded-zero-events,
   18 open, 0 documented-unobtainable; `exhausted: false`). The file records
   the source document's own SHA-256 (`b14b8239…`) and commit (`12235af`), and
   the ledger hash it was denominated against.

   **Revision 2 froze this list at seal, which made the second trigger of
   §7.3 circular** (G10): the exhaustion of a list that does not exist until
   the seal was registered as one of the two events that may *open* the seal,
   so the disjunct was unevaluable before the seal and vacuous after it, and
   the only reachable route to an underpowered seal was the date. Freezing it
   now makes exhaustion an evaluable condition on a fixed object, which is
   what F14 asked for.

   *Conflict named.* G10 also required that prerequisite 9's `docs/DATA_HUNT.md`
   reconciliation be moved **ahead of** the freeze, so that the frozen list
   would be denominated in the ruled conjunctive trigger. **It was not**: the
   list was frozen first, and the reconciliation remains prerequisite 9. The
   freezing script recorded the discrepancy rather than papering over it, and
   `caveats_at_freeze` in the artifact states it in terms — DATA_HUNT's header
   table still carries the pre-ruling single-arm trigger ("≥ 50 unspent events
   @ r30", "gap 16 weight-units"), and its §2/§3/§5/§6 still quote 35 events
   against the ledger's 38. What that affects is the document's framing of the
   *gap*; the **identity and recorded yield of every frozen target are
   transcribed from DATA_HUNT §3 at the pinned commit** and are unaffected by
   how the gap is denominated. Prerequisite 9 stands, and the reconciliation
   may not add or remove a target from the frozen list — under clause 3,
   adding is always permitted and never changes the exhaustion test, and
   removal never counts toward it.
2. A target is **exhausted** when it has one of exactly three recorded
   dispositions: *obtained-and-ingested*; *obtained-and-yielded-zero-events*;
   or *documented-unobtainable after ≥ 3 dated, recorded acquisition attempts
   spanning ≥ 90 days*.
3. **Adding targets is always permitted. Removing a target never counts
   toward exhaustion.**

   *Amended 2026-08-13, round 4 (J1).* Adding targets remains permitted and
   still never changes the exhaustion test. **What a post-Look-1 addition can
   no longer do is enter the Look-2 confirmatory evidence base**: under §3.3's
   ruled block (as restated per J19), `c` at Look 2 is the Look-1 frozen
   corpus plus the post-Look-1 increment from targets carried by
   `data/hunt_list_at_seal.json` or the pre-Look-1 addendum
   `data/hunt_list_addendum_prelook1.json`. A target added after the Look-1 run
   is pursued, ingested and reported — as exploratory, separately from `c`.
4. Exhaustion of the list is reached only when **every** target on the frozen
   list carries one of the three dispositions (H9: "sealed" was a leftover
   from the pre-G10 wording — the list froze on 2026-08-13, before any seal).

### 7.4 The two-look schedule and the per-tier α split — REGISTERED **[RULED — Lewis, 2026-08-13]**

This subsection is new in revision 4 and is the amendment. It registers *when*
the test runs and *what α each run spends*. It changes no statistic, no ruler,
no texture and no threshold except the one §7.2 has just re-measured.

#### 7.4.1 Why a second look exists at all

The sealed one-shot design runs once, at the §7.1 trigger. Lewis's position on
2026-08-13 was that waiting for a trigger the record's own estimated ceiling
may never reach (§7.2, §13.18) means possibly never looking at all, and he
wanted to look now. The proposal he first made — run at the current corpus,
examine the result, and if it disappoints, discard it and run again later on a
fed corpus as though the first run had never happened — **was refused, and the
refusal is recorded in Appendix B item 3** so that it cannot be re-proposed
after a disappointing Look 1. What survives of the proposal is its legitimate
form: a **planned interim analysis**, declared in full before either look
happens, paid for out of the α the design already has.

#### 7.4.2 The schedule

> **Look 1** runs at the seal, against the corpus frozen at the seal commit
> (§3.3, amendment block). It consults no trigger and no exhaustion condition.
>
> **Look 2** runs at the §7.1 conjunctive trigger (`n_raw ≥ 55` **and**
> `Σ min(c_j,3) ≥ 50` at r30) **or** at §7.3's date of **2027-06-30** or the
> exhaustion of the frozen hunt list, **whichever comes first**, against the
> corpus frozen at that moment. **This schedule is mechanical and governs; no
> discretion attaches to any of the three events** (round 4, J10; §7.3 as
> amended). Look 2 requires a fresh ledger freeze; the §3.2 assignment
> recomputation and the §11.4 texture check are re-run against it. **Only
> events from targets identified before the Look-1 run enter `c`** (§3.3,
> ruled block).
>
> **A tier that terminates at Look 1 does not run at Look 2** (§8.2). A tier
> that returns CONTINUE at Look 1 runs at Look 2 at its α₂, against the fed
> corpus, and its Look-1 numbers are reported but are not re-read at the
> Look-2 threshold.

There is no third look, ever. The α is exhausted after Look 2.

#### 7.4.3 The α split — PINNED

Registered, per tier, before either look:

| tier | α₁ (Look 1) | α₂ (Look 2) | family-wise total |
|---|---|---|---|
| **Tier 1** | **.02** | **.03** | **.05** |
| **Tier 2** | **.005** | **.045** | **.05** |

All comparisons remain one-sided, as in §5.4. §5.4's `α = 0.05` is the
**family-wise** per-tier level and is unchanged; what revision 4 registers is
how each tier's .05 is divided between the two looks. The 324 grid cells and
every sensitivity axis in §10 keep their existing treatment: the grid criterion
is positivity, not significance (§8.1), so no α is spent there.

**Why this split rather than a symmetric one.** Measured, at the cells the two
candidate splits actually occupy (`data/seq_power_grid.json`, primary texture,
20,000 trials per cell). Against the symmetric alternative (Tier 1 .01/.04,
Tier 2 .01/.04), which spends the same .05 per tier:

- **Tier 1 gains decisively.** Moving Look-1 α from .01 to .02 buys **+12.3
  points** of Look-1 power at n = 38 (.6638 against .5407) and costs **−2.6
  points** at Look 2 (n = 55: .8799 against .9060). That is a five-to-one trade
  in favour of the early look, and it is structural rather than lucky: at
  n = 38 Tier-1 power sits on the steep part of its α-curve (.5407 / .6638 /
  .7341 at α = .01 / .02 / .03) while at n = 55 it is flattening near .88–.91,
  so α bought at Look 1 comes out of a cheap part of the Look-2 curve.
- **Tier 2 loses power at Look 1 and the split is still right.** The symmetric
  alternative would give Tier 2 **+8.9 points** at Look 1 (.3106 against .2221
  at n = 38) for **−2.0 points** at Look 2. Read as a power trade alone that
  favours the alternative, and it is refused anyway, for three reasons stated
  here so a reader can weigh them: **(i)** neither .22 nor .31 is a real shot,
  so the 9 points buy a better lottery ticket rather than anything decisional;
  **(ii)** Tier 2's entire realistic case is the fed corpus, since its 80%
  crossing is at n = 70 on the primary arm — and its registered
  negative-claim gate is n = 80 (§8.2, round 4) — while the record ceiling is
  ~42–52 (§7.2,
  `docs/DATA_HUNT.md` §6), so 90% of the Tier-2 budget belongs where a
  threshold can still be crossed; **(iii)** the Tier-2 negative branch is
  α-sensitive in a way Tier 1's is not — at α = .04 the n = 70 cell reads
  .7971 ± .0028 and at α = .045 it reads .8124 ± .0028, so the registered split
  is the one on which the negative branch is statable at all (§8.2).

  **Reason (iii) is WITHDRAWN by the round-4 ruling on J6, and the withdrawal
  is recorded rather than the sentence quietly rewritten** [2026-08-13]. It was
  true of a threshold located on the primary texture: at α = .04 the primary
  crossing is n = 80 and at α = .045 it is n = 70, so the registered split
  bought five events of statability. Under the both-arms threshold now
  registered (§7.2, §8.2) the crossing is **n = 80 at α = .045 and n = 80 at
  α = .04 alike** (`tier2_080_crossing`, both textures, both locators), so the
  symmetric alternative would yield the identical threshold and reason (iii)
  no longer separates the two splits. **The split is unchanged and stands on
  reasons (i) and (ii)**, which are untouched: neither .22 nor .31 is a real
  shot at Look 1, and Tier 2's entire realistic case is the fed corpus. A
  reader recomputing the split's justification should read it as a two-reason
  argument, not a three-reason one.

**Look 1 is a Tier-1 look, and this document says so rather than selling it as
more.** At α₁ = .005 and n = 38, Tier-2 power is **.2221 ± .0029**. The design
gives Tier 1 an early shot and buys Tier 2 a lottery ticket for half a point of
α. That ticket is worth buying only because specificity holds at that α — the
geometry-only Tier-2 fire rate at α = .005 is .0052 at n = 38 (§9.2), well
inside the 2α gate — so a Tier-2 fire at Look 1, however unlikely, would still
be specific.

#### 7.4.4 Why the split is valid, and exactly what is and is not claimed

**Validity — the type-I claim, and the exact condition it depends on**
**[AMENDED 2026-08-13, round 4, J1]**. Each tier tests at α₁ then, if it did
not fire, at α₂. By Bonferroni's inequality the probability that a tier fires
at *either* look under the null is at most α₁ + α₂ = **.05**.

**The bound holds under any dependence between the two looks, PROVIDED the
Look-2 corpus is not selected using information from Look 1.** Revision 4
stated only the first half of that sentence, and the first half alone claims
more than Bonferroni delivers. The union bound
`P(fire at 1 ∪ fire at 2) ≤ α₁ + α₂` is indifferent to *dependence*, but it
still requires each look's **marginal** level to be at most its own α — and
Look 2's marginal level is α₂ only if the Look-2 corpus was assembled without
knowledge of the predictor-vs-site relationship. Look 1 destroys that
blindness, and the corpus keeps growing afterwards. No union bound repairs a
marginal level that is itself wrong.

**What secures the condition is registered, not assumed**: §3.3's ruled block
of 2026-08-13 (as restated per J19) freezes the Look-2 confirmatory evidence
base at the Look-1 seal — `c` at Look 2 is the **Look-1 frozen corpus plus
the increment** from targets carried by `data/hunt_list_at_seal.json` or the
pre-Look-1 addendum `data/hunt_list_addendum_prelook1.json`, so `c` is
monotone across the looks and the Look-2 increment is a function of a
**pre-unblinding decision set** — and the binding no-site-preferences
clause in the same block governs the conduct of every post-Look-1 acquisition
contact. Targets first identified after Look 1 are excluded from `c` and
reported separately as exploratory. Those two clauses are the condition; this
paragraph's bound is claimed on their authority and on nothing else.

*Dependence itself remains unproblematic, and that is why Bonferroni was
chosen.* That is the whole reason Bonferroni was chosen over
joint-null threshold calibration: the two looks run on **nested corpora** —
Look 2's record contains Look 1's — so their statistics are dependent in a way
this design has not characterised, and a method whose validity requires knowing
that dependence would be a method whose validity this registration could not
demonstrate. Bonferroni requires knowing nothing about it. It is merely
conservative, and §7.4.5 prices the conservatism.

**Power — what is NOT claimed.** Every power figure in this document is a
**marginal, per-look** power: the chance that a given tier fires at a given
look at that look's α, at a stated n. **The family power — the chance of
rejecting at *either* look — is not measured anywhere and is not claimed
anywhere.** It cannot be read off this grid, because computing it requires
simulating the joint distribution of two statistics on nested corpora, which
needs a DGP that draws the Look-2 corpus as a superset of the Look-1 corpus and
therefore an answer to "what is the joint distribution of the increment?" —
a design question this registration has not answered
(`docs/SEQ_MEASUREMENTS.md` §5.1, §8). **What may be stated, and all that may
be stated, is the bound**: the family power is at least the larger of the two
marginals and at most their sum. No report of a v3 result may state a
"power of the sequential design as a whole" as a number.

#### 7.4.5 The measured cells, per look

All cells: `data/seq_power_grid.json`, physics DGP at the declared minimum
effect, 20,000 trials, B = 4000, realized eAUC on the declared 0.750 rung
(0.7476–0.7514 across every cell). Per-cell seeds are given because §8.4 rule 4
requires them to travel with any quoted figure.

**Look 1, at α₁** — **the whole measured grid, because filling rule 1 permits a
Look-1 report to quote any of the eight n** **[WIDENED 2026-08-13, round 4,
J13]**. Revision 4 tabulated n = 38 and 40 only, captioned "the two n the
Look-1 freeze can plausibly deliver". That caption was a forecast, not a
measurement: the Look-1 freeze is the seal commit, the seal date is pinned
nowhere in this document, and §8.4 rule 1 reads the whole grid at α₁. The cells
exist and cost nothing to print, so the range the freeze moment spans is
visible here rather than derivable. **n = 40 and n = 50 are now the expected
bracketing cells** — the live board is 41/36 (`a3c7bcb`; J21) and the
manifest's forecast is ~42–46 — and they are bolded as such together with
n = 38, the design-snapshot cell.

| texture | n | realized eAUC | Tier 1 @ α₁ = .02 | Tier 2 @ α₁ = .005 | seed |
|---|---|---|---|---|---|
| primary | **38** | 0.7501 | **.6638 ± .0033** | **.2221 ± .0029** | 20260911 |
| primary | **40** | 0.7504 | **.6885 ± .0033** | **.2410 ± .0030** | 20260912 |
| primary | 50 | 0.7498 | .8000 ± .0028 | .3231 ± .0033 | 20260913 |
| primary | 55 | 0.7497 | .8313 ± .0026 | .3579 ± .0034 | 20260914 |
| primary | 60 | 0.7491 | .8689 ± .0024 | .4039 ± .0035 | 20260915 |
| primary | 65 | 0.7487 | .8885 ± .0022 | .4453 ± .0035 | 20260916 |
| primary | 70 | 0.7486 | .9123 ± .0020 | .4817 ± .0035 | 20260943 |
| primary | 80 | 0.7476 | .9426 ± .0016 | .5429 ± .0035 | 20260944 |
| pessimistic | **38** | 0.7512 | **.6100 ± .0034** | **.1935 ± .0028** | 20260917 |
| pessimistic | **40** | 0.7514 | **.6524 ± .0034** | **.2162 ± .0029** | 20260918 |
| pessimistic | 50 | 0.7509 | .7562 ± .0030 | .2887 ± .0032 | 20260919 |
| pessimistic | 55 | 0.7511 | .7830 ± .0029 | .3251 ± .0033 | 20260920 |
| pessimistic | 60 | 0.7505 | .8309 ± .0027 | .3656 ± .0034 | 20260921 |
| pessimistic | 65 | 0.7504 | .8647 ± .0024 | .4062 ± .0035 | 20260922 |
| pessimistic | 70 | 0.7498 | .8868 ± .0022 | .4345 ± .0035 | 20260945 |
| pessimistic | 80 | 0.7492 | .9242 ± .0019 | .5089 ± .0035 | 20260946 |

**The discretionary range this table displays is [.6638, .9426] at Tier 1 and
[.2221, .5429] at Tier 2** across the measured grid, which is the quantity
§3.3's admissibility argument now prints rather than describing as "only the
power" (J2). **No Tier-2 crossing exists at α₁ = .005 anywhere on this grid**
(`tier2_080_crossing`, `primary|0.005` and `pessimistic|0.005`,
`reached_on_this_grid: false`), which is the measured fact behind §8.2's rule
that a Look-1 Tier-2 non-rejection can never be a finding.

**Look 2, at α₂** — over the n the trigger and the §7.3 date can deliver:

| texture | n | Tier 1 @ α₂ = .03 | Tier 2 @ α₂ = .045 | seed |
|---|---|---|---|---|
| primary | 50 | .8540 ± .0025 | .6821 ± .0033 | 20260913 |
| primary | **55** | **.8799 ± .0023** | **.7207 ± .0032** | 20260914 |
| primary | 60 | .9067 ± .0021 | .7597 ± .0030 | 20260915 |
| primary | 65 | .9205 ± .0019 | .7837 ± .0029 | 20260916 |
| primary | **70** | .9409 ± .0017 | **.8124 ± .0028** | 20260943 |
| primary | 80 | .9635 ± .0013 | .8534 ± .0025 | 20260944 |
| pessimistic | 50 | .8182 ± .0027 | .6409 ± .0034 | 20260919 |
| pessimistic | **55** | **.8360 ± .0026** | **.6726 ± .0033** | 20260920 |
| pessimistic | 60 | .8771 ± .0023 | .7187 ± .0032 | 20260921 |
| pessimistic | 65 | .9046 ± .0021 | .7559 ± .0030 | 20260922 |
| pessimistic | **70** | .9217 ± .0019 | **.7746 ± .0030** | 20260945 |
| pessimistic | 80 | .9492 ± .0016 | .8220 ± .0027 | 20260946 |

**n = 60 is not a sequential cell.** It is carried because prerequisites 3(a)
and 3(b) are stated over n ∈ {50, 55, 60, 65}, and it is tabulated here only so
that §8.4's bracketing rule has a complete grid to read. The grid the filling
rules of §8.4 operate on is **n ∈ {38, 40, 50, 55, 60, 65, 70, 80}**, identical
for both textures and both looks — which is what retires the mixed-arm case of
§8.4 rule 3's H4 paragraph for every cell measured on this grid.

#### 7.4.6 What the amendment costs against the sealed one-shot design

The relevant baseline is the one-shot α = .05 test at the Look-2 corpus, which
is what revision 3 would have run (primary texture):

| tier | n | one-shot α = .05 | Look 2 at α₂ | cost |
|---|---|---|---|---|
| 1 | 50 | .9055 | .8540 | −.0515 |
| 1 | 55 | .9233 | .8799 | −.0434 |
| 1 | 65 | .9554 | .9205 | −.0349 |
| 2 | 50 | .6998 | .6821 | −.0177 |
| 2 | 55 | .7365 | .7207 | −.0158 |
| 2 | 65 | .7991 | .7837 | −.0154 |

**Tier 2 pays 1.5–1.8 points for the early look; Tier 1 pays 3.5–5.2.**
Bonferroni's conservatism is cheap here precisely because both tiers sit on
flat parts of their α-curves at Look-2 n. Against that cost, Look 1 delivers
Tier-1 power of .66 at a corpus the registration has **today**, which the
one-shot design delivers at no point before the trigger fires — and may, on the
project's own ceiling estimate, never have delivered at all.

## 8. Decision rule and claim sentences

Ordered; first match wins; exhaustive and mutually exclusive by construction.
Every quantity named below is defined in §5 or §6 and every comparison names
its tier and its mechanism. The intent is that the run can be executed
mechanically, with no judgement calls, from this section alone.

**How this section is read under the two-look amendment** (§7.4). This section
is executed **once per look**, in full, against that look's frozen snapshot,
with three substitutions and nothing else:

1. **α is the look's registered α**, per tier: Look 1 uses α₁ = .02 (Tier 1)
   and .005 (Tier 2); Look 2 uses α₂ = .03 and .045. Every `< 0.05` and
   `≥ 0.05` comparison below reads the operative α for that tier at that look.
2. **`n` is that look's frozen snapshot's raw count at r30**, not the other
   look's and not the count at the moment of the run.
3. **Look 1 has a third outcome, CONTINUE**, at each tier; Look 2 does not.
   The look-indexed branches are stated at §8.1 (T1-C) and §8.2 (T2-C).

Everything else — the ordering, the robustness conditions, the rulers, the
straddle rule, the bootstrap, the grid criterion, the mandatory Tier-2 report —
is identical at both looks. **A tier that terminated at Look 1 is not
re-evaluated at Look 2.**

**Quantities fixed once, at the primary cell (r30, primary predictor
configuration, B = 10,000), and carried unchanged everywhere afterwards —
"once" meaning once per look:**

- `m*` — the mechanism, selected by §5.3's gate rule (`argmax` of the Tier-1
  standardised statistic, ties to betweenness). **Selected once. Never
  re-selected** — not per grid cell, not per LOSO fold, not per bootstrap
  resample (F17).
- `p_1`, `p_2` — the Tier-1 min-p and the Tier-2 gated p. Both per-mechanism
  Tier-1 p-values are recorded and, where `argmin_m p_m ≠ m*`, reported in the
  abstract (§5.3).
- `n` — **the raw event count at r30 in the frozen snapshot of §3.3 for the
  look being run**, not the count at the moment of the run (G2). At Look 1 that
  is the seal-commit ledger; at Look 2 it is the trigger-firing (or
  §7.3-exercised) ledger. Every threshold comparison in §8.2 and every grid
  lookup in §8.4 reads that look's `n`.
- `eAUC` — the Tier-1 raw-count event-AUC on `m*` (§6.1); `eAUC_w` — its
  capped-weight companion (§6.2).
- `CI` — **`CI_tier1`**, the 95% **locality** bootstrap percentile interval on
  the **Tier-1** `eAUC` (defined below). Every use of `CI` in §8.1 and §8.2 is
  this interval, and every claim sentence that cites it names its ruler
  (§8.3, G11).
- `CI_tier2` — the same locality bootstrap applied to the **Tier-2 residual**
  event-AUC on `m*`. **Descriptive only: it gates nothing** (§6.1 declines to
  put a registered bar on the residual eAUC, per F1). It is computed and
  reported in every report so that the reader of a Tier-2 negative can see an
  interval on the quantity that branch is actually about (G11).

### 8.1 The Tier-1 cascade

0. **Guard (not a verdict).** The run **REFUSES**, producing no verdict, if
   any hash in §4's verify-set fails to match — **including row 6's frozen
   corpus hash and row 9's frozen ledger hash**. The trigger is *not*
   re-evaluated on the corpus as it stands at the moment of the run: under
   §3.3's freeze rule the trigger's satisfaction is a property of the frozen
   snapshot, established when that ledger was committed, and branch 0 checks
   that the run is consuming **that** snapshot (G2). **This paragraph governs
   Look 2**: if no snapshot satisfying §7.1 exists and the underpowered-seal
   option of §7.3 has not been exercised, there is nothing to run Look 2
   against and it refuses. **At Look 1** the guard is the same hash check
   against the seal-commit snapshot (§3.3, amendment block), and no trigger
   condition is evaluated, because Look 1 has none. **At either look the run
   additionally refuses if that look has already been run**: the run script
   refuses to write over an existing `data/result_preregistered_v3_look1.json`
   or `..._look2.json` (§14), **and refuses on a dirty working tree**, and
   **writes its α-ledger row before computing any statistic** so that a look
   which was run leaves a committed trace whatever becomes of its output
   (§12.1, round 4 J3). **At Look 2 the guard also checks §4 row 13**, the
   pre-Look-1 target addendum, since that row and row 11 determine which events
   may enter `c` (§3.3). A refusal is not evidence about H1 and may not be
   reported as one.
1. Grid-median **Tier-1** eAUC on `m*` ≤ 0.5 → **Fail**.
2. Else `p_1 < α` **AND** **Tier-1** eAUC on `m*` > 0.5 in ≥ 80% of the 324
   grid cells **AND** the sign survives leave-one-stratum-out for every
   stratum → **Pass**.
3. Else `p_1 < α` → **Inconclusive**, naming which robustness condition
   failed.
4. Else (`p_1 ≥ α`): **at Look 2**, if the **upper** bound of `CI_tier1` is
   **≥ 0.75** → **Inconclusive**; if the upper bound is **< 0.75** → **Fail**
   (F18). **At Look 1, branch 4 is replaced by T1-C below.**

`α` is the operative Tier-1 α for the look: **.02 at Look 1, .03 at Look 2**
(§7.4). Revision 3 wrote `0.05` in branches 2–4; the constant is replaced by
the look's α and nothing else about those branches moves.

**T1-C — the Look-1 non-fire — REGISTERED** **[RULED — Lewis, 2026-08-13]**.
At Look 1, if `p_1 ≥ α₁ = .02`, the Tier-1 branch returns **CONTINUE**, and
CONTINUE is **not** a verdict about H1:

> **CONTINUE means: this look did not fire, Tier 1's remaining α₂ = .03 is
> carried to Look 2, and nothing whatever is concluded about the hypothesis.**
> It is explicitly **uninformative** — it is not a negative, not a Fail, not an
> Inconclusive-with-a-bounded-effect, and it may not be reported, cited, or
> summarised as evidence of absence.

The reasoning is the reasoning of T2-2, applied one level up. T2-2 routes a
Tier-2 non-rejection below the power threshold to INCONCLUSIVE unconditionally,
even when `CI_tier1` lies entirely below 0.75, because a non-rejection at
insufficient power is a finding about the sample and not about the physics, and
because the alternative is a judgement call at the moment of maximum
temptation. A Look-1 non-fire is the same object with an additional reason: it
was measured at **two fifths** of the tier's α, at the smallest corpus the
design will ever run on. At n = 38 and α₁ = .02 Tier-1 power is
**.6638 ± .0033** (primary texture) — a genuine effect at the declared minimum
is missed about one time in three — and **branch 4's CI comparison is
deliberately not run at Look 1**, so that no bounded-effect language can attach
to a look whose only function is to catch a strong signal early. The asymmetry
is the same one §8.2 registers: a Look-1 fire is a real positive at a
conservative α; a Look-1 non-fire is nothing at all.

`CI_tier1`, `CI_tier2`, both effect rulers, the grid summary and the LOSO signs
are **computed and reported at Look 1 anyway**, descriptively, with no
decisional role and with the CONTINUE language attached (§8.3).

Branch 4 is stated in the standard one-sided form because revision 1's "the CI
includes the minimum" was incoherent at the upper end: a CI lying entirely
*above* 0.75 does not include it, and would have returned Fail on an estimated
effect larger than the declared minimum interesting effect. The one-sided form
is monotone and removes the corner.

The straddle rule of §6.2 applies **to branch 4 only**: if `eAUC` and `eAUC_w`
sit strictly on opposite sides of 0.75, branch 4's Fail becomes
**Inconclusive**, with both values reported. Branch 1 is exempt (G19) — a
below-chance grid median is a sanity failure, not an effect-size judgement —
and a ruler exactly equal to 0.75 does not straddle (G18).

**Grid.** 108 frozen predictor cells (`data/grid_vectors.npz`) × 3 match radii
{15, 30, 50} = **324 evaluated cells**, as in v2. Per cell, on `m*` and at
`B = 1000`: Tier-1 eAUC and Tier-2 residual eAUC. The registered **effect** is
the grid median of the Tier-1 eAUC; the registered **p-value** is the primary
cell's. The 80%-of-cells criterion is **positivity, not per-cell
significance** — the same deliberate, disclosed softening v2 made for power
reasons, and for the same reason: per-cell power at grid settings is well
below 1, so demanding per-cell significance in 80% of cells would be
unreachable under a true effect. The `season = same-season ±2 mo` variant is a
designated variant of the primary configuration, reported alongside the corner
cells, not crossed factorially.

**Leave-one-stratum-out.** For each of the 8 strata, drop that stratum's
segments and its events and recompute Tier-1 eAUC **on `m*`**; require > 0.5
in every case. LOSO does not re-select the mechanism: re-selecting per fold
would put a selection effect inside a robustness check.

**Bootstrap CI — resampled at the locality, not the event** (F19). The CI is
decisional, so its width must reflect how events actually arrive. The DGP the
entire power basis rests on generates events in localities with along-coast
jitter, and §13.11 records that the real record is concentrated the same way;
resampling the `n` events independently assumes exchangeable events and
understates the interval, which biases branch 4 toward **Fail**.

Registered procedure. A **locality** is a maximal run of coast-order-adjacent
occupied segments within a stratum (coast order as in §5.1; runs do not cross
stratum boundaries). Let there be `K` localities at the operative radius —
**computed by `event_ledger.py` as `n_localities` and carried in the ledger
with the full locality table** (G21), never derived in prose. `K` for the run
is read from the frozen snapshot's ledger (§3.3); at the current snapshot of
§2 it is **16 at r30**. Resample `K` localities with
replacement, **carrying their per-segment event counts unchanged**, and
compute `eAUC* = Σ_j c*_j · rankpct_j / Σ_j c*_j` on the resampled record;
repeat **10,000** times; take the percentile 95% interval. The resampled total
is random and that is correct — it is the variability the locality structure
actually induces. **Branch 4 and §8.2 use `CI_tier1`, the locality interval on
the Tier-1 ruler.** Two further intervals are computed and reported with no
decisional role whatever: the i.i.d. event-level interval (for comparison with
the locality interval), and **`CI_tier2`**, the identical locality bootstrap
computed on the Tier-2 residual eAUC on `m*` (§8's quantity list, G11).

### 8.2 The Tier-2 branch — asymmetric by construction

**[RULED — Lewis, 2026-08-13, adopting the rescue package.]** Tier 2's two
directions are not symmetric and revision 1 treated them as though they were.
The asymmetry is measured, not asserted:

- The **positive** direction needs no rescue. Tier-2 specificity under
  geometry-only sites is **.042 (R0) / .054 (R1)** at n = 55
  (`data/tier2_rescue_stack.json`, geo DGP, seed 20260904, 4000 trials) —
  with the second measurement of the R1 cell reading **.0615**
  (`tier2_rescue_frontier.json`, seed 20260903, 2000 trials), pooling to
  .0563 (§9.2, G13) — against a gate of 2α = 0.10 and against Tier 1's own
  geometry-only fire rate of 0.242–0.898 (`data/power_study_v3.json`, seed
  20260810, 15 matched-texture geometry cells — the parent study, under the
  since-retired (0.60, 0.50) texture; Tier 1 and Tier 2 in *that* comparison
  are the same parent-study trials, and §9.2 carries the current-scope
  ranges) (H5). Power governs false negatives; a Tier-2 rejection is a
  true positive, and it is strong evidence at the look's α whatever the power
  — **more so, not less, at Look 1's α₁ = .005**, where the geometry-only fire
  rate is .0052 (§9.2).
- The **negative** direction, at the power this design actually has, says
  very little. At n = 55 R1 has .740 power at the declared minimum: a genuine
  effect at 0.75 would be missed about one time in four. The word "detectable"
  in revision 1's negative claim sentence was doing honest work, but no reader
  weights it correctly unless the power sits in the same breath — and below
  the measured crossing it should not be a finding at all.

Registered Tier-2 branch. Ordered; first match wins; evaluated after §8.1's
branch and reported with equal prominence whatever §8.1 returned.

**At Look 1** the branch has exactly two outcomes:

- **T2-1 (Look 1).** `p_2 < α₁ = .005` → **Tier-2 positive (confirmatory)**.
  Tier 2 terminates; the abstract opens with the Tier-2-significant claim
  sentence of §8.3.
- **T2-C (Look 1).** `p_2 ≥ α₁ = .005` → **CONTINUE**, with the same
  registered meaning as T1-C in §8.1: this look did not fire, Tier 2's
  remaining α₂ = .045 is carried to Look 2, and **nothing whatever is
  concluded**. Not a negative, not evidence of absence.

**At Look 1 the Tier-2 branch can return only *positive* or *CONTINUE*, at
every reachable n**, and this is registered rather than merely observed: at
α₁ = .005 and n = 38 Tier-2 power is **.2221 ± .0029** (primary texture,
`data/seq_power_grid.json`, seed 20260911, 20,000 trials) — .1935 ± .0028 on
the pessimistic arm — and no n the Look-1 freeze can deliver comes within forty
events of the 80% crossing at that α, which this grid does not reach at any
measured n up to 80 (.5429 ± .0035 at n = 80). There is therefore no n at which
a Look-1 Tier-2 non-rejection could be a finding, and the branch does not offer
one. **A Look-1 Tier-2 fire is nevertheless real evidence**: specificity holds
at α₁ — the geometry-only Tier-2 fire rate is .0052 ± .0005 at n = 38, α = .005
(§9.2) — so the positive branch needs no rescue at the small α, exactly as the
asymmetry argument above says.

**At Look 2** the branch has four outcomes, as in revision 3, with α = α₂ = .045
and the threshold amended from 65 to **80** (revision 4 set 70; the round-4
ruling on J6 moved it to 80 — §7.2):

- **T2-1.** `p_2 < .045` → **Tier-2 positive (confirmatory)**. The abstract
  opens with the Tier-2-significant claim sentence of §8.3.
- **T2-2.** `p_2 ≥ .045` **and** `n < 80` → **Tier-2 INCONCLUSIVE**. **80 is
  the smallest measured n at which the 80% crossing for R1 at the registered
  Look-2 α = .045 is reached on BOTH admissible texture arms** — primary
  **.8534 ± .0025** and pessimistic **.8220 ± .0027** at n = 80, against
  .8124 ± .0028 and **.7746 ± .0030** at n = 70 (§7.2 as amended,
  `data/seq_power_grid.json`, seeds 20260943–46, 20,000 trials each); both
  locators agree on both arms, and the standard error is quoted with the
  threshold wherever the threshold is cited. Below it, a Tier-2 non-rejection
  is not a finding about the physics; it is a finding about the sample size,
  and the report says so. **This branch is unconditional below n = 80: it
  applies even if `CI_tier1` lies entirely below 0.75.** In that case the CI is
  reported verbatim, in the same paragraph, as what it is — but it does not
  license a negative claim at a sample size the design has declared too small
  to support one. The conservatism is deliberate; the alternative is a
  judgement call at the moment of maximum temptation.
- **T2-3.** `p_2 ≥ .045` **and** `n ≥ 80` **and** the **upper** bound of
  `CI_tier1` ≥ 0.75 → **Tier-2 INCONCLUSIVE**.
- **T2-4.** `p_2 ≥ .045` **and** `n ≥ 80` **and** the upper bound of
  `CI_tier1` < 0.75 → **Tier-2 negative (Fail)**. Subject to §6.2's straddle
  rule, which converts this to Inconclusive if `eAUC` and `eAUC_w` sit
  strictly on opposite sides of 0.75. **The pessimistic-arm disclosure travels
  with any T2-4** (§8.4 rule 5): at the threshold n = 80 the registered
  procedure's power is .8534 ± .0025 under the primary texture and
  **.8220 ± .0027 under the pessimistic texture** — above 0.80 on both arms,
  which is the property the round-4 ruling on J6 required of a threshold that
  licenses a negative claim. Under revision 4's primary-only threshold of 70
  the corresponding pessimistic figure was .7746 ± .0030, below the bar, and a
  T2-4 stated at 70 would have rested on 77% power under one admissible
  texture and 81% under the other.

**Why the threshold moved — twice, and the second move is a ruling not a
measurement** (§7.2). Revision 3 pinned 65 to a single 4000-trial cell reading
.809 ± .0062 at α = .05. Two things changed that. The amendment runs Look 2 at
.045, where n = 65 measures .7837 — 5.6 SE *below* the bar. And at α = .05
itself, a 20,000-trial measurement reads .7991 ± .0028, pooling with the
frontier cell to **.8007 ± .0026 over 24,000 trials**, so the crossing was
never above the bar by the margin revision 3 claimed; the amendment inherited
that and made it visible rather than creating it. That put the threshold at 70,
the primary-texture crossing at α₂. **The round-4 ruling then moved it to 80**,
not because a measurement moved but because the *rule* was wrong: a threshold
that gates whether a negative claim may be stated at all must hold on both
admissible arms, and citing the primary-texture reporting precedent to settle a
claiming question was the error (J6, §7.2). **The threshold is fixed at 80 by
this document** and does not move if a later measurement moves the crossing,
unless this registration is amended before sealing — the same rule revision 3
stated for 65 and revision 4 for 70. Note that each move has been **against**
the package's interest, widening the window in which no Tier-2 negative can be
stated; that direction is recorded because a threshold that moved the other way
would be the failure mode the clause exists to prevent (J15).

**Which interval gates T2-4, and what that does and does not license** (G11).
The interval in T2-3 and T2-4 is `CI_tier1` — the locality bootstrap on the
**Tier-1 raw-physics** event-AUC. It is *not* an interval on the
physics-specific component that Tier 2 tests, and revision 2's T2-4 claim
sentence invited exactly that misreading (corrected in §8.3). The failure mode
is concrete: `p_1 < α` with a modest Tier-1 effect (`CI_tier1` upper
< 0.75) and `p_2 ≥ α` at `n ≥ 80` sends §8.1 to Pass or Inconclusive and
§8.2 to a Tier-2 negative whose supporting interval says nothing about
physics-specificity.

The referee offered two repairs: (a) gate T2-4 on a descriptive Tier-2
interval on the residual eAUC, or (b) keep the Tier-1 interval and make the
claim sentence name its ruler. **Registered: (b), with the descriptive Tier-2
interval added anyway.** *Why (a) was refused, with the conflict named*:
making T2-4's third condition read "upper bound of the residual-eAUC interval
< 0.75" would apply the declared minimum interesting effect to the residual
ruler, and §6.1 — implementing F1, a round-1 BLOCKER — establishes both that
the two rulers are not interchangeable (at n = 50 the same nominal 0.75 on the
two rulers carried Tier-2 power 0.755 and 0.981, 23 points apart) and that
**no registered bar attaches to the residual eAUC**. Option (a) would
reintroduce that bar under a different name, in the one branch where it
decides a verdict. So the gate stays on the Tier-1 ruler, the claim sentence
says which ruler it is, and `CI_tier2` is computed and reported beside it as
the descriptive interval the reader needs — carrying no threshold, no
comparison against 0.75, and no decisional role. `docs/TIER2_RESCUE.md` §8
recommendation 2 asked for the interval to be on the Tier-2 effect; that part
of the recommendation is **declined**, for the reason above, and the decline
is recorded here rather than left as a silent divergence.

**At the sample size this design expects, T2-4 cannot fire** (G12; **the
amendment widened the gap and the round-4 ruling widens it again**). Compose
four registered facts: §7.1's trigger fires Look 2 at `n_raw = 55`; §3.3
freezes the corpus at the first ledger satisfying it; T2-2 routes every Tier-2
non-rejection below `n = 80` to INCONCLUSIVE unconditionally; and
`docs/DATA_HUNT.md` §6 puts the record's realistic ceiling at ~42–52 raw
events, *below the trigger itself*. Unless a single acquisition adds
twenty-five events at once, Look 2 happens at `n` in **[55, 79]**, where
**T2-4 is unreachable by construction and the only Tier-2 outcomes are positive
and inconclusive**; at Look 1 it is unreachable at every n by the branch
structure itself. The T2-4 claim sentence of §8.3 is therefore, at the expected
sample size, decorative — **more so under the amendment than under revision 3,
and more so again under the round-4 ruling**, since the unreachable window
widens from [55, 64] to [55, 69] and now to **[55, 79]**. That is a real cost
and it is booked here rather than in a footnote. Five events of reachability
were spent by the re-measurement of the crossing that the split's grid happened
to expose (§7.2) — had the crossing been re-measured without any amendment, the
threshold would have moved to 70 anyway at α = .05 — and **ten more by the
round-4 ruling that a claim gate must hold on both admissible textures**, which
is a decision, taken deliberately, with T2-4's unreachability on any realistic
path accepted as its price (J6; §7.2, §13.18). This registration states that
here, as a declared limitation in §13.18, and in §8.4's power paragraph so that
it appears in every report rather than being derivable only by a reader who
composes four sections. T2-2 is nevertheless **right**: it is the correct response to 0.74
power and it removes a judgement call at the moment of maximum temptation.
What was wrong was leaving its consequence undisclosed. The second-order
consequence — that delay could convert an unreachable verdict into a reachable
one by pushing `n` past 65 — is closed by §3.3's freeze rule, which fixes `n`
at a mechanically detectable moment rather than at the end of an
open-ended prerequisite queue.

The n = 80 threshold is compared against **`n`, the raw event count at r30 in
the Look-2 frozen snapshot of §3.3, counting only events from targets
identified before the Look-1 run** (§3.3's ruled block; events from
post-Look-1 targets are exploratory and enter no threshold comparison) — the
same quantity the power grid is indexed by.

**Tier 2 is never droppable.** Whatever the Tier-1 branch, the Tier-2 branch
determines which claim sentence the abstract opens with, and the geometry
comparison table is a mandatory figure in every report.

### 8.3 Claim sentences

Verbatim. The abstract's first sentence is the one matching the Tier-2 branch,
and no report may omit Tier 2. Every one of them is followed immediately by
the power sentence of §8.4 and by both effect rulers of §6.2.

- ***T2-1, Tier-2 positive*** — abstract opens: "Physics-specific maritime
  network position — beyond what coastal geometry alone predicts — is
  associated with the density of dated Bronze Age activity along the Gulf and
  Arabian Sea coast." Claim: physics-specific network position predicts where
  dated activity is concentrated, beyond coastal geometry.
- ***T2-2 or T2-3, Tier-2 inconclusive*** — abstract opens: "Maritime network
  position is associated with the density of dated Bronze Age activity along
  the Gulf and Arabian Sea coast; whether the association reflects sailing
  physics specifically or coastal geometry generally is **unresolved at this
  sample size, and this test was not powered to resolve it**." Claim: network
  position predicts the density of dated activity; the physics-versus-geometry
  attribution is unresolved, and the non-resolution is a property of the
  sample, not evidence against the physics. Where §8.1 returned Fail or the
  Tier-1 result was itself null, the first clause is replaced by the
  corresponding Tier-1 statement and the second clause stands unchanged.
- ***T2-4, Tier-2 negative*** — abstract opens: "Coastal geometry predicts the
  density of dated Bronze Age activity along the Gulf and Arabian Sea coast as
  well as or better than a physics-based sailing model; the model's
  physics-specific component adds no detectable predictive value at this
  sample size, and the bootstrap interval on the **raw-physics** effect —
  Tier-1 ruler, mechanism ___ — excludes the declared minimum interesting
  effect of event-AUC 0.75." Followed immediately and verbatim by: "**No
  interval on the physics-specific component itself is registered.** The
  Tier-2 residual event-AUC is ___ with descriptive 95% locality interval
  [___, ___]; it carries no declared minimum and gates nothing." Claim: a
  finding about the engine — the physics layer underperforms its geometric
  scaffold. Reported with the same prominence as a positive.

  Revision 2's version of this sentence read "the bootstrap interval on the
  effect", with the interval measured on the Tier-1 effect and the clause
  before it about the physics-specific component — two clauses about two
  different quantities, arranged so the second read as evidence for the first
  (G11). The rulers are named now, and the quantity that has no registered
  interval is the one the sentence says has none.

- ***T2-C, Look-1 CONTINUE*** — **new in revision 4**. Abstract opens: "This
  is the **first of two pre-registered looks** at the unspent radiocarbon
  record, run at α₁ = ___ of the tier's registered α = 0.05, with the
  remainder reserved for a second look at a larger corpus. **The Tier-2 test
  did not fire at this look, and that outcome is uninformative**: at the
  observed n the registered Tier-2 procedure had measured power ___ against
  the declared minimum interesting effect at this look's α, so a non-rejection
  here is a statement about the sample size and the α spent, **not evidence
  that physics-specific network position fails to predict the density of dated
  Bronze Age activity**. No conclusion about the hypothesis is drawn at this
  look." Claim: **none**. The report states the observed statistics
  descriptively and draws no inference from the non-rejection, in the abstract
  or anywhere else.

  Where §8.1 also returned CONTINUE (T1-C), the same sentence is stated for
  Tier 1, with its own α₁ and its own measured power, and the report contains
  **no claim sentence at all** — which is the correct output of a look that
  did not fire.

**Fail** at Tier 1 is reported as a fail, in the same words and the same
place. **At Look 1 there is no Fail on branch 4**: §8.1's branch 4 is replaced
by T1-C (§8.1), so the Look-1 reachable verdict set is {Fail on branch 1, Pass,
Inconclusive on branch 3, CONTINUE} at Tier 1 — branch 1's Fail is a sanity
failure on the grid median and not a p-value verdict, and it remains reachable
at both looks — and {positive, CONTINUE} at Tier 2. *Amended 2026-08-13,
round 4 (J2): this sentence read "At Look 1 there is no Fail", which its own
colon-clause contradicted thirteen words later.*

Under an **underpowered seal** (§7.3 — which under the amendment means an
underpowered **Look 2**), each sentence above is followed verbatim by: "This
test was run below the sample size registered for its declared minimum
interesting effect of event-AUC 0.75. At the observed n the measured Tier-2
power against that effect, at this look's α, is ___ [primary texture] and ___
[pessimistic texture], both under the registered procedure. The declared
minimum interesting effect was not lowered; the shortfall is in power, which
is stated here as a measured fact."

*Amended 2026-08-13.* Revision 3's version read "___ [pessimistic texture,
**baseline procedure**]", because R1 under the pessimistic texture was
unmeasured. Prerequisite 3(b) is discharged and both blanks are now the
registered procedure (§7.2, §7.4.5), and both are read at the look's α rather
than at .05.

### 8.4 Mandatory power sentence (template; blanks filled from the run)

Every report of a v3 result, in every venue, states, before any effect is
discussed, **the template for the look that produced the result**. Revision 4
replaces revision 3's single template with two look-indexed templates. They
differ only in which α and which measured cells they quote and in the sequential
disclosure they carry; every other clause is word-for-word identical, and the
filling rules below apply to both without exception.

**Template L1 — a Look-1 report:**

> This is the **first of two pre-registered looks**, run at Tier-1 α₁ = 0.02
> and Tier-2 α₁ = 0.005, of a registered family-wise α = 0.05 per tier split
> by Bonferroni before either look (§7.4); the remaining Tier-1 α₂ = 0.03 and
> Tier-2 α₂ = 0.045 are reserved for Look 2. At the observed n = ___ unspent
> radiocarbon events at r30 (effective weight Σ min(c_j,3) = ___, over ___
> occupied segments of 499, K = ___ localities), the registered Tier-2
> procedure had measured power ___ at α₁ = 0.005 against the declared minimum
> interesting effect of Tier-1 event-AUC 0.75 under the primary texture, and
> ___ under the pessimistic texture; the registered Tier-1 procedure had
> measured power ___ at α₁ = 0.02 under the primary texture and ___ under the
> pessimistic texture. The observed effect is event-AUC ___ (raw-count ruler,
> mechanism ___), event-AUC_w ___ (capped-weight ruler), 95% locality
> bootstrap interval on the Tier-1 ruler [___, ___]; the Tier-2 residual
> event-AUC is ___ with descriptive locality interval [___, ___], which
> carries no declared minimum. The Tier-1 gate selected ___; the
> per-mechanism Tier-1 p-values are betweenness ___ and access ___. Under a
> single-mechanism truth the gate picks one mechanism on **91.8%** of trials
> at n = 38, and on 66.0% under a two-mechanism blend at n = 50. **At this
> look the Tier-2 branch of §8.2 can return only *positive* or *CONTINUE*, at
> every reachable n, so this look could not have returned a Tier-2 negative;
> a non-rejection at this look is uninformative and is not evidence of
> absence. The power of the two-look design as a whole is not measured and is
> not stated: the two looks run on nested corpora, and this registration
> claims only the bound — at least the larger of the two per-look powers, at
> most their sum** (§7.4.4).

**Template L2 — a Look-2 report:**

> This is the **second and final** of two pre-registered looks, run at Tier-1
> α₂ = 0.03 and Tier-2 α₂ = 0.045, of a registered family-wise α = 0.05 per
> tier split by Bonferroni before either look (§7.4); Look 1 ran at
> Tier-1 α₁ = 0.02 and Tier-2 α₁ = 0.005 on ___ events and returned ___ at
> Tier 1 and ___ at Tier 2. At the observed n = ___ unspent radiocarbon events
> at r30 (effective weight Σ min(c_j,3) = ___, over ___ occupied segments of
> 499, K = ___ localities), the registered Tier-2 procedure had measured power
> ___ at α₂ = 0.045 against the declared minimum interesting effect of Tier-1
> event-AUC 0.75 under the primary texture, and ___ under the pessimistic
> texture; the registered Tier-1 procedure had measured power ___ at
> α₂ = 0.03 under the primary texture and ___ under the pessimistic texture.
> The observed effect is event-AUC ___ (raw-count ruler, mechanism ___),
> event-AUC_w ___ (capped-weight ruler), 95% locality bootstrap interval on
> the Tier-1 ruler [___, ___]; the Tier-2 residual event-AUC is ___ with
> descriptive locality interval [___, ___], which carries no declared minimum.
> The Tier-1 gate selected ___; the per-mechanism Tier-1 p-values are
> betweenness ___ and access ___. Under a single-mechanism truth the gate
> picks one mechanism on **94.4%** of trials at n = 50 (0.9443 on the stack at
> 4,000 trials and 0.9426 on the sequential grid at 20,000 — both are quoted,
> per rule 8 and G13), and on 66.0% under a two-mechanism blend. **The
> registered Tier-2 negative threshold at this look's α₂ = 0.045 is n = 80: the
> smallest measured n at which the 80% crossing is reached on both admissible
> texture arms, at power .8534 ± .0025 (lower 95% bound .8484) under the primary
> texture and .8220 ± .0027 (lower 95% bound .8167) under the pessimistic
> texture. The primary-texture crossing alone is n = 70, at .8124 ± .0028
> (lower 95% bound .8069), where the pessimistic arm reads .7746 ± .0030 —
> below the bar, which is why the threshold is not 70. At n below 80 the Tier-2
> branch of §8.2 can return only *positive* or *inconclusive*, so this test
> could not have returned a Tier-2 negative. The power of the two-look design
> as a whole is not measured and is
> not stated: the two looks run on nested corpora, and this registration
> claims only the bound — at least the larger of the two per-look powers, at
> most their sum** (§7.4.4).

In **L2** the crossing sentence's final clause is replaced verbatim by "at the
observed n the Tier-2 negative branch T2-4 was reachable" when, and only when,
the Look-2 frozen `n` is **80** or above. **L1 has no such alternate**, because
T2-4 is unreachable at Look 1 at every n. No other part of either sentence may
be reworded except through templates 2a and 3a below.

*Amended 2026-08-13, round 4 (J4 reconciled with J6).* Revision 4's L2 crossing
sentence quoted the n = 70 primary-texture crossing and omitted the
pessimistic-arm figure at that n, which rule 5 below declares mandatory and
which the "verbatim" prohibition made unfixable by any other route — G20's
defect recurring in the text that replaced the sentence G20 was about. The
referee's remedy was to add the .7746 ± .0030 figure and the n = 80 clause to
the existing sentence. **The J6 ruling changes what the sentence must say**: the
threshold is now 80, so the sentence is rewritten around the n = 80 cells and
the n = 70 pair travels as the record of why 70 was refused. Both figures the
referee required now appear, and rule 5 is satisfied by the template itself
rather than by a filling rule the template cannot carry. The gate pick rate
reverts to revision 3's **94.4%** with both measurements quoted beside it
(J8, below).

**Two substitutions revision 4 makes inside the template, both stated rather
than slipped in.** *First*, the pessimistic-arm clause now quotes **the
registered procedure (R1)** rather than "the baseline procedure", because
prerequisite 3(b) is discharged and R1 under the pessimistic texture is
measured at every cell on the grid (§7.2, §7.4.5); revision 3's wording existed
only because that measurement did not. *Second*, **Tier-1 power is now quoted
too**, at both textures, because prerequisite 3(a) is discharged and because
under a two-look design Tier 1 is the tier that carries Look 1 — a power
sentence that reported only Tier 2 would omit the arm the early look exists for.

**Filling rule, pinned so it cannot be chosen after the fact.**

1. **Quote only measured cells.** The power blanks are filled from
   **§7.4.5's grid** — the registered procedure at both tiers and both
   textures, over **n ∈ {38, 40, 50, 55, 60, 65, 70, 80}**, at the operative α
   for the look being reported (`data/seq_power_grid.json`). `n` is **that
   look's** frozen snapshot's raw count at r30 (§3.3, §8). A Look-1 report
   quotes (n, α₁) cells; a Look-2 report quotes (n, α₂) cells. **A cell
   measured at one look's α may never be quoted in the other look's sentence**,
   which is the whole point of declaring the split in advance.

   *Conflict with revision 3's rule 1, named.* Revision 3 filled these blanks
   from §7.2's grids — R1 at the primary texture over n ∈ {45, 50, 55, 60, 65,
   70} and R0 at the pessimistic texture over n ∈ {50, 55, 60, 65, 70, 80}, all
   at α = .05. Those cells are **not** at either look's α and are therefore no
   longer quotable in the mandatory sentence. §7.2's tables stay in the
   document as the power basis and as the record of what the one-shot design
   would have had; the mandatory sentence reads §7.4.5. The n = 45 cell has no
   counterpart on the new grid and drops out of the filling rules entirely.
2. **No interpolation, ever.** If the observed n falls between two measured
   cells, **both bracketing cells are quoted in full**, and the sentence's
   power clause is replaced by template **2a**, verbatim (G20):

   > **2a.** "…the registered Tier-2 procedure had measured power ___ at
   > n = ___ and ___ at n = ___, bracketing the observed n = ___, at
   > α = ___ against the declared minimum interesting effect of Tier-1
   > event-AUC 0.75 under the primary texture, and ___ at n = ___ and ___ at
   > n = ___ under the pessimistic texture; the registered Tier-1 procedure had
   > measured power ___ at n = ___ and ___ at n = ___ at α = ___ under the
   > primary texture, and ___ at n = ___ and ___ at n = ___ under the
   > pessimistic texture."

   The blank is never filled with a value that was not measured, and no
   sentence in this section may be reworded to accommodate a value; only these
   registered alternates may be used.
3. **Below the smallest measured n, or above the largest**, the power clause
   is replaced by template **3a**, verbatim (G20):

   > **3a.** "…the power grid does not cover n = ___; the nearest measured
   > cell for the registered Tier-2 procedure at α = ___ is ___ at n = ___
   > under the primary texture and ___ at n = ___ under the pessimistic
   > texture, and for the registered Tier-1 procedure at α = ___ is ___ at
   > n = ___ under the primary texture and ___ at n = ___ under the
   > pessimistic texture."

   If the observed n is **below** the smallest measured cell, that is followed
   verbatim by: "Because the observed n is below the smallest measured cell,
   the quoted figures are an **upper** bound on the power actually held."

   **Rules 2 and 3 are applied per arm** (H4). Under revision 3 the two arms
   had different grids and the mixed case was live at n in 46–49; the mixed
   sentence registered for it is **retained below, unused but not deleted**,
   because the per-arm rule itself stands. **On §7.4.5's grid the two textures
   are measured at the identical n** — {38, 40, 50, 55, 60, 65, 70, 80} for
   both, at every α — so no mixed case arises for any cell the amendment
   quotes, and rules 2 and 3 will select the same template for both arms. The
   retained mixed sentence, verbatim, should a future arm be measured on a
   different grid:

   > "…the registered Tier-2 procedure had measured power ___ at n = ___ and
   > ___ at n = ___, bracketing the observed n = ___, at α = ___ against the
   > declared minimum interesting effect of Tier-1 event-AUC 0.75 under the
   > primary texture; the pessimistic-texture grid does not cover n = ___ —
   > the nearest measured cell for the registered procedure is ___ at
   > n = ___, and because the observed n is below that smallest measured cell,
   > the quoted pessimistic figure is an **upper** bound on the power actually
   > held."

   **Below n = 38, rule 3 fires at Look 1.** The Look-1 grid's smallest
   measured cell is n = 38 (the live board is already above it at 41 —
   `a3c7bcb`, J21); if the Look-1 freeze lands below it — which requires the
   corpus to *shrink*, and no registered mechanism shrinks it — template 3a
   and its upper-bound clause apply.
4. **Every quoted cell carries its realized eAUC, its artifact, its seed and
   its trial count**, because a row label is not a measurement (F26) and
   because prose numbers with no generating code have no place in the
   evidentiary base of a one-shot test (F9).
5. **Both textures are always reported.** Revision 3 required the pessimistic
   row to carry §7.2's two disclosures (R0 not R1; mixed seeds, not monotone).
   **Both are retired for cells quoted from §7.4.5's grid**: those cells are
   R1, at 20,000 trials, on one seed per cell, monotone in n. The disclosures
   still travel with §7.2's R0 pessimistic row wherever *that* row is quoted.
   **Replacing them, one new disclosure is mandatory**: wherever a Tier-2
   negative or the n = 80 threshold is mentioned, **the pessimistic-arm figure
   at that n is stated beside the primary-arm figure**, because the threshold
   is a both-arms threshold and a reader must be able to see both arms at it
   (§7.2, round-4 ruling on J6). At the threshold itself those figures are
   .8534 ± .0025 (primary) and .8220 ± .0027 (pessimistic).

   **Rule 5 is satisfied by template L2 as written, and this is re-checked
   against both templates** (round 4, J4). L2 states both arms at n = 80 and
   both arms at n = 70 inside the mandatory sentence, so the disclosure no
   longer depends on the observed n landing on the threshold — which was the
   defect: revision 4's L2 filled its pessimistic blank at the *observed* n, so
   it supplied the threshold-n pessimistic figure only in the single case where
   the observed n equalled the threshold, the one case where the reader could
   already see it. **L1 needs no such clause and has none**: no Tier-2 negative
   and no threshold is mentioned in a Look-1 report, because T2-4 is
   unreachable at Look 1 at every n (§8.2), and L1 says exactly that. Both
   templates already quote both textures at both tiers at the observed n under
   rule 1, which rule 5's first sentence continues to require.
6. **The §11 seal-time texture verdict is reported in the same paragraph.** If
   the observed record fell outside the admissibility band of the primary
   texture, the power sentence says so verbatim and quotes the re-tuned cells
   instead, **from hash-pinned `data/texture_retune_at_seal.json`** (§4 row 12,
   §11.4 clause 3). Re-tuned cells that are not in that artifact may not be
   quoted, by rule 4.
7. **The gate's pick rate travels with the sentence, at the look's own n**
   (G23). The pick-rate clause is not optional and is not a summary: these are
   measured `gate_picked_betweenness` rates under the single-mechanism physics
   DGP, and **which n's rate travels with which look is pinned here**:

   | look | rate quoted | n | artifact / seed / trials |
   |---|---|---|---|
   | **Look 1** | **0.9180** | 38 | `data/seq_power_grid.json`, seed 20260911, 20,000 (one measurement only; no stack cell at n = 38) |
   | **Look 2** | **0.9443 and 0.9426**, template rounds to **94.4%** | 50 | `data/tier2_rescue_stack.json`, seed 20260904, 4,000 **and** `data/seq_power_grid.json`, seed 20260913, 20,000 — both quoted (rule 8, G13; round-4 J8) |

   The two-mechanism blend figure **0.6603 at n = 50** is unchanged and travels
   with both looks (`data/tier2_rescue_mixdgp.json`, seed 20260905, 4000
   trials); it is the only figure in the clause not re-measured by the
   sequential grid, and no blend cell at n = 38 exists.

   *Provenance of the change, disclosed, and its round-4 correction.* Revision
   3's clause quoted **0.9443** at n = 50 from `data/tier2_rescue_stack.json`
   (R1, seed 20260904, 4000 trials). The sequential grid measures the same
   quantity independently at 20,000 trials and reads **0.9426** — agreement to
   0.0017, well inside Monte Carlo noise. Revision 4 rounded the grid's value
   to 94.3% in the template and quoted it alone, which put the verbatim
   sentence in breach of rule 8: rule 7's own text promised "**Both are quoted
   where the n = 50 rate is quoted**", and the template did not keep the
   promise — G13's pattern exactly, in the one artefact of this design every
   reader sees. **Amended 2026-08-13, round 4 (J8)** [RULED — Lewis]: the
   template quotes **94.4%**, revision 3's certified figure, **with both
   measurements stated beside it** — 0.9443 on the stack at 4,000 trials and
   0.9426 on the sequential grid at 20,000. Quoting 94.4% also restores a digit
   of a "verbatim" template that revision 4 changed; the disclosure of both
   artifacts, not the choice of which to round, is what rule 8 and G13 require.
   Neither number gates anything.

   If the observed n is not 38 (Look 1) or 50 (Look 2), the rate at the
   **nearest measured n on §7.4.5's grid** is quoted with its n named, from the
   measured series: **.9180 / .9252 / .9426 / .9521 / .9564 / .9637 / .9696 /
   .9772** at n = 38 / 40 / 50 / 55 / 60 / 65 / 70 / 80 (primary texture;
   pessimistic .9434 at n = 70 and .9553 at n = 80). It is never interpolated.
   **At the n where the Tier-2 crossing sits the gate is very nearly a fixed
   single-mechanism test**, and that is the disclosure §5.3 and this rule exist
   to make travel.

   `docs/TIER2_RESCUE.md` §8.1's adopted recommendation asked for this
   disclosure "in the power sentence's neighbourhood", and revision 2 placed
   it in §5.3, which no report reproduces.
8. **Where two artifacts measure a quoted cell, both are quoted** (G13), per
   §7.2's table and its pinned preference for the stack.

Quoting only measured cells is what makes this sentence uninflatable. The
interpolation that revision 1 committed — and that its own §7.2 caught — cannot
recur, because there is no step in this rule at which a number may be computed
rather than read.

## 9. Tripwires and specificity gates

All carried from v2, re-measured at event level, and **re-measured for the R1
procedure specifically**. All must hold at seal; any failure **blocks the seal
and therefore the run**. (Revision 2 said "blocks the freeze"; since §3.3 now
uses *freeze* for the corpus snapshot, the tripwires' object is named
explicitly here — they gate the sealing of this registration, not the
snapshot, which is frozen by a predictor-blind count and by nothing else.)
Cell counts are given because a range over four cells and a range over fifteen
are different evidence (F32).

1. **Null calibration (size).** Fire rate under the null DGP (k = 0, no
   predictor dependence) must lie in **[0.03, 0.07]** at α = 0.05.

   **The band, generalized and REGISTERED at the split alphas**
   **[AMENDED 2026-08-13]**. The amendment spends four α values the registered
   band does not cover (.02, .03, .005, .045). The band is therefore registered
   as **[0.6α, 1.4α]**, which **reproduces the registered [0.03, 0.07] exactly
   at α = 0.05** and is what makes it a generalization rather than a new rule.
   *Provenance, named because it matters*: this generalization was chosen as a
   **reporting convention** by the measurement that produced the cells
   (`docs/SEQ_MEASUREMENTS.md` §4, which says in terms that the convention is
   the measurement's and that the amendment's drafter decides what §9.1 says at
   the new α). **This document adopts it as the registered band**, on the
   ground that it agrees with the registered band where the registered band
   exists and that a multiplicative band is the only form that is stateable at
   every α without a second arbitrary choice. It is demanding at small α — at
   α = .005 it is [.003, .007], a four-in-a-thousand window — and it is adopted
   at that strictness deliberately, since Look 1's Tier-2 arm is the arm most
   exposed to a size failure and the least able to afford one.

   **Measured at the split alphas — all cells pass** (`data/seq_size_grid.json`,
   null DGP, 20,000 trials, B = 4000 per cell, capped3, γ = 1, λ = 1). The
   cells at the four α the amendment spends, primary texture:

   | tier | n | α = .005 | α = .02 | α = .03 | α = .045 | seed |
   |---|---|---|---|---|---|---|
   | 1 | 38 | .0054 ± .0005 | **.0215 ± .0010** | .0311 ± .0012 | .0479 ± .0015 | 20260931 |
   | 1 | 55 | .0050 ± .0005 | .0215 ± .0010 | **.0338 ± .0013** | .0504 ± .0015 | 20260932 |
   | 1 | 65 | .0053 ± .0005 | .0207 ± .0010 | **.0300 ± .0012** | .0457 ± .0015 | 20260933 |
   | 1 | 70 | .0049 ± .0005 | .0192 ± .0010 | .0285 ± .0012 | .0447 ± .0015 | 20260947 |
   | 2 | 38 | **.0063 ± .0006** | .0233 ± .0011 | .0332 ± .0013 | .0459 ± .0015 | 20260931 |
   | 2 | 55 | .0046 ± .0005 | .0217 ± .0010 | .0318 ± .0012 | **.0478 ± .0015** | 20260932 |
   | 2 | 65 | .0057 ± .0005 | .0198 ± .0010 | .0299 ± .0012 | **.0456 ± .0015** | 20260933 |
   | 2 | 70 | .0050 ± .0005 | .0208 ± .0010 | .0309 ± .0012 | **.0456 ± .0015** | 20260947 |

   Bold marks the cells the registered split actually spends. Every value lies
   inside [0.6α, 1.4α]; the widest excursion in the table is the Tier-2 n = 38
   cell at α = .005 (.0063 against a nominal .005, inside a band running to
   .007). The pessimistic-texture counterparts are measured at the same n and α
   and likewise all pass (seeds 20260937–39, 20260951). **Artifact verdict**:
   `size_all_in_band` and `size_in_band_at_split_alphas` are both `true` and
   the `size_breaches` list is empty across 140 null-DGP tier-cells.

   *Correction, 2026-08-13 (found while registering the round-4 J5 cell set).*
   Revision 4's n = 70 rows carried dashes at α = .005 / .02 / .03 with the
   sentence "the dashes are cells the grid did not measure at that (n, α) pair,
   not failures". **That sentence was false and is struck**: `seq_size_grid.py`
   measures every cell at all seven α, and `data/seq_size_grid.json` carries a
   fire count for each. The five values are filled in above, from the
   artifact's own fire counts, and all five are inside [0.6α, 1.4α]. Nothing
   was suppressed — the referee independently verified that no dashed cell hid
   a breach (J17) — but a registration may not describe its own artifact
   inaccurately, and the round-4 cell rule below requires those cells to be
   readable.

   **Trial count and cell set — REGISTERED** **[AMENDED 2026-08-13, round 4,
   adopting J5's remedies 1 and 3]**. Revision 4 pinned the band and pinned
   nothing else, which left the tripwire's own false-failure rate undeclared
   and, at the parameters of the only committed script that measures size at a
   registered configuration (`g6_tier1_size.py`: 4,000 trials, α = .05 only),
   made the α = .005 arm more likely to fire on Monte Carlo noise than on a
   defect. Registered, therefore:

   1. **Trial count.** Any §9.1 size cell at **α ≤ .01** is measured at
      **≥ 20,000 trials**; any cell at **α ≥ .02** at **≥ 4,000 trials**. The
      reason is the width of the band in standard errors: at α = .005 the
      binomial SE is .00112 at 4,000 trials against a band half-width of
      0.4α = .002 — a **1.8-SE window**, a 7.3% false-failure rate per cell,
      and across the eight or so tier × n cells the split spends a 20–30%
      chance of at least one spurious breach, on the arm §9.1 itself calls the
      least able to afford one. At 20,000 trials the same window is **4.0 SE**
      and the per-cell false-failure rate is about 6 in 100,000. The cells
      tabulated
      above already satisfy this: all 20 size-grid cells are measured at 20,000
      trials at every α, and `g6_tier1_size.py`'s 4,000-trial cells are at
      α = .05, inside the α ≥ .02 allowance.
   2. **Cell set.** The tripwire is evaluated, for each look, at **the size
      grid's n nearest that look's frozen `n`**, at **that look's two α**, at
      **both textures**, at **both tiers** — the same bracketing discipline
      §8.4 rules 2–3 use for power. The size grid's measured n are
      **{38, 55, 65, 70, 80}**. If the frozen `n` falls strictly between two
      measured n, **both bracketing cells must pass**; if it falls outside the
      grid, the nearest measured cell governs and the report says which n was
      used. No cell is interpolated, and no (n, α) pair outside this set blocks
      or clears the seal.
   3. **Not adopted, and recorded as considered**: the referee's remedy 2,
      restating the band as an exact binomial acceptance region at the
      registered trial count. Declined for simplicity — with the trial counts
      of clause 1 registered, [0.6α, 1.4α] is a 4-SE window at the smallest α
      the design spends, so the normal approximation and the exact region
      differ by nothing that could change a verdict, and the multiplicative
      band keeps one form stateable at every α (§9.1's adoption reasoning
      above). The declared false-failure rate is the consequence of clause 1
      rather than a separate registered number.
   - **R1, the registered procedure, Tier 2**, primary texture, capped3, 4000
     trials: **.0555** at n = 50, **.0517** at n = 55
     (`tier2_rescue_stack.json`, seed 20260904), **.0527** at n = 65
     (`tier2_rescue_frontier.json`, seed 20260903). Three cells, all inside
     the band. This measurement certifies standardisation *and* the gate *and*
     shared draws together, as one procedure — **at Tier 2**.
   - **R1, Tier 1 — the arm that was never measured, now measured** (G6).
     `data/g6_tier1_size.json` (`g6_tier1_size.py`, seed 20260910, 4000 trials
     per cell, B = 1000, k = 0 null DGP, primary texture, capped3, γ = 1,
     λ = 1): **Tier-1 min-p size .0462 (SE .0033) at n = 50, .0485 (.0034) at
     n = 55, .0553 (.0036) at n = 65**. The same run re-measures Tier 2 on the
     same draws and on an independent seed: **.0442 / .0498 / .0592**. **All
     six cells are inside [0.03, 0.07]**; the artifact's `breaches` list is
     empty and `all_cells_in_band` is true.

     This closes a real gap rather than a formal one. §5.2 registers the
     standardised statistic as "the statistic at **both** tiers", so the
     Tier-1 min-p combination runs over standardised inputs; revision 2's only
     Tier-1 size evidence was at γ = 0, and revision 2 conceded the γ = 1 gap
     for Tier-1 *power* (§13.17) but not for *size* — and size is the arm that
     **blocks the seal**. The exactness argument of §5.2 predicted this
     result and the measurement was still owed: an exact test that has never
     been run at its registered configuration is an argument, not a tripwire.
   - R0 baseline, Tier 2, same cells: .0542 / .0537 / .0568.
   - Parent study, across every transform × tier × n × texture (9 null cells:
     5 matched, 4 harsh): 0.039–0.064 overall; capped3 Tier 1 0.041–0.063,
     Tier 2 0.042–0.060. Those textures are retired (§11) but the calibration
     evidence stands as supporting record.
2. **Specificity — the v2 tripwire, the one that matters.** Under sites driven
   by **coastal geometry alone**, Tier 2 must stay at α. Gate: Tier-2
   geometry-only fire rate ≤ **2α**, which at α = 0.05 is 0.10. **This gate
   needed no generalization for the amendment** — unlike §9.1's band it was
   already written as a multiple of α — and it is stated here in that form so
   that its application at .005, .02, .03 and .045 is explicit rather than
   inferred.

   **Measured at every α on the extended grid — the gate holds everywhere**
   (`data/seq_size_grid.json`, geometry-only DGP, Tier 2, 20,000 trials,
   B = 4000). Representative cells, primary texture, with the realized
   geometry-ruler eAUC per row:

   | n | geo-eAUC | α = .005 | α = .02 | α = .03 | α = .045 | seed |
   |---|---|---|---|---|---|---|
   | 38 | 0.7631 | **.0052 ± .0005** | .0205 ± .0010 | .0324 ± .0013 | .0480 ± .0015 | 20260934 |
   | 55 | 0.7625 | .0051 ± .0005 | .0231 ± .0011 | .0342 ± .0013 | **.0534 ± .0016** | 20260935 |
   | 65 | 0.7619 | .0056 ± .0005 | .0226 ± .0011 | .0345 ± .0013 | **.0527 ± .0016** | 20260936 |
   | **70** | 0.7613 | .0055 ± .0005 | — | — | **.0546 ± .0016** | 20260949 |
   | **80** | 0.7605 | .0050 ± .0005 | — | — | .0541 ± .0016 | 20260950 |

   Pessimistic texture at the same n: .0050 / .0046 / .0055 at α = .005
   (n = 38 / 55 / 65, seeds 20260940–42) and .0512 / .0534 at α = .045
   (n = 70 / 80, seeds 20260953–54). **Every cell sits at α, not merely under
   2α** — the gate is cleared with a factor of roughly two in hand at every α
   measured, including at **n = 80, where the round-4 T2-2 threshold lands and
   where a Tier-2 negative would therefore be stated** (.0541 ± .0016 primary,
   .0534 pessimistic, at α₂ = .045), and at n = 70 beside it.
   `specificity_all_ok` and `specificity_ok_at_split_alphas` are both `true`
   and the breach list is empty across 70 geometry-DGP Tier-2 cells. *The
   dashes in this table are display omissions, not unmeasured cells — see the
   correction in §9.1, which applies to the same artifact.*

   **This is the result that makes Look 1's small α tolerable.** At
   α₁ = .005 the geometry-only fire rate is .0052 at n = 38 — a Tier-2 fire at
   Look 1 is improbable under the alternative (power .2221) but remains
   *specific* if it happens, which is precisely the asymmetry §8.2 registers.

   **The Tier-1 contrast at the amendment's alphas, reported and not gated.**
   Tier 1 under geometry-driven sites, primary texture: **.2287 / .3248 /
   .3695** at α = .02 (n = 38 / 55 / 65) against **.3884 / .4976 / .5548** at
   α = .05, and it keeps climbing with n (.5788 at n = 70, .6286 at n = 80, at
   α = .05). Shrinking Tier 1's Look-1 α to .02 shrinks the false-geometry rate
   with it, and **that must not be read as a specificity improvement**: it is
   the α doing what α does. The qualitative fact is unchanged and is the fact
   the two-tier design exists for — Tier 1 alone cannot distinguish physics
   from coastal geometry; Tier 2 can.
   - **R1**, primary texture, capped3, geometry-only DGP at n = 55, realized
     geo-ruler eAUC 0.762: **.0537** (`tier2_rescue_stack.json`, seed
     20260904, 4000 trials). R0 on the same trials: **.0415**. **A second
     hash-pinned measurement of the same R1 cell exists and reads 14% higher:
     .0615** (`tier2_rescue_frontier.json` `part_c_verdict["1.0"]`, seed
     20260903, 2000 trials), pooling to **.0563 over 6000 trials** (G13).
     Both are far inside the 0.10 gate, and both are quoted wherever this
     specificity figure is quoted. Revision 2 presented .0537 alone, with "one
     cell each, but 4000 trials each" doing rhetorical work while a second
     cell sat unmentioned.
   - Parent study, capped3, geometry-only: matched 0.030–0.047 over 15 cells,
     harsh 0.027–0.053 over 8 cells (retired textures; supporting record).
   - The contrast that justifies the two-tier structure, on the identical
     trials and **on the same scope as the rows above — capped3 only** (G14):
     **Tier 1 fires at 0.242–0.898** under geometry-driven sites (matched, 15
     cells) and **0.257–0.615** (harsh, 8 cells). Revision 2 paired the
     all-four-transform matched range (0.241–0.923) with the capped3-only
     harsh range in one sentence, in the section F32 asked to make
     scope-explicit; for completeness the all-transform ranges are
     0.241–0.923 (matched) and 0.250–0.639 (harsh). On either scope the point
     stands: Tier 1 alone cannot distinguish physics from coastal geometry.
     Tier 2 can, and it declines to claim physics when there is none.
3. **Residual leakage.** `spearman(resid, rank(geo))` > 0.15 on either
   mechanism blocks the seal. On the frozen vectors at λ = 1: betweenness
   **0.0681**, access **0.0326**; grid-wide across 216 values, max **0.1109**,
   zero cells above threshold (`data/calibration_report.json`). Unchanged from
   v2 because the vectors are unchanged; re-checked and re-recorded at seal
   regardless. **The leakage budget is not to be spent** — see Appendix B.
4. **Null-engine identity — verified, committed, passing** (F20). The fast
   `ShiftEngine` must reproduce the brute-force `shift_draw` null. The correct
   statement is a **set / multiset identity per stratum over the full (lag ×
   reflection) family**, explicitly **not** an elementwise identity: the
   engine's lag index runs opposite to `shift_draw`'s (engine lag `s` =
   brute-force lag `−s mod L`), so a test written as "same draw index ⇒ same
   T" would fail on correct code. Because lags are drawn uniformly over the
   full cycle, the two enumerations induce the identical null distribution and
   there is no statistical defect. Verified by committed code:
   **`test_engine_identity.py` PASSES, exit 0** — 8 strata, sizes 36–103, 499
   segments, 2 vectors × 5 weight vectors, **19960 engine rows compared (9980
   per engine)**; multiset identity exact on both engines; the lag reversal
   confirmed **elementwise on the forward branch and as a multiset on the
   reflected branch** (G16); row 0 confirmed as lag 0 unreflected, so `obs` is
   the observed statistic; the two engines' orbit matrices exactly equal; and
   both engines' observed statistic equal to the direct dot product over all
   499 segments. Revision 1 asserted this verification without an artifact; the
   artifact now exists and is hash-pinned in §4.

   Revision 2 said "confirmed on both branches". The test checks the forward
   branch elementwise (`eng_rows[:L] == fwd[lags]`) and the reflected branch
   as a sorted multiset (`np.sort(eng_rows[L:]) == np.sort(ref)`), and its own
   PASS line says "forward branch". There is no statistical consequence — the
   multiset identity is what validity needs, and it holds — but a registration
   must describe its artifact accurately. Revision 3 left the test's docstring
   carrying the same overclaim, because the file was hash-pinned in §4 and
   editing it moved the digit the document committed to. **That is discharged:
   prerequisite 3(e) was executed on 2026-08-13.** The docstring now states
   each branch at the strength the code actually asserts and says in terms that
   validity needs only the multiset identity, so the correction has no
   statistical consequence; and the §4 digest is re-pinned from `78c6b692…` to
   `1fd693d0…` (§4, code table).

   **The engine the run actually instantiates** (G9). §14 lifts `GammaEngine`
   from `tier2_rescue_frontier.py`, which extends `OrbitEngine` in
   `tier2_rescue_screen.py`, while this tripwire verifies `ShiftEngine` from
   `power_study_v3.py`. The two build the **identical orbit matrix**: both
   compute `fwd = (j[None,:] − j[:,None]) % L` and fill `M[:L] = r[fwd]`,
   `M[L:] = r[fwd][:, ::-1]`, so the verification carries over to the class
   the test instantiates. The referee verified this by reading both
   implementations, and so did the drafter; both files are now hash-pinned in
   §4, so the claim is checkable against fixed text. Revision 3 folded into
   prerequisite 3(e) the extension of `test_engine_identity.py` to instantiate
   `OrbitEngine` directly, as better than a read-and-compare. **The test now
   does so**: `OrbitEngine` is imported from the §4-pinned
   `tier2_rescue_screen.py` and instantiated alongside `ShiftEngine`, and the
   two engines' orbit matrices are **asserted equal, per stratum per vector,
   rather than argued equal**. Checks 1–3 run against both engines' rows, so
   the class `GammaEngine` descends from is verified directly rather than by
   inheritance argument.

   *One extension beyond the registered wording, flagged rather than carried
   silently* (`docs/PREREQ_3CDE.md`, interpretation 6). §9.4 registered exactly
   one extension, the `OrbitEngine` instantiation. The amended test **also**
   checks `OrbitEngine.run`'s `obs_raw` against the direct dot product and its
   200 null draws against the brute-force family's range — the direct analogues
   of the two `ShiftEngine` checks already present, without which instantiating
   `OrbitEngine` would verify its matrices and not its accessor. The extension
   only adds assertions; it relaxes nothing and changes nothing the test would
   accept as correct code.
5. **Stale-artifact guard.** `load_predictors()`'s hash comparison, plus every
   hash in §4's verify-set. Segment-count checks alone are insufficient and
   are not relied on.
6. **Texture admissibility at seal** (§11). If the observed record at seal
   falls outside the primary texture's admissibility band on any of the four
   anchor statistics, the primary texture may not carry a power claim until it
   is re-tuned and the affected cells re-measured.
7. **Negative controls** (§10.6): a positive on the reversed-coast placebo
   means the pipeline is broken and voids the run.

## 10. Sensitivity axes and pre-registered secondaries

Sensitivity axes — reported in full, **no bearing on the verdict**, which is
determined solely by §8.1 and §8.2 at the primary cell and the grid criterion:

1. **Radius**: r15 / r30 / r50, r30 primary. Crossed into the 324-cell grid.
2. **ΔR**: ± the stated uncertainty of the nearest MRD point. The frozen rule
   pins calib.org MRD; Zazzo 2016's Oman-specific ΔR is exploratory only.
3. **Date window**: ±500 y shifts of 5500–3500 cal BP.
4. **Weight transform**: binary, linear, log1p reported beside capped3.
5. **Predictor grid**: the 108 frozen cells; corner cells reported
   individually; the same-season variant reported alongside.
6. **γ, the standardisation exponent** (new; F-package item E3). γ = 1 is
   registered. The measured sweep at n = 50 (2000 trials, SE ≈ 0.010,
   `tier2_rescue_frontier.json` part B, gate combination): γ = 0 .679,
   0.25 .696, 0.5 .708, 0.75 .717, 1.0 .704, 1.5 .628. The verdict is read at
   γ = 1 and the other values are reported beside it.
7. **Texture arm**: primary (0.40, 0.55) and pessimistic (0.30, 0.40), both
   reported in every power sentence (§8.4).

Secondaries, carried from v2 and adapted to event units:

1. Unstratified version of the primary.
2. Physics-vs-P-only comparison (does risk adjustment add predictive value).
3. Per-stratum event rank-biserial correlations.
4. Date-count intensity: Spearman of predictor vs `log(1 + dates)` on
   occupied segments.
5. Bitumen table (qualitative): model rank of the segments hosting the
   sourced-bitumen sites (Ra's al-Jinz corpus).
6. **Negative controls.** (a) *Reversed-coast placebo*: the primary re-run
   with within-stratum coast order reversed; expected null; a positive means
   the pipeline is broken. (b) *Modern-port placebo*: the identical statistic
   on modern major ports (Jebel Ali, Bandar Abbas, Karachi, Salalah, Sohar,
   Umm Qasr, Duqm) as unit-weight events; informative in both directions.
7. **River-mouth contrast** (new; F7). The model rank of the segments hosting
   the river-mouth and estuarine sites (Lothal, Bhagatrav, the Indus-delta
   entries) against the rest of the occupied segments, reported descriptively
   with the segment list. This is the cheapest available window onto the
   physiographic confounder of §13.14, and it lets a reader see the confound
   rather than take this registration's word that it is small. It has **no
   bearing on the verdict** and is not a test.

## 11. Texture: the admissibility convention, the retirement, and the seal-time check

This is the disclosure the referee was charged to attack. In round 1 it
attacked successfully, and the section is rewritten around what the attack
produced.

### 11.1 What the DGP's texture parameters are, and how they were chosen

The synthetic power basis places events by drawing localities
`∝ rankpct(z)^k` and scattering events around them, governed by two
parameters: `frac` (localities per event) and `geom_p` (the along-coast jitter
of a Geometric distribution). They are tuned so that the synthetic record
resembles the real record on four **predictor-free** statistics: occupied
segments, maximum count, coast-order adjacency count, and maximum coast-order
run.

Every one of those four numbers is a function of where dated sites are, and of
the frozen coastline geometry that turns coordinates into segment indices.
None is a function of any predictor value. Knowing that the record clumps into
21 segments with a maximum run of 5 tells you nothing about whether those
segments score high or low on betweenness, and no one has looked.

**The anchor, and a disclosure about which radius it is on.** The anchor is
the **r15** row of `data/event_ledger.json`: n = 35, 21 occupied segments, max
count 5, 7 adjacencies, max run 5. That row was chosen for continuity, because
it is numerically identical to the r30 row as it stood when the anchor was
first taken (§2). It is nevertheless not the primary radius, and this
registration records the mismatch rather than hiding it: the seal-time check
of §11.4 is run on the **r30** row, which is the row the test uses.

**The anchor is now read, not typed** (G7). Revision 2 claimed in §2, §8.4
rule 4 and §11.4 clause 1 that no count is typed by hand and that the anchor
statistics are computed by committed code from the hash-pinned corpus. They
were not: `texture_k_check.py` carried the five integers as a literal
`ANCHOR = {...}` dictionary, `texture_quantile_retune.py` imported that
literal, and the artifact's `"source": "data/event_ledger.json r15"` field was
an assertion by a script that never opened the ledger. The values were
correct — the referee recomputed the r15 row and got 35 / 21 / 5 / 7 / 5
exactly — but F4's remedy is a mechanism, not a coincidence of correctness,
and these five integers select the primary texture through §11.3's
admissibility convention, which carries every power number in §7.2 and §7.4.5,
the located Tier-2 80% crossing and therefore §8.2's branch threshold — **n = 80
under the round-4 ruling** (the both-arms crossing), n = 70 as revision 4 set
it from the primary arm alone, n = 65 as revision 3 read it. It was the most load-bearing
hand-typed number in the document.

`texture_k_check.py` now exposes `load_anchor()`, which **reads the r15 row
from `data/event_ledger.json` and asserts on mismatch**;
`texture_quantile_retune.py` takes the anchor from it; and both artifacts
record the ledger's SHA-256 (`8263541591968a95…`) beside the anchor together
with a `provenance` field describing the read. Both scripts were re-run: they
are deterministic at their pinned seeds, and **every numeric value in both
artifacts is byte-identical to the pre-fix version** — the only changes are
the two added provenance fields. Their §4 digests are updated accordingly, and
§4 now pins the two scripts as well.

### 11.2 The k-orthogonality objection, and its resolution

Referee F8, the sharpest form of the blindness charge: the parameters were
tuned under a DGP that draws localities `∝ rankpct(betweenness)^k` at
k ∈ {2, 4, 8}, not at k = 0. Betweenness is spatially autocorrelated along the
coast, so higher k concentrates localities into coast-order-adjacent
positions — which changes exactly the statistics being matched. The tuning
would then have absorbed a weak, indirect, but genuine joint function of the
predictor and the site locations.

**Measured** (`data/texture_k_sensitivity.json`, seed 20260813, 2000 trials
per cell, k ∈ {0, 2, 3.1907, 4, 8}, n ∈ {35, 55}, both then-current textures).
Texture is *not* flat in k: the spread across k reaches 1.37 occupied
segments, 1.344 adjacencies, 0.418 max run, 0.272 max count. At the tuning
n = 35 the k-induced movement is smaller than the registered parameters' own
distance from the anchor on three of four statistics (ratios 0.215, 0.175,
0.182), so on those the tuning knob was far too coarse for k to have steered
it — but on adjacency count the ratio is 2.051, and the objection cannot be
dismissed on sharpness grounds.

**Resolution: the tuning was redone at k = 0**, where no predictor enters the
generating process at all, and the resulting parameters are applied unchanged
at every k. The tuning is now provably a function of the real record and the
coastline only. F8 is closed by re-tuning rather than by argument.

### 11.3 The admissibility convention — REGISTERED — and what it retired

Re-tuning at k = 0 exposed a second and larger problem: *how* to match. The
anchor is **one realization**. Matching it as an expectation fits a process
that is clumpy *in expectation* to a record that merely *drew* clumpy — and
clumpiness costs power, so mean-matching biases the power basis downward by an
amount that is a convention artifact rather than a property of the record.

**Registered convention** (`data/texture_quantile_retune.json`, seed 20260815,
2000 draws per grid point, 8000 at the optimum):

> For each of the four anchor statistics, compute the anchor value's quantile
> position in the DGP's own sampling distribution at k = 0 and n = 35, under
> the mid-quantile convention `q = (P(X < a) + P(X ≤ a)) / 2`. A parameter
> point is **ADMISSIBLE** only if all four statistics satisfy
> `q ∈ [0.10, 0.90]` — the central 80% band. Among admissible points the
> optimum minimises `Σ |q − 0.5|`: the DGP under which the observed record is
> jointly most typical.

The convention is registered as the rule by which any texture may or may not
carry a power claim in this document, at seal and afterwards. Applying it:

| texture | (frac, geom_p) | anchor quantiles (occ / maxc / adj / run) | admissible? | role |
|---|---|---|---|---|
| original "matched" | (0.60, 0.50) | **0.084** / 0.735 / 0.509 / **0.914** | **NO** | **RETIRED** |
| original "harsh" | (0.35, 0.30) | **0.050** / 0.801 / 0.357 / 0.775 | **NO** | **RETIRED** |
| quantile-optimal | (0.40, 0.55) | 0.491 / 0.429 / 0.447 / 0.878 | yes (loss 0.511) | **PRIMARY** |
| mean-matched | (0.30, 0.40) | 0.302 / 0.529 / 0.295 / 0.719 | yes (loss 0.651) | **pessimistic bracket** |

Rows 1, 3 and 4 are the 8000-draw confirmation figures (`optimum` and
`diagnostic` in `data/texture_quantile_retune.json`); row 2 is the 2000-draw
grid point, which is where that texture was evaluated.

**The original texture is retired as inadmissible, and this is the single
biggest change in revision 2.** It placed the real record's occupied-segment
count at the 8.4th percentile and its maximum run at the 91.4th percentile of
its own sampling distribution: a DGP that does not describe the record cannot
carry the record's power claim, however favourable its numbers. Every power
figure in revision 1 came from it, which is why revision 2's figures are
worse. The original "harsh" texture is retired on the same test (5.0th
percentile on occupied segments) and takes the F24 harsh-0.75 measurement with
it — that measurement was performed as the referee required
(`data/power_study_v3_075_harsh.json`, seed 20260814: Tier-2 capped3
.691/.736/.771/.792 at n = 50/55/60/65) and is retained as a record, but it
cannot be quoted as this registration's pessimistic bound because its texture
is inadmissible.

**Two arms, both reported, neither a bound.** The primary texture is the
admissible point at which the record is jointly most typical; the mean-matched
texture is the admissible point that is **pessimistic in power**, retained as
the pessimistic arm of a bracket. Revision 2 called it "deliberately clumpier",
which the artifact does not support (G22). At n = 35, 8000 draws
(`data/texture_quantile_retune.json`), the mean-matched (0.30, 0.40) DGP
spreads events over **more** segments (22.40 against the primary's 21.04) with
a **lower** maximum count (5.17 against 5.60), while clumping them into
**longer coast-order runs** (max run 4.35 against 3.71) with more adjacencies
(8.35 against 7.36). It is clumpier on two of the four anchor statistics and
less clumpy on the other two. What makes it the pessimistic arm is the
property that matters — **it costs power where the gap is measurable** (H2).
The like-for-like pair at n = 50 within `data/power_075_n70_80.json`
`merged_by_texture` — same seed family, same 1000 trials per cell — reads
**.603 against .611**, a difference inside noise (MC SE ≈ 0.022 on the
difference); the primary-texture cell of that identical configuration was
also measured twice more at higher precision (.6295 at 4000 and .6438 at
4000; §7.2 pools all four measurements to .6347 over 11,000 trials). The arm
assignment does not rest on the n = 50 pair: it rests on **n = 55 (.635
against .692) and n = 60 (.667 against .745)**, where the gaps are many
standard errors, on the crossing behaviour recorded in the artifact's own
`verdict` field — the mean-matched arm reaches 0.80 at **no** n ≤ 80 while
the primary reaches it at 80 — and it is disclosed that the mean-matched arm
is *higher* at n = 65 (.761 against .750), a 1000-trial fluctuation the §8.4
per-arm quoting rule handles by quoting each arm's own measured cell.
Reporting both (§8.4) lets a reader who
distrusts the quantile convention read the pessimistic arm instead without
re-running anything. Neither arm is a *bound*, and this registration does not
claim one.

### 11.4 The seal-time texture check — registered, mandatory, predictor-free

The anchor is an **n = 35 snapshot**. The trigger will not fire until n ≥ 55,
so the corpus grows by roughly half between anchor and seal, and the hunt is
explicitly steered toward empty segments (§3.3), which pushes the realized
texture away from the anchor by construction. Revision 1 contained nothing
requiring anyone to check whether the texture still described the record at
the moment of the run. It has already drifted once, silently, during the
drafting window. (F3.)

**Amendment note, 2026-08-13 — the registered rule is unchanged; one premise
above is now look-dependent.** "The trigger will not fire until n ≥ 55, so the
corpus grows by roughly half between anchor and seal" is true of **Look 2** and
not of Look 1: the Look-1 freeze happens at the seal, at a corpus of about 38
events against the n = 35 anchor, so the drift the paragraph anticipates is
small there and large at Look 2. **That changes nothing about the rule**, which
is a band test on the observed record and does not care how the record got
there. Clauses 1–4 below are executed **once per look**, against that look's
frozen corpus, and each look's verdict is reported in that look's power
sentence (§8.4 rule 6). A pass at Look 1 does not carry to Look 2, and a
failure at either look blocks that look's run until the texture is re-tuned
under clause 3.

Registered, and free under Amendment 1 because no predictor is touched:

1. A committed script — `texture_check_at_seal.py`, importing no predictor and
   not calling `load_predictors` — recomputes from the hash-pinned corpus at
   **r30**: `n`, distinct occupied segments, the full count profile,
   coast-order adjacency count, and maximum coast-order run. Output
   `data/real_record_texture_at_seal.json`, hash-pinned in §4 (row 10). These
   are the statistics that tuned the DGP, and after F9 they must be *computed
   by committed code from the hash-pinned corpus*, not stated in prose in a
   markdown file. `event_ledger.py` already computes all five; the seal script
   adds the DGP comparison below.
2. The **same** statistics are computed for the primary and pessimistic DGPs
   at the **observed** n (synthetic, free), and the observed values'
   mid-quantile positions in each DGP's sampling distribution are tabulated
   beside them, under §11.3's convention.
3. **Registered rule.** If the observed record's four statistics all satisfy
   `q ∈ [0.10, 0.90]` under the primary texture, both arms may be quoted as in
   §8.4. **If the observed record falls outside the band on any statistic
   under the primary texture**, the primary texture is no longer admissible at
   the observed n; the power sentence must say so verbatim; and the texture
   must be **re-tuned under §11.3's convention at the observed n** and the
   affected R1 power cells re-measured (synthetic, free, minutes) before the
   run. The run does not proceed on an inadmissible texture.

   **The re-tune's output is an artifact, not prose** (G26). It is written by
   `texture_retune_at_seal.py` — to be written and committed at seal, applying
   §11.3's convention with the same code path as `texture_quantile_retune.py`
   at the observed n, and re-measuring the affected R1 cells with the
   `GammaEngine` / `gate_p` machinery pinned in §4 — to
   **`data/texture_retune_at_seal.json`**, hash-pinned as §4 row 12. Rule 4 of
   §8.4 applies to its cells exactly as to every other quoted cell: realized
   eAUC, artifact, seed and trial count. Revision 2 required the power
   sentence to quote re-tuned cells while giving them no artifact slot, so the
   numbers filling a mandatory sentence would have been unpinned.

   **The threshold must be re-located under a re-tuned texture, or T2-4 is
   unavailable** **[ADDED 2026-08-13, round 4, adopting J11's remedy]**. §8.2
   fixes `T2_NEGATIVE_MIN_N = 80` for all time, and 80 was located under the
   *admissible textures as tuned today* (§7.2). If a look's record falls
   outside the band and the texture is re-tuned under this clause, the power
   cells move but the threshold those cells justified does not — so a T2-4
   negative could otherwise be stated on the authority of a crossing measured
   under a DGP the record has just been shown not to match. Registered: if the
   primary texture is re-tuned at either look, **`texture_retune_at_seal.py`
   must also re-locate the Tier-2 80% crossing at α₂ = .045 under the re-tuned
   texture**, on both admissible arms and on the registered lower-95%-bound
   locator, and record it in `data/texture_retune_at_seal.json`. **If the
   re-located crossing exceeds the registered threshold of 80, T2-4 is
   unavailable at that look** and every Tier-2 non-rejection routes to T2-2's
   INCONCLUSIVE, whatever `n` is. If it is at or below 80, the registered
   threshold of 80 stands unchanged — the clause can only remove reachability,
   never restore it, which is the conservative direction and the same asymmetry
   §6.2's straddle rule and §8.2's T2-2 already register. This costs nothing
   that is reachable (§13.18) and it closes a path by which a texture failure
   could license the one verdict the design is least able to support.
4. The same band test is reported for the pessimistic arm, so a reader can see
   whether the bracket still brackets.

### 11.5 What the specificity row does and does not answer

Revision 1 answered its own residual attack — that the record may cluster on
"a particular kind of coastline" — by saying "a geometric channel of the kind
this attack posits is precisely what that row is built to catch, and it does
not fire". **That claim is withdrawn** (F7). It was circular with respect to
every geometric confounder that is not the twin, and it contradicted the
paragraph after it.

What the specificity row (§9.2) actually bounds is the **graph-geometric**
channel represented by the twin: the same graph machinery on a physics-free
graph with `exp(−d/300 km)` weights. **It bounds nothing else.** It says
nothing about the physiographic drivers that actually place Bronze Age coastal
settlement — river mouths and freshwater, sheltered anchorage, shelf
bathymetry, estuarine access. If any of those correlates with betweenness, and
deltas, straits and embayments are exactly the coastline forms that both
attract settlement and generate graph through-traffic, then Tier 2 does not
control for it, because the residualization is only against the twin. That is
now a declared limitation (§13.14) and a pre-registered descriptive secondary
(§10.7), not a claim that it has been handled.

### 11.6 What the pessimistic arm does not bound

It bounds misestimation of *clumping*, and only within the admissible band. It
does not bound a texture error of a different shape — a record whose events
cluster preferentially on a particular kind of coastline rather than merely
clumping more tightly. The drafter knows of no way to bound that without
looking at the relationship this test exists to measure, and records the gap
here rather than papering over it.

## 12. Run discipline (two looks, no more), and the relationship to v2

*Section number and content unchanged; the title read "One-shot discipline"
through revision 3 and is restated because clause 1 now registers two looks
rather than one run (§7.4). Nothing in clause 3, the v2 re-arm lapse, moves.*

1. **The v3 test runs exactly twice — once per registered look — and not a
   third time** **[AMENDED 2026-08-13; §7.4]**. **Look 1** runs once against
   the seal-commit snapshot; **Look 2** runs once against the frozen snapshot
   of §3.3 — the first `event_ledger.py` output satisfying both arms of §7.1 —
   or once against the corpus at the moment the underpowered-seal option of
   §7.3 is exercised. Each look runs **whenever the prerequisites gating it are
   discharged** (§14), and the interval between a freeze and its run is
   deliberately not constrained, because nothing that run consumes moves during
   it: ingestion after a freeze is tracked and does not enter that look's `c`
   (G2). Revision 2's "at the first moment the trigger is satisfied" is
   deleted; it conflicted with §14 prerequisite 10, which puts the trigger
   strictly before the seal, and it left `n` — and with it the reachability of
   §8.2's T2-4 — determined by when the prerequisite queue happened to empty.

   **What the amendment does and does not relax.** It buys exactly one
   additional evaluation of the statistic, at a declared α, declared before
   either evaluation, out of α the design already held. It buys nothing else:
   **no intermediate runs beyond the two, no third look, no re-runs at higher
   counts, no threshold shopping, no "one more radius", and — registered in
   Appendix B item 3 — no discarding of a look's result.** A tier that
   terminated at Look 1 does not run again at Look 2. A tier that returned
   CONTINUE at Look 1 does not have its Look-1 p-value re-read against Look 2's
   larger α. The α ledger is: .05 per tier, spent .02 + .03 at Tier 1 and
   .005 + .045 at Tier 2, exhausted after Look 2.

   **The α ledger is an append-only artifact, not a sentence — REGISTERED**
   **[AMENDED 2026-08-13, round 4, adopting J3's remedies 1–4]**. The
   enforcement revision 4 registered for "exactly once per look" was a
   file-existence check inside a script that does not yet exist (prerequisite
   8), defeated by `rm`, leaving no trace when defeated — which is precisely
   what the procedure Appendix B item 3 refuses would delete. The repository
   already has the mechanism (`hooks/pre-commit` enforces three unrelated
   disciplines), and the α ledger is the one discipline in this document with a
   comparable claim on mechanical enforcement. Registered:

   1. **`data/alpha_ledger.json`, append-only.** One row per executed look per
      tier, **written by `test_preregistered_v3.py` before it computes any
      statistic**, carrying: `look` (1 or 2), `tier` (1 or 2), `alpha_spent`,
      `utc_timestamp`, `corpus_sha256` (that look's frozen `data/sites.json`),
      `ledger_sha256` (that look's frozen `data/event_ledger.json`), and
      `git_head`. Writing the row is the act that spends the α; a row that
      exists records α that has been spent whatever happened to the result
      file afterwards.
   2. **The run refuses on a dirty working tree.** `test_preregistered_v3.py`
      refuses to run — writing no ledger row, no result file and no verdict —
      if `git status --porcelain` is non-empty, so that `git_head` identifies
      the exact tree the run consumed.
   3. **The result file and the ledger row are committed in the same commit as
      the run**, and **that commit message records the result file's SHA-256**.
      A run whose output is not committed is a run whose α is spent and whose
      evidence is missing, and the ledger row will say so.
   4. **`hooks/pre-commit` gains a fourth check**: a commit may not **delete or
      modify** an existing row of `data/alpha_ledger.json`, and may not delete
      or modify an existing `data/result_preregistered_v3_look1.json` or
      `data/result_preregistered_v3_look2.json`. Appending a row and adding a
      not-previously-existing result file are the only permitted changes to
      those paths. *The hook edit itself is sequenced with the seal
      prerequisites (§14, prerequisite 8) and is the supervisor's to make; this
      clause is what it must enforce.*

   None of this makes the discipline unbreakable — a determined author can
   `--no-verify`. It makes breaking it **leave a trace**, which is all a
   pre-registration ever achieves and exactly what §3.3 clause 5 already
   achieves for the corpus. The Look-2 direction already fails safe (§14
   requires Look 2 to refuse unless the Look-1 file exists **and** records
   CONTINUE at the tier being evaluated, so deleting the Look-1 file blocks
   Look 2 rather than freeing it); the unguarded direction was re-running
   Look 1, and clauses 1–4 are what guard it.

   **The asymmetric termination cases — REGISTERED** **[AMENDED 2026-08-13,
   round 4, adopting J12's remedy]**. The amendment allows the two tiers to
   terminate at different looks, and revision 4 addressed none of the three
   combinations that follow:

   (a) **A terminated tier's statistics are still computed at the later look,
   because they are inputs to the surviving tier.** If Tier 1 fired at Look 1
   and Tier 2 returned CONTINUE, Look 2 still computes `m*` (the Tier-1 gate),
   `CI_tier1` (which T2-3 and T2-4 read) and, as a by-product, a Tier-1
   p-value. Those quantities are **reported descriptively**, with an explicit
   statement that **no α is spent on them and no verdict attaches to them**;
   in particular **the Look-2 Tier-1 p-value is not compared to α₂**, because
   Tier 1's α is exhausted. The same holds with the tiers exchanged.

   (b) **A Look-1 confirmatory positive is not revisited by a later look at the
   other tier.** If Tier 2 fired at Look 1 and Tier 1 returned CONTINUE, the
   §8.3 T2-1 claim sentence stands as published; Tier 1 then runs at Look 2 and
   may return Pass, Inconclusive or **Fail** (branch 1 or branch 4). A later
   Tier-1 Fail does not retract, weaken or qualify the Look-1 Tier-2 positive,
   which was a confirmatory result at a registered α on a frozen corpus. **The
   Look-2 report restates the Look-1 claim sentence verbatim beside its own
   result**, and states both outcomes in the abstract. This combination is
   improbable — Tier 2 is read at the mechanism Tier 1 selects, so a Tier-2
   fire at .005 with `p_1 ≥ .02` is rare — but it is not impossible and it is
   new to the amendment.

   (c) **If Look 2 never runs**, both tiers having returned CONTINUE and the
   §7.4.2 schedule having failed to deliver a second look for a reason outside
   this registration's control, **the Look-1 report is the registration's
   terminal output** and the unspent α₂ **lapses**. It is not carried anywhere,
   not re-allocated to a successor design, and not spent later on the same
   record. A terminal Look-1 report states, verbatim, that Look 2 did not occur
   and that the tier's remaining α is unspent and forfeit.

   **Post-Look-1 acquisition disclosure** (round 4, J1). Every Look-2 report
   discloses every ingestion committed between the Look-1 run and the Look-2
   freeze, with the date its target was first identified, the frozen artifact
   carrying that target, and whether it entered the confirmatory `c` or the
   exploratory set (§3.3, ruled block).
2. **After the last look a tier runs, all v3 analysis on that tier is
   exploratory, permanently** — including every sensitivity axis and secondary
   in §10, which are reported as the registered descriptive accompaniment to a
   confirmatory result and never as independent tests. The sensitivity axes and
   secondaries are computed and reported at **both** looks; they gate nothing
   at either, exactly as before.
3. **v2's once-only re-arm lapses at v3 seal** **[RULED — Lewis, 2026-08-11,
   accepting F22]**. Revision 1 proposed only to *disclose* that a later v2 run
   would be non-independent. Disclosure is not error control: two registered
   confirmatory tests, each at α = 0.05, on an overlapping evidence base, is an
   uncontrolled family, and "we told you" does not control it. Of the three
   coherent resolutions — split α across the two (forbidden, it amends v2);
   void v3 while v2 is armed (coherent but wastes an instrument for a
   near-impossible contingency); or let v2's re-arm lapse — the third is
   correct and is nearly free. v2 re-arms at 65 site-hosting segments; the
   current v2 count is **25** (§2), and `docs/DATA_HUNT.md` §6's own ceiling
   estimate of 42–52 *events* corresponds to far fewer than 65 segments. The
   re-arm is, on this project's own published estimates, essentially
   unreachable.

   **This touches nothing in v2.** Declining to exercise a future option is not
   amending, superseding or reinterpreting a sealed rule. v2's 65-segment
   threshold, its re-arm rule as sealed (Amendment 1 §3), its frozen vectors,
   its calibration report and its verdict of record all stand exactly as
   sealed at `669fef0`. What is recorded here is a new decision, made in v3,
   about a record v3 will have spent. At seal, Lewis records the lapse in this
   document and in the workorder manifest. If Lewis instead declines to let it
   lapse, the refusal and its reasoning are recorded here, and **every** v3
   report carries the standing multiplicity disclosure in its abstract — not
   merely in the event that v2 later fires.
4. **Counting remains free** and does not spend the record (Amendment 1 §2).
   The seal breaks only when a predictor-vs-event statistic touches real
   counts.

## 13. Declared limitations (known before; not excuses after)

v2's ten declared limitations carry over unchanged and are incorporated by
reference (`docs/PREREGISTRATION_p3k14c.md` §"Declared limitations"): survey
bias, no human geography, modern forcing, submerged sites, radiocarbon
presence ≠ maritime activity, hand-drawn paleo shorelines, the fixed-heading
vessel model, cross-month path chaining, Monte Carlo winner's curse on weak
edges, and stratum misclassification of mid-Gulf islands. Three are worse at
event level, and five are new.

11. **Survey intensity is now inside the statistic.** v2's binary mask was
    partly immune to differential excavation effort; v3's counts are not. A
    much-excavated tell contributes up to three units of weight. The cap is
    the mitigation and it is a blunt one; §6.2's co-reported capped-weight
    ruler and straddle rule are the second mitigation, and they bind exactly
    where the cap is switched off. Oman holds **19 of 38** events at r30, with
    three of its segments at or over the cap — the record's concentration is a
    fact about archaeology, not about the Bronze Age.
12. **The empty coast is a hole, not a zero** — restated from the ledger,
    because revision 1's version ("segments 140–200 hold zero events") was
    false (F6). At r30 the **makran** stratum (43 segments) and the
    **gulf_iran** stratum (40 segments) hold **zero** in-window events, at
    every radius from r15 to r50. The **indus** stratum (50 segments) holds
    **zero at r15 and exactly one at r30 and r50** — Khirsara, cluster 137,
    segment 145, at 29.62 km. So 133 of the 499 segments, better than a
    quarter of the modelled coast, carry a single event between them. The
    statistic reads those stretches as unweighted, which is correct treatment
    of absence but is not evidence of absence.
13. **Coordinate precision matters more than it did.** At event level a
    250-metre difference at the r30 boundary changes `n`: Lothal is excluded
    by 220 metres (30.22 km), Surkotada by 700 (30.70 km), and Khirsara is
    included by 380 (29.62 km). §3.1 is the control; it reduces the
    arbitrariness but does not remove it, and the r15/r50 axes exist partly to
    expose it. **As of 2026-08-13 the control has been exercised**: the
    corpus-wide pass adopted tier-(b) date-list coordinates for Lothal and
    Surkotada — in both cases the same reading carried to greater decimal
    precision — and left Khirsara on its tier-(c) aggregator coordinate, no
    tier (a) or (b) source having been found within the pass's budget. None of
    the three crossed a radius line (§3.1). The publication
    of these three distances in a hash-pinned document is what made a blind
    pass by a reader of this document impossible (G1), and it is why clause 5b
    now removes discretion rather than relying on a blind for
    boundary-adjacent clusters ingested from here on.
14. **Physiographic confounders are unmodelled, and the twin does not stand in
    for them** (new; F7). Tier 2 residualizes physics against its
    graph-geometric twin and against nothing else. River mouths and
    freshwater, sheltered anchorage, shelf bathymetry and estuarine access are
    the physiographic drivers that actually place coastal settlement; deltas,
    straits and embayments both attract settlement and generate graph
    through-traffic, so a correlation between them and betweenness is
    plausible and is not controlled. §10.7's river-mouth contrast is
    descriptive exposure of the confound, not a control for it.
15. **The ruler measures one mechanism, and a two-mechanism truth reads
    smaller than it is** (new; F-package item E4ii). The declared minimum
    interesting effect is measured on one mechanism's vector. Under a truth
    distributed across both mechanisms, the per-mechanism event-AUC is lower
    than the effect's size on its own blended ruler, and the test gets the
    power that the smaller reading deserves: in the stress test a blend truth
    at event-AUC 0.750 on the blend's own ruler produced Tier-2 power of
    .357 (R0) / .389 (R2) at n = 50, against .644 / .710 for a
    single-mechanism truth at the same nominal effect. **The tabulated power
    applies to the registered single-mechanism reading, not to the underlying
    physics.** **Provenance note, DISCHARGED 2026-08-13 (prerequisite 3(c)).**
    Revision 3 recorded that the per-mechanism readings for the blend truth
    quoted in `docs/TIER2_RESCUE.md` §6 (0.702 on betweenness, 0.718 on access)
    lived in that document's prose and were not carried in any artifact. They
    are now pinned: **0.7030 ± 0.0010 on betweenness and 0.7192 ± 0.0011 on
    access at n = 50** (`data/prereq_3c_blend_eauc.json`, seed 20260911, 4000
    trials per cell), reproducing the prose figures to within 0.001, with the
    blend's own ruler as a control at 0.7505 against the pinned artifact's
    0.7500 — so the successor artifact is provably about the same DGP. The
    limitation's substantive claim survives verification and is now measured
    rather than asserted: **a two-mechanism truth sitting at 0.750 on its own
    ruler reads below the declared minimum interesting effect on either
    single-mechanism ruler.** If the reading the registered ruler would actually
    report under a blend truth is wanted — §6.1 puts the bar on the
    gate-selected mechanism `m*`, so neither per-mechanism value is quite that
    number — it is **0.7278**, also below the floor, carried in the same
    artifact and labelled there as a supplement beyond the prerequisite's
    wording. **Two disclosures are mandatory if that 0.7278 is quoted**
    (`docs/PREREQ_3CDE.md`, interpretations 3 and 4): it is computed at the
    registered γ = 1, whereas `tier2_rescue_mixdgp.py`'s gate variants ran at
    γ = 0.75 and γ = 0, so the pick rates differ (0.644 here against the
    artifact's 0.6603 at n = 50) — expected, not a discrepancy; and the Tier-2
    residual eAUC was not measured, since §6.1 gives it no registered bar.
16. **The registered procedure's power under the pessimistic texture is
    unmeasured — RETIRED 2026-08-13** (prerequisite 3(b) discharged). Revision
    3 recorded that §7.2's pessimistic row was R0 and that R1's five-point gain
    had been measured at one point of the texture bracket only, which was the
    rescue study's own declared limitation 1. **R1 under the pessimistic
    texture is now measured at every cell on §7.4.5's grid**, at both tiers,
    at every α the amendment spends, at 20,000 trials per cell
    (`data/seq_power_grid.json`, seeds 20260917–22 and 20260945–46). At α = .05
    the R1 gain over the R0 row is +5.6 / +5.6 / +6.8 / +1.0 points at
    n = 50 / 55 / 60 / 65 (§7.2). The limitation is closed; the row is kept in
    §13 as a closed item rather than deleted, so a reader following a citation
    to §13.16 lands on its disposition.
17. **Tier-1 power under the registered γ = 1 aggregation is unmeasured —
    RETIRED 2026-08-13** (prerequisite 3(a) discharged). Measured at
    n = 50 / 55 / 60 / 65: **.9055 / .9233 / .9448 / .9554** at α = .05, 20,000
    trials per cell (`data/seq_power_grid.json`, field `prereq_3a`; §7.2).
    γ = 1 is at least as good as γ = 0 at every n, by 0.3 to 4.4 points, with
    the cross-seed nature of the comparison disclosed in §7.2. Tier-1 **size**
    under γ = 1 was measured in revision 3 and passes (§9.1,
    `data/g6_tier1_size.json`), and is now re-measured across the whole α grid
    (§9.1 as amended). Nothing outstanding remains under this head.
18. **At the sample size this design expects, no Tier-2 negative is reachable**
    (G12; **widened by the amendment, and widened again by the round-4 ruling
    on J6**). The §7.1 trigger fires Look 2 at `n_raw = 55`; §8.2's T2-2 makes
    every Tier-2 non-rejection below **`n = 80`** INCONCLUSIVE unconditionally;
    and the project's own published ceiling estimate (~42–52 raw events) sits
    below the trigger. So on the realistic path Look 2 happens at `n` in
    **[55, 79]** and the Tier-2 branch can return only *positive* or
    *inconclusive*; **at Look 1 that is true at every n by the branch structure
    itself**, since T2-C is the only alternative to a Look-1 positive. The
    T2-4 claim sentence exists for a sample size this record is unlikely to
    reach: the amendment widened the unreachable window by five events
    (65 → 70, from re-measurement) and the round-4 ruling by ten more
    (70 → 80, from the decision that a claim gate must hold on **both**
    admissible textures). **T2-4 is therefore unreachable on any realistic
    path, and the ruling was taken knowing that** — the alternative was a
    negative claim statable at 77% power under one of the two admissible
    textures (§7.2, §8.2). This is a limitation of the instrument at this `n`,
    not a defect in T2-2, which is the correct response to power of .72 at the
    trigger (§7.4.5); what would have been a defect is leaving it to a reader
    to compose four sections and discover it. §8.4's power sentence states it
    in every report, at both looks.
19. **The v2-continuity mapping is measured at a retired texture — RETIRED
    2026-08-13** (G17; prerequisite 3(d) discharged). §6.3's event-AUC 0.75 ↔
    segment-AUC 0.7311 mapping — the whole answer to the bar-lowering charge —
    was measured at the matched (0.60, 0.50) texture that §11.3 retires as
    inadmissible. **The mapping at the primary (0.40, 0.55) texture is now
    measured: event-AUC 0.75 ↔ segment-AUC 0.7277**, 0.0777 above v2's 0.65
    bar (`data/prereq_3d_v2_ruler_primary.json`, seed 20260912, 2000 trials per
    cell; §6.3). The continuity claim now rests on the texture the registration
    uses, the retired-texture figure stays quoted as the prior measurement, and
    the difference between them is 0.0034. Closed.
20. **The family power of the two-look design is not measured, and this
    document states only a bound** (new in revision 4; §7.4.4). Every power
    figure quoted anywhere in this registration is a **marginal, per-look**
    power at a stated (n, α). The chance of rejecting at *either* look is not
    computable from those marginals, because the looks run on **nested
    corpora** and nothing here simulates that dependence; measuring it needs a
    DGP that draws the Look-2 corpus as a superset of the Look-1 corpus, which
    is a design question this registration has not answered. The type-I side is
    unaffected — Bonferroni bounds it at .05 per tier under any dependence
    between the looks, provided the Look-2 corpus is not selected using
    information from Look 1, which §3.3's ruled block secures (§7.4.4 as
    amended in round 4) — so this is a limitation on what may be claimed about
    power, not on validity. **No report may state a power for the sequential
    design as a whole as a number.**

    *Added 2026-08-13, round 4 (J18).* One further reason the family power is
    not simply the sum of two independent chances: **`RNG_SEED_V3_RUN = 20260811`
    is used at both looks, deliberately** (§14). The run seed governs the
    `(u, r)` permutation draws, which are generated independently of the data,
    so each look's p-value is exact at its own α whatever the seed; but because
    the 499-segment geometry is frozen, stratum sizes are fixed and the two
    looks draw the **identical** lag/reflection sequence per stratum, so their
    Monte Carlo error is perfectly shared. For the type-I bound that is neutral
    — Bonferroni is dependence-free. Where it bites is here: it maximises the
    correlation between `p_1` and `p_2` in the case where the Look-2 corpus
    barely exceeds Look 1's, which slightly reduces what the second look adds
    beyond the larger α. The reuse is recorded as a deliberate choice with that
    consequence, not merely as a reproducibility convenience.

## 14. Reproduction

**Test script.** `test_preregistered_v3.py`, to be written and committed at
seal. It must: refuse to run unless this document's status line reads BINDING;
verify every hash in §4's verify-set; import `load_world`, `load_predictors`,
`resid_rank` and `coast_order_by_stratum` from `test_preregistered.py`
unmodified; lift `ShiftEngine` from `power_study_v3.py` and `GammaEngine` /
`gate_p` from `tier2_rescue_frontier.py` unmodified; build `c` from
`data/event_assignments.json` (never from the stored `segment` field); and
write **`data/result_preregistered_v3_look1.json`** or
**`data/result_preregistered_v3_look2.json`**, per the `--look` argument,
containing the look index, that look's registered α at each tier, the verdict,
the Tier-1 branch, the Tier-2 branch, `m*` and the gate's observed Tier-1
statistics, both tier p-values, both effect rulers, the grid summary, the LOSO
signs, both bootstrap intervals (locality and i.i.d.), the localities table,
the filled power sentence, the seal-time texture verdict, and every hash.

**Two-look additions to the script's contract** (§7.4). It must: take
`--look {1,2}` and refuse to run without it; read that look's α from a pinned
constant rather than an argument; **refuse to run if the result file for that
look already exists**, so a look cannot be re-run over its own output; and, at
Look 2, refuse to run unless the Look-1 result file exists and records
CONTINUE at the tier being evaluated — a tier that terminated at Look 1 is not
evaluated again (§12.1). It writes no file and produces no verdict on refusal.

**Additions from round 4 (J3), which the file-existence check alone did not
deliver.** It must also: **refuse to run on a dirty working tree**
(`git status --porcelain` non-empty), writing nothing; **append a row to
`data/alpha_ledger.json` before computing any statistic**, carrying `look`,
`tier`, `alpha_spent`, `utc_timestamp`, `corpus_sha256`, `ledger_sha256` and
`git_head` (§12.1 clause 1); and **verify §4 row 13's hash at Look 2**, since
`data/hunt_list_addendum_prelook1.json` together with row 11 defines which
events may enter `c` (§3.3, ruled block). The result file and the ledger row
are committed in the same commit as the run, with the result file's SHA-256 in
the commit message, and `hooks/pre-commit`'s fourth check (append-only on the
ledger and the result files) is what makes a later deletion leave a trace
(§12.1 clauses 3–4). **At Look 2 the script builds `c` from confirmatory
events only** — per §3.3's ruled block as restated under J19: the Look-1
frozen corpus (§4 row 6 at the Look-1 freeze), plus post-Look-1 ingestions
whose target is carried by §4 row 11 or row 13 — and reports the excluded
post-Look-1 events separately, as a count, in the result file.

**Pinned constants.** `B_PRIMARY = 10_000`; `B_GRID = 1000`;
**`ALPHA_TIER1_LOOK1 = 0.02`, `ALPHA_TIER1_LOOK2 = 0.03`,
`ALPHA_TIER2_LOOK1 = 0.005`, `ALPHA_TIER2_LOOK2 = 0.045`** (per-tier family
total 0.05, §7.4.3; revision 3's single `ALPHA = 0.05` is replaced by these
four and by nothing else); `GAMMA = 1.0`; `LAMBDA = 1.0`;
`RNG_SEED_V3_RUN = 20260811`, **used at both looks** — the run seed governs the
permutation draws, and re-using it makes Look 2's draws reproducible from the
same constant rather than introducing an unregistered second seed; **the
consequence — the two looks share their Monte Carlo error exactly — is
disclosed as a deliberate choice at §13.20** (round 4, J18); distinct
from v2's calibration seed 20260809, the parent power study's 20260810, and
every seed used by the measurement artifacts and tripwires (inventory below);
bootstrap resamples 10,000; cap = 3; primary radius r30; mechanism order
`[betweenness, access]` with ties to betweenness. **`T2_NEGATIVE_MIN_N = 80`**
(§8.2; 65 in revision 3, 70 in revision 4, **80 under the round-4 ruling on
J6** — the smallest measured n at which the 80% crossing at α₂ = .045 is
reached on both admissible texture arms).

**Complete seed inventory** (G25). 20260809 v2 calibration · 20260810 parent
power study · **20260811 the v3 run, both looks** · 20260812–14
drafting-window studies (20260813 `texture_k_check.py`, 20260814 the harsh-0.75
cells) · 20260815 `texture_quantile_retune.py` **and
`test_engine_identity.py`** · 20260816 `power_075_n70_80.py` · 20260901–05 the
rescue package (screen / finalists / frontier / stack / mixdgp in that order) ·
20260910 `g6_tier1_size.py` · **20260911–20260922 `seq_power_grid.py` wave 1
(one seed per (texture, n) cell)** · **20260931–20260942 `seq_size_grid.py`
wave 1** · **20260943–20260946 `seq_power_grid.py` wave 2 (n = 70, 80)** ·
**20260947–20260954 `seq_size_grid.py` wave 2** · **20260911
`prereq_3c_blend_eauc.py`** · **20260912 `prereq_3d_v2_ruler_primary.py`**.

**Two collisions, both disclosed, both harmless.** Revision 2 asserted that the
run seed was distinct from "every seed used by the measurement artifacts" and
then omitted the tripwire's seed from the list; a seed inventory that is used
to argue independence must be complete, so both collisions in it are named
here rather than left for a reader to find.

1. **20260815** is shared by `test_engine_identity.py` and
   `texture_quantile_retune.py` (recorded in revision 3). Harmless: the
   identity test is deterministic and shares no generating process with the
   retune.
2. **20260911 and 20260912 are each used twice** — **new in revision 4**.
   `prereq_3c_blend_eauc.py` uses 20260911 and `prereq_3d_v2_ruler_primary.py`
   uses 20260912; `seq_power_grid.py` independently assigns 20260911 to its
   `primary|phys|n38` cell and 20260912 to `primary|phys|n40`, and
   `seq_size_grid.py`'s block (20260931–42) does not collide with either. The
   two agents that produced them worked in parallel and each checked the
   revision-3 inventory, in which neither seed appeared; neither could see the
   other's choice. **Why it is harmless, stated in the same terms as the
   20260815 disclosure**: the colliding scripts are different generators
   running different procedures — 3(c) draws a
   two-mechanism *blend* DGP and measures event-AUC on four rulers, 3(d)
   reproduces the F23 ruler-mapping procedure over a k grid, and the grid cells
   measure Tier-1 and Tier-2 *fire rates* under a single-mechanism physics DGP
   — and, decisively, they never share an `n`: 3(d) runs n ∈ {35, 50, 65} while
   the colliding grid cell is n = 40, and 3(c) runs n ∈ {45, 50, 55} while the
   colliding grid cell is n = 38. **The grid cells were produced by
   `seq_power_grid.py`, not by either prereq script**, and each artifact
   records its own seed per cell, so any cell remains independently
   recomputable. No number in this document is a comparison *between* a
   colliding pair, which is the only place a shared seed could manufacture
   agreement.

   *Amended 2026-08-13, round 4 (J9).* The phrase "on different DGPs" is
   **struck** from the sentence above. It was false for the 3(d) pair:
   `prereq_3d_v2_ruler_primary.py` reads the **primary** texture
   (frac 0.40, geom_p 0.55) from `data/texture_quantile_retune.json` and
   generates records with `texture_k_check.event_counts_p` — the same texture
   and the same generator as `seq_power_grid.py`'s `primary|phys|n40` cell,
   which is also seeded 20260912. That is the same DGP at a different `k` on
   the k grid and at a different `n`. The conclusion is unchanged and the true
   reasons carry it — different `n`, no cross-comparison, per-cell seeds
   recorded, cells independently recomputable — but a disclosure that argues
   independence must not itself contain an inaccuracy about what the colliding
   scripts do.

**Reproduction horizon of the texture-dependent scripts** (H7, extended in
revision 4). `texture_k_check.py` and `texture_quantile_retune.py` verify the
ledger's anchor row against `ANCHOR_AT_TUNING` and **exit on any mismatch, by
design** (the G7 drift tripwire). After the §3.3 Look-2 freeze the r15 anchor
row will certainly have moved (n ≥ 55), so both scripts — and the two §4-pinned
artifacts they produce — **reproduce only against the anchor-era ledger**
(`82635415…`); afterwards they refuse, and that refusal is correct behaviour,
not breakage. The registered successor is §11.4 clause 3:
`texture_check_at_seal.py` / `texture_retune_at_seal.py` against the frozen
corpus.

**Four more scripts inherit that horizon**, because each imports
`texture_k_check.event_counts_p` and importing that module executes the anchor
check: **`prereq_3c_blend_eauc.py`**, **`prereq_3d_v2_ruler_primary.py`**,
**`seq_power_grid.py`** and **`seq_size_grid.py`**. All four ran under a
passing check (the r15 row still reads 35 / 21 / 5 / 7 / 5) and all four
artifacts were produced under it; all four will refuse once the anchor row
moves, on the same terms and for the same reason. The alternative — copying
`event_counts_p` into each script to escape the tripwire — would have created
additional copies of the DGP, which is worse, and it was refused
(`docs/PREREQ_3CDE.md`, interpretation 7). **This extends H7's list rather than
contradicting it**: the horizon is a property of the anchor check, and every
script that inherits the check inherits the horizon.

**Commands, in dependency order** (F30).

```
# --- predictor-free counting and corpus state (free under Amendment 1) ---
.venv/bin/python sites_pipeline.py --count           # monitors the trigger
.venv/bin/python event_ledger.py                     # data/event_ledger.json; re-run in ANY commit touching data/sites.json (§3.3 cl.5)
.venv/bin/python freeze_hunt_list.py                 # data/hunt_list_at_seal.json  [run 2026-08-13, §7.3 cl.1]
.venv/bin/python texture_check_at_seal.py            # data/real_record_texture_at_seal.json  [to be written]
.venv/bin/python texture_retune_at_seal.py           # data/texture_retune_at_seal.json  [to be written; only if §11.4 cl.3 fires]

# --- synthetic power basis (blindness-safe; regenerates §7.2) ---
.venv/bin/python power_study_v3.py                   # parent grid (retired textures; record)
.venv/bin/python power_study_v3_075.py               # matched 0.75 cells (retired texture; record)
.venv/bin/python power_study_v3_075_harsh.py         # harsh 0.75 cells (retired texture; record)
.venv/bin/python texture_k_check.py                  # F8 k-sensitivity + F23 ruler mapping (anchor READ from the ledger, G7)
.venv/bin/python texture_quantile_retune.py          # the admissibility convention; primary texture
.venv/bin/python coord_pass_equivalence.py           # H1: ledger identical under ingested vs adopted coordinates
.venv/bin/python power_075_n70_80.py                 # n = 70/80, both admissible textures
.venv/bin/python g6_tier1_size.py                    # §9.1 Tier-1 + Tier-2 size at gamma = 1 (G6)
.venv/bin/python tier2_rescue_screen.py              # score functions, pooling, blocking
.venv/bin/python tier2_rescue_finalists.py
.venv/bin/python tier2_rescue_frontier.py            # R1 at n = 60/65/70; γ sweep; λ pricing
.venv/bin/python tier2_rescue_stack.py               # R1 at n = 45/50/55 + all three gates
.venv/bin/python tier2_rescue_mixdgp.py              # two-mechanism stress test
.venv/bin/python prereq_3c_blend_eauc.py             # 3(c): blend per-mechanism eAUC
.venv/bin/python prereq_3d_v2_ruler_primary.py       # 3(d): v2-ruler mapping at the primary texture
.venv/bin/python seq_power_grid.py                   # the two-look power grid (16 cells); 3(a) + 3(b)
.venv/bin/python seq_size_grid.py                    # size + specificity at the split alphas (20 cells); imports the power script

# --- tripwires ---
.venv/bin/python test_engine_identity.py             # §9.4, exit 0 = PASS

# --- the runs, one per look (§7.4) ---
.venv/bin/python test_preregistered_v3.py --verify   # hashes + engine identity, no statistic
.venv/bin/python test_preregistered_v3.py --run --look 1   # Look 1, at the seal
.venv/bin/python test_preregistered_v3.py --run --look 2   # Look 2, at the §7.1 trigger or the §7.3 date
```

The two grid scripts are deterministic given their per-cell seeds and must be
run in the order shown, since `seq_size_grid.py` imports `ALPHAS`, `B_SEQ`,
`TRIALS`, `TEXTURES`, `build_world` and `run_cell` from `seq_power_grid.py`.
Wall-clock for a full regeneration: 642 s and 816 s respectively, run
concurrently — about 14 minutes elapsed on the M3. **The wave-2 regeneration
doubles as a reproduction test of the wave-1 artifact and it passes exactly**:
all 24 wave-1 cells reproduce bit-identically — seed, trials, B, realized eAUC,
gate pick rate and every per-α fire *count* equal, not merely close — checked
by diffing the regenerated artifacts against `git show 0660df2`. That is a
property of the per-cell seed pinning: seeds are assigned from `build_seed_map()`
per (texture, n) rather than from loop position, so extending `N_GRID` appends
cells instead of renumbering every published one.

**Seal prerequisites** (all must be complete and committed before the status
line flips).

**Restructured for two looks, without renumbering** **[AMENDED 2026-08-13]**.
The twelve items below keep their numbers so that every citation elsewhere in
this document and in the referee rounds still resolves. What revision 4 adds is
which look each item gates. Items 1, 2, 3, 5 and 7 are **discharged** and gate
nothing further.

| gating the **Look-1 seal** | gating **Look 2** |
|---|---|
| **4** seal-time texture check against the Look-1 frozen corpus | the §7.1 trigger firing, **or** §7.3's date / hunt-list exhaustion |
| **6** `data/event_assignments.json` committed | a **fresh ledger freeze** at that moment (§3.3), with §4 rows 6 and 9 re-pinned to it |
| **8** `test_preregistered_v3.py` committed and `--verify` passing | **4** and **6** re-run against the Look-2 frozen corpus |
| **9** `docs/DATA_HUNT.md` reconciliation | **8**'s tripwires re-measured and recorded |
| **10** the **Look-1 corpus freeze**, with **3(f)** sequenced at it | a Look-1 result file recording CONTINUE at the tier being evaluated (§12.1) |
| **11** v2 re-arm lapse recorded | 3(f) already landed at the Look-1 freeze; nothing further owed under item 3 |
| **12** Lewis's final read and the status flip = the seal | |

Look 2 needs **no new seal**: the registration is sealed once, at item 12, and
both looks run under that seal. What Look 2 needs is a fresh freeze and the
re-run of the corpus-dependent checks against it, because those checks are
properties of a corpus and Look 2 consumes a different one.

1. **Referee round 2 closed — DISCHARGED by this revision.** Every one of the
   32 round-2 findings is implemented, or the ruling that supersedes it is
   recorded with the conflict named, in **Appendix A's round-2 table**, which
   also lands each finding in a section. Rounds 1 and 2 are both closed by
   Appendix A; the prerequisite is discharged against this document at the
   commit that carries it, which resolves revision 2's self-reference (a
   prerequisite that pointed at a round whose findings had not yet been
   written). **Referee round 3 — CLOSED**: `docs/REFEREE_v3_round3.md`
   returned **SEAL-READY WITH MINOR FIXES** (0 BLOCKER / 2 MAJOR / 7 MINOR,
   all designated supervisor-applicable); every fix is applied and recorded
   in **Appendix A.3**. No open referee round remains.
2. **Round-1 gate items, all discharged and re-verified**: F1/F2/F3
   implemented (§6.1, §7.1, §11.4); `data/event_ledger.json` committed and
   every count in this document, in `docs/DATA_HUNT.md` and in
   `docs/POWER_STUDY_v3.md` regenerated from it; F8's k-orthogonality check
   run and the texture re-tuned under k = 0; F24's harsh-0.75 cells measured;
   F20's engine-identity test committed and passing as a set identity.
3. **Outstanding measurements** (synthetic, blindness-safe). **(a)–(e) are
   DISCHARGED 2026-08-13; (f) remains and is sequenced at the Look-1 freeze.**

   - **(a) Tier-1 power under γ = 1 at the primary texture, n ∈ {50, 55, 60,
     65}** (§13.17) — **DISCHARGED**: `.9055 / .9233 / .9448 / .9554` at
     α = .05, `data/seq_power_grid.json` (SHA-256 `14b5413e…`, field
     `prereq_3a`), seeds 20260913 / 20260914 / 20260915 / 20260916, 20,000
     trials per cell (§7.2, `docs/SEQ_MEASUREMENTS.md` §7). Tier-1 and Tier-2
     **size** under γ = 1 at n ∈ {50, 55, 65} was already discharged in
     revision 3 — `data/g6_tier1_size.json`, SHA-256 `606c20c3…`, seed
     20260910, 4000 trials, all six cells in band (§9.1, G6) — and is now
     re-measured across the whole α grid (§9.1 as amended).
   - **(b) R1 under the pessimistic texture at the same n** (§13.16) —
     **DISCHARGED**: `.6587 / .6908 / .7347 / .7709` at α = .05,
     `data/seq_power_grid.json` (field `prereq_3b`), seeds 20260919 / 20260920
     / 20260921 / 20260922, 20,000 trials per cell (§7.2,
     `docs/SEQ_MEASUREMENTS.md` §3).
   - **(c) the blend DGP's per-mechanism event-AUC pinned into
     `data/tier2_rescue_mixdgp.json` or a successor artifact** (§13.15) —
     **DISCHARGED** via the successor route the prerequisite's own wording
     permits: `data/prereq_3c_blend_eauc.json`, SHA-256 `a590f31f…`, seed
     20260911, 4000 trials per cell; 0.7030 betweenness / 0.7192 access at
     n = 50, blend-ruler control 0.7505 (§13.15). *The successor was chosen
     over regenerating the mixdgp artifact because regenerating it would move a
     §4-pinned digest and cascade for no measurement gain; the successor reads
     `k*` and the texture **from** the pinned file after verifying its hash, so
     the two are provably about the same DGP* (`docs/PREREQ_3CDE.md`,
     interpretation 1). The measurement is at n ∈ {45, 50, 55}, with n = 50 the
     headline because that is the cell §13.15 quotes (interpretation 2), and
     "per-mechanism" is read as §6.1's registered Tier-1 raw-physics-rank ruler
     (interpretation 3).
   - **(d) the v2-ruler mapping at the primary texture** (§6.3, §13.19, G17) —
     **DISCHARGED**: `data/prereq_3d_v2_ruler_primary.json`, SHA-256
     `418866e7…`, seed 20260912, 2000 trials per cell; event-AUC 0.75 ↔
     segment-AUC **0.7277**, 0.0777 above v2's bar (§6.3).
   - **(e) `test_engine_identity.py` amended and its §4 digest re-pinned**
     (§9.4, G16, G9) — **DISCHARGED**: docstring corrected, `OrbitEngine`
     instantiated alongside `ShiftEngine`, 19960 rows compared, **PASS exit 0**;
     §4 digest re-pinned `78c6b692…` → **`1fd693d0…`** (§9.4 item 4). The seed
     stays 20260815: the test is deterministic, the inventory already records
     that seed and its harmless collision, and changing it would have created a
     new inventory entry for no measurement.
   - **(f) `event_ledger.py` amended to use the adopted coordinate from
     `data/coordinate_authority.json` wherever one exists** (§3.3 clause 6,
     H1) — **OUTSTANDING; sequenced at the LOOK-1 corpus freeze** (item 10), so
     that the first freeze-firing ledger sees every cluster at its adopted
     coordinate. Revision 3 sequenced it at "the freeze"; under the amendment
     the first freeze is Look 1's, and Look 2's inherits it as already
     discharged. The amended ledger is re-run and `coord_pass_equivalence.py`
     re-run in the same commit, with the ledger digest and the two texture
     artifacts that pin `sha256_event_ledger` re-pinned together (this cascade
     is why 3(f) is sequenced at a freeze rather than at a revision).
4. **`texture_check_at_seal.py` written and committed**, and
   `data/real_record_texture_at_seal.json` produced against the frozen corpus
   with a passing admissibility verdict (§11.4). If the verdict fails,
   `texture_retune_at_seal.py` written and `data/texture_retune_at_seal.json`
   committed and pinned as §4 row 12 (§11.4 clause 3, G26).
5. **DISCHARGED 2026-08-13.** The corpus-wide coordinate pass (§3.1 clause 2)
   executed under a real blind by a party that had not read this document, and
   `data/coordinate_authority.json` committed — SHA-256
   `3d311c387c88765c31c78886ac8404ed54a11986477813e98be874d3b8817820`, 144
   clusters, `n` unchanged at 38 / 34 at r30. Re-pinned at seal only if an
   ingestion-time pass under clause 4 appends to it.
6. Assignments re-verified by direct haversine against the adopted coordinates
   in `data/coordinate_authority.json`, and `data/event_assignments.json`
   committed (§3.2). This is where clause 5b's boundary-adjacency test is
   applied, strictly after adoption.
7. **DISCHARGED 2026-08-13.** `data/hunt_list_at_seal.json` frozen — SHA-256
   `f0711bea…`, 22 targets, `exhausted: false` (§7.3 clause 1, G10). Note the
   ordering conflict named in §7.3: G10 asked for prerequisite 9 to precede
   this freeze and it did not.
8. `test_preregistered_v3.py` committed, `--verify` passing, tripwires
   §9.1–9.7 re-measured and recorded **at the trial counts and over the cell
   set §9.1 registers** (round 4, J5). **Also under this item** (round 4, J3):
   `hooks/pre-commit`'s **fourth check** — append-only on
   `data/alpha_ledger.json` and on
   `data/result_preregistered_v3_look*.json` — written and committed, and the
   script's dirty-tree refusal and ledger-append behaviour exercised once on a
   dry run that computes no statistic.
9. **`docs/DATA_HUNT.md` reconciled** against `data/event_ledger.json` and
   against the ruled conjunctive trigger; its header table, its live counts,
   its §6 ceiling arithmetic and its per-segment ledger made mutually
   consistent (F31, and the caveats recorded at the hunt-list freeze). The
   reconciliation may not add or remove a target from the frozen list.
10. **The LOOK-1 corpus frozen** under §3.3's amendment block: the
    `event_ledger.py` run committed at the seal, its `sha256_sites` written
    into §4 row 6 and its own digest into row 9. **Prerequisite 3(f) is
    discharged here**, in the same commit, so the freeze-firing ledger reads
    adopted coordinates; the two texture artifacts that pin
    `sha256_event_ledger` are re-pinned with it. **Also frozen here** (round 4,
    J1): **`data/hunt_list_addendum_prelook1.json`**, the pre-Look-1 target
    addendum, written and hash-pinned as §4 row 13 in the same commit. It and
    §4 row 11 define the Look-2 confirmatory evidence base, and nothing may be
    appended to either after this commit — the addendum is frozen by the same
    act that freezes the corpus, and for the same reason. This item's revision-3 text —
    "the first `event_ledger.py` run whose output satisfies `n_raw ≥ 55` **and**
    `Σ min(c_j,3) ≥ 50` at r30 on the unspent record… **or** the
    underpowered-seal option of §7.3 exercised and recorded, in which case the
    corpus at that moment is frozen the same way" — is **retargeted to Look 2**
    and is what the right-hand column of the table above requires.
11. v2 re-arm lapse recorded (§12.3). **Unchanged by the amendment.** The
    lapse is a decision about a record v3 will have spent, and v3 spends it at
    Look 1; the two-look schedule changes when the record is spent, not
    whether. Every argument of §12.3 stands as written.
12. Lewis reads this document once more; amendments end; the status line flips
    and **the commit hash of that flip is the seal.** Look 1 runs immediately
    afterwards, against the item-10 snapshot.

**Governing Look 2, after the seal** (no new seal; §7.4.2). Look 2 **runs**
when the §7.1 trigger fires or §7.3's date or exhaustion condition is reached,
whichever is first — mechanically, with no discretion (round 4, J10) — and only
after: a fresh ledger freeze at that moment with §4 rows 6 and 9 re-pinned to
it; items **4** and **6** re-run against that corpus (the §11.4 texture check,
including its round-4 crossing re-location clause, and
`data/event_assignments.json`); item **8**'s tripwires re-measured and recorded
at §9.1's registered trial counts and cell set; and the Look-1 result file
showing **CONTINUE** at the tier being evaluated. A tier that terminated at
Look 1 is not evaluated at Look 2, and its statistics are still computed and
reported descriptively with no α spent (§8.2, §12.1(a)).

**And, from round 4 (J1, restated per J19): the Look-2 corpus is filtered
before it is frozen.** `c` at Look 2 is the Look-1 frozen corpus plus
post-Look-1 ingestions from targets carried by §4 row 11 or row 13 (§3.3
ruled block clause 1). The freeze commit records, alongside the ledger, the
count of events excluded
as post-Look-1 and the targets they came from; the Look-2 report discloses
every post-Look-1 ingestion with the date its target was first identified
(§12.1). The §7.1 trigger's two arms are evaluated on the **confirmatory**
count vector, since that is the vector the test consumes.

---

## Appendix A — Referee disposition tables

Every finding in `docs/REFEREE_v3_round1.md` (F-series, revision 2) and
`docs/REFEREE_v3_round2.md` (G-series, revision 3), its severity, what was
done, and where it landed. "RULED" means a decision by Lewis governs and is
cited; rulings win over referee remedies where they conflict, and the conflict
is named.

**Reading these tables after revision 4** **[NOTE ADDED 2026-08-13]**. The
tables below are **not edited by revision 4**: they are the record of what
revisions 2 and 3 did in response to rounds 1–3, and rewriting them to match
later text would destroy the thing they exist to preserve. Six rows now
describe dispositions that revision 4 has superseded, and they are listed here
so no reader mistakes a historical record for current text:

| row | what it says | superseded by |
|---|---|---|
| **G12** | at n < 65 the Tier-2 branch can return only positive or inconclusive | threshold amended to 70 in revision 4 and to **80** by the round-4 ruling on J6; §8.2, §13.18 |
| **G20** | templates 2a / 3a as registered in revision 3 | look-indexed and retargeted at §7.4.5's grid; §8.4 |
| **G23** | the gate pick rate is 94.4% at n = 50 | look-indexed: **.9180** at n = 38 (Look 1); at n = 50 (Look 2) revision 4 quoted .9426 alone and the round-4 J8 disposition (supervisor's instruction) restored **94.4%** with both measurements quoted; §8.4 rule 7 |
| **G24** | the n = 65 threshold rests on a cell 1.5 SE above 0.80 | the cell is now three-artifact and pools to **.8007 ± .0026**, *on* the bar; the primary-texture crossing is n = 70 and the registered both-arms threshold is **80**; §7.2 |
| **G25** | the seed inventory, with one named collision | two more waves of seeds and a **second** named collision; §14 |
| **H4** | the mixed-arm bracketing case at n = 46–49 | both textures now measured on the identical n grid, so no mixed case arises; §8.4 rule 3 |

The remaining rows stand as written. Referee round 4 is scoped to the
sequential layer and to the prerequisite discharges, and its disposition table
is **A.4**, below. Two further rows of A.1 and A.2 are affected by the round-4
ruling on J6 and are listed here rather than edited: **N5** ("Fail reachable…
at n ≥ 65") and **G32** both describe a Tier-2 negative reachable at 65; the
registered threshold is now **80**, and §13.18 books the consequence.

### A.1 — Round-1 disposition table (implemented in revision 2)

| # | sev | finding, in one line | disposition | lands in |
|---|---|---|---|---|
| F1 | BLOCKER | "eAUC 0.75" names three quantities; none registered | **Implemented as required.** Declared minimum is Tier-1 raw-physics eAUC on raw counts, matching `event_auc_mean`; Tier-2 residual eAUC is descriptive with no bar; tabulated power labelled as Tier-2 rejection under a physics DGP at that Tier-1 eAUC; branch 4 and the Tier-2 Fail condition name tier and mechanism | §6.1, §8.1 br.4, §8.2 T2-3/T2-4 |
| F2 | BLOCKER | weight trigger does not buy the power it is sold as buying | **RULED (Lewis 2026-08-11): conjunctive trigger `n_raw ≥ 55 AND Σ min(c,3) ≥ 50`.** "≈54–55 raw" projection deleted; raw arm carries power, weight arm carries anti-gaming | §7.1 |
| F3 | BLOCKER | nothing re-checks the texture anchor at seal | **Implemented, and strengthened.** Registered seal-time check on the r30 row, committed script, hash-pinned artifact, and a rule that an inadmissible texture blocks the run until re-tuned. The referee's "harsh row is not a bound" clause is superseded by the admissibility convention, which is a stronger test | §11.4, §9.6, §4 row 10 |
| F4 | MAJOR | every "current record" figure is stale; three docs, three counts | **Implemented.** `event_ledger.py` / `data/event_ledger.json` committed; the §2 table is the single source; DATA_HUNT reconciliation is seal prerequisite 9 | §2, §3.3, §14 |
| F5 | MAJOR | the bug justifying §3.2 does not exist | **Implemented, with the provenance found.** Claim withdrawn; 0 of 75 mismatches and 0.868 km max delta reported as the pre-seal baseline; the real origin identified (Harappa is cluster **151**, segment 131, 706.14 km — misattributed to cluster 148); rule re-justified on the derived-field principle | §3.2 |
| F6 | MAJOR | "segments 140–200 hold zero events" is false | **Implemented.** Restated from the ledger by stratum: makran and gulf_iran zero at every radius; indus zero at r15, one at r30/r50 (Khirsara, seg 145, 29.62 km); 133 of 499 segments carry one event | §13.12 |
| F7 | MAJOR | §11's answer to its own attack is circular | **Implemented.** Claim withdrawn verbatim; specificity row re-scoped to the graph-geometric channel only; physiographic confounders named in a new limitation; river-mouth contrast added as a descriptive secondary | §11.5, §13.14, §10.7 |
| F8 | MAJOR | texture tuned under a predictor-driven DGP | **Implemented (step 2 required).** k-sensitivity measured — texture is *not* flat in k — so the tuning was redone at k = 0. This exposed the mean-vs-quantile problem and led to the admissibility convention and the retirement of the original texture | §11.2, §11.3 |
| F9 | MAJOR | the anchor statistics are not in the artifact that is cited | **Implemented.** All five statistics now computed by committed code (`event_ledger.py`) from the hash-pinned corpus and carried in `data/event_ledger.json`; §8.4 rule 4 forbids prose-sourced numbers. One residual instance is disclosed rather than concealed (§13.15) and is seal prerequisite 3c | §11.4, §8.4, §13.15 |
| F10 | MAJOR | the 0.75 measurement is invisible outside §7.2 | **Implemented and superseded.** All power artifacts are hash-pinned in §4; §8.4 reads measured cells only; prerequisite 2 closed. Superseded in substance: the 0.75 study's texture is now retired, and the registered basis is the R1 rescue grid | §4, §8.4, §7.2 |
| F11 | MAJOR | B = 1000 at the primary cell is a real cost | **Implemented as required.** B = 10,000 primary (both tiers), B = 1000 grid; revision 1's rationale withdrawn; power basis explicitly labelled a floor | §5.4 |
| F12 | MAJOR | the raw-count ruler is an inflation channel on the real record | **Implemented as required.** `eAUC_w` registered as a mandatory co-reported figure; straddle rule registered, with its direction pinned (Fail → Inconclusive only) | §6.2, §8.1, §8.2 |
| F13 | MAJOR | a minimum effect that moves with n is not a minimum effect | **RULED (Lewis 2026-08-11): 0.80 re-declaration deleted; minimum stays 0.75 permanently; underpowered seal with measured power stated as fact** | §7.3, §6.3, §8.3 |
| F14 | MAJOR | "hunt-list exhaustion" is soft on a living document | **Implemented as required.** `data/hunt_list_at_seal.json` frozen; three-disposition definition; adding always allowed, removing never counts | §7.3 |
| F15 | MAJOR | the one-pass rule has a re-pass door | **Implemented as required.** Door closed: pass-1 coordinates frozen, no corpus-wide re-pass ever, new clusters get a single pass at ingestion, named-exception route for genuine errors | §3.1 cl.4 |
| F16 | MAJOR | the pass is blinded in ordering but not in knowledge; executor unnamed | **Implemented as required.** Executor named (agent under Lewis's review, no `prediction_vectors.json`); mechanical blind — distances and in/out flags unavailable until the artifact is committed; both candidate coordinates recorded | §3.1 cl.5–6 |
| F17 | MAJOR | grid criterion and mechanism selection ambiguous | **Implemented; selection rule superseded by the package.** 80% criterion pinned to Tier-1 eAUC; mechanism selected **once** at the primary cell and carried into grid, LOSO and CI; LOSO does not re-select. *Conflict named*: the referee specified selection "by lower p"; the adopted R1 gate selects by `argmax` of the Tier-1 standardised statistic, and the ruling wins | §8, §8.1, §5.3 |
| F18 | MAJOR | "CI includes the minimum" is incoherent at the upper end | **Implemented as required.** Branch 4 restated one-sided on the upper bound | §8.1 br.4 |
| F19 | MAJOR | the bootstrap resamples events i.i.d. | **Implemented as required.** Locality bootstrap registered and defined mechanically; i.i.d. interval reported alongside with no decisional role | §8.1 |
| F20 | MAJOR | engine identity asserted, not verified; naive test would fail | **Implemented; test committed and PASSING.** `test_engine_identity.py`, hash-pinned in §4; §9.4 specifies set/multiset identity explicitly, with the lag reversal recorded as a known property | §9.4, §4 |
| F21 | MAJOR | no rule governs the drafting window | **Implemented as required.** Corpus-snapshot rule, ingestion-tracking rule, design-change log rule, and the acquisition-steering disclosure | §3.3 |
| F22 | MAJOR | disclosure is not error control; one registration should yield | **RULED (Lewis 2026-08-11): v2's once-only re-arm lapses at v3 seal.** v2 sealed text untouched; decision recorded in v3; the refusal branch and its standing-disclosure consequence are registered too | §12.3 |
| F23 | MAJOR | the v2-continuity argument is asserted where it can be measured | **Implemented; measured; claim vindicated.** eAUC 0.75 ↔ segment-AUC **0.7311**, above v2's 0.65 by 0.081 | §6.3 |
| F24 | MAJOR | no harsh row at or above the declared minimum | **Implemented, then superseded by F8's resolution.** Harsh 0.75 cells measured (`power_study_v3_075_harsh.json`, seed 20260814); the harsh texture is then retired as inadmissible (anchor at the 5.0th percentile), so the pessimistic arm is the mean-matched texture instead. The measurement is retained as a record and the retirement is stated where it is quoted | §11.3, §7.2 |
| F25 | MINOR | "minimum p is 1/1001" is wrong for min-p | **Implemented.** Actual floors stated for both tiers at B = 10,000: `1/10001` (Tier 2), `2/10001` and usually `3/10001` (Tier-1 min-p) | §5.4 |
| F26 | MINOR | row labels are rounded; realized eAUC drifts within a row | **Implemented.** Convention pinned: every quoted cell carries its realized eAUC **at the n used**, and §7.2's table gives it per cell | §7.2, §8.4 rule 4 |
| F27 | MINOR | "the five artifact hashes of §4" — the table has eight rows, some hashless | **Implemented.** §4 splits into a numbered verify-set (what `--verify` checks) and a power basis (recorded, not gating); every present artifact carries a full 64-hex digest; the rest are marked *pinned at seal* | §4 |
| F28 | MINOR | "earlier-published wins" is backwards | **Implemented as required.** Tiebreak is stated coordinate precision first, later publication second; both candidates recorded | §3.1 cl.1 |
| F29 | MINOR | the v2/v3 segment-count comparison quotes stale numbers | **Implemented.** Regenerated from the ledger: v2 stored r30 mask **25**, v3 rule **23**, with the snapshot date and corpus hash stated | §2 |
| F30 | MINOR | the command list is incomplete | **Implemented.** Full dependency-ordered command list covering every artifact the registration depends on | §14 |
| F31 | MINOR | DATA_HUNT is inconsistent with itself and with the ruled trigger | **Implemented as a prerequisite.** Reconciliation against the ledger and against the conjunctive trigger is seal prerequisite 9. (The document itself is not edited by this revision) | §14 |
| F32 | MINOR | the harsh grid is thinner than the matched grid | **Implemented, with a correction.** Cell counts now stated behind every tripwire range. Recomputed from `data/power_study_v3.json`: geometry-DGP cells are **8 harsh vs 15 matched** (the finding said four harsh); null cells 4 harsh vs 5 matched | §9.1, §9.2 |
| N1 | NOTE | §3.2's recomputation rule is right; keep it | Kept, re-justified (see F5) | §3.2 |
| N2 | NOTE | capped3 is a sound frozen transform | Kept; re-measured under the registered procedure at the primary texture (spread 2.9 pts against SE 1.1) | §5.4 |
| N3 | NOTE | gazetteer exclusion correct | Kept verbatim | §3 |
| N4 | NOTE | draw sharing and degenerate strata correct | Draw sharing **amended** by ruling: tiers now share draws, which the gate requires; degenerate-strata treatment kept and restated for the standardised statistic | §5.1, §5.2 |
| N5 | NOTE | cascade exhaustive; Fail reachable | Kept; the Tier-2 branch is likewise exhaustive and first-match-wins, and its Fail is reachable at n ≥ 65 — **and G12 established that at the expected n it is not reachable at all, which is now disclosed** (§8.2, §13.18) | §8.1, §8.2 |

### A.2 — Round-2 disposition table (implemented in revision 3)

| # | sev | finding, in one line | disposition | lands in |
|---|---|---|---|---|
| G1 | BLOCKER | §3.1 registers a mechanical blind that the registration breaks three paragraphs earlier, for exactly the three boundary clusters it protects | **RULED (Lewis 2026-08-13): remedy (c) EXECUTED and remedy (a) REGISTERED.** The corpus-wide pass was discharged pre-seal by an agent that had never read this repo's documents and computed no distance or in/out flag; `data/coordinate_authority.json` pinned as a **completed** artifact (`3d311c38…`, 144 clusters); `n` unchanged at 38 / 34. Clause 5's "A prohibition on intent is not a blind; this is" **struck** and replaced by the true, weaker statement. New clause 5b removes discretion for boundary-adjacent clusters at ingestion time: top-tier mechanical rule, and if two equal-top-tier sources disagree the pass **fails** for that cluster and `n` is reported both ways. Search depth disclosed as budget-capped | §3.1, §4 row 7, §14 pre-req 5 |
| G2 | BLOCKER | the `n` the run uses is pinned to no defined moment, and `n` decides which verdicts are reachable | **Implemented as required (remedies 1–3).** Corpus freezes at the first `event_ledger.py` run satisfying **both** arms of §7.1; that ledger's `sha256_sites` becomes §4 row 6 and its own digest row 9; later ingestion is tracked but does not enter `c`. §12.1 restated (its "first moment" clause deleted); §8.1 branch 0 re-checks the frozen hash rather than re-evaluating the trigger; §8.2's thresholds and §8.4's grid read the frozen snapshot's `n`, said explicitly | §3.3, §12.1, §8, §8.1 br.0, §8.2, §8.4 |
| G3 | BLOCKER | §7.2's baseline correction cites three measurements that exist in no artifact | **Implemented by deletion and re-derivation.** The three-seed paragraph is deleted and the provenance of each number stated (0.6385 real; 0.6395 a log1p cell under a K = 2 null; 0.6450 nowhere). Baseline re-derived over the four artifact cells that exist, **including the previously omitted 0.6295**, pooling to **0.6347 ± 0.0046 over 11,000 trials**; the finalists/stack 1.3-SE disagreement stated; both 4000-trial end-to-end measurements of the registered procedure (.6853, .6925) quoted with the choice of the stack disclosed and reasoned. Dated correction block appended to `docs/TIER2_RESCUE.md` §1.1 | §7.2, `docs/TIER2_RESCUE.md` §1.1 |
| G4 | MAJOR | the outer divisor's justification is false at γ = 1, where it is a constant | **Implemented as required.** Bullet rewritten: at γ = 1 the divisor is `sqrt(S_admitted)`, one constant shared by both mechanisms and both tiers, cosmetic at the registered value and retained only for continuity in γ along §10.6's axis; cross-mechanism comparability is delivered by the **per-stratum** standardisation. Provenance of the error recorded (the general-γ docstring in the pinned source) | §5.2 |
| G5 | MAJOR | `m*` is chosen by argmax `Z1` while `p_1` is a min-p, so the reported effect may sit on a different mechanism than the rejection | **Implemented, referee's option (b).** `m* = argmax Z1` retained everywhere; both per-mechanism Tier-1 p-values recorded, and **stated in the abstract whenever `argmin_m p_m ≠ m*`**, with the disclosure that `p_1` may be driven by the other mechanism. *Conflict named*: F17's "by lower p" remedy was superseded by a ruling about the **gate**; extending it to reporting was a drafter's extension, now disclosed rather than silently carried | §5.3, §8, §8.4 |
| G6 | MAJOR | §9.1's Tier-1 size arm has never been measured at γ = 1, and size blocks the freeze | **Implemented; measured; passes.** `data/g6_tier1_size.json` (`g6_tier1_size.py`, seed 20260910, 4000 trials, B = 1000): Tier-1 min-p size **.0462 / .0485 / .0553** at n = 50/55/65, Tier 2 on the same draws **.0442 / .0498 / .0592** — **all six cells inside [0.03, 0.07]**. §9.1's certification sentence now names the tier it certifies. Prerequisite 3(a) reduced to power alone | §9.1, §4, §13.17, §14 pre-req 3(a) |
| G7 | MAJOR | the texture anchor is hand-typed in `texture_k_check.py` and the artifact asserts a provenance the code lacks | **Implemented as required.** `load_anchor()` reads the r15 row from `data/event_ledger.json` and asserts on mismatch; both artifacts record the ledger's SHA-256 and a provenance field; both scripts re-run — **every numeric value byte-identical**, only provenance fields added — and both digests re-pinned, with the two scripts themselves now pinned | §11.1, §4 |
| G8 | MAJOR | two different corpus hashes for "the snapshot"; the ledger was computed against a corpus that no longer exists | **Implemented as required.** Ledger regenerated against the current corpus and re-committed (`82635415…`, `sha256_sites` `b4e40581…`); §2 and §4 now name one corpus; new §3.3 clause 5 makes it self-enforcing — any commit touching `data/sites.json` re-runs the ledger in the same commit | §2, §3.3 cl.5, §4 rows 6/9 |
| G9 | MAJOR | the registered statistic's implementation is not hash-pinned | **Implemented as required.** `tier2_rescue_frontier.py` (`GammaEngine`, `gate_p`) and `tier2_rescue_screen.py` (`OrbitEngine`, `perm_p`, `minp`, `zify`) added to §4's code table with full digests, each row naming what the run takes from it; a measurement-script table added besides. §9.4 records that `OrbitEngine` and `ShiftEngine` build the identical orbit matrix, quoting the two lines, so the identity tripwire covers the class the run instantiates; extending the test itself is prerequisite 3(e) | §4, §9.4 |
| G10 | MAJOR | the underpowered seal's second trigger is circular — it fires on the exhaustion of a list that does not exist until the seal | **Implemented; list frozen now.** `data/hunt_list_at_seal.json` frozen 2026-08-13 (`f0711bea…`, 22 targets, 4/5/9/4 by band, 18 open, `exhausted: false`) and pinned in §4 row 11 as a present value; §7.3 clause 1 restated. *Conflict named*: G10 also required prerequisite 9's DATA_HUNT reconciliation to precede the freeze and **it did not** — the artifact's `caveats_at_freeze` records the inconsistency, which touches the gap arithmetic and not the frozen targets | §7.3 cl.1, §4 row 11, §14 pre-req 7/9 |
| G11 | MAJOR | T2-4 is gated on a CI measured on the Tier-1 effect while its claim sentence reads as though it bounded the Tier-2 effect | **Implemented, referee's option (b), with (a)'s descriptive half added.** `CI` renamed **`CI_tier1`** at every use; §8.3's T2-4 sentence now names its ruler ("the bootstrap interval on the **raw-physics** effect — Tier-1 ruler, mechanism ___") and states verbatim that **no interval on the physics-specific component is registered**; **`CI_tier2`**, the same locality bootstrap on the residual eAUC, is computed and reported descriptively with no threshold and no decisional role. *Option (a) refused, with the conflict named*: gating on the residual interval would apply the 0.75 bar to the residual ruler, which §6.1 forbids per F1 — and `docs/TIER2_RESCUE.md` §8 rec. 2's ruler request is declined on that ground, on the record | §8, §8.1, §8.2, §8.3 |
| G12 | MAJOR | at any realistic `n` the Tier-2 negative branch cannot fire, and the registration does not say so | **Implemented as required.** Stated immediately after T2-4 in §8.2, as declared limitation §13.18, and **inside §8.4's mandatory power sentence**, so it appears in every report: at n < 65 the Tier-2 branch can return only positive or inconclusive. The scheduling channel the finding pairs with is closed by G2's freeze | §8.2, §8.4, §13.18 |
| G13 | MAJOR | where two artifacts measure the same quantity, one is quoted without saying the other exists | **Implemented as required.** All three pairs tabulated with artifacts, seeds and trial counts, and pooled (R0 n=50 .6438/.6295 → .6367; R1 n=50 .6925/.6853 → .6889; geometry-DGP fire .0537/.0615 → .0563). **The preference is pinned before the seal — the stack, because it is the only end-to-end run of the full registered stack** — and §8.4 rule 8 carries the requirement into every report | §7.2, §9.2, §8.4 rule 8 |
| G14 | MINOR | §9.2's Tier-1 geometry ranges mix scopes inside one sentence | **Implemented as required.** Both ranges now stated on the capped3-only scope (0.242–0.898 matched / 0.257–0.615 harsh), the scope named, and the all-transform ranges given beside them | §9.2 |
| G15 | MINOR | four transform cells labelled with one trial count; capped3 has twice as many | **Implemented as required.** Trial counts and SEs separated: binary/linear/log1p at 2000 (SE ≈ 0.010), capped3 at 4000 (SE 0.0073) | §5.4 |
| G16 | MINOR | §9.4 claims the lag reversal is confirmed on both branches; the test checks forward elementwise, reflected as a multiset | **Implemented in the document; the test edit deferred and named.** §9.4 now says "elementwise on the forward branch, as a multiset on the reflected branch". The test's **docstring is not corrected in this revision** — the file is hash-pinned in §4 and editing it moves the digit — so the correction plus re-pinning is prerequisite 3(e) | §9.4, §14 pre-req 3(e) |
| G17 | MINOR | the v2-continuity mapping comes from a texture this document retires, unflagged | **Implemented; measurement deferred and named.** Retirement flagged where the mapping is quoted, with the reason the retirement rule does not forbid a ruler mapping; the primary-texture mapping is registered as unmeasured (prerequisite 3(d)) and as declared limitation §13.19 | §6.3, §13.19, §14 pre-req 3(d) |
| G18 | MINOR | the straddle rule is undefined when a ruler equals 0.75 exactly | **Implemented as suggested.** A value exactly 0.75 is **not** on the opposite side; the straddle requires one strictly above and one strictly below, matching §8's one-sided convention | §6.2, §8.1 |
| G19 | MINOR | the straddle rule is applied to branch 1, where it is unmotivated | **Implemented as required.** Branch 1 exempted; the rule now binds branch 4 and T2-4 only | §6.2, §8.1 |
| G20 | MINOR | the "verbatim" power sentence cannot accommodate its own filling rules | **Implemented as required.** Templates **2a** (bracketing cells) and **3a** (outside the grid) given verbatim, with the below-grid upper-bound clause verbatim too, and a prohibition on any other rewording | §8.4 rules 2–3 |
| G21 | MINOR | the power sentence requires `K` and no committed artifact computes it | **Implemented as required.** `event_ledger.py` now writes `n_localities` and the full locality table; **K = 16 at r30** (14 at r15, 20 at r50) carried in §2's table and read by §8.1's bootstrap | §2, §8.1, §4 |
| G22 | MINOR | the pessimistic arm is called "deliberately clumpier" and is clumpier on two of four statistics | **Implemented as required.** Described by what it is — more segments, lower max count, longer runs, more adjacencies, and **lower power where measurable** (.635 against .692 at n = 55; the n = 50 like-for-like pair is inside noise — restated per round-3 H2), which is the property that makes it the pessimistic arm | §11.3 |
| G23 | MINOR | the gate's pick-rate disclosure sits in §5.3, which no report reproduces | **Implemented as required.** 94.4% / 66.0% moved into §8.4's mandatory power sentence and pinned by filling rule 7, with artifacts, seeds and trial counts | §8.4 |
| G24 | MINOR | the n = 65 threshold rests on a cell 1.5 SE above 0.80 | **Implemented as required.** `.809 ± .0062`, interval [.797, .821], quoted with the crossing everywhere it appears, including T2-2's justification and the power sentence | §7.2, §8.2, §8.4 |
| G25 | MINOR | the §14 seed inventory is incomplete; the tripwire collides with 20260815 | **Implemented as required.** Complete inventory given, the `test_engine_identity.py` / `texture_quantile_retune.py` collision named as harmless, and 20260910 added | §14 |
| G26 | MINOR | a seal-time re-tune produces decisional numbers with no artifact slot | **Implemented as required.** Conditional §4 row 12 `data/texture_retune_at_seal.json`, written by the named `texture_retune_at_seal.py`, added to §11.4 clause 3, §8.4 rule 6, prerequisite 4 and the command list | §4 row 12, §11.4, §8.4 |
| G27 | NOTE | the blindness claim survives round 2, including for the rescue package | No action. The finding is load-bearing for the seal and is recorded here as verified by an independent party that read all five rescue scripts | §3, §11.2 |
| G28 | NOTE | the exactness argument for per-stratum standardisation is correct | No action; §5.2's first bullet stands (the outer divisor's justification did not — G4) | §5.2 |
| G29 | NOTE | the Tier-1-gated selection is a valid permutation test; no multiplicity owed | No action; §5.3 stands, and §9.1 now measures its size at both tiers | §5.3, §9.1 |
| G30 | NOTE | shared draws across tiers are implemented as registered | No action; §5.1's amendment describes what was measured | §5.1 |
| G31 | NOTE | the arithmetic of §7.2, §9.1, §9.2, §10.6, §11.2, §11.3, §13.15 and Appendix B checks out; all 22 §4 digests match | No action beyond the three exceptions of G3. The digests re-verified after the round-2 regenerations, and the changed ones re-pinned | §4, §7.2 |
| G32 | NOTE | the underpowered-seal structure is sound and the n = 65 pinning is not perverse; the one degree of freedom is a disclosure problem | No action beyond G2 and G12, which close and disclose it | §7.3, §8.2, §13.18 |

### A.3 — Round-3 disposition table (fixes applied by the supervisor, per the round-3 verdict "SEAL-READY WITH MINOR FIXES")

Referee round 3 (`docs/REFEREE_v3_round3.md`): 0 BLOCKER / 2 MAJOR / 7 MINOR /
4 NOTE, verdict **SEAL-READY WITH MINOR FIXES**, all fixes designated
supervisor-applicable. Applied 2026-08-13 by the supervising agent, verified
against the artifacts named per row.

| # | sev | finding, in one line | disposition | lands in |
|---|---|---|---|---|
| H1 | MAJOR | the discharged pass is not wired to the artifact that defines `n`; the equality was cited to a manifest | **Implemented.** §3.3 clause 6 registers adopted-coordinates-forward with the 3(f) sequencing rationale (digest cascade); §14 prerequisite 3(f) added, discharged before the freeze; interim guard: any differing ingestion-time adoption re-runs the equivalence check in-commit, non-identical blocks the freeze; the equality is now a computation — `coord_pass_equivalence.py` → `data/coord_pass_equivalence.json` (`47fe646b…`): identical at every radius, cell by cell, zero flips | §3.3 cl.6, §14 pre-req 3(f), §3.1, §4 code table |
| H2 | MAJOR | §11.3's power justification mis-cites .644 into `merged_by_texture` and quotes the higher of two measurements of the same cell | **Implemented.** Restated on the like-for-like pair (.603 vs .611 at 1000 trials, inside noise), the two 4000-trial re-measurements and the §7.2 pool named, arm assignment rested on n = 55/60 and the artifact's `verdict` field, and the mean-matched arm's *higher* n = 65 cell disclosed. A.2's G22 row corrected to match | §11.3, A.2 G22 row |
| H3 | MINOR | §3.2's recomputation not tied to the frozen snapshot; ordering vs the freeze unstated | **Implemented.** §3.2 names the frozen snapshot; the freeze-firing ledger's own recomputation is what §7.1 means by "after §3.2"; prerequisite 6 re-commits, not precedes | §3.2 |
| H4 | MINOR | templates 2a/3a are joint across arms with different grids; n = 46–49 is a live mixed case | **Implemented.** Rules 2–3 applied per arm; the mixed sentence given verbatim | §8.4 |
| H5 | MINOR | "on identical trials" mis-scoped; retired texture unflagged in §8.2's echo | **Implemented.** Artifact, seed, cell count and retired texture named in place; "identical trials" scoped to the parent-study comparison where it is true | §8.2 |
| H6 | MINOR | two decisional bare `CI`s survive the G11 rename | **Implemented.** §8.1 branch 4 and §8.2 T2-2 now read `CI_tier1`; A.2's G11 row is now accurate as written | §8.1 br.4, §8.2 T2-2 |
| H7 | MINOR | the two texture scripts refuse to run once the anchor row moves, and §14 does not say so | **Implemented.** Reproduction-horizon paragraph added: anchor-era ledger only, refusal is the tripwire working, §11.4 clause 3 is the successor | §14 |
| H8 | MINOR | Khirsara — the most `n`-relevant coordinate in the corpus — is frozen at tier (c) and the rules preclude improving it | **Implemented.** Disclosed by name in §3.1's depth-limit bullet, with the clause-4 price stated | §3.1 |
| H9 | MINOR | "sealed list" is pre-G10 wording | **Implemented.** "Frozen list", with the leftover noted | §7.3 cl.4 |
| H10–H13 | NOTE | freeze mechanics, underpowered-path discretion, pass blindness, verification record — all sound as audited | No action required by the referee; **H10's two disciplinary residuals were subsequently CLOSED on Lewis's instruction (2026-08-13)**: `hooks/pre-commit` enforces clause 5 (ledger regenerated against the staged corpus, hash-matched), the clause-6 interim guard, and the trigger-crossing jump guard; the one-source-per-commit convention is registered as §3.3 clause 7 | §3.3 cl.5–7 |

### A.4 — Round-4 disposition table (fixes applied 2026-08-13)

Referee round 4 (`docs/REFEREE_v3_round4.md`): 1 BLOCKER / 5 MAJOR / 7 MINOR /
5 NOTE, numbered J1–J18, verdict **REVISE AND RESUBMIT** on the strength of J1
alone. The referee recomputed every quoted power, size and specificity cell
from raw fire counts and found **no transcription error in revision 4**, and
verified the blindness of all four new measurement scripts independently
(J16, J17). Two findings needed Lewis and are ruled; the rest were designated
supervisor-applicable and are applied as the referee worded them, except where
a ruling required reconciliation and the reconciliation is named in the row.

| # | sev | finding, in one line | disposition | lands in |
|---|---|---|---|---|
| J1 | BLOCKER | the amendment unblinds the analyst mid-collection and no registered rule governs acquisition between the looks | **RULED (Lewis 2026-08-13): remedies 1 AND 3 together.** The **Look-2 confirmatory evidence base is frozen at the Look-1 seal** — `c` admits only events from targets on `data/hunt_list_at_seal.json` plus the dated, committed pre-Look-1 addendum `data/hunt_list_addendum_prelook1.json` (§4 row 13, frozen in the seal commit); targets first identified after Look 1 are **excluded from `c`** and reported separately as exploratory. The **no-site-preferences rule is registered verbatim as a binding clause**: no post-Look-1 acquisition contact may name or prioritise sites, targets are pursued in the pre-declared order of the frozen artifacts, every post-Look-1 ingestion is disclosed with the date its target was first identified, and the Look-1 result file's site-vs-predictor content may not travel with an acquisition request. §7.4.4 amended to state the true condition. *Remedy 2 (a registered acquisition blind) refused with the conflict named: Lewis is both hunter and reader, and a self-administered blind is the prohibition-on-intent §3.1 cl.5 was struck for* | §3.3 (ruled block), §7.4.4, §7.3 cl.3, §4 row 13, §12.1, §14 pre-req 10 |
| J2 | MAJOR | §3.3's admissibility argument is false at Tier 1, and §8.3 contradicts itself stating it | **Implemented as required (remedies 1–3); remedy 4 declined by ruling.** §3.3's argument restated tier by tier — {positive, CONTINUE} at Tier 2; {Fail on branch 1, Pass, Inconclusive on branch 3, CONTINUE} at Tier 1, where the only *non-firing* outcome is CONTINUE — and re-grounded on the **freeze-chooser's blindness** rather than on unreachability. The discretionary power ranges are printed: **[.6638, .9426] Tier 1 and [.2221, .5429] Tier 2** across the measured grid. §8.3 fixed to "At Look 1 there is no Fail **on branch 4**". **Remedy 4 (pinning the seal to the first post-round-4 ledger commit) NOT adopted [RULED — Lewis]**: the seal stays at Lewis's discretion, on the stated blindness ground | §3.3, §8.3, §7.4.5 |
| J3 | MAJOR | "exactly once per look" is not mechanically enforceable from the registered text | **Implemented as required (remedies 1–4).** Append-only **`data/alpha_ledger.json`** registered (look, tier, alpha_spent, utc_timestamp, corpus_sha256, ledger_sha256, git_head), written **before any statistic**; the run **refuses on a dirty working tree**; result file and ledger row **committed in the same commit** with the result's SHA-256 in the commit message; `hooks/pre-commit` gains a **fourth check** (append-only on the ledger and on `result_preregistered_v3_look*.json`), described here and **sequenced at prerequisite 8** as the supervisor's edit; cross-referenced from Appendix B item 3 | §12.1, §14, §4 note, App. B item 3, §14 pre-req 8 |
| J4 | MAJOR | template L2 omits the pessimistic-arm disclosure rule 5 declares mandatory, and may not be reworded to add it | **Implemented, reconciled with J6.** The referee's remedy was to add .7746 ± .0030 and the n = 80 clause to the n = 70 crossing sentence. J6's ruling moved the threshold to 80, so the sentence is **rewritten around the n = 80 cells** — .8534 ± .0025 (primary, lower bound .8484) and **.8220 ± .0027** (pessimistic, lower bound .8167) — with the n = 70 pair (.8124 / **.7746**) carried as the record of why 70 was refused, and "at n below **80**". Both figures the referee required appear; rule 5 re-checked against **both** templates (L1 needs none: no threshold is mentioned in a Look-1 report) | §8.4 template L2, §8.4 rule 5 |
| J5 | MAJOR | the [0.6α, 1.4α] band is registered with no trial count and no cell set | **Implemented (remedies 1 and 3); remedy 2 considered and declined.** Registered: **α ≤ .01 cells at ≥ 20,000 trials, α ≥ .02 at ≥ 4,000**, with the SE reasoning stated (1.8-SE window at α = .005 and 4,000 trials, 7.3% false failure per cell; 4.0-SE at 20,000). Cell set registered: the **size grid's n nearest that look's frozen `n`** {38, 55, 65, 70, 80}, at that look's two α, both textures, both tiers, with §8.4's bracketing discipline. **Remedy 2 (exact binomial acceptance region) declined for simplicity** and recorded as considered: at the registered trial counts the normal approximation is a 4-SE window. *Found while applying this: revision 4's "the dashes are cells the grid did not measure" was **false** — every cell is measured at all seven α; the five n = 70 values are filled in and the sentence struck* | §9.1 |
| J6 | MAJOR | the n = 70 threshold is set on the primary texture by a precedent written for power *reports*, in the branch that licenses a *negative claim* | **RULED (Lewis 2026-08-13): remedy 1 — `T2_NEGATIVE_MIN_N = 80`**, the smallest measured n at which the 0.80 crossing is reached on **both** admissible arms at α₂ = .045 (pessimistic **.8220 ± .0027** at n = 80, both locators; primary .8534 ± .0025). Recorded that this makes **T2-4 unreachable on any realistic path** (§13.18, window widened to [55, 79]); the 70-threshold reasoning is **retained in §7.2 as the primary-texture crossing record**. *Reconciliation the ruling forced, named rather than papered over*: §7.4.3's reason (iii) for the α split — that .045 is the α on which the negative branch is statable at all — is **withdrawn**, because at α = .04 the both-arms crossing is also n = 80; the split is unchanged and stands on reasons (i) and (ii) | §7.2, §8.2, §8.4, §9.2, §11.1, §13.18, §14, §7.4.3 |
| J7 | MINOR | §5.4's registered constant is literally false and a note is weaker than an edit | **Implemented as required.** First line amended to "`α = 0.05` one-sided, **per tier, family-wise across the two looks**; each run compares against that look's registered share. The 324 grid cells spend no α: their criterion is positivity, not significance." **The constant's value is unchanged**; the existing note is kept unedited as the conflict record. Revision 4's reading of the workorder's scope bound is recorded as too strict | §5.4 |
| J8 | MINOR | the 94.4 → 94.3 change puts the verbatim template in breach of rule 8 (G13) | **Supervisor's instruction (2026-08-13, not a Lewis ruling): restore 94.4% with both artifacts cited.** Template L2 quotes **94.4%** — revision 3's certified figure — with **0.9443 (stack, 4,000 trials) and 0.9426 (sequential grid, 20,000)** stated beside it, so rule 7's promise that both are quoted is kept by the sentence itself. *Divergence from the referee's wording named*: the referee's remedy quoted 94.3% with both figures; the ruling prefers restoring the verbatim digit, and rule 8 is satisfied either way because what it requires is the disclosure of both, not the choice of which to round | §8.4 template L2, §8.4 rule 7 |
| J9 | MINOR | the seed-collision harmlessness argument has one false leg | **Implemented as required.** "on different DGPs" **struck**: 3(d) reads the same primary texture and the same `event_counts_p` generator as the colliding `primary\|phys\|n40` cell. The true reasons carry it — different `n` (stated for both pairs), no cross-comparison, per-cell seeds recorded, cells independently recomputable | §14 |
| J10 | MINOR | §7.4.2 and §7.3 disagree on whether Look 2 at the date is mandatory, and post-Look-1 that discretion is unblinded | **RULED (Lewis 2026-08-13), with the referee.** §7.4.2 governs and says so: Look 2 **runs** at the first of the three events, mechanically, with no discretion. §7.3's "Lewis **may** — exactly once — seal and run" amended to "Look 2 **runs** — exactly once". §12.1(c) registers what happens if Look 2 nevertheless never runs | §7.4.2, §7.3, §12.1(c), §14 |
| J11 | MINOR | §11.4's per-look texture check can invalidate the texture that located the threshold | **Implemented as required.** §11.4 clause 3 gains: a re-tune at either look must **re-locate the Tier-2 80% crossing at α₂ = .045 under the re-tuned texture**, on both arms and on the registered locator; **if the re-located crossing exceeds 80, T2-4 is unavailable at that look** and every Tier-2 non-rejection routes to T2-2's INCONCLUSIVE. The clause can only remove reachability, never restore it | §11.4 cl.3 |
| J12 | MINOR | the asymmetric termination cases are unregistered | **Implemented as required.** §12.1 registers all three: **(a)** a terminated tier's statistics are still computed at the later look as inputs to the surviving tier, reported descriptively, **no α spent and no verdict attached** (in particular a Look-2 Tier-1 p-value is not compared to α₂); **(b)** a Look-1 confirmatory positive is not revisited, and the Look-2 report **restates it verbatim** beside its own result; **(c)** if Look 2 never runs, the Look-1 report is the terminal output and the unspent α **lapses** | §12.1 |
| J13 | MINOR | §7.4.5's Look-1 table understates the freeze's reach | **Implemented, the stronger option.** The α₁ table is widened to **all eight grid n at both textures** (32 cells, from the artifact's fire counts) and the caption corrected: n = 38 and 40 remain the expected cells and are bolded, but filling rule 1 permits any grid n. The discretionary range is stated beneath the table | §7.4.5 |
| J14 | NOTE | adding Tier-1 power to both templates is right; keep it | No action. Kept; nothing in the round-4 fixes touches it | §8.4 |
| J15 | NOTE | the 65 → 70 move is licensed, and for the right reason | No action beyond confirming the direction still holds: the 70 → 80 move is likewise an amendment before sealing, and likewise **against** the package's interest, which is recorded where the threshold lives | §8.2, §7.2 |
| J16 | NOTE | blindness of the new code paths, verified independently | No action. Recorded as a second independent verification of the property the seal rests on | §4, §14 |
| J17 | NOTE | every quoted cell reproduces from raw fire counts | No action. Every number written by the round-4 fixes was likewise verified against fire counts before being written | §7.2, §7.4.5, §9.1, §9.2 |
| J18 | NOTE | reusing run seed 20260811 at both looks is harmless, mildly worse than two seeds | **No change to the seed**, but the disclosure sharpened per the referee's closing sentence: the reuse is recorded in §13.20 as a deliberate choice that makes the two looks share Monte Carlo error, not merely as a convenience | §13.20, §14 |
| **J19** | MAJOR (resubmission check) | the Look-2 evidence-base rule as drafted excluded most of the existing corpus — the rows-11/13 formulation was made operative where the rule is about the increment, so Look 2's `c` would have been *smaller* than Look 1's, breaking the nesting §7.4.4 rests on | **Implemented as the referee worded it (supervisor edit, 2026-08-13).** §3.3 clause 1 restated on the increment: `c` at Look 2 = the Look-1 frozen corpus (§4 row 6 at the Look-1 freeze) + post-Look-1 ingestions from targets on row 11 or row 13; `c` monotone across the looks by construction. The rows-11/13 formulation replaced at §7.4.4, §7.3 clause 3, §8.1/§14's script contract and the Look-2 governance paragraph with citations to the restated clause | §3.3, §7.4.4, §7.3 cl.3, §14 |
| **J20** | MINOR (resubmission check) | extraction order and commit timing between the looks were unregistered, selecting which pre-approved events land inside `c` (withholding a commit across the Look-2 freeze excludes its events) | **Implemented as required.** Promptness clause added to §3.3's ruled block: every date received is ingested in the next ingestion commit and no later than 14 days after receipt (the number pinned, not load-bearing); receipt dates recorded in the §12.1 disclosure; no received-and-verified date may be held uncommitted across a Look-2 freeze event | §3.3, §12.1 |
| **J21** | MINOR (resubmission check) | three live-board sentences left at 38 after the `a3c7bcb` ingestion (41/36), one of which asserted §8.4 would quote the n = 38/40 cells when rule 2 in fact brackets 41 with n = 40/50 | **Implemented as required.** All three restated on the live board (41/36, `a3c7bcb`) with the design-snapshot/live-board distinction named; the power-quoting sentence restated as "whichever measured cells §8.4's filling rules select at the frozen n" | §3.3, §7.4.5, §8.4 rule 3 |

## Appendix B — Design rationale: what was refused, and why it may not be re-proposed

Recorded here so that a post-seal reader — or a post-seal author looking at a
disappointing p-value — cannot re-propose these as improvements without
confronting the reason they were declined while still blind. Items 1 and 2 were
both measured, both would have raised the power figure, and both were refused
on 2026-08-13. **Item 3 is new in revision 4 and is a different kind of
refusal**: not a design that buys power, but a procedure that would have
destroyed the registration's error control while appearing to change nothing.
Revision 3's closing item, "directions measured and closed", is **renumbered
from 3 to 4** to make room for it; that renumbering is noted here rather than
performed silently, and no text in it changes.

**1. γ = 0.75 in place of γ = 1** (per-stratum standardisation exponent).
Measured gain: +1.7 points at n = 50 (.710 against .693). Refused because
γ = 0.75 is a **tuned constant selected off a flat synthetic optimum**: the
sweep reads .708 / .717 / .704 at γ = 0.5 / 0.75 / 1.0 with SE ≈ 0.010 each,
so the advantage over γ = 1 is about 2.3 combined standard errors on a curve
that is flat across the whole region. Registering a constant chosen from a
flat optimum is a garden-of-forking-paths move for a gain that may not exist.
γ = 1 is the principled point — equal information per stratum — and γ is
carried as a declared sensitivity axis (§10.6) with no bearing on the verdict.

**2. Partial residualization, λ < 1.** Measured gain: up to +4.2 points at
n = 50 within the formally admissible range (λ = 0.925 gives .734 against
.692). Refused because **every point of that power comes directly out of the
specificity margin that guards the conclusion**. As λ falls from 1.000 to
0.925, maximum residual leakage climbs 0.068 → 0.148 against the §9.3 gate of
0.15, and the geometry-only DGP fire rate climbs 0.062 → 0.091 against the
§9.2 gate of 0.10 — the two move almost exactly in step, because they are the
same quantity viewed twice. The leakage tripwire and the specificity gate
exist to protect precisely the claim Tier 2 makes: that the signal is physics
and not coastal geometry. Buying power by consuming the margin on the tripwire
that guards the conclusion improves the number while degrading the evidence.

And it does not even buy the thing it was for: the maximum-aggression variant
(γ = 0.75, λ = 0.925) reaches only **.752** at n = 50 and **.792** at n = 55,
still short of 0.80, with leakage at 0.148 of 0.150 and geometry-DGP fire at
0.072 of 0.100. The numbers are in `part_c_verdict` of
`data/tier2_rescue_frontier.json` and in the §3.3 table of
`docs/TIER2_RESCUE.md`; a future proposer must argue against them, not around
them.

**3. Run now, wipe the result, and re-run later as though the first run never
happened** **[REFUSED — Lewis, 2026-08-13, after full argument; recorded in
`docs/workorders/prereg-v3-seal-and-run/manifest.md`]**.

This is the proposal the two-look amendment exists to replace, and it is
recorded here because it is the one a post-seal author will reach for after a
disappointing Look 1. The proposal: run the registered test at the current
corpus; look at the result; if it disappoints, discard the numbers, delete the
output, tell no one, and run again later on a fed corpus, reporting that later
run as the registration's single one-shot result.

**Why it is refused.** A p-value is a property of the **procedure**, not of the
numbers that are kept. The procedure being described is *"run; if the result is
disappointing, run again on more data and report the second one"*, and under
that procedure the reported p-value is not the p-value of a single test — it is
the p-value of the smaller of two draws, which is anticonservative by
construction. **The decision to continue is conditioned on the first outcome,
so the selection survives any wiping**: what is deleted is the evidence of the
first look, not its effect on which second look happened. Lewis's own
restatement is the correct one and is recorded verbatim: *"the decision is the
medium through which the contagion passes."* Nothing about deleting a file
touches that medium. The α is spent when the statistic is computed and read,
not when a number is written down.

The proposal is also the exact failure three referee rounds exist to make
impossible — an unplanned interim analysis dressed as a fresh experiment — and
it would contaminate any successor design, since a later registration on the
same record could not honestly claim the record was unspent.

**What was registered instead, and why it gives Lewis what he wanted.** The
legitimate form of "look now without forfeiting the later shot" is the
**planned interim analysis**: declare both looks and both α before either
happens, and pay for the first look out of α the design already has. That is
§7.4. It costs 1.5–1.8 points of Tier-2 power and 3.5–5.2 of Tier-1 at Look 2
(§7.4.6), which is the honest price of the early look, and it is paid in the
open. **A future proposer of the wipe must explain why a procedure whose type-I
rate is bounded by construction should be replaced by one whose type-I rate is
unknown and demonstrably above .05** — and must do so knowing that the
alternative was available, was measured, and was taken.

**What now stands between a post-seal author and this procedure** (added
2026-08-13, round 4, J3). The refusal above is the reason; §12.1's α ledger is
the mechanism. `data/alpha_ledger.json` records the spending of α **before the
statistic is computed**, so the row survives the deletion of the result file;
the run refuses on a dirty tree; the result file and the row are committed
together with the result's SHA-256 in the commit message; and
`hooks/pre-commit`'s fourth check refuses any commit that deletes or modifies
either. A determined author can still `--no-verify` and rewrite history. What
the mechanism guarantees is that doing so **leaves a trace** — which is all a
pre-registration ever achieves, and it is more than a refusal in prose
achieves on its own.

**4. Directions measured and closed, so they need not be re-explored**: rank
score functions other than linear (all worse, monotonically in curvature);
mechanism pooling by sum-of-z or composite vector (both much worse than the
min-p charge they were meant to avoid); weight transforms other than capped3
(flat within noise); finer within-stratum blocking (loses power *and* sits
higher in the size band); matched-pair / within-decile residualization
(removes more geometry — leakage 0.0071 — but more physics too: .610 against
.685, and loses in all 18 measured cells); hierarchical gatekeeping and α
reallocation (no unspent α exists anywhere in the design; the joint
probability of both claims, 0.661, is *lower* than Tier 2 alone); tapered
multi-radius assignment (ceiling of one to two points, and unmeasurable on a
DGP with no distance dimension); Bayes-factor reframe (a presentation change
dressed as a methods change). Each is documented with its killing number in
`docs/TIER2_RESCUE.md` §§2, 4.
