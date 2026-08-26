---
created: 2026-08-09
status: BINDING PLAN        # decision record; supersede only by a later journal entry
tags: [seafaring-map, journal, decision, preregistration, v3, power, p3k14c]
source: "Full experiment day 2026-08-09: seal → POSTPONED → fallback INCONCLUSIVE → data hunt (20→23) → strategic fork, with Lewis"
purpose: Manifest of the day's high-level decisions and the chosen direction (v3 cluster-level redesign), written to survive context compaction
---

# Journal: postponement, the data ceiling, and the v3 decision

The pre-registered test ran today and postponed exactly as designed; the
data hunt then measured its own ceiling. This entry records the fork we
faced and the direction chosen, with the constraints that keep it honest.
**A fresh session should read this file, docs/PREREGISTRATION_p3k14c.md
(BINDING, sealed 669fef0, Amendment 1), docs/REPORT_p3k14c.md, and
docs/DATA_HUNT.md before acting.**

---

## State of play (end of 2026-08-09)

- **v2 pre-registration**: sealed at `669fef0`, executed once.
  Primary (p3k14c ∪ XRONOS): **POSTPONED** at 20 site-hosting segments
  (threshold 65) — cascade stopped at step 1, **no predictor-vs-site
  statistic ever touched the radiocarbon mask; the record is unspent**.
  Fallback (frozen gazetteer, n=23): **INCONCLUSIVE** (t1 p=0.258, CI
  includes +0.30); claim branch `tier2_positive_not_significant` —
  notable: the physics *residual* outperformed raw physics (t2 p=0.079,
  grid-median rbc +0.254 vs +0.117, 87% cells positive). Report of
  record: docs/REPORT_p3k14c.md. All further v2-record analysis is
  exploratory, permanently.
- **Amendment 1** (`19e17ee`): corpus may grow via provenance-tracked
  ingestion; counting segments is free; the frozen v2 test re-arms ONCE
  at ≥65 segments @30 km. No intermediate runs.
- **Data hunt results**: aggregators exhausted (NERD+CalPal: +5 dates,
  +0 segments — XRONOS subsumes them here). Print pipeline built and
  proven (Apple Vision OCR → claude -p image verification → identical
  ingestion): PRL I–VI + TF I–XI fully mined (+48 dates → Lothal seg 72,
  Prabhas Patan seg 87); Lewis's Tier-2 haul added Kanmer (26 dates,
  56.8 km — out) and Bhagatrav (+1, seg 66). **Count: 23 of 65.**
- **Half-life trap documented**: printed lists are 5568-conventional
  (correct for IntCal20); Possehl-style tables are 5730-adjusted (+2.9%).

## The fork

**Path A — keep mining toward 65.** Measured yield: the complete Indian
conventional record bought +2; the best modern AMS suite bought 0; a 2024
paper bought +1. Remaining sources (Sengupta S4 → Dholavira seg 126; UCLA
lists → Balakot; Ancient India → Rangpur; Gulf monographs; Kuntasi book)
realistically land the count at ~30–35. **Reaching 65 from the published
record is unlikely (est. <20–25%).** The 42-segment gap mostly does not
exist in print; it awaits future fieldwork/publication (Kotada Bhadli
2026, XRONOS growth).

**Path B — pre-registration v3: redesign the instrument.** 65 is a
property of the v2 *statistic* (binary segment-presence AUC over 499
segments), not of the evidence. We hold **72 in-window dated clusters**;
collapsing them to 23 binary segments discards most of the information.
A cluster-level design (site-vs-matched-control comparison or
point-process/logistic model with the physics predictor as covariate,
same clustering-respecting null, same geometric-twin Tier-2 logic) may
achieve 80% power at data we ALREADY hold. Critically legitimate because
**we are still blind**: nobody and nothing has seen predictor-vs-
radiocarbon-site relationships (site locations yes — unavoidable,
disclosed; their relationship to predictors, never).

**Path C — experiment two (Ubaid, PMIP4-delta forcing)** — declared in
v2; denser coastal record; engineering-heavy (forcing work), no book
hunting. Parallel track, not blocked by A or B.

## Decision

**Path B is primary: draft pre-registration v3 with a power analysis as
its centerpiece.** Path A continues only for cheap items (Sengupta S4,
UCLA lists, Ancient India — hours, not days; the corpus is an upstream
XRONOS contribution regardless). Path C remains the declared follow-up.

**Non-negotiable constraints on v3:**
1. The v2 threshold is NOT touched. v3 is a new instrument with its own
   registration, justified by power arguments constructed pre-unblinding
   — not a way to re-run v2 with a friendlier bar. The v2 re-arm rule
   (once, at ≥65) stays in force independently.
2. All v3 design work uses synthetic masks only (as v2 calibration did).
   No statistic touches real site-vs-predictor data until v3 is sealed.
3. Independent adversarial referee audits v3 before freeze, with an
   explicit charge: "is each design choice motivated by power, or by
   having seen something?" The blindness claim above must be part of
   what the referee interrogates.
4. Tier-2 discipline carries over: geometric twins, residualization,
   specificity calibration, leakage tripwires, verbatim claim sentences,
   mandatory power sentence. Bennett 2024 principle unchanged: claim the
   weakest hypothesis the evidence forces; test it strictly.
5. v3's evidence base is the Amendment-1 corpus at whatever count it
   holds at v3 freeze (currently 827 dates / 141 clusters / 72 in-window
   / 23 segments), hash-pinned at seal exactly as v2 pinned its inputs.

**First work item**: power study comparing candidate cluster-level
statistics on synthetic site processes (geometry-driven and physics-
driven DGPs on the frozen 499-segment world), at n = 60–80 clusters,
targeting 80% power at effects ≥ the declared minimum interesting size
(to be re-declared in v3 units). If no candidate reaches power, v3 does
not proceed and we fall back to Paths A + C honestly.

## Key artifacts (for a fresh session)

| what | where |
|---|---|
| v2 registration (BINDING + Amendment 1) | docs/PREREGISTRATION_p3k14c.md |
| report of record (both verdicts) | docs/REPORT_p3k14c.md |
| acquisition map + ingestion rules | docs/DATA_HUNT.md |
| corpus (sites pipeline output) | data/sites.json (masks, clusters, counts) |
| print-corpus records (image-verified) | data/datelists/extracted_dates.json |
| frozen world/predictors/calibration | data/segments.npz, prediction_vectors.json, grid_vectors.npz, calibration_report.json |
| test machinery (v2, frozen) | test_preregistered.py |
| Tier-2 papers on hand | research/tier-2-papers/ |
| commit spine | 669fef0 seal → 8abffe8 POSTPONED → d61f33d gazetteer → 2bcf70c INCONCLUSIVE → 19e17ee Amendment 1 → 65cc36b harvest → af88d8c tier-2 wave |
