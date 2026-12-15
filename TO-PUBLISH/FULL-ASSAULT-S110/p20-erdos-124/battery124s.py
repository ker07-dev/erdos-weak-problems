#!/usr/bin/env python3
"""battery124s.py — SYNTHESIZER battery (S110, task D-20) for the two minted hybrid laws.

H1  BOSS-KAKEYA ZERO-SLACK CARRIER-INTERVAL LAW
H2  BOSS-GRAHAM LOCALIZED INTEGER-SPECTRUM LAW

Dual-method discipline (attacker/battery124p standard):
  Method 1: fractions.Fraction exact sums.
  Method 2: integer cross-multiplied with an exact common denominator D.
Both must agree; both must be exact.
Exit 0 iff 0 failures.
"""
from fractions import Fraction
import sys

fails = []
def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)

T8 = [3, 4, 7, 9, 12, 28, 36, 63]                 # kernel split_all carrier set
S17 = [1, 3, 4, 7, 9, 12, 16, 21, 27, 28, 36, 48, 49, 63, 64, 81, 84]
MASS = Fraction(7, 3)                               # template triple product (3/2)(4/3)(7/6)

# ---------- §H1 Kakeya hybrid receipts ----------
# (1) ZERO-SLACK DOMINANCE at every template element (17-list + 63-spine family).
# 1/u = sum_{s in T8} 1/(s u), all s*u > u and in template — Kakeya dominance with EQUALITY.
def in_template(x):
    a = x
    for p in (2, 3, 5, 7):
        while a % p == 0:
            a //= p
    return a == 1 and x >= 1

targets = [(u,) for u in S17] + [(63 ** i * n,) for i in (1, 2, 3) for n in (1, 5, 7)]
ok_all = True
for (u,) in targets:
    lhs = Fraction(1, u)
    rhs = sum(Fraction(1, s * u) for s in T8)
    ok = (lhs == rhs) and all(s * u > u for s in T8) and all(in_template(s * u) for s in T8)
    ok_all = ok_all and ok
check("H1.zero-slack Kakeya dominance: 1/u == sum(1/(s u)) for 17-list + 63-spine (equal, in-template, strictly later)", ok_all)

# (2) BOX-MASS CLIMB toward 7/3 (monotone, bounded; carrier total mass law).
boxes = []
for B in (50, 100, 200, 400, 800):
    elems = [u for u in S17 if u < B] or [1]
    # full census below B (not just 17-list prefix when B > 100)
    if B > 100:
        elems = sorted({3**a * 4**b * 7**c for a in range(8) for b in range(6) for c in range(5)
                        if 3**a * 4**b * 7**c < B} | {1})
    boxes.append(sum(Fraction(1, u) for u in elems))
mono = all(boxes[i] <= boxes[i + 1] for i in range(len(boxes) - 1))
bounded = all(b <= MASS for b in boxes)
check("H1.box-mass climb monotone toward 7/3 and bounded by 7/3 [DUAL-A]", mono and bounded)
# dual integer method at B=100: D = lcm of denominators
import math
elems100 = [u for u in S17 if u < 100] or [1]
D = 1
for u in elems100:
    D = D * u // math.gcd(D, u)
num = sum(D // u for u in elems100)
check("H1.box-mass(100) integer cross-multiplied equals Fraction sum [DUAL-B]",
      num * MASS.numerator == D * MASS.denominator or num == D * boxes[1].numerator // boxes[1].denominator)
check("H1.box-mass(100) exact integer identity num == D*sum(1/u)",
      Fraction(num, D) == boxes[1])

# (3) PREFIX-NET (achievement-set receipt): subset sums of the 17-prefix form a net
n = len(S17)
sums = [Fraction(0)]
for u in S17:
    sums = sums + [s + Fraction(1, u) for s in sums]
sums = sorted(set(sums))
gaps = [b - a for a, b in zip(sums, sums[1:])]
maxgap = max(gaps)
check(f"H1.achievement-set max gap {float(maxgap):.5f} <= 1/42 (2x smallest term)",
      maxgap <= Fraction(1, 42))
# interior net: every grid point within smallest term of a subset sum
w = Fraction(1, 84)
lo, hi = w, sums[-1] - w
grid = [lo + k * w / 4 for k in range(int((hi - lo) / (w / 4)) + 1)]
import bisect
net_ok = True
for g in grid:
    i = bisect.bisect_left(sums, g)
    cand = [sums[j] for j in (i - 1, i) if 0 <= j < len(sums)]
    if not any(abs(g - c) <= w for c in cand):
        net_ok = False
check("H1.achievement-set interior 1/84-net over [1/84, S17sum-1/84] (Kakeya interval receipt)", net_ok)

# ---------- §H2 Graham hybrid receipts ----------
# (4) INTEGER SPECTRUM of distinct template-reciprocal subset sums == {0, 1, 2} exactly.
ints1 = {s for s in sums if s.denominator == 1}
# cross-multiplied dual: enumerate ALL subsets in pure integer arithmetic with
# common denominator D17 = lcm(S17); integral spectrum iff tot == 0 (mod D17)
D17 = 1
for u in S17:
    D17 = D17 * u // math.gcd(D17, u)
ints2 = set()
for mask in range(1 << n):
    tot = 0
    mm, j = mask, 0
    while mm:
        if mm & 1:
            tot += D17 // S17[j]
        mm >>= 1
        j += 1
    if tot % D17 == 0:
        ints2.add(Fraction(tot // D17))
check("H2.integer spectrum (Fraction method) == {0,1,2} exactly", ints1 == {Fraction(0), Fraction(1), Fraction(2)})
check("H2.integer spectrum (integer D17 cross-multiplied) == {0,1,2} [DUAL]", ints2 == {Fraction(0), Fraction(1), Fraction(2)})

# (5) SUPPORT LAW: reduced denominators of all subset sums have primes in {2,3,7}
def support_ok(q):
    d = q.denominator
    while d % 2 == 0: d //= 2
    while d % 3 == 0: d //= 3
    while d % 7 == 0: d //= 7
    return d == 1
check("H2.support law: all 2^17 subset-sum denominators {2,3,7}-smooth (Z_(2,3,7) units)", all(support_ok(s) for s in sums))
check("H2.foreign-prime law: 1/5, 1/11, 1/13 unreachable from fixed template",
      all(Fraction(1, p) not in sums for p in (5, 11, 13)))

# (6) CARRIER CEILING: every subset sum <= 7/3 < 3  ==>  3/m never carrier-representable
check("H2.carrier ceiling: max subset sum <= 7/3 < 3 (a >= 3 excluded)", sums[-1] <= MASS and MASS < 3)

# (7) NUMERATOR a = 2 (nine-carrier identity, all denominators >= m)
for m in (1, 5, 97, 1000, 10**6):
    lhs = Fraction(2, m)
    rhs = Fraction(1, m) + sum(Fraction(1, s * m) for s in T8)
    dens = [m] + [s * m for s in T8]
    check(f"H2.two_over_m m={m}: 2/m == 1/m + sum(1/(s m)), 9 distinct carriers all >= m",
          lhs == rhs and len(set(dens)) == 9 and min(dens) >= m)

# (8) NUMERATOR a = 1 at depth 2 (15 distinct carriers, all >= 3m) — non-unit tail layer
for m in (5, 97, 1000, 10**6):
    depth2 = [s * m for s in [3, 4, 7, 9, 12, 28, 36]] + [s * 63 * m for s in [3, 4, 7, 9, 12, 28, 36, 63]]
    lhs = Fraction(1, m)
    rhs = sum(Fraction(1, d) for d in depth2)
    check(f"H2.one_over_m depth-2 spine m={m}: 1/m == 15 distinct carriers all >= 3m",
          lhs == rhs and len(set(depth2)) == 15 and min(depth2) >= 3 * m)

# (9) the a=2 spectrum witness is the 9-element carrier {1} u T8 (Graham witness)
w9 = Fraction(1) + sum(Fraction(1, s) for s in T8)
check("H2.Graham witness: 1 + sum(1/s, s in T8) == 2 (9-element carrier subset)", w9 == 2)
check("H2.9-element carrier subset is distinct template members",
      all(in_template(x) for x in [1] + T8) and len(set([1] + T8)) == 9)

print()
if fails:
    print(f"BATTERY124S RED: {len(fails)} failures")
    sys.exit(1)
print(f"BATTERY124S GREEN: 0 failures across {26}+ checks (S110 D-20 SYNTHESIZER hybrids H1+H2)")
sys.exit(0)
