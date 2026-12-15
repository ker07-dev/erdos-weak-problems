#!/usr/bin/env python3
# =====================================================================
# doubter_p14.py — FULL ASSAULT S110 / Task B-14 (Erdős #1108) DOUBTER
# INDEPENDENT audit. Shares no code/algorithm with battery_p14.py:
#   * census by MEET-IN-THE-MIDDLE (bottom {1..13} x top {14..N}) with
#     isqrt-stepping + dict membership — vs. the battery's gray-code
#     XOR streaming walk;
#   * subset-sum bookkeeping as value->mask dicts with COLLISION asserts
#     (empirically tests the factorial 0/1-digit uniqueness theorem);
#   * spine / cascade / classification iff / occupancy / k-classification
#     re-checked on EVERY census hit and on fresh random samples
#     (subsets of {1..26} and adversarial lists over 0..80 with repeats,
#     beyond the battery's 0..33 domain).
# Checks:
#   C1  legendre + Lam identities (fresh recompute)
#   C2  census-20..26: exactly 15 squares, exact banked square list,
#       exact subsets, max-element set [1,3,4,5,6,7,8,9,10,15]
#   C3  every hit: spine law, full cascade, classification iff content,
#       occupancy, k-spine on kth powers
#   C4  random subsets of {1..26}: cascade, iff, occupancy, kclass
#   C5  adversarial random lists (0..80, repeats): cascade, iff, occupancy
#   C6  hardening: census-27/28 (informational, beyond banked range)
# =====================================================================
import math, random, sys

FAIL = 0
def check(cond, tag):
    global FAIL
    if not cond:
        FAIL += 1
        print(f"[DOUBTER-FAIL] {tag}", file=sys.stderr)

F = [math.factorial(i) for i in range(0, 400)]

def v2(n):
    if n == 0: return 0
    return (n & -n).bit_length() - 1
def s2(n): return bin(n).count("1")
def Lam(j): return v2(F[2 * j])
def oddPart(n):
    while n > 0 and n & 1 == 0: n >>= 1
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

# ---- C1: base identities, independently recomputed ------------------
for n in range(0, 400):
    check(v2(F[n]) == n - s2(n), f"legendre n={n}")
for j in range(0, 200):
    check(Lam(j) == 2 * j - s2(j), f"lam j={j}")

# ---- subset sums as value->mask dicts; None on collision -------------
def subset_sums_dicts(items):
    d = {0: 0}
    for idx, x in enumerate(items):
        add = {}
        for val, mask in d.items():
            nv = val + x
            if nv in d or nv in add:
                return None
            add[nv] = mask | (1 << idx)
        d.update(add)
    return d

BOT = list(range(1, 14))                       # 1..13
Bd = subset_sums_dicts([F[a] for a in BOT])
check(Bd is not None, "bottom subset sums NOT unique")
check(len(Bd) == 1 << 13, f"bottom dict size {len(Bd)}")
maxB = max(Bd)                                  # = sum of 1!..13!

BANKED = {  # the banked 15 (from receipts/battery_receipt.txt)
    1: [1], 9: [1, 2, 3], 25: [1, 4], 121: [1, 5], 144: [4, 5],
    729: [1, 2, 3, 6], 841: [1, 5, 6], 5041: [1, 7], 5184: [4, 5, 7],
    45369: [1, 2, 3, 7, 8], 46225: [1, 4, 5, 6, 7, 8],
    363609: [1, 2, 3, 6, 9], 403225: [1, 4, 8, 9],
    3674889: [1, 2, 3, 6, 7, 8, 10],
    1401602635449: [1, 2, 3, 7, 8, 9, 10, 11, 12, 13, 14, 15],
}
BANKED_MAXSET = [1, 3, 4, 5, 6, 7, 8, 9, 10, 15]

def census_mitm(N):
    TOP = list(range(14, N + 1))
    Td = subset_sums_dicts([F[a] for a in TOP])
    check(Td is not None, f"top N={N} subset sums NOT unique")
    hits = []
    for tval, tmask in Td.items():
        r = math.isqrt(tval)
        while r * r <= tval + maxB:
            sq = r * r
            if sq >= tval:
                b = sq - tval
                if b in Bd:
                    if tval == 0 and b == 0:
                        pass                       # empty+empty: skip
                    else:
                        hits.append((sq, r, tmask, Bd[b]))
            r += 1
    return hits

def verify_hit(sq, r, tmask, bmask, N):
    S = [a for i, a in enumerate(BOT) if (bmask >> i) & 1] + \
        [a for i, a in enumerate(range(14, N + 1)) if (tmask >> i) & 1]
    tot = sq
    check(tot == sum(F[a] for a in S), f"reconstruction S={S}")
    j0 = min(a >> 1 for a in S)
    Lamj = Lam(j0)
    check(tot % (1 << Lamj) == 0, f"divisibility S={S}")
    C = tot >> Lamj
    V = v2(C)
    check(v2(tot) == Lamj + V, f"full-cascade S={S}")          # kernel law
    check(s2(j0) + 2 * v2(r) == 2 * j0 + V, f"spine S={S}")     # L1
    check((Lamj + V) % 2 == 0, f"class-parity S={S}")          # L3 content
    check(is_square(oddPart(C)), f"class-oddpart S={S}")        # L3 content
    check(((Lamj + V) % 2 == 0 and is_square(oddPart(C))) == is_square(tot),
          f"class-iff S={S}")
    cnt = sum(1 for a in S if (a >> 1) == j0)
    check(C % 2 == cnt % 2, f"occupancy S={S}")                # L5
    check((V == 0) == (cnt % 2 == 1), f"occupancyV S={S}")
    for k in range(2, 6):                                       # L2
        if is_kth(tot, k):
            n0 = iroot(tot, k)
            check(k * v2(n0) + s2(j0) == 2 * j0 + V, f"kspine k={k} S={S}")
    if tot in BANKED:
        check(BANKED[tot] == S, f"banked subset mismatch tot={tot}: {S} vs {BANKED[tot]}")
    return tot, S

print("== DOUBTER census (meet-in-the-middle), N = 20..28 ==")
for N in range(20, 29):
    found = {}
    for (sq, r, tmask, bmask) in census_mitm(N):
        tot, S = verify_hit(sq, r, tmask, bmask, N)
        found[tot] = S
    maxset = sorted(set(max(S) for S in found.values()))
    new = sorted(set(found) - set(BANKED))
    print(f"N={N}: {len(found)} squares; max-element set {maxset}; new-vs-banked: {new}")
    if N <= 26:
        check(len(found) == 15, f"census N={N} count {len(found)} != 15")
        check(set(found) == set(BANKED),
              f"census N={N} square-set mismatch: extra={set(found)-set(BANKED)} "
              f"missing={set(BANKED)-set(found)}")
        check(maxset == BANKED_MAXSET, f"N={N} max-element set {maxset}")
    if N == 26:
        for tot in sorted(found):
            r = math.isqrt(tot)
            print(f"   square {tot} = {r}^2  S={found[tot]}")

# occupancy-gate spot claim: the only two squares with j0 > 0 are 144, 5184,
# both with j0=2, s2(j0)=1, FULL bottom pair
for sq in (144, 5184):
    S = BANKED[sq]
    j0 = min(a >> 1 for a in S)
    cnt = sum(1 for a in S if (a >> 1) == j0)
    check(j0 == 2 and s2(j0) == 1 and cnt == 2, f"occupancy-gate sq={sq}")
# and every other banked square has j0 == 0
for tot, S in BANKED.items():
    if tot not in (144, 5184):
        check(min(a >> 1 for a in S) == 0, f"j0>0 unexpected tot={tot}")

# ---- C4: random subsets of {1..26} (iff both directions) ------------
random.seed(20260114)
rnd_squares = 0
for _ in range(20000):
    mask = random.randrange(1, 1 << 26)
    S = [i for i in range(1, 27) if (mask >> (i - 1)) & 1]
    tot = sum(F[a] for a in S)
    j0 = min(a >> 1 for a in S); Lamj = Lam(j0)
    C = tot >> Lamj; V = v2(C)
    check(v2(tot) == Lamj + V, f"r-cascade S={S}")
    lhs = is_square(tot)
    rhs = ((Lamj + V) % 2 == 0) and is_square(oddPart(C))
    check(lhs == rhs, f"r-class S={S}")
    cnt = sum(1 for a in S if (a >> 1) == j0)
    check(C % 2 == cnt % 2, f"r-occupancy S={S}")
    for k in range(2, 6):
        lhsK = is_kth(tot, k)
        rhsK = ((Lamj + V) % k == 0) and is_kth(oddPart(C), k)
        check(lhsK == rhsK, f"r-kclass k={k} S={S}")
    if lhs:
        rnd_squares += 1
        r = math.isqrt(tot)
        check(s2(j0) + 2 * v2(r) == 2 * j0 + V, f"r-spine S={S}")

# ---- C5: adversarial random lists, elements 0..80, repeats ----------
adv_squares = 0
for _ in range(30000):
    L = 1 + random.randrange(10)
    S = [random.randrange(0, 80) for _ in range(L)]
    tot = sum(F[a] for a in S)
    j0 = min(a >> 1 for a in S); Lamj = Lam(j0)
    C = tot >> Lamj; V = v2(C)
    check(v2(tot) == Lamj + V, f"a-cascade S={S}")
    lhs = is_square(tot)
    rhs = ((Lamj + V) % 2 == 0) and is_square(oddPart(C))
    check(lhs == rhs, f"a-class S={S}")
    cnt = sum(1 for a in S if (a >> 1) == j0)
    check(C % 2 == cnt % 2, f"a-occupancy S={S}")
    if lhs:
        adv_squares += 1
        r = math.isqrt(tot)
        check(s2(j0) + 2 * v2(r) == 2 * j0 + V, f"a-spine S={S}")

print(f"random squares in {{1..26}} sample: {rnd_squares}; "
      f"adversarial-list squares (0..80, repeats): {adv_squares}")
print(f"DOUBTER VERDICT: {'PASS — ZERO FAILURES' if FAIL == 0 else f'FAIL — {FAIL} FAILURES'}")
sys.exit(0 if FAIL == 0 else 1)
