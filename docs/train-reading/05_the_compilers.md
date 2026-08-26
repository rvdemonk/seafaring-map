---
created: 2026-08-26
tags: [seafaring-map, train-reading, historiography, possehl, epistemology]
---

# The Compilers

*How archaeological knowledge is actually made, why the record has the
holes it has, and what a man with a card index in Philadelphia has to
do with your trip to the stacks.*

## I. The record is not the past

Here is the uncomfortable epistemological ground our whole project
stands on, stated plainly: **the archaeological record is not a
sample of the past; it is a sample of archaeology.**

The past deposited its traces more or less everywhere people lived.
But a *dated site* — the unit our corpus counts — requires a long
conjunction of contingencies, none of which have anything to do with
the Bronze Age: a survey had to walk that ground (surveys follow
roads, borders, dam projects, and the enthusiasms of individuals); an
excavator had to choose it (excavators follow their teachers'
questions, their funders' interests, and the visas their passports
can get); the excavation had to happen in the radiocarbon era with a
budget line for lab fees; the samples had to be exported, measured,
and — the stage everyone forgets — *published somewhere findable*;
and the publication had to survive into a library you can physically
reach. Strike out any link and the site is silent — not absent from
the past, absent from the *ledger*.

Our project's design is one long act of respect for this fact. The
excavation-intensity confound (Qala'at got seven dates because the
Danes camped there for decades, not because Dilmun was seven times
more real) is why the per-segment cap exists. The T2
silence-is-not-absence ruling — the one you ratified with "what's the
alternative? giving up?" — is why an undated Makran is *inconclusive*
rather than *evidence of emptiness*. And the "never-dated hole"
finding from the hunt is this essay in miniature: we established, by
sweeping the literature to decisive negatives, that much of the
Makran and Las Bela coast wasn't undated by accident — it was
surveyed in the typology era, assigned to periods by potsherd
comparison, and then *never revisited with a lab budget*. The hole in
our board is not a hole in the Bronze Age. It is a hole in the
twentieth century.

## II. A short, opinionated history of digging in the subcontinent

To see why the holes are *where they are*, run the history quickly.

**The antiquarian era** (19th c.): Alexander Cunningham and the early
Archaeological Survey of India, chasing Buddhist sites out of Chinese
pilgrims' itineraries; Harappa's bricks famously carted off as
railway ballast — a civilization's masonry under the Lahore–Multan
line. **The Marshall era** (1900s–1930s): John Marshall
professionalizes the ASI, announces the Indus civilization (1924),
and runs vast horizontal exposures at Mohenjo-daro — magnificent and,
by later lights, stratigraphically coarse. **The Wheeler
interlude** (1944–48): Mortimer Wheeler, brigadier, brings military
discipline, the box-grid, and *section-drawing* — and also brings
confident narratives (the "Indra stands accused" massacre reading
you've already seen die in essay two). Wheeler matters double for
us: his 1946 stratigraphy set the terms of Harappan chronology just
*before* radiocarbon existed, so the entire first generation of
absolute dating in the subcontinent was an argument with Wheeler's
relative scheme. **Partition** (1947): the single most
consequential event in our data's shape. The civilization's
heartland — Mohenjo-daro, Harappa, Makran, the whole Sindh and
Punjab core — lands in Pakistan; most of the new Indian state's
Harappan archaeology must be *found first*, which drives the great
Indian site-hunts of the 1950s–70s that fill Gujarat's map
(Lothal, Rangpur, then Dholavira). Two national archaeologies, two
funding systems, two journals-of-record (*Ancient Pakistan*,
*Pakistan Archaeology*; *Indian Archaeology — A Review*), and
foreign teams sorting themselves by Cold War diplomacy: Americans
(Dales, Fairservis) and later French in Pakistan; the Deccan College
and M.S. University Baroda schools in India; the French at Mehrgarh
transforming the deep prehistory. Every one of those institutional
facts is legible in our ledger *today* as a cluster or a gap.

And the radiocarbon labs themselves have national biographies: the
Tata Institute (TF-) starts measuring in Bombay in the late 1950s;
PRL Ahmedabad follows; Pakistani samples mostly travel to
Pennsylvania (P-) and UCLA. When a lab has a backlog, a war, or a
funding cut, a country's prehistory pauses. The Copenhagen list
gap that ate a night of our hunt — the K-VIII that never existed —
was exactly this kind of institutional shadow, cast forty years.

## III. Possehl

Into this fragmented world walks **Gregory L. Possehl** (1941–2011),
University of Pennsylvania and its Museum, and the reason your train
terminates where it does. Possehl dug — Rojdi in Saurashtra above
all, and late in life he crossed the water to Oman and dug Bat, of
Magan fame; the man ended his career physically excavating the other
end of our network — but his monument is *compilation*. He was the
great gatherer of the scattered record: a gazetteer of thousands of
Harappan-era sites built from every survey report in four languages;
the running bibliography of the field; and — our grail — the
radiocarbon compilations, culminating in the date lists carried in
his *Indus Age* project. The plan for *Indus Age* was characteristic
megalomania-in-the-good-sense: four volumes to synthesize
*everything*. Two appeared — *The Writing System* (1996), *The
Beginnings* (1999) — before the project outgrew even him; the
remaining volumes never came. (The 2002 *The Indus Civilization: A
Contemporary Perspective* is the graceful single-volume retreat.)

Understand what a compiler of his type actually does, because
tomorrow you'll be auditing his work at the page level. He read
every excavation report, extracted every printed determination,
*standardized* them — same half-life basis (there's trap one from
essay three, in the wild), same BP convention, sites cross-named —
and printed them in tables with provenience and bibliography. This
is unglamorous, semi-mechanical, error-prone, indispensable labour.
It is also, and I want to put this precisely: **Possehl was running
our pipeline, by hand, in Philadelphia, on index cards, thirty years
before us.** Ingestion, normalization, dedup, provenance-tracking —
every stage of `sites_pipeline.py` had a human predecessor with a
card catalogue. The differences are that ours is executable,
re-runnable, and hash-audited — and that ours can afford to refuse:
where a compiler under publishing deadlines might paper over an
ambiguous lab code, our pipeline throws the row into staging
purgatory and waits. We stand on his cards. We also check them:
recall that the whole reason our field card screams about half-life
headers is that *compilers convert*, and a converted table ingested
naively poisons the corpus. Trust the gatherer; verify the gathering.

There's a poignancy here worth carrying up the library steps. The
compiler's fate is to be superseded by databases that ingest him
without citation — p3k14c and XRONOS, our own upstream sources, are
Possehl's intellectual grandchildren, and part of our audit work was
ensuring we don't ingest him *twice*, once through the databases and
once through the book. (We check by lab code; the dedup key is the
compiler's own gift to us.) And the specific volume you'll pull —
*The Beginnings* — contains the fullest printed form of the date
corpus for precisely the early-and-western sites (Balochistan, the
Makran approaches, Balakot) that the modern databases cover worst,
because the primary reports were obscure Pakistani journals the
digitizers never scanned. The frontier of a 2026 computational study
runs through the appendix of a 1999 book that exists, in this state,
in a building on the river you're about to cross. That's not a
failure of progress. That's what the supply chain of knowledge
actually looks like.

## IV. Why a preregistration, in a field like this

Last section, and the reflexive one — because "what we're doing"
includes the strange document sealed two weeks ago, and it belongs
to this essay's subject: the sociology of evidence.

Archaeology has a specific and well-documented inference pathology:
it is a field of **found data and flexible hypotheses**. You cannot
rerun the Bronze Age; every dataset is observational; and the
analytic choices — which sites count, which radii, which period
windows, which statistics — are made by people who have already seen
the map. Under those conditions, ordinary human pattern-hunger
produces beautiful confirmations of whatever the era believes:
diffusion in the 1930s, invasions in the 1940s, climate today.
The garden of forking paths doesn't need dishonesty; it only needs
degrees of freedom, and archaeology has thousands.

The preregistration is our answer, and it's worth saying what kind
of answer it is: **we moved the field's own best practice one level
up.** Archaeologists learned long ago to freeze the *find* before
interpreting it — the section drawing, the context sheet, the
photograph of the sherd in situ; nobody trusts a stratigraphy
reconstructed from memory after the trench is backfilled. We froze
the *analysis* the same way: hypotheses, thresholds, statistics,
even the exact alpha spent at each look, written down before the
data could speak, with the referee rounds as our hostile peer
review and the α-ledger as our context sheet. The two-look design
exists because you, personally, wanted what every excavator wants —
to peek, and dig on if the peek disappoints — and the registration
is the discipline that converts that entirely human urge into a
*valid procedure* instead of a forking path. ("The decision is the
medium through which the contagion passes" — your sentence, and the
best one-line summary of selection effects I know.)

And tomorrow's run is governed by the same logic, which is why the
field card is strict in ways that might otherwise feel fussy: the
books were named as targets *before* Look 1 exists (the frozen hunt
list — so acquisition can't be steered by results); a documented
zero is a discharged target (absence of evidence, recorded with
evidence); the photograph-everything rule exists because *you are
the section drawing*. You'll be doing, in the stacks, what Marshall's
photographers did at Mohenjo-daro: fixing the state of the evidence
at the moment of discovery, so that no later convenience can revise
it. One century of method, folded into a phone camera and a
checklist.

The board is 41/36. The appendix is waiting. Go get the pages.

---

*Further reading:
[Gregory Possehl](https://en.wikipedia.org/wiki/Gregory_Possehl),
[Archaeological Survey of India](https://en.wikipedia.org/wiki/Archaeological_Survey_of_India),
[Mortimer Wheeler](https://en.wikipedia.org/wiki/Mortimer_Wheeler),
[Preregistration](https://en.wikipedia.org/wiki/Preregistration_(science)).
For the survivorship problem in general:* the entire discipline of
taphonomy, *and Nassim Taleb's drowned worshippers — the votive
tablets of those who prayed and were saved; those who prayed and
drowned left no tablets.*
