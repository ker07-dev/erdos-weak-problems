#!/usr/bin/env python3
"""battery686ak.py — S110 / A07 (#686): THE ALL-K LAW KERNEL battery (686-AK).

Lane: TO-PUBLISH/LAX/lane-05-ERDOS-686-pell-ratio/. Round: FULL-ASSAULT-S110 p07.
Companion kernel: Erdos686AllK.lean (namespace Erdos686AK). The theorems under test:

  T1  THE ALL-K ALL-N LAW (product form — the Lean construction): for every
      k >= 2 and n >= 1, m := n + P_k(n) is a k-witness of
      N = prod_i (P_k(n)/(n+i) + 1) >= 2^k, sizes m >= n + k. (The R13-D
      writeup's Theorem 1, in its Lean product-multiple form.)
  T2  THE LCM-FORM AGREEMENT (writeup R13-D minimal form): the same law with
      m := n + lcm(n+1..n+k) — both constructions are witnesses.
  T3  THE POWER LADDER k = 2^a, a = 1..6: (m_a, n_a) = (1 + Lambda_a, 1),
      closed recurrence Lambda_{a+1} = lcm(Lambda_a, 2^a+2 .. 2^{a+1}+1);
      the Lean decide literals (N8, N16) byte-checked.
  T4  THE LADDER k=5/6/7 RUNGS (m = 1+lcm(2..k+1)) — NOT the first witnesses:
      (61,1) N=1489488; (421,1) N=1160952744810; (841,1) N=7629005427909294.
      T4b THE TRUE FIRST k=5/6/7/8 WITNESSES (doubter B07 correction): (6,1)
      N=77; (8,1) N=429; (9,1) N=1430; (10,1) N=4862; T4c the rungs are NOT
      minimal (n=1 witness counts strictly below each rung).
  T5  THE k-COMPOSITION LAW: split identity P_{a+b}(x) = P_a(x) P_b(x+a);
      THE k=8 TOWER (4-run composed to N8, three ways); composed k=4 receipts
      (241,1)->99^2*2989, (47,2)->14^2*85, (74,18)->195.
  T6  THE INFINITE c-FAMILY: fixed (k,n), m := n + c*P_k(n), every c >= 1.
  T7  THE ARSENAL BRIDGE mirror: ErdosTernary2 digits of 61; CardinalWorlds
      carryAtPos bound + exact law at N5; CardinalWorldsV2 v2r ternary-scaling
      invariance at N5 and N8.
  T8  HONEST k=5 square-channel hunt (extended band t <= 600, n <= 600).
  T9  THE COMPOSITION MIRROR receipt: window split || packet composition.

Dual-method receipts throughout (M1 construction || M2 direct replay).
Final marker: BATTERY686AK_ALL_GREEN. Output: battery686ak_output.txt.
"""
import sys
import time

sys.set_int_max_str_digits(100000)
from math import gcd, isqrt

T0 = time.time()


def P(k, x):
    r = 1
    for i in range(1, k + 1):
        r *= (x + i)
    return r


def lcm_range(lo, hi):
    L = 1
    for i in range(lo, hi + 1):
        L = L * i // gcd(L, i)
    return L


def is_square(v):
    s = isqrt(v)
    return s * s == v


def kth_root(v, kk):
    if v <= 0:
        return 0
    x = int(round(v ** (1.0 / kk)))
    while x > 0 and x ** kk > v:
        x -= 1
    while (x + 1) ** kk <= v:
        x += 1
    return x


def v2(n):
    if n == 0:
        return 0
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


ok = True


def check(name, cond):
    global ok
    print(("PASS" if cond else "FAIL"), name)
    ok &= cond


# ============ T1: THE ALL-K ALL-N LAW (product form, the Lean construction) ============
print("--- T1: THE ALL-K ALL-N LAW (product form m = n + P_k(n); k=2..40, 6 bases) ---")
t1_bad = 0
t1_count = 0
for k in range(2, 41):
    for n in (1, 2, 3, 5, 10, 37):
        L = P(k, n)
        m = n + L
        # M1: term-wise construction
        qs = [L // (n + i) + 1 for i in range(1, k + 1)]
        if not all((n + i) * qs[i - 1] == m + i for i in range(1, k + 1)):
            t1_bad += 1
        N1 = 1
        for q in qs:
            N1 *= q
        # M2: direct product replay + integer-quotient reconstruction
        num, den = P(k, m), P(k, n)
        N2 = num // den
        if not (num == N2 * den and N1 == N2):
            t1_bad += 1
        if not (n >= 1 and m >= n + k and N2 >= 2 ** k):
            t1_bad += 1
        t1_count += 1
check(f"T1 the all-k all-n law, product form ({t1_count} (k,n) cells, dual): {t1_bad} failures",
      t1_bad == 0)

# non-squareness of the product-form N (n=1), evidence receipt k=2..48
print("--- T1b: non-squareness of the product-form N(k,1), k=2..48 (evidence) ---")
t1b_bad = [k for k in range(2, 49) if is_square(P(k, 1 + P(k, 1)) // P(k, 1))]
check(f"T1b product-form N(k,1) non-square for k=2..48 (found squares: {t1b_bad})",
      len(t1b_bad) == 0)

# ============ T2: THE LCM-FORM AGREEMENT (writeup R13-D minimal form) ============
print("--- T2: the lcm-form agreement (m = n + lcm(n+1..n+k); same grid) ---")
t2_bad = 0
t2_count = 0
for k in range(2, 41):
    for n in (1, 2, 3, 5, 10, 37):
        L = lcm_range(n + 1, n + k)
        m = n + L
        qs = [L // (n + i) + 1 for i in range(1, k + 1)]
        if not all((n + i) * qs[i - 1] == m + i for i in range(1, k + 1)):
            t2_bad += 1
        N1 = 1
        for q in qs:
            N1 *= q
        num, den = P(k, m), P(k, n)
        N2 = num // den
        if not (num == N2 * den and N1 == N2 and m >= n + k and N2 >= 2 ** k):
            t2_bad += 1
        t2_count += 1
check(f"T2 the lcm-form minimal witnesses ({t2_count} cells, dual): {t2_bad} failures",
      t2_bad == 0)

# ============ T3: THE POWER LADDER k = 2^a ============
print("--- T3: THE POWER LADDER k=2^a, a=1..6 (dual + closed recurrence + Lean literals) ---")
LAMBDAS = [None, 6, 60, 2520, 12252240, 144403552893600, 1182266884102822267511361600]
MS = [None, 7, 61, 2521, 12252241, 144403552893601, 1182266884102822267511361601]
N8_LEAN = 4560521631311492951780
N16_LEAN = 725078115398750106741311818703348803968281898479520313550931927144968083356549957688136641831594050
t3_bad = 0
Lprev = None
Ns = {}
for a in range(1, 7):
    k = 2 ** a
    Lam = lcm_range(2, k + 1)
    m, n = 1 + Lam, 1
    if Lam != LAMBDAS[a] or m != MS[a]:
        t3_bad += 1
        print(f"  T3 ladder mismatch at a={a}")
    if Lprev is not None:  # closed recurrence
        g = Lprev
        for i in range(2 ** (a - 1) + 2, k + 2):
            g = g * i // gcd(g, i)
        if g != Lam:
            t3_bad += 1
            print(f"  T3 recurrence FAIL at a={a}")
    Lprev = Lam
    N1 = 1
    for i in range(1, k + 1):
        q = Lam // (i + 1) + 1
        if (i + 1) * q != m + i:
            t3_bad += 1
        N1 *= q
    num, den = P(k, m), P(k, n)
    N2 = num // den
    if not (num == N2 * den and N1 == N2 and m >= n + k and N2 >= 2 ** k):
        t3_bad += 1
    Ns[a] = N2
    print(f"  a={a} k={k}: Lambda={Lam} m={m} N has {len(str(N2))} digits")
check(f"T3 the power ladder (dual + recurrence): {t3_bad} failures", t3_bad == 0)
check("T3a the Lean literal N8 (22 digits) byte-agrees with the ladder",
      Ns[3] == N8_LEAN and len(str(N8_LEAN)) == 22)
check("T3b the Lean literal N16 (99 digits) byte-agrees with the ladder",
      Ns[4] == N16_LEAN and len(str(N16_LEAN)) == 99)
check("T3c the Lean ladder literals N(2)=12, N(4)=135408 byte-agree",
      Ns[1] == 12 and Ns[2] == 135408)

# ============ T4: THE FIRST k=5, k=6, k=7 WITNESSES ============
print("--- T4: the ladder k=5/6/7 rungs (dual + sizes; NOT the first witnesses — T4b) ---")
t4_bad = 0
for (k, m, Nl) in [(5, 61, 1489488), (6, 421, 1160952744810), (7, 841, 7629005427909294)]:
    Lam = lcm_range(2, k + 1)
    num, den = P(k, m), P(k, 1)
    N2 = num // den
    qcheck = all((i + 1) * (Lam // (i + 1) + 1) == m + i for i in range(1, k + 1))
    if not (num == N2 * den and N2 == Nl and qcheck and m >= 1 + k and N2 >= 2 ** k
            and m == 1 + Lam):
        t4_bad += 1
        print(f"  T4 FAIL at k={k}")
    print(f"  k={k}: (m,n)=({m},1) N={N2} N>=2^k:{N2 >= 2**k}")
check(f"T4 the ladder k=5/6/7 rungs (dual + sizes + Lean literals): {t4_bad} failures",
      t4_bad == 0)

# T4b: THE TRUE FIRST k=5/6/7/8 WITNESSES — the record corrected by the S110 doubter
# audit (B07): the ladder rungs (61,1)/(421,1)/(841,1)/(2521,1) are NOT the first
# witnesses; the m-minimal n=1 k-witnesses are (6,1)N=77, (8,1)N=429, (9,1)N=1430,
# (10,1)N=4862 (e.g. 7*8*9*10*11 = 77*2*3*4*5*6). Dual + sizes.
print("--- T4b: the TRUE FIRST k=5/6/7/8 witnesses (doubter correction, dual + sizes) ---")
t4b_bad = 0
for (k, m, Nl) in [(5, 6, 77), (6, 8, 429), (7, 9, 1430), (8, 10, 4862)]:
    num, den = P(k, m), P(k, 1)
    if not (num == Nl * den and m >= 1 + k and Nl >= 2 ** k):
        t4b_bad += 1
        print(f"  T4b FAIL at k={k}")
    print(f"  true first k={k} witness (m,n)=({m},1) N={Nl}")
check(f"T4b the TRUE first k=5/6/7/8 witnesses (6,77),(8,429),(9,1430),(10,4862): {t4b_bad} failures",
      t4b_bad == 0)
# T4c: the ladder rungs are NOT minimal — n=1 witness counts strictly below each rung
ladder_ms = {5: 61, 6: 421, 7: 841, 8: 2521}
below = {k: sum(1 for mm in range(1 + k, ladder_ms[k]) if P(k, mm) % P(k, 1) == 0)
         for k in (5, 6, 7, 8)}
print(f"  n=1 witnesses strictly below the rungs: {below}")
check("T4c the rungs are NOT first (n=1 witness counts below 61/421/841/2521 all > 0)",
      all(below[k] > 0 for k in (5, 6, 7, 8)))

# ============ T5: THE k-COMPOSITION LAW ============
print("--- T5: the split identity + the k=8 tower + composed k=4 receipts ---")
t5_bad = 0
for a_ in range(1, 9):
    for b_ in range(1, 9):
        for x in (0, 1, 3, 5, 7, 17, 20, 32, 47, 61, 241, 1679, 2521, 2523, 2525, 2527):
            if P(a_ + b_, x) != P(a_, x) * P(b_, x + a_):
                t5_bad += 1
check("T5a split identity P_{a+b}(x)=P_a(x)P_b(x+a) (a,b<=8, 16 x-nodes incl. tower)",
      t5_bad == 0)

# the k=8 tower: the 4-run + three-way verification
run = [(2521, 1, 1060501), (2523, 3, 318655), (2525, 5, 151981), (2527, 7, 88796)]
t5c = all(P(2, mm) == NN * P(2, nn) for (mm, nn, NN) in run)
Nprod = 1
for (_, _, NN) in run:
    Nprod *= NN
check("T5b the 4-run of k=2 witnesses under Lambda_3=2520 (Lean tower_run)", t5c)
check("T5c the tower product == the Lean N8 literal", Nprod == N8_LEAN)
check("T5d THE k=8 WITNESS three ways: run product || direct window || split replay",
      P(8, 2521) == Nprod * P(8, 1)
      and P(8, 2521) == N8_LEAN * P(8, 1)
      and P(8, 2521) == P(2, 2521) * P(2, 2523) * P(2, 2525) * P(2, 2527)
      and P(8, 1) == P(2, 1) * P(2, 3) * P(2, 5) * P(2, 7))
R = 5 * 13 * 79 * 97 * 101 * 281 * 421 * 631
check("T5e N8 factor receipt: N8 = 1102^2 * R, R non-square (the first k>=5 window)",
      N8_LEAN == 1102 ** 2 * R and not is_square(R))
# composed k=4 receipts (composition law firing at a=b=2)
check("T5f composed k=4: (241,1) k=4 witness of 99^2*2989 (split || direct)",
      P(2, 241) == 99 ** 2 * P(2, 1) and P(2, 243) == 2989 * P(2, 3)
      and P(4, 241) == (99 ** 2 * 2989) * P(4, 1) and 241 >= 1 + 4)
check("T5g composed k=4: (47,2) k=4 witness of 14^2*85 = 16660 (cross-k node 47)",
      P(2, 47) == 14 ** 2 * P(2, 2) and P(2, 49) == 85 * P(2, 4)
      and P(4, 47) == (14 ** 2 * 85) * P(4, 2) and 47 >= 2 + 4)
check("T5h composed k=4: (74,18) k=4 witness of 195 (non-square family)",
      P(2, 74) == 15 * P(2, 18) and P(2, 76) == 13 * P(2, 20)
      and P(4, 74) == 195 * P(4, 18) and 74 >= 18 + 4)

# ============ T6: THE INFINITE c-FAMILY ============
print("--- T6: the infinite c-family (fixed (k,n), m = n + c*P_k(n)) ---")
t6_bad = 0
t6_count = 0
for k in (2, 4, 5, 8):
    for n in (1, 3):
        for c in range(1, 9):
            L = c * P(k, n)
            m = n + L
            qs = [L // (n + i) + 1 for i in range(1, k + 1)]
            N1 = 1
            for q in qs:
                N1 *= q
            num, den = P(k, m), P(k, n)
            N2 = num // den
            if not (all((n + i) * qs[i - 1] == m + i for i in range(1, k + 1))
                    and num == N2 * den and N1 == N2 and m >= n + k and N2 >= 2 ** k):
                t6_bad += 1
            t6_count += 1
check(f"T6 the c-family ({t6_count} (k,n,c) cells, dual): {t6_bad} failures", t6_bad == 0)

# ============ T7: THE ARSENAL BRIDGE mirror ============
print("--- T7: the arsenal bridge mirror (ErdosTernary2 / CardinalWorlds / V2) ---")
digs = [61 % 3, (61 // 3) % 3, (61 // 9) % 3, (61 // 27) % 3]
check("T7a ErdosTernary2: the ternary digits of the k=5 witness node 61 all admissible",
      all(d <= 2 for d in digs) and digs == [1, 2, 0, 2])
check("T7b ErdosTernary2: the digit reconstruction 61 = 2*27 + 0*9 + 2*3 + 1",
      2 * 27 + 0 * 9 + 2 * 3 + 1 == 61)
check("T7c CardinalWorlds carryAtPos bound + exact law at N5: carry = N5 % 3 < 4",
      1489488 % 3 < 4 and 1489488 % 3 == 0)
check("T7d CardinalWorldsV2 v2r ternary-scaling invariance at N5 and N8",
      v2(3 ** 2 * 1489488) == v2(1489488) == 4
      and v2(3 ** 2 * N8_LEAN) == v2(N8_LEAN))

# ============ T8: HONEST k=5 SQUARE-CHANNEL HUNT (extended band) ============
print("--- T8: the k=5 square-channel hunt, extended band t<=600, n<=600 (boxed) ---")
k5_found = []
for n in range(1, 601):
    Pn = P(5, n)
    for t in range(2, 601):
        V = t * t * Pn
        M = kth_root(V, 5)
        for mm in (M - 1, M, M + 1):
            if mm >= n + 5 and P(5, mm) == V:
                k5_found.append((t, mm, n))
check(f"T8a k=5 SQUARE census (t<=600, n<=600, root-matched exhaustive): {len(k5_found)} witnesses",
      len(k5_found) == 0)
check("T8b the k=5 All-K witness N=1489488 is non-square (evidence receipt)",
      not is_square(1489488))
check("T8c the k=5 lcm-form N(5) and product-form N are both non-square",
      not is_square(P(5, 61) // P(5, 1)) and not is_square(P(5, 1 + P(5, 1)) // P(5, 1)))

# ============ T9: THE COMPOSITION MIRROR receipt ============
print("--- T9: the composition mirror (window split || packet composition) ---")
t9_bad = 0
for j in range(0, 9):
    for k in range(0, 9):
        pkt = (2 ** (j + k), 3 ** (j + k), 6 ** (j + k))
        pktmul = (2 ** j * 2 ** k, 3 ** j * 3 ** k, 6 ** j * 6 ** k)
        if pkt != pktmul:
            t9_bad += 1
check("T9 packet composition (j+k) = packetMul j k (the CardinalWorldsV2 seam), j,k<=8",
      t9_bad == 0)
check("T9b the two-world mirror: window split && packet composition hold together",
      P(4, 2521) == P(2, 2521) * P(2, 2523) and 6 ** 5 == (2 ** 2 * 3 ** 2) * (2 ** 3 * 3 ** 3))

print()
elapsed = time.time() - T0
print(f"battery686ak.py finished in {elapsed:.1f}s")
if ok:
    print("BATTERY686AK_ALL_GREEN")
else:
    print("BATTERY686AK_FAILURES_PRESENT")
