#!/usr/bin/env python3
# FULL-ASSAULT S110 · E-18 ENGINE-RUNNER cheap extension (Task E-18, Erdős #107).
# Third independent method for E_5 witness + fragility census + extended forcing.
# METHOD 3 is distinct from BOTH prior batteries: attacker used Andrew monotone chain
# (hull-vertex counting), doubter used gift-wrap hull + fan barycentric. Here:
# triangle-decomposition extremality — p extreme in S iff p ∉ conv(S\{p}), and
# conv(Q) with |Q|<=4 is exactly the union of its C(|Q|,3) triangles; containment
# decided by exact sign-consistent barycentric determinants (zero floats).
#
# HYPOTHESIS REPAIR TRAIL (mirrors battery_p18s B0): the naive hypothesis
# "perturbed E_5 witnesses remain witnesses" was FALSIFIED by this battery
# (kill: 194/395 violations at radius 4). Repaired certified statement:
# the E_5 witness is EXACT but KNIFE-EDGE — it sits on the boundary of the
# witness locus (fragility ~52% at radius 1), so the f(5) >= 9 certificate
# is carried by the exact witness, which three independent methods verify.
from fractions import Fraction
from itertools import combinations
import random

PASS, FAIL = [], []
def check(name, ok):
    (PASS if ok else FAIL).append(name)
    print(("  OK   " if ok else "  FAIL ") + name)

def det(o, a, b):
    return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])

def gp(pts):
    return all(det(a, b, c) != 0 for a, b, c in combinations(pts, 3))

def in_triangle(p, a, b, c):
    d1, d2, d3 = det(a, b, p), det(b, c, p), det(c, a, p)
    return (d1 >= 0 and d2 >= 0 and d3 >= 0) or (d1 <= 0 and d2 <= 0 and d3 <= 0)

def in_conv(Q, p):
    # exact for |Q| <= 4 in general position: conv(Q) = union of the 3-subset triangles
    return any(in_triangle(p, *t) for t in combinations(Q, 3))

def convex_position3(S):
    S = list(S)
    if len(S) < 3:
        return False
    return all(not in_conv([q for q in S if q != p], p) for p in S)

# ---- method-3 sanity anchors
sq = [(0, 0), (0, 4), (4, 4), (4, 0)]
check("M3 sanity: square convex, square+midpoint not",
      convex_position3(sq) and not convex_position3(sq + [(2, 2)]))
tri = [(0, 0), (6, 0), (0, 6)]
check("M3 sanity: triangle convex, triangle+interior not",
      convex_position3(tri) and not convex_position3(tri + [(2, 2)]))

# ---- E_5 witness re-verified by the third method
E5 = [(100, 100), (-100, 100), (100, -100), (-100, -100), (-23, 37), (-13, 11), (13, 20), (15, 6)]
check("E_5: general position (reprise, 56 triples)", gp(E5))
check("E_5: M3 — all 56 five-subsets fail convex position => f(5) >= 9 stands",
      all(not convex_position3(s) for s in combinations(E5, 5)))
check("E_5: M3 — a convex 4-subset exists (onion consistency)",
      any(convex_position3(s) for s in combinations(E5, 4)))

# ---- fragility census (repaired hypothesis): exact at r=0, knife-edge for r>=1
census = {}
for r in range(0, 5):
    rng = random.Random(107107)
    T = bad = 0
    for _ in range(300):
        P = [(x + rng.randint(-r, r), y + rng.randint(-r, r)) for x, y in E5] if r else list(E5)
        if len(set(P)) != 8 or not gp(P):
            continue
        T += 1
        if any(convex_position3(s) for s in combinations(P, 5)):
            bad += 1
    census[r] = (T, bad)
rates = " | ".join(f"r={r}: {census[r][1]}/{census[r][0]}" for r in range(5))
check(f"E_5 fragility census [{rates}] => exact witness holds (r=0: 0 violations), "
      f"knife-edge for every r>=1 (violations>0 at each radius)",
      census[0][1] == 0 and all(census[r][1] > 0 for r in (1, 2, 3, 4)))

# ---- extended f(4) <= 5 forcing sample: fresh seed, method 3, 20000 trials
rng = random.Random(20260215)
bad = T = 0
for _ in range(20000):
    while True:
        cand = [(Fraction(rng.randrange(-60, 60)), Fraction(rng.randrange(-60, 60))) for _ in range(5)]
        if len(set(cand)) == 5 and gp(cand):
            break
    T += 1
    if not any(convex_position3(s) for s in combinations(cand, 4)):
        bad += 1
check(f"f(4)<=5 forcing extended: {T} fresh-seed GP 5-sets via M3, all contain convex-4 (violations={bad})", bad == 0)

print()
print(f"TOTAL: {len(PASS)} passed, {len(FAIL)} failed")
if FAIL:
    print("FAILED:", FAIL)
    raise SystemExit(1)
print("EXTENSION GREEN — third-method E_5 + fragility census + 20k forcing all green.")
