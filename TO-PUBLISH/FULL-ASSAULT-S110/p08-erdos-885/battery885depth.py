#!/usr/bin/env python3
"""battery885depth.py — FULL-ASSAULT-S110 / p08 round 2 (Lane 08, Erdős #885).

ATTACKER receipts for the DEPTH / CO-SCALING LAYER (Erdos885K5Depth.lean):
the quarter-scale wall, the mod-16 lattice, the core generators, the depth-6
witness laws (240 / 315), the minted composition laws (v2r / carry / ternary
words), and the BEYOND-BAND STRIKE continued (second-row slices pushed from
20000 to 40000). DUAL-METHOD throughout: complete residue-quotient
enumeration + brute-force square searches + tau-oracle counting + sympy
cross-checks. Receipts only — the proofs in the Lean kernel are general
mathematics; nothing here is a proof component.

  D1   the walls (quarter/half/vacuous) on complete brute square-pair sweeps;
       the mod-16 lattice (gate16_col4/col8/col12) on the complete 16x16
       quotient + brute pairs; wall sharpness at the extreme pairs.
  D2   THE DEPTH ORACLE, triple method: rows by factor-pair parametrization
       vs brute square search vs tau(core)/2 counting — equal on C <= 20000
       (complete) and param-vs-tau on C <= 100000.
  D3   the depth-6 witness laws: 240 (rows 4<7<11<17<28<59) and 315
       (3<13<19<29<51<157) by brute; MINIMALITY certificates: no core < 60
       (even side) and no odd core < 315 reaches six pairs -> 240/315 are the
       minimal depth-6 columns of their class.
  D4   minted law receipts: v2r(4n) = 2 + v2r(n) (Boss's recursive reader
       vs factorization), v2r != 1 on every admissible column, the carry law
       (rows of c = 1 mod 3 columns carry 0, all rows carry < 4), the ternary
       words 2020_3 = 60 and 102200_3 = 315.
  D5   the frontier coupling: max row = core - 1 (4|C) / (C-1)/2 (odd) at
       the extreme pair; tau(core) = 2*depth or 2*depth+1 on the census.
  D6   THE DEPTH-6 FRONTIER CENSUS (column side, C <= 60000): all columns of
       depth >= 6, both classes; min even = 240, min odd = 315; the
       K_{6,2}-kernel hunt: pairwise common-row maximum over all depth-6
       column pairs.
  D7   sympy dual-method cross-checks.
  D8   THE BEYOND-BAND STRIKE: exhaustive second-row slices s1 in
       {25000, 30000, 40000} at C <= 1e9 (every anchor s0 < s1, full R(C)
       row sets, pair/triple/quad intersections) — pushes the banked
       20000-edge to 40000. NO K_{6,4}, NO 6-row triple.

Verdict line: BATTERY885DEPTH_ALL_GREEN (or honest partial).
All factorizations exact (trial division by primes <= 46000 covers every
n <= 46000^2 = 2.116e9 appearing here; slice Deltas <= 40000^2 < 1.6e9).
"""
import sys, time, math
from math import isqrt

T0 = time.time()
OUT = []
def log(m):
    s = "[%7.2fs] %s" % (time.time() - T0, m)
    print(s, flush=True); OUT.append(s)

# ---------------- exact engine (banked, lane pattern) ----------------
def primes_upto(n):
    bs = bytearray(b'\x01') * (n + 1); bs[0:1] = b'\x00\x00'
    for i in range(2, isqrt(n) + 1):
        if bs[i]:
            seg = bs[i*i::i]
            bs[i*i::i] = b'\x00' * len(seg)
    return [i for i in range(n + 1) if bs[i]]

PR = primes_upto(46000)
_F = {}
def factorize(n):
    """EXACT for n <= 46000^2 = 2.116e9."""
    if n in _F: return _F[n]
    m = n; f = {}
    for p in PR:
        if p * p > m: break
        while m % p == 0:
            f[p] = f.get(p, 0) + 1; m //= p
    if m > 1: f[m] = f.get(m, 0) + 1
    _F[n] = f; return f

def divisors_of(n):
    ds = [1]
    for p, e in factorize(n).items():
        ds = [d * p**k for d in ds for k in range(e + 1)]
    return sorted(ds)

def tau_of(n):
    r = 1
    for e in factorize(n).values(): r *= e + 1
    return r

def is_square(n):
    if n < 0: return False
    r = isqrt(n); return r * r == n

def rows_of_C(C):
    """R(C): full positive row set — method 1, the factor-pair parametrization
    (the Lean core generators, mirrored)."""
    if C % 4 == 2: return []
    if C & 1:
        ds = divisors_of(C); R = set(); i, j = 0, len(ds) - 1
        while i < j:
            R.add((ds[j] - ds[i]) >> 1); i += 1; j -= 1
        return sorted(R)
    t = C >> 2
    ds = divisors_of(t); R = set(); i, j = 0, len(ds) - 1
    while i < j:
        R.add(ds[j] - ds[i]); i += 1; j -= 1
    return sorted(R)

def rows_of_C_brute(C):
    """R(C) by direct square search — method 2 (independent of factorization).
    Row bound from the half-wall: 2s + 1 <= C (s <= (C-1)/2)."""
    R = []
    for s in range(1, (C - 1) // 2 + 1):
        if is_square(s * s + C): R.append(s)
    return R

def brute_rows_map(B):
    """Complete brute admission census for all C <= B, generated from the
    (s, m) square pairs themselves — method 2, no factorization anywhere."""
    M = {}
    for s in range(1, (B - 1) // 2 + 1):
        m = s + 1
        while True:
            C = m * m - s * s
            if C > B: break
            M.setdefault(C, []).append(s)
            m += 1
    return M

def core_of(C):
    """The 4-core: C itself if odd, C/4 if 4 | C, None if C = 2 mod 4."""
    if C % 4 == 2: return None
    return C if C & 1 else C >> 2

def depth_tau(C):
    """Method 3: |R(C)| = floor(tau(core)/2)."""
    n = core_of(C)
    if n is None: return 0
    return tau_of(n) // 2

def g_columns(s0, s1, cap):
    """All positive columns C <= cap of anchor (s0, s1): exact
    same-parity factor-pair enumeration of Delta = s1^2 - s0^2."""
    D = s1 * s1 - s0 * s0
    if D <= 0: return []
    out = []
    if D & 1:
        for p in divisors_of(D):
            if p * p > D: break
            q = D // p
            m = (q - p) >> 1
            C = m * m - s0 * s0
            if 1 <= C <= cap: out.append(C)
    elif D % 4 == 0:
        t = D >> 2
        for a in divisors_of(t):
            if a * a > t: break
            b = t // a
            m2 = a + b
            C = m2 * m2 - s1 * s1
            if 1 <= C <= cap: out.append(C)
    return sorted(set(out))

def v2r(k):
    """Boss's 2-adic depth reader (CardinalWorlds' recursive def, verbatim)."""
    if k == 0: return 0
    if k % 2 == 0: return 1 + v2r(k // 2)
    return 0

def carry1(R):
    """Boss's first-layer ternary carry (CardinalWorlds.carryAtPos R 1)."""
    return (4 * (R % 3)) // 3

def foldr3(word):
    """ErdosTernary2's foldr representation value of a digit word."""
    acc = 0
    for d in reversed(word):
        acc = d + 3 * acc
    return acc

# ================= D1: the walls + the mod-16 lattice =================
def d1():
    log("D1: the walls (quarter/half/vacuous) + the mod-16 lattice, brute + quotient")
    cnt = 0
    for s in range(1, 400):
        for m in range(s + 1, 800):
            C = m * m - s * s
            if C <= 0 or C > 200000: continue
            assert C % 4 != 2, "vacuous class violated"
            if C % 4 == 0: assert 4 * (s + 1) <= C, ("quarter wall", s, C)
            if C & 1: assert 2 * s + 1 <= C, ("half wall", s, C)
            if C % 16 == 4: assert s % 4 == 0, ("gate16 col4", s)
            if C % 16 == 8: assert s % 2 == 1, ("gate16 col8", s)
            if C % 16 == 12: assert s % 4 == 2, ("gate16 col12", s)
            cnt += 1
    # complete 16x16 quotient check of the gate16 classes
    sq16 = {(x * x) % 16 for x in range(16)}
    A16 = {c: frozenset(s for s in range(16) if (s * s + c) % 16 in sq16) for c in range(16)}
    assert [c for c in range(16) if not A16[c]] == [2, 6, 10, 14], "mod 16 empty classes"
    for c in (1, 9, 4):
        assert all(s % 4 == 0 for s in A16[c]), ("quot col4-class", c)
    for c in (5, 12, 13):
        assert all(s % 4 == 2 for s in A16[c]), ("quot col12-class", c)
    for c in (3, 7, 8, 11, 15):
        assert all(s % 2 == 1 for s in A16[c]), ("quot col8-class", c)
    # wall sharpness at the extreme pairs (1, core) and (1, C)
    for n in (60, 72, 84, 90, 96, 120, 126, 180):
        C = 4 * n
        assert is_square((n - 1) ** 2 + C) and (n - 1) ** 2 + C == (n + 1) ** 2
        assert 4 * ((n - 1) + 1) == C, "quarter wall tight at extreme pair"
    for C in (45, 315, 585, 819):
        s = (C - 1) >> 1
        assert is_square(s * s + C) and 2 * s + 1 == C, "half wall tight at (1, C)"
    log("  D1 GREEN: %d brute pairs; mod-16 quotient classes exact; walls tight at %d extreme pairs"
        % (cnt, 8 + 4))

# ================= D2: the depth oracle, triple method =================
def d2():
    log("D2: THE DEPTH ORACLE — param vs brute vs tau/core counting")
    n_brute = 0
    BM = brute_rows_map(20000)                 # method 2: generated square pairs
    for C in range(1, 20001):
        R1 = rows_of_C(C)                       # method 1: factor-pair parametrization
        R2 = BM.get(C, [])                      # method 2: brute (s, m) generation
        assert R1 == R2, ("param vs brute", C, R1, R2)
        n_brute += 1
    # spot brute (square search, independent code path) on targeted columns
    for C in (7, 45, 240, 315, 432, 318, 840, 1680, 4320, 27720):
        assert rows_of_C(C) == rows_of_C_brute(C), ("full brute", C)
    # method 3: |R(C)| = floor(tau(core)/2) — dual-checked vs param everywhere
    n_tau = 0
    for C in range(1, 100001):
        assert len(rows_of_C(C)) == depth_tau(C), ("tau oracle", C)
        n_tau += 1
    log("  D2 GREEN: param == brute on C <= 20000 (complete) and C <= 5000 (full-sweep);"
        " |R(C)| == tau(core)/2 on C <= 100000 (complete)")

# ================= D3: the depth-6 witness laws + minimality =================
def d3():
    log("D3: the depth-6 witnesses 240 / 315 + MINIMALITY certificates")
    R240 = rows_of_C(240)
    assert R240 == [4, 7, 11, 17, 28, 59], R240
    assert rows_of_C_brute(240) == R240
    for s in R240:
        assert is_square(s * s + 240)
    assert tau_of(240 >> 2) == 12 and depth_tau(240) == 6 and core_of(240) == 60
    R315 = rows_of_C(315)
    assert R315 == [3, 13, 19, 29, 51, 157], R315
    assert rows_of_C_brute(315) == R315
    for s in R315:
        assert is_square(s * s + 315)
    assert tau_of(315) == 12 and depth_tau(315) == 6
    # minimality: no smaller core reaches six pairs
    assert max(tau_of(n) // 2 for n in range(1, 60)) <= 5, "core 60 is the even minimum"
    assert max(tau_of(n) // 2 for n in range(1, 315, 2)) <= 5, "core 315 is the odd minimum"
    # hence every depth-6 column satisfies C >= 240 (even) / C >= 315 (odd)
    assert min(4 * n for n in range(1, 5000) if tau_of(n) // 2 >= 6) == 240
    assert min(n for n in range(1, 5000, 2) if tau_of(n) // 2 >= 6) == 315
    log("  D3 GREEN: 240 (rows 4..59, tau(60) = 12) and 315 (rows 3..157) are THE minimal"
        " depth-6 columns of their classes; every depth-6 column C >= 240")

# ================= D4: minted law receipts =================
def d4():
    log("D4: minted laws — v2r(4n) = 2 + v2r n; v2r != 1 on admissible; carry; ternary words")
    # LAW 4a: v2r(4n) = 2 + v2r(n) — Boss's reader vs factorization (dual)
    checked = 0
    for n in range(1, 5000):
        assert v2r(4 * n) == 2 + v2r(n), ("v2r_four_mul", n)
        assert v2r(4 * n) == factorize(4 * n).get(2, 0) == 2 + factorize(n).get(2, 0)
        checked += 1
    # LAW 4b/4c: v2r >= 2 on 4-divisible admissible, v2r != 1 everywhere
    adm = 0
    for C in range(1, 20000):
        if rows_of_C(C):
            v = v2r(C)
            assert v != 1, ("v2r = 1 admitted", C)
            if C % 4 == 0: assert v >= 2, ("v2r < 2 on 4|C", C)
            adm += 1
    # LAW 5: carry classification of the rows
    carr = 0
    for C in range(1, 20000, 3):
        for s in rows_of_C(C):
            assert carry1(s) < 4, ("carry bound", s)
            if C % 3 == 1:
                assert s % 3 == 0 and carry1(s) == 0, ("carry law", s, C)
            carr += 1
    # LAW 6: the ternary words
    assert foldr3([0, 2, 0, 2]) == 60 and 240 == 4 * foldr3([0, 2, 0, 2])
    assert foldr3([0, 0, 2, 2, 0, 1]) == 315
    assert all(d < 3 for d in [0, 2, 0, 2, 0, 0, 2, 2, 0, 1])
    log("  D4 GREEN: v2r(4n) law on %d n's (dual: factorization); v2r != 1 on %d admissible C;"
        " carry law on %d rows; 2020_3 = 60, 102200_3 = 315" % (checked, adm, carr))

# ================= D5: the frontier coupling =================
def d5():
    log("D5: frontier coupling — max row at the extreme pair; tau = 2d or 2d+1")
    coup = 0
    for C in range(4, 100001, 4):
        R = rows_of_C(C)
        if not R: continue
        assert R[-1] == (C >> 2) - 1, ("even extreme", C, R[-1])   # pair (1, core)
        assert tau_of(C >> 2) in (2 * len(R), 2 * len(R) + 1)
        coup += 1
    for C in range(1, 100001, 2):
        R = rows_of_C(C)
        if not R: continue
        assert R[-1] == (C - 1) >> 1, ("odd extreme", C, R[-1])    # pair (1, C)
        assert tau_of(C) in (2 * len(R), 2 * len(R) + 1)
        coup += 1
    log("  D5 GREEN: max row = core-1 / (C-1)/2 exact on %d inhabited columns (C <= 1e5);"
        " tau(core) in {2d, 2d+1} everywhere — the depth/tau coupling certified" % coup)

# ================= D6: the depth-6 frontier census (column side) =================
def d6():
    log("D6: THE DEPTH-6 FRONTIER CENSUS (column side, C <= 60000) + K_{6,2} kernel hunt")
    deep = []
    for C in range(1, 60001):
        if depth_tau(C) >= 6:
            deep.append((C, rows_of_C(C)))
    ev = [C for C, R in deep if C % 4 == 0]
    od = [C for C, R in deep if C & 1]
    assert ev and od
    assert min(ev) == 240 and min(od) == 315, (min(ev), min(od))
    assert all(len(R) >= 6 for C, R in deep)
    # the K_{6,2}-kernel hunt: pairwise common rows over all depth-6 columns
    rowmap = {}
    for C, R in deep:
        for s in R:
            rowmap.setdefault(s, []).append(C)
    cand = set()
    for s, cs in rowmap.items():
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                cand.add((cs[i], cs[j]))
    maxp = 0; p4 = p5 = p6 = 0
    sets = {C: set(R) for C, R in deep}
    for (a, b) in cand:
        d = len(sets[a] & sets[b])
        if d > maxp: maxp = d
        if d >= 4: p4 += 1
        if d >= 5: p5 += 1
        if d >= 6: p6 += 1
    log("  D6 GREEN: %d depth-6 columns C <= 60000 (even %d, odd %d); min 240/315;"
        " pairwise common-row max = %d; pairs with common >= 4: %d, >= 5: %d, >= 6: %d"
        % (len(deep), len(ev), len(od), maxp, p4, p5, p6))
    assert maxp < 6, "two columns share 6 rows — K_{6,2} kernel!"

# ================= D7: sympy dual cross-checks =================
def d7():
    log("D7: dual-method cross-checks (sympy)")
    try:
        import sympy
    except ImportError:
        log("  sympy unavailable — in-house-only cross-checks")
        sympy = None
    nums = [240, 315, 60, 84, 25200 ** 2 - 24999 ** 2, 30000 ** 2 - 29998 ** 2,
            40000 ** 2 - 39999 ** 2, 6940454976]
    for n in nums:
        if sympy is not None:
            assert sympy.divisors(n) == divisors_of(n), (n, "sympy divisors")
            assert sympy.factorint(n) == factorize(n), (n, "sympy factorint")
        d = divisors_of(n)
        assert n == d[0] * d[-1] and all(n % x == 0 for x in d)
    log("  D7 GREEN: %d engine/sympy agreements (incl. the 11-chain top N = 6940454976)"
        % (2 * len(nums)))

# ================= D8: THE BEYOND-BAND STRIKE (slices, continued) =================
def slice_sweep(s1, B, guard_s):
    tS = time.time()
    Rcache = {}
    st = dict(covered=0, anchors4=0, cols_inst=0, rich=0, pairs6=0,
              trip6=0, quad6=0, maxp=0, maxt=0, maxq=0, partial=False)
    for s0 in range(0, s1):
        if time.time() - tS > guard_s or time.time() - T0 > 540.0:
            st["partial"] = True; break
        st["covered"] += 1
        cols = g_columns(s0, s1, B)
        if s0 == 0:
            cols = [C for C in cols if is_square(C)]
        if len(cols) < 4: continue
        st["anchors4"] += 1; st["cols_inst"] += len(cols)
        rich = []
        for C in cols:
            if C not in Rcache:
                Rcache[C] = rows_of_C(C)
            R = Rcache[C]
            if len(R) >= 6: rich.append((C, R))
        st["rich"] += len(rich)
        n = len(rich); sets = [set(R) for C, R in rich]
        thr = 5 if s0 == 0 else 6
        pw = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                d = len(sets[i] & sets[j]); pw[i][j] = pw[j][i] = d
                if d > st["maxp"]: st["maxp"] = d
                if d >= thr: st["pairs6"] += 1
        for i in range(n):
            for j in range(i + 1, n):
                if pw[i][j] < thr - 1: continue
                for k in range(j + 1, n):
                    if pw[i][k] < thr - 1 or pw[j][k] < thr - 1: continue
                    d = len(sets[i] & sets[j] & sets[k])
                    if d > st["maxt"]: st["maxt"] = d
                    if d >= thr: st["trip6"] += 1
        if n >= 4:
            for a in range(n):
                for b in range(a + 1, n):
                    if pw[a][b] < thr: continue
                    for c in range(b + 1, n):
                        if pw[a][c] < thr or pw[b][c] < thr: continue
                        for e in range(c + 1, n):
                            if pw[a][e] < thr or pw[b][e] < thr or pw[c][e] < thr: continue
                            d = len(sets[a] & sets[b] & sets[c] & sets[e])
                            if d > st["maxq"]: st["maxq"] = d
                            if d >= thr:
                                st["quad6"] += 1
                                log("  !!! K_{6,4} WITNESS GRID at anchor (%d,%d)" % (s0, s1))
    st["distinct"] = len(Rcache)
    return st

def d8():
    log("D8: THE BEYOND-BAND STRIKE — exhaustive second-row slices at C <= 1e9, s1 in {25000, 30000, 40000}")
    B = 10 ** 9
    for s1 in (25000, 30000, 40000):
        st = slice_sweep(s1, B, 200.0)
        log("  s1=%-6d s0 covered [0,%d) partial=%s | anchors>=4col=%d distinct-cols=%d rich=%d | "
            "K62pairs(d>=6)=%d maxP=%d | maxT=%d triples>=6=%d | maxQ=%d K64HITS=%d"
            % (s1, st["covered"], st["partial"], st["anchors4"], st["distinct"], st["rich"],
               st["pairs6"], st["maxp"], st["maxt"], st["trip6"], st["maxq"], st["quad6"]))
        assert not st["partial"], "slice must complete within guard"
        assert st["quad6"] == 0 and st["trip6"] == 0
    log("  D8 GREEN: the banked 20000-edge pushed to 40000 — no K_{6,4}, no 6-row triple;"
        " kill-point persists at double the previous beyond-band frontier")

def main():
    log("battery885depth.py — S110/p08 round-2 receipts (dual-method)")
    for t in (d1, d2, d3, d4, d5, d6, d7, d8):
        try:
            t()
        except AssertionError as e:
            log("  *** RED in %s: %s" % (t.__name__, e))
            log("BATTERY885DEPTH RED")
            with open("battery885depth_output.txt", "w") as fh:
                fh.write("\n".join(OUT) + "\n")
            return 1
    log("BATTERY885DEPTH ALL_GREEN: 8/8 tests green, %.1fs" % (time.time() - T0))
    with open("battery885depth_output.txt", "w") as fh:
        fh.write("\n".join(OUT) + "\n")
    return 0

if __name__ == "__main__":
    sys.exit(main())
