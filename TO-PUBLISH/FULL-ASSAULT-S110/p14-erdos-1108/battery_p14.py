#!/usr/bin/env python3
# =====================================================================
# battery_p14.py — FULL ASSAULT S110 / Task A-14 (Erdős #1108) ATTACKER
# Dual-method battery for the S110 spine layer (Erdos1108Spine.lean):
#
#  L1  THE SQUARE-ROOT SPINE LAW      s2(j0) + 2*v2(r) = 2*j0 + v2(C)
#  L2  THE k-ROOT SPINE LAW           k*v2(n) + s2(j0) = 2*j0 + v2(C)
#  L3  THE CASCADE SQUARE CLASSIFICATION (iff):
#        is_square(sum)  <=>  (Lam(j0)+v2(C) even  AND  oddPart(C) is a square)
#  L4  THE k-CLASSIFICATION (battery-minted):
#        is_kth(sum,k)   <=>  (k | Lam(j0)+v2(C)  AND  oddPart(C) is a kth power)
#  L5  THE BOTTOM-OCCUPANCY PARITY LAW (battery-minted):
#        C(S) mod 2 == |S ∩ P_{j0}| mod 2,  i.e.
#        v2(C(S)) = 0  <=>  bottom-pair occupancy of S is odd
#  CEN  CENSUS-24 reproduction (independent gray-code enumeration) and
#       extension to 25 (26 if time allows): squares among subset sums.
#
# Method A = direct integer roots (math.isqrt / integer kth root).
# Method B = cascade/spine computation (Lam, cascadeC, v2, s2, oddPart).
# PASS CRITERION: zero failures everywhere; census must reproduce the
# banked receipt (exactly 15 squares for {1..24}, no new max in [16,24]).
# =====================================================================
import math, random, time

FAIL = 0
def check(cond, tag):
    global FAIL
    if not cond:
        FAIL += 1
        print(f"[FAIL] {tag}")

def v2(n):
    if n == 0: return 0
    return (n & -n).bit_length() - 1

def s2(n): return bin(n).count("1")
F = [math.factorial(i) for i in range(0, 3001)]
def Lam(j): return v2(F[2 * j])
def botPair(S): return min(a >> 1 for a in S)
def cascadeC(S):
    j0 = botPair(S)
    return sum(F[a] for a in S) >> Lam(j0)
def oddPart(n):
    while n > 0 and (n & 1) == 0:
        n >>= 1
    return n
def is_square(n):
    r = math.isqrt(n); return r * r == n
def iroot(n, k):
    if n == 0: return 0
    lo, hi = 1, 1 << (n.bit_length() // k + 2)
    while lo < hi:
        mid = (lo + hi + 1) >> 1
        if mid ** k <= n: lo = mid
        else: hi = mid - 1
    return lo
def is_kth(n, k):
    if k == 1 or n == 0: return True
    return iroot(n, k) ** k == n

t0 = time.time()
random.seed(1108)

# ---- C1: Legendre spine + Lambda spine (the composition base) --------
n_checked = 0
for n in range(0, 3000):
    check(v2(F[n]) + s2(n) == n, f"legendre n={n}")
    n_checked += 1
for j in range(0, 1500):
    check(Lam(j) == 2 * j - s2(j), f"lam j={j}")

# ---- C2: FULL CASCADE on random lists (repeats + 0 allowed) ----------
sq_random = 0
for _ in range(200000):
    L = 1 + random.randrange(8)
    S = [random.randrange(0, 34) for _ in range(L)]
    tot = sum(F[a] for a in S)
    j0 = botPair(S); C = cascadeC(S)
    check(v2(tot) == Lam(j0) + v2(C), f"cascade S={S}")
    # L5 occupancy on random lists
    cnt = sum(1 for a in S if (a >> 1) == j0)
    check(C % 2 == (cnt % 2), f"occupancy S={S}")
    check((v2(C) == 0) == (cnt % 2 == 1), f"occupancyV S={S}")
    # L3 classification on random lists (dual method)
    lhs = is_square(tot)
    rhs = ((Lam(j0) + v2(C)) % 2 == 0) and is_square(oddPart(C))
    check(lhs == rhs, f"classification S={S}")
    if lhs:
        sq_random += 1
        r = math.isqrt(tot)
        check(s2(j0) + 2 * v2(r) == 2 * j0 + v2(C), f"spine S={S}")

# ---- C3: exhaustive subset families {1..13} and {0..12} --------------
fam_count = 0; fam_squares = 0
for (N, base) in ((13, 1), (12, 0)):
    for mask in range(1, 1 << N):
        S = [base + i for i in range(N) if (mask >> i) & 1]
        tot = sum(F[a] for a in S)
        j0 = botPair(S); C = cascadeC(S); V = v2(C)
        fam_count += 1
        # L3 classification iff (both directions, exhaustive)
        lhs = is_square(tot)
        rhs = ((Lam(j0) + V) % 2 == 0) and is_square(oddPart(C))
        check(lhs == rhs, f"classification S={S}")
        # L4 k-classification k = 2..5 (exhaustive on this family)
        for k in range(2, 6):
            lhsK = is_kth(tot, k)
            rhsK = ((Lam(j0) + V) % k == 0) and is_kth(oddPart(C), k)
            check(lhsK == rhsK, f"kclass k={k} S={S}")
        # L5 occupancy
        cnt = sum(1 for a in S if (a >> 1) == j0)
        check(C % 2 == (cnt % 2), f"occupancy S={S}")
        check((V == 0) == (cnt % 2 == 1), f"occupancyV S={S}")
        # L1/L2 on the actual squares / kth powers found
        if lhs:
            fam_squares += 1
            r = math.isqrt(tot)
            check(s2(j0) + 2 * v2(r) == 2 * j0 + V, f"spine S={S}")
            check(2 * v2(r) == Lam(j0) + V, f"spine2 S={S}")
        for k in range(2, 6):
            if is_kth(tot, k):
                n = iroot(tot, k)
                check(k * v2(n) + s2(j0) == 2 * j0 + V, f"kspine k={k} S={S}")

# ---- C4: CENSUS (gray-code streaming enumeration) --------------------
def census(N, label):
    hits = []
    cur = 0; prev = 0
    for i in range(1, 1 << N):
        g = i ^ (i >> 1)
        diff = g ^ prev
        b = diff.bit_length() - 1
        if (g >> b) & 1: cur += F[b + 1]
        else: cur -= F[b + 1]
        prev = g
        if is_square(cur):
            S = [b + 1 for b in range(N) if (g >> b) & 1]
            hits.append((S, cur, math.isqrt(cur)))
    # verify every hit against L1/L3/L5 (dual method on census data)
    for (S, tot, r) in hits:
        j0 = botPair(S); C = cascadeC(S); V = v2(C)
        check(s2(j0) + 2 * v2(r) == 2 * j0 + V, f"census-spine S={S}")
        check((Lam(j0) + V) % 2 == 0 and is_square(oddPart(C)), f"census-class S={S}")
        cnt = sum(1 for a in S if (a >> 1) == j0)
        check(C % 2 == cnt % 2, f"census-occupancy S={S}")
    newmax = [max(S) for (S, _, _) in hits]
    print(f"census {label}: {len(hits)} squares among subsets of {{{label}}}; "
          f"max-element set: {sorted(set(newmax))}")
    for (S, tot, r) in hits:
        print(f"   square {tot} = {r}^2  S={S}  j0={botPair(S)} v2(C)={v2(cascadeC(S))} s2(j0)={s2(botPair(S))}")
    return hits

print("== CENSUS-24 reproduction ==")
h24 = census(24, "1..24")
# banked receipt: exactly 15 squares, zero new max in [16,24]
check(len(h24) == 15, f"census24 count {len(h24)} != 15")
check(all(max(S) <= 15 for (S, _, _) in h24), "census24 new max in [16,24]")

print("== CENSUS-25 extension ==")
if time.time() - t0 < 260:
    h25 = census(25, "1..25")
    check(len(h25) == 15, f"census25 count {len(h25)} != 15")

print("== CENSUS-26 extension ==")
if time.time() - t0 < 420:
    h26 = census(26, "1..26")
    check(len(h26) == 15, f"census26 count {len(h26)} != 15")

print()
print(f"battery_p14: legendre checks={n_checked}, random lists=200000, "
      f"exhaustive subset families={fam_count} (squares seen: {fam_squares}; "
      f"random squares: {sq_random})")
print(f"elapsed: {time.time() - t0:.1f}s")
print(f"VERDICT: {'PASS — ZERO FAILURES' if FAIL == 0 else f'FAIL — {FAIL} FAILURES'}")
raise SystemExit(0 if FAIL == 0 else 1)
