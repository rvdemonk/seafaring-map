---
status: standing
type: infra
created: 2026-08-11
summary: Constitution for this project's workorder system
verifier: n/a — standing constitution
---

# Workorder system constitution (seafaring-map)

A workorder is a bounded, prescriptive unit of work with a checkable
done-condition and a running manifest. Status lives ONLY in `spec.md`
frontmatter; the manifest is a reverse-chronological log and carries no
status field. On ship, flip `status:` in place — nothing moves.

## Format

`docs/workorders/{feature}-{work}/` containing:

- `spec.md` — frontmatter: `status` (active | watching | shipped |
  paused | abandoned), `type`, `created`, `shipped` (on ship only),
  `summary`, `verifier`. Body: Intent / Done-condition / Verifier /
  Scope bounds / The invisible / Approach (optional).
- `manifest.md` — dated entries, newest first; newest entry = current
  state + next step.

`INDEX.md` is hand-maintained here (no generator in this repo): edit the
spec frontmatter first, then update the INDEX row to match.

## Project-local extensions

- **type: research** is added to the standard set. This is a research
  repo; most work is the design, refereeing, and execution of
  pre-registered experiments, which is neither `feature` nor `ops`.
- **Blindness is a standing scope bound**: no workorder may authorize
  computing a statistic on real site-vs-predictor data outside a sealed
  registration's one-shot harness. Any agent brief issued under a
  workorder inherits this constraint verbatim.
- **`watching` is the natural state for registration workorders** whose
  only remaining gate is an external data count (e.g. "unspent events ≥
  N"): the manifest's newest entry must name the observable and how to
  check it.
