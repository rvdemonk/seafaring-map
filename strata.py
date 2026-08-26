#!/usr/bin/env python3
"""Region strata for the pre-registered p3k14c test (referee finding 1).

The permutation null is DEFINED by these strata, so they must exist as an
explicit committed vector, not as English phrases. Assignment is by
ordered rules over lon/lat (first match wins); the Arabian and Iranian
Gulf shores, which no rectangle can separate, are split by which side of
the Gulf's long axis a segment falls on.

Degenerate-stratum rules (fixed now):
  - a stratum with zero site segments contributes nothing to the shuffle
    (harmless);
  - a stratum where EVERY segment hosts a site admits no shuffle and is
    dropped from observed and permuted statistics alike;
  - a stratum with fewer than MIN_SEGMENTS segments is merged into the
    named neighbour in MERGE_INTO before any data are seen.

Writes data/strata.json: per-segment integer labels, level names, counts,
and the SHA-256 of segments.npz. Also draws strata_map.png for the
record.
"""

import hashlib
import json
from pathlib import Path

import numpy as np

DATA = Path(__file__).parent / "data"
MIN_SEGMENTS = 15

# Gulf long axis: NW head to Hormuz. Sign of the cross product separates
# the Arabian (SW) from the Iranian (NE) shore.
AXIS_A = (47.8, 29.5)
AXIS_B = (56.0, 25.9)
# NOTE: mid-Gulf islands (Lavan, Kish) sit near the axis and may fall on
# either side; mainland shores classify correctly. Declared, not tuned.

NAMES = [
    "gulf_head",        # Mesopotamia / Kuwait / paleo lobe
    "gulf_arabia",      # Saudi, Bahrain, Qatar, UAE Gulf shore
    "gulf_iran",        # Iranian Gulf shore
    "oman_peninsula",   # Musandam, UAE east coast, Batinah to Ras al-Hadd
    "s_arabia",         # Aden to Dhofar/Duqm
    "makran",           # north shore of the Gulf of Oman + Makran to Karachi
    "indus",            # Karachi to the delta and western Rann
    "gujarat",          # Kutch, Rann shores, Kathiawar, Khambhat, Konkan
]

MERGE_INTO = {          # applied only if a stratum lands under MIN_SEGMENTS
    "gulf_head": "gulf_arabia",
    "gulf_iran": "gulf_arabia",
    "indus": "gujarat",
    "makran": "indus",
    "oman_peninsula": "s_arabia",
    "gulf_arabia": "oman_peninsula",
    "s_arabia": "makran",
    "gujarat": "indus",
}


def side_of_axis(lon, lat):
    ax, ay = AXIS_A
    bx, by = AXIS_B
    return (bx - ax) * (lat - ay) - (by - ay) * (lon - ax)


def assign(lon, lat):
    """Ordered rules, first match wins. Returns stratum name per segment."""
    n = len(lon)
    out = np.empty(n, dtype=object)
    for k in range(n):
        lo, la = lon[k], lat[k]
        if la > 28.8 and lo < 49.7:
            out[k] = "gulf_head"
        elif 22.3 < la < 26.5 and 55.8 <= lo < 60.0:
            out[k] = "oman_peninsula"
        elif la > 23.8 and lo < 56.8:
            # inside the Gulf basin: split by axis side
            out[k] = "gulf_arabia" if side_of_axis(lo, la) < 0 else "gulf_iran"
        elif la >= 24.6 and 56.8 <= lo < 66.6:
            out[k] = "makran"
        elif lo < 57.5 and la < 22.3:
            out[k] = "s_arabia"
        elif 66.6 <= lo < 69.3 and la > 23.3:
            out[k] = "indus"
        elif lo >= 69.3 or (lo >= 68.9 and la < 24.0):
            out[k] = "gujarat"
        elif la >= 22.3 and lo < 66.6:
            out[k] = "makran"      # Iranian Makran coast below 24.6N bights
        else:
            out[k] = "s_arabia"    # Socotra-area islets, southern residue
    return out


def merge_small(labels):
    """Apply MERGE_INTO until every remaining stratum >= MIN_SEGMENTS."""
    labels = labels.copy()
    while True:
        names, counts = np.unique(labels, return_counts=True)
        small = [n for n, c in zip(names, counts) if c < MIN_SEGMENTS]
        if not small:
            return labels
        name = min(small, key=lambda n: dict(zip(names, counts))[n])
        target = MERGE_INTO[name]
        while target not in names or target == name:
            target = MERGE_INTO[target]
        labels[labels == name] = target


def main():
    seg = np.load(DATA / "segments.npz")
    sha = hashlib.sha256((DATA / "segments.npz").read_bytes()).hexdigest()
    lon, lat = seg["seg_lon"], seg["seg_lat"]

    labels = merge_small(assign(lon, lat))
    names = sorted(set(labels), key=NAMES.index)
    idx = np.array([names.index(l) for l in labels])

    counts = {n: int((labels == n).sum()) for n in names}
    out = {"segments_sha256": sha, "n_segments": len(lon),
           "min_segments": MIN_SEGMENTS, "names": names,
           "labels": idx.tolist(), "counts": counts}
    with open(DATA / "strata.json", "w") as f:
        json.dump(out, f)
    print("strata:", counts)

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(14, 9))
    for i, n in enumerate(names):
        m = idx == i
        ax.scatter(lon[m], lat[m], s=14, label=f"{n} ({m.sum()})")
    ax.legend(fontsize=9)
    ax.set_aspect(1 / np.cos(np.radians(22)))
    ax.set_title("Pre-registered region strata")
    fig.tight_layout()
    fig.savefig("strata_map.png", dpi=130)
    print("Wrote data/strata.json, strata_map.png")


if __name__ == "__main__":
    main()
