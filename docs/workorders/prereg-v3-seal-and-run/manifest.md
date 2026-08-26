# prereg-v3-seal-and-run — manifest

Running log, newest first. Status lives in spec.md only.

## 2026-08-13 (final) — SEAL-READY. Resubmission check closed; J19–J21 applied (69777a3)

- Re-check verdict: **SEAL-READY AFTER ONE SUPERVISOR EDIT** — all 18
  round-4 dispositions confirmed closed; three new findings, all
  supervisor-applied same night:
  - **J19 (MAJOR, the one that mattered)**: the J1 fix's operative
    formulation would have made Look 2's confirmatory corpus SMALLER
    than Look 1's (rows-11/13 as the whole vector instead of the
    increment — Kanmer/Bhagatrav/Khirsara fell through the gap).
    Restated on the increment at §3.3/§7.4.4/§7.3/§14; `c` monotone
    across looks by construction.
  - J20: promptness clause (14-day ingest-on-receipt, receipt dates
    disclosed, no holding a date across a Look-2 freeze).
  - J21: live-board sentences refreshed to 41/36; the §8.4 selection
    sentence corrected (n=41 brackets with n=40/50 via template 2a).
- **The registration (4376 lines, revision 4, DRAFT) is SEAL-READY.**
  Remaining before Look 1: prereq 8 (test_preregistered_v3.py:
  look-indexing, α-ledger, dirty-tree refusal, row-13 filter) + fourth
  hook check; prereqs 4/6/9; Lewis's Brisbane library run
  (docs/LIBRARY_RUN.md); ingest the haul; seal commit (creates
  hunt_list_addendum_prelook1.json, freezes Look-1 corpus, 3(f) ledger
  amendment); Lewis's read; status flip = seal; LOOK 1.

## 2026-08-13 (session close) — Board 41/36; round-4 fixes applied (28a4682); re-check in flight

- **INGESTED (a3c7bcb): Højlund & Andersen 1994** — Qala'at al-Bahrain
  (7 dates, seg 11), Barbar Temple (2, seg 11), Failaka Tell F6 (2,
  seg 300, previously EMPTY). Board 38/34 → **41/36**, segments 24,
  K=17. Blind clause-4 coordinate pass discharged
  (coord_pass_gulf_2026-08-13.json); hook's first live enforcement.
  C2: obtained-and-yielded-events. Gap to trigger: 14/14.
- Round-4 fixes committed (28a4682), all 18 dispositions in Appendix
  A.4; J8 attribution corrected to supervisor's instruction.
  **referee-r4-recheck running at session close** — its verdict
  (SEAL-READY or another round) arrives as a task notification; verify
  its appendix to REFEREE_v3_round4.md, then commit.
- Remaining before Look 1: re-check verdict → prereq 8
  (test_preregistered_v3.py + fourth hook check: append-only
  alpha_ledger + result files) → prereqs 4/6/9 → **Lewis's Brisbane
  library run** (UQ: Indus Age The Beginnings; SLQ storage: Kulli 1986
  + Harappan Civilization 1982 — field card: **docs/LIBRARY_RUN.md**,
  written for a phone session) → ingest the haul → seal (creates
  hunt_list_addendum_prelook1.json + freezes Look-1 corpus) → Lewis's
  read → status flip → LOOK 1.
- Possehl emails: STOOD DOWN — UQ holds The Beginnings (Trove);
  in-person collection supersedes. Penn Museum = fallback only.

## 2026-08-13 (late night) — REVISION 4 COMMITTED (5c4e037); referee round 4 launched

- drafter-r4 delivered the amendment: new §7.4 (schedule/split/validity),
  look-indexed §8 with T1-C/T2-C CONTINUE verdicts, T2-2 threshold
  65→70, §9.1 band [0.6α, 1.4α], Appendix B refusal 3 (run-wipe-rerun),
  §14 two-stage gating. 3630 lines. Its REVISION4_NOTES names four
  conflicts with registered text and six drafter choices for the referee
  — including the load-bearing argument (Look-1 freeze = seal commit is
  admissible because Look-1 verdicts are {positive, CONTINUE} only).
- Drafter self-verified all 109 quoted cells programmatically (caught
  its own single transcription error); supervisor independently
  sample-verified six cells against raw fire counts — all exact.
- referee-r4 launched (fresh Opus, hostile): mandatory interrogations
  incl. Bonferroni validity under nested corpora + shared draws, the
  Look-1 freeze argument, 65→70 licensing, α-ledger enforceability,
  seed collisions, verbatim-template changes, band evaluability at
  α=.005, blindness of new code paths.
- Hunt tonight: 18 documents swept, zero events, but C4's mystery
  SOLVED (archaeological K-VIII never existed — shared numbering with
  the atmospheric series; K-XI post-dates 1973, search v.16+). C2
  (Højlund & Andersen unipress PDF) promoted to fastest Bahrain route.
  Lewis to send Possehl emails (carrot-less round 1; Look-1-result
  carrot reserved for follow-ups, with the no-site-preferences rule).

## 2026-08-13 (night) — Grid complete (0660df2 + 633d654); crossing at n=70; split PINNED; drafter-r4 launched

- Wave 1 (24 cells) + wave 2 (n=70/80 extension): all rates
  supervisor-recomputed from raw fire counts; wave 2's regeneration
  reproduced every wave-1 measurement field exactly (only wall-clock
  `seconds` moved — diffed against 0660df2 cell by cell).
- **Split pinned on measurement: Tier 1 .02/.03, Tier 2 .005/.045.**
  Tier-1 Look-1 trade is 5:1 in favour (+12.3 pts at n=38 for −2.6 at
  Look 2). Tier-2 Look-1 is a .22 lottery ticket that stays specific
  (geometry DGP fires at α, not merely under 2α, at every cell).
- **Structural finding, accepted:** at Look-2 α=.045 the Tier-2 80%
  crossing is **n=70** primary (.8124±.0028, lower95 .8069; both
  locators agree) / n=80 pessimistic; the α=.05 n=65 cell is now a
  three-artifact cell pooling to .8007±.0026 — the old "1.5 SE above
  0.80" is dead. T2-2 threshold becomes 70 under the amendment.
- Prereqs 3(a)/3(b) discharged from the same grid (γ=1 ≥ γ=0 at every
  n; pessimistic arm costs 3–5 Tier-2 pts, changes no decision).
- Hunt sweeps (cbe5546, 1a81a41): ZERO events from 14 documents; 6+
  targets/routes disposed; the Makran hole is a **never-dated** hole.
  Live event routes: K-lists VIII/XI (Cambridge Core), C1 Possehl,
  C2 Qala'at vol 1, Nageshwar-via-IAR. Corpus may not grow much past
  ~40–44 → Look 1 is likely the main event.
- **drafter-r4 launched** with the full amendment brief (A–H): two-look
  schedule, Bonferroni validity statement + family-power bound caveat,
  run-wipe-rerun into Appendix B as refusal 3, §7.2/§8.2 restatement,
  §9 band generalized [0.6α, 1.4α], PREREQ_3CDE exact-edits execution,
  §4/§14 re-pins, look-indexed §8.4 templates. Referee round 4 next.

## 2026-08-13 (later) — Prereqs 3(c)–(e) DISCHARGED (fc833f4); supervisor-verified

- prereq-3cde agent delivered docs/PREREQ_3CDE.md + two artifacts + the
  amended engine-identity test. Supervisor verification: all five SHA-256s
  recomputed and matched; test re-run PASS exit 0 (19,960 rows); every
  quoted number located in the artifacts; blindness clean
  (prediction_vectors.json hashed for provenance, never parsed); seeds
  20260911/12 fresh vs the §14 inventory.
- Notable: 3(c) confirms §13.15's substantive claim on pinned numbers —
  a blend truth at 0.750 on its own ruler reads 0.703/0.719 per-mechanism
  and 0.728 gate-selected, all below the floor. 3(d): continuity claim
  now rests on the primary texture (0.7277 vs v2's 0.65 bar).
- Eight interpretations flagged by the agent, none resolved silently —
  queue for drafter + referee round 4 (esp. the γ=1 vs γ=0.75 pick-rate
  difference if the gate-selected supplement is ever quoted, and the §4
  table placement).
- Drafter edits owed: PREREQ_3CDE.md "Exact edits" section (§4 re-pins,
  §6.3, §9.4, §13.15, §13.19, §14). Held for the sequential-amendment
  drafter round so §14 is touched once, not twice.
- seq-measure agent still running (power/size grid).

## 2026-08-13 — Workorder born; the two-look ruling; measurement agents launched

- **Lewis's ruling (in conversation, tonight)**: he wanted to run at the
  current corpus, examine the result, and if disappointing, wipe it and
  rerun later on a fed corpus as if the first run never happened. Refused
  after full argument: a p-value is a property of the procedure, not the
  kept numbers; the decision to continue is conditioned on the first
  outcome, so the selection survives any wiping ("the decision is the
  medium through which the contagion passes" — Lewis's own restatement,
  which is the correct one). The legitimate form of what he wants is the
  planned interim analysis: **two-look group-sequential, per-tier
  Bonferroni split, declared before either look.** Lewis accepted and
  ordered the machines launched.
- Working split (pin after measurement): Tier 1 .02/.03, Tier 2
  .005/.045.
- 90-day unobtainability clock: Lewis walked it back (his right — DRAFT;
  H11: sub-65 discretion cannot select a verdict). The two-look design
  supersedes the question: Look 1 needs no exhaustion condition at all,
  and §7.3's machinery now governs only Look 2's date/exhaustion path.
  Drafter to restate §7.3 accordingly.
- Ingestion-dedup audit re-confirmed for the hunt: labkey dedup in
  `sites_pipeline.py` (normalized lab number + age) blocks double
  ingestion of Possehl-derived dates; Balakot/Allahdino segments empty in
  today's ledger, so the C1 targets are provably absent.
- Launched: measurement agent (power/size grid at the new (n, α) cells,
  folding in §14 prereqs 3(a)/3(b)); small-prereqs agent (3(c)–(e)).
  Lewis hunting in parallel with docs/HUNT_BRIEF.md; finds before the
  Look-1 freeze ride along free.
- Timeline target: Look 1 in 3–5 days.
