---
created: 2026-08-13
status: closed
tags: [seafaring-map, data-hunt, gulf, bahrain, qalaat, barbar, failaka, C2, C4, positive-result, marine-reservoir]
purpose: Extraction record for Højlund & Andersen 1994, *Qala'at al-Bahrain* vol. 1 — the volume's single radiocarbon table (fig. 714), all 11 determinations, their recalibration, and what they do to the segment-11 cap headroom. Staging file: data/datelists/candidates_qalaat_v1.json.
---

# Qala'at al-Bahrain vol. 1 — the C14 table

**Result in one line: target C2 discharged POSITIVE. Eleven radiocarbon
determinations recovered from one table, ten of them new to the corpus,
seven of them from Qala'at al-Bahrain itself — a site the corpus does not
currently contain at all. Nine of the eleven are in-window under the
registered HPD-intersect criterion. The one slot of cap headroom on
segment 11 can be filled.**

Nothing was ingested; `data/sites.json` was not touched.

## Identification

Højlund, F. & Andersen, H. H. 1994, *Qala'at al-Bahrain. Volume 1: The
Northern City Wall and the Islamic Fortress*. Jutland Archaeological
Society Publications 30:1, Aarhus. ISBN 87-7288-574-2. Published by the
Jutland Archaeological Society and the Carlsberg Foundation.

The file (`~/Downloads/seafarers-fresh-research/HjlundAndersen_Qalaat_al-Bahrain_1-1.pdf`,
271 MB, 534 pages) is an Adobe image-conversion scan with **no text
layer** — `pdftotext` returns 20 bytes for the first twenty pages. There
is no `tesseract` on this machine, so the volume was OCRed in full using
a purpose-built Swift/Vision command-line tool (Apple's on-device
`VNRecognizeTextRequest`), 534 pages at 150 dpi greyscale. That gave a
grep-able full text of the book for the cost of local compute rather than
534 image reads. The tool and the OCR corpus live in this session's
scratchpad; the table itself was then verified against a 260 dpi render
of the page, because OCR scrambled the column alignment of a ruled table.

## Where the dates live

**Printed p. 174 = PDF p. 175.** A short section headed *"C14 datings"*
closing the Barbar-pottery chronology discussion in chapter 5, plus
**fig. 714**, captioned *"List of C14 dates from 3rd–2nd millennium BC
Failaka and Bahrain. Calibrated after Pearson & Stuiver 1993."*

**This is the only radiocarbon table in the volume.** The table of
contents lists no chronology appendix and no radiocarbon appendix — the
back matter runs Summary and conclusions (p. 463), Contributors,
Bibliography, and an appendix of sections and plans. A full-volume grep
of the OCR for `radiocarbon|C14|C-14|kulstof` and for lab-code patterns
(`K-\d{3,4}`, `AAR-`, `BM-`, `OxA-`, `Har-`, `TF-`) returns exactly five
pages: p. 70 and p. 476 are prose mentions with no numbers, pp. 489–490
are the bibliography (Pearson & Stuiver 1993; Reade & Burleigh 1978), and
p. 174 is the table. Nothing hides in the animal-bone, shell, or
plant-remains chapters.

The volume's own account of the sampling, worth recording because it
explains the material composition of the table:

> Only one C14 dating has till now been published from Qala'at
> al-Bahrain, namely K-827 from the Kassite storeroom in Excavation 519.
> A number of carbon samples from Excavation 520 were examined by the
> Copenhagen laboratory in the early 1960s, but they were all contaminated
> by bitumen. A number of samples of animal bones turned out not to
> contain any collagen, so a last attempt was made by trying to date
> shells.

That is why five of the seven Qala'at determinations are on **marine
shell** — charcoal and bone had both failed. Calibration was carried out
by K. Lund Rasmussen at the National Museum's C-14 laboratory (fn. 18);
the two Failaka entries were supplied by P. Kjærum (fn. 17).

## The table (fig. 714, printed p. 174)

Transcribed from the 260 dpi render. "Printed cal." reproduces the
volume's own two calibration columns.

| Lab | Site / context | Period | Material | ¹⁴C BP ±1σ | Printed cal. | Printed cal. ±1σ |
|---|---|---|---|---|---|---|
| AAR-1132 | Qala'at al-Bahrain 520, City Wall II | IIIb? | charred date stone | 3030 ± 80 | 1260 BC | 1400–1130 BC |
| K-827 | Qala'at al-Bahrain 519, storeroom | IIIb | charred date stones | 3130 ± 110 | 1410 BC | 1510–1260 BC |
| K-4121 | Failaka Tell F6, Trench N2 level 1.61, period 1/2 | IIb–c | charred date stones | 3490 ± 50 | 1860–1770 BC | 1880–1740 BC |
| K-5152 | Failaka Tell F6, Trench D2 level ?, period 1? | IIb? | charred wood and date stone | 3570 ± 60 | 1890 BC | 1970–1780 BC |
| K-1576 | Barbar Temple II, basin | IIb | wood | 3600 ± 100 | 1940 BC | 2120–1780 BC |
| K-1575 | Barbar Temple II, fire layer | IIb | date-palm wood | 3630 ± 100 | 1970 BC | 2140–1790 BC |
| K-5966 | Qala'at al-Bahrain 520, inside pithos plan 3:11b | IIc | shells | 3650 ± 60 | 2020–1980 BC | 2130–1920 BC |
| K-5965 | Qala'at al-Bahrain 520, Trench A level 10 | IIb | shells | 3610 ± 105 | 1940 BC | 2130–1780 BC |
| K-5964 | Qala'at al-Bahrain 520, Trench B level 20 | IIa | shells | 3810 ± 85 | 2270–2200 BC | 2400–2050 BC |
| K-5962 | Qala'at al-Bahrain 520, Trench B level 21Y | IIa | shells | 3780 ± 85 | 2190–2150 BC | 2320–2040 BC |
| K-5963 | Qala'at al-Bahrain 520, Trench D level 19 | IIa | shells | 3780 ± 85 | 2190–2150 BC | 2320–2040 BC |

Seven determinations are from Qala'at al-Bahrain (Excavations 519 and 520
on the same tell), two from the Barbar Temple, two from Failaka Tell F6.

**Half-life basis is not stated anywhere in the volume.** Copenhagen
K-series conventional ages are on the 5568 half-life by standard lab
practice; AAR-1132 is an Aarhus AMS run. Recorded as an assumption, not a
printed fact.

Six of the eleven are **released here for the first time**: AAR-1132,
K-5152, and the five shell runs K-5962 to K-5966. K-827, K-4121, K-1575
and K-1576 were already published.

## Marine reservoir — the load-bearing caveat

Højlund calibrated the five shell dates on **Pearson & Stuiver 1993, the
terrestrial bidecadal curve, with no marine reservoir correction at all**.
The printed cal. columns for K-5962 to K-5966 are therefore too old by
roughly the Gulf reservoir age.

Recalibrated in this pass with `calibrate_c14.py` — Marine20 plus
ΔR = 46 ± 53 from the nearest Marine Reservoir Database point ("Dohar,
Qatar", *Pinctada*, Southon et al. 2002, ~136 km away, from
`data/sites_raw/mrd_deltar.json`) — the shell dates move about 400–500
years younger than the volume prints. This does not, in the event, cost
us the events, but it changes what the site's chronology looks like and it
must not be silently inherited from the book.

It also quietly vindicates Højlund's own instinct. He flags the three
period-IIa shell dates as "100–220 years older than that suggested by the
comparative chronology" and says they "will currently be treated with
reservation" (printed p. 174). The reservation is correct, and the reason
is the reservoir effect he did not correct for.

## In-window assessment (95% HPD ∩ 5500–3500 cal BP)

| Lab | Curve | 95% HPD cal BP | In window |
|---|---|---|---|
| AAR-1132 | IntCal20 | 2996–3393 (+ 2969–2978) | **no** |
| K-827 | IntCal20 | 3056–3572 (+ two slivers below) | **yes, marginally** |
| K-4121 | IntCal20 | 3633–3894 (+ 3593–3600) | yes |
| K-5152 | IntCal20 | 3694–3990; 4041–4076 | yes |
| K-1576 | IntCal20 | 3637–4156; 4203–4227 | yes |
| K-1575 | IntCal20 | 3690–4187; 4194–4236 | yes |
| K-5966 | Marine20 + ΔR | 3095–3567 | **yes, marginally** |
| K-5965 | Marine20 + ΔR | 2955–3595 | **yes, marginally** |
| K-5964 | Marine20 + ΔR | 3265–3821 | yes |
| K-5962 | Marine20 + ΔR | 3227–3790 | yes |
| K-5963 | Marine20 + ΔR | 3227–3790 | yes |

**Nine of eleven in-window; only AAR-1132 falls clear of it.**

Two flags on that count:

**K-827 is not out of window under the registered criterion.**
`GULF_SWEEP.md` recorded it as out, on a point-estimate reading of Bibby's
printed "1180 B.C. ± 110". With the lab-reported 3130 ± 110 BP now in hand
from this volume, the 95% HPD runs to 3572 cal BP and clips the window
edge. Under the pre-registered *HPD-intersects* rule it qualifies. It is
a boundary case that turns entirely on the tail, and it is moot for event
counting — K-827 sits on the same tell as five stronger dates — but the
GULF_SWEEP verdict should be corrected rather than left standing.

**The two marginal shell dates are ΔR-sensitive.** Under the ΔR + 1σ
sensitivity run (ΔR = 99), K-5966 drops out of the window. K-5965 and the
three period-IIa runs survive both sensitivity arms. Since the site's
in-window status rests on the period-IIa dates, which are robust, this
does not threaten the event.

## Duplicate check against the corpus

Every one of the eleven lab codes was grepped across `data/`. Result:
**ten are absent from the corpus entirely.** K-827 is the sole exception
and is already staged (not ingested) in
`data/datelists/candidates_gulf_kuml.json`; it must not be counted twice.

Apparent hits on K-5152, K-5965 and K-5966 in
`data/sites_raw/xronos_data_2025-02-11.csv` are **substring false
positives** — `ZK-5152` (Wangchenggang, China), `GaK-5965` and `GaK-5966`
(Aragon 1, Chile). Nothing Bahraini.

The corpus's entire Bahrain holding is five Oxford runs at Saar:
OxA-5913, and OxA-8275 to OxA-8278. These form clusters 45 ("Saar",
26.19588/50.48809, 4 dates) and 46 ("Ancient Saar", 26.18767/50.49921,
1 date). **Qala'at al-Bahrain is not in the corpus, in any form.** Nor is
the Barbar Temple. Nor is Failaka Tell F6.

## What this does to C2 and the segment-11 headroom

Segment 11 currently holds two events — clusters 45 and 46, both Saar —
against a cap of 3. One slot.

Qala'at al-Bahrain is a **new site**, roughly 5.3 km north-east of the
Saar cluster on the north shore of Bahrain, carrying six in-window
determinations of its own (K-827 plus the five shells). It is not a
re-run of anything already counted. That is the slot filled: **+1 event
weight on segment 11**, and segment 11 goes to cap.

Two consequences follow that the ingest pass has to decide, not this one:

**Barbar Temple competes for the same slot.** K-1575 and K-1576 are
in-window, unambiguously terrestrial (wood and date-palm wood), and
tighter than the shell dates. Barbar sits ~4.4 km west-south-west of
Qala'at and ~4.0 km north of Saar. Whether it clusters separately, and
whether it lands on segment 11, decides whether we are choosing between
Barbar and Qala'at for one slot or whether one of them merges into an
existing cluster. If the cap forces a choice, **Qala'at is the stronger
candidate** — more dates, a genuine coastal tell with a harbour, and the
site the hunt list actually names — but Barbar's dates are cleaner
material.

**Failaka Tell F6 is off this segment entirely.** K-4121 (3490 ± 50) and
K-5152 (3570 ± 60) are both in-window and both terrestrial, at a Kuwaiti
island site that `GULF_SWEEP.md` puts on segment 2. They are an
unexpected bonus from a Bahrain-targeted read, and they should be
assessed against segment 2's own cap independently.

**No coordinates are printed anywhere in the volume.** The staged file
carries conventional gazetteer values at authority tier (c) for all three
sites — Qala'at 26.2333/50.5206, Barbar 26.2308/50.4767, Failaka F6
29.4433/48.3350 — and every one of them needs a coordinate-authority pass
before ingest. The Barbar and Failaka values in particular are low
confidence.

## Disposition

| Target | Verdict |
|---|---|
| **C2 — Qala'at al-Bahrain vol. 1** | **obtained-and-yielded-events. Discharged POSITIVE: 11 determinations, 10 new, 9 in-window, +1 event available on seg 11.** |
| C4 — Gulf K-series | Materially advanced. Seven new Copenhagen K-codes recovered without ever finding the *Radiocarbon* K-list: K-1575, K-1576, K-4121, K-5152, K-5962, K-5963, K-5964, K-5965, K-5966. The K-XI hunt is no longer the only route to the Bahrain dates, and for Qala'at it is now redundant. |
| — Barbar Temple | New site, 2 in-window terrestrial dates, staged. |
| — Failaka Tell F6 | New site, 2 in-window terrestrial dates, staged; seg 2, outside the C2 question. |

Staging file: `data/datelists/candidates_qalaat_v1.json` (`ingested: false`).
