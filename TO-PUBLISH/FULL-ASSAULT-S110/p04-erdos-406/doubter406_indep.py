#!/usr/bin/env python3
"""DOUBTER B-04 independent audit of p04-erdos-406 deficit-window laws.
Fresh code, methods DISJOINT from battery406_deficit.py where possible:
i_max via digit-length, exact-power bisection cross-check, Fraction
rational-width identities, literal receipt-kill-list comparison, census
margin to 2^560, period law exactness via independent v2."""
import sys
from fractions import Fraction

FAIL = []
def chk(name, ok, detail=""):
    print(("OK    " if ok else "CRACK ") + name + ((" | " + str(detail)) if detail else ""))
    if not ok:
        FAIL.append(name)

def dig3(n):
    ds = []
    while n:
        ds.append(n % 3)
        n //= 3
    return ds

def imax_scan(n):
    return len(dig3(n)) - 1          # method 1: digit length

def imax_bisect(n):                  # method 2: exact power bisection
    e = 0
    while 3 ** (e + 1) <= n:
        e += 1
    return e

def ceil_div(a, b):
    return -((-a) // b)

def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c

# ---- C-certificates (big-int)
chk("C1 2^84 < 3^53", 2**84 < 3**53)
chk("C2 3^17 < 2^27", 3**17 < 2**27)

# ---- D1 universal, dual-method i_max
bad = [K for K in range(601) if 42 * imax_scan(4**K) > 53 * K]
bad += [K for K in range(401) if imax_scan(4**K) != imax_bisect(4**K)]
chk("D1 universal 42*i_max<=53*K, K<=600; i_max methods agree", not bad, bad[:5])

# ---- kill set + consistency + exact receipt-list match
kill = []
crack = []
for K in range(1, 121):
    lo = ceil_div(34*K - 9, 27)
    hi = (53*K) // 42
    if lo > hi:
        kill.append(K)
        if 2 not in dig3(4**K):
            crack.append(K)
chk("kill consistency: window-empty => trit 2 in 4^K, K in [1,120]", not crack, crack)
receipt = [2,3,6,7,10,11,13,14,15,17,18,19,21,22,25,26,29,30,33,34,37,38,40,41,
           44,45,48,49,52,53,56,57,60,61,64,67,68,71,72,75,76,79,80,83,87,91,94,
           95,98,99,102,103,106,110,114,118]
chk("kill list == receipt list, exactly 56 of 120", kill == receipt and len(kill) == 56,
    "n=%d" % len(kill))
chk("survivors = 64 of 120", 120 - len(kill) == 64)

# ---- riders below 2^520: D1/D2/D3 at actual i_max
riders = [K for K in range(1, 121) if 2 not in dig3(4**K)]
chk("riders in [1,120] == [1,4]", riders == [1, 4])
for K in [0] + riders:
    L = imax_scan(4**K)
    D = 2*K - L
    chk("rider K=%d: D1 42L<=53K, D2 34K<=27L+9, D3 31K<=42D & 27D<20K+10" % K,
        42*L <= 53*K and 34*K <= 27*L + 9 and 31*K <= 42*D and 27*D < 20*K + 10,
        "L=%d D=%d" % (L, D))

# ---- D3 rational width identities (the K/378 laws)
chk("53/42 - 34/27 == 1/378 (M-window width)", Fraction(53,42) - Fraction(34,27) == Fraction(1,378))
chk("20/27 - 31/42 == 1/378 (D-window width)", Fraction(20,27) - Fraction(31,42) == Fraction(1,378))

# ---- T4a width slack, M-window and D-window integer forms
worst_m = worst_d = -1
for K in range(1, 2001):
    lo = ceil_div(34*K - 9, 27)
    hi = (53*K)//42
    if lo <= hi:
        worst_m = max(worst_m, hi - lo - K//378)
    dlo = ceil_div(31*K, 42)
    dhi = (20*K + 9)//27
    if dlo <= dhi:
        worst_d = max(worst_d, dhi - dlo - K//378)
chk("M-window width slack <= 2 on [1,2000]", worst_m <= 2, "slack=%d" % worst_m)
chk("D-window width slack <= 1 (real width < K/378 + 1)", worst_d <= 1, "slack=%d" % worst_d)

# ---- D4 boundary: K=251 exact, K=120 edge
chk("D_min(250) == 185 (CAP(185) exactly borderline)", 2*250 - (53*250)//42 == 185)
chk("D_min(251) == 186 (violation begins)", 2*251 - (53*251)//42 == 186)
chk("D_min >= 186 for all K in [251,400]", all(2*K - (53*K)//42 >= 186 for K in range(251, 401)))
chk("arithmetic face 7750 <= 7770 < 7781", 31*250 == 7750 and 42*185 == 7770 and 31*251 == 7781)
lo120, hi120 = ceil_div(34*120 - 9, 27), (53*120)//42
chk("K=120 edge: window NONempty, i_max inside", lo120 <= hi120 and lo120 <= imax_scan(4**120) <= hi120,
    "lo=%d hi=%d i_max=%d" % (lo120, hi120, imax_scan(4**120)))
lo119, hi119 = ceil_div(34*119 - 9, 27), (53*119)//42
chk("K=119 edge: window NONempty (boxed, not dead)", lo119 <= hi119, (lo119, hi119))

# ---- census (digit scan) to 2^560, margin beyond the 2^520 needed by D5
found = [j for j in range(561) if all(d in (0, 1) for d in dig3(2**j))]
chk("census j<=560 == [0,2,8] (D5 needs only j<=520)", found == [0, 2, 8])
chk("62K<=15540 <=> K<=250", 62*250 <= 15540 < 62*251)

# ---- period law to j=16 with exactness via independent v2 (LTE: v2 == j+2)
chk("period 3^(2^j) %% 2^(j+2)==1 AND v2(3^(2^j)-1)==j+2, j in [1,16]",
    all(3**(2**j) % 2**(j+2) == 1 and v2(3**(2**j) - 1) == j + 2 for j in range(1, 17)))
chk("periodicity lift 3^(p+q*2^j) == 3^p mod 2^(j+2)",
    all(3**(p + q*2**j) % 2**(j+2) == 3**p % 2**(j+2)
        for j in range(1, 9) for p in (0, 5, 41, 97) for q in (0, 1, 3, 7, 100)))

# ---- occupancy rung (t = 3,4,5) + termwise congruence spots
S256 = (0, 1, 2, 5)
for t in (3, 4, 5):
    m = 2**(t-2)
    lifted = sum(3**(i % m) for i in S256)
    chk("rung t=%d: 256 %% 2^t == 0 and lifted %% 2^t == 0" % t,
        256 % 2**t == 0 and lifted % 2**t == 0, "lifted=%d" % lifted)
chk("termwise rung spot checks",
    all(sum(3**i for i in T) % 2**t == sum(3**(i % 2**(t-2)) for i in T) % 2**t
        for t in (3, 4, 5) for T in [(0,1,2,5),(0,2,4),(1,3,7,9),(0,3,6,12,15)]))

print()
if FAIL:
    print("DOUBTER_RED : %s" % FAIL)
    sys.exit(1)
print("DOUBTER_INDEPENDENT_GREEN")
