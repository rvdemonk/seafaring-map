# prereg-v3-road — manifest

Running log, newest first. Status lives in spec.md only.

## 2026-08-13 (ratification) — Lewis ratified the seal-ready package; H10 residuals CLOSED; status → watching

- Lewis explicitly ratified, in conversation: (1) fire at the 55/50
  trigger rather than hunt to n=65 — redesign-from-scratch remains the
  fallback if new records ever surface (the "third path"); grey
  channels already swept exhaustively; (2) T2-2's unconditional
  inconclusive routing (the alternative — reading a half-deaf
  instrument's silence as absence — refused); (3) the Khirsara price
  (H8) with full understanding; (4) both Appendix B refusals — "I
  chose the outcome" over marginal power; (5) the mechanism-claim
  discipline: a Tier-2 positive claims physics *via the Tier-1-selected
  measure*, never an adjudication between betweenness and access.
- **H10's two disciplinary residuals closed on Lewis's instruction**:
  `hooks/pre-commit` (installed via `git config core.hooksPath hooks` —
  a fresh clone must re-run this) enforces clause 5 (staged sites.json
  requires a regenerated ledger, `sha256_sites` hash-matched), the
  clause-6 interim guard (staged coordinate_authority.json requires a
  re-run equivalence artifact, identical-at-every-radius), and the
  trigger-crossing jump guard (no single commit may carry the r30 board
  from below 55/50 to events ≥ 65). One-source-per-commit registered as
  §3.3 clause 7. All three hook block-paths tested live.
- **Status flipped to watching per the spec's own done-condition.**
  Observables for every sweep: `data/event_ledger.json` → `radii.r30`
  (`events`, `weight_capped3`); trigger = events ≥ 55 AND weight ≥ 50;
  board today **38 / 34** (gap: 17 events, 16 weight). Hunt targets:
  `data/hunt_list_at_seal.json` (22 frozen); live trails in
  DATA_HUNT.md (Glob/Bibby *Kuml* + *Looking for Dilmun*, early
  *Radiocarbon* 1959–62, Shaffer/Ehrich for Balakot, Shinde 1992 for
  Padri, Failaka via Persée TMO). On trigger: successor workorder
  `prereg-v3-seal-and-run` (prereqs 3(a–f), 4, 6, 8, 9, 10, 11, 12 of
  §14; the status-flip commit is the seal).

## 2026-08-13 (end of day) — SEAL-READY. Round 3 closed, all fixes applied (b6ea1c3)

- Referee round 3: **SEAL-READY WITH MINOR FIXES** — 0 BLOCKER / 2
  MAJOR / 7 MINOR / 4 NOTE, all supervisor-applicable. Blindness, null
  validity, statistic exactness, gate soundness, freeze integrity: all
  unchallenged. Its praise section singles out the G3 correction block
  as "the model of what this process is for."
- Supervisor applied all nine fixes directly (no drafter round):
  - H1: `coord_pass_equivalence.py` → identical ledger under ingested
    vs adopted coordinates at every radius (artifact 47fe646b); §3.3
    clause 6 + prereq 3(f) wire adopted coords into the freeze chain.
  - H2: §11.3 restated like-for-like (.603 vs .611 inside noise; arm
    assignment rests on n=55/60 + verdict field; n=65 reversal
    disclosed). H3–H9 text fixes. Appendix A.3 records everything.
- **The registration (2511 lines, DRAFT) is now seal-ready.** Remaining
  before status flips (§14): prereq 3(a–f) small measurements + ledger
  amendment at freeze, 4 (seal-time texture check), 6 (assignments
  artifact), 8 (test_preregistered_v3.py), 9 (DATA_HUNT reconcile), 10
  (THE FREEZE — n_raw ≥ 55 AND weight ≥ 50), 11 (v2 lapse record), 12
  (Lewis's final read; the flip commit is the seal).
- **The drafting arc of this workorder is complete.** The gate to the
  run is now the hunt: 38/34 today → 55/50 to trigger. DATA_HUNT frozen
  targets: 22.

## 2026-08-13 (latest) — REVISION 3 COMMITTED (9fd2759); referee round 3 (final pre-seal audit) launched

- drafter-round3 delivered: 1641→2398 lines + 44-line dated correction
  block appended to TIER2_RESCUE.md §1.1 (original text left standing).
  Supervisor spot-verification: pooled baseline arithmetic exact
  (.6347 ± .0046 over 11k), all pinned hashes match disk
  (coordinate_authority 3d311c38, ledger 82635415, sites b4e40581,
  freeze_hunt_list f2c6458b), G11 resolved via option (b) with the
  F1-conflict named (residual-ruler bar refused), round-2 disposition
  table present (32 rows).
- **referee-round3 launched** (fresh Opus): minimal-set verification,
  adversarial audit of the two new design decisions (freeze-at-trigger;
  T2-4 CI_tier1 gating), fabricated-provenance hunt on the rev-3 diff,
  regression check on round-1 dispositions. H-series findings →
  docs/REFEREE_v3_round3.md. Verdict options include SEAL-READY WITH
  MINOR FIXES (supervisor-applicable).

## 2026-08-13 (late) — REMEDIES VERIFIED & COMMITTED; blind pass discharged, n UNCHANGED; drafter round 3 launched

- g-remedies + coord-pass both delivered and verified:
  - **G6: all six size cells IN BAND** (.046–.059, seed 20260910,
    4000 trials) — no seal blocker.
  - G7 anchor computed-from-ledger (values unchanged); G8 cured by
    ledger regeneration (corpus hash current); G10 hunt list frozen
    (22 targets); G21 K added (r30 K=16), ledger diff purely additive.
  - **Blind coordinate pass discharged (G1c)**: 144 clusters, blind
    held, 9/10 deltas decimal-precision only, Rojdi (inland) the sole
    real move. Post-pass recomputation: **38 / 34 @ r30 — n unchanged,
    count accepted where it landed.** coordinate_authority.json
    committed (3d311c38…).
- docs/ARTICULATIONS.md born (Lewis request): living framings/phrases
  doc, seeded with the two-selectors articulation.
- **drafter-round3 launched**: full G-series text remedies; G1a
  no-discretion rule; G2 freeze-at-trigger; G3 delete-and-re-derive +
  dated correction block appended to TIER2_RESCUE.md §1.1; Appendix A
  round-2 column. Then referee round 3.

## 2026-08-13 (night) — ROUND-2 VERDICT: REVISE AND RESUBMIT; Lewis approves Path 1; remedies launched

- Referee round 2 (docs/REFEREE_v3_round2.md, committed): 3 BLOCKER /
  10 MAJOR / 13 MINOR / 6 NOTE. **Blindness defence HOLDS** (scripts
  audited, seeds disjoint, baseline corrected against the package's own
  interest). 22/32 round-1 dispositions verified to the digit. Verdict:
  instrument sound, registration not yet tight.
- Blockers: G1 (registration publishes the boundary-trio distances the
  §3.1 blind is supposed to withhold), G2 (n not pinned to a moment
  while n selects reachable verdicts — freeze at first trigger-
  satisfying ledger run), G3 (rescue report §1.1 quoted three fresh-
  seed reruns never persisted; supervisor confirmed against artifacts —
  0.6395 is actually a log1p/K=2 cell, 0.6450 nowhere; error runs
  AGAINST the package: true pooled baseline ≈.635 → R1 gain larger).
- **Lewis rules: Path 1** (fix and drive to seal). Launched in
  parallel: `g-remedies` (Opus: G6 tier-1 size cells seed 20260910,
  G7 anchor-from-ledger, G10 hunt-list freeze, G21 n_localities);
  `coord-pass` (Opus, BLIND: no docs/, no vectors, no distances — G1c
  discharge of §3.1 pre-seal → data/coordinate_authority.json).
- Then: drafter round 3 (full G-series + G1a no-discretion rule +
  TIER2_RESCUE.md dated correction note), then referee round 3 on the
  minimal-set checklist.

## 2026-08-13 (later) — REVISION 2 VERIFIED & COMMITTED (dfa7c5f); referee round 2 launched

- drafter-round2 delivered: 790→1641 lines. Supervisor verification:
  R1 grid (.656/.693/.740/.772/.809/.826), sizes (.0555/.0517/.0527),
  geo specificity (.0415/.0537), refusal numbers, F23 0.7311 — all
  exact against artifacts. Appendix A = full F1–F32 + N1–N5 disposition
  table (F17 conflict named: ruled argmax gate beats referee's
  lower-p; F31 DATA_HUNT deferred to seal prerequisite 9). Appendix B =
  refusal record with killing numbers.
- §8.2 asymmetric cascade is mechanically executable: T2-1..T2-4
  ordered first-match; INCONCLUSIVE unconditional below n=65 (even if
  CI excludes 0.75 — conservatism deliberate); straddle rule pinned
  Fail→Inconclusive only; n threshold = observed raw n at r30, fixed.
- **referee-round2 (fresh Opus) launched**: disposition audit, package
  provenance attack, run-day executability simulation, new-surface
  audit, G-series findings → docs/REFEREE_v3_round2.md + verdict.

## 2026-08-13 — Lewis ACCEPTS THE PACKAGE; drafter-round2 launched

- **Ruling**: R1 adopted (per-stratum standardisation γ=1 + Tier-1-gated
  mechanism selection, shared draws, §5 amendment) + asymmetric Tier-2
  branches (positive confirmatory; non-rejection below measured n=65
  crossing → INCONCLUSIVE; Fail = CI excludes minimum) + refusals
  recorded (γ=0.75, λ<1). Supersedes old fork options (a)/(b)/(c).
- **`drafter-round2` (Opus) launched**: full revision 2 of
  PREREGISTRATION_v3.md — all 32 round-1 findings + rulings F2/F13/F22
  + texture family (quantile convention registered, original retired,
  mean-matched bracket) + the package, with an in-document round-1
  disposition table. Supervisor verifies, then REFEREE ROUND 2 audits
  the revision (referee cannot audit a nonexistent revision — drafter
  first, per supervisor sequencing).

## 2026-08-11 (night) — RESCUE STUDY VERIFIED (07c8448): no full rescue, but the fork's answer changes

- `tier2-rescue` delivered docs/TIER2_RESCUE.md + 5 artifacts + 5
  scripts. Supervisor verification: all headline numbers recomputed
  from artifacts (match); scripts audited — prediction_vectors only,
  zero sites.json contact; fresh disjoint seeds. PASS.
- **No design reaches 0.80 at n≤52.** Decisive: a DIAGNOSTIC ORACLE
  handed the true mechanism reads only .774 at n=50 — the shortfall is
  residualized-signal, not aggregation. Baseline corrected: true R0
  power at n=50 is .644 (the .611 was a low 1000-trial draw).
- **What survives (R1, gate-clean, +5 pts)**: per-stratum
  standardisation (exact, size .056/.052) + Tier-1-gated mechanism
  selection (shared draws; needs a one-line §5 amendment). .693 at
  n=50; 80% crossing pulled 74→65. Refused on principle: γ=0.75 (tuned
  on a flat optimum), λ<1 partial residualization (spends the §9.3/§9.2
  specificity tripwire — power and leakage are the same quantity).
- **Recommendation supersedes option (b)**: keep Tier 2 CONFIRMATORY
  with asymmetric branches — positive branch stands (specificity
  .042–.054, a fire is strong evidence regardless of power); negative
  branch below the measured crossing routes to INCONCLUSIVE, Fail
  reserved for CI-excludes-minimum (extends §8.1 branch-4 logic to
  Tier 2). Purely-descriptive (b) would overcorrect by discarding the
  well-specified positive branch.
- **Awaiting Lewis's ruling on the package**: R1 adoption + branch
  restructure + draw-sharing amendment → then referee round 2 gets all
  of it alongside the 32 findings + 3 rulings + texture family.

## 2026-08-11 (evening) — Lewis RULES (b)-unless-rescue; tier2-rescue agent launched

- **Ruling**: Lewis concurs with re-scoping the confirmatory claim to
  Tier 1 (option b) — *unless* a lateral design change rescues Tier-2
  power at achievable n. He wants Tier 2 milked as far as honesty
  allows before conceding it to descriptive.
- **`tier2-rescue` (Opus) launched**: statistical-design research on
  synthetic DGPs only. Directions: clumping-adaptive statistics,
  null-side variance reduction (incl. matched-pair segment contrasts),
  multi-radius information recovery, Bayes-factor/gatekeeping reframes.
  Bar: ≥0.80 power at n≤52, eAUC 0.75, honest texture, with a measured
  null-DGP size check. Deliverable docs/TIER2_RESCUE.md + JSON
  artifacts. Supervisor verifies before anything is adopted.
- If the rescue fails → (b) proceeds to referee round 2 as a scope
  amendment. If it succeeds → the rescued design goes to round 2
  instead (referee attacks both the method and its provenance).
- Copenhagen I–III closed earlier today (12235af): zero Gulf content,
  hunt redirected to Glob/Bibby literature + early *Radiocarbon* issues.

## 2026-08-11 (later) — COMPASS AT SESSION COMPACTION: texture refuted, journal no-go clause pending n=70/80

**State**: 38 events / 34 weight @ r30 (event_ledger.json is the sole
count authority). Draft at b5fc3e6+68ae08f; referee round 1 = 3 BLOCKER
/ 21 MAJOR (docs/REFEREE_v3_round1.md); Lewis accepted F2 (conjunctive
trigger raw≥55 AND weight≥50), F13 (underpowered-seal replaces 0.80
fallback), F22 (v2 re-arm lapses at v3 seal). Measurement remedies
committed (7501e76, d32e507): engine test PASS; eAUC 0.75 ↔ segment-AUC
0.731 > v2's 0.65 (strictness measured); F8 ADJUDICATED AGAINST the
original texture — real record at 8.4th/91.4th pctile of the registered
DGP (inadmissible); honest texture (0.4, 0.55): tier2 power at 0.75 =
.611/.692/.745/.750 at n=50–65, tier1 fine (.918 @ 55). No transform
rescues.

**RESOLVED: journal no-go clause does NOT fire.** Tier-2 capped3
reaches .834 at n=80 under the honest texture (crossing ~n=74); the
pessimistic bracket tops at .799 at n=80 (80% within MC error,
disclosed). v3 PROCEEDS per the BINDING PLAN — but n=80 exceeds the
realistic record ceiling (~45–52), so next session's real decision is
HOW v3 proceeds: (a) underpowered-seal at the record's actual n with
power stated (.61 at n=50 / .69 at n=55, honest texture), vs (b)
re-scope the registered confirmatory claim to Tier 1 (powered .92 at
n=55; Tier 2 descriptive), vs (c) hold for record growth toward the
honest 80% crossing at n≈74. Supervisor lean: (b), with (a)'s power
sentence carried regardless; put to referee round 2 as a scope
amendment, then Lewis.

**RESOLVED: Copenhagen I–III = ZERO Gulf content (agent report verified
by independent grep sweep — only false-positive "Indiana" hits in an
obituary).** I (1953) = Allerød pollen paper; II (1956) = Swiss/Danish
Neolithic; III (1960) = Suess-correction note + Alaska/Greenland/etc.
batch. The "early volumes carry the Gulf dates" hypothesis is REFUTED;
Copenhagen I–X now fully swept. Qala'at/Barbar/Failaka/Umm an-Nar dates
are NOT in the numbered K-series so far — remaining candidates only
VIII/XI (unobtained), but redirect recommended: Glob/Bibby expedition
literature (*Kuml*, Jutland Arch. Soc., *Looking for Dilmun*) or early
*Radiocarbon* issues 1959–62 directly. candidates_copenhagen_early.json
staged (0 candidates); PDFs archived + SHA256'd; DATA_HUNT C4 updated.
Board unchanged: 38 events / 34 weight @ r30.

**THE FORK (next session's first decision, after the n=70/80 numbers):**
- If tier2 crosses 0.80 by n≤80: v3 proceeds per journal; trigger n
  becomes a long hunt; underpowered-seal is the expected path.
- If not: journal no-go fires for the tier-2 claim. Options: (a)
  re-scope v3's confirmatory claim to TIER 1 (powered .92 at n=55; tier
  2 reported descriptively — the honest instrument for this record),
  (b) halt v3 per journal, fall back Paths A+C (data hunt + Ubaid).
  Supervisor lean: (a), put to referee round 2 as a scope amendment,
  then Lewis. All still blind; nothing here is about the real record.

**Round-2 queue for the drafter/referee once fork resolved**: all 32
findings + 3 rulings + texture family (§7.2/§8.3 bracket) + F8
resolution (quantile convention registered; original texture retired).

**Hunt (Lewis)**: Copenhagen I–III in processing; remaining: Shaffer/
Ehrich ch. (Balakot, last free route), Shinde 1992 SAS 8 (Padri),
Kotada Bhadli + Nageshwar Scholar checks, Failaka via Persée TMO.
Indus Age hardback A$550 decision deferred. Fresh-drops workflow:
~/Downloads/seafarers-fresh-research/ → archive after processing.

## 2026-08-11 — Lewis ACCEPTS F2, F13, F22; Copenhagen lists acquired; Indus Age digitally unobtainable

- **Rulings (Lewis, accepting supervisor recommendation):**
  - F2: trigger becomes CONJUNCTIVE — n_raw ≥ 55 AND Σmin(c,3) ≥ 50 @ r30.
  - F13: §7.3's 0.80 re-declaration deleted; replaced by underpowered-seal
    (minimum stays 0.75 permanently; a stalled record may seal and run
    once with measured power stated as fact in every claim sentence).
  - F22: at v3 seal, v2's once-only re-arm lapses (v2 sealed text
    untouched; new decision recorded in v3).
  - Drafter to implement in the round-2 revision with the rest.
- Copenhagen K-lists IV–VII, IX, X acquired (I–III, VIII, XI
  unobtainable); Sonnet extraction running (Qala'at/Failaka/Umm an-Nar
  quarry).
- *Indus Age: The Beginnings*: no digital copy exists anywhere Lewis
  can find; hardback ~A$550 on Amazon India. Search declared exhausted
  pending the Shaffer/Ehrich fallback (below). Balakot/Allahdino now
  hang on: Shaffer's South Asia chronology chapter in Ehrich (ed.),
  *Chronologies in Old World Archaeology*, 3rd ed. 1992 (digitised,
  carries South Asian 14C tables) — LAST free route.
- remedy-measurements resumed post-limit; all six artifact files on
  disk; final report + supervisor verification pending.

## 2026-08-11 — TRIGGER RULED (Lewis): effective weight Σmin(c,3) ≥ 50; referee summoned

- Lewis adopted the effective-weight trigger per supervisor
  recommendation (power measurement + HD-1 live gaming demo + zero
  blindness cost). §7.1 updated from PROPOSAL to RULED with the
  evidence trail. Board: 37 raw / 33 weight; gap 17 weight-units.
- Fresh-research workflow: Lewis drops acquisitions in
  ~/Downloads/seafarers-fresh-research/; supervisor archives to
  data/datelists/archive-processed/ after ingest/discard.
- Extraction model policy: bulk PDF checks now run on SONNET (Lewis's
  call, token budget); Opus reserved for drafting/refereeing/judgment.
- Hunt corrections relayed: Possehl 2002 ≠ Possehl 1994 compilation
  (Indus Age 1999 appendices are the fallback); Harwell = AERE HAR
  lists, "Harwell radiocarbon measurements", Walker & Otlet,
  Radiocarbon/Cambridge Core; Qala'at "vols" were a Potts book review —
  discarded.
- **Referee launched** (fresh-context Opus): adversarial audit of
  PREREGISTRATION_v3.md per journal constraint 3.

## 2026-08-11 — Task 2 draft VERIFIED & committed (b5fc3e6); Task 2b measurement launched

- Opus drafter delivered docs/PREREGISTRATION_v3.md (790 lines). Fable
  verification: every quoted number recomputed against
  power_study_v3.json / calibration_report.json / artifact hashes —
  exact across the board. Checklist items 1–10 all satisfied.
- **Drafter caught a real defect in the power study's prose**: "powered
  at n≈50–55 for eAUC 0.75" was interpolation — the grid has no 0.75
  cell. Independent recheck: matched t2 power at 0.75/n=50 ≈ 0.76, 80%
  crossing ≈ n=57. Draft §7.2 refuses to seal on the interpolation.
- Task 2b launched (Opus `power-075`): measure eAUC≈0.75 cells at
  n ∈ {50,55,60,65}, both textures, seed 20260812 → power_study_v3_075.json.
- **Decisions pending (Lewis, then referee)**:
  1. Trigger form — raw events ≥50 (approved wording) vs drafter's
     effective weight Σmin(c,3) ≥ 50 (≈54–55 raw; ungameable by
     saturated segments; longer hunt).
  2. Restricted-scope fallback pinned at 2027-06-30 (§7.3).
  3. B=1000 vs v2's 10,000 (referee item).
- Sengupta ingestion (0dc283f) meanwhile moved the record to 36 events
  @ r30; gap 14 raw.
- **Next**: verify power-075 output → present trigger decision to Lewis
  → summon independent referee.

## 2026-08-11 — Task 1 VERIFIED & accepted: DATA_HUNT refreshed to event units

- Opus worker (`datahunt-refresh`) rewrote docs/DATA_HUNT.md. Fable
  supervisor pass recomputed the full ledger independently from
  data/sites.json + segments geometry: **exact match** on 35/39/32
  events @r30/r50/r15, 21 occupied segments, per-segment counts, the
  saturated segments (411/383/414/419), and every named boundary
  distance (Dholavira 14.8, Lothal 30.2, Surkotada 30.7, Khirsara 29.6,
  Kalba 3.5, Qala'at 6.8 km). One immaterial variance: Balakot seg
  172@12.7 vs 173@13.1 on differing from-memory coords — covered by the
  doc's declared ±8 km coordinate tolerance.
- Blindness: brief prohibited predictor access; document contains only
  location-derived information. Clean.
- **Worker findings promoted to the drafting/referee agenda:**
  1. Cap-saturated events (e.g. Ras al-Hadd HD-1 → seg 419) advance the
     ≥50 count while adding zero statistical weight — the registration
     must define the seal count so it can't be gamed by saturated
     segments (or disclose the effect).
  2. Coordinate re-derivation is a forking-paths risk: registration
     must declare a coordinate authority hierarchy applied corpus-wide
     in ONE pass, accepting the count wherever it lands. Referee item.
  3. Some merged clusters carry unreliable `segment` fields (Harappa
     stored at 705 km); re-verify all assignments by direct haversine
     before the corpus hash-pin at seal.
- **Next**: brief the Opus drafting agent for PREREGISTRATION_v3.md
  (contract = spec.md Approach checklist + the three findings above).

## 2026-08-11 — Born; DATA_HUNT refresh delegated

- Workorder system bootstrapped for this repo (`_meta/spec.md`,
  `INDEX.md`); this is the first workorder.
- Delegation model per Lewis: Opus agents draft, Fable supervises and
  verifies, to budget Fable tokens.
- **Task 1 launched**: Opus agent refreshing `docs/DATA_HUNT.md` into
  event units (found/ingested ledger + remaining targets ranked by
  expected new-event yield vs Lewis-effort). Fable to verify against
  data/sites.json and git history before commit.
- **Next**: on DATA_HUNT acceptance, brief the drafting agent for
  `PREREGISTRATION_v3.md` (checklist = spec.md Approach), then the
  independent referee agent.
- Current arithmetic: 35 unspent events @ r30; seal condition ≥ 50;
  gap ~15.
