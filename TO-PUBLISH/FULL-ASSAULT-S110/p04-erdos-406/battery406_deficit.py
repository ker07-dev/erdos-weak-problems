#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
battery406_deficit.py — THE DEFICIT-WINDOW DUAL-METHOD BATTERY
FULL-ASSAULT-S110 / p04-erdos-406 / ATTACKER round (A04 retry).

Verifies (dual-method, exact integer arithmetic, ALL GREEN required):
  T1  THE RATIONAL CERTIFICATES  2^84 < 3^53 (log3 2 < 53/84);
      3^17 < 2^27 (log3 2 > 17/27); float cross-check of the sandwich.
  T2  THE DEFICIT WINDOW ON THE RIDERS  K in {0,1,4} (the census riders):
      i_max by ternary digit scan (A) and by power bisection (B); the D1/D2
      laws 42*i_max <= 53*K and 34*K <= 27*i_max + 9; the D-window
      31*K <= 42*D and 27*D < 20*K + 10 with D := 2K - i_max.
  T3  THE D1 LAW (lower face) UNIVERSAL  all K <= 240 (not just Cantorian):
      ternaryLog3(4^K) by digit scan (A) and bisection (B); 42*L <= 53*K.
  T4  THE WINDOW GEOMETRY + THE WINDOW KILL SET  K in [1, 2000]: on every
      K with a nonempty i_max-interval [ceil((34K-9)/27), floor(53K/42)] the
      width is <= K//378 + 2; the K whose window is EMPTY are unconditionally
      DEAD (no integer M satisfies both deficit laws) — cross-checked against
      the direct ternary digit scan of 4^K for K in [1,120]: every
      window-killed K owns a trit 2.
  T5  THE K0 COLLISION  K in [251, 400]: D_min := 2K - floor(53K/42) >= 186
      — every hypothetical Cantorian rider above the boundary violates
      CAP(185); exactness at the boundary: K = 250 -> D_min = 185
      (CAP(185) is EXACTLY borderline at K0 = 251); 42*185 = 7770 vs
      31*250 = 7750 vs 31*251 = 7781 (the kernel's omega face).
  T6  THE COMPOSITION CERTIFICATE  census: all 2^j, j <= 520, ternary digit
      scan (A) + greedy support reconstruction (B): the 0/1-ternary powers of
      two are exactly {1, 4, 256}; plus 62*K <= 15540 <=> K <= 250.
  T7  THE PERIOD LAW  3^(2^j) = 1 mod 2^(j+2), j in [1,12]; exactness:
      (3^(2^j) - 1)/2^(j+2) odd (period is EXACTLY 2^j); periodicity
      3^(p + q*2^j) = 3^p mod 2^(j+2) for random (p, q, j).
  T8  THE OCCUPANCY RUNG  t in {3,4,5}: rider 256 class-lifted sums = 0
      mod 2^t; random subsets S of [0,32): termwise congruence
      (sum 3^i) mod 2^t == (sum 3^(i mod 2^(t-2))) mod 2^t, and when the
      digit-sum is 0 mod 2^t the class-lifted sum is too.

Marker: ERDOS406_DEFICITWINDOW_BATTERY_GREEN
"""

import math
import random
from fractions import Fraction

random.seed(1104064)
RESULTS = []


def gate(name, ok, detail=""):
    RESULTS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name + (" | " + detail if detail else ""))
    return ok


def v2_scan(n):
    if n == 0:
        return 0
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def floor_log3_bisect(n):  # method B: bisection on exact powers
    if n < 3:
        return 0
    k, p = 1, 3
    while p * 3 <= n:
        k += 1
        p *= 3
    return k


def floor_log3_div(n):  # method A2: repeated division
    k = 0
    while n >= 3:
        n //= 3
        k += 1
    return k


def ternary_digits(n):  # exact base-3 digit list, least significant first
    ds = []
    while n > 0:
        ds.append(n % 3)
        n //= 3
    return ds


def support_positions(n):  # positions of the 1-trits of a 0/1-ternary value
    return [i for i, d in enumerate(ternary_digits(n)) if d == 1]


def is_01_ternary(n):  # method A: digit scan
    return all(d in (0, 1) for d in ternary_digits(n))


def is_01_ternary_recon(n):  # method B: greedy support reconstruction
    if n <= 0:
        return n == 0
    pos, rest = [], n
    while rest > 0:
        k = floor_log3_bisect(rest)
        if 3**k * 2 <= rest:  # would need a trit 2
            return False
        pos.append(k)
        rest -= 3**k
    return True


# ---------------- T1: the rational certificates ----------------
ok = True
ok &= gate("T1a 2^84 < 3^53 (log3 2 < 53/84)", 2**84 < 3**53,
           "2^84=%d.. 3^53=%d.." % (2**84, 3**53))
ok &= gate("T1b 3^17 < 2^27 (log3 2 > 17/27)", 3**17 < 2**27,
           "3^17=%d 2^27=%d" % (3**17, 2**27))
lg = Fraction(math.log(2, 3))
ok &= gate("T1c float sandwich 17/27 < log3(2) < 53/84",
           Fraction(17, 27) < lg < Fraction(53, 84),
           "log3(2)=%.9f" % float(lg))
gate("T1 THE RATIONAL CERTIFICATES", ok)

# ---------------- T2: the deficit window on the riders ----------------
ok = True
riders = {0: 1, 1: 4, 4: 256}
for K, n in riders.items():
    ds = ternary_digits(n)
    okA = all(d in (0, 1) for d in ds)
    iA = max(support_positions(n))          # method A: digit scan
    iB = floor_log3_bisect(n)               # method B: bisection
    okA &= (iA == iB)                        # for riders the floor log IS i_max
    D = 2 * K - iA
    d1 = 42 * iA <= 53 * K
    d2 = 34 * K <= 27 * iA + 9
    w1 = 31 * K <= 42 * D
    w2 = 27 * D < 20 * K + 10
    ok &= okA and d1 and d2 and w1 and w2
    print("  rider K=%d n=4^K=%d S=%s i_max=%d D=%d | D1 %s D2 %s W %s %s"
          % (K, n, support_positions(n), iA, D, d1, d2, w1, w2))
gate("T2 DEFICIT WINDOW ON RIDERS {0,1,4}", ok)

# ---------------- T3: D1 law universal on all powers of two ----------------
ok = True
for K in range(0, 241):
    n = 4**K
    LA = floor_log3_div(n)        # method A: repeated division
    LB = floor_log3_bisect(n)     # method B: bisection
    if LA != LB or 42 * LA > 53 * K:
        ok = False
        print("  D1 FAILURE at K=%d LA=%d LB=%d" % (K, LA, LB))
        break
gate("T3 D1 LAW (42*log3(4^K) <= 53*K) UNIVERSAL, K<=240, dual-method", ok)

# ---------------- T4: the window geometry + THE WINDOW KILL SET ----------------
ok = True
worst = -1
for K in range(1, 2001):
    lo = -((-(34 * K - 9)) // 27)   # ceil((34K-9)/27)
    hi = (53 * K) // 42             # floor(53K/42)
    if lo <= hi:
        worst = max(worst, hi - lo - K // 378)
ok &= worst <= 2
gate("T4a WINDOW WIDTH <= K//378 + 2 on nonempty K in [1,2000]", ok,
     "max width slack = %d" % worst)

# THE WINDOW KILL SET: every K whose i_max-window is EMPTY is unconditionally
# dead (a rider needs an integer M with 34K <= 27M+9 and 42M <= 53K; no such
# M => no rider). Verified against the direct ternary digit scan of 4^K.
ok = True
killset = []
consistent = True
for K in range(1, 121):
    lo = -((-(34 * K - 9)) // 27)
    hi = (53 * K) // 42
    empty = lo > hi
    hastwo = any(d == 2 for d in ternary_digits(4**K))
    if empty:
        killset.append(K)
        consistent &= hastwo   # window-empty => 4^K owns a trit 2 (dead)
ok &= consistent
gate("T4b WINDOW KILL SET: empty window => 4^K owns a trit 2, K in [1,120]",
     ok, "window-killed K = %s (%d of 120)" % (killset, len(killset)))

# ---------------- T5: the K0 collision ----------------
ok = True
for K in range(251, 401):
    dmin = 2 * K - (53 * K) // 42
    if dmin < 186:
        ok = False
        print("  COLLISION FAILURE at K=%d dmin=%d" % (K, dmin))
        break
d250 = 2 * 250 - (53 * 250) // 42
ok &= d250 == 185
ok &= 42 * 185 == 7770 and 31 * 250 == 7750 and 31 * 251 == 7781
gate("T5 K0 COLLISION: D>=186 for K>=251; exactness D(250)=185", ok,
     "31*250=7750 <= 42*185=7770 < 31*251=7781")

# ---------------- T6: the composition certificate (census) ----------------
ok = True
found = []
for j in range(0, 521):
    n = 2**j
    if is_01_ternary(n) and is_01_ternary_recon(n):
        found.append(j)
ok &= found == [0, 2, 8]
ok &= [2**j for j in found] == [1, 4, 256]
ok &= (15540 // 62) == 250 and 62 * 250 <= 15540 and 62 * 251 > 15540
gate("T6 CENSUS j<=520 dual-method == {1,4,256}; 62K<=15540 <=> K<=250", ok)

# ---------------- T7: the period law + periodicity ----------------
ok = True
for j in range(1, 13):
    p = 3 ** (2**j)
    ok &= (p % 2 ** (j + 2)) == 1
    ok &= ((p - 1) // 2 ** (j + 2)) % 2 == 1   # exactness: odd multiplier
okp = True
for _ in range(300):
    j = random.randint(1, 10)
    p = random.randint(0, 10**6)
    q = random.randint(0, 300)
    lhs = 3 ** (p + q * 2**j) % 2 ** (j + 2)
    rhs = 3**p % 2 ** (j + 2)
    okp &= (lhs == rhs)
gate("T7 PERIOD LAW j in [1,12] + exactness + periodicity (300 random)", ok and okp)

# ---------------- T8: the occupancy rung ----------------
ok = True
S256 = support_positions(256)
for t in (3, 4, 5):
    m = 2 ** (t - 2)
    lifted = sum(3 ** (i % m) for i in S256)
    ok &= (256 % 2**t == 0) and (lifted % 2**t == 0)
    print("  rider 256: t=%d class-lifted=%d = 0 mod %d"
          % (t, lifted, 2**t))
okr = True
for _ in range(400):
    t = random.choice((3, 4, 5))
    m = 2 ** (t - 2)
    S = sorted(random.sample(range(32), random.randint(1, 12)))
    nA = sum(3**i for i in S)
    nB = sum(3 ** (i % m) for i in S)
    okr &= (nA % 2**t == nB % 2**t)
    if nA % 2**t == 0:
        okr &= (nB % 2**t == 0)
gate("T8 OCCUPANCY RUNG t in {3,4,5} rider + 400 random", ok and okr)

# ---------------- verdict ----------------
allgreen = all(okk for _, okk in RESULTS)
fails = [n for n, okk in RESULTS if not okk]
print()
if allgreen:
    print("ERDOS406_DEFICITWINDOW_BATTERY_GREEN")
else:
    print("ERDOS406_DEFICITWINDOW_BATTERY_RED : failures = %s" % fails)
    raise SystemExit(1)
