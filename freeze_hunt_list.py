#!/usr/bin/env python3
"""Referee G10: freeze the Band A-D hunt list into data/hunt_list_at_seal.json.

WHY NOW, NOT AT SEAL. Sec 7.3's underpowered seal opens on either of two
events: the 2027-06-30 date, or exhaustion of the sealed hunt list. Clause 1
froze the list "at seal", which makes the second disjunct unevaluable before
the seal and vacuous after it -- the only reachable route was the date. G10's
remedy is to freeze the list at the close of referee round 2, so exhaustion
becomes an evaluable condition on a fixed object, which is what F14 asked for.

WHAT IS FROZEN. Every Band A-D target in docs/DATA_HUNT.md Sec 3 at the
pinned commit, with the expected yield COPIED VERBATIM from that document
(this script does not re-estimate, re-rank or re-word a yield) and a
disposition drawn from Sec 7.3 clause 2:

  obtained-and-ingested             the source is on disk and its dates are
                                    in data/sites.json
  obtained-and-yielded-zero-events  the source is on disk and bought no event
  documented-unobtainable           >= 3 dated, recorded acquisition attempts
                                    spanning >= 90 days
  open                              none of the above yet -- the target is
                                    live and the list is not exhausted

Sec 7.3 clause 4: exhaustion is reached only when EVERY target carries one of
the three exhaustion dispositions. Clause 3: adding targets is always
permitted; removing one never counts toward exhaustion.

PREDICTOR-FREE. This script opens no predictor vector and computes no
site-vs-predictor quantity. It transcribes a target list.

Output: data/hunt_list_at_seal.json
"""

import hashlib
import json
import subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent
DATA = ROOT / "data"
SOURCE_DOC = ROOT / "docs" / "DATA_HUNT.md"

INGESTED = "obtained-and-ingested"
ZERO = "obtained-and-yielded-zero-events"
UNOBTAINABLE = "documented-unobtainable"
OPEN = "open"

# id, band, target, expected_new_events (verbatim from DATA_HUNT Sec 3),
# effort, disposition, note
TARGETS = [
    ("A1", "A", "Sengupta et al. 2020 (Dholavira) Table S4",
     "+1 event (realized)", "FREE", INGESTED,
     "DONE 2026-08-11. SI docx obtained by Lewis; ingested; +1 event "
     "(seg 126 @ 14.7 km). All 11 dates biogenic carbonates, flagged."),
    ("A2", "A", "Balakot dates via Possehl compilations "
     "(Possehl 1994 or Indus Age: The Beginnings 1999 appendices)",
     "+1-2 via Possehl only (Balakot -> seg ~172 @ ~13 km, empty; "
     "Allahdino -> seg 142 @ 4.8 km, empty)", "CHANNELS", OPEN,
     "Both free routes are dead: UCLA X/XI exclusively North American "
     "(2026-08-11); Harwell II-V contain no Pakistan material, archived at "
     "data/datelists/Harwell_*.pdf as negative-search provenance. The target "
     "itself is NOT exhausted -- it now rides on the C1 carrier, and the "
     "'HAR-1993 = Balakot' secondary citation still needs source re-checking."),
    ("A3", "A", "Kalba -- Lindauer 2017 Table 2",
     "+1 event, +1 weight (realized)", "FREE", INGESTED,
     "DONE 2026-08-11. 43 dates ingested; seg 402 @ 3.9 km, previously "
     "empty; robust at all 9 window x deltaR variants. Residual: Schwall's 47 "
     "dates live in other Schwall papers; low priority, more Kalba dates = +0."),
    ("A4", "A", "Ancient India 18-19 (Rao's Rangpur report; Lal's C-14 "
     "assessment; Gujarat site-list appendix)",
     "+0 events (realized); two assets banked", "FREE / OCR TAX", ZERO,
     "DONE 2026-08-11. 15 of 312 pages rendered. Banked: 33 arcminute "
     "coordinates for coastal Gujarat staged in "
     "data/datelists/candidates_ancient_india_18_19.json (NOT applied -- "
     "one-pass rule), and P-478 Niai Buthi (Las Bela) 3738+-63 BP, in-window "
     "if geography holds but no coordinate printed. The residual scholar "
     "check -- locate Niai Buthi's coordinate -- is recorded here as a "
     "follow-up of an exhausted target, not as a new target; adding it as one "
     "is permitted at any time under Sec 7.3 clause 3."),

    ("B1", "B", "Ras al-Hadd HD-1", "+1 raw, +0 effective weight (realized)",
     "FREE", INGESTED,
     "DONE 2026-08-11. 4 terrestrial AMS dates (fig. 4, no lab accessions -- "
     "dedup watch item in hd1_note). Seg 419 now holds 4 events against a "
     "capped3 cap of 3. The live cap-gaming exhibit for the Sec 7.1 trigger."),
    ("B2", "B", "Shahi-Tump (Makran) excavations + environmental studies "
     "(https://shs.hal.science/halshs-02986876/document)",
     "+0 -- Shahi-Tump and Miri Qalat sit ~87 km inland of the paleo coast",
     "FREE", OPEN, "Corpus value only."),
    ("B3", "B", "Besenval & Didier 2004, Kech-Makran 3rd mill., Paleorient "
     "30(2); Besenval, Miri Qalat preliminary reports (Pakistan Archaeology; "
     "South Asian Archaeology proceedings)",
     "+0 directly, but these are the bibliographic route to the coastal "
     "Makran dates", "FREE / CHANNELS", OPEN,
     "Value is as a finding aid, not as a date source. Check Persee for the "
     "free copy; academia.edu is login-walled."),
    ("B4", "B", "Sohr Damb / Nal dates (Radiocarbon, open archive)",
     "+0 -- inland Balochistan, ~222 km", "FREE", OPEN, "Context only."),
    ("B5", "B", "Birbal Sahni 'Measurements' I-III (Radiocarbon 20/-/24)",
     "+0 expected -- mostly palaeobotanical", "FREE + OCR TAX", OPEN,
     "Low priority; links in the 2026-08-09 agent report."),

    ("C1", "C", "Possehl compilation -- Indus Age: The Beginnings (1999; "
     "Penn Press ISBN 0812234170 / Oxford & IBH; both editions + archive.org "
     "lending)",
     "+2 to +5 -- sole remaining route to Balakot (seg ~172) + Allahdino "
     "(seg 142) + Gujarat coastal residue", "CHANNELS", OPEN,
     "Possehl 1994 (Radiometric Dates...) remains unobtainable. Possehl 2002 "
     "examined 2026-08-11: zero dates, zero coordinates, narrative only, but "
     "it cites Indus Age as its chronology source throughout, confirming the "
     "appendices carry the compilation. The carrier volume itself has not yet "
     "met the >= 3 attempts / >= 90 days test, so this is open, not "
     "documented-unobtainable."),
    ("C2", "C", "Hojlund, F. & Andersen, H. H., Qala'at al-Bahrain vols 1-2, "
     "Jutland Arch. Soc. Publ. 30:1-2, Aarhus 1994/1997",
     "+1 -- Qala'at al-Bahrain -> seg 11 at 6.9 km; seg 11 holds 2 events, "
     "so there is exactly one slot of cap headroom; site absent from the "
     "corpus", "CHANNELS (ResearchGate hosts author copies of vol. 1)", OPEN,
     "Dilmun type-sequence date appendix."),
    ("C3", "C", "Dhavalikar, Raval & Chitalwala 1996, Kuntasi: A Harappan "
     "Emporium on West Coast, Deccan College",
     "+0 to +1 -- downgraded. Kuntasi computes to 32.2 km: outside r30, "
     "inside r50; over a +-0.06 deg box the distance ranges 24.8-40.3 km; "
     "site absent from the corpus", "CHANNELS", OPEN,
     "Get a properly attested Kuntasi coordinate before spending money on "
     "the monograph."),
    ("C4", "C", "Gulf dates in the Copenhagen K-series and its replacements: "
     "K-lists VIII and XI (unswept), then Glob/Bibby primary expedition "
     "literature (Kuml annual, Jutland Arch. Soc. reports, Bibby Looking for "
     "Dilmun) and early Radiocarbon issues 1959-62",
     "+1 to +3 -- Qala'at (seg 11, headroom), Failaka (seg 2, marginal), "
     "Umm an-Nar (seg 374, empty) still live, route now uncertain",
     "FREE once found", OPEN,
     "K-lists I-III examined 2026-08-11: zero Gulf content, grep-verified; "
     "IV-X swept. The 'Gulf dates live in the early volumes' hypothesis is "
     "REFUTED and the Gulf dates may never have entered the numbered "
     "K-series. K-967 Qatar shell excluded on scope; K-971 ingested, corpus "
     "only. Fallback for Failaka: Calvet's TMO volumes on Persee."),
    ("C5", "C", "Coastal Makran: Sotka-koh and Sutkagen-dor (Dales 1962 "
     "Expedition 4(2); Pakistan Archaeology; later Pakistani-French survey "
     "reports)",
     "+1 to +2 -- Sotka-koh -> seg 186 at 25.5 km (marginal, empty); "
     "Sutkagen-dor -> seg 200 at 34.7 km (r50, marginal, empty); both absent",
     "CHANNELS / OCR TAX", OPEN,
     "The two Harappan coastal outposts in the empty Makran stretch. Whether "
     "any published radiocarbon exists for them at all is an open question -- "
     "scholar check before hunting the volumes."),
    ("C6", "C", "Cleuziou & Tosi, In the Shadow of the Ancestors, 2nd exp. "
     "ed. (Frenez & Garba eds.), Archaeopress 2018/19",
     "+0 effective -- the Ja'alan/Ras al-Jinz coast is the saturated stretch; "
     "RJ-2 is already an event and seg 419 is at the cap", "CHANNELS", OPEN,
     "Demoted on geometry, not on quality."),
    ("C7", "C", "Rao 1985, Lothal: A Harappan Port Town, MASI 78",
     "+0 at r30 -- Lothal is already in the corpus and misses r30 by 250 m; "
     "worth +1 only if a better coordinate moves the cluster inside 30 km",
     "CHANNELS / MASI scans on archive.org", OPEN,
     "See the coordinate lever in DATA_HUNT Sec 3 before deciding."),
    ("C8", "C", "Possehl & Raval 1989, Harappan Civilization and Rojdi, "
     "Oxford & IBH",
     "+0 -- Rojdi is 105.8 km inland and already in the corpus",
     "CHANNELS / archive.org check", OPEN, "Corpus completeness only."),
    ("C9", "C", "Bisht, Puratattva 20 (1989-90) + IAR 1991-92 -- "
     "pre-Sengupta Dholavira dates",
     "+0 -- A1 landed; same cluster", "Puratattva circulates freely", OPEN,
     "Redundant for the gap; corpus/cross-check value only."),

    ("D1", "D", "Scholar check: the Gujarat Bayesian re-evaluation -- fresh "
     "Kotada Bhadli AMS dates + 4.2 ka re-analysis (IIT Gandhinagar, Emerging "
     "Perspectives of the Harappan Civilization); final dates were expected "
     "mid-2026",
     "not quantified in DATA_HUNT; the value would be in the wider corpus it "
     "reports, not in Kotada Bhadli itself (~43.7 km, r50 only)",
     "FREE (check whether it has published)", OPEN,
     "It is now mid-2026; the check is due."),
    ("D2", "D", "Scholar check: Nageshwar -- seg 96 at 6.2 km, empty segment, "
     "absent from the corpus, shell-working coastal site of exactly the right "
     "period",
     "cheapest possible +1 if it has any published radiocarbon; whether it "
     "does is unknown to us", "FREE (scholar check)", OPEN, ""),
    ("D3", "D", "Scholar check: Padri and Desalpur -- Padri -> seg 77 at "
     "27.6 km, Desalpur -> seg 124 at 27.9 km; both empty, both absent, both "
     "marginal on coordinate precision",
     "not quantified in DATA_HUNT; Padri's dates should exist (Shinde's "
     "excavations)", "FREE (scholar check)", OPEN, ""),
    ("D4", "D", "IAR (ASI portal) and its Internet Archive / IGNCA mirrors "
     "for pre-2001 volumes (Desalpur 1960s, Dholavira 1990s seasons)",
     "not quantified in DATA_HUNT; IAR notices often lack lab codes/errors, "
     "so use IAR primarily as a COORDINATE AUTHORITY -- which is what the "
     "marginal sites above need", "FREE + OCR TAX", OPEN,
     "Portal hosts only 2001-02 to 2013-14."),
]

FIELDS = ["id", "band", "target", "expected_new_events", "effort",
          "disposition", "note"]


def main():
    commit = subprocess.run(
        ["git", "log", "-1", "--format=%H", "--", str(SOURCE_DOC)],
        cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    dirty = bool(subprocess.run(
        ["git", "status", "--porcelain", "--", str(SOURCE_DOC)],
        cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip())

    targets = [dict(zip(FIELDS, t)) for t in TARGETS]
    ids = [t["id"] for t in targets]
    if len(set(ids)) != len(ids):
        raise SystemExit("REFUSED: duplicate target id in the frozen list")

    by_disp = {d: [t["id"] for t in targets if t["disposition"] == d]
               for d in (OPEN, INGESTED, ZERO, UNOBTAINABLE)}
    by_band = {b: sum(t["band"] == b for t in targets) for b in "ABCD"}

    report = {
        "purpose": ("Referee G10: the Band A-D hunt list of docs/DATA_HUNT.md "
                    "Sec 3, frozen into a fixed object so that Sec 7.3's "
                    "'exhaustion' disjunct is evaluable. Sec 4 row 11 pins "
                    "this file's SHA-256."),
        "registers": {
            "clause": ("PREREGISTRATION_v3 Sec 7.3 clauses 1-4, as amended by "
                       "referee finding G10: the list is frozen at the close "
                       "of referee round 2 rather than at seal, because a "
                       "list frozen at seal cannot be exhausted before it."),
            "dispositions": {
                INGESTED: "the source is on disk and its dates are in "
                          "data/sites.json",
                ZERO: "the source is on disk and bought no event",
                UNOBTAINABLE: ">= 3 dated, recorded acquisition attempts "
                              "spanning >= 90 days",
                OPEN: "none of the three exhaustion dispositions yet; the "
                      "target is live"},
            "exhaustion_rule": ("The list is exhausted only when EVERY target "
                                "carries one of the three exhaustion "
                                "dispositions (clause 4). Adding targets is "
                                "always permitted; removing a target never "
                                "counts toward exhaustion (clause 3)."),
            "yields": ("expected_new_events is copied verbatim from "
                       "docs/DATA_HUNT.md Sec 3 at the pinned commit. This "
                       "script does not re-estimate, re-rank or re-word a "
                       "yield.")},
        "frozen_date": date.today().isoformat(),
        "frozen_at": "close of referee round 2 (docs/REFEREE_v3_round2.md)",
        "source_document": "docs/DATA_HUNT.md",
        "source_commit": commit,
        "source_uncommitted_changes": dirty,
        "sha256_data_hunt_md": hashlib.sha256(
            SOURCE_DOC.read_bytes()).hexdigest(),
        "sha256_event_ledger": hashlib.sha256(
            (DATA / "event_ledger.json").read_bytes()).hexdigest(),
        "predictor_free": True,
        "n_targets": len(targets),
        "n_by_band": by_band,
        "n_by_disposition": {d: len(v) for d, v in by_disp.items()},
        "ids_by_disposition": by_disp,
        "exhausted": not by_disp[OPEN],
        "band_d_numbering_note": (
            "Band D is a bulleted list in docs/DATA_HUNT.md with no printed "
            "identifiers. D1-D4 are assigned here in document order so the "
            "frozen list is addressable; the targets themselves are "
            "unmodified. Note that DATA_HUNT's B2 entry refers to the coastal "
            "Makran targets as 'D2 below'; under this numbering they are C5."),
        "caveats_at_freeze": [
            ("docs/DATA_HUNT.md's Sec 1 header table still states the "
             "PRE-RULING single-arm trigger ('seal condition >= 50 unspent "
             "events @ r30', 'gap 16 weight-units'). Sec 14 prerequisite 9 "
             "defers that reconciliation, and G10 asks for it to be moved "
             "ahead of this freeze. It has NOT been done at the moment of "
             "freezing. This affects the document's framing of the gap, not "
             "the identity or the yield of any target frozen here, all of "
             "which are transcribed from Sec 3."),
            ("docs/DATA_HUNT.md is internally inconsistent on the current "
             "count after the Kanmer/Bhagatrav ingestion: Sec 1's header row "
             "reads 38 events @ r30 and 22 occupied segments, while Sec 2, "
             "Sec 3 and Sec 5 still quote 35 events and Sec 6 computes the "
             "ceiling from 35. data/event_ledger.json is the authority: 38 "
             "events, 23 occupied segments, capped3 weight 34 at r30. Again "
             "this affects the gap arithmetic, not the frozen targets."),
            ("A2 (Balakot) is recorded OPEN, not documented-unobtainable. Two "
             "free routes are dead and archived as negative-search "
             "provenance, but the surviving route is the C1 carrier volume, "
             "which has not met the >= 3 attempts / >= 90 days test.")],
        "targets": targets,
    }

    out = DATA / "hunt_list_at_seal.json"
    with open(out, "w") as f:
        json.dump(report, f, indent=1)

    print(f"frozen {len(targets)} targets from {SOURCE_DOC.name} @ "
          f"{commit[:8]}{' (DIRTY)' if dirty else ''}")
    for b in "ABCD":
        print(f"  band {b}: {by_band[b]}")
    for d, v in by_disp.items():
        print(f"  {d:34s} {len(v):2d}  {' '.join(v)}")
    print(f"exhausted: {report['exhausted']}")
    print(f"sha256(hunt_list_at_seal.json) = "
          f"{hashlib.sha256(out.read_bytes()).hexdigest()}")
    print(f"-> {out}")


if __name__ == "__main__":
    main()
