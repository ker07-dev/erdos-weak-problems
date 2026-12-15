#!/usr/bin/env python3
"""doubter686ak.py — S110 / B07 DOUBTER audit battery for p07 (Erdos 686 All-K).

Independent of battery686ak.py in code paths and grids:
  * window products via two distinct paths (factorial ratio / loop),
  * fresh (k,n,c) and (a,b,x) grids disjoint from the attacker's,
  * witness-minimality scans (the 'FIRST k=5/6/7/8 witness' prose test),
  * k=5 square census by m-enumeration (attacker: t-enumeration + root match),
  * N=4 bounded representation search (the 'smallest undetermined' honesty test),
  * non-squareness of product-form and lcm-form construction N.
Receipt: doubter686ak_output.txt.
"""
import sys, time, random
from math import gcd, isqrt, factorial
sys.set_int_max_str_digits(1000000)
T0 = time.time()
ok = True


def check(name, cond):
    global ok
    print(("PASS" if cond else "FAIL"), name)
    ok &= cond


def Pl(k, x):  # loop path
    r = 1
    for i in range(1, k + 1):
        r *= (x + i)
    return r


def Pf(k, x):  # factorial-ratio path
    return factorial(x + k) // factorial(x)


def lcm_range(lo, hi):
    L = 1
    for i in range(lo, hi + 1):
        L = L * i // gcd(L, i)
    return L


def is_square(v):
    return isqrt(v) ** 2 == v


random.seed(68668)

# D1 definitional cross-path agreement
check("D1 Pf == Pl on 30 nodes (k,x) incl. tower nodes",
      all(Pf(k, x) == Pl(k, x) for k in (2, 3, 5, 8, 13, 50) for x in (0, 1, 6, 61, 2521)))

# D2 THE ALL-K ALL-N LAW, product form m = n + P_k(n) — fresh grid
bad = []
for k in [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 50]:
    for n in [1, 2, 4, 6, 9, 13, 27, 64, 99]:
        L = Pl(k, n)
        m = n + L
        Nc = 1
        for i in range(1, k + 1):
            q = L // (n + i) + 1
            if L % (n + i) or (n + i) * q != m + i:
                bad.append(('term', k, n, i))
            Nc *= q
        num, den = Pl(k, m), Pl(k, n)
        if num % den or num // den != Nc or m < n + k or Nc < 2 ** k:
            bad.append(('law', k, n))
check(f"D2 all-k all-n law, product form, 198 fresh cells: {len(bad)} failures {bad[:4]}", not bad)

# D3 lcm minimal form m = n + lcm(n+1..n+k) — fresh grid
bad = []
for k in list(range(2, 41, 3)) + [40]:
    for n in [1, 3, 7, 20, 37]:
        L = lcm_range(n + 1, n + k)
        m = n + L
        Nc = 1
        for i in range(1, k + 1):
            Nc *= L // (n + i) + 1
        num, den = Pl(k, m), Pl(k, n)
        if num % den or num // den != Nc or m < n + k or Nc < 2 ** k:
            bad.append((k, n))
check(f"D3 all-k law, lcm minimal form, {len(list(range(2, 41, 3))) + 1}x5 fresh cells: {len(bad)} failures",
      not bad)

# D4 split identity — fresh large nodes + randomized
nodes = [(1, 1, 10**9), (2, 3, 10**8), (13, 29, 10**6), (7, 11, 34567), (20, 31, 999),
         (6, 9, 123456), (1, 40, 17), (40, 1, 17), (12, 12, 2521), (25, 25, 61),
         (3, 5, 0), (8, 8, 1), (4, 4, 2521), (2, 2, 2523)]
b1 = [t for t in nodes if Pl(t[0] + t[1], t[2]) != Pl(t[0], t[2]) * Pl(t[1], t[2] + t[0])]
b2 = 0
for (a, bb) in [(3, 4), (9, 2), (15, 15), (2, 7), (31, 6)]:
    for _ in range(120):
        x = random.randrange(0, 10**7)
        if Pl(a + bb, x) != Pl(a, x) * Pl(bb, x + a):
            b2 += 1
check(f"D4 split identity P_(a+b)(x)=P_a(x)P_b(x+a): 14 fixed + 600 random nodes: {len(b1)}+{b2} failures",
      not b1 and b2 == 0)

# D5 the k=8 tower — direct big-int (factorial path)
N8 = 4560521631311492951780
run = [(2521, 1, 1060501), (2523, 3, 318655), (2525, 5, 151981), (2527, 7, 88796)]
check("D5a 4-run k=2 witnesses (factorial path)",
      all(Pf(2, mm) == NN * Pf(2, nn) for (mm, nn, NN) in run))
prod = 1060501 * 318655 * 151981 * 88796
check("D5b run product == N8 literal", prod == N8)
check("D5c Pf(8,2521) == prod * Pf(8,1)", Pf(8, 2521) == prod * Pf(8, 1))
check("D5d Pf(8,2521) == N8 * Pf(8,1)", Pf(8, 2521) == N8 * Pf(8, 1))
check("D5e split replay Pf(8,2521) == prod Pf(2,2521+2s)",
      Pf(8, 2521) == Pf(2, 2521) * Pf(2, 2523) * Pf(2, 2525) * Pf(2, 2527)
      and Pf(8, 1) == Pf(2, 1) * Pf(2, 3) * Pf(2, 5) * Pf(2, 7) == 362880)
R = 5 * 13 * 79 * 97 * 101 * 281 * 421 * 631
check("D5f N8 == 1102^2 * R, R non-square", N8 == 1102 ** 2 * R and not is_square(R))
check("D5g sizes: N8 >= 2^8, 2521 >= 1+8, 22 digits", N8 >= 2 ** 8 and 2521 >= 9 and len(str(N8)) == 22)

# D6 N16 literal — loop path + split cross-path
N16 = 725078115398750106741311818703348803968281898479520313550931927144968083356549957688136641831594050
num, den = Pl(16, 12252241), Pl(16, 1)
num2 = Pl(8, 12252241) * Pl(8, 12252249)  # split cross-path P_16(x) = P_8(x) P_8(x+8)
check("D6 N16 literal == P16(12252241)/P16(1) (loop == split cross-path), 99 digits, >= 2^16",
      num % den == 0 and num // den == N16 and num == num2 and len(str(N16)) == 99 and N16 >= 2 ** 16)

# D7 ladder Lambdas a=1..6 + closed recurrence + witnesses a=1..6
LAM = [6, 60, 2520, 12252240, 144403552893600, 1182266884102822267511361600]
mine = [lcm_range(1, 2 ** a + 1) for a in range(1, 7)]
rec = True
for a in range(1, 6):
    g = mine[a - 1]
    for i in range(2 ** a + 2, 2 ** (a + 1) + 2):
        g = g * i // gcd(g, i)
    rec &= g == mine[a]
check("D7 Lambda_a = lcm(1..2^a+1) table + closed recurrence Lambda_{a+1}", mine == LAM and rec)
lw = True
for a in range(1, 7):
    k = 2 ** a
    m = 1 + mine[a - 1]
    num, den = Pl(k, m), Pl(k, 1)
    lw &= num % den == 0 and num // den >= 2 ** k and m >= 1 + k
check("D7b ladder witnesses a=1..6 (sizes, N >= 2^k, m = 1+Lambda_a)", lw)

# D8 c-family — fresh grid
bad = []
for k in [2, 3, 5, 7, 8, 11]:
    for n in [1, 2, 5]:
        for c in [1, 2, 3, 5, 8, 13, 21]:
            L = c * Pl(k, n)
            m = n + L
            num, den = Pl(k, m), Pl(k, n)
            Nc = 1
            good = True
            for i in range(1, k + 1):
                q = L // (n + i) + 1
                good &= (L % (n + i) == 0) and (n + i) * q == m + i
                Nc *= q
            if not (good and num % den == 0 and num // den == Nc and m >= n + k and Nc >= 2 ** k):
                bad.append((k, n, c))
check(f"D8 c-family 126 fresh cells: {len(bad)} failures", not bad)

# D9 THE 'FIRST WITNESS' AUDIT — minimality scans the attacker never ran
firsts_n1 = {}
for k in (5, 6, 7, 8):
    den = Pl(k, 1)
    for m in range(1 + k, 4000):
        if Pl(k, m) % den == 0:
            firsts_n1[k] = (m, Pl(k, m) // den)
            break
print("D9a first n=1 k-witnesses by m (k=5..8):", firsts_n1)
below61 = [(m, Pl(5, m) // 720) for m in range(6, 61) if Pl(5, m) % 720 == 0]
cnt8 = sum(1 for m in range(9, 2521) if Pl(8, m) % 362880 == 0)
print(f"D9b n=1 k=5 witnesses with m<61: {below61}")
print(f"D9c n=1 k=8 witnesses with m<2521: {cnt8}")
check("D9d 'FIRST k=5/6/7 witness' prose FALSE: true first n=1 witnesses are (6,77),(8,429),(9,1430)",
      firsts_n1.get(5) == (6, 77) and firsts_n1.get(6) == (8, 429) and firsts_n1.get(7) == (9, 1430))
check("D9e 'FIRST k=8 WITNESS OF #686 (2521,1)' prose FALSE: true first is (10,4862); many below 2521",
      firsts_n1.get(8) == (10, 4862) and cnt8 > 1)
for k in (5, 6, 7, 8):
    hit = None
    for m in range(1 + k, 4000):
        Pm = Pl(k, m)
        for n in range(1, m - k + 1):
            Pn = Pl(k, n)
            if Pm % Pn == 0 and Pm // Pn >= 2:
                hit = (m, n, Pm // Pn)
                break
        if hit:
            break
    print(f"D9f first any-n k={k} witness (m,n,N): {hit}")

# D10 k=5 SQUARE census — independent m-enumeration of the t<=600, n<=600 band
cap = 360000 * Pl(5, 600)
M = int(round(cap ** 0.2)) + 2
while Pl(5, M) > cap:
    M -= 1
while Pl(5, M + 1) <= cap:
    M += 1
P5n = [Pl(5, n) for n in range(0, 601)]
sq_band, sq_beyond = [], []
for m in range(6, M + 1):
    Pm = Pl(5, m)
    for n in range(1, min(600, m - 5) + 1):
        if Pm % P5n[n] == 0:
            Q = Pm // P5n[n]
            if is_square(Q):
                t = isqrt(Q)
                (sq_band if t <= 600 else sq_beyond).append((m, n, t))
print(f"D10 k=5 square census by m-scan (m<={M}): band squares: {sq_band[:10]}, beyond-band: {len(sq_beyond)}")
check("D10 k=5 square census t<=600, n<=600 by independent m-enumeration: 0 witnesses", not sq_band)

# D11 N=4 bounded representation search (honesty consistency)
found4 = []
for k in range(2, 9):
    targ = {}
    for m in range(1 + k, 1600):
        targ[Pl(k, m)] = m
    for n in range(1, 31):
        h = targ.get(4 * Pl(k, n))
        if h:
            found4.append((k, h, n))
print(f"D11 N=4 representations found (k<=8, n<=30, m<1600): {found4}")
check("D11 N=4 not representable in the bounded box (consistent with 'smallest undetermined N=4')",
      not found4)

# D12 construction-N non-squareness (product form k<=48, lcm form k<=40)
sqP = [k for k in range(2, 49) if is_square(Pl(k, 1 + Pl(k, 1)) // Pl(k, 1))]
sqL = []
for k in range(2, 41):
    Lam = lcm_range(2, k + 1)
    N = Pl(k, 1 + Lam) // Pl(k, 1)
    if is_square(N):
        sqL.append(k)
print(f"D12 product-form squares k<=48: {sqP}; lcm-form squares k<=40: {sqL}")
check("D12 construction N non-square: product form k<=48 and lcm form k<=40, none square",
      not sqP and not sqL)

# D13 the ladder-witness literals themselves — independent re-verify (valid, NOT first)
W = [(5, 61, 1489488), (6, 421, 1160952744810), (7, 841, 7629005427909294)]
okw = all(Pl(k, m) == N * Pl(k, 1) and m == 1 + lcm_range(2, k + 1) and N >= 2 ** k and m >= 1 + k
          for (k, m, N) in W)
check("D13 the (61,1)/(421,1)/(841,1) ladder witnesses re-verified (genuine, but NOT first)", okw)
c4 = (Pl(2, 241) == 99 ** 2 * Pl(2, 1) and Pl(2, 243) == 2989 * Pl(2, 3)
      and Pl(4, 241) == (99 ** 2 * 2989) * Pl(4, 1)
      and Pl(2, 47) == 14 ** 2 * Pl(2, 2) and Pl(2, 49) == 85 * Pl(2, 4)
      and Pl(4, 47) == 16660 * Pl(4, 2)
      and Pl(2, 74) == 15 * Pl(2, 18) and Pl(2, 76) == 13 * Pl(2, 20)
      and Pl(4, 74) == 195 * Pl(4, 18))
check("D14 composed k=4 receipts (241,1)/(47,2)/(74,18) re-verified", c4)

print()
print(f"doubter686ak.py finished in {time.time() - T0:.1f}s")
print("DOUBTER686AK_" + ("ALL_GREEN" if ok else "FAILURES_PRESENT"))
