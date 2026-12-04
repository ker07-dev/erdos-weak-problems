#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BATTERY 1056-U — THE COLLISION-FLOOR / INFINITE-FAMILY BATTERY (R13-C).

Dual-method certification of the proved theorems of
COMPLETE_PROOF_UNBOUNDED.md (this lane):

  T1  COLLISION-FLOOR LAW      : M(p) >= 2 for every prime p >= 5 (the Wilson
                                 pair 1! = (p-2)! = 1); boundary M = 1 at
                                 p in {2,3}; conditional 3-floor (midpoint).
  T2  DUAL METHOD              : direct chain M(p) vs (a) the banked C census
                                 (census1056.txt, primes <= 200000), (b) the
                                 banked witness records (k = 2..13 lane table),
                                 (c) the U-family structural hit sets.
  T3  CLASS-CENSUS LAWS        : force-pair identity (all j), L1 (odd
                                 inversion law), L2 (even negation law,
                                 interior), mult(-1)/mult(1) identities,
                                 midpoint (Gauss) law, parity laws, sum law.
  T4  PIGEONHOLE IDENTITY+CAP  : M >= ceil((p-1)/C(p)); C(p)/(p-1) measured.
  T5  INFINITE-FAMILY LAWS     : even-n family (n!-1: M >= 3), odd-n family
                                 (n!-1, n+2 composite: M >= 4, four
                                 structural hits), the -1 dual family (n!+1),
                                 the 2n+1 midpoint degenerates.
  T6  SHARPNESS                : M = 2 exactly at {5,7,13,19,37}; these are
                                 the only M=2 primes of the banked census.
  T7  VERDICT.

Convention (the structure-law range, full lane agreement): j in [1, p-1],
v_j = j! mod p, M(p) = max over v in F_p^* of |{j : v_j = v}|.
Runtime target < 120 s. Output banked to battery1056u_output.txt.
"""
import sys, time, math
from array import array
from collections import Counter

sys.setrecursionlimit(10000)

OUT = open("battery1056u_output.txt", "w", buffering=1)


def say(*a):
    line = " ".join(str(x) for x in a)
    print(line)
    OUT.write(line + "\n")


RED = GREEN = 0


def check(name, cond, detail=""):
    global RED, GREEN
    if cond:
        GREEN += 1
    else:
        RED += 1
        say(f"  [RED] {name} {detail}")
    return cond


def is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def factorize(n):
    """sympy factorint + independent verification (primality + product)."""
    from sympy import factorint
    f = dict(factorint(n))
    prod = 1
    for q, e in f.items():
        assert is_prime(q), f"sympy returned non-prime factor {q}"
        prod *= q ** e
    assert prod == n, "sympy factorization product mismatch"
    return f


def chain_data(p):
    """Full chain v_j = j! mod p, j in [1, p-1]: (V, cnt, M, argmax)."""
    V = array("q", bytes(8 * p))
    v = 1
    for j in range(1, p):
        v = v * j % p
        V[j] = v
    cnt = Counter(V[j] for j in range(1, p))
    M = max(cnt.values())
    amax = min(k for k, c in cnt.items() if c == M)
    return V, cnt, M, amax


# ------------------------------------------------------------------- primes --
WITNESS_M = {11: 3, 17: 4, 23: 5, 71: 7, 109: 6, 599: 9, 673: 8, 3011: 10,
             27901: 11, 52163: 12, 109379: 12, 111641: 12, 778699: 13,
             2374649: 14, 3408707: 14, 3951503: 14}
# U-family primes: p -> (n, kind): kind 3 = even-n family (hits 1,n,p-2 of
# value 1), 4 = odd-n family (hits 1,n,p-1-n,p-2 of value 1),
# 'm1' = the -1 dual family (hits n,p-1-n,p-1 of value -1).
U_PRIMES = {719: (6, 3), 3041: (16, 3), 59: (18, 3), 124769: (20, 3),
            29: (10, 3), 23: (4, 3), 5039: (7, 4), 1733: (13, 4),
            653: (19, 4), 149: (25, 4), 269: (9, "m1"), 83: (13, "m1"),
            71: (9, "m1")}

PRIMES = [2, 3, 5, 7, 13, 19, 37, 41, 43, 61, 73, 89, 97, 101, 199, 401,
          1009, 2003, 10007, 65537, 11, 17, 23, 71, 109, 599, 673, 3011,
          27901, 52163, 109379, 111641, 778699, 2374649, 3408707, 3951503,
          719, 3041, 59, 124769, 29, 5039, 1733, 653, 149, 269, 83]

say("=" * 78)
say("BATTERY 1056-U (R13-C) — collision floor + infinite family, dual method")
say("=" * 78)

t0 = time.time()

CENSUS = {}
with open("census1056.txt") as fh:
    for line in fh:
        parts = line.split()
        if len(parts) == 3 and parts[2] != "CHAIN":
            CENSUS[int(parts[0])] = (int(parts[1]), int(parts[2]))

say("\n[T1+T2+T3+T4] per-prime certification (direct chain vs proved laws)")
say("-" * 78)
say(f"{'p':>9} {'M':>3} {'argmax':>8} {'C(p)':>8} {'C/(p-1)':>8} "
    f"{'m(1)':>4} {'m(-1)':>5} {'v_m':>6}")

summary = {}
for p in PRIMES:
    assert is_prime(p)
    V, cnt, M, amax = chain_data(p)
    m = (p - 1) // 2
    vm = V[m]
    mult1, multm1 = cnt.get(1, 0), cnt.get(p - 1, 0)
    C = len(cnt)
    Ap = Counter(V[j] for j in range(1, p, 2))      # odd-index hits
    Am = Counter(V[j] for j in range(2, p, 2))      # even-index hits
    summary[p] = (M, amax, C, mult1, multm1, vm)

    # T1 floor law ------------------------------------------------------------
    if p >= 5:
        check(f"T1 floor M>=2 @{p}", M >= 2)
        check(f"T1 Wilson pair @{p}", V[1] == 1 and V[p - 2] == 1)
    else:
        check(f"T1 boundary M=1 @{p}", M == 1)
    if p % 4 == 3 and vm == 1 and p >= 5:
        check(f"T1 conditional 3-floor @{p}", M >= 3)

    # T2 dual method ----------------------------------------------------------
    if p in CENSUS:
        Mc, Ac = CENSUS[p]
        ok = M == Mc and cnt.get(Ac, 0) == M
        check(f"T2 census agreement @{p}", ok, f"direct=({M},{amax}) C=({Mc},{Ac})")
    if p in WITNESS_M:
        check(f"T2 banked witness M @{p}", M == WITNESS_M[p],
              f"direct={M} banked={WITNESS_M[p]}")
    if p in U_PRIMES:
        n, kind = U_PRIMES[p]
        hits1 = {j for j in range(1, p) if V[j] == 1}
        if kind == 3:
            check(f"T2 U-even 3-hits @{p} n={n}", {1, n, p - 2} <= hits1)
        elif kind == 4:
            check(f"T2 U-odd 4-hits @{p} n={n}",
                  {1, n, p - 1 - n, p - 2} <= hits1 and M >= 4)
        else:
            hm1 = {j for j in range(1, p) if V[j] == p - 1}
            check(f"T2 U-dual -1 3-hits @{p} n={n}",
                  {n, p - 1 - n, p - 1} <= hm1)

    # T3 class-census laws (stated for p >= 5; p in {2,3} degenerate) ------
    if p >= 5:
        ok = True
        for j in range(p):
            if j == 0 or j == p - 1:      # v_0 = 1, v_{p-1} = -1 (Wilson)
                lhs = V[p - 1] % p
            else:
                lhs = V[j] * V[p - 1 - j] % p
            rhs = 1 if (j + 1) % 2 == 0 else p - 1
            if lhs != rhs:
                ok = False
                break
        check(f"T3 force-pair identity (all j) @{p}", ok)
        inv = array("q", bytes(8 * p))
        inv[1] = 1
        for x in range(2, p):
            inv[x] = (-(p // x) * inv[p % x]) % p
        check(f"T3 L1 odd-inversion @{p}",
              all(Ap[x] == Ap[inv[x]] for x in range(1, p)))
        ok = True
        for x in range(1, p):            # interior [2, p-2] both sides
            a = Am[x] - (1 if x == p - 1 else 0)
            nx = (p - inv[x]) % p
            b = Am[nx] - (1 if nx == p - 1 else 0)
            if a != b:
                ok = False
                break
        check(f"T3 L2 even-negation(interior) @{p}", ok)
        check(f"T3 mult(-1) identity @{p}",
              multm1 == Ap[p - 1] + Am[1] + 1,
              f"{multm1} vs {Ap[p-1]+Am[1]+1}")
        check(f"T3 mult(1) identity @{p}", mult1 == Ap[1] + Am[1])
        check(f"T3 midpoint Gauss @{p}",
              vm * vm % p == (1 if ((p + 1) // 2) % 2 == 0 else p - 1))
        e1 = 1 if (p % 4 == 3 and vm == 1) else 0
        em1 = 1 if (p % 4 == 3 and vm == p - 1) else 0
        check(f"T3 parity |A+(1)| @{p}", Ap[1] % 2 == e1)
        check(f"T3 parity |A+(-1)| @{p}", Ap[p - 1] % 2 == em1)
        if p % 4 == 1:
            check(f"T3 parity |A-(v_m)|/|A-(-v_m)| @{p}",
                  Am[vm] % 2 == 1 and Am[(p - vm) % p] % 2 == 0)
        check(f"T3 sum law @{p}",
              mult1 + multm1 >= (4 if p % 4 == 3 else 3))

    # T4 pigeonhole -----------------------------------------------------------
    check(f"T4 pigeonhole M >= ceil((p-1)/C) @{p}", M >= math.ceil((p - 1) / C))

    say(f"{p:>9} {M:>3} {amax:>8} {C:>8} {C/(p-1):>8.3f} {mult1:>4} "
        f"{multm1:>5} {vm:>6}")
    del V, cnt, Ap, Am

say(f"\nper-prime block: {time.time()-t0:.1f}s, GREEN={GREEN} RED={RED}")

# ------------------------------------------------------- T5 infinite family --
say("\n[T5] THE INFINITE-FAMILY LAWS (construction algebra + chains)")
say("-" * 78)
say("(i) EVEN-n family: n!-1 — every prime factor p >= n+3, M(p) >= 3")
for n in range(4, 22, 2):
    N = math.factorial(n) - 1
    facts = sorted(factorize(N))
    ok = all(q >= n + 3 for q in facts) and all(N % q == 0 for q in facts)
    check(f"T5 even n={n}: all factors >= n+3", ok, f"factors={facts}")
    say(f"    n={n:>2}  factors={facts}")

say("(ii) ODD-n family (n+2 composite): factors >= n+3; p != 2n+1 => 4 hits")
for n in (7, 13, 19, 25):
    N = math.factorial(n) - 1
    facts = sorted(factorize(N))
    check(f"T5 odd n={n}: all factors >= n+3",
          all(q >= n + 3 for q in facts), f"factors={facts}")
    good = [q for q in facts if q != 2 * n + 1 and q <= 1500000]
    say(f"    n={n:>2}  factors={facts} chain-verified={good}")
    for q in good:
        V, cnt, M, amax = chain_data(q)
        hits1 = {j for j in range(1, q) if V[j] == 1}
        four = {1, n, q - 1 - n, q - 2} <= hits1
        check(f"T5 odd n={n}, p={q}: four structural 1-hits, M >= 4",
              four and M >= 4, f"M={M}")
        say(f"      p={q}: M={M}, 1-hits={sorted(hits1)[:10]}")

say("(iii) -1 dual family: odd n, p | n!+1 — factors >= n+3; p != 2n+1 "
    "=> 3 hits of -1")
for n in (7, 9, 13):
    N = math.factorial(n) + 1
    facts = sorted(factorize(N))
    check(f"T5 dual n={n}: all factors >= n+3",
          all(q >= n + 3 for q in facts), f"factors={facts}")
    say(f"    n={n:>2}  (n!+1) factors={facts}")
    for q in facts:
        if q >= n + 3 and q != 2 * n + 1 and q <= 1500000:
            V, cnt, M, amax = chain_data(q)
            hm1 = {j for j in range(1, q) if V[j] == q - 1}
            check(f"T5 dual n={n}, p={q}: three structural -1 hits",
                  {n, q - 1 - n, q - 1} <= hm1)
            say(f"      p={q}: M={M}, -1-hits={sorted(hm1)[:10]}")

say("(iv) the 2n+1 midpoint degenerates (M = 2 primes explained)")
for n, pdeg in ((5, 11), (9, 19)):
    N = math.factorial(n) + 1
    check(f"T5 degenerate n={n}: 2n+1 = {pdeg} prime, divides n!+1",
          is_prime(pdeg) and pdeg == 2 * n + 1 and N % pdeg == 0)
    V, cnt, M, amax = chain_data(pdeg)
    hm1 = [j for j in range(1, pdeg) if V[j] == pdeg - 1]
    check(f"T5 degenerate n={n}: -1 class = midpoint pair {n}, p-1",
          set(hm1) == {n, pdeg - 1}, f"-1hits={hm1}")
    say(f"    n={n}: p={pdeg}=2n+1 midpoint collapse, M({pdeg})={M}, "
        f"-1hits={hm1}")

# ------------------------------------------------------------- T6 sharpness --
say("\n[T6] SHARPNESS of the floor (the universal 2 cannot be raised to 3)")
say("-" * 78)
sharpen = [5, 7, 13, 19, 37]
for p in sharpen:
    check(f"T6 M({p}) == 2", summary[p][0] == 2, f"M={summary[p][0]}")
say(f"    direct chains: M = 2 exactly at {sharpen}")
m2 = sorted(q for q, (mm, _) in CENSUS.items() if mm == 2)
check("T6 census: the only M=2 primes <= 200000 are the five",
      m2 == sharpen, f"census M=2: {m2}")
say(f"    banked C census (0,200000]: M = 2 exactly at {m2}")
minM_gt37 = min(mm for q, (mm, _) in CENSUS.items() if q > 37)
say(f"    banked C census (0,200000]: every prime > 37 has M >= {minM_gt37}")
check("T6 census: min-M beyond 37 is 3", minM_gt37 == 3)

# --------------------------------------------------------------- T7 verdict --
say("\n[T7] VERDICT")
say("-" * 78)
floor_ok = all(summary[p][0] >= 2 for p in PRIMES if p >= 5)
wit_ok = all(summary[p][0] == WITNESS_M[p] for p in WITNESS_M)
say(f"every battery prime p >= 5 satisfies M(p) >= 2 (the collision floor):"
    f" {'YES' if floor_ok else 'NO'}")
say(f"banked-witness M agreement (16 witnesses, k=2..13): "
    f"{'ALL 16 AGREE' if wit_ok else 'FAIL'}")
say(f"battery primes certified: {len(PRIMES)} "
    f"(floor exhibits, spread, banked witnesses 23..2374649, k=13 bank "
    f"3408707/3951503, U-family primes)")
say(f"checks: GREEN={GREEN} RED={RED}")
if RED == 0 and floor_ok and wit_ok:
    say("BATTERY1056U_ALL_GREEN")
else:
    say("BATTERY1056U_RED_PRESENT")
say(f"wall time: {time.time()-t0:.1f}s")
OUT.close()
