#!/usr/bin/env python3
"""#708 T3 (round 2): THE g(7) LADDER STRIKE ENGINE — hunt + dual-method verify.

Extends engine708_g5.py's architecture one rung up. Target: an unconditional
g(7) >= 8 row (extending the campaign's certified ladder law g(n) >= n+1
from n = 3..6 to n = 3..7).

PREDICTED ROW (the 3-axis ALL-FORCED composite, derived from the carrier-
forcing law §4.1 of G5_COMPLETE_PROOF.md):
  A = [3, 5, 6, 9, 10, 12, 15] at t = 54 (window {55..69}, M = 15).
  demand prod(A) = 2^4 * 3^6 * 5^3.
  - 3-axis: the window's 3-multiples are exactly {57, 60, 63, 66, 69} with
    v3 = (1, 1, 2, 1, 1) => total in-window 3-supply = 6 = demand EXACTLY
    => ALL FIVE forced into every cover;
  - 5-axis: the window's 5-multiples are exactly {55, 60, 65}, all single-5
    (no 25-multiple in {55..69}) => demand 5^3 => ALL THREE forced;
  - union of forced: {55, 57, 60, 63, 65, 66, 69} (7 cells, 60 double-
    counts both axes); they supply 2^3 (60 = 2^2*3*5, 66 = 2*3*11) < 2^4
    => one further even element forced => minB >= 8; the 8-cover exists.
  => minB = 8 = n + 1: g(7) >= 8, UNCONDITIONAL.

Modes (argv):
  hunt   : the full hunt (row quad-verify + deepscan + families) -> stdout.
House law: <= ~8 min, foreground, receipts to g7_hunt_out.txt.
"""
import sys, time
from itertools import combinations
from math import prod as mprod

HERE = "/home/z/my-project/TO-PUBLISH/LAX/lane-06-ERDOS-708-product-divisibility"
sys.path.insert(0, HERE)
from engine708_g5 import minB_dp, minB_wf, window_factors, factorize

try:
    from sympy import factorint
    SYMPY = True
except ImportError:
    SYMPY = False


# ---------------------------------------------------------------- dual routes
def minB_brute(A, t, kmax=None):
    """Full enumeration by size; pure big-int products (route 2)."""
    M = max(A)
    I = list(range(t + 1, t + M + 1))
    P = mprod(A)
    if kmax is None:
        kmax = len(I)
    for s in range(0, kmax + 1):
        for comb in combinations(I, s):
            if mprod(comb) % P == 0:
                return s, list(comb)
    return kmax + 1, None


def coverFrom_mirror(P, l, k, acc):
    """The Lean coverFrom, transcribed literally (route 3, the exclusion)."""
    if not l:
        return acc % P == 0
    if k == 0:
        return coverFrom_mirror(P, l[1:], 0, acc)
    return coverFrom_mirror(P, l[1:], k - 1, acc * l[0]) or coverFrom_mirror(P, l[1:], k, acc)


def minB_sympy(A, t):
    """Independent factorization route (route 4)."""
    if not SYMPY:
        return None
    M = max(A)
    lo, hi = t + 1, t + M
    D = {}
    for a in A:
        for p, e in factorint(a).items():
            D[p] = D.get(p, 0) + e
    ps = sorted(D)
    k = len(ps)
    start = tuple(D[p] for p in ps)
    idx = {p: i for i, p in enumerate(ps)}
    cur = {start: 0}
    zero = (0,) * k
    for b in range(lo, hi + 1):
        v = [0] * k
        for p, c in factorint(b).items():
            i = idx.get(p)
            if i is not None:
                v[i] = min(c, D[ps[i]])
        v = tuple(v)
        if not any(v):
            continue
        nxt = dict(cur)
        for s, c in cur.items():
            s2 = tuple(max(0, s[i] - v[i]) for i in range(k))
            if s2 == s:
                continue
            if c + 1 < nxt.get(s2, 10 ** 9):
                nxt[s2] = c + 1
        cur = nxt
    return cur[zero] if zero in cur else (hi - lo + 2)


# ---------------------------------------------------------------- the row
A7 = [3, 5, 6, 9, 10, 12, 15]
T7 = 54


def row_case_analysis():
    """Print the forcing-law case analysis for the g(7) row (proof doc §)."""
    M = max(A7)
    lo, hi = T7 + 1, T7 + M
    print(f"  A = {A7}, prod(A) = {mprod(A7)} = 2^4 * 3^6 * 5^3, window {{{lo}..{hi}}}")
    m3 = [x for x in range(lo, hi + 1) if x % 3 == 0]
    v3 = [factorize(x).get(3, 0) for x in m3]
    print(f"  3-multiples in window: {m3} with v3 = {v3} => total 3-supply {sum(v3)} (= demand 6 => ALL forced)")
    m5 = [x for x in range(lo, hi + 1) if x % 5 == 0]
    v5 = [factorize(x).get(5, 0) for x in m5]
    print(f"  5-multiples in window: {m5} with v5 = {v5} (no 25-multiple => ALL forced)")
    forced = sorted(set(m3) | set(m5))
    print(f"  forced union: {forced} ({len(forced)} cells)")
    s2 = sum(factorize(x).get(2, 0) for x in forced)
    print(f"  forced 2-supply: 2^{s2} < 2^4 => residual 2^{4-s2} => >= 1 further even element")
    print(f"  lower bound: {len(forced)} + 1 = {len(forced)+1}")


# ---------------------------------------------------------------- hunt
def hunt():
    t_all = time.time()
    print("=== #708 g7 hunt: THE g(7) >= 8 STRIKE (row quad-verify) ===")
    row_case_analysis()
    M = max(A7)
    win = list(range(T7 + 1, T7 + M + 1))
    P = mprod(A7)
    t0 = time.time()
    s_dp, B_dp = minB_dp(A7, T7)
    s_br, B_br = minB_brute(A7, T7, kmax=8)
    nocov = not coverFrom_mirror(P, win, 7, 1)
    s_sy = minB_sympy(A7, T7)
    ok = (s_dp == 8 and s_br == 8 and nocov and (not SYMPY or s_sy == 8))
    print(f"  DP={s_dp} (witness {B_dp}); brute={s_br} (witness {B_br}); "
          f"coverFrom(<=7)=false: {nocov}; sympy={s_sy} [{time.time()-t0:.1f}s]")
    print(f"  prod(witness) = {mprod(B_br)}; prod(A) | prod(B): {mprod(B_br) % P == 0}")
    print(f"  THE ROW: minB {A7} {T7} = 8 => g(7) >= 8 UNCONDITIONAL "
          f"[{'KILL GREEN' if ok else 'RED'}]")

    # (ii) deepscan the row family over t = 1..600 (the hard-window structure)
    print(f"\n=== g7 deepscan A={A7} over t=1..600 ===")
    t0 = time.time()
    worst, wt, hard = 0, None, []
    dist = {}
    for t in range(1, 601):
        s = minB_wf(A7, window_factors(M, t))
        dist[s] = dist.get(s, 0) + 1
        if s > worst:
            worst, wt = s, t
        if s >= 8:
            hard.append((t, s))
    print(f"  worst = {worst} at t={wt}; distribution {dict(sorted(dist.items()))}")
    print(f"  >=8 windows: {hard[:60]} (total {len(hard)}) [{time.time()-t0:.1f}s]")
    sb, Bb = minB_brute(A7, wt, kmax=worst)
    print(f"  brute dual at worst t={wt}: minB={sb} [{'OK' if sb == worst else 'MISMATCH'}]")

    # (iii) family hunts: is there any 7-set forcing 9 anywhere nearby?
    print("\n=== g7 families (hunt minB >= 9; none expected) ===")
    found9 = []
    fams = []
    # F1: the g6 row + one element (the natural 7-set composites)
    base6 = [5, 6, 9, 10, 12, 15]
    for x in range(2, 17):
        if x not in base6:
            fams.append(sorted(base6 + [x]))
    # F2: 3-axis + 5-axis composites max 15..16
    for x in range(2, 17):
        if x not in A7:
            fams.append(sorted(A7[:-1] + [x]))
    # F3: 5-axis families max 20 (the kill structure + 3 more)
    kill4 = [5, 10, 15, 20]
    for extra in combinations([x for x in range(2, 17) if x not in kill4], 3):
        fams.append(sorted(kill4 + list(extra)))
    tmax = 150
    t0 = time.time()
    wfam = 0
    for A in fams:
        Mf = max(A)
        worst, wt = 0, None
        for t in range(1, tmax + 1):
            s = minB_wf(A, window_factors(Mf, t))
            if s > worst:
                worst, wt = s, t
        if worst > wfam:
            wfam = worst
        if worst >= 9:
            found9.append((A, wt, worst))
            print(f"  !!! FORCING-9: A={A} t={wt}: worst = {worst}")
    print(f"  {len(fams)} 7-set families x t=1..{tmax}: worst observed = {wfam}; "
          f"forcing-9 rows: {len(found9)} [{time.time()-t0:.1f}s]")
    # (iv) spot dual-method cross inside the families
    mism = 0
    tests = 0
    for A in fams[:60]:
        for t in (54, 80, 120):
            s1, _ = minB_dp(A, t)
            s2, _ = minB_brute(A, t, kmax=9)
            tests += 1
            if s1 != s2:
                mism += 1
                print(f"  DUAL MISMATCH A={A} t={t}: dp={s1} brute={s2}")
    print(f"  family dual-method cross: {tests} pairs, {mism} mismatches "
          f"[{'OK' if mism == 0 else 'FAIL'}]")
    green = ok and mism == 0 and not found9
    print(f"\nG7 HUNT VERDICT: {'GREEN' if green else 'RED'} "
          f"(row ok={ok}, dual mism={mism}, forcing-9 rows={len(found9)})")
    print(f"total {time.time()-t_all:.1f}s")
    return green


if __name__ == "__main__":
    ok = hunt()
    sys.exit(0 if ok else 1)
