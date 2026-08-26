#!/usr/bin/env python3
"""Radiocarbon calibration for the pre-registered test
(docs/PREREGISTRATION_p3k14c.md, evidence-base filters).

Implements exactly what the registration pins and nothing more:
  - IntCal20 for terrestrial samples (unrecorded material = terrestrial);
  - Marine20 + ΔR from the nearest Marine Reservoir Database point for
    marine samples, with sensitivity runs at ΔR ± its stated uncertainty;
  - the inclusion criterion: does the 95% HPD calibrated interval
    intersect 5500-3500 cal BP?

Method (standard intercept-free probabilistic calibration, as OxCal/calib):
posterior(t) ∝ exp(-(y - μ(t))² / (2(σ_y² + σ_curve(t)²))) on a 1-yr cal
grid; 95% HPD = smallest density set with mass ≥ 0.95. For marine samples
μ(t) = Marine20(t) + ΔR and σ_curve² gains ΔR_err².

Self-test: `--selftest` cross-checks against iosacal (independent
implementation) on a spread of ages; run before first real use.
"""

import json
from functools import lru_cache
from pathlib import Path

import numpy as np

RAW = Path(__file__).parent / "data" / "sites_raw"
CAL_GRID_MAX = 15_000  # cal BP; window is 3500-5500, huge margin


@lru_cache(maxsize=None)
def load_curve(name):
    """name in {'intcal20','marine20'} -> (calbp, c14, sigma) on 1-yr grid,
    ascending cal BP."""
    raw = np.loadtxt(RAW / f"{name}.14c", delimiter=",")
    calbp, c14, sig = raw[:, 0], raw[:, 1], raw[:, 2]
    order = np.argsort(calbp)
    calbp, c14, sig = calbp[order], c14[order], sig[order]
    grid = np.arange(0, CAL_GRID_MAX + 1, 1.0)
    return (grid,
            np.interp(grid, calbp, c14),
            np.interp(grid, calbp, sig))


def posterior(age, err, curve="intcal20", delta_r=0.0, delta_r_err=0.0):
    """Normalized posterior over the 1-yr cal BP grid."""
    grid, mu, sig = load_curve(curve)
    mu = mu + delta_r
    var = err ** 2 + sig ** 2 + delta_r_err ** 2
    logp = -0.5 * (age - mu) ** 2 / var - 0.5 * np.log(var)
    logp -= logp.max()
    p = np.exp(logp)
    s = p.sum()
    if s == 0:
        return grid, p
    return grid, p / s


def hpd_mask(p, level=0.95):
    """Boolean mask of the (smallest) HPD set with mass >= level."""
    order = np.argsort(p)[::-1]
    csum = np.cumsum(p[order])
    k = int(np.searchsorted(csum, level)) + 1
    mask = np.zeros(p.shape, dtype=bool)
    mask[order[:k]] = True
    return mask


def hpd_intersects(age, err, lo, hi, curve="intcal20",
                   delta_r=0.0, delta_r_err=0.0, level=0.95):
    """Does the 95% HPD interval intersect [lo, hi] cal BP?"""
    if not np.isfinite(age) or not np.isfinite(err) or err <= 0:
        return False
    grid, p = posterior(age, err, curve, delta_r, delta_r_err)
    m = hpd_mask(p, level)
    window = (grid >= lo) & (grid <= hi)
    return bool((m & window).any())


def hpd_intervals(age, err, curve="intcal20", delta_r=0.0,
                  delta_r_err=0.0, level=0.95):
    """List of (lo, hi) cal BP HPD intervals (for reporting/self-test)."""
    grid, p = posterior(age, err, curve, delta_r, delta_r_err)
    m = hpd_mask(p, level)
    edges = np.flatnonzero(np.diff(m.astype(int)))
    idx = np.concatenate([[0] if m[0] else [], edges + 1,
                          [len(m)] if m[-1] else []]).astype(int)
    runs = []
    start = None
    for i in range(len(m)):
        if m[i] and start is None:
            start = i
        elif not m[i] and start is not None:
            runs.append((float(grid[start]), float(grid[i - 1])))
            start = None
    if start is not None:
        runs.append((float(grid[start]), float(grid[len(m) - 1])))
    return runs


# --------------------------------------------------------------------------

def _selftest():
    """Cross-check against iosacal on a spread of ages + a marine case."""
    from iosacal import R
    from iosacal.core import CalibrationCurve
    import iosacal

    cases = [(3100, 30), (4000, 35), (4500, 40), (5000, 50), (5600, 60),
             (2000, 25), (7000, 80)]
    worst = 0.0
    for age, err in cases:
        mine = hpd_intervals(age, err, "intcal20")
        r = R(age, err, f"t{age}")
        cal = r.calibrate("intcal20")
        theirs = [(float(iv.to_year), float(iv.from_year))
                  for iv in cal.intervals[95]]  # from_year older (desc)
        # compare total HPD span endpoints
        mine_lo, mine_hi = min(x[0] for x in mine), max(x[1] for x in mine)
        th_lo = min(min(t) for t in theirs)
        th_hi = max(max(t) for t in theirs)
        d = max(abs(mine_lo - th_lo), abs(mine_hi - th_hi))
        worst = max(worst, d)
        print(f"{age}±{err}: mine [{mine_lo:.0f},{mine_hi:.0f}] "
              f"iosacal [{th_lo:.0f},{th_hi:.0f}] maxdiff {d:.0f} yr")
    print(f"worst endpoint difference: {worst:.0f} yr "
          f"({'OK <= 15' if worst <= 15 else 'FAIL'})")
    # marine spot check: ΔR shifts the posterior older in 14C space
    a = hpd_intervals(4500, 40, "marine20", 0, 0)
    b = hpd_intervals(4500, 40, "marine20", 200, 50)
    print("marine20 4500±40 ΔR=0:", a, "ΔR=200±50:", b,
          "(ΔR>0 must calibrate younger)")
    assert max(x[1] for x in b) < max(x[1] for x in a)
    return worst <= 15


if __name__ == "__main__":
    import sys
    if "--selftest" in sys.argv:
        sys.exit(0 if _selftest() else 1)
