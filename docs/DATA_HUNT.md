---
created: 2026-08-09
refreshed: 2026-08-11
status: living
tags: [seafaring-map, radiocarbon, data-acquisition, gujarat, makran, gulf, events, v3, p3k14c, re-arm]
source: "Refreshed into event units under workorder prereg-v3-road Task 1; ledger recomputed from data/sites.json + git history, 2026-08-11. Original: post-verdict data hunt (aggregator sweep + PDF-locating agent), 2026-08-09"
purpose: The acquisition map for closing the 35 → 50 EVENT gap that gates the v3 seal — what each source is actually worth in events, what has already been spent finding out, and the ingestion rules that keep Amendment 1 honest
---

# Data hunt: closing the 35 → 50 event gap

**The unit of evidence changed.** This document used to be denominated in
v2's currency — site-hosting *segments*, 23 held against a threshold of 65.
The v3 power study (`docs/POWER_STUDY_v3.md`, commit d49b298) re-denominates
the evidence in **events**: dated coordinate clusters whose 95% HPD
intersects the 5500–3500 cal BP window, each assigned to its nearest of the
499 coastline segments within 30 km (r30).

Under the v3 event statistic every new coastal in-window cluster is worth
roughly **3× what it was worth under v2** — v2's 65 segments correspond to
~108 events at the real record's texture, while the event design reaches the
same power territory at 35–50. The hunt did not get easier by luck; the
instrument got sharper.

---

## 1. The new arithmetic

| quantity | value |
|---|---|
| unspent events @ r30 (the live number) | **38** (Dholavira, HD-1, Kalba ingested 2026-08-11) |
| unspent events @ r50 (sensitivity axis) | 41 |
| **effective weight Σ min(c,3) @ r30** | **34** — THE TRIGGER CURRENCY (ruled 2026-08-11); target 50, gap 16 |
| distinct segments occupied @ r30 | 22 |
| **seal condition** | **≥ 50 unspent events @ r30** |
| **gap** | **16 weight-units** (trigger: Σ min(c,3) ≥ 50 @ r30, RULED — PREREGISTRATION_v3 §7.1) |

At 50 events the Tier-2 statistic reaches 80% power for the declared
minimum interesting effect of **event-AUC 0.75** under matched texture
(~0.76, marginal, under harsh texture). At today's 35, Tier 2 is powered
only for large effects (eAUC ≥ 0.80). Tier 1 is already powered. Full grid:
`docs/POWER_STUDY_v3.md`.

**The v2 threshold is untouched and separate.** The frozen v2 test still
re-arms exactly once at ≥ 65 site-hosting segments @ 30 km (Amendment 1,
`19e17ee`); the current v2 count is 23. That clock runs independently of
everything below. Every number in this document is in v3 event units unless
it says "segment".

### What actually adds an event

Ranking targets requires knowing what a source *buys*, which is not the same
as how many dates it prints:

| acquisition | event value | note |
|---|---|---|
| new coastal in-window cluster on a segment holding < 3 events | **+1 event, +1 statistical weight** | the only thing that closes the gap |
| new coastal in-window cluster on a **saturated** segment (already ≥ 3 events) | +1 toward the count of 50, **+0 statistical weight** | capped3 weights cap per-segment multiplicity at 3; segments 383, 411, 414, 419 are already at the cap |
| new dates at a cluster we already hold | **+0 events** | corpus/robustness value only; do not spend effort here for the gap |
| a site > 30 km from the paleo coast (Kanmer at 56.8 km, Rojdi at 105.8 km) | **+0 events** | corpus value only; may enter the r50 sensitivity row if within 50 km |
| ΔR / calibration studies (Zazzo 2016) | **+0 events** | sensitivity value only; the frozen rule pins calib.org MRD as the ΔR source |

Current per-segment event counts (r30), for cap-headroom arithmetic:
seg 411 = 5, seg 383 = 4, segs 414 & 419 = 3 (all **at or over cap**);
segs 11, 291, 413 = 2; the remaining fourteen segments hold 1 each.
Total capped3 weight = 32 of a possible 63 across occupied segments.

### Where the record is empty

This is geography of the *record*, not of any predictor — no target below is
ranked or annotated by a predictor value, and no predictor vector was opened
to produce this document.

- **Oman (Muscat → Ja'alan) is saturated**: 19 of 35 events, and its three
  busiest segments are at the multiplicity cap. Further Omani coastal
  clusters are nearly worthless for the gap.
- **Mesopotamia / NW Gulf**: 8 events, concentrated at Ur, Abu Khamis,
  Bahrain (Saar / Wadi al-Sail), Khor.
- **SE Arabia outer coast**: 5 events (Sharjah, Tell Abraq, Akab, ar-Ramlah).
- **Gujarat / India: 3 events total** — Khirsara, Prabhas Patan, Bhagatrav.
- **Makran, Las Bela and the Indus delta: ZERO events.** The entire coastline
  from roughly segment 140 to segment 200 is empty of dated in-window
  clusters. This is the single largest hole in the record.

---

## 2. LEDGER — found, ingested, extracted

Reconciled from `git log`, `data/sites.json`, `data/datelists/`, and
`research/tier-2-papers/`. Distinguish three states: **acquired** (the
document is on disk), **extracted** (its dates are in
`data/datelists/extracted_dates.json`, image-verified), **ingested** (the
dates are in `data/sites.json` and counted).

| source                                     | commit        | dates                   | events bought                                                                                                           | status                                                                                                                                                                                                            |
| ------------------------------------------ | ------------- | ----------------------- | ----------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| p3k14c ∪ XRONOS base corpus                | pre-Amendment | 827 after lab-key dedup | the standing 35                                                                                                         | ingested                                                                                                                                                                                                          |
| Aggregator sweep — NERD + CalPal           | f9a3b0d       | +5                      | **+0** (XRONOS already subsumed both for this box)                                                                      | ingested; **tier exhausted and measured**                                                                                                                                                                         |
| PRL I–VI + TF I–XI print harvest           | 65cc36b       | +48 image-verified      | **+0 events** (bought v2 segments 72 Lothal and 87 Prabhas Patan; Prabhas Patan is an event, Lothal is not — see below) | ingested; **the coastal-relevant subset of the Indian conventional record to 1991 is mined** (inland entries, e.g. TF-75 Mohenjo-daro, deliberately out of extraction scope; they live in p3k14c/XRONOS)                                                                                                                                        |
| Kanmer 2013 (*Radiocarbon* 55(1))          | af88d8c       | +26                     | **+0** — 56.8 km from the paleo coast, out at every radius                                                              | ingested; corpus value only                                                                                                                                                                                       |
| Bhagatrav 2024 (Sorath Harappan camp site) | af88d8c       | +4                      | **+1 event** (seg 66)                                                                                                   | ingested                                                                                                                                                                                                          |
| Sengupta et al. 2020 (Dholavira) Table S4  | 2026-08-11    | +11                     | **+1 event** (seg 126 @ 14.7 km; robust across ΔR endpoints) | **ingested** — Lewis obtained the SI docx (`data/datelists/Sengupta2020_SI.docx`); born-digital, double-parse verified. All 11 dates are biogenic carbonates (flagged); Parreysia sp. routed freshwater; T. palustris estuarine caveat noted in `sengupta_note`. |
| Zazzo et al. 2016 (Ra's al-Hamra ΔR)       | af88d8c       | 0                       | **0 by design**                                                                                                         | acquired; exploratory sensitivity only                                                                                                                                                                            |
| Dales 1974/1979 (Balakot)                  | af88d8c       | 0                       | 0                                                                                                                       | acquired — and it **contains no date values**; the Balakot charcoals were still at UCLA at press time                                                                                                             |
| Possehl 1997, *JWP* 11(4)                  | 3c4fd0f       | 0                       | 0                                                                                                                       | acquired; a synthesis with no lab lists, but its bibliography resolved the Gujarat date trail (§3)                                                                                                                |
| Højlund & Andersen 1994, *Qala'at al-Bahrain* vol. 1 (JAS Publ. 30:1), fig. 714 | this commit | +11 (10 in-window) | **+3 events, +2 weight @ r30** — Qala'at al-Bahrain (cluster 50, seg **11 @ 7.02 km**, 7 dates / 6 in-window) and Barbar Temple (cluster 46, seg **11 @ 10.51 km**, 2/2) both land on segment 11, which goes 2 → 4 events and hits the cap, so the pair buys 2 events but only **+1** weight; Failaka Tell F6 (cluster 19, seg **300 @ 25.67 km**, 2/2) opens a **previously empty segment**, +1 event +1 weight. At r15 Failaka is out (25.67 km) and the board moves 35/21/32 → 37/21/33. | ingested; three new clusters, none of the three sites was previously in the corpus in any form. Five marine-shell runs (K-5962/63/64/65/66) route Marine20 + MRD ΔR — the volume's own printed calibrations for them are terrestrial-curve and ~400–500 yr too old, and were not imported. Source PDF (271 MB) is **not** archived in-repo; sha256 recorded in `extracted_dates.json.qalaat_note`. |

Totals: 148 records in `extracted_dates.json` (48 print + 26 Kanmer + 4
Bhagatrav + 11 Sengupta + 4 HD-1 + 43 Kalba + 1 Copenhagen VII + 11
Qala'at v1). 147 clusters, 78 in-window, **41 events / 24 occupied
segments / 36 weight @ r30** (`data/event_ledger.json` is the authority for
these three; §1 above is not yet refreshed against it).

**Measured yield, stated plainly:** the complete Indian conventional
radiocarbon record bought 0 events. The best modern AMS suite in Gujarat
(Kanmer) bought 0 events. A single 2024 coastal paper bought 1. This is the
empirical prior for everything in §3 — treat optimistic estimates below with
that in mind.

### Reconciliation notes (things that do not line up cleanly)

- **v2 segment mask ≠ v3 event assignment.** `masks.r30` lights 23 segments
  because a segment counts as site-hosting if *any* in-window cluster falls
  within 30 km of it. The v3 event rule assigns each cluster to its
  **nearest** segment and drops it if that distance exceeds 30 km, giving
  21 occupied segments. Both are correct under their own rule; do not quote
  one number for the other test.
- **Lothal misses r30 by 250 metres.** Cluster 145, nine in-window dates,
  nearest segment 72 at **30.25 km**. It is an event at r50 and not at r30.
  Surkotada likewise, at 30.74 km (the "0.59 km" figure in the previous
  revision of this document was measured against a different reference and
  should be read as ~0.7 km).
- Segments 131 and 145 appear in the v2 r30 mask but are lit through
  clusters whose stored nearest-segment distance is large (e.g. Harappa,
  cluster 148, stored `segment` 131 at 705 km). Some `segment` fields on
  merged / coordinate-collided clusters look unreliable. This does not
  affect the 35, all of whose assignments were re-verified by direct
  haversine against `data/segments.npz`, but it is worth a look before the
  corpus is hash-pinned at seal.

---

## 3. HUNT LIST — ranked by expected new events per unit of effort

Effort classes: **FREE** (open download, no OCR), **OCR TAX** (scanned page
images; Amendment 1 §4 double-entry applies), **CHANNELS** (needs Lewis's
library access / purchase), **UNOBTAINABLE** (searched, not found).

Distances below are nearest-segment haversine distances against the frozen
paleo-coast geometry in `data/segments.npz`, computed from published
coordinates recalled to roughly ±0.05°. **That tolerance is worth ±8 km at
the 30 km line** — every entry marked *marginal* could fall either side of
r30 once a real coordinate authority is applied. Sites already in the corpus
are named as such.

### Band A — free, and each buys a full event

| #   | target                                                                                                                                                                                                                                                                                                                                                                                                                                                        | expected new events                                                                                                                                                                                                                  | effort                                   | route                                                                                                                                                                                                                    |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| A1  | ~~Sengupta Table S4~~ **DONE 2026-08-11** — SI docx obtained by Lewis, ingested, **+1 event** (seg 126 @ 14.7 km). See ledger.                                                                                                                                                                                                                                                                                                                                | —                                                                                                                                                                                                                                    | —                                        | —                                                                                                                                                                                                                        |
| A2  | **Balakot — BOTH free routes now DEAD.** UCLA X/XI: exclusively North American (2026-08-11). Harwell II–V: no Pakistan anywhere; HAR-1993 falls in IV's accession range but IV is self-declared UK-only and does not contain it — the 'HAR-1993 = Balakot' secondary citation itself needs source re-checking. Two out-of-window Qatar strays staged in candidates_harwell.json, examined and NOT ingested (historical/medieval; zero event value). **Balakot's dates now ride solely on Possehl compilations: Possehl 1994 or *Indus Age: The Beginnings* (1999) appendices.** | **+1–2 via Possehl only** (Balakot → seg ~172 @ ~13 km, empty; Allahdino → seg 142 @ 4.8 km, empty) | CHANNELS | Harwell II–V archived at data/datelists/Harwell_*.pdf as negative-search provenance. |
| A3  | ~~Kalba~~ **DONE 2026-08-11 — +1 event, +1 weight** (seg 402 @ 3.9 km, was empty; robust at ALL 9 window×ΔR variants). Lindauer 2017 Table 2 ingested in full (43 dates: BA settlement K4 in-window via terrestrial anchors; Neolithic midden KK1 out-of-window as expected; shells route Marine20+MRD; Kalba's own ΔR series banked as exploratory intel). Residual: Schwall's 47 dates live in OTHER Schwall papers (2021, 2022a/b, 2023, in press) — his renewed-fieldwork chapter (on disk) has prose only. Low priority now the event is secured; more Kalba dates = +0. | — | — | — |
| A4  | ~~Ancient India 18–19~~ **DONE 2026-08-11 — +0 events now, two assets banked.** Surgically mined (15 pages rendered of 312): Rao's Rangpur report + appendix 'List of sites of Harappa and allied cultures in Gujarat' (pp. 205–207) + Lal's C-14 assessment (pp. 208–221). Lal's table cross-validates all six held Lothal TF dates exactly (after 5730→5568 conversion). Assets: (1) **33 arcminute-resolution coordinates for coastal Gujarat sites** staged in `data/datelists/candidates_ancient_india_18_19.json` as §3.1 coordinate-authority material — NOT applied now (one-pass rule; note the appendix contains a proven gross error at Rojdi, ranking it below primary reports in the hierarchy). (2) **P-478, Niai Buthi (Las Bela, Kulli association), 3738±63 BP 5568-basis** — the only dated site anywhere near the empty Makran/Las Bela coast in this volume; in-window if geography holds, but no coordinate printed and the Las Bela plain runs 40–70 km inland → likely r50 at best. **Scholar check: locate Niai Buthi's coordinate** (Fairservis 1975? Possehl gazetteer?). | — | — | — |

### Band B — free, but weight-neutral or near-neutral (do these last, or not at all)

| # | target | expected new events | effort | route |
|---|---|---|---|---|
| B1 | ~~Ras al-Hadd HD-1~~ **DONE 2026-08-11** — 4 terrestrial AMS dates ingested (fig. 4, no lab accessions — dedup watch item in `hd1_note`). As predicted: **+1 raw, +0 effective weight** (seg 419 now 4 events, cap 3). The live cap-gaming exhibit for the §7.1 trigger debate. | — | — | — |
| B2 | **Shahi-Tump (Makran) excavations + environmental studies** — https://shs.hal.science/halshs-02986876/document | **+0** — Shahi-Tump and Miri Qalat sit ~87 km inland of the paleo coast | FREE | corpus value only. The previous revision listed Makran here as a hope; the geometry says the Kech valley sites do not reach the coast. The coastal Makran targets are Sotka-koh and Sutkagen-dor (D2 below). |
| B3 | **Besenval & Didier 2004**, Kech-Makran 3rd mill., *Paléorient* 30(2) — check **Persée** for the free copy (academia.edu is login-walled); **Besenval, Miri Qalat preliminary reports**, *Pakistan Archaeology* + *South Asian Archaeology* proceedings | **+0 directly**, but these are the bibliographic route to the *coastal* Makran dates | FREE / CHANNELS | value is as a finding aid, not as a date source. |
| B4 | **Sohr Damb / Nal dates** (*Radiocarbon*, open archive) | **+0** — inland Balochistan, ~222 km | FREE | context only. |
| B5 | **Birbal Sahni "Measurements" I–III** (*Radiocarbon* 20/–/24) | **+0 expected** — mostly palaeobotanical | FREE + OCR TAX | low priority; links in the 2026-08-09 agent report (session transcript). |

### Band C — Lewis's channels, high expected yield

| # | target | expected new events | effort | route |
|---|---|---|---|---|
| C1 | **Possehl compilation — narrowed to ONE carrier: *Indus Age: The Beginnings* (1999; Penn Press ISBN 0812234170 / Oxford & IBH — search both editions + archive.org lending).** Possehl 1994 (*Radiometric Dates…*) remains unobtainable; Possehl 2002 (*Contemporary Perspective*) examined 2026-08-11: ZERO dates, zero coordinates, narrative only — but it cites Indus Age as its chronology source throughout, confirming the appendices carry the compilation. | **+2 to +5** — sole remaining route to Balakot (seg ~172) + Allahdino (seg 142) + Gujarat coastal residue | CHANNELS | Possehl2002 PDF retained as bibliography authority (data/datelists/Possehl2002_ContempPerspective.pdf). |
| C2 | ~~Højlund & Andersen, *Qala'at al-Bahrain* vol. 1~~ **DONE 2026-08-13 — +3 events, +2 weight** (board 38/23/34 → 41/24/36 @ r30). Estimate was +1; the volume delivered three new sites, not one. Qala'at seg 11 @ 7.02 km (predicted 6.9 — the blind pass moved the coordinate 259 m, to the UNESCO 1192 core-zone-1 point), Barbar seg 11 @ 10.51 km, Failaka Tell F6 seg **300** @ 25.67 km. The cap called it right: Qala'at + Barbar share segment 11 and the second of them is weight-free. Failaka was the unforecast gain — `GULF_SWEEP.md` put it on seg 2 from a low-confidence gazetteer coordinate; the tier-b NCCAL dossier coordinate puts it on seg 300, an empty segment. All 11 determinations ingested from fig. 714 (printed p. 174), the volume's only radiocarbon table. **Vol. 2 (1997) is unexamined** and is the remaining C2 residual. | — | — | See `docs/datehunt/QALAAT_V1_SWEEP.md`. |
| C3 | **Dhavalikar, Raval & Chitalwala 1996, *Kuntasi: A Harappan Emporium on West Coast*, Deccan College** | **+0 to +1 — downgraded.** Kuntasi computes to **32.2 km** from the paleo coast: *outside* r30, inside r50. Marginal: over a ±0.06° coordinate box the distance ranges 24.8–40.3 km. Site is absent from the corpus. | CHANNELS | previously the ★★★ Gujarat target. It is now a coin-flip on coordinate precision. Get a properly attested Kuntasi coordinate **before** spending money on the monograph. |
| C4 | **Copenhagen K-lists I–X now ALL swept (I–III examined 2026-08-11: zero Gulf content — I is the Allerød pollen paper, II is Swiss/Danish Neolithic only, III is a Suess-correction note + Alaska/Greenland/Iceland/Sardinia/Netherlands batch; independently grep-verified).** The "Gulf dates live in the early volumes" hypothesis is REFUTED. Only VIII and XI remain unswept (Cambridge-gated, Kanmer-style mirror-hunt) — but the odds have shifted: the Gulf dates may never have entered the numbered K-series at all. **Redirect the hunt: Glob/Bibby primary expedition literature (*Kuml* annual, Jutland Arch. Soc. reports, Bibby *Looking for Dilmun*) and early *Radiocarbon* journal issues 1959–62 directly.** K-967 Qatar shell excluded on scope; K-971 ingested, corpus only. | **+0 to +1, downgraded 2026-08-13** — Qala'at and Failaka Tell F6 are both **ingested** via C2 (Højlund & Andersen 1994 fig. 714 supplied nine K-codes without the K-list ever being found: K-1575, K-1576, K-4121, K-5152, K-5962–K-5966). Only **Umm an-Nar (seg 374, empty)** is still live here. | FREE once found | Fallback for Failaka: Calvet's French volumes on Persée (TMO series). Copenhagen I–III PDFs archived (data/datelists/, SHA256SUMS). |
| C5 | **Coastal Makran: Sotka-koh and Sutkagen-dor** (Dales 1962 *Expedition* 4(2); *Pakistan Archaeology*; later Pakistani-French survey reports) | **+1 to +2** — Sotka-koh → seg **186 at 25.5 km** (*marginal*, empty); Sutkagen-dor → seg **200 at 34.7 km** (r50, *marginal*, empty). Both absent. | CHANNELS / OCR TAX | these are the two Harappan coastal outposts in the empty Makran stretch. Whether any published radiocarbon exists for them at all is an open question — **Scholar check** before hunting the volumes. |
| C6 | **Cleuziou & Tosi, *In the Shadow of the Ancestors*, 2nd exp. ed. (Frenez & Garba eds.), Archaeopress 2018/19** | **+0 effective** — the Ja'alan/Ras al-Jinz coast is the saturated stretch; RJ-2 is already an event and seg 419 is at the cap | CHANNELS (£16 legit e-edition; free 20 pp sample at archaeopress.com; archive.org has an unauthorised-looking 1st-ed upload) | demoted on geometry, not on quality. |
| C7 | **Rao 1985, *Lothal: A Harappan Port Town*, MASI 78** | **+0 at r30** — Lothal is already in the corpus and misses r30 by 250 m; more Lothal dates cannot create an event. It is worth +1 only if a better coordinate moves the cluster inside 30 km. | CHANNELS / MASI scans on archive.org | see the coordinate lever below before deciding. |
| C8 | **Possehl & Raval 1989, *Harappan Civilization and Rojdi*, Oxford & IBH** | **+0** — Rojdi is 105.8 km inland and already in the corpus | CHANNELS / archive.org check | corpus completeness only. |
| C9 | **Bisht, *Puratattva* 20 (1989-90) + IAR 1991-92** — pre-Sengupta Dholavira dates | **+0** — A1 landed; same cluster | *Puratattva* circulates freely | redundant for the gap now; corpus/cross-check value only. |

### Band D — open questions to resolve before spending effort

- **Scholar check: the Gujarat Bayesian re-evaluation.** A re-analysis of the
  Gujarat corpus with fresh **Kotada Bhadli** AMS dates and 4.2 ka event
  re-analysis exists at least as a conference abstract (IIT Gandhinagar,
  *Emerging Perspectives of the Harappan Civilization*); final dates were
  expected mid-2026. It is now mid-2026 — **check whether it has published.**
  Note that Kotada Bhadli itself computes to ~43.7 km (r50 only), so the
  value would be in the wider corpus it reports, not that one site.
- **Scholar check: Nageshwar.** → seg **96 at 6.2 km**, empty segment,
  absent from the corpus, and a shell-working coastal site of exactly the
  right period. Whether it has *any* published radiocarbon is unknown to us.
  Cheapest possible +1 if it does.
- **Scholar check: Padri and Desalpur.** Padri → seg 77 at 27.6 km,
  Desalpur → seg 124 at 27.9 km. Both empty, both absent, both *marginal* on
  coordinate precision. Padri's dates should exist (Shinde's excavations).
- **IAR (ASI portal)**: only 2001-02 → 2013-14 hosted
  (https://asi.nic.in/pages/Publications/indianArchaelogyReports). Earlier
  volumes (Desalpur 1960s, Dholavira 1990s seasons) → Internet Archive /
  IGNCA, patchy, e.g. IAR 1953-54:
  https://archive.org/details/in.ernet.dli.2015.103175. IAR notices often
  lack lab codes/errors — weaker evidence; **use IAR primarily as a
  coordinate authority**, which is exactly what the marginal sites above
  need.

### The coordinate lever (free events, but read the discipline note)

Four corpus and target entries sit within ~3 km of the r30 boundary:
Khirsara (29.64 km, **in**), Lothal (30.25 km, out), Surkotada (30.74 km,
out), and among targets Kuntasi (32.2 km), Sutkagen-dor (34.7 km). Better
coordinates could move up to two *existing* clusters inside r30 with no new
dates at all.

**This must not be done opportunistically.** Revising coordinates only for
sites that are currently just outside the line, and stopping once the count
looks better, is a garden-of-forking-paths move even though no predictor is
involved — it selects on n. The honest form: declare a coordinate authority
hierarchy (site report > IAR > gazetteer) in the registration, apply it to
**every** cluster in the corpus in one pass, and accept whatever count comes
out, up or down. Raise this with the referee.

---

## 4. Tier 1 reference — the open-access print archive (mined, kept for provenance)

The PRL and TF series are **fully mined** (commit 65cc36b). These tables are
retained because the PDFs are provenance for every one of those 48 dates and
because re-checks against the page images are part of Amendment 1 discipline.

All *Radiocarbon* back-catalogue PDFs download from **Cambridge Core with no
auth** (verified on PRL VI). They are **scanned page images** — every date
goes through OCR + source-image verification (Amendment 1 §4). Arizona
mirrors (`repository.arizona.edu`, `journals.uair.arizona.edu`) 403/503'd
automated requests; **Cambridge Core is the route**, and it is the route to
use for the UCLA lists in A2.

### PRL (Ahmedabad) date lists — complete series

| # | Citation | Cambridge Core |
|---|---|---|
| I | Agrawal, Krishnamurthy, Kusumgar & Pant 1976, *Radiocarbon* 18(1): 89–95 | [landing](https://www.cambridge.org/core/journals/radiocarbon/article/physical-research-laboratory-radiocarbon-date-list-i/06014BEBD4267770EAEB02697F6B7831) |
| II | same 1977, *Radiocarbon* 19(2): 229–236 | [landing](https://www.cambridge.org/core/journals/radiocarbon/article/physical-research-laboratory-radiocarbon-date-list-ii/7D27BD31642DB778EFFEF3F7D21239BB) |
| III | same 1978, *Radiocarbon* 20(2): 234–244 | [landing](https://www.cambridge.org/core/journals/radiocarbon/article/physical-research-laboratory-radiocarbon-date-list-iii/43497B7A616BCD1293B35A91814E149C) |
| IV | same 1981, *Radiocarbon* 23(1): 38–42 | [landing](https://www.cambridge.org/core/journals/radiocarbon/article/physical-research-laboratory-radiocarbon-date-list-iv/B21D5C3EEA542B853D8A4DF8986FACC0) |
| V | Agrawal, Krishnamurthy & Kusumgar 1985, *Radiocarbon* 27(1): 95–110 | [landing](https://www.cambridge.org/core/journals/radiocarbon/article/physical-research-laboratory-radiocarbon-date-list-v/1828DE9DE95243AF5251759FEAFCFBA2) |
| VI | Agrawal, Kusumgar & Yadava 1991, *Radiocarbon* 33(3): 329–344 | [direct PDF, verified](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C3D015FF69971DDEB6DA9BDDC1D6A190/S0033822200040352a.pdf/div-class-title-physical-research-laboratory-radiocarbon-date-list-vi-div.pdf) |

⚠ Do not confuse with Bhushan et al. 1994 "PRL **(Chemistry)** Date List I"
(*Radiocarbon* 36(2)) — different division, geological/oceanographic.

### Tata Institute (TF) date lists — complete series I–XI

TF I–XI + PRL I–VI = **the complete Indian conventional-dating record to
1991**. Landing pages (Download-PDF control on each; direct-PDF pattern is
`…/content/view/{ID}/{S-number}a.pdf/{slug}.pdf`):

| # | *Radiocarbon* ref | Cambridge Core |
|---|---|---|
| I | 5: 273–282 (1963) | [landing](https://www.cambridge.org/core/journals/radiocarbon/article/tata-institute-radiocarbon-date-list-i/D702BB5DE8A77C1D8EE58DF4D8B1E8DA) |
| II | 6: 226–232 (1964) — Lothal-era dates begin | [landing](https://www.cambridge.org/core/journals/radiocarbon/article/tata-institute-radiocarbon-date-list-ii/380008D071FA81A6E9784D2C09F99596) |
| III | 7: 291–295 (1965) | [landing](https://www.cambridge.org/core/journals/radiocarbon/article/tata-institute-radiocarbon-date-list-iii/DDFD0C0D9EDDC0636330E394A46BBB4B) |
| IV | 8: 442–452 (1966) | [landing](https://www.cambridge.org/core/journals/radiocarbon/article/tata-institute-radiocarbon-date-list-iv/485BA0E4D99FFCB9E7DFF3334DBC1828) |
| V | 10(1): 131–143 (1968) | [landing](https://www.cambridge.org/core/journals/radiocarbon/article/tata-institute-radiocarbon-date-list-v/B76D48C5A993ED99DF9D84B0F84B0821) |
| VI | 11(1): 188–193 (1969) | [direct PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/3C671FDD39D4612A3A5878349A74694C/S0033822200064535a.pdf/tata-institute-radiocarbon-date-list-vi.pdf) |
| VII | 11(2): 502–508 (1969) | [landing](https://www.cambridge.org/core/journals/radiocarbon/article/tata-institute-radiocarbon-date-list-vii/77C6B3B8B7A1AD9ED8EF77A551FAE402) |
| VIII | 13(1): 84–93 (1971) | [landing](https://www.cambridge.org/core/journals/radiocarbon/article/tata-institute-radiocarbon-date-list-viii/C0DBFBD2815A5B3D1882D63D10BDC9D2) |
| IX | 13(2): 442–449 (1971) | [landing](https://www.cambridge.org/core/journals/radiocarbon/article/tata-institute-radiocarbon-date-list-ix/FB4B85559264A57189CD2ECE295D945C) |
| X | 15(3): 574–585 (1973) | [direct PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/86C7F595001A256775FE085198251273/S0033822200009024a.pdf/tata-institute-radiocarbon-date-list-x.pdf) |
| XI | 17(2): 219–225 (1975) — final; preface on the Gujarat Harappan transformation | [landing](https://www.cambridge.org/core/journals/radiocarbon/article/tata-institute-radiocarbon-date-list-xi/AA63821F5EDAD0BF08438E59452E3728) |

### Standing warnings (hard-won; do not lose these)

- ⚠ **Half-life trap.** Printed TF/PRL ages are conventional (5568 half-life,
  correct for IntCal20). Possehl-style compilation tables run ~2.9% higher
  (5730-adjusted). **Never mix the two in one ingestion.**
- ⚠ **PRL (Chemistry) confusable** — see the note under the PRL table.
- ⚠ **OCR discipline** — scanned page images only; double-entry verification
  against the source image is mandatory (Amendment 1 §4), not optional.
- ⚠ **Aggregators are exhausted and measured.** NERD + CalPal contributed 5
  dates and 0 segments against our corpus; XRONOS had already absorbed both
  for this box, and the XRONOS authors state South Asia has "practically no
  systematically compiled dates." **There is no supplementary CSV waiting.
  The gap lives in printed date lists.**
- ⚠ **Kanmer acquisition history** (resolved, kept as a mirror-hunting
  precedent): *Radiocarbon* 55(1), 2013, DOI 10.2458/azu_js_rc.v55i1.15969 —
  Cambridge gates it despite being pre-2016 (Arizona-era licensing), the
  Arizona OJS galley was removed, and the first libgen mirror served a
  corrupt/empty PDF. A different mirror worked; the PDF is now at
  `data/datelists/Kanmer_2013.pdf`.

---

## 5. Tier 3 — ingestion rules (Amendment 1, binding)

1. Every extracted date carries **source + page/entry** and is verified
   against the page image before entering the corpus (double-entry: OCR
   pass + independent check pass).
2. Schema = `sites_pipeline.py` input: lab code, BP, error, material,
   site, coordinates, source. Coordinates will often need gazetteer
   matching (IAR + site reports are the coordinate authorities).
3. Carbonate and other non-standard materials get a flag column; marine
   samples route through Marine20 + nearest ΔR as registered (Zazzo 2016
   ΔR supersedes the generic MRD point for Oman **only in exploratory
   sensitivity work** — the frozen rule pins calib.org MRD).
4. **Counting is free.** Counting events, segments, clusters and distances
   costs nothing and may be done at any time. What may never happen outside
   a sealed registration's one-shot is **any statistic on real
   site-vs-predictor data** — no exploratory correlation, no ranking of
   targets by predictor value, no peeking, by anyone, ever.
   - **v3 trigger**: the event test runs ONCE, at **≥ 50 unspent events
     @ r30**, after seal. Current count: **35**. No intermediate runs.
   - **v2 trigger (frozen, independent)**: the v2 test re-arms ONCE at
     **≥ 65 site-hosting segments @ 30 km**. Current count: **23**.
5. Contribution path: once verified, the digitised corpus goes upstream to
   XRONOS (they accept submissions; their 2025 paper names South Asia as
   their acknowledged gap).

---

## 6. Ceiling estimate, in events

35 held · **50 needed** · gap ~15.

| bucket | plausible new events @ r30 |
|---|---|
| Band A free downloads (Sengupta S4, UCLA/Balakot, Kalba 4, Ancient India) | **+3 to +5** |
| Band B free-but-neutral (Ras al-Hadd, Makran inland, Nal) | **+0 to +1** effective |
| Possehl 1994, if it can be obtained at all | **+2 to +5** |
| Gulf monographs (Qala'at al-Bahrain, Failaka, Umm an-Nar island) | **+2 to +3** |
| Coastal Makran (Sotka-koh, Sutkagen-dor), if published dates exist | **+0 to +2** |
| Remaining Gujarat channels (Kuntasi, Padri, Desalpur, Nageshwar) | **+1 to +3** |
| Coordinate re-derivation applied corpus-wide under a declared rule | **−1 to +2** |
| **realistic total** | **~42 to 52 events** |

So **50 is reachable, but not comfortably, and not from free downloads
alone.** The free tier gets us to roughly 40. Crossing 50 depends on either
Possehl 1994 (still unobtainable) or a productive sweep of the Gulf
monographs plus two or three of the marginal Gujarat coastal sites landing
inside r30 once real coordinates are used.

That is a materially better position than the v2 hunt, which needed 42 more
segments against a print record that had already been shown to yield ~2. The
v3 gap is 15 events against a list where four separate free downloads are
each worth one.

If the published record still tops out short, the registered alternatives
are unchanged: wait for the record to grow (Kotada Bhadli 2026, XRONOS
contributions including our own), seal with the claim scope honestly
restricted to large effects (eAUC ≥ 0.80, stated verbatim as a deliberate
retreat), or run experiment two (Ubaid window, PMIP4-corrected forcing)
whose coastal record is denser.
