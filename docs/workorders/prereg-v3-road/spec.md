---
status: watching
type: research
created: 2026-08-11
summary: Draft, referee, and stage PREREGISTRATION_v3 (event-level test, eAUC 0.75) to ready-to-seal; refresh the data hunt into an event-valued acquisition map
verifier: referee sign-off entry in manifest + PREREGISTRATION_v3.md complete per checklist + DATA_HUNT.md refreshed in event units; blindness audit clean (no statistic touched real site-vs-predictor data)
---

# prereg-v3-road — the road to the sealed v3 registration

## Intent — what & why

v2 postponed unspent at 20 site-hosting segments (threshold 65). The v3
power study (d49b298, docs/POWER_STUDY_v3.md) established that an
event-level statistic (capped3 weights, v2 null, min-p over
{betweenness, access}) reaches 80% Tier-2 power at **≥ 50 unspent
radiocarbon events @ r30** for a minimum interesting effect of
**event-AUC 0.75** — a bar chosen blind and anchored externally (v2
continuity, AUC benchmark conventions), explicitly NOT bar-set-at-power
(0.80 was rejected for exactly that reason).

This workorder takes the design from power study to **ready-to-seal**:
a complete draft registration, an independent adversarial referee audit
with all findings closed, and a refreshed acquisition map so Lewis can
weight his literature-hunting effort by event value.

**Delegation model (the point of this workorder): Opus agents do the
drafting and refereeing; Fable supervises** — writes briefs, reviews
every output against the frozen sources, arbitrates referee findings,
and is the only party that commits. This budgets Fable tokens.

## Done-condition

All three, checkable in-repo:

1. `docs/PREREGISTRATION_v3.md` exists, complete per the checklist in
   Approach, and consistent with docs/POWER_STUDY_v3.md and the journal
   constraints (2026-08-09 entry).
2. An independent referee audit (fresh-context Opus agent) has run
   against the draft; every finding is either implemented or explicitly
   overruled with reasons; the referee's final sign-off is recorded in
   this workorder's manifest and pinned to a commit hash.
3. `docs/DATA_HUNT.md` is refreshed: event-unit framing (50-event seal
   condition), ledger of what has been found/ingested, remaining
   targets ranked by expected new-event yield per unit of Lewis effort.

Then status → **watching**; observable: unspent r30 event count
(currently 35; check via `sites_pipeline.py` counting path — counting
is free under Amendment 1). At ≥ 50, a successor workorder
(`prereg-v3-seal-and-run`) handles corpus hash-pinning, seal, and the
one-shot run. Sealing is OUT of this workorder's scope.

## Verifier

- **Registration completeness**: checklist in Approach, checked line by
  line by Fable against POWER_STUDY_v3.md, the journal entry, and
  PREREGISTRATION_p3k14c.md (v2, the template).
- **Referee independence**: referee agent receives the draft + frozen
  sources only — no access to Fable's or the drafter's reasoning, and
  its brief includes the journal's charge: *"is each design choice
  motivated by power, or by having seen something?"* with mandatory
  interrogation of (a) the texture-matching disclosure, (b) the eAUC
  0.75 declaration.
- **Blindness audit**: no code path executed under this workorder
  evaluates any statistic on real site-vs-predictor data. Mechanical
  check: agents' Bash usage reviewed by Fable; only counting and
  synthetic-world computation permitted.
- **DATA_HUNT refresh**: every target carries an expected-new-events
  estimate and an effort class; the found/ingested ledger reconciles
  with git history and data/sites.json.

## Scope bounds — non-goals

- NO sealing, NO running of any confirmatory test (successor workorder).
- NO ingestion of new dates (that is Lewis's hunt + separate ingestion
  sessions under Amendment 1 discipline).
- NO touching v2 artifacts: PREREGISTRATION_p3k14c.md, the 65-segment
  threshold, the re-arm rule, frozen vectors, calibration report.
- NO use of the gazetteer in any v3 evidence-base capacity (spent).
- NO statistic on real site-vs-predictor data, anywhere, by anyone.
- NO fable subagents; delegated work runs on Opus. Fable acts solo as
  supervisor/verifier only.

## The invisible — rejected alternatives, failures avoided

- **Seal-now-at-0.80 rejected**: transparently bar-set-at-power; the
  referee should refuse it and the power study says so verbatim.
- **Gazetteer union rejected**: reaches n=55 today but the v2 fallback
  RAN on it (t2 grid-median rbc +0.254 known) — spent data in a
  confirmatory base is cherry-picking.
- **Failure being avoided**: design choices contaminated by having seen
  something. Everything the drafter needs is in frozen, disclosed
  artifacts; the referee exists to catch anything that smells of
  peeking.
- **Why delegate at all**: v2's registration cycle consumed heavy Fable
  tokens on drafting mechanics that Opus handles well under a sharp
  brief; the judgment-dense parts (briefs, verification, arbitration)
  stay with Fable.

## Approach — registration checklist (the drafter's contract)

PREREGISTRATION_v3.md must pin, at minimum:

1. Hypothesis (unchanged from v2 in substance), claim tiers, and
   verbatim claim sentences per branch, incl. mandatory power sentence.
2. Statistic: T = Σ w(c_j)·rank(z_j), **capped3** weights; min-p over
   {betweenness, access}; Tier 2 on frozen resid_rank vectors.
3. Null: v2 within-stratum circular shift + reflection on w(c), draws
   shared across predictors; B and α pinned.
4. Effect ruler: event-AUC; **minimum interesting effect 0.75**, with
   its external anchoring argued in the text.
5. Seal condition: ≥ 50 unspent radiocarbon events @ r30; both power
   rows (matched AND harsh texture) disclosed; declared fallback if the
   record stalls (seal with claim scope restricted to eAUC ≥ 0.80,
   stated as a deliberate retreat).
6. Evidence base definition: unspent radiocarbon record only; gazetteer
   excluded as spent, with reasons; Amendment 1 ingestion rules
   incorporated by reference; corpus hash-pin procedure at seal.
7. Tripwires and specificity gates carried from v2 (geometry DGP at α),
   sensitivity axes (radius r15/r30/r50, ΔR endpoints, date-window
   shifts), event-assignment rule (nearest segment, r30 primary).
8. Texture-matching disclosure: matched DGP calibrated to real
   site-location texture; why this is predictor-blind; harsh row as the
   bound on texture misestimation.
9. One-shot discipline: test runs once at seal+trigger; all subsequent
   analysis exploratory permanently; relationship to v2's re-arm rule
   stated (v2 untouched).
10. Reproduction: seeds, hashes (sha256_prediction_vectors), commands.
