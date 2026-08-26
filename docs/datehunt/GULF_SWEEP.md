---
created: 2026-08-13
status: closed
tags: [seafaring-map, data-hunt, gulf, kuml, danish, C4, C2, negative-result]
purpose: Triage record for the Danish/Kuml + Bibby pile swept 2026-08-13 — what each document is, what it contains, and which frozen hunt-list target it discharges. Staging file: data/datelists/candidates_gulf_kuml.json.
---

# Gulf sweep — the Kuml pile and *Looking for Dilmun*

**Result in one line: one lab code recovered (K-827, Qala'at al-Bahrain,
out of window), zero events, and the "*Kuml* sweep" route of target C4 is
now dead by inspection.**

Seven documents in `~/Downloads/seafarers-fresh-research/`. Nothing was
ingested; `data/sites.json` was not touched. The single date is staged in
`data/datelists/candidates_gulf_kuml.json`.

## Per-document disposition

### 1. `lhilmar,+7.+Bahrain.pdf` — **ZERO**

*Kuml* 1954, pp. 92–105. P. V. Glob, "Bahrain — øen med de hundredtusinde
gravhøje" ("Bahrain — the island of the hundred thousand burial mounds"),
with an English summary. 18 pages, no text layer; read as rendered images.

A survey and history article: the island's mound fields, the 1878–79
Durand inscription, Mackay's 1925 work, the founding of the Danish
expedition, and Glob's argument for Bahrain as Dilmun. Dated by pottery
typology and by Mesopotamian synchronism only. No table, no lab code, no
occurrence of *kulstof*. The 1954 season predates any C-14 submission by
the expedition.

### 2. `lhilmar,+7.+Udgravninger+på+Bahrain…2.+udgravningskampagne.pdf` — **ZERO**

*Kuml* 1955, pp. 178–193. P. V. Glob, the Danish Archaeological Bahrain
Expedition's **second** excavation campaign (May 1954), mostly the Barbar
temple sequence (Temples I–III) plus Qala'at al-Bahrain soundings. 20
pages, no text layer.

Entirely typological chronology — the Danish text dates Barbar "omkring år
3000" by comparison with Ur and Mesopotamian material, and the English
summary reasons from copper strips, stamp seals and pottery. Endnotes are
bibliographic. No C-14 anywhere.

### 3. `erasmussen,+13.+Nye+møntfund+fra+Failaka.pdf` — **ZERO** (as predicted)

*Kuml* 1979 (published 1980), pp. 219–236. **Otto Mørkholm**, "Nye
møntfund fra Failaka" — the 1961 hoard and single finds of Seleucid silver
from Failaka (Seleukos II, Antiochos III, Gerrha, Abyatha), 3rd–2nd century
BC. Numismatics only; no radiocarbon, and the whole subject sits ~1500
years below the window. Triaged in one pass.

### 4. `Looking for Dilmun{Geoffrey Bibby}{106786060} libgen.li.pdf` — **ONE lab code, out of window**

Bibby 1969, 458 pp., **full native text layer** — so it was grepped rather
than read. The index carries exactly one radiocarbon entry
("radiocarbon dating, 346"), and a full-text search for `carbon-14`,
`radiocarbon`, `K-nnn`, `laboratory` and error-bar phrasings confirms the
book contains exactly two radiocarbon passages:

- **printed p. 346 (PDF p. 402)** — **K-827**, Copenhagen: carbonized date
  pits from the burnt floor of the "Kassite" storehouse at Qala'at
  al-Bahrain, printed as **"1180 B.C., with a possible error of 110 years"**.
  No BP value, no half-life statement. If read as an uncalibrated
  5568-basis age that is ~3130 ± 110 BP → roughly 3450–3150 cal BP,
  **below the 5500–3500 cal BP window**. Staged with a low usability
  confidence note.
- **printed p. 181 (PDF p. ~237)** — three samples from the burnt fall of
  City I, bitumen-contaminated, returning 19,000–36,000 years and rejected
  by the excavators. No lab numbers. Recorded in the staging file only so
  nobody chases them again.

The user's earlier read was right: there is no appendix and no date table.
Bibby quotes lab numbers the way a memoirist does — once.

### 5. `18010-27591-1-PB.pdf` — **ZERO for the Gulf**

Not Kuml. This is the **complete issue of *Radiocarbon* 23(1), 1981**
(181 pp.): date lists ANU VIII, BM XII, USGS Denver III, IRPA VII, **PRL
IV**, Pretoria II, Cambridge XV, Saskatchewan IX, Miami XX, Wisconsin
XVIII. Full text layer, grepped for Bahrain / Failaka / Umm an-Nar /
Kuwait / Qatar / Oman / Arabia / Gulf / Makran / Indus: **no Gulf
archaeological samples**. The only Middle Eastern entry is Tell ed-Der,
Iraq (33°05′N 44°14′E) in the BM list — Sippar hinterland, ~500 km from
the coast, zero event value. Its PRL IV section is the article we already
hold as `data/datelists/PRL_IV.pdf`.

### 6. `716-967-1-PB.pdf` — **duplicate of held material**

PRL Radiocarbon Date List **IV** (Agrawal, Krishnamurthy, Kusumgar & Pant,
*Radiocarbon* 23(1), 1981, 38–42). Byte-for-content identical to
`data/datelists/PRL_IV.pdf`, already mined in the print harvest (commit
`65cc36b`). No Gulf content by definition — PRL is an Indian lab.

### 7. `895-1146-1-PB.pdf` — **duplicate of held material**

PRL Radiocarbon Date List **V** (Agrawal, Krishnamurthy & Kusumgar,
*Radiocarbon* 27(1), 1985, 95–110) = `data/datelists/PRL_V.pdf`, likewise
already harvested. Its only "Arabian" content is a series of Arabian Sea
box-core marine sediments — oceanographic, not archaeological.

## What this does to the hunt list

**C4 — the Gulf K-series.** The brief listed three surviving routes after
Copenhagen I–X swept negative: the unswept K-lists VIII and XI, a *Kuml*
sweep, and Bibby. Two of those three are now closed:

- ***Kuml* sweep — DISPOSITION: obtained-and-yielded-zero-events.** The two
  Glob expedition reports in the pile (1954, 1955) are from the campaigns
  *before* the expedition submitted anything to the Copenhagen laboratory,
  and they date by typology throughout. The premise that "a date table in a
  Kuml report is exactly the kind of thing the K-lists missed" is not
  supported for the early volumes. If the *Kuml* route is worth another
  hour, it is only for the **later** volumes (1963–1972), where Glob's and
  Bibby's Failaka and Umm an-Nar reports could post-date the K-runs — but
  note that the K-numbers Bibby quotes (K-827) fall in an accession range
  the Copenhagen lists should already cover, which is an argument that the
  right target is **K-list VIII / XI**, not more *Kuml*.
- **Bibby — DISPOSITION: obtained-and-yielded-zero-events.** One lab code,
  out of window, at a cluster we already hold.
- **K-lists VIII and XI — still open.** This is now the only live C4 route,
  and K-827's existence is direct evidence that Bahrain samples *are*
  somewhere in the Copenhagen series. VIII ≈ *Radiocarbon* 9 (1967),
  XI ≈ *Radiocarbon* 12 (1970), both free at
  `journals.uair.arizona.edu`.

**C2 — Qala'at al-Bahrain vol. 1 (Højlund & Andersen 1994).** Not advanced,
but sharpened. K-827 confirms the site's dates are Copenhagen K-runs, as
the brief assumed, and gives a concrete lab number to search that volume's
date table against. The seg 11 cap headroom (one slot) remains unspent —
K-827 cannot fill it, being out of window.

**Failaka (seg 2) and Umm an-Nar (seg 374, empty).** Nothing in this pile
touches either. The Failaka document was numismatic; Umm an-Nar is not
mentioned in any of the seven.

## Disposition tracker lines (mirror into HUNT_BRIEF.md / DATA_HUNT.md)

| # | Date | Attempt / result | Disposition |
|---|---|---|---|
| C4 | 2026-08-13 | *Kuml* 1954 + 1955 Glob Bahrain reports read in full (images) — typological dating only, zero C-14 | obtained-and-yielded-zero-events (Kuml route, early volumes) |
| C4 | 2026-08-13 | Bibby, *Looking for Dilmun* — full-text grep; one lab code K-827, ~3130 BP, out of window | obtained-and-yielded-zero-events |
| C4 | 2026-08-13 | *Radiocarbon* 23(1) 1981 complete issue — no Gulf archaeological samples in any of its ten date lists | obtained-and-yielded-zero-events |
| — | 2026-08-13 | *Kuml* 1979 Mørkholm, Failaka coins — Seleucid numismatics | obtained-and-yielded-zero-events |
| — | 2026-08-13 | 716-967 / 895-1146 identified as PRL IV / PRL V, already held and harvested | duplicate, no action |
