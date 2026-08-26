---
created: 2026-08-13
status: COMPLETE
tags: [preregistration, v3, seal-prerequisites, measurement, synthetic]
source: "workorder prereg-v3-seal-and-run, small-prerequisites agent: discharge PREREGISTRATION_v3 §14 prerequisites 3(c), 3(d), 3(e)"
purpose: Record the discharge of seal prerequisites 3(c)-(e), the artifacts and seeds that carry them, and the exact edits the drafter must make to §4 / §6.3 / §9.4 / §13 / §14.
---

# Seal prerequisites 3(c), 3(d), 3(e) — discharged

All three §14 prerequisites are measured and their numbers live in written
artifacts. Every figure below is recomputable from a committed file; none
exists only in prose (the G3 lesson). All work is synthetic: no statistic
joining `data/sites.json` to `data/prediction_vectors.json` was evaluated by
anything in this package, and the two new scripts contain no such join.

**Nothing here is committed, and `docs/PREREGISTRATION_v3.md` is untouched.**
The drafter owns every edit listed in the last section.

---

## Summary

| prereq | status | artifact | seed |
|---|---|---|---|
| 3(c) blend per-mechanism eAUC | **DISCHARGED** | `data/prereq_3c_blend_eauc.json` | 20260911 |
| 3(d) v2-ruler mapping at the primary texture | **DISCHARGED** | `data/prereq_3d_v2_ruler_primary.json` | 20260912 |
| 3(e) engine-identity test amended + re-run | **DISCHARGED, digest re-pin owed** | `test_engine_identity.py` (PASS, exit 0) | 20260815 (unchanged) |

SHA-256, all five files touched:

```
a590f31fd6955855793260c9e741ed1ab51226529e5b8ba9082e904fa55adb39  data/prereq_3c_blend_eauc.json
418866e78136534c6b42138e05cabe09400966ca02c19f8530e91be1583758e0  data/prereq_3d_v2_ruler_primary.json
440a45db94be765e299ff83afa2beb7af8645b45ceca3da83d848e2d25bb7d14  prereq_3c_blend_eauc.py
84ccaf3197ebb17d1b1654f2bdc22919b1dd3d7292165d2111a66daeb498520f  prereq_3d_v2_ruler_primary.py
1fd693d0d6a74f54c04badf8ee60d6a75ff55834a40e3d8224a561d40c05b906  test_engine_identity.py
```

Seeds 20260911 and 20260912 are fresh: neither appears in §14's complete seed
inventory (20260809–16, 20260901–05, 20260910). `test_engine_identity.py`
keeps 20260815 — the test is deterministic and §14 already records that seed
and its harmless collision with `texture_quantile_retune.py`; changing it
would have created a new inventory entry for no measurement.

---

## 3(c) — the blend DGP's per-mechanism event-AUC

### What §14 requires, verbatim

> (c) the blend DGP's per-mechanism event-AUC pinned into
> `data/tier2_rescue_mixdgp.json` or a successor artifact (§13.15);

§13.15 supplies the context: the per-mechanism readings for the blend truth
(0.702 betweenness, 0.718 access) "appear in that document's prose and are
**not** carried in `data/tier2_rescue_mixdgp.json`; §14 lists pinning them in
an artifact as a seal prerequisite, and until then this limitation rests on
the fire rates above, which are in the artifact."

### What was done

`prereq_3c_blend_eauc.py` writes the successor artifact
`data/prereq_3c_blend_eauc.json`. The existing artifact was left untouched, so
the mixdgp file's §4 pin (`7f64bd10…`) does not move.

The DGP is not re-derived. The script reads `k* = 2.3939` and the texture
`(frac 0.40, geom_p 0.55)` **from** `data/tier2_rescue_mixdgp.json`, after
verifying that file's SHA-256 against §4's pin and refusing on mismatch. The
blend vector is rebuilt exactly as `tier2_rescue_mixdgp.py` builds it — ranks
of (rank(betweenness) + rank(access)). 4000 trials per cell at n ∈ {45, 50,
55}, matching the artifact's blend cells.

Four rulers are recorded per trial: betweenness, access, the blend's own
ruler (as a control against the existing artifact), and — beyond the
prerequisite's literal wording, labelled as a supplement in the artifact —
the eAUC at the gate-selected mechanism `m*`, with `m*` the argmax of the
Tier-1 standardised observed statistic at the registered γ = 1, computed by
`GammaEngine` lifted unmodified from `tier2_rescue_frontier.py`.

### Results (n = 50, the cell §13.15 quotes)

| ruler | eAUC | SE |
|---|---|---|
| betweenness | **0.7030** | 0.0010 |
| access | **0.7192** | 0.0011 |
| blend (control) | 0.7505 | 0.0009 |
| gate-selected `m*` (supplement) | 0.7278 | 0.0010 |

n = 45: 0.7035 / 0.7193 / 0.7507 / 0.7298. n = 55: 0.7024 / 0.7189 / 0.7500 /
0.7265. Gate picks betweenness on 0.6395 / 0.6438 / 0.6593 of trials at n =
45 / 50 / 55.

Two checks pass. The blend-ruler control reproduces the pinned artifact
(0.7505 here against `event_auc_mean_blend_ruler` 0.7500 at n = 50, on an
independent seed), so the DGP is the same process. And the per-mechanism
numbers reproduce the `docs/TIER2_RESCUE.md` §6 prose to within 0.001
(0.7030 vs 0.702; 0.7192 vs 0.718), so the prose was accurate — it was
merely unpinned. §13.15's substantive claim survives verification: a
two-mechanism truth sitting at 0.750 on its own ruler reads **below** the
declared minimum interesting effect on either single-mechanism ruler, and on
the gate-selected reading the registration would actually report (0.728) as
well.

---

## 3(d) — the v2-ruler mapping at the primary texture

### What §14 requires, verbatim

> (d) the v2-ruler mapping at the **primary** texture, since the committed
> mapping is measured at a retired one (§6.3, §13.19, G17);

§6.3 adds the specification: "**The mapping at the primary (0.40, 0.55)
texture has not been measured**; it is minutes of synthetic work and is added
to §14's prerequisite 3(d). Until it exists, the continuity claim rests on a
retired texture."

### What was done

`prereq_3d_v2_ruler_primary.py` writes
`data/prereq_3d_v2_ruler_primary.json`. It reproduces `texture_k_check.py`'s
F23 block procedure exactly and changes one thing: the texture. `frac`,
`geom_p` and `k*` are read at runtime from `data/texture_quantile_retune.json`
(SHA-256 verified against §4's pin, refuses on mismatch), giving (0.40, 0.55)
and k* = 2.9104 in place of the retired matched texture's (0.60, 0.50) and
K_STAR = 3.1907.

Everything else is held fixed so the two mappings differ by texture and
nothing else: generating vector betweenness, both ruler definitions, k grid
shape [2, k*, 4, 8], n grid [35, 50, 65], 2000 trials per cell, and the
estimator (linear interpolation of segment-AUC against event-AUC across the k
rows at each n, then the mean over n). The script refuses rather than
extrapolating if eAUC 0.75 is not bracketed by the k grid at some n — the
retired-texture script would have let `np.interp` clamp silently.

### Results

**event-AUC 0.75 maps to segment-AUC 0.7277** at the primary texture (0.7289
/ 0.7276 / 0.7266 at n = 35 / 50 / 65), against v2's sealed bar of 0.65 — a
margin of **0.0777** of AUC.

The retired matched texture gave 0.7311 and a margin of 0.081; the primary
texture is **0.0034 lower**. The direction of §6.3's continuity claim is
unchanged and the magnitude barely moves: v3's declared minimum remains the
stricter bar on v2's own ruler, now measured at the texture the registration
actually uses.

Full cell grid (eAUC / segment-AUC, 2000 trials each):

| k | n = 35 | n = 50 | n = 65 |
|---|---|---|---|
| 2 | 0.7112 / 0.6943 | 0.7128 / 0.6936 | 0.7091 / 0.6898 |
| 2.9104 | 0.7516 / 0.7303 | 0.7494 / 0.7270 | 0.7495 / 0.7262 |
| 4 | 0.7817 / 0.7571 | 0.7818 / 0.7570 | 0.7784 / 0.7519 |
| 8 | 0.8376 / 0.8072 | 0.8367 / 0.8054 | 0.8364 / 0.8029 |

---

## 3(e) — the engine-identity test, amended and re-run

### What §14 requires, verbatim

> (e) `test_engine_identity.py` amended — docstring corrected to "elementwise
> forward, multiset reflected" and `OrbitEngine` instantiated alongside
> `ShiftEngine` — re-run, and its §4 digest re-pinned (§9.4, G16, G9);

§9.4 supplies both halves. On G16: "**The test's docstring carries the same
overclaim and is not corrected by this revision**, because the file is
hash-pinned in §4 and editing it changes the digit this document commits to;
correcting the docstring and re-pinning the hash is seal prerequisite 3(e)."
On G9: "Extending `test_engine_identity.py` to instantiate `OrbitEngine`
directly — better than a read-and-compare — is folded into prerequisite
3(e)."

### What was done

Four changes to `test_engine_identity.py`, and no change to what the test
would accept as correct code beyond the added assertions:

1. **Docstring corrected.** Check 2 previously read "the exact reversal
   relation engine[s] == brute[(-s) % L], forward and reflected branches",
   which overclaims: the code asserts the elementwise relation on the forward
   branch (`eng_rows[:L] == fwd[lags]`) and only a sorted-multiset identity on
   the reflected branch. It now states each branch at the strength the code
   actually asserts, and says in terms that validity needs only the multiset
   identity, so the correction has no statistical consequence.
2. **`OrbitEngine` instantiated alongside `ShiftEngine`**, imported from the
   §4-pinned `tier2_rescue_screen.py`. A new check asserts the two orbit
   matrices are exactly equal, per stratum per vector — this is the
   read-and-compare of §9.4's G9 paragraph, converted into an assertion.
3. **Checks 1–3 now run against both engines' rows**, so the class §14's
   `GammaEngine` descends from is verified directly rather than by
   inheritance argument. Rows compared doubles from 9980 to **19960** (9980
   per engine).
4. **`OrbitEngine.run`'s `obs_raw` and `null_raw` are checked** the way
   `ShiftEngine.obs_and_null`'s outputs already were: `obs_raw` against the
   direct dot product over all 499 segments, and the 200 null draws against
   the brute-force family's range.

The seed, the strata geometry, the two synthetic rank vectors and the five
synthetic weight vectors are unchanged.

### Result

**PASS, exit 0.** 8 strata, sizes 36–103, 499 segments; 2 vectors × 5 weight
vectors; 19960 engine rows compared; multiset identity exact on both engines;
the lag reversal confirmed elementwise on the forward branch and as a multiset
on the reflected branch; row 0 confirmed as lag 0 unreflected; the orbit
matrices of the two engines exactly equal; both engines' observed statistic
equal to the direct dot product.

### The digest re-pin (drafter's job, not done here)

| | SHA-256 |
|---|---|
| old (pinned in §4 today) | `78c6b6923107ec6f9d92a64f724c8ea16d1aaef49f778ebf9927fa92706dd83f` |
| new | `1fd693d0d6a74f54c04badf8ee60d6a75ff55834a40e3d8224a561d40c05b906` |

---

## Exact edits the drafter must make

None of these were made by this agent. `docs/PREREGISTRATION_v3.md` is
unmodified.

**§4, code table, `test_engine_identity.py` row.** Replace
`78c6b6923107ec6f9d92a64f724c8ea16d1aaef49f778ebf9927fa92706dd83f` with
`1fd693d0d6a74f54c04badf8ee60d6a75ff55834a40e3d8224a561d40c05b906`.

**§4, power-basis table.** Add two rows:

| `data/prereq_3c_blend_eauc.json` | blend DGP per-mechanism event-AUC (§13.15, prereq 3(c)) | `a590f31fd6955855793260c9e741ed1ab51226529e5b8ba9082e904fa55adb39` |
| `data/prereq_3d_v2_ruler_primary.json` | v2-ruler mapping at the primary texture (§6.3, prereq 3(d)) | `418866e78136534c6b42138e05cabe09400966ca02c19f8530e91be1583758e0` |

**§4, measurement-scripts table.** Add two rows:

| `prereq_3c_blend_eauc.py` | `data/prereq_3c_blend_eauc.json` | `440a45db94be765e299ff83afa2beb7af8645b45ceca3da83d848e2d25bb7d14` |
| `prereq_3d_v2_ruler_primary.py` | `data/prereq_3d_v2_ruler_primary.json` | `84ccaf3197ebb17d1b1654f2bdc22919b1dd3d7292165d2111a66daeb498520f` |

**§6.3, the "Texture disclosure (G17)" bullet.** The last two sentences —
"**The mapping at the primary (0.40, 0.55) texture has not been measured**;
it is minutes of synthetic work and is added to §14's prerequisite 3(d).
Until it exists, the continuity claim rests on a retired texture, and this
registration says so rather than letting a reader discover it." — are now
false and must be replaced with the measurement: at the primary (0.40, 0.55)
texture, event-AUC 0.75 maps to segment-AUC **0.7277** (0.7289 / 0.7276 /
0.7266 at n = 35 / 50 / 65; `data/prereq_3d_v2_ruler_primary.json`, seed
20260912, 2000 trials per cell), **0.0777 above** v2's 0.65 bar. The retired
matched texture's 0.7311 stays quoted as the prior measurement, with the
−0.0034 difference stated. Consider promoting the primary-texture figure to
the first bullet's headline, since the continuity claim now rests on it.

**§9.4, item 4.** Three changes: (i) "9980 engine rows compared" becomes
"**19960** engine rows compared (9980 per engine)"; (ii) the sentence
"**The test's docstring carries the same overclaim and is not corrected by
this revision** … correcting the docstring and re-pinning the hash is seal
prerequisite 3(e)" is now discharged and must be rewritten in the past tense
with the digest re-pinned; (iii) the G9 paragraph's closing sentence
"Extending `test_engine_identity.py` to instantiate `OrbitEngine` directly …
is folded into prerequisite 3(e)" becomes a statement that the test now does
so, and that the two engines' orbit matrices are asserted equal rather than
argued equal.

**§13.15.** The provenance note — "the per-mechanism readings … appear in that
document's prose and are **not** carried in `data/tier2_rescue_mixdgp.json`;
§14 lists pinning them in an artifact as a seal prerequisite, and until then
this limitation rests on the fire rates above" — is discharged. Replace with
the artifact citation and the measured values: **0.7030 on betweenness and
0.7192 on access at n = 50** (`data/prereq_3c_blend_eauc.json`, seed 20260911,
4000 trials), which reproduce the prose figures. If the drafter wants the
reading the registered ruler would actually report under a blend truth, the
gate-selected value is **0.7278**; it is carried in the same artifact and is
labelled there as a supplement beyond the prerequisite's wording.

**§13.19.** The limitation is discharged in full and should be rewritten as a
closed item pointing at `data/prereq_3d_v2_ruler_primary.json`.

**§14, prerequisite 3.** Mark (c), (d) and (e) DISCHARGED with their artifact
digests and seeds, in the style used for the already-discharged size cells.

**§14, seed inventory.** Add **20260911** (`prereq_3c_blend_eauc.py`) and
**20260912** (`prereq_3d_v2_ruler_primary.py`). The inventory is used to argue
independence, so it must stay complete (G25).

**§14, commands block.** Add to the synthetic power basis section:

```
.venv/bin/python prereq_3c_blend_eauc.py             # 3(c): blend per-mechanism eAUC
.venv/bin/python prereq_3d_v2_ruler_primary.py       # 3(d): v2-ruler mapping at the primary texture
```

**§14, reproduction horizon (H7).** Both new scripts import
`texture_k_check.event_counts_p`, so both inherit the G7 anchor drift
tripwire and both will refuse to run after the §3.3 freeze moves the r15
anchor row — the same correct-refusal behaviour H7 already records for
`texture_k_check.py` and `texture_quantile_retune.py`. H7's list should name
them. See the interpretation note below.

---

## Interpretations made, flagged rather than resolved silently

1. **3(c) says "pinned into `data/tier2_rescue_mixdgp.json` or a successor
   artifact".** I chose the successor artifact and left the mixdgp file
   untouched, because regenerating it would move a §4-pinned digest and force
   a cascade for no measurement gain. The successor reads k* and the texture
   *from* the pinned file after verifying its hash, so the two are provably
   about the same DGP. If the drafter or referee would rather have one
   artifact, that is a re-run of `tier2_rescue_mixdgp.py` with the
   per-mechanism rulers added and a §4 re-pin — a different, larger job.

2. **3(c) does not say at which n.** §13.15 quotes the n = 50 cell, so n = 50
   is the headline pin; I measured n ∈ {45, 50, 55} to match the artifact's
   blend cells, at no extra cost.

3. **3(c) does not say which ruler "per-mechanism" means.** I read it as
   §6.1's registered Tier-1 raw-physics-rank ruler over raw counts, since
   that is the ruler §13.15's limitation is about and the one the prose
   figures 0.702 / 0.718 match. The Tier-2 residual eAUC was **not**
   measured; §6.1 says it carries no registered bar. If the referee wants it
   descriptively, it is a small addition.

4. **The gate-selected eAUC is my addition, not §14's requirement.** §6.1
   puts the bar on the gate-selected mechanism `m*`, so under a blend truth
   neither per-mechanism reading is quite the number the registration would
   report; 0.7278 is. It is labelled a supplement inside the artifact so a
   referee can see it was not smuggled in as the contracted quantity. It uses
   γ = 1 (the §5.4 pinned constant), whereas `tier2_rescue_mixdgp.py`'s gate
   variants ran at γ = 0.75 (R2) and γ = 0 (R0) — so the pick rates here
   (0.644 at n = 50) differ slightly from the artifact's (0.6603), which is
   expected and not a discrepancy. **Flagging for the drafter: if this number
   is quoted anywhere, the γ difference must be quoted with it.**

5. **3(d) does not specify the k grid.** §14 calls it "the v2-ruler mapping",
   which is the F23 procedure, so I held that procedure fixed and substituted
   the primary texture's own k* for the matched texture's K_STAR in the grid.
   The alternative reading — keep K_STAR = 3.1907 as a grid point at the new
   texture — would put the grid off the declared rung and make the two
   mappings differ in two ways at once. **Flagged because the choice is mine,
   not the text's.**

6. **3(e)'s "any extension §9.4 registers" (per the workorder prompt).** §9.4
   registers exactly one extension, the G9 `OrbitEngine` instantiation. I
   also checked `OrbitEngine.run`'s `obs_raw` and `null_raw`, which §9.4 does
   not name but which are the direct analogues of the two `ShiftEngine`
   checks already present; without them, instantiating `OrbitEngine` would
   verify its matrices and not its accessor. **Flagged as slightly beyond the
   registered wording.**

7. **Both new scripts inherit the G7 anchor tripwire.** They import
   `texture_k_check.event_counts_p`, and importing that module executes the
   `ANCHOR != ANCHOR_AT_TUNING` check. It passes today (the r15 row still
   reads 35 / 21 / 5 / 7 / 5) and both artifacts were produced under it, but
   after the §3.3 freeze both scripts will refuse, exactly as H7 describes for
   the two texture scripts. The alternative — copying `event_counts_p` into
   each script to escape the tripwire — would have created a second copy of
   the DGP, which is worse. **Flagged so H7 can be extended rather than
   contradicted.**

8. **§4 table placement for the two new artifacts.** I have proposed the
   power-basis table (recorded, hashed in the run output, not gating). Neither
   is a power cell; 3(d) is a ruler mapping and 3(c) is an effect-size
   characterisation. Neither belongs in the verify-set, which gates the run.
   The drafter may prefer a different table or a note; the placement is a
   judgement I do not own.
