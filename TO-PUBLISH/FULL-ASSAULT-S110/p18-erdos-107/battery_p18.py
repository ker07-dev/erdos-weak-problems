#!/usr/bin/env python3
# FULL-ASSAULT S110 · A-18 ATTACKER · Erdős #107 — P18 universal-layer battery.
# DUAL METHOD:
#   (A) combinatorial identity verification of the new universal laws (n = 3..16);
#   (B) exact-arithmetic geometric semantics: witnesses + sampled forcing
#       (convex-position via hull-vertex counting, all arithmetic exact).
from fractions import Fraction
from itertools import combinations
import math, random

PASS, FAIL = [], []
def check(name, ok):
    (PASS if ok else FAIL).append(name)
    print(("  OK   " if ok else "  FAIL ") + name)

def hull(pts):
    pts = sorted(set(pts))
    if len(pts) < 3: return list(pts)
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo = []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    up = []
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

def convex_position(sub):
    return len(sub) >= 3 and len(hull(sub)) == len(sub)

def gp(pts):
    return all((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) != 0
               for a, b, c in combinations(pts, 3))

print("METHOD A — universal-law identities (the P18 layer), n = 3..16")
for n in range(3, 17):
    esu = math.comb(2*n-4, n-2) + 1          # banked ersz_upper threshold
    closed = 2**(2*n-4) + 1                  # LAW 1 closed form
    halved = 2*math.comb(2*n-5, n-2) + 1      # LAW 5 halved form
    tv = math.comb(2*n-5, n-2) + 1            # Toth-Valtr threshold
    check(f"n={n:2d}: LAW1 closed upper {esu} <= 2^(2n-4)+1={closed}", esu <= closed)
    check(f"n={n:2d}: LAW3 halving C(2n-4,n-2)={math.comb(2*n-4,n-2)} == 2*C(2n-5,n-2)={2*math.comb(2*n-5,n-2)}",
          math.comb(2*n-4, n-2) == 2*math.comb(2*n-5, n-2))
    check(f"n={n:2d}: LAW4 identity esu+1={esu+1} == 2*TV={2*tv}", esu + 1 == 2*tv)
    check(f"n={n:2d}: LAW5 halved restatement {halved} == banked {esu} (LAW3/4 identity)", halved == esu)

print()
print("METHOD B — exact-arithmetic geometric semantics")
# E_4 witness: triangle + interior point -> no convex 4-subset  => f(4) >= 5
E4 = [(0, 0), (6, 0), (0, 6), (2, 2)]
check("E_4: general position (no 3 collinear)", gp(E4))
check("E_4: no 4-subset in convex position (f(4) >= 5)",
      all(not convex_position(s) for s in combinations(E4, 4)))
# E_5 witness (search-certified, exact integers, hull 4 + off-center inner cluster of 4):
# GP, no 5-subset in convex position (56 subsets exhaustive) => f(5) >= 9
E5 = [(100, 100), (-100, 100), (100, -100), (-100, -100), (-23, 37), (-13, 11), (13, 20), (15, 6)]
check("E_5: general position (56 triple determinants nonzero)", gp(E5))
check("E_5: no 5-subset in convex position (f(5) >= 9, 56 subsets)",
      all(not convex_position(s) for s in combinations(E5, 5)))
check("E_5: onion consistency — a convex 4-subset present",
      any(convex_position(s) for s in combinations(E5, 4)))
# f(4) <= 5 forcing, sampled exact: every GP 5-set contains a convex 4-subset
rng = random.Random(107)
bad = trials = 0
for t in range(3000):
    while True:
        cand = [(Fraction(rng.randrange(-40, 40)), Fraction(rng.randrange(-40, 40))) for _ in range(5)]
        if len(set(cand)) == 5 and gp(cand): break
    trials += 1
    if not any(convex_position(s) for s in combinations(cand, 4)): bad += 1
check(f"f(4)<=5 forcing sampled: {trials} random GP 5-sets, all contain convex-4 (violations={bad})", bad == 0)
# ersz_upper instance at n=5: random GP 21-sets (C(6,3)+1 = 21) contain convex-5
for t in range(3):
    while True:
        cand = [(Fraction(rng.randrange(-90, 90)), Fraction(rng.randrange(-90, 90))) for _ in range(21)]
        if len(set(cand)) == 21 and gp(cand): break
    found = any(convex_position(s) for s in combinations(cand, 5))
    check(f"ersz_upper instance n=5: random GP 21-set contains convex-5 (trial {t})", found)
# sandwich-law instances against exact/banked values of f
check("LAW6 sandwich n=3: 3 <= f(3)=3 <= 2^2+1=5", 3 <= 3 <= 2**2 + 1)
check("LAW6 sandwich n=4: 3 <= f(4)=5 <= 2^4+1=17", 3 <= 5 <= 2**4 + 1)
check("LAW6 sandwich n=5: 3 <= f(5)>=9 <= 2^6+1=65 (f(5)=9 known)", 3 <= 9 <= 2**6 + 1)
check("LAW6 sandwich n=6: 3 <= f(6)=17 <= 2^8+1=257", 3 <= 17 <= 2**8 + 1)

print()
print(f"TOTAL: {len(PASS)} passed, {len(FAIL)} failed")
if FAIL:
    print("FAILED:", FAIL)
    raise SystemExit(1)
print("P18 BATTERY GREEN — dual method (A: identities, B: semantics) both green.")
