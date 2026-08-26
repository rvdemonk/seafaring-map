#!/usr/bin/env python3
"""Referee F20 / G9 / G16: verify the null engines against brute-force
`shift_draw`.

PREREGISTRATION_v3 Sec 5 / Sec 9.4 assert that the fast engine reproduces the
registered null exactly. That assertion had no committed artifact. This is it.

WHAT IS VERIFIED, AND WHAT DELIBERATELY IS NOT

The correct statement is a SET / MULTISET identity, per stratum, over the
full (lag x reflection) family:

    { engine row s : s in 0..2L-1 }  ==  { T(shift_draw(w, lag, refl))
                                           : lag in 0..L-1, refl in {0,1} }

as multisets of statistic values. It is NOT an elementwise identity, and a
test written as "draw index i gives the same T in both implementations"
would FAIL ON CORRECT CODE: the engine's lag index runs opposite to
`shift_draw`'s, engine lag s == brute-force lag -s (mod L). Since a null
draw picks uniformly over the whole 2L family, the two enumerations induce
the identical null distribution, so the reversal has no statistical
consequence. This test therefore checks:

  1. multiset identity of the 2L statistic values, per stratum, per vector;
  2. the reversal relation, at the strength each branch actually supports
     (G16): ELEMENTWISE on the forward branch, engine[s] == brute[(-s) % L]
     for every s < L; and as a MULTISET on the reflected branch,
     sort(engine[L:]) == sort(brute_reflected). The forward check pins the
     reversal as a known property rather than leaving it an unexplained
     discrepancy; the reflected check is the weaker statement, and it is the
     weaker statement that is verified there. Revision 2 of the registration
     and this docstring both said "both branches" of the elementwise
     relation, which overclaims what the code below asserts. Validity needs
     only the multiset identity of check 1, which holds on both branches, so
     the correction has no statistical consequence -- but the description
     must match the artifact;
  3. row 0 is lag 0 unreflected, i.e. the engine's `obs` really is the
     observed statistic;
  4. the summed-over-strata observed T from `obs_and_null` equals the
     direct dot product over all segments.

BOTH ENGINES, NOT ONE (G9). Sec 9.4 of the registration verified
`ShiftEngine` (`power_study_v3.py`) while Sec 14's run script instantiates
`GammaEngine` (`tier2_rescue_frontier.py`), which extends `OrbitEngine`
(`tier2_rescue_screen.py`). That the two build the identical orbit matrix was
established by reading both implementations. Reading is not a tripwire, so
this test now instantiates `OrbitEngine` alongside `ShiftEngine` and

  5. asserts the two orbit matrices are exactly equal, per stratum per
     vector, and re-runs checks 1-3 against `OrbitEngine`'s own rows, so the
     class the run actually descends from is verified directly;
  6. asserts `OrbitEngine.run`'s `obs_raw` equals the direct dot product,
     the check-4 analogue for the run's own accessor.

Synthetic weight vectors on the REAL strata geometry (load_world reads
segments.npz and strata.json only -- no predictor is touched here).

Run: .venv/bin/python test_engine_identity.py    (exit 0 = PASS)
"""

import sys

import numpy as np

from test_preregistered import load_world, shift_draw
from power_study_v3 import ShiftEngine
from tier2_rescue_screen import OrbitEngine

SEED = 20260815
N_WEIGHT_VECTORS = 5
RTOL, ATOL = 0.0, 1e-8


def brute_family(w_s, r_s):
    """All (lag, reflection) statistics for one stratum, in shift_draw's
    own semantics: reflect first, then circular-shift by lag."""
    L = len(w_s)
    fwd = np.array([np.dot(np.roll(w_s, s), r_s) for s in range(L)])
    ref = np.array([np.dot(np.roll(w_s[::-1], s), r_s) for s in range(L)])
    return fwd, ref


def main():
    rng = np.random.default_rng(SEED)
    seg, labels, strata_idx = load_world()
    n_seg = len(labels)

    # synthetic rank vectors: permutation ranks, the same shape of input the
    # engine sees in the study (rankdata output over all segments)
    vectors = {"vec_a": rng.permutation(n_seg).astype(float) + 1.0,
               "vec_b": rng.permutation(n_seg).astype(float) + 1.0}
    eng = ShiftEngine(strata_idx, vectors)
    # the class Sec 14's run descends from, verified directly rather than by
    # reading the two implementations side by side (G9)
    orb = OrbitEngine(strata_idx, vectors)

    failures = []
    checked_rows = 0

    # (5a) the two orbit matrices are the same object, entry for entry
    for si in range(len(strata_idx)):
        for m in vectors:
            if not np.array_equal(eng.mats[si][m], orb.mats[si][m]):
                failures.append(
                    f"orbit matrices differ: stratum {si} ({m}) "
                    f"ShiftEngine vs OrbitEngine")

    for t in range(N_WEIGHT_VECTORS):
        # counts-like weights: mostly zero, a few segments 1..5, as the
        # capped/linear transforms produce
        c = np.zeros(n_seg)
        hit = rng.choice(n_seg, size=25, replace=False)
        c[hit] = rng.integers(1, 6, size=25)
        w = np.minimum(c, 3)

        for si, idx in enumerate(strata_idx):
            L = len(idx)
            w_s = w[idx]
            for m, vec in vectors.items():
                r_s = vec[idx]
                fwd, ref = brute_family(w_s, r_s)

                # checks 1-3 are run against BOTH engines (5b): the engine
                # the tripwire has always verified, and the one Sec 14's run
                # descends from
                for eng_name, rows in (("ShiftEngine", eng.mats[si][m] @ w_s),
                                       ("OrbitEngine", orb.mats[si][m] @ w_s)):
                    eng_rows = rows
                    checked_rows += 2 * L

                    # (1) multiset identity over the full family
                    if not np.allclose(np.sort(eng_rows),
                                       np.sort(np.concatenate([fwd, ref])),
                                       rtol=RTOL, atol=ATOL):
                        failures.append(
                            f"multiset mismatch: {eng_name} trial {t} "
                            f"stratum {si} ({m})")

                    # (2) the reversal relation, at the strength each branch
                    # supports: elementwise forward, multiset reflected (G16)
                    lags = (-np.arange(L)) % L
                    if not np.allclose(eng_rows[:L], fwd[lags],
                                       rtol=RTOL, atol=ATOL):
                        failures.append(
                            f"forward lag-reversal broken (elementwise): "
                            f"{eng_name} trial {t} stratum {si} ({m})")
                    if not np.allclose(np.sort(eng_rows[L:]), np.sort(ref),
                                       rtol=RTOL, atol=ATOL):
                        failures.append(
                            f"reflected family mismatch (multiset): "
                            f"{eng_name} trial {t} stratum {si} ({m})")

                    # (3) row 0 is lag 0 unreflected
                    if not np.isclose(eng_rows[0], np.dot(w_s, r_s),
                                      rtol=RTOL, atol=ATOL):
                        failures.append(
                            f"row 0 is not the observed statistic: "
                            f"{eng_name} trial {t} stratum {si} ({m})")

        # (4) obs_and_null's observed statistic, summed over strata, and
        # (6) the OrbitEngine.run analogue the registered GammaEngine inherits
        obs, _ = eng.obs_and_null(w, np.random.default_rng(0), b=4)
        orb_out = orb.run(w, np.random.default_rng(0), b=4)
        for m, vec in vectors.items():
            direct = float(sum(np.dot(w[idx], vec[idx]) for idx in strata_idx))
            if not np.isclose(obs[m], direct, rtol=RTOL, atol=1e-6):
                failures.append(f"obs mismatch: ShiftEngine trial {t} ({m}) "
                                f"{obs[m]} != {direct}")
            if not np.isclose(orb_out[m]["obs_raw"], direct,
                              rtol=RTOL, atol=1e-6):
                failures.append(f"obs mismatch: OrbitEngine trial {t} ({m}) "
                                f"{orb_out[m]['obs_raw']} != {direct}")

    # a null draw must land inside the brute-force family (sanity on the
    # draw indexing, not just the matrix)
    draw_rng = np.random.default_rng(SEED + 1)
    c = np.zeros(n_seg)
    c[draw_rng.choice(n_seg, size=25, replace=False)] = 1
    _, null = eng.obs_and_null(c, draw_rng, b=200)
    orb_null = orb.run(c, np.random.default_rng(SEED + 2), b=200)
    for m, vec in vectors.items():
        family_sums = []
        for si, idx in enumerate(strata_idx):
            fwd, ref = brute_family(c[idx], vec[idx])
            family_sums.append(np.concatenate([fwd, ref]))
        lo = sum(f.min() for f in family_sums)
        hi = sum(f.max() for f in family_sums)
        if null[m].min() < lo - 1e-8 or null[m].max() > hi + 1e-8:
            failures.append(
                f"ShiftEngine null draws outside the brute-force range ({m})")
        nr = orb_null[m]["null_raw"]
        if nr.min() < lo - 1e-8 or nr.max() > hi + 1e-8:
            failures.append(
                f"OrbitEngine null draws outside the brute-force range ({m})")

    if failures:
        print("FAIL")
        for f in failures[:20]:
            print("  " + f)
        print(f"  ({len(failures)} failures)")
        sys.exit(1)

    sizes = [len(i) for i in strata_idx]
    print(f"PASS  ShiftEngine and OrbitEngine == brute-force shift_draw as a "
          f"per-stratum multiset over the full (lag x reflection) family")
    print(f"      strata: {len(strata_idx)}  sizes {min(sizes)}-{max(sizes)} "
          f"(total {sum(sizes)} segments)")
    print(f"      vectors: {len(vectors)}   weight vectors: "
          f"{N_WEIGHT_VECTORS}   engine rows compared: {checked_rows} "
          f"({checked_rows // 2} per engine)")
    print(f"      lag reversal engine[s] == brute[-s] confirmed ELEMENTWISE "
          f"on the forward branch and as a MULTISET on the reflected branch; "
          f"row 0 = observed confirmed")
    print(f"      OrbitEngine orbit matrices exactly equal ShiftEngine's, and "
          f"OrbitEngine.run's obs_raw matches the direct dot product -- the "
          f"class Sec 14's GammaEngine descends from is verified directly, "
          f"not by reading (G9)")
    sys.exit(0)


if __name__ == "__main__":
    main()
