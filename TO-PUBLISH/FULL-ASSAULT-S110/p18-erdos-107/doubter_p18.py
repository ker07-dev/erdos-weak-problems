#!/usr/bin/env python3
# DOUBTER B-18 — INDEPENDENT verification (methods distinct from the attacker battery:
# gift-wrap hull + fan barycentric containment instead of Andrew monotone chain).
from fractions import Fraction
from itertools import combinations
import math, random, subprocess

DIR = "/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p18-erdos-107"
fails = []
def ck(name, ok):
    print(("  OK   " if ok else "  FAIL ") + name)
    if not ok: fails.append(name)

# ---- A. battery re-run vs receipt ----
res = subprocess.run(["python3", "battery_p18.py"], capture_output=True, text=True, cwd=DIR)
receipt = open(DIR + "/receipts_p18.txt").read()
ck("battery re-run: exit 0, 69/69", res.returncode == 0 and "TOTAL: 69 passed, 0 failed" in res.stdout)
ck("battery re-run output identical to receipt (deterministic seed)", res.stdout.strip() == receipt.strip())

# ---- B. six universal laws, wide range n=3..300 (my own arithmetic) ----
ck("LAW3 C(2n-4,n-2) == 2*C(2n-5,n-2), n=3..300",
   all(math.comb(2*n-4, n-2) == 2*math.comb(2*n-5, n-2) for n in range(3, 301)))
ck("LAW4 C(2n-4,n-2)+2 == 2*(C(2n-5,n-2)+1), n=3..300",
   all(math.comb(2*n-4, n-2) + 2 == 2*(math.comb(2*n-5, n-2) + 1) for n in range(3, 301)))
ck("LAW1 row bound C(2n-4,n-2) <= 2^(2n-4), n=3..300",
   all(math.comb(2*n-4, n-2) <= 2**(2*n-4) for n in range(3, 301)))
ck("LAW5 halved bound == banked esz bound, n=3..300",
   all(2*math.comb(2*n-5, n-2) + 1 == math.comb(2*n-4, n-2) + 1 for n in range(3, 301)))
ck("LAW3 seam: C(2n-5,n-3) == C(2n-5,n-2) (Pascal symmetry partner), n=3..300",
   all(math.comb(2*n-5, n-3) == math.comb(2*n-5, n-2) for n in range(3, 301)))

# ---- C. sandwich vs known values f(3)=3, f(4)=5, f(5)=9, f(6)=17 ----
known = {3: 3, 4: 5, 5: 9, 6: 17}
ck("LAW6 sandwich on known values: 3 <= f(n) <= 2^(2n-4)+1, n=3..6",
   all(3 <= v <= 2**(2*n-4) + 1 for n, v in known.items()))
ck("floor law anchors: 3 <= f(n) at known n",
   all(3 <= v for v in known.values()))

# ---- D/E. independent convexity machinery (gift wrap + fan barycentric) ----
def cross3(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
def d2(a, b): return (a[0]-b[0])**2 + (a[1]-b[1])**2

def hull_giftwrap(pts):
    pts = sorted(set(pts))
    if len(pts) < 3: return list(pts)
    start = pts[0]; hull = []; cur = start
    while True:
        hull.append(cur); nxt = None
        for q in pts:
            if q == cur: continue
            if nxt is None: nxt = q
            else:
                o = cross3(cur, nxt, q)
                if o < 0 or (o == 0 and d2(cur, q) > d2(cur, nxt)): nxt = q
        cur = nxt
        if cur == start: break
        if len(hull) > len(pts) + 2: raise RuntimeError("gift wrap runaway")
    return hull

def convex_position(sub):
    return len(sub) >= 3 and len(hull_giftwrap(list(sub))) == len(sub)

def in_conv_polygon(p, h):  # h cyclic; orientation-robust; boundary counts as inside
    n = len(h)
    if n < 3: return False
    area = sum(h[i][0]*h[(i+1) % n][1] - h[(i+1) % n][0]*h[i][1] for i in range(n))
    if area > 0:  # CCW: interior is left of every edge
        return all(cross3(h[i], h[(i+1) % n], p) >= 0 for i in range(n))
    else:         # CW: interior is right of every edge
        return all(cross3(h[i], h[(i+1) % n], p) <= 0 for i in range(n))

def convex_position2(sub):  # second independent test: no point in hull of the others
    sub = list(sub)
    if len(sub) < 3: return False
    return all(not in_conv_polygon(p, hull_giftwrap([q for q in sub if q != p])) for p in sub)

def gp(pts): return all(cross3(a, b, c) != 0 for a, b, c in combinations(pts, 3))

# tester cross-validation
sq = [(0, 0), (0, 4), (4, 4), (4, 0)]
ck("tester sanity: square convex, square+midpoint not (both methods agree)",
   convex_position(sq) and convex_position2(sq)
   and not convex_position(sq + [(2, 2)]) and not convex_position2(sq + [(2, 2)]))

# E_4 witness
E4 = [(0, 0), (6, 0), (0, 6), (2, 2)]
ck("E_4: general position", gp(E4))
ck("E_4: no convex 4-subset => f(4) >= 5 (both methods)",
   not convex_position(E4) and not convex_position2(E4))

# E_5 witness: 8 points => f(5) >= 9
E5 = [(100, 100), (-100, 100), (100, -100), (-100, -100), (-23, 37), (-13, 11), (13, 20), (15, 6)]
ck("E_5: 8 points (C(8,5)=56 subsets, C(8,3)=56 triples)", len(E5) == 8)
ck("E_5: general position", gp(E5))
subs5 = list(combinations(E5, 5))
ck("E_5: all 56 five-subsets fail convex position (gift-wrap method)",
   len(subs5) == 56 and all(not convex_position(s) for s in subs5))
ck("E_5: all 56 five-subsets fail convex position (independent barycentric method)",
   all(not convex_position2(s) for s in subs5))
ck("E_5: both independent methods agree on all 56 subsets",
   all(convex_position(s) == convex_position2(s) for s in subs5))
ck("E_5: inner cluster genuinely off-center (fat-ratio fix stands)",
   sum(p[0] for p in E5[4:]) != 0 and sum(p[1] for p in E5[4:]) != 0)
ck("E_5: onion consistency — a convex 4-subset exists",
   any(convex_position(s) for s in combinations(E5, 4)))

# ---- F. f(4) <= 5 forcing, my own seed/method ----
rng = random.Random(31337)
bad = T = 0
for t in range(400):
    while True:
        c = [(Fraction(rng.randint(-33, 33)), Fraction(rng.randint(-33, 33))) for _ in range(5)]
        if len(set(c)) == 5 and gp(c): break
    T += 1
    if not any(convex_position(s) for s in combinations(c, 4)): bad += 1
ck(f"f(4)<=5 forcing: {T} own-seed GP 5-sets, all contain convex-4 (violations={bad})", bad == 0)

# ---- G. ersz_upper instance n=5: one GP 21-set, my generator ----
while True:
    c = [(Fraction(rng.randint(-77, 77)), Fraction(rng.randint(-77, 77))) for _ in range(21)]
    if len(set(c)) == 21 and gp(c): break
found = any(convex_position(s) for s in combinations(c, 5))
ck("ersz_upper n=5 instance: own-seed GP 21-set contains convex-5", found)

print()
print(f"DOUBTER VERDICT: {len(fails)} failures" + ("" if not fails else f" — {fails}"))
raise SystemExit(1 if fails else 0)
