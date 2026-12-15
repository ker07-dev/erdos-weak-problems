#!/usr/bin/env python3
# DOUBTER B-05 — independent adversarial audit of the A-05 periodicity rung
# (Erdos #708). Every check written from scratch: own factorizer, own CRT,
# own certificate scan, own EXHAUSTIVE-BRUTE-FORCE minB (no DP reuse), own DP
# as a second oracle. Receipt -> stdout.

from itertools import combinations
from functools import lru_cache

RED = []

def check(name, cond):
    print(f"  {name}: {'GREEN' if cond else 'RED'}")
    if not cond:
        RED.append(name)

def factorize(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def vp(p, n):
    v = 0
    while n and n % p == 0:
        n //= p
        v += 1
    return v

def supp(A, p):
    return sum(vp(p, a) for a in A)

def axes_of(A):
    s = set()
    for a in A:
        s |= set(factorize(a))
    return sorted(s)

def crt(rs):
    a, m = rs[0]
    for a2, m2 in rs[1:]:
        assert m % m2 or m2 % m  # coprime check (m, m2) = 1
        t = ((a2 - a) * pow(m, -1, m2)) % m2
        a, m = a + m * t, m * m2
    return a % m

def f_pq(M, p, q):
    return M // p + M // q - M // (p * q)

def build_M(n, p, q):
    lo, hi = 1, 8 * n * p * q
    while lo < hi:
        mid = (lo + hi) // 2
        if f_pq(mid, p, q) >= n:
            hi = mid
        else:
            lo = mid + 1
    assert f_pq(lo, p, q) == n and (lo == 1 or f_pq(lo - 1, p, q) == n - 1)
    return lo

def build_A(M, p, q):
    return [x for x in range(2, M + 1) if x % p == 0 or x % q == 0]

def build_t(p, q, r, c, M):
    # clone-p / shift-q branch ('A'), own reimplementation
    def logf(b):
        k = 0
        while b ** (k + 1) <= M:
            k += 1
        return k
    Kp, Kq = logf(p), logf(q)
    J = (M.bit_length() - 1) + 2
    rs = [(0, p ** (Kp + 1)), (q - r, q ** (Kq + 2)), (c, 2 ** J)]
    return crt(rs)

def kernL(A, p, q):
    return 2 ** (supp(A, 2) + 1) * p ** (supp(A, p) + 1) * q ** (supp(A, q) + 1)

def cert(A, t, p, q):
    """Recompute the four obstruction identities from the raw window."""
    M = max(A)
    W = range(t + 1, t + M + 1)
    sp, sq = sum(vp(p, x) for x in W), sum(vp(q, x) for x in W)
    F = [x for x in W if x % p == 0 or x % q == 0]
    f2 = sum(vp(2, x) for x in F)
    return (sp == supp(A, p) and sq == supp(A, q)
            and len(F) == len(A) and f2 < supp(A, 2))

def brute_minB(A, t, limit):
    """EXHAUSTIVE enumeration: least |B'| <= limit with window cells whose
    valuation vector dominates A's vector; None if none exists."""
    M = max(A)
    cells = list(range(t + 1, t + M + 1))
    ax = axes_of(A)
    tgt = tuple(supp(A, p) for p in ax)
    vecs = [tuple(vp(p, x) for p in ax) for x in cells]
    n = len(cells)
    for k in range(1, limit + 1):
        for idx in combinations(range(n), k):
            acc = [0] * len(ax)
            for i in idx:
                v = vecs[i]
                for j in range(len(ax)):
                    acc[j] += v[j]
            if all(a >= b for a, b in zip(acc, tgt)):
                return k
    return None

def dp_minB(A, t):
    """Own DP oracle (remaining-vector recursion, take/skip per cell)."""
    M = max(A)
    cells = list(range(t + 1, t + M + 1))
    ax = axes_of(A)
    tgt = tuple(supp(A, p) for p in ax)
    vecs = [tuple(min(vp(p, x), e) for p, e in zip(ax, tgt)) for x in cells]
    n = len(cells)

    @lru_cache(maxsize=None)
    def go(i, rem):
        if not any(rem):
            return 0
        if i == n:
            return 10 ** 9
        best = go(i + 1, rem)
        v = vecs[i]
        rem2 = tuple(max(0, r - c) for r, c in zip(rem, v))
        if any(c for c in v):
            best = min(best, 1 + go(i + 1, rem2))
        return best
    r = go(0, tgt)
    return None if r >= 10 ** 9 else r

print("== DOUBTER B-05 INDEPENDENT AUDIT: Erdos-708 periodicity rung ==")
print("== D1: front-row demand sets / axes ==")
A8 = [3, 5, 6, 9, 10, 12, 15, 18]
A9 = [3, 5, 6, 9, 10, 12, 15, 18, 20]
check("A8 = mult(3 or 5) <= 18", A8 == build_A(18, 3, 5))
check("A9 = mult(3 or 5) <= 20", A9 == build_A(20, 3, 5))
check("axes(A8) = {2,3,5}", axes_of(A8) == [2, 3, 5])
check("axes(A9) = {2,3,5}", axes_of(A9) == [2, 3, 5])

print("== D2: L8 / L9 lcm-structure (claimed 2^6*3^9*5^4 / 2^8*3^9*5^5) ==")
check("L8 = 787320000 has exactly 2^6*3^9*5^4",
      factorize(787320000) == {2: 6, 3: 9, 5: 4})
check("L9 = 15746400000 has exactly 2^8*3^9*5^5",
      factorize(15746400000) == {2: 8, 3: 9, 5: 5})
e8 = (supp(A8, 2), supp(A8, 3), supp(A8, 5))
e9 = (supp(A9, 2), supp(A9, 3), supp(A9, 5))
print(f"  e-vector A8 = {e8} (Lean says (5,8,3)); A9 = {e9} (Lean says (7,8,4))")
check("e-vector A8 = (5,8,3)", e8 == (5, 8, 3))
check("e-vector A9 = (7,8,4)", e9 == (7, 8, 4))
check("L8 == 2^(e2+1)3^(e3+1)5^(e5+1) of A8",
      2 ** (e8[0] + 1) * 3 ** (e8[1] + 1) * 5 ** (e8[2] + 1) == 787320000)
check("L9 == 2^(e2+1)3^(e3+1)5^(e5+1) of A9",
      2 ** (e9[0] + 1) * 3 ** (e9[1] + 1) * 5 ** (e9[2] + 1) == 15746400000)

print("== D3: obstruction windows 114050 / 88128 are real (raw certificate) ==")
check("cert A8 @ 114050", cert(A8, 114050, 3, 5))
check("cert A9 @ 88128", cert(A9, 88128, 3, 5))

print("== D4: certificate transport t + kL (k=1,2,3,7) ==")
for (A, t, L, nm) in [(A8, 114050, 787320000, "A8/L8"),
                      (A9, 88128, 15746400000, "A9/L9")]:
    for k in (1, 2, 3, 7):
        check(f"cert {nm} @ t+{k}L", cert(A, t + k * L, 3, 5))

print("== D5: EXHAUSTIVE-BRUTE-FORCE minB at t, t+L, t+2L, t+3L (front rows) ==")
for (A, t, L, want, nm) in [(A8, 114050, 787320000, 9, "A8"),
                            (A9, 88128, 15746400000, 10, "A9")]:
    for k in (0, 1, 2, 3):
        tt = t + k * L
        lo = brute_minB(A, tt, want - 1)
        check(f"brute: NO cover of size <= {want-1} for {nm} @ t+{k}L",
              lo is None)
        d = dp_minB(A, tt)
        check(f"DP minB({nm} @ t+{k}L) = {want} (DP said {d})",
              d == want)

print("== D6: the four frozen Lean witness lists are true covers ==")
WL = [("B8L16", A8, 114050,
       [114051, 114052, 114054, 114055, 114057, 114060, 114063, 114065, 114066]),
      ("B9L16", A9, 88128,
       [88130, 88131, 88132, 88134, 88135, 88137, 88140, 88143, 88145, 88146]),
      ("B8P708", A8, 787434050,
       [787434051, 787434052, 787434054, 787434055, 787434057, 787434060,
        787434063, 787434065, 787434066]),
      ("B9P708", A9, 15746488128,
       [15746488130, 15746488131, 15746488132, 15746488134, 15746488135,
        15746488137, 15746488140, 15746488143, 15746488145, 15746488146])]
for (nm, A, t, B) in WL:
    M = max(A)
    pA = 1
    for a in A:
        pA *= a
    pB = 1
    for b in B:
        pB *= b
    inwin = all(t < b <= t + M for b in B) and B == sorted(B)
    ax = axes_of(A)
    dom = all(sum(vp(p, b) for b in B) >= supp(A, p) for p in ax)
    check(f"{nm}: len={len(B)}, cells in window, exact division pB%pA==0",
          len(B) == len(A) + 1 and inwin and dom and pB % pA == 0)

print("== D7: rows n=8..12, own CRT rebuild + own DP at t, t+L, t+2L, t+3L ==")
ROWS = [(8, 5, 3, 1, 2, 114050), (9, 3, 5, 2, 0, 88128),
        (10, 5, 3, 1, 2, 114050), (11, 5, 3, 1, 2, 114050),
        (12, 3, 5, 2, 0, 88128)]
for (n, p, q, r, c, tdoc) in ROWS:
    M = build_M(n, p, q)
    A = build_A(M, p, q)
    check(f"n={n}: |A| = n", len(A) == n)
    t = build_t(p, q, r, c, M)
    check(f"n={n}: own CRT rebuild t == doc t ({t} vs {tdoc})", t == tdoc)
    check(f"n={n}: raw cert at t", cert(A, t, p, q))
    L = kernL(A, p, q)
    vals = [dp_minB(A, t + k * L) for k in (0, 1, 2, 3)]
    check(f"n={n}: DP minB at t/t+L/t+2L/t+3L = {vals} (want all {n+1})",
          vals == [n + 1] * 4)

print("== D8: discrimination / period sharpness (hardening) ==")
breaks = [i for i in range(1, 13) if not cert(A8, 114050 + i, 3, 5)]
print(f"  offsets i in 1..12 with cert BROKEN at 114050+i: {breaks}")
check("certificate is NOT translation-invariant (some offset breaks)",
      len(breaks) >= 1)
# minimal exponents that still transport the A8 certificate
mina = min(a for a in range(1, 10)
           if cert(A8, 114050 + 2 ** 6 * 3 ** a * 5 ** 4, 3, 5))
minb = min(b for b in range(1, 8)
           if cert(A8, 114050 + 2 ** b * 3 ** 9 * 5 ** 4, 3, 5))
mind = min(d for d in range(1, 6)
           if cert(A8, 114050 + 2 ** 6 * 3 ** 9 * 5 ** d, 3, 5))
Lstar = 2 ** minb * 3 ** mina * 5 ** mind
print(f"  minimal transporting exponents (2,3,5) = ({minb},{mina},{mind}); "
      f"L* = {Lstar}; L* | L8: {787320000 % Lstar == 0}")
check("stated L8 is a multiple of the minimal transport period",
      787320000 % Lstar == 0)

print()
if RED:
    print(f"== DOUBTER_B05_RED: {RED} ==")
else:
    print("== DOUBTER_B05_ALL_GREEN ==")
