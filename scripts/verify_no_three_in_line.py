#!/usr/bin/env python3
"""Independent check of the numbers behind the profile's signature visual.

The visual in assets/signature/ is drawn from "The No-Three-in-a-Line Problem
on 3 x n Grids" (https://yangsy57272.github.io/assets/No-Three-In-Line.pdf).
This script re-derives its claims with code written separately from the
paper's own listing, so nothing on the profile rests on copied numbers:

1. The universal six-point construction A={1,2}, B={0,2}, C={0,1} has no
   three collinear points (checked geometrically, over all 20 triples).
2. The arithmetic criterion (A + C) and 2B disjoint agrees with a pure
   geometric brute force for every six-point layout on 3 x n, n <= 7.
3. The raw count R(n) and the symmetry-reduced count N(n) match Table 1 of
   the paper for 3 <= n <= MAX_N (default 12; pass --full for n <= 20).

Standard library only. Run:  python3 scripts/verify_no_three_in_line.py
"""
from __future__ import annotations

import sys
from itertools import combinations

# Table 1 of the paper: n -> (R(n), N(n)).
PAPER_TABLE = {
    3: (2, 1), 4: (52, 17), 5: (348, 98), 6: (1_506, 408), 7: (4_688, 1_234),
    8: (12_400, 3_226), 9: (28_160, 7_250), 10: (58_500, 14_980),
    11: (111_310, 28_361), 12: (200_100, 50_835), 13: (339_772, 86_080),
    14: (554_582, 140_252), 15: (869_708, 219_574), 16: (1_324_736, 334_068),
    17: (1_959_008, 493_468), 18: (2_832_840, 713_016),
    19: (4_004_250, 1_007_081), 20: (5_560_500, 1_397_685),
}

UNIVERSAL = ({1, 2}, {0, 2}, {0, 1})  # rows y=0, y=1, y=2


def points(a, b, c):
    return [(x, 0) for x in a] + [(x, 1) for x in b] + [(x, 2) for x in c]


def no_three_collinear(pts) -> bool:
    for (x1, y1), (x2, y2), (x3, y3) in combinations(pts, 3):
        if (x2 - x1) * (y3 - y1) == (x3 - x1) * (y2 - y1):
            return False
    return True


def criterion(a, b, c) -> bool:
    return not ({p + q for p in a for q in c} & {2 * m for m in b})


def counts(n: int) -> tuple[int, int]:
    pairs = list(combinations(range(n), 2))
    raw, orbits = 0, set()
    for a in pairs:
        for c in pairs:
            ac = {a[0] + c[0], a[0] + c[1], a[1] + c[0], a[1] + c[1]}
            for b in pairs:
                if 2 * b[0] in ac or 2 * b[1] in ac:
                    continue
                raw += 1
                s = points(a, b, c)
                images = (
                    s,
                    [(n - 1 - x, y) for x, y in s],
                    [(x, 2 - y) for x, y in s],
                    [(n - 1 - x, 2 - y) for x, y in s],
                )
                if n == 3:  # the 3 x 3 grid is square: add the 4 diagonal symmetries
                    images += tuple([(y, x) for x, y in t] for t in images)
                orbits.add(min(tuple(sorted(t)) for t in images))
    return raw, len(orbits)


def main() -> int:
    max_n = 20 if "--full" in sys.argv else 12
    ok = True

    assert no_three_collinear(points(*UNIVERSAL)), "universal construction fails"
    print("universal construction A={1,2} B={0,2} C={0,1}: no three collinear")

    for n in range(3, 8):
        for a, b, c in ((a, b, c) for a in combinations(range(n), 2)
                        for b in combinations(range(n), 2)
                        for c in combinations(range(n), 2)):
            if criterion(a, b, c) != no_three_collinear(points(a, b, c)):
                print(f"criterion disagrees with brute force at n={n}: {a} {b} {c}")
                return 1
    print("sumset criterion == geometric brute force for every layout, n <= 7")

    for n in range(3, max_n + 1):
        got = counts(n)
        match = got == PAPER_TABLE[n]
        ok &= match
        print(f"n={n:2d}  R={got[0]:>9,}  N={got[1]:>9,}  {'matches' if match else 'MISMATCH'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
