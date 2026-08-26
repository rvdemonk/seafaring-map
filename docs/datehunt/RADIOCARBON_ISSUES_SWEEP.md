---
created: 2026-08-13
status: COMPLETE
tags: [seafaring-map, data-hunt, radiocarbon, copenhagen, C4]
purpose: Triage of the four large Radiocarbon journal issues downloaded 2026-08-13. Identifies each volume, enumerates its date lists, records the Gulf/Arabian-Sea sweep result, and resolves the Copenhagen K-series numbering question that target C4 hangs on.
---

# Radiocarbon issues sweep — Vols 9, 11(1), 12(1), 12(2)

**Headline: zero ingestable events. But the sweep kills the K-VIII route as a
phantom and relocates K-XI by six years.**

Staged at `data/datelists/candidates_radiocarbon_issues.json` (empty candidate
array; two documented non-events; one duplicate flagged). `data/sites.json`
untouched.

---

## The series finding (the reason this sweep was worth it)

The hunt brief carried two open C4 routes: *Copenhagen archaeological date list
VIII (~Radiocarbon 9, 1967)* and *list XI (~Radiocarbon 12, 1970)*. Both
estimates are wrong, and in different ways.

**There is no archaeological Copenhagen VIII.** The Copenhagen laboratory did
not run two independently-numbered series — it ran *one* numbering sequence
across both its archaeological date lists and its atmospheric bomb-carbon
lists, and number VIII went to the atmospheric one. Radiocarbon 9 (1967),
p. 246 carries "Copenhagen Radiocarbon Measurements VIII — Geographic
Variations in Atmospheric C14 Activity" (Tauber), opening: *"The following list
covers measurements of bomb-produced C14 in series of cereals and grasses
collected on the northern hemisphere from 1956 through 1966."* The volume's
contents page indexes lab code **K** to that list and nothing else.

The decisive confirmation is in material we already hold. Reading the three
archaeological lists on disk:

| Held file | Actually is |
|---|---|
| `Copenhagen_VII.pdf` | Radiocarbon **8** (1966), p. 213–234 |
| `Copenhagen_IX.pdf` | Radiocarbon **10(2)** (1968), p. 295–327 |
| `Copenhagen_X.pdf` | Radiocarbon **15(1)** (1973), p. 86–112 |

And list X's own back-reference to its predecessors reads: *"previously dated
(R., 1962, v. 4, p. 27-34; 1966, v. 8, p. 213-234; 1968, v. 10, p. 295-327)"* —
that is V, VII, IX. **Tauber skips VIII himself.** He did not consider it part
of the archaeological run.

Consequences:

- **K-VIII: DISCHARGED.** Not "obtained and yielded zero" — it does not exist.
  There is nothing further to look for. Radiocarbon 9 is in hand and its only
  Copenhagen content is bomb carbon.
- **K-XI: still open, but relocated.** The brief put XI at Radiocarbon 12
  (1970). Refuted twice over: neither Radiocarbon 12(1) nor 12(2) contains any
  Copenhagen list at all (the only "K COPENHAGEN" strings in those volumes are
  the laboratory-address directory at the back), and archaeological list **X**
  did not appear until **Radiocarbon 15(1), 1973**. List XI must therefore
  post-date 1973. **Search Radiocarbon volumes 16 onward** — mid-to-late 1970s,
  not 1970.

That last point matters for how the remaining C4 effort is spent: four volumes
of the wrong decade have now been cleared, and the live search window has
moved.

---

## Per-document identification

All four are complete journal issues from the Arizona open archive
(`hdl.handle.net/10150/…`), Apache FOP-generated, with a usable if noisy OCR
text layer. All four were swept by `pdftotext -layout` + regex, with every
non-noise hit opened and read in context.

### `17973-27442-1-PB.pdf` (45 MB, 563 pp) — **Radiocarbon, Volume 9 (1967)**

Nineteen date lists: ANU I, Arizona VII, Bern VI, Groningen VI, Groningen VII,
Hannover IV, Hannover V, GSC VI, IVIC III, **Copenhagen (atmospheric) VIII**,
Kiel II, La Jolla V, Louvain V, RIKEN III, ORINS I, OWU III, Pennsylvania X,
Uppsala VIII, UCLA VI.

**Gulf/Arabian-Sea archaeological finds: ZERO.** The Copenhagen list is the
atmospheric trap (see above). One region-adjacent item, recorded as a non-event:
**K-677, "Karachi 25 N"**, grass from the Karachi Zoological Garden (24° 50′ N,
67° 13′ E) — a bomb-carbon monitoring sample reporting a per-mil enrichment
(220 ± 8), not a BP age. UCLA VI was checked specifically for Dales's Makran and
Las Bela material (Balakot, Sotka-koh, Sutkagen-dor, Allahdino): nothing. Iran
content is Ganj-i-Dareh and Zentral-Elburz, both far inland.

*C4 route: discharges K-VIII permanently.*

### `17976-27455-1-PB.pdf` (21 MB, 255 pp) — **Radiocarbon, Volume 11, No. 1 (1969)**

Ten date lists: Florida State III, GSC VIII, Isotopes VII, Monaco III,
Pennsylvania XI, **Tata Institute VI**, UCLA IX, USGS X, Wisconsin VI,
Smithsonian V.

**Gulf finds: ZERO.** No Copenhagen list in this volume.

**Duplicate flagged:** Tata Institute Radiocarbon Date List VI (Agrawal &
Kusumgar), p. 188–193 — **already held** as `data/datelists/TF_VI.pdf`, same
volume/issue/page range. Re-read for coastal content anyway: the sites are
Chandraketugarh (W Bengal), Chirand (Bihar), Halingali, Terdal and Hallur
(Karnataka), Kayatha (Madhya Pradesh), Kalibangan (Rajasthan), Langhnaj (inland
northern Gujarat), Tripuri and Tekkalakota, plus an atmospheric CO₂ bomb-carbon
sub-series. Not one coastal site; no Harappan port. Nothing here touches any
open segment.

UCLA IX likewise carries no South Asian coastal material.

### `17979-27466-1-PB.pdf` (30 MB, 353 pp) — **Radiocarbon, Volume 12, No. 1 (1970)**

Thirteen date lists: ANU IV, Bonn, Freiberg I, GSC IX, Isotopes VIII,
Leningrad (Dolukhanov, Romanova & Semyontsov), Michigan XIII, Tartu IV,
Trondheim V, Uppsala X, Belfast I, Belfast II, Vienna Radium Institute I.

**Gulf finds: ZERO. No Copenhagen list.** The nearest approach to the region is
Khorramabad, Iran (33° 31′ N, 48° 20′ E) in Isotopes VIII — Zagros highlands,
some 800 km from any coast.

### `17980-27470-1-PB.pdf` (27 MB, 330 pp) — **Radiocarbon, Volume 12, No. 2 (1970)**

Seven date lists: Algiers I, Berlin IV, Bern VII, Gif V, Glasgow III,
Groningen IX, plus Iranian entries embedded in the above.

**Gulf archaeological finds: ZERO. No Copenhagen list.** This volume produced
the sweep's only true Gulf-coordinate hit, and it is not archaeological:

> **Hormuz series, Persian Gulf** (Groningen IX, p. 454). Sediment core from
> the Strait of Hormuz, ca. 26° 30′ N, 56° 00′ E; submitted 1965 by D. H. Welte,
> Univ. of Würzburg. Six determinations on paired organic/carbonate fractions:
> GrN-4861 1940 ± 200, GrN-4864 7460 ± 145, GrN-4862 1910 ± 50, GrN-4865
> 7420 ± 65, GrN-4863 8760 ± 100, GrN-4866 12,350 ± 145.

An oceanographic core with no cultural association and no site — ineligible as
an event regardless of window. Recorded for provenance only. Iranian
archaeological content in this volume (Tureng Tepe, Suse, Dinkha Tepe, Ganj
Dareh Tepe) is all interior plateau, hundreds of kilometres inland.

---

## Dedup

No lab code appearing anywhere in these four issues collides with anything in
`data/sites.json`. TF list VI duplicates a held PDF, not a held date.

## Disposition

| # | Date | Attempt / result | Disposition |
|---|---|---|---|
| C4 | 2026-08-13 | Radiocarbon 9 (1967) complete issue, 19 date lists — the only Copenhagen content is the **atmospheric** Measurements VIII (bomb carbon in cereals/grasses). Cross-checked against held Copenhagen VII/IX/X: the two series share one numbering sequence and list X's own back-reference skips VIII. **An archaeological Copenhagen VIII never existed.** | **K-VIII route: DISCHARGED (target does not exist)** |
| C4 | 2026-08-13 | Radiocarbon 12(1) + 12(2) (1970) complete issues, 20 date lists — **no Copenhagen list in either**. Held Copenhagen X = Radiocarbon 15(1), 1973, so XI post-dates 1973. | K-XI **relocated**: search Radiocarbon v.16+ (mid-late 1970s), not v.12. Target open |
| C4 | 2026-08-13 | Radiocarbon 11(1) (1969) complete issue, 10 date lists — no Copenhagen list; zero Gulf samples | obtained-and-yielded-zero-events |
| — | 2026-08-13 | Groningen IX "Hormuz series" (Radiocarbon 12(2) p. 454): six dates from a Strait of Hormuz sediment core. Oceanographic, no site, ineligible | zero |
| — | 2026-08-13 | Tata Institute list VI in Radiocarbon 11(1) = already held as TF_VI.pdf; re-read for coastal content, all sites interior | duplicate / zero |
| D2/D3/C1/C5 | 2026-08-13 | UCLA VI (v.9) and UCLA IX (v.11(1)) swept for Balakot, Allahdino, Sotka-koh, Sutkagen-dor, Nageshwar, Padri, Desalpur, Kuntasi and the wider Gujarat/Makran site list: **no South Asian coastal samples in either** | these lists: obtained-and-yielded-zero-events |
