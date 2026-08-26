---
status: active
type: research
created: 2026-08-13
summary: Amend PREREGISTRATION_v3 to a two-look group-sequential design (Bonferroni alpha split per tier), discharge the §14 prerequisites, referee round 4, seal, and fire Look 1
verifier: referee round-4 sign-off on the sequential amendment; every new (n, α) power/size cell exists in a committed artifact with persisted seeds; test_preregistered_v3.py --verify passes; Look 1 executed exactly once at the sealed thresholds
parent: prereg-v3-road
---

# prereg-v3-seal-and-run — the two-look seal and Look 1

## Intent — what & why

prereg-v3-road delivered a seal-ready one-shot registration (b6ea1c3).
Lewis then ruled (2026-08-13, in conversation): he wants an early look at
the current corpus (~38 events / 34 weight @ r30) without forfeiting the
later, fed-corpus shot. The one-shot design cannot give him that; an
*unplanned* rerun would inflate the family α and contaminate any successor
design (the run-wipe-rerun proposal was examined and refused — see
manifest). The registered solution is the standard one: a **two-look
group-sequential amendment** with a per-tier Bonferroni alpha split,
declared before either look.

Working split (to be pinned only after measurement):

- Tier 1: α₁ = .02 (Look 1) + α₂ = .03 (Look 2)
- Tier 2: α₁ = .005 (Look 1) + α₂ = .045 (Look 2)

Rationale: Tier 1 is well-powered near today's n; Tier 2 is starved now
and keeps ~90% of its budget for the fed corpus. Bonferroni is chosen over
joint-null calibration for referee-friendliness: valid under any
correlation between looks, merely conservative.

Delegation model unchanged: Opus agents measure and draft; Fable
supervises, verifies every number against committed artifacts, and is the
only party that commits.

## Done-condition

Look 1 has been executed exactly once, at thresholds sealed before the
look, and its verdict recorded per the amended §8. (Look 2 is a future
event owned by a successor session at the §7.1 trigger or 2027-06-30.)

## Verifier

- Every power/size cell quoted in the amendment exists in a committed
  JSON artifact with persisted seeds and trial counts (G3 lesson: no
  number may exist only in prose).
- Referee round 4, scoped to the sequential layer, returns no BLOCKER.
- §14 prerequisites 3(a)–(e), 4, 6, 8, 9 discharged; 3(f) sequenced at
  the Look-1 corpus freeze; 10 (trigger freeze) applies to Look 2 only.
- Blindness: no statistic touches real site-vs-predictor data before the
  seal; Look 1 is the first and only such contact, and it runs the
  committed script.

## Scope bounds — non-goals

- NO Look 2 (successor session; trigger or date).
- NO change to: statistic T*, null, texture arms, gate, eAUC 0.75 floor,
  asymmetric branch philosophy, Appendix B refusals.
- NO new alpha spent anywhere: per-tier totals remain exactly .05.
- NO touching v2 sealed artifacts; gazetteer stays excluded.
- NO statistic on real site-vs-predictor data pre-seal, by anyone.

## The invisible — rejected alternatives, failures avoided

- **Run-wipe-rerun rejected**: wiping does not remove the conditioning;
  the decision to continue is the medium of the bias. Recorded at length
  in the conversation and manifest.
- **Joint-null threshold calibration rejected for now**: exact but adds a
  machinery layer and a harder referee round; Bonferroni's conservatism
  costs ~1–2 power points and zero new math.
- **Failure avoided**: an unplanned interim analysis dressed as a fresh
  experiment — the exact thing three referee rounds exist to make
  impossible.

## Approach

1. Measurement campaign (Opus, synthetic DGPs only): power + empirical
   size at Look-1 cells (n = 38, 40) × α ∈ {.005, .01, .02, .03} and
   Look-2 cells (n = 50, 55, 65) × α ∈ {.03, .04, .045}, both tiers,
   primary + pessimistic textures at the pinned split's cells; B ≥ 4000
   null draws where α ≤ .01. Folds in §14 prereqs 3(a) and 3(b).
2. Small prereqs 3(c)–(e) in parallel (blend eAUC pin, v2-ruler mapping
   at primary texture, engine-identity test amendment + re-pin).
3. Drafter amends §7 (two-look schedule), §8 (look-indexed branches +
   CONTINUE), §8.4 (power sentences at sealed cells), §9 (size tripwires
   at the new alphas), §14.
4. Referee round 4, scoped to the sequential layer + prereq discharge.
5. Prereqs 4, 6, 8, 9; Look-1 corpus freeze (3(f) lands here); Lewis's
   final read; status flip = seal; run Look 1.
