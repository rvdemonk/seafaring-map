---
created: 2026-08-11
status: ROUND 1 FINDINGS
tags: [seafaring-map, preregistration, v3, referee, audit, blind]
source: "Independent adversarial audit of docs/PREREGISTRATION_v3.md (DRAFT) against data/power_study_v3.json, data/power_study_v3_075.json, power_study_v3.py, power_study_v3_075.py, test_preregistered.py, data/calibration_report.json, data/sites.json, data/segments.npz, data/strata.json, docs/DATA_HUNT.md, docs/PREREGISTRATION_p3k14c.md, docs/REPORT_p3k14c.md, and git history"
purpose: Round-1 referee findings on pre-registration v3, with required remedies, before the seal
---

# Referee round 1: pre-registration v3

The charge was "is each design choice motivated by power, or by having seen
something?" On that specific question the draft comes out **well**. I could
not find a design choice traceable to a predictor-vs-site observation, and I
independently confirmed that no such observation exists in any committed
artifact. The blindness claim of the preamble survives.

What the draft does not survive is a narrower and more mundane attack: **the
document's own numbers do not reproduce from the artifacts it names**, and
two of its load-bearing quantities — the meaning of "event-AUC 0.75" and the
power guaranteed by the trigger — are underdetermined by the registered text.
A registration that is honest but ambiguous is not sealable, because the
ambiguity is resolved after unblinding, by whoever is holding the result.

Verification method: every quoted figure was recomputed from the artifact.
No site-vs-predictor statistic was computed. `data/sites.json` was joined
only to `data/segments.npz` (pure geometry: `seg_lon`, `seg_lat`, `arc_id`,
`arc_pos`, `land_wkb`) and to `data/strata.json` (region labels).
`data/prediction_vectors.json` was opened only to read its SHA-256.

---

## Summary

| severity | count |
|---|---|
| BLOCKER | 3 |
| MAJOR | 21 |
| MINOR | 8 |
| NOTE (sound, no action) | 5 |
| **total findings** | **32** |

**BLOCKERS**: F1 (the units of 0.75 are unpinned), F2 (the trigger does not
buy the power it is sold as buying), F3 (nothing re-checks the texture anchor
at seal, though the corpus grows ~50% between anchor and seal).

---

## BLOCKERS

### F1 — BLOCKER — §6, §7.1, §7.2, §8.1 branch 4. "Event-AUC 0.75" names three different quantities, and the draft never says which one is registered.

The draft uses "eAUC 0.75" as (a) the declared minimum interesting effect,
(b) the effect at which Tier-2 power is quoted, and (c) the value branch 4
compares a bootstrap CI against. These are not the same quantity under the
draft's own definitions.

§6 defines the ruler as `eAUC = (1/n) Σ_j c_j · rankpct_j` and then says
"Tier-2 effect = the same formula with `z` = the residualized vector". So the
document defines *two* eAUCs — Tier-1 (raw physics ranks) and Tier-2
(residual ranks) — and declares a single bar of 0.75 without saying which
ruler it is on.

The power basis answers unambiguously, and it is the Tier-1 answer.
`power_study_v3.py:191-193` computes `rankpct["phys"]` from
`rankdata(pred["betweenness"])`, and `run_cell` records
`event_auc_mean = rankpct[ruler][ev_segs].mean()` with `ruler = "phys"` for
the physics DGP. So every "eAUC" label on a physics row — including the
0.7492 in `data/power_study_v3_075.json` — is a **Tier-1, raw-physics** eAUC,
while the power reported beside it is the **Tier-2 rejection rate**. The
registered sentence "Tier-2 power at the declared minimum effect" therefore
means: *if the world places events with raw-physics eAUC 0.75 via a
physics-driven process, Tier 2 rejects 80% of the time*.

Why this is a blocker and not pedantry: the parent study measured the
residual-ruler rows too, and they are not close. At n = 50, matched, capped3:

| ruler the eAUC is measured on | eAUC | Tier-2 power |
|---|---|---|
| raw physics (`phys` DGP, k*=3.19) | 0.749 | **0.755** |
| residual (`resid` DGP, k=4) | 0.754 | **0.981** |

Same nominal 0.75, power differing by 23 points. Whichever reading is
adopted after unblinding changes both the trigger's justification and branch
4's verdict. Branch 4 compounds it: "the 95% bootstrap CI on the winning
mechanism's eAUC includes the declared minimum interesting effect (0.75)"
does not say Tier 1 or Tier 2, and §8.1 elsewhere reports both per cell.

A third latent reading: the power figure is conditional on a *physics*
generating process. Under a geometry-driven process producing the identical
raw-physics eAUC of ~0.75, Tier 2 fires at 0.04 (§9.2, verified). So "Tier 2
is powered at 0.75" is not a statement about observing eAUC 0.75; it is a
statement about a world. The draft never says so.

**Required.** Add to §6, in one sentence and in bold: the declared minimum
interesting effect is **Tier-1 (raw-physics-rank) event-AUC**, measured with
raw counts, matching `event_auc_mean` in the power artifacts; the Tier-2
residual eAUC is descriptive and carries no registered bar. Amend §8.1 branch
4 to name the tier and the mechanism-selection rule explicitly. Amend §7.2 to
state that the tabulated power is Tier-2 rejection **under a physics-driven
DGP at that Tier-1 eAUC**, and that the same observed eAUC arising from
geometry yields Tier-2 power at α by construction.

### F2 — BLOCKER — §7.1, §7.2 addendum. The effective-weight trigger does not deliver the power the addendum claims, and it is *least* likely to when the hunt behaves best.

The ruling converts the approved raw-50 into `Σ min(c_j,3) ≥ 50`, justified
by: (i) anti-gaming, (ii) the assertion that effective-weight 50 implies
"≈ 54–55 raw events" at current texture, and (iii) the measured 80% crossing
at raw n ≈ 56. The three do not compose.

The mapping in (ii) is a projection off a fixed cap-loss ratio, and the ratio
is not fixed — it is a function of *where the hunt sends its acquisitions*,
which the trigger itself now steers. Both directions are live:

- If every remaining acquisition lands on an empty segment — precisely what
  §7.1 instructs, and what `docs/DATA_HUNT.md` Band A is built to do
  (Dholavira → 126, Balakot → 172, Kalba → 402, all empty) — then each event
  adds +1 raw and +1 weight. From the true current state (38 events, weight
  34; see F4), weight 50 is reached at **raw n = 54**.
- If acquisitions land on saturated segments, weight 50 needs more raw
  events, and the trigger correctly refuses to fire.

So the trigger fires earliest exactly when the hunt is most disciplined.
Measured Tier-2 capped3 power at raw n = 54, matched texture, interpolating
`data/power_study_v3_075.json` (.755 at n=50, .798 at n=55): **≈ 0.789**.
Under harsh texture at the declared 0.75, interpolating the parent study's
realized-0.719 (.569) and realized-0.761 (.758) rows: **≈ 0.71**. The
addendum's claim that "the anti-gaming trigger and the honest-power trigger
coincide numerically" is true only under the pessimistic hunt.

One trigger cannot serve two objectives that pull in opposite directions.
Anti-gaming is a floor on *weight*; power is a floor on *raw n* (the power
grid is indexed by `n_ev`, nothing in either artifact is indexed by weight).

**Required.** Register a **conjunctive** trigger:
`n_raw ≥ 55 AND Σ_j min(c_j,3) ≥ 50`, both at r30 on the unspent record after
§3.1 and §3.2. The raw arm carries the power guarantee (measured .798 at
n = 55, within one Monte Carlo SE of 0.80); the weight arm carries the
anti-gaming guarantee. Delete the "≈ 54–55 raw" projection from §7.1 — it is
an estimate presented where a guarantee is needed, and the conjunctive form
makes it unnecessary. State explicitly that the 80% figure is **matched
texture only** and that harsh-texture power at the declared minimum is
≈ 0.71 at that n.

### F3 — BLOCKER — §11, §8.3. Nothing requires the texture anchor to be re-verified at seal, though the entire power claim rests on it and the corpus will have grown by ~50% by then.

The matched DGP's two parameters (`frac = 0.6`, `geom_p = 0.5`) were tuned so
that a synthetic record reproduces four measured statistics of the real
record **at n = 35**. The trigger will not fire until n ≥ 55. Between anchor
and seal the corpus grows by roughly half, and the hunt is now explicitly
steered toward *empty* segments (F2), which systematically pushes the
realized texture away from the one the DGP was tuned to. The matched row is
the sole basis for the 80% claim, and no clause in the registration requires
anyone to look at whether it still describes the record at the moment the
test runs.

This has already happened once, silently, during the drafting window: the
anchor describes 35 events on 21 segments with profile [5,4,3,3,2,2,2,1×14];
the corpus today holds 38 events on 23 segments with profile
[5,4,4,3,2,2,2,1×16] (F4). Nothing in the document noticed.

§8.3's filling rule inherits the gap. It says "read the capped3 Tier-2 rows
… for the relevant texture" and then reports both matched and harsh blanks —
so no choice is forced, which is good. But neither row is a *bound*. If the
observed record at seal is clumpier than the harsh DGP, the harsh row is not
a floor and the power sentence is simply wrong in both blanks, with nothing
to catch it.

**Required.** Register a seal-time texture check, predictor-free and free
under Amendment 1:

1. A committed script (no predictor import) recomputes, from the hash-pinned
   corpus at r30: n, distinct occupied segments, the full count profile,
   coast-order adjacency count, and maximum coast-order run. Output
   `data/real_record_texture_at_seal.json`, hash-pinned in §3.2's list.
2. The same statistics are computed for the matched and harsh DGPs at the
   observed n (synthetic, free) and tabulated beside the observed values.
3. A registered rule: if the observed texture lies between the two DGPs on
   every statistic, both rows may be quoted as in §8.3. **If the observed
   record is clumpier than the harsh DGP on any statistic, the harsh row may
   not be described as a lower bound**, the power sentence must say so
   verbatim, and a harsh-recalibrated row must be measured (synthetic, free,
   minutes) before the run.
4. §11 must state that the anchor is an n = 35 snapshot and that clause 3 is
   the mechanism that keeps it honest at n ≈ 55.

---

## MAJOR

### F4 — MAJOR — §2, §7.1, §11, §13. Every "current record" figure in the draft is stale, and three documents give three different live counts, none of which is right.

Recomputed from `data/sites.json` (window `main_dr0`) against
`data/segments.npz` midpoints by haversine, v3's rule (`d_segment ≤ r`):

| radius | events | occupied segments | Σ min(c,3) |
|---|---|---|---|
| r15 | 35 | 21 | 32 |
| **r30 (primary)** | **38** | **23** | **34** |
| r50 | 42 | 27 | 38 |

The draft quotes 35 / 21 / 32 at r30 throughout. `docs/DATA_HUNT.md`
(refreshed the same day) quotes 37 / 22 / 33 at r30 and simultaneously prints
a per-segment ledger that sums to 35 / 21 / 32 — self-inconsistent within one
document. Git resolves the sequence: `0dc283f` Dholavira (35→36), `c52fb48`
HD-1 (→37), `d347428` Kalba (→38, weight 34). Three events were ingested
during the drafting window; the draft captured the pre-Dholavira state,
DATA_HUNT the pre-Kalba state.

I initially suspected a radius mislabel, because today's r15 record is
*exactly* 35 / 21 / 32 with profile [5,4,3,3,2,2,2,1×14] — identical to the
draft's claimed r30 figures on all four statistics. Git shows this is
coincidence, not error: today's r15 happens to equal the pre-ingestion r30.
I record the coincidence because it is a trap for the next reader, and
because it means an actual r15/r30 mix-up would be undetectable by inspection
of the numbers alone.

Downstream errors, all in the *conservative* direction (the record is ahead
of where the draft thinks it is), which is a point in the authors' favour but
does not make them harmless:

- §7.1's "32 effective weight over 35 events, 21 occupied segments" and the
  "≈ 54–55 raw" projection derived from it. At 34/38 the ratio gives ≈ 56.
- §7.1's cap-saturation list "411 with 5, 383 with 4, 414 and 419 with 3".
  At r30 it is 411 = 5, 383 = 4, **419 = 4**, 414 = 3. The argument survives
  (419 is still saturated, so the HD-1 exhibit stands) but the list is wrong.
- §2's "v2's r30 mask lights 23 segments; the v3 rule occupies 21". Both
  stale: v2's rule (`d_coast ≤ 30`) now lights **25**; v3's rule occupies
  **23**. The sentence exists to warn that the two numbers must never be
  quoted for each other, and it quotes two wrong numbers to do it.
- §13.11's "Oman holds 19 of 35 current events" mixes snapshots: 19 is
  today's Oman count, 35 is the pre-ingestion total. It is 19 of 38.
- §11's texture anchor (see F3).

**Required.** Commit a single predictor-free `event_ledger.py` writing
`data/event_ledger.json` (events, occupied segments, weight, count profile,
per-stratum counts, at r15/r30/r50, plus the corpus SHA-256). Every count in
the registration, in DATA_HUNT and in the power-study prose is regenerated
from that artifact and cited to it. No count is typed by hand into any
document again.

### F5 — MAJOR — §3.2. The bug that justifies the mandatory re-verification rule does not exist.

§3.2 states: "the `segment` field stored on clusters in `data/sites.json` is
unreliable for merged or coordinate-collided clusters (cluster 148, Harappa,
is stored against segment 131 at 705 km)."

Verified against the artifact: **cluster 148 is Lothal**, stored against
segment 72 at 30.25 km, and my independent haversine recomputation gives
segment 72 at 30.22 km. Across all 144 clusters, stored-vs-recomputed nearest
segment mismatches: **0 of 144**. Maximum |stored − recomputed| distance:
0.87 km (earth-radius convention). The stored field is currently entirely
reliable.

The rule itself is good and I want it kept — recomputation is free, and a
registration should not trust a derived field. But a registered rule
justified by a fabricated defect is exactly the kind of thing that destroys
a reader's trust in the rest of the document, and if the authors cannot
reconstruct where the Harappa/131/705 km claim came from, that is itself
worth knowing.

**Required.** Either produce the artifact state in which the claim was true
(and cite the commit), or delete the claim and restate the rationale
honestly: the stored field is derived, the recomputation costs nothing, and
a one-shot test must not depend on a field no hash guards. Report the 0/144
verification result in §3.2 as the pre-seal baseline.

### F6 — MAJOR — §13.12. "Segments 140–200 hold zero dated in-window events" is false, and contradicts §3.1 of the same document.

At r30 the `indus` stratum holds 1 event: Khirsara, cluster 137, segment
**145**, at 29.62 km. §3.1 names Khirsara explicitly as "29.6 km in". Also
inside that index range: Dholavira at segment 126 (just outside 140, but the
declared limitation's "roughly segments 140–200" is doing the work).

**Required.** Restate §13.12 from `data/event_ledger.json`: name the actual
empty stretch by segment range and stratum, and say how many events the
Makran / Las Bela / Indus stretch holds at each radius. The limitation is
real and important; it just needs to be true.

### F7 — MAJOR — §11. The disclosure's answer to its own residual attack is circular with respect to every geometric confounder that is not the twin.

§11 states the attack — the record may cluster on "a particular kind of
coastline" — and answers: "A geometric channel of the kind this attack posits
is precisely what that row is built to catch, and it does not fire."

It is not. The specificity row generates sites from `geo_betweenness`: the
same graph machinery on a physics-free graph with `exp(−d/300 km)` weights.
That is one specific *graph-geometric* construct. It says nothing about the
physiographic drivers that actually place Bronze Age coastal settlement:
river mouths and freshwater (Lothal, Bhagatrav, the Indus delta), sheltered
anchorage, shelf bathymetry, estuarine access. If any of those correlates
with betweenness — and deltas, straits and embayments are exactly the
coastline forms that both attract settlement and generate graph
through-traffic — Tier 2 does not control for it, because the residualization
is only against the twin.

So the answer reduces to: "we controlled for geometry" where "geometry" means
"the one geometric variable we built a twin for". The draft's final paragraph
("What the harsh row does not bound") half-concedes this and then the
preceding paragraph un-concedes it. The two paragraphs contradict.

**Required.** Delete the claim that the specificity row catches "a geometric
channel of the kind this attack posits". Replace with: the specificity row
bounds the **graph-geometric** channel represented by the twin, and bounds
nothing else. Add a declared limitation in §13 naming the unmodelled
physiographic confounders by name. Add, as a pre-registered *secondary*
(§10, no bearing on the verdict), the model rank of segments hosting the
river-mouth sites against the rest — descriptive, cheap, and it lets a reader
see the confound rather than take the registration's word that it is small.

### F8 — MAJOR — §11, `power_study_v3.py:147`. The texture parameters were tuned under a predictor-driven DGP, so the tuning is not demonstrably predictor-free.

This is the sharpest version of the blindness charge I can construct, and I
do not think the draft has closed it.

`frac` and `geom_p` were chosen so that the *matched* DGP reproduces four
real-record statistics. But the matched DGP draws localities
`∝ rankpct(betweenness)^k` — at k ∈ {2,4,8}, not at k = 0. Betweenness is
spatially autocorrelated along the coast, so higher k concentrates localities
into coast-order-adjacent positions, which changes exactly the statistics
being matched (distinct segments, adjacency count, max run). The tuned
(`frac`, `geom_p`) therefore absorbed a comparison between *the real record's
clumping* and *the physics predictor's spatial concentration pattern*. That
is a weak, indirect, but genuine function of the predictor and the site
locations jointly — which is the thing the blindness statement forbids.

I stress: weak, and plausibly negligible. But "plausibly negligible" is not
the standard this project has held itself to, and the check is free.

**Required.** Two steps, both synthetic and blindness-safe:

1. Measure the texture statistics (distinct segments, adjacencies, max run)
   as a function of k at fixed (`frac`, `geom_p`), both textures, and report
   the sensitivity. If texture is flat in k, the tuning is k-orthogonal and
   the objection dissolves — say so with the number.
2. If it is not flat, **re-tune (`frac`, `geom_p`) under the null DGP
   (k = 0, uniform localities)**, where no predictor enters the generating
   process at all, then apply those parameters unchanged at every k and
   report the realized texture per cell. This makes the tuning provably a
   function of the real record and the coastline only. Re-run the affected
   power cells.

### F9 — MAJOR — §11, `power_study_v3.py:254`. The numbers the disclosure exists to disclose are not in the artifact it cites.

§11: "The real-record anchor is recorded in the artifact itself
(`real_record_anchor` in `data/power_study_v3.json`)." What is actually
recorded is `{clusters_r30: 35, distinct_segments: 21, clusters_r50: 39,
note: "counts only"}`. The count profile [5,4,3,3,2,2,2,1×14], the 7
adjacencies and the max run of 5 — the three statistics that actually tuned
`geom_p`, and the ones a sceptic must check — are stated in prose in two
markdown files and pinned nowhere. Nor is there any committed code that
computed them from the corpus, so a reader cannot reproduce them at all.

Separately: `clusters_r50: 39` does not reconcile. Today's r50 is 42; the
pre-ingestion r50 would have been 39 only if all three ingested events fell
inside r50, which they did. So this one is consistent with the F4 snapshot
lag rather than an independent error.

**Required.** Fold into F3's `real_record_texture*.json`: the anchor
statistics must be *computed by committed code from the hash-pinned corpus*,
written to an artifact, and cited. Prose numbers with no generating code have
no place in the evidentiary base of a one-shot test.

### F10 — MAJOR — §5, §7.2, §14, §4. The 0.75 measurement is relied on in §7.2 and invisible everywhere else.

The supervisor addendum makes `data/power_study_v3_075.json` the basis of the
trigger. But:

- §4's frozen-inputs table does not list it, so it is not hash-pinned and
  `--verify` will not check it.
- §8.3's filling rule points only at `data/power_study_v3.json`. Applying the
  rule as written at n = 55 gives: matched row 0.70 never reaches .80 (max
  .744 at n = 80); row 0.77 gives .846 at n = 50 — so the registered power
  sentence would read "powered at 80% to detect event-AUC ≥ **0.77**", when
  the commissioned measurement says 0.749 at n = 55 (.798). The rule
  reintroduces exactly the interpolation error it was written to prevent,
  in the pessimistic direction.
- §14 seal-prerequisite 2 still lists the measurement as outstanding
  ("[DRAFTER'S RECOMMENDATION]"), contradicting §7.2 which says it is done.
- §14's command list omits `power_study_v3_075.py`.

**Required.** Add `data/power_study_v3_075.json` to §4 with its full SHA-256;
add its rows to §8.3's tabulated set (they are measurements now, not
interpolations); close prerequisite 2 with the artifact and commit hash; add
the script to the command list.

### F11 — MAJOR — §5, appendix row 3. B = 1000 at the primary cell is a real cost with no compensating benefit.

The draft's argument is that B = 1000 makes "the registered α behaviour the
measured α behaviour". That inverts the relationship. A permutation test's
type-I control is exact at any B; what B buys is *resolution*, and the
calibration tripwire's measured spread (0.042–0.060 for capped3 Tier 2) is
Monte Carlo noise in the measurement, not a property of the test that needs
matching. At B = 1000 the standard error on a p-value near 0.05 is ≈ 0.0069;
a world whose true permutation p is 0.045 reports p ≥ 0.05 about a quarter of
the time. For a **one-shot** registered decision at a hard α = 0.05
threshold, that is a coin-flip band around the verdict boundary, purchased
for no reason: the primary cell is one cell, `ShiftEngine` is ~2 ms/trial,
and v2 used 10,000.

Power is weakly increasing in B, so raising it cannot make the measured power
figures optimistic — they remain a conservative floor.

**Required.** `B = 10,000` at the primary cell (Tier 1 and Tier 2), matching
v2. Retain `B = 1000` for the 324 grid cells, where the criterion is
positivity rather than significance and the cost is 324×. State in §5 that
the power basis was measured at B = 1000 and is therefore a floor for the
registered configuration.

### F12 — MAJOR — §6, §8.1 branch 4. The raw-count effect ruler is a real inflation channel on the real record, and the draft's defence covers only the synthetic one.

The asymmetry (raw counts in the ruler, capped weights in the statistic) is
defended on the ground that the power study measured eAUC the same way, so
declared effect and tabulated power refer to the same quantity. That defence
is valid *for the synthetic DGP* and does not transfer, because the DGP is
far less concentrated than the real record. Under matched texture the DGP
spreads n = 35 over ~24 segments with max count ~4.3; the real r30 record
puts 19 of 38 events in one stratum with segments at 5 and 4.

Consequence: a single over-excavated tell on a high-ranked segment moves the
*reported effect* (raw ruler) with full multiplicity while contributing only
3 units to the *statistic that gates significance* (capped). Branch 4 then
compares a CI on the inflatable quantity against 0.75. §13.11 already
identifies survey intensity as the leading threat and names the cap as the
mitigation — but the mitigation is switched off in precisely the place where
the effect is reported and where a verdict boundary sits.

**Required.** Keep the raw-count ruler as primary (it must match the power
basis) but register alongside it
`eAUC_w = Σ_j w_j·rankpct_j / Σ_j w_j`, the capped-weight effect, as a
**mandatory co-reported figure** in every claim sentence and every power
sentence. Register a straddle rule for branch 4: if the two rulers fall on
opposite sides of the declared minimum, the verdict is **Inconclusive** and
the report states which ruler gave which. This costs nothing when the record
is well-spread and binds exactly when survey intensity is doing the work.

### F13 — MAJOR — §7.3. A minimum interesting effect that moves with sample size is not a minimum interesting effect. Delete the re-declaration; keep the disclosure.

Charge H asks whether "exhausted" has wiggle room. It does (F14). But the
deeper objection is that the fallback should not exist in this form at all.

The declared minimum interesting effect is a **scientific** judgement: the
smallest association that would make the engine worth believing. Nothing
about the radiocarbon record's growth rate bears on it. §7.3 makes it a
function of sample size — and moves it to precisely the value the power study
called "transparently bar-set-at-power and the referee should refuse it".
Registering the refused value as a delayed option, with a trigger date chosen
while already knowing that `docs/DATA_HUNT.md` §6 estimates a ceiling of
42–52 raw events *below the ~55 the trigger needs*, means the drafter has
registered the refused bar as the **probable** path. The disclosure sentence
in §8.2 is admirably blunt, but disclosure does not convert a
power-determined bar into a scientific one.

The honest structure is already in the document. §8.3's power sentence exists
to say what the test could and could not detect. Let it carry the whole load.

**Required.** Delete the re-declaration of the minimum interesting effect
from §7.3. Replace with an **underpowered seal** option: the minimum stays at
0.75 permanently; if the trigger has not fired by the pinned date, Lewis may
seal and run once at the count then held, and every claim sentence and the
power sentence carry, verbatim, that the test was run below the sample size
registered for the declared minimum interesting effect, with the measured
power at the observed n stated as a number. Branch 4's CI still compares
against 0.75. Nothing is retreated except the power, which is a fact rather
than a choice.

### F14 — MAJOR — §7.3. "Hunt-list exhaustion" is a soft disjunct on a living document.

`docs/DATA_HUNT.md` is `status: living` and was edited during the drafting
window. Its §3 Band A–D list can be shortened, and "exhausted" is undefined —
no rule says how many failed acquisition attempts, over what period, make a
target unobtainable. As registered, the fallback can be reached by editing a
markdown file.

**Required.** At seal, freeze the Band A–D list into hash-pinned
`data/hunt_list_at_seal.json`. Define exhaustion per target as one of:
obtained-and-ingested; obtained-and-yielded-zero-events; or
documented-unobtainable after ≥ 3 dated, recorded attempts spanning ≥ 90 days.
Adding targets is always permitted; **removing a target never counts toward
exhaustion**. Exhaustion is reached only when every target on the sealed list
has a recorded disposition.

### F15 — MAJOR — §3.1 clause 4. The one-pass rule has a door in it, and the hunt is what opens it.

Clause 4 permits a corpus-wide re-pass "if new dates are ingested
afterwards". The hunt is ongoing by design and ingests continuously (three
events during the drafting window alone). So the rule reads: if the first
pass lands badly, ingest one more date and re-run the whole pass. That is the
forking path the section exists to close, with a one-date toll.

**Required.** Coordinates adopted in pass 1 are **frozen for those clusters**.
Newly ingested clusters receive their own single pass at ingestion time,
under the same hierarchy, recorded in the same artifact with the ingestion
date. No corpus-wide re-pass, ever. If a genuine authority error in a frozen
coordinate is discovered, it is corrected, disclosed as a named exception in
`data/coordinate_authority.json`, and the correction and its `n` consequence
are reported in the run output whatever the verdict.

### F16 — MAJOR — §3.1. The one-pass rule blinds the *ordering* of the pass but not the *knowledge* of the executor, and does not say who executes it.

Clause 2 forbids ordering, filtering or prioritising the pass by distance to
a radius boundary. It does not stop the executor from knowing, at the moment
of choosing between two authority-tier-(a) sources for Lothal, that one puts
it at 29.9 km and the other at 30.4. The hierarchy has judgement room —
whether a publication counts as "the peer-reviewed publication reporting the
excavation" or as a national survey notice is a call, and it is a call made
per site. §3.1's own opening paragraph identifies four clusters within ~3 km
of the line. This is the classic setup for unconscious selection, and it
needs a mechanical blind, not a prohibition on intent.

Also unspecified: who executes the pass. "Lewis, assisted by an agent" and
"an agent, reviewed by Lewis" are different blinding regimes.

**Required.** (a) Name the executor and state that the executing process does
not load `data/prediction_vectors.json`. (b) Blind the pass to the boundary:
distance-to-nearest-midpoint and the r15/r30/r50 in/out flags are **not
computed, displayed, or available** for any cluster until
`data/coordinate_authority.json` is committed and hashed; §3.2's assignment
recomputation runs strictly afterwards, against the committed file. (c)
Record *both* candidate coordinates in the artifact whenever sources
disagree, so any choice is auditable after the fact.

### F17 — MAJOR — §8.1. The grid criterion and the mechanism-selection rule are ambiguous in a registered cascade.

Branch 2 requires "eAUC > 0.5 in ≥ 80% of the 324 grid cells" without saying
Tier 1 or Tier 2 — and §8.1's own grid paragraph says each cell yields
*both*. Separately, per-cell the "winning (lower-p) mechanism" may differ
from cell to cell and from the primary cell; branch 4's "winning mechanism"
is not tied to the primary cell's. And LOSO says "recompute eAUC on the
winning mechanism" without fixing whether the winner is re-selected after
each stratum is dropped (it must not be — re-selecting per fold is a
selection effect inside a robustness check).

**Required.** Pin all three: the 80% criterion is on **Tier-1** eAUC (state
it); the "winning mechanism" is **selected once, at the primary cell, by
lower p**, and that mechanism is carried unchanged into the grid criterion,
LOSO and the bootstrap CI; LOSO does not re-select.

### F18 — MAJOR — §8.1 branch 4. "CI includes the minimum" is incoherent at the upper end.

As written, if p ≥ 0.05 but the bootstrap CI lies **entirely above** 0.75, the
CI does not include 0.75 and the branch returns **Fail** — declaring failure
on an estimated effect larger than the declared minimum interesting effect.
With the shift null's conservatism under clustering and n ≈ 55, that
combination is not exotic.

**Required.** Restate branch 4 in the standard one-sided form: if the 95%
bootstrap CI's **upper** bound ≥ the declared minimum → **Inconclusive**;
if the upper bound < the declared minimum → **Fail**. This is what the branch
is trying to say, it is monotone, and it removes the pathological corner.

### F19 — MAJOR — §8.1. The bootstrap resamples events i.i.d. although the registration's own model says events arrive in localities.

The CI is decisional (branch 4). Resampling the n events independently
assumes exchangeable events; the DGP the entire power basis rests on
generates events in Dirichlet-multinomial *localities* with along-coast
jitter, and §13.11 says the real record is concentrated the same way. An
i.i.d. event bootstrap therefore understates the CI width, which biases
branch 4 toward **Fail** (narrow CI excludes 0.75) — against the authors'
interest, but wrong either way.

**Required.** Bootstrap at the **locality** level: resample occupied
segments (or single-linkage runs of adjacent occupied segments in coast
order) with replacement, carrying their event counts. Report the i.i.d.
interval alongside for comparison; branch 4 uses the locality interval.

### F20 — MAJOR — §5, §9.4. The null-engine identity is asserted as verified and is not verified by any committed code — and the naive form of the test would fail.

`grep` finds no reference to `shift_draw` anywhere outside
`test_preregistered.py`. `power_study_v3.py` imports only
`coast_order_by_stratum`, `resid_rank`, `load_world`, `load_predictors`. So
§5's "was verified against brute-force `shift_draw` for exact lag-set
identity" and §9.4's "Verified in the power study" have no artifact.

I ran the check myself on synthetic vectors. The result matters for how the
registered unit test must be written:

- Set identity **holds**: `{T(s,r)}` over the engine's 2L rows equals the
  brute-force set over all lags and both reflections, exactly.
- Elementwise identity **fails**, on both the forward and reflected branches:
  the engine's lag index runs opposite to `shift_draw`'s (engine lag `s`
  = brute-force lag `−s`). Since lags are drawn uniformly over the full
  cycle, the null distribution is identical and there is **no statistical
  defect**.
- Row 0 is lag 0 unreflected, so `obs` is correct.

A unit test written as "same draw index ⇒ same T" — the obvious reading of
"reproduce brute-force `shift_draw` exactly" — will fail on correct code.

**Required.** Commit the verification now rather than at seal, and specify it
in §9.4 as **set/multiset identity over the full (lag, reflection) family
per stratum**, explicitly not elementwise, with a one-line note that the lag
index is reversed by construction. Record the result in the tripwire list
with the other measured numbers.

### F21 — MAJOR — §12.4 and the drafting window. The registration has no rule about its own drafting period, and the drafting period is when three events arrived and one design choice was made in response to one of them.

Charge C, second half. The facts: Dholavira, HD-1 and Kalba were ingested
between the power study and this draft; §7.1's ruling cites HD-1's arrival
("+1 raw, +0 weight onto cap-saturated segment 419") as evidence for changing
the trigger's *form*.

My assessment on the validity question is that this is **clean**. `min(c_j,3)`
is a function of the count vector alone; segment occupancy is
predictor-blind; DATA_HUNT demonstrably ranks no target by a predictor value;
and the null conditions on the observed weight vector, so steered acquisition
cannot inflate type I error. Trigger *form* selection changes how many events
are required, not which events exist, and I can construct no channel by which
it correlates with anything outcome-relevant.

But two second-order consequences need registering, and one procedural gap
needs closing:

1. **The hunt is now explicitly steered** toward segments with cap headroom.
   The observed eAUC is therefore computed on a sample whose spatial
   composition was shaped by a statistical criterion. Predictor-blind, but it
   changes the estimand from "the record" to "the record as steered", and it
   is the direct cause of F3's texture drift.
2. **The document's factual base moved under it** (F4) — the concrete cost of
   an unregulated drafting window.

**Required.** (a) Register an acquisition-steering disclosure in §13: the
hunt was steered by cap headroom from 2026-08-11, the steering criterion is
stated, and `docs/DATA_HUNT.md`'s target dispositions are committed so a
reader can see it. (b) Register a drafting-window rule: from the opening of
the referee round to the seal, **every design number in the registration is
derived from a single hash-pinned corpus snapshot** committed alongside the
document; ingestion continues freely and is tracked only in DATA_HUNT and the
event ledger; any design change made in response to an observed ingestion is
logged with the date, the observation, and the change (as §7.1 already does —
make it the rule rather than the instance).

### F22 — MAJOR — §12.4. Disclosure is not enough. One registration should yield, and it should be v2's re-arm.

Charge G. The draft's position is that a later v2 run must be disclosed as
non-independent. That controls nothing: two registered confirmatory tests,
each at α = 0.05, on an overlapping evidence base, is an uncontrolled family,
and "we told you" is not error control.

The three coherent resolutions: split α across the two (forbidden — it amends
v2); void v3 while v2 is armed (coherent, and the drafter rightly says so,
but it wastes an instrument for a contingency that is now near-impossible);
or **let v2's re-arm lapse at v3 seal**.

The third is correct and is cheaper than the draft assumes. v2 re-arms at 65
site-hosting segments; the current v2 count is 25 (F4), and DATA_HUNT's own
ceiling estimate is 42–52 *events*, which corresponds to far fewer than 65
segments. The re-arm is, on the project's own published estimates, essentially
unreachable. Retiring it costs almost nothing and buys a clean single-test
family.

Crucially this does **not** touch v2. Declining to exercise a future option is
not amending, superseding or reinterpreting a sealed rule; v2's threshold,
its rules, its verdict and its report of record all stand exactly as sealed
at `669fef0`. It is a new decision, recorded in v3, about a record v3 will
have spent.

**Required.** §12.4 states that at v3 seal Lewis records that v2's once-only
re-arm **lapses**, because v3 spends the record it would have used; v2's
sealed text is untouched and its verdict of record stands. If Lewis declines,
the refusal and its reasoning must be recorded, and every v3 report must
carry the standing multiplicity disclosure in its abstract, not merely in the
event that v2 later fires.

### F23 — MAJOR — §6. The v2-continuity argument is asserted where it could be measured for free.

§6 claims eAUC 0.75 is "the *stricter* bar" than v2's AUC 0.65, on "the
natural reading of that spirit", while conceding the units differ. For a
document whose central defence against bar-lowering is this comparison,
"comparison of spirit" is not enough — and the measurement is nearly free and
fully blind.

The power study already generates the count vector `c` on every synthetic
trial. Segment-level AUC (occupied vs unoccupied, v2's quantity) is one line
beside the existing `event_auc_mean`. That yields an empirical mapping
between v2's ruler and v3's at matched texture, and turns the strictness
claim into a number.

My expectation is that it will **vindicate** the claim — with 21–24 occupied
segments out of 499, the two quantities are close cousins, and 0.75 > 0.65.
Which is all the more reason to measure it: the authors are asserting
something they can probably prove.

**Required.** Add segment-level AUC to the power study's per-cell output,
report the mapping, and replace §6's first bullet with the measured
comparison. If the mapping shows 0.75 is *not* stricter, that is a finding
the registration must state before sealing.

### F24 — MAJOR — §7.2, §8.3. Under harsh texture the registration has no row at or above its declared minimum, so the harsh blank will almost always fire the fallback clause.

The harsh grid's largest realized effect is eAUC 0.7613 (.758 at n = 50, .850
at n = 65). Interpolating in n, it crosses 0.80 at n ≈ 60. At the trigger
(n ≈ 55) no harsh row reaches 80%, so §8.3's fallback phrase fires. And at
the declared minimum itself, harsh power is ≈ 0.71 (F2). Meanwhile the 0.75
study's harsh cells realize only eAUC 0.70 at k*, so they do not fill the
gap either.

This is not a defect in the reporting rule — the fallback clause is exactly
right and the honesty is real. It is a gap in the power basis: the
registration declares a minimum interesting effect it has never measured
harsh-texture power for.

**Required.** Measure harsh-texture Tier-2 capped3 power at realized eAUC
≈ 0.75 (re-tune k under harsh, as the 0.75 study did under matched) at
n ∈ {50, 55, 60, 65}. Synthetic, blind, minutes. Then §8.3's harsh blank is
filled from a measurement, and §7.2 can state the harsh figure at the
declared minimum as a number rather than an interpolation across rows.

---

## MINOR

### F25 — MINOR — §5. "The achievable minimum p is `1/1001`" is wrong for the min-p combination.

`minp_from_engine` assigns each null draw a per-mechanism p by its rank among
the null draws, so exactly one draw per mechanism attains `1/1001`; the
per-draw minimum then attains `1/1001` for one or two draws, and the final
`p = (1 + #{p_min_perm ≤ p_min_obs})/(1+B)` cannot fall below `2/1001` and
will usually floor at `3/1001`. Harmless at α = 0.05; wrong as written.
**Required**: state the actual floor, or delete the sentence.

### F26 — MINOR — §7.2, §8.3. Row labels are rounded, and realized eAUC drifts with n within a row.

The row the draft labels "matched 0.82" realizes 0.8281 at n = 25 and 0.8193
at n = 80; "harsh 0.76" runs 0.7613→0.7590. §8.3 says to report "the smallest
tabulated eAUC" but a row has five different realized values.
**Required**: pin the convention — report the row's realized eAUC **at the n
used for the interpolation**, or the minimum across the row (conservative).
State which; either is defensible, silence is not.

### F27 — MINOR — §14 vs §4. "The five artifact hashes of §4" — the table has eight rows.

Two rows carry no hash at all ("as committed at `669fef0`") and five carry
16-hex prefixes rather than full digests.
**Required**: enumerate exactly which artifacts `--verify` checks, and give
all of them full 64-hex SHA-256 values at seal.

### F28 — MINOR — §3.1 clause 1. "Earlier-published wins" is mechanical but substantively backwards.

Between two equal-rank sources, the later publication usually has the better
coordinate (GPS vs. map estimate). The rule's only virtue is that it cannot
be gamed by waiting.
**Required**: tiebreak on **stated coordinate precision** first (explicit GPS
/ more decimal places), then later publication; record both candidates in the
artifact either way (see F16c), so the choice is auditable whichever rule
survives.

### F29 — MINOR — §2. The v2/v3 segment-count comparison quotes two stale numbers.

"v2's r30 mask lights 23 segments; the v3 rule occupies 21" → recomputed
today: **25** and **23**. The sentence's purpose — warning that the two
numbers must never be quoted for each other — is right and important.
**Required**: regenerate both from `data/event_ledger.json` (F4) and state
the date and corpus hash of the snapshot.

### F30 — MINOR — §14. The command list omits `power_study_v3_075.py` and the artifacts F3/F4 introduce.

**Required**: list every command needed to reproduce every artifact the
registration depends on, in dependency order.

### F31 — MINOR — `docs/DATA_HUNT.md`. Inconsistent with itself and with the ruled trigger.

Its header table says "seal condition ≥ 50 unspent events @ r30" and "trigger
form pending Lewis's ruling", though §7.1 records the ruling; its live counts
(37/22/33) disagree with both the draft and the artifact (F4); its
per-segment ledger sums to a third figure.
**Required**: add "DATA_HUNT reconciled against `data/event_ledger.json` and
against the ruled trigger" to §14's seal prerequisites.

### F32 — MINOR — `power_study_v3.py:239`. The harsh grid is thinner than the matched grid in ways the draft does not flag.

Harsh omits `geo k=2` and `resid k∈{2,8}`, and stops at n = 65. So the
specificity claim "0.023–0.062 … both textures" rests on four harsh geo cells
versus fifteen matched. The claim is true as stated; the asymmetry should be
visible to a reader.
**Required**: state the cell counts behind each tripwire range in §9.

---

## NOTE — sound as drafted, no action

- **N1 — §3.2's recomputation rule.** Right, cheap, and correct in principle
  even though its motivating example is false (F5). Keep it.
- **N2 — capped3 as the frozen transform.** Verified against the artifact:
  near-best under both textures, and the harsh-texture margin over binary
  (5–6 points) is real. The choice is motivated by robustness and measured
  before any real data, not by having seen anything.
- **N3 — Gazetteer exclusion (§3).** Correct and correctly reasoned. The
  fallback ran on it, its relationship to the predictors is known
  (+0.254), and no amount of labelling would make it admissible.
- **N4 — Draw sharing and degenerate strata (§5).** Draws shared across
  mechanisms within a tier, independent across tiers; verified in
  `ShiftEngine.obs_and_null` (one `rng.integers(2L, size=b)` per stratum per
  call, two calls). Correct — the min-p combination sees the mechanism
  correlation it will see in the data.
- **N5 — Cascade exhaustiveness and Fail reachability (§8.1).** Branches 1–4
  are mutually exclusive and exhaustive given first-match-wins. Fail is
  genuinely reachable: at n ≈ 55 the bootstrap half-width on eAUC is ≈ 0.07,
  so any observed eAUC below ≈ 0.68 with p ≥ 0.05 lands on Fail. This is not
  a test that can only return Pass or Inconclusive. (Branch 4's upper-end
  pathology is F18; that is a boundary fix, not a reachability problem.)

---

## What I could not fault

The two-tier structure with residualization against a geometric twin, and the
specificity row that measures what Tier 2 does when sites are geometry-driven,
remain the strongest thing in this project. I verified the numbers: Tier-2
geometry-only fire rate 0.023–0.062 across all transforms and both textures,
against Tier-1's 0.241–0.923 on the identical trials. That contrast is the
whole argument for the design, and it holds at event level exactly as it held
at segment level.

The residual leakage figures check out: betweenness 0.0681, access 0.0326,
grid-wide max 0.1109 over 216 values, zero cells above the 0.15 threshold.
The free-shuffle demonstration at 0.305 is in the artifact and correctly
described as the wrong null.

And the draft's willingness to write §7.2 — a section whose entire content is
"the number we wanted to quote is an interpolation and here is the honest one"
— then to commission the measurement and let it come back at 0.755 rather
than 0.80, is the behaviour this process exists to produce. Most of the
findings above are about a document that moved faster than its artifacts, not
about a test designed to find what its authors want.

---

## Round-2 gate

The seal-prerequisite list of §14 must additionally include, before the
status line flips:

1. F1, F2, F3 implemented (or overruled in writing with reasons).
2. `data/event_ledger.json` committed; every count in v3, DATA_HUNT and
   POWER_STUDY_v3 regenerated from it (F4).
3. F8's k-orthogonality check run, and the texture parameters re-tuned under
   k = 0 if it fails.
4. F24's harsh-texture 0.75 cells measured.
5. F20's engine-identity test committed and passing, written as set identity.
6. This referee round closed: each finding marked implemented or overruled,
   pinned to a commit, in the workorder manifest.
