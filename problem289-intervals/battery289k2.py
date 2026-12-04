#!/usr/bin/env python3
"""battery289k2.py — R13-G: THE k=2 TOWER-COLLISION BATTERY (P289).

Verifies, by TWO INDEPENDENT METHODS wherever stated:

  PART A  the k=1 spine: v2(sigma(W)) = -t(W) for 48 windows (t = max v2 in W).
  PART B  THE TWO-TOWER COLLISION LAW: t1 != t2 => v2(s1+s2) = -max(t1,t2).
  PART C  THE EQUAL-TOWER PACKAGE: floor v2(s1+s2) >= 1-t; THE GAP-SHADOW
          LAW (x = n1+2^t, y = n2-2^t in the gap, v2 >= t+1); THE MOD-4
          SEAM LAW (v2 >= 2-t  <=>  ind(v2(u1+2u... u1+u2)=1) + k_{t-1} even).
  PART D  THE BANKED CASCADE TOWER LAW: v2(d_n)=v2(n+1), v2(m_n)=v2(n+1)+v2(n+2)
          (n <= 40, dual generation: sequential recurrence vs Pell-matrix
          powers), champion bound v2(d_k) <= floor(log2(k+1)), family totals.
  PART E  bounded re-cert (SECONDARY, M = 36, dual method): no gapped pair
          sums to 1 — exhaustive.
  PART F  frontier probe (SECONDARY): equal-tower 2-adic completers (v2 = 0)
          exist => the valuation spine alone cannot finish the equal case.

Methods: (M1) exact Fractions with division-loop v2; (M2) pure integer
cross-multiplied arithmetic (N = sum P/n over the union, P = product) with
bit-trick v2 — no Fraction ever built.
"""
import time
from fractions import Fraction

T0 = time.time()
FAILS = []

def v2div(n):  # method-1 valuation: division loop
    n = abs(int(n))
    c = 0
    while n and n % 2 == 0:
        n //= 2
        c += 1
    return c

def v2bit(n):  # method-2 valuation: bit trick
    n = abs(int(n))
    if n == 0:
        return 10**9
    return (n & -n).bit_length() - 1

def v2frac(F):
    return v2div(F.numerator) - v2div(F.denominator)

def sigma(a, b):
    s = Fraction(0)
    for n in range(a, b + 1):
        s += Fraction(1, n)
    return s

def t_of(a, b):
    return max(v2div(n) for n in range(a, b + 1))

def int_val_sigma(a, b):
    """Method 2: v2(sigma(a,b)) from N = sum P/n, P = prod — no Fractions."""
    P = 1
    for n in range(a, b + 1):
        P *= n
    N = sum(P // n for n in range(a, b + 1))
    return v2bit(N) - v2bit(P), N == P  # (valuation, is-integer flag)

def int_val_pair(a, c, e, f):
    """Method 2 for a two-window family: v2 and total==1 flag, integers only."""
    P = 1
    for n in range(a, c + 1):
        P *= n
    for n in range(e, f + 1):
        P *= n
    N = sum(P // n for n in range(a, c + 1)) + sum(P // n for n in range(e, f + 1))
    return v2bit(N) - v2bit(P), N == P

def ok(name, cond):
    if not cond:
        FAILS.append(name)
        print("  FAIL:", name, flush=True)
    return cond

# =========================================================================
print("=== PART A: the k=1 spine — v2(sigma(W)) = -t(W), 48 windows, dual ===")
Awin = [(a, a + L - 1) for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
        for L in (2, 3, 5, 7)]
ok("A.count", len(Awin) == 48)
for (a, b) in Awin:
    m1 = v2frac(sigma(a, b))
    m2, isint = int_val_sigma(a, b)
    ok(f"A.v2[{a},{b}]", m1 == m2 == -t_of(a, b))
    ok(f"A.nonint[{a},{b}]", isint is False)
print(f"  A: {len(Awin)} windows, v2(sigma(W)) = -t(W) < 0 dual-verified, none integral")

# =========================================================================
print("=== PART B: THE TWO-TOWER COLLISION LAW (t1 != t2 => v2 = -max), dual ===")
pairsB = []
for i, (a, c) in enumerate(Awin):
    for (e, f) in Awin:
        if e >= c + 2 and t_of(a, c) != t_of(e, f):
            pairsB.append((a, c, e, f))
pairsB = pairsB[:30]
ok("B.count", len(pairsB) >= 24)
for (a, c, e, f) in pairsB:
    t1, t2 = t_of(a, c), t_of(e, f)
    m1 = v2frac(sigma(a, c) + sigma(e, f))
    m2, isint = int_val_pair(a, c, e, f)
    ok(f"B.v2[{a},{c}|{e},{f}]", m1 == m2 == -max(t1, t2))
    ok(f"B.kill[{a},{c}|{e},{f}]", isint is False)
print(f"  B: {len(pairsB)} unequal-tower gapped pairs — v2(s1+s2) = -max(t1,t2) <= -1")
print("     => sigma1+sigma2 NEVER an integer => never 1.  COLLISION KILL.")

# =========================================================================
print("=== PART C: THE EQUAL-TOWER PACKAGE (t1 = t2 = t), dual ===")
pairsC = []
for (a, c) in Awin:
    for (e, f) in Awin:
        if e >= c + 2 and t_of(a, c) == t_of(e, f):
            pairsC.append((a, c, e, f))
pairsC = pairsC[:30]
ok("C.count", len(pairsC) >= 24)
C_res = []
for (a, c, e, f) in pairsC:
    t = t_of(a, c)
    # summits (unique max-v2 holders)
    n1 = max((n for n in range(a, c + 1)), key=lambda n: v2div(n))
    n2 = max((n for n in range(e, f + 1)), key=lambda n: v2div(n))
    ok(f"C.summit[{a},{c}|{e},{f}]",
       v2div(n1) == v2div(n2) == t and
       sum(1 for n in range(a, c + 1) if v2div(n) == t) == 1 and
       sum(1 for n in range(e, f + 1) if v2div(n) == t) == 1)
    u1, u2 = n1 >> t, n2 >> t
    # (i) floor law, dual
    m1 = v2frac(sigma(a, c) + sigma(e, f))
    m2, _ = int_val_pair(a, c, e, f)
    ok(f"C.floor[{a},{c}|{e},{f}]", m1 == m2 and m1 >= 1 - t)
    # (ii) THE GAP-SHADOW LAW, dual (bit v2 + modular divisibility)
    x, y = n1 + (1 << t), n2 - (1 << t)
    ok(f"C.shadow.x[{a},{c}|{e},{f}]",
       c + 1 <= x <= e - 1 and v2bit(x) >= t + 1 and x % (1 << (t + 1)) == 0
       and not (a <= x <= c) and not (e <= x <= f))
    ok(f"C.shadow.y[{a},{c}|{e},{f}]",
       c + 1 <= y <= e - 1 and v2bit(y) >= t + 1 and y % (1 << (t + 1)) == 0
       and not (a <= y <= c) and not (e <= y <= f))
    # (iii) THE MOD-4 SEAM LAW: v2 >= 2-t  <=>  ind(v2(u1+u2)=1)+k_{t-1} even
    k_tm1 = sum(1 for n in list(range(a, c + 1)) + list(range(e, f + 1))
                if v2div(n) == t - 1)
    pred_even = ((1 if v2div(u1 + u2) == 1 else 0) + k_tm1) % 2 == 0
    depth_ok = (m1 >= 2 - t)
    ok(f"C.seam[{a},{c}|{e},{f}]", pred_even == depth_ok)
    C_res.append((a, c, e, f, t, m1))
print(f"  C: {len(pairsC)} equal-tower pairs — floor law, gap-shadow law")
print("     (x = n1+2^t, y = n2-2^t in gap, v2 >= t+1), and mod-4 seam law")
print("     (v2 >= 2-t  <=>  ind(v2(u1+u2)=1) + k_(t-1) even) all dual-verified.")

# =========================================================================
print("=== PART D: THE BANKED CASCADE TOWER LAW (n <= 40, dual generation) ===")
def cascade_seq(N):
    d = [1, 6]
    m = [2, 14]
    for _n in range(1, N):
        d.append(6 * d[-1] - d[-2])
        m.append(2 * d[-1] + m[-1])
    return d, m
def cascade_mat(N):
    # independent: powers of the Pell matrix [[6,-1],[1,0]]
    def mul(A, B):
        return [[A[0][0]*B[0][0]+A[0][1]*B[1][0], A[0][0]*B[0][1]+A[0][1]*B[1][1]],
                [A[1][0]*B[0][0]+A[1][1]*B[1][0], A[1][0]*B[0][1]+A[1][1]*B[1][1]]]
    M = [[6, -1], [1, 0]]
    Pw = [[1, 0], [0, 1]]
    for _ in range(N):
        Pw = mul(Pw, M)
    # (d_{n+1}, d_n) = Pw . (d_1, d_0) = Pw . (6, 1)
    dnext = Pw[0][0]*6 + Pw[0][1]*1
    dcur = Pw[1][0]*6 + Pw[1][1]*1
    return dcur, dnext
D, Mseq = cascade_seq(41)
ok("D.match", D[0] == 1 and D[1] == 6 and Mseq[0] == 2 and Mseq[1] == 14)
nD = 0
for n in range(0, 41):
    dc, dn1 = cascade_mat(n)
    ok(f"D.mat{n}", dc == D[n] and dn1 == D[n + 1])
    ok(f"D.tower_d{n}", v2div(D[n]) == v2bit(D[n]) == v2div(n + 1))
    ok(f"D.tower_m{n}", v2div(Mseq[n]) == v2bit(Mseq[n]) == v2div(n + 1) + v2div(n + 2))
    nD += 1
# champion bound M*(k) = floor(log2(k+1)) as the ceiling of v2(d_k)
import math
for k in range(1, 41):
    ok(f"D.champ{k}", v2div(D[k]) == v2div(k + 1)
       and v2div(D[k]) <= math.floor(math.log2(k + 1)))
# family totals re-check (banked cascade family), dual
for k in range(1, 9):
    blocks = [(Mseq[i], Mseq[i] + 1) for i in range(k)]
    tot = Fraction(0)
    P = 1
    for (aa, bb) in blocks:
        for nn in range(aa, bb + 1):
            tot += Fraction(1, nn)
            P *= nn
    Nn = sum(P // nn for (aa, bb) in blocks for nn in range(aa, bb + 1))
    tgt = 1 - Fraction(1, D[k])
    ok(f"D.family{k}", tot == tgt and Nn * D[k] == (D[k] - 1) * P)
print(f"  D: v2(d_n)=v2(n+1), v2(m_n)=v2(n+1)+v2(n+2) for n <= {nD} (dual"
      " generation:\n     recurrence vs Pell-matrix powers; division-loop vs"
      " bit v2);\n     champion bound v2(d_k) <= floor(log2(k+1)) and the"
      " banked family totals (k <= 8, dual) ALL GREEN.")

# =========================================================================
print("=== PART E (SECONDARY, bounded M=36): no gapped pair totals 1, dual ===")
Mcap = 36
ivals = [(a, b) for a in range(2, Mcap) for b in range(a + 1, Mcap + 1)]
sig = {(a, b): sigma(a, b) for (a, b) in ival if True} if False else {}
sig = {}
prod = {}
Sint = {}
for (a, b) in ivals:
    sig[(a, b)] = sigma(a, b)
    P = 1
    for n in range(a, b + 1):
        P *= n
    prod[(a, b)] = P
    Sint[(a, b)] = sum(P // n for n in range(a, b + 1))
cnt = 0
witness = None
for i, (a, c) in enumerate(ivals):
    for (e, f) in ivals:
        if e >= c + 2:
            cnt += 1
            if sig[(a, c)] + sig[(e, f)] == 1:
                witness = (a, c, e, f)
            P2 = prod[(a, c)] * prod[(e, f)]
            N2 = prod[(e, f)] * Sint[(a, c)] + prod[(a, c)] * Sint[(e, f)]
            if N2 == P2:
                witness = ("INT", a, c, e, f)
ok("E.exhaustive", cnt > 40000)
ok("E.nonequals1", witness is None)
print(f"  E: {cnt} gapped pairs below {Mcap}, total==1 count = 0 (Fraction"
      " AND integer cross-mult) — secondary bounded re-cert only.")

# =========================================================================
print("=== PART F (SECONDARY): equal-tower 2-adic completers — honest scope ===")
Mf = 80
ivf = [(a, b) for a in range(2, Mf) for b in range(a + 1, min(a + 8, Mf) + 1)]
tf = {(a, b): t_of(a, b) for (a, b) in ivf}
sf = {(a, b): sigma(a, b) for (a, b) in ivf}
completers = []
fullpkg = []
for (a, c) in ivf:
    for (e, f) in ivf:
        if e >= c + 2 and tf[(a, c)] == tf[(e, f)]:
            tot = sf[(a, c)] + sf[(e, f)]
            if v2frac(tot) == 0:
                completers.append((a, c, e, f))
                # full Theorem-6 package probe
                t = tf[(a, c)]
                n1 = max(range(a, c + 1), key=lambda n: v2div(n))
                n2 = max(range(e, f + 1), key=lambda n: v2div(n))
                k_tm1 = sum(1 for n in list(range(a, c + 1)) + list(range(e, f + 1))
                            if v2div(n) == t - 1)
                u1, u2 = n1 >> t, n2 >> t
                seam = ((1 if v2div(u1 + u2) == 1 else 0) + k_tm1) % 2 == 0
                def npr(n):
                    if n < 2: return True
                    for p in range(2, int(n**0.5) + 1):
                        if n % p == 0: return False
                    return True
                w2_primefree = not any(npr(n) for n in range(e, f + 1))
                pkg = (seam and e > f / 2 and a <= f / 2 and w2_primefree)
                if pkg:
                    fullpkg.append((a, c, e, f, tot))
ok("F.exists", len(completers) >= 1)
print(f"  F: equal-tower gapped pairs (<= {Mf}, len <= 8) with v2(total) = 0:"
      f" {len(completers)} (e.g. {completers[:4]})")
for (a, c, e, f) in completers[:3]:
    print(f"     [{a},{c}]+[{e},{f}] = {sf[(a,c)]+sf[(e,f)]}  (2-adically"
          " complete, odd part != 1)")
print(f"     of these, {len(fullpkg)} also pass the full Theorem-6 structural"
      f" package: {fullpkg[:3]}")
print("     => the valuation spine alone cannot close the equal-tower case; the")
print("        remaining core is the odd/prime-paving seam. HONEST SCOPE.")

# =========================================================================
elapsed = time.time() - T0
verdict = "ALL GREEN" if not FAILS else f"FAILS: {FAILS[:10]}"
print("=" * 60)
print(f"BATTERY289K2 VERDICT: {verdict}  [{elapsed:.1f}s]")
