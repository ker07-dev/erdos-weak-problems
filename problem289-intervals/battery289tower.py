#!/usr/bin/env python3
"""battery289tower.py — T7: THE 2-ADIC TOWER battery (the Lean-mirror for
Erdos289Tower.lean, the P289 2-adic tower cell on the certified cascade).

TESTS (dual-method throughout; every decide row pre-verified with exact
integer arithmetic; finite checks carry their explicit bounds):

[1] CASCADE BACK-AGREEMENT (with the certified cascade kernel, battery289b):
    the sequences rebuilt from the recurrences match the banked value rows;
    the four cascade laws (additive recurrence, Pell, S-relation, split core)
    re-certified n ≤ 39 (integer method).
[2] THE D-TOWER (PART A) dual method: vtwo(d_n) == vtwo(n+1) for n ≤ 39 —
    method A: factorization vtwo; method B: direct power-divisibility
    (2^v | d_n and odd part odd); method C: THE DOUBLING LAW verified in both
    statement forms for k ≤ 20; method D: the parity law band.
[3] THE M-TOWER (PART B) dual: vtwo(m_n) == vtwo(n+1) + vtwo(n+2) for n ≤ 39
    (methods A and B) + the split-core valuation transfer cross-check +
    m_n even / m_n+1 odd band (the block-champion structure).
[4] THE WINDOW TOWER LAW / CHAMPION LAWS (PART C) band: for every window
    a in [1,200], length 2..12 — dual method:
      (i) Fraction method: reduced numerator ODD, reduced denominator has
          vtwo == the window's max vtwo, denominator > 1 (never integer);
      (ii) raw integer method: vtwo(inum) + M == vtwo(iprod) — the exact
          Lean statement form of e289t_window_law.
[5] THE KILL BANDS (explicit finite bounds):
    (a) k=1: no window with a <= 400, length 2..10 sums to exactly 1;
    (b) odd-d: for odd d in {1,3,...,61} U {35, 1189} (the cascade's odd
        nodes), no window with a <= 2000, length 2..8 sums to exactly 1/d;
    (c) champion uniqueness: in every window (a <= 100, len <= 16) the max
        vtwo is attained exactly once.
[6] SPOT-CHECKS: the tower rungs d_{2^a-1} for a = 1..5 (v2 = a) with exact
    factorizations (d_15 = 16*19594173939, d_31 = 2^5 * odd) and the m-side
    rungs (m_1, m_2, m_3, m_7, m_14, m_15).
"""
import time
from fractions import Fraction

T0 = time.time()
FAIL = []

def vtwo(n):
    v = 0
    while n > 0 and n % 2 == 0:
        v += 1
        n //= 2
    return v

def build(N):
    d = [1, 6]
    m = [2]
    for n in range(N - 2):
        d.append(6 * d[-1] - d[-2])
    for n in range(N - 1):
        m.append(2 * d[n + 1] + m[n])
    return d, m

def harmonic_prefix(K):
    H = [Fraction(0)] * (K + 2)
    for k in range(1, K + 2):
        H[k] = H[k - 1] + Fraction(1, k)
    return H

def sigma_via_prefix(H, a, b):
    return H[b] - H[a - 1]

def iprod_range(a, b):
    p = 1
    for n in range(a, b + 1):
        p *= n
    return p

def inum_range(a, b):
    D = iprod_range(a, b)
    return sum(D // n for n in range(a, b + 1))

def check(name, cond):
    if not cond:
        FAIL.append(name)
    return cond

def main():
    print("=== battery289tower.py — THE P289 2-ADIC TOWER battery ===")
    d, m = build(45)   # d[0..44], m[0..44] (the doubling check reaches index 44)

    # ---------------- [1] CASCADE BACK-AGREEMENT ----------------
    banked_d = [1, 6, 35, 204, 1189, 6930, 40391, 235416, 1372105,
                7997214, 46611179, 271669860, 1583407981]
    banked_m = [2, 14, 84, 492, 2870, 16730, 97512, 568344, 3312554,
                19306982, 112529340, 655869060, 3822685022]
    ok1 = (d[:13] == banked_d) and (m[:13] == banked_m)
    for n in range(39):
        assert d[n + 2] + d[n] == 6 * d[n + 1]           # additive recurrence
        assert d[n + 1] ** 2 + d[n] ** 2 == 6 * d[n] * d[n + 1] + 1   # Pell
        assert d[n + 1] == d[n] + 2 * m[n] + 1            # S-relation
        assert m[n] * (m[n] + 1) == d[n] * d[n + 1]       # split core
    ok1 = ok1 and True
    print(f"[1] cascade back-agreement + 4 laws n<=39: "
          f"{'GREEN' if ok1 else 'FAIL'}")

    # ---------------- [2] THE D-TOWER (dual method) ----------------
    okA = all(vtwo(d[n]) == vtwo(n + 1) for n in range(41))
    # method B: direct power-divisibility
    okB = True
    for n in range(41):
        v = vtwo(n + 1)
        okB &= (d[n] % (2 ** v) == 0) and ((d[n] >> v) % 2 == 1) \
               and (d[n] % (2 ** (v + 1)) != 0 if v + 1 <= 63 else True)
    # method C: the doubling law, both statement forms
    okC = True
    for k in range(21):
        lhs = d[2 * k + 3]
        rhs = 2 * d[k + 1] * (3 * d[k + 1] - d[k])
        okC &= (lhs == rhs)
        # sub-free pair form
        okC &= (d[2 * k + 3] + 2 * d[k] * d[k + 1] == 6 * d[k + 1] ** 2)
        okC &= (d[2 * k + 4] + d[k] * d[k + 2] + d[k + 1] ** 2
                == 6 * d[k + 1] * d[k + 2])
    # method D: parity band
    okD = all((d[n] % 2 == 0) == (n % 2 == 1) for n in range(41))
    check("D-tower A", okA); check("D-tower B", okB)
    check("doubling C", okC); check("parity D", okD)
    print(f"[2] D-TOWER v2(d_n)=v2(n+1) n<=39: A={okA} B={okB} | "
          f"DOUBLING k<=20: {okC} | parity: {okD}")

    # ---------------- [3] THE M-TOWER (dual method) ----------------
    okMA = all(vtwo(m[n]) == vtwo(n + 1) + vtwo(n + 2) for n in range(40))
    okMB = True
    for n in range(40):
        v = vtwo(n + 1) + vtwo(n + 2)
        okMB &= (m[n] % (2 ** v) == 0) and ((m[n] >> v) % 2 == 1)
        # block-champion structure: m_n even, m_n+1 odd, split-core transfer
        okMB &= (m[n] % 2 == 0) and ((m[n] + 1) % 2 == 1)
        okMB &= (vtwo(m[n] * (m[n] + 1)) == vtwo(d[n] * d[n + 1]))
    check("M-tower A", okMA); check("M-tower B", okMB)
    print(f"[3] M-TOWER v2(m_n)=v2(n+1)+v2(n+2) n<=39: A={okMA} B={okMB} "
          f"(+ split-core transfer + block parity)")

    # ---------------- [4] THE WINDOW TOWER LAW band ----------------
    H = harmonic_prefix(2010)   # covers all bands below (max b = 2007)
    okW = True
    okWraw = True
    for a in range(1, 201):
        for L in range(2, 13):
            b = a + L - 1
            s = sigma_via_prefix(H, a, b)
            M = max(vtwo(n) for n in range(a, b + 1))
            # (i) Fraction method: odd numerator, vtwo(den) == M, not integer
            okW &= (s.numerator % 2 == 1)
            okW &= (vtwo(s.denominator) == M)
            okW &= (s.denominator != 1)
            # (ii) raw integer method: the exact Lean statement form
            D = iprod_range(a, b)
            Nn = inum_range(a, b)
            okWraw &= (vtwo(Nn) + M == vtwo(D))
    check("window law (i)", okW); check("window law (ii)", okWraw)
    print(f"[4] WINDOW LAW band a<=200, len<=12: Fraction={okW} raw={okWraw}")

    # ---------------- [5] THE KILL BANDS ----------------
    # (a) k=1: no window sums to exactly 1
    hits1 = [(a, L) for a in range(1, 401) for L in range(2, 11)
             if sigma_via_prefix(H, a, a + L - 1) == 1]
    check("k1 band", not hits1)
    print(f"[5a] k=1 KILL band (a<=400, len 2..10): hits={len(hits1)} "
          f"(0 required)")
    # (b) odd-d: no window sums to 1/d at odd d
    odds = list(range(1, 62, 2)) + [35, 1189]
    hits2 = []
    for dd in odds:
        tgt = Fraction(1, dd)
        for a in range(1, 2001):
            for L in range(2, 9):
                if sigma_via_prefix(H, a, a + L - 1) == tgt:
                    hits2.append((dd, a, L))
    check("odd-d band", not hits2)
    print(f"[5b] ODD-d KILL band (odd d<=61 + 35 + 1189; a<=2000, len 2..8): "
          f"hits={len(hits2)} (0 required)")
    # (c) champion uniqueness band
    bad3 = []
    for a in range(1, 101):
        for L in range(2, 17):
            vals = [vtwo(n) for n in range(a, a + L)]
            if vals.count(max(vals)) != 1:
                bad3.append((a, L))
    check("champion uniqueness", not bad3)
    print(f"[5c] CHAMPION-UNIQUENESS band (a<=100, len<=16): "
          f"violations={len(bad3)} (0 required)")

    # ---------------- [6] SPOT-CHECKS: the rungs ----------------
    rungs = [(a, d[2 ** a - 1], vtwo(d[2 ** a - 1])) for a in range(1, 6)]
    okR = all(v == a for (a, val, v) in rungs)
    okR &= (d[15] == 16 * 19594173939) and (19594173939 % 2 == 1)
    okR &= (d[7] == 8 * 29427) and (29427 % 2 == 1)
    okR &= (d[31] % (2 ** 5) == 0) and ((d[31] // 32) % 2 == 1)
    okR &= (m[7] == 8 * 71043) and (vtwo(m[7]) == 3)
    okR &= (m[14] == 16 * 8116172589) and (vtwo(m[14]) == 4)
    okR &= (vtwo(m[15]) == 4) and (m[15] == 16 * 47304520467)
    okR &= (vtwo(m[1]) == 1) and (vtwo(m[2]) == 2) and (vtwo(m[3]) == 2)
    check("rungs", okR)
    print(f"[6] RUNGS (n=2^a-1, a=1..5): "
          f"{[(a, val, v) for (a, val, v) in rungs]}")
    print(f"    d_15 = 16*19594173939 (odd part odd) | "
          f"d_31/2^5 odd | m_14 = 16*8116172589 | m_15 v2=4: {okR}")

    print(f"elapsed: {time.time() - T0:.1f}s")
    if FAIL:
        print("FAILED:", FAIL)
        raise SystemExit(1)
    print("BATTERY289TOWER_ALL_GREEN")

if __name__ == "__main__":
    main()
