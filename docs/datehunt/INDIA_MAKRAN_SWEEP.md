---
created: 2026-08-13
status: closed
tags: [seafaring-map, data-hunt, gujarat, makran, D1, D2, D3, B3, C5, C8, negative-result]
purpose: Triage record for the India/Makran pile swept 2026-08-13 — what each document is, what it contains, and which frozen hunt-list target it discharges. Staging file: data/datelists/candidates_india_makran.json.
---

# India / Makran sweep — Nageshwar, Padri, Kotada Bhadli and the Kech-Makran finding aid

**Result in one line: zero radiocarbon dates across all seven documents.
Nageshwar and Padri are both confirmed *never dated* in their own excavation
publications, and the French Kech-Makran mission's own words place
Sotka-koh and Sutkagen-dor on typology alone.**

Nothing was ingested; `data/sites.json` was not touched. The staging file
`data/datelists/candidates_india_makran.json` carries an empty `candidates`
array and a full per-document negative provenance record, so the negative is
auditable rather than merely asserted.

Every negative below is a **read** negative. Born-digital documents were
parsed with `pdftotext -layout` and grepped for BP ages, `±` age patterns and
the lab-code families (PRL, TF, Beta, OxA, GrN, LTL, Ly, Gif, Poz, UCLA, MC,
Lv). Scanned documents with no or poor text layer were rendered to PNG and
read as images — in particular Shinde 1992, which has **no text layer at all**
and would have parsed as a false zero.

## The headline: two empty segments stay empty

Neither of the two cleanest opportunities on the board survives contact with
its own source document.

**Nageshwar (target D2, segment 96 @ 6.2 km, empty).** Bhan & Kenoyer 1984 is
the excavation publication, and it contains no radiocarbon date and no lab
code of any kind. The site's Mature Harappan attribution rests on a stated
*extrapolation*: journal p. 69 dates the phase "from about 2450 B.C. to 1900
B.C. at the site of Lothal (Rao, 1979: 43-45)" and adds that "These dates are
based on extrapolations made from C-14 dates from both Rangpur and [Lothal]".
The near-empty pages of the scan were checked as images to rule out an
un-OCR'd table; they are pottery and shell-waster plates.

The document is not worthless, though: it prints a coordinate. Journal p. 67
gives the site as "on the edge of a fresh water reservoir called Bhimgaja
Talao, (22 20' North Lat., 69 6' East Long.)" — recorded verbatim in the
staging file, degree symbols absent in the scan. It also states the site sits
about 8 km from both Poshetra and Pindara Bays today, with the authors
arguing for a former marine incursion. That is a coordinate-authority input
for whenever a Nageshwar date is eventually found; it is not a date.

**Padri (target D3, segment 77 @ 27.6 km).** Shinde 1992 likewise carries no
radiocarbon. Its section "The chronology of Padri" (journal p. 58) concludes
"On the basis of a ceramic assemblage which is similar to that of Rojdi B and
Kuntasi, Padri can be tentatively dated to 2200-1900 B.C." The chronological
chart on the same page is a four-row cultural-phase scheme in calendar B.C.,
with no lab codes, no BP ages and no errors. The excavation ran February-March
1991 and the paper appeared in 1992; on internal evidence nothing had been
run at press time. No coordinates are printed — location is given only by a
whole-degree graticule map (Fig. 1, journal p. 56), which is not usable as a
coordinate authority.

**Both derived calendar ranges must be kept out of the corpus.** A ceramic
cross-date to Lothal or to Rojdi B is not an event and carries none of the
uncertainty structure the window test consumes.

## Per-document disposition

### 1. `3070912-Kenoyer1984-Nageshwar-...pdf` — **ZERO** — advances D2 to a hard negative

Bhan, K. & Kenoyer, J.M. (1984), "Nageswara: a Mature Harappan shell working
site on the Gulf of Kutch, Gujarat", *Journal of the Oriental Institute*
(Baroda) 34(1-2): 67-80. Scanned, Acrobat Paper Capture OCR, quality poor to
fair; figure plates image-verified. No date, no lab code. Printed coordinate
recovered (above). **Disposition: obtained-and-yielded-zero-events.**

This does not kill D2 as a target — it kills this route to it. The question
"did any ¹⁴C ever get published for Nageshwar?" is now narrowed: not in the
excavation publication, so the remaining routes are the IAR notices for the
Baroda seasons and the PRL date lists in *Radiocarbon* indexed by lab code
rather than site name.

### 2. `shinde1992.pdf` — **ZERO** — advances D3

Shinde, V. (1992), "Padri and the Indus civilization", *South Asian Studies*
8(1): 55-66. Scanned page images inside an iText wrapper, **no text layer**;
read as rendered images. No date, no lab code, no radiocarbon reference in
the bibliography. **Disposition: obtained-and-yielded-zero-events.**

### 3. `Chakraborty_et_al-2020-Scientific_Reports1.pdf` — **ZERO** — does NOT discharge D1

This is **not** the Gujarat Bayesian/AMS paper. It is a compound-specific
isotope study of lipid residues in 59 sherds from Kotada Bhadli — the
earliest direct evidence of dairy processing in South Asia — and it publishes
no radiocarbon at all. Its supplementary tables S1 and S2 are lipid and
isotope data.

Its chronological statement is second-hand and worth chasing: journal p. 3,
"the recent AMS dates suggest that it was occupied between 2300 and 1950
BCE", cited to references 55 and 56. It prints the site as "Kotada Bhadli
(23°20′N; 69°25′E), Nakhatrana Taluka, District Kachchh, Gujarat".
**Disposition: obtained-and-yielded-zero-events; D1 remains open.**

### 4. `[Paléorient 30(2)] Besenval & Didier 2004` — **ZERO dates, but the finding aid worked** — B3 discharged, C5 sharply advanced

Besenval, R. & Didier, A. (2004), "Peuplement protohistorique du Kech-Makran
au 3e millénaire av. J.-C.: l'assemblage céramique de la période IIIc sur le
site de Miri Qalat", *Paléorient* 30(2): 159-178.

The paper carries no absolute dates and says so: "**Dans l'attente de
datations carbone 14** qui permettront d'étayer et peut-être de recentrer ces
contacts…". Its period ranges (IIIa c. 3000 B.C., IIIb 2800-2600 B.C., IIIc
to c. 2500 B.C.) are cited to Besenval's earlier chronology papers, not
derived here.

**The C5-relevant sentence, and it is a negative one.** The paper's only
mention of the two coastal targets reads: "les autres sites Indus identifiés
au Makran pakistanais pour la même période, tels que **Sotka-Koh** ou
**Sutkagen-Dor**, présentent un assemblage de matériel exclusivement
harappéen". That is a typological attribution. Neither site is given a date,
a lab code, or a citation to a date anywhere in the paper or its
bibliography.

The structural point this exposes is worth stating plainly, because it
reframes C5: **the French mission's Makran chronology is built entirely at
inland Kech-valley sites** — Miri Qalat and Shahi-Tump — and the coastal
Harappan outposts hang off it by ceramic cross-reference. Shahi-Tump is
already logged in DATA_HUNT as 87 km inland and worth zero events; Miri Qalat
is in the same valley. So even a complete recovery of the Besenval chronology
series would buy the coastal segments nothing directly. **Disposition: B3
obtained-and-yielded-zero-events, finding-aid function fulfilled.**

### 5-7. The three Paléorient files — **ZERO each**

These are single-article Persée offprints, not full issues (15, 24 and 23
pages), so the TOC-first discipline was unnecessary; each was parsed whole
and grepped.

- **2016, 42(1)** — Shirazi, "The petroglyphs of the Kajou Valley, Makran,
  Iran". Rock art, inland Iranian Makran, dated by stylistic comparison. No
  BP age, no `±` age, no lab code, no occurrence of "radiocarbon".
- **2017, 43(1)** — Mutin, Minc, Lamberg-Karlovsky & Tosi, "Regional and
  long-distance exchange of an emblematic 'prestige' ceramic in the
  Indo-Iranian Borderlands. Results of Neutron Activation Analysis", pp.
  141-162. Compositional study, ceramic-relative chronology. Same nil return.
- **2018, 44(1)** — Heydari, Desset & Vidale, "Bronze Age glyptics of Eastern
  Jazmurian, Iran", pp. 133-153. Unprovenanced glyptic; the paper's single
  use of "radiocarbon" is the admission that the assemblage lacks
  "radiocarbon dates or any reliable stratigraphic information". Inland
  Jazmurian, outside the coastal window regardless.

### 8. `[JAOS 111(1)] Fairservis review of Possehl & Raval, Rojdi` — **ZERO** — discharges C8

The review quotes no numbers. Its one radiocarbon sentence (journal p. 109)
is qualitative: "Radiocarbon dates for the Sorath Harappan fall into the
middle of the 3rd millennium B.C., which accords with the dates for the Sindi
Harappan." Rojdi is in any case 105.8 km from the paleo coast (clusters
143/145) and worth zero events at every radius. **Disposition: C8
documented-zero-by-geography-and-content.**

## Chase leads

Ranked by what they could actually buy.

1. **Chakraborty, K.S. (2019),** *Subsistence-Based Economy and the Regional
   Interaction Processes of the Indus Civilization Borderland in Kachchh,
   Gujarat: A Bio-Molecular Perspective*, PhD thesis, University of Toronto.
   This is reference 55 — one of the two sources of the "recent AMS dates"
   for Kotada Bhadli. University of Toronto theses are deposited open-access
   in TSpace, so this is a free, same-evening acquisition. A thesis of this
   kind normally prints the full AMS table with lab codes. **Best lead in the
   pile.**
2. **Shirvalkar, P. & Rawat, Y.S. (2012),** "Excavation at Kotada Bhadli,
   District Kachchh, Gujarat: a preliminary report", *Puratattva* 42:
   182-201. Reference 56, the other AMS source. *Puratattva* circulates
   freely per the hunt brief. Caveat on both: Kotada Bhadli at 23°20′N
   69°25′E is inland Nakhatrana; check its distance to the paleo coast
   **before** spending effort, since it may land in Kanmer/Surkotada
   territory and buy zero events.
3. **Besenval & Sanlaville (1990),** "Cartography of Ancient Settlements in
   Central and Southern Pakistani Makran. New Data", *Mesopotamia* 25:
   79-146. Not a date source, but the mission's own site cartography — the
   plausible coordinate authority for Sotka-koh and Sutkagen-dor if dates for
   them ever surface.
4. **Dales, G.F. (1962),** "Harappan Outposts on the Makran Coast",
   *Antiquity* 36: 86-92. Note the citation: the hunt brief points at
   *Expedition* magazine, but Besenval & Didier cite the *Antiquity* paper.
   Worth checking both; on the C5 reasoning above, expect survey description
   rather than dates.
5. **The Besenval chronology series** — 1994 (SAA 1993: 81-91), 1997a (SAA
   1995: 199-216), 2000 (SAA 1997: 161-188), and "Chronology of Prehistoric
   Kech-Makran" (SAA 2001, *à paraître* as of 2004). These hold the real
   Makran ¹⁴C, but for **Miri Qalat and Shahi-Tump** — both inland, both
   worth zero events. Corpus value only; do not spend the gap-closing effort
   here.

## What this pile changes

The Makran/Las Bela/Indus-delta hole in the record — segments ~140 to ~200,
zero events, the largest hole on the map — is now better understood rather
than smaller. It is not a hole because the literature is hard to obtain. It
is a hole because **the coastal sites were never dated**: Sotka-koh and
Sutkagen-dor hang on typology, Nageshwar hangs on Lothal, Padri hangs on
Rojdi B. Four documents in this pile independently confirm the same pattern.

That should temper the expected yield of the remaining Makran targets, and it
raises the relative value of the Kotada Bhadli AMS trail (leads 1 and 2),
which is the only place in this pile where real, unpublished-to-us lab codes
are known to exist.
