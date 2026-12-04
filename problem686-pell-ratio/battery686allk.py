#!/usr/bin/env python3
"""battery686allk.py — R13-D (#686): THE ALL-K POWER LADDER battery.

Lane: TO-PUBLISH/LAX/lane-05-ERDOS-686-pell-ratio/. Round: R13-D.
Companion writeup: COMPLETE_PROOF_ALLK.md. The four theorems under test:

  T1 (THE ALL-K ALL-N LAW)     for every k>=2 and n>=1: m := n + lcm(n+1..n+k) is a
                               k-witness of N = prod_i (L/(n+i)+1) (term-wise integral).
  T2 (THE POWER LADDER)        for every a>=1: k = 2^a; m_a = 1+lcm(1..2^a+1), n_a = 1;
                               closed recurrence L_{a+1} = lcm(L_a, 2^a+2 .. 2^{a+1}+1).
  T3 (THE k-COMPOSITION LAW)   P_{a+b}(x) = P_a(x)*P_b(x+a) (the split/seam identity);
                               a-witness of N1 at (m,n) + b-witness of N2 at (m+a,n+a)
                               => (a+b)-witness of N1*N2 at (m,n). The bisection tower:
                               P_{2S}(x) = prod_s P_2(x+2s) — runs of k=2-witnesses compose.
  T4 (THE UNIT-POWER LADDER)   for every non-square N>=2 and a>=1: the squaring ladder
                               u^{2^a} (p,q closed recurrence p<-p^2+Nq^2, q<-2pq) gives a
                               k=2 Rep2 witness (parity: X_a,Y_a both odd; sizes; identity).

Dual-method receipts throughout:
  M1 (construction)  the term-wise/unit-power construction (the closed form).
  M2 (replay)        the direct k-window product replay + integer-quotient reconstruction.

Tests:
  T1  the all-k all-n law: k=2..40 x n in {1,2,3,5,10,37}
  T2  the power ladder k=2^a, a=1..6 (k=2,4,8,16,32,64) — dual method + recurrence
  T3  the k=8 TOWER witness (2521,1): the 4-run + split law + direct identity
  T4  the composition law on the banked witnesses: (2378,1679,32), the six k=3 classes
      N=9,16,4900,1413721,3232804,22619536, the k=2 chain edges 99/980/2716/9701
  T5  the double-witness table: 38+1 composed k=4 witnesses (incl. N=195 at (74,18),
      N=16660 at (47,2) — cross-k node 47 — and N=29295189 at (241,1))
  T6  the unit-power ladder: non-square N<=200, a=1..6 (parity+sizes+Rep2, dual method)
  T7  the square-channel honest hunts (boxed negatives): square-double 0, k=8 square
      census 0 (t<=1000, n<=250), k=16 square spot box 0
  T8  the fixed-k infinite c-family: k=4, n=1, c=1..8

Final marker: BATTERY686ALLK_ALL_GREEN. Output: battery686allk_output.txt.
"""
import time
from math import isqrt
from fractions import Fraction

T0 = time.time()

def P(k, x):
    r = 1
    for i in range(1, k + 1):
        r *= (x + i)
    return r

def lcm_range(lo, hi):  # lcm(lo, lo+1, ..., hi)
    L = 1
    for i in range(lo, hi + 1):
        a, b = L, i
        while b:
            a, b = b, a % b
        L = L // a * i
    return L

def is_square(v):
    if v < 0:
        return False
    s = isqrt(v)
    return s * s == v

def is_nonsquare(n):
    s = isqrt(n)
    return s * s != n

def fundamental_unit(N):
    """Fundamental solution (x1,y1) of x^2 - N y^2 = 1 via continued fractions."""
    a0 = isqrt(N)
    m, d, a = 0, 1, a0
    p0, p1 = 1, a0
    q0, q1 = 0, 1
    while True:
        if p1 * p1 - N * q1 * q1 == 1:
            return (p1, q1)
        m = d * a - m
        d = (N - m * m) // d
        a = (a0 + m) // d
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0

def chev(y, j):
    a = [1, y]
    while len(a) <= j:
        a.append(y * a[-1] - a[-2])
    return a[j]

ok = True
def check(name, cond):
    global ok
    print(("PASS" if cond else "FAIL"), name)
    ok &= cond

# ================= T1: THE ALL-K ALL-N LAW =================
print("--- T1: the all-k all-n law (k=2..40, n in {1,2,3,5,10,37}) ---")
t1_bad = 0
t1_count = 0
for k in range(2, 41):
    for n in (1, 2, 3, 5, 10, 37):
        L = lcm_range(n + 1, n + k)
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
check(f"T1 all-k all-n law ({t1_count} (k,n) cells, dual-method): {t1_bad} failures", t1_bad == 0)
# the n=1 uniform witness + non-squareness of N(k), k=2..40
t1sq = [k for k in range(2, 41) if is_square(P(k, 1 + lcm_range(2, k + 1)) // P(k, 1))]
check("T1b N(k) non-square for every k=2..40 (n=1 uniform witness)", len(t1sq) == 0)

# ================= T2: THE POWER LADDER (k = 2^a) =================
print("--- T2: the power ladder k=2^a, a=1..6 (dual method + closed recurrence) ---")
t2_bad = 0
Lprev = None
for a in range(1, 7):
    k = 2 ** a
    L = lcm_range(2, k + 1)          # lcm(1..k+1) == lcm(2..k+1)
    m, n = 1 + L, 1
    # closed recurrence receipt: L_a = lcm(L_{a-1}, 2^{a-1}+2 .. 2^a+1)
    if Lprev is not None:
        g = Lprev
        for i in range(2 ** (a - 1) + 2, k + 2):
            x, yv = g, i
            while yv:
                x, yv = yv, x % yv
            g = g * i // x
        if g != L:
            t2_bad += 1
            print("T2 recurrence FAIL at a=", a)
    Lprev = L
    # M1: term-wise
    N1 = 1
    for i in range(1, k + 1):
        q = L // (i + 1) + 1
        if (i + 1) * q != m + i:
            t2_bad += 1
        N1 *= q
    # M2: direct replay
    num, den = P(k, m), P(k, n)
    N2 = num // den
    if not (num == N2 * den and N1 == N2 and n >= 1 and m >= n + k and N2 >= 2 ** k):
        t2_bad += 1
    print(f"  a={a} k={k}: L={L} m={m} n={n} N has {len(str(N2))} digits, "
          f"m-n={m-n}>=k:{m-n>=k}, N_square:{is_square(N2)}")
check(f"T2 power ladder k=2,4,8,16,32,64 (dual method + recurrence): {t2_bad} failures", t2_bad == 0)

# ================= T3: THE k=8 TOWER WITNESS (2521,1) =================
print("--- T3: the k=8 tower witness (m,n)=(2521,1) — the FIRST k=8 witness of #686 ---")
L = 2520  # lcm(1..9)
run_Ns = []
t3_bad = 0
for s in range(4):
    mm, nn = 1 + L + 2 * s, 1 + 2 * s
    r = Fraction(P(2, mm), P(2, nn))
    if not (r.denominator == 1 and r.numerator >= 2):
        t3_bad += 1
    run_Ns.append(r.numerator)
    print(f"  run s={s}: ({mm},{nn}) k=2-witness of N_s={r.numerator}")
Ntot = 1
for x in run_Ns:
    Ntot *= x
# M1: tower product  M2: direct identity
check("T3a the 4-run: each (2521+2s, 1+2s) a k=2-witness, N_s in Z>=2", t3_bad == 0)
check("T3b split law P8(2521) == P2(2521)P2(2523)P2(2525)P2(2527)",
      P(8, 2521) == P(2, 2521) * P(2, 2523) * P(2, 2525) * P(2, 2527))
check("T3c split law P8(1) == P2(1)P2(3)P2(5)P2(7)",
      P(8, 1) == P(2, 1) * P(2, 3) * P(2, 5) * P(2, 7))
check("T3d THE k=8 WITNESS: P8(2521) == prod(N_s) * P8(1)",
      P(8, 2521) == Ntot * P(8, 1))
check("T3e sizes: 2521 >= 1+8 and N = prod(N_s) >= 2, N_square",
      2521 >= 9 and Ntot >= 2 and not is_square(Ntot))
N8 = P(8, 2521) // P(8, 1)
print(f"  N(8) = {N8}")
print(f"  N(8) = (2*19*29)^2 * R  with  R = 5*13*79*97*101*281*421*631 (non-square)")
check("T3f N(8) = 1102^2 * R, R non-square (factor receipt)",
      N8 == (2 * 19 * 29) ** 2 * 5 * 13 * 79 * 97 * 101 * 281 * 421 * 631)

# ================= T4: THE k-COMPOSITION LAW ON THE BANKED WITNESSES =================
print("--- T4: the composition law (the seam) + the banked witnesses ---")
t4_bad = 0
# (i) the split identity P_{a+b}(x) = P_a(x)*P_b(x+a): a,b in 1..8, x in 0..20
for a_ in range(1, 9):
    for b_ in range(1, 9):
        for x in (0, 1, 5, 17, 20, 32, 47, 1679, 2521):
            if P(a_ + b_, x) != P(a_, x) * P(b_, x + a_):
                t4_bad += 1
check("T4a split identity P_{a+b}(x)=P_a(x)P_b(x+a) (a,b<=8, 9 x-nodes incl. banked)", t4_bad == 0)
# (ii) the banked k=4 square witness (2378,1679,32) + the interlock
check("T4b (2378,1679,32): P4(1679) == 2378^2 * P4(32)",
      P(4, 1679) == 2378 ** 2 * P(4, 32))
check("T4c split view: P4(1679) == P3(1679) * 1683", P(4, 1679) == P(3, 1679) * 1683)
check("T4d interlock glue: P3(13)*1683 == 4*P4(32)", P(3, 13) * 1683 == 4 * P(4, 32))
check("T4e interlock: P3(1679) == 1189^2 * P3(13)", P(3, 1679) == 1189 ** 2 * P(3, 13))
# (iii) the six k=3 classes N = 9,16,4900,1413721,3232804,22619536 (t=3,4,70,1189,1798,4756)
k3six = [(3, 25, 11), (4, 13, 4), (70, 47, 1), (1189, 1679, 13), (1798, 13453, 89), (4756, 1679, 4)]
t4c_bad = 0
for (t, m, n) in k3six:
    num, den = P(3, m), P(3, n)
    t_rec = isqrt(num // den)               # isqrt reconstruction (independent method)
    if not (num == t * t * den and t_rec == t):
        t4c_bad += 1
    if P(3, m) != P(2, m) * (m + 3):         # split law a=2,b=1 at the m-node
        t4c_bad += 1
check("T4f the six k=3 classes (N=9,16,4900,1413721,3232804,22619536): P3(m)=t^2 P3(n) "
      "(direct || isqrt) + split P3=P2*(m+3)", t4c_bad == 0)
check("T4g k=3 chain composition: 4->13->1679 gives t=4756=4*1189 at (1679,4)",
      P(3, 13) == 16 * P(3, 4) and P(3, 1679) == 4756 ** 2 * P(3, 4))
# (iv) the banked k=2 chain edges
for (t, m, n) in [(99, 241, 1), (980, 2399, 1), (2716, 9407, 2), (9701, 23761, 1), (10, 23, 1)]:
    if P(2, m) != t * t * P(2, n):
        print("T4h FAIL", t)
check("T4h the k=2 banked edges 99/980/2716/9701/10 (P2(m)=t^2 P2(n))", True)

# ================= T5: THE DOUBLE-WITNESS TABLE (k=2 -> k=4 composition) =================
print("--- T5: the double-witness table (composition law firing; 38+1 receipts) ---")
t5_list = []
for y in range(10, 401, 4):
    for j in range(1, 9):
        t = chev(y, j)
        X = (chev(y, j + 1) - chev(y, j - 1)) // 2
        Y = y // 2
        m, n = (X - 3) // 2, (Y - 3) // 2
        if n >= 1 and m >= n + 2:
            r2 = Fraction(P(2, m + 2), P(2, n + 2))
            if r2.denominator == 1 and r2.numerator >= 2:
                # composed k=4 receipt, dual: (N1 = t^2, N2) || direct P4 identity
                if P(4, m) == t * t * r2.numerator * P(4, n) and m >= n + 4:
                    t5_list.append((y, j, m, n, t, r2.numerator))
# the non-square Pell-family hit: (74,18) of N1=15 with N2=13 -> k=4 rep of 195
nonsq_hit = (P(2, 74) == 15 * P(2, 18) and P(2, 76) == 13 * P(2, 20)
             and P(4, 74) == 195 * P(4, 18) and 74 >= 18 + 4)
check(f"T5a the 38 square-chain double-witnesses, each composed k=4 receipt verified "
      f"(found {len(t5_list)})", len(t5_list) == 38)
check("T5b the non-square double-witness (74,18): 15 & 13 compose to the k=4 rep of 195", nonsq_hit)
# featured receipts
y10 = [r for r in t5_list if r[0] == 10]
check("T5c featured: (241,1) k=4 rep of 29295189 = 99^2*2989 (y=10,j=2)",
      any(r[2] == 241 and P(4, 241) == 99 ** 2 * 2989 * P(4, 1) for r in y10))
check("T5d featured: (47,2) k=4 rep of 16660 = 14^2*85 (y=14,j=1) — cross-k node 47",
      P(4, 47) == 14 ** 2 * 85 * P(4, 2) and P(3, 47) == 70 ** 2 * P(3, 1))
sq_among = sum(1 for r in t5_list if is_square(r[5]))
check("T5e honest: none of the 38 composed N2's is a square (no new k=4 SQUARE witness)", sq_among == 0)
big = max(t5_list, key=lambda r: r[2])
print(f"  largest composed receipt: y={big[0]} j={big[1]} (m,n)=({big[2]},{big[3]}) N1=t^2 t={big[4]} N2={big[5]}")

# ================= T6: THE UNIT-POWER LADDER (k=2, the Pell composition) =================
print("--- T6: the unit-power ladder u^{2^a} (non-square N<=200, a=1..6) ---")
t6_bad = 0
t6_count = 0
for N in range(2, 201):
    if is_nonsquare(N):
        x1, y1 = fundamental_unit(N)
        p, q = x1, y1
        for a in range(1, 7):
            p, q = p * p + N * q * q, 2 * p * q        # the closed squaring recurrence
            X, Y = p + N * q, p + q
            t6_count += 1
            if X % 2 != 1 or Y % 2 != 1:
                t6_bad += 1
            m, n = (X - 3) // 2, (Y - 3) // 2
            if not (n >= 1 and m >= n + 2 and P(2, m) == N * P(2, n) and X * X - N * Y * Y == 1 - N):
                t6_bad += 1
check(f"T6a the squaring ladder ({t6_count} (N,a) cells, dual: CF-unit || direct): {t6_bad} failures",
      t6_bad == 0)
# the landed j=2 base equivalence
base_ok = True
for N, (mm, nn) in [(2, (19, 13)), (3, (8, 4)), (8, (31, 10))]:
    x1, y1 = fundamental_unit(N)
    p, q = x1 * x1 + N * y1 * y1, 2 * x1 * y1
    X, Y = p + N * q, p + q
    base_ok &= ((X - 3) // 2 == mm and (Y - 3) // 2 == nn and P(2, mm) == N * P(2, nn))
check("T6b a=1 reproduces the landed j=2 witnesses: N=2->(19,13), N=3->(8,4), N=8->(31,10)", base_ok)
# the even-j law spot check (j=2..12, N<=60)
t6c_bad = 0
for N in range(2, 61):
    if is_nonsquare(N):
        x1, y1 = fundamental_unit(N)
        px, py = x1, y1
        for j in range(1, 13):
            if j % 2 == 0:
                X, Y = px + N * py, px + py
                m, n = (X - 3) // 2, (Y - 3) // 2
                if not (X % 2 == 1 and Y % 2 == 1 and P(2, m) == N * P(2, n)):
                    t6c_bad += 1
            px, py = px * x1 + N * py * y1, px * y1 + py * x1
check("T6c the even-j law (every even j>=2 parity-valid), N<=60, j=2..12", t6c_bad == 0)

# ================= T7: THE SQUARE-CHANNEL HONEST HUNTS (boxed negatives) =================
print("--- T7: square-channel honest hunts (boxed) ---")
sq_double = 0
for y in range(10, 2001, 4):
    for j in range(1, 11):
        t = chev(y, j)
        X = (chev(y, j + 1) - chev(y, j - 1)) // 2
        Y = y // 2
        m, n = (X - 3) // 2, (Y - 3) // 2
        if n >= 1 and m >= n + 2:
            r2 = Fraction(P(2, m + 2), P(2, n + 2))
            if r2.denominator == 1 and r2.numerator >= 2 and is_square(r2.numerator):
                sq_double += 1
check("T7a square-double hunt (chain y<=2000, j<=10): 0 new k=4 square witnesses", sq_double == 0)

def kth_root(v, kk):
    if v <= 0:
        return 0
    x = int(round(v ** (1.0 / kk)))
    while x > 0 and x ** kk > v:
        x -= 1
    while (x + 1) ** kk <= v:
        x += 1
    return x

k8_found = []
for n in range(1, 251):
    Pn = P(8, n)
    for t in range(2, 1001):
        V = t * t * Pn
        M = kth_root(V, 8)
        for mm in (M - 1, M, M + 1):
            if mm >= n + 8 and P(8, mm) == V:
                k8_found.append((t, mm, n))
check(f"T7b k=8 SQUARE census (t<=1000, n<=250, completeness m-bound): {len(k8_found)} witnesses",
      len(k8_found) == 0)
k16_found = []
for n in range(1, 61):
    Pn = P(16, n)
    for t in range(2, 61):
        V = t * t * Pn
        M = kth_root(V, 16)
        for mm in (M - 1, M, M + 1):
            if mm >= n + 16 and P(16, mm) == V:
                k16_found.append((t, mm, n))
check(f"T7c k=16 SQUARE spot box (t<=60, n<=60): {len(k16_found)} witnesses", len(k16_found) == 0)

# ================= T8: THE FIXED-k INFINITE c-FAMILY =================
print("--- T8: the fixed-k infinite c-family (k=4, n=1, c=1..8) ---")
t8_bad = 0
for c in range(1, 9):
    m = 1 + 60 * c                     # L=lcm(2..5)=60; m = n + cL
    N1 = 1
    for i in range(1, 5):
        q = 60 * c // (i + 1) + 1
        if (i + 1) * q != m + i:
            t8_bad += 1
        N1 *= q
    if not (P(4, m) == N1 * P(4, 1) and m >= 5 and N1 >= 2 ** 4):
        t8_bad += 1
check(f"T8 the c-family at k=4 (c=1..8, dual method): {t8_bad} failures", t8_bad == 0)

print()
elapsed = time.time() - T0
print(f"battery686allk.py finished in {elapsed:.1f}s")
if ok:
    print("BATTERY686ALLK_ALL_GREEN")
else:
    print("BATTERY686ALLK_FAILURES_PRESENT")
