#!/usr/bin/env python3
# =====================================================================
# engine_ext_p14.py — FULL ASSAULT S110 / E-14 (Erdős #1108) ENGINE
# EXTENSION (cheap): meet-in-the-middle census at N=29 and N=30 — beyond
# the banked gray-code census (N<=26) and the doubter MITM range (N<=28).
# Method: bottom {1..13} x top {14..N} value->mask dicts with COLLISION
# asserts (factorial subset-sum uniqueness), isqrt stepping, dict membership.
# On EVERY hit: reconstruction, full cascade v2(Σ)=Lam(j0)+v2(C), L1 spine
# s2(j0)+2v2(r)=2j0+v2(C), L3 classification content, L5 occupancy, plus
# exact banked-15 reproduction (values AND subsets) and max-element set.
# =====================================================================
import math, time, sys

FAIL = 0
CHECKS = 0
def check(cond, tag):
    global FAIL, CHECKS
    CHECKS += 1
    if not cond:
        FAIL += 1
        print(f"[EXT-FAIL] {tag}")

F = [math.factorial(i) for i in range(0, 31)]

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

BOT = list(range(1, 14))
Bd = subset_sums_dicts([F[a] for a in BOT])
check(Bd is not None, "bottom subset sums NOT unique")
check(len(Bd) == 1 << 13, f"bottom dict size {len(Bd)}")
maxB = max(Bd)

BANKED = {  # the banked 15 (receipts/battery_receipt.txt)
    1: [1], 9: [1, 2, 3], 25: [1, 4], 121: [1, 5], 144: [4, 5],
    729: [1, 2, 3, 6], 841: [1, 5, 6], 5041: [1, 7], 5184: [4, 5, 7],
    45369: [1, 2, 3, 7, 8], 46225: [1, 4, 5, 6, 7, 8],
    363609: [1, 2, 3, 6, 9], 403225: [1, 4, 8, 9],
    3674889: [1, 2, 3, 6, 7, 8, 10],
    1401602635449: [1, 2, 3, 7, 8, 9, 10, 11, 12, 13, 14, 15],
}
BANKED_MAXSET = [1, 3, 4, 5, 6, 7, 8, 9, 10, 15]

t0 = time.time()
for N in (29, 30):
    TOP = list(range(14, N + 1))
    Td = subset_sums_dicts([F[a] for a in TOP])
    check(Td is not None, f"top N={N} subset sums NOT unique")
    found = {}
    dup = 0
    for tval, tmask in Td.items():
        r = math.isqrt(tval)
        while r * r <= tval + maxB:
            sq = r * r
            if sq >= tval:
                b = sq - tval
                if b in Bd:
                    if tval == 0 and b == 0:
                        pass                              # empty+empty
                    else:
                        S = [a for i, a in enumerate(BOT) if (Bd[b] >> i) & 1] + \
                            [a for i, a in enumerate(TOP) if (tmask >> i) & 1]
                        tot = sum(F[a] for a in S)
                        check(tot == sq, f"reconstruction N={N} S={S}")
                        j0 = min(a >> 1 for a in S); Lamj = Lam(j0)
                        C = tot >> Lamj; V = v2(C)
                        check(v2(tot) == Lamj + V, f"cascade N={N} S={S}")
                        check((Lamj + V) % 2 == 0, f"class-parity N={N} S={S}")
                        check(is_square(oddPart(C)), f"class-oddpart N={N} S={S}")
                        cnt = sum(1 for a in S if (a >> 1) == j0)
                        check(C % 2 == cnt % 2, f"occupancy N={N} S={S}")
                        rr = math.isqrt(tot)
                        check(s2(j0) + 2 * v2(rr) == 2 * j0 + V, f"spine N={N} S={S}")
                        if sq in found:
                            check(found[sq] == S, f"duplicate-representation sq={sq}")
                            dup += 1
                        found[sq] = S
            r += 1
    maxset = sorted(set(max(S) for S in found.values()))
    new = sorted(set(found) - set(BANKED))
    check(len(found) == 15, f"ext N={N} count {len(found)} != 15")
    check(set(found) == set(BANKED), f"ext N={N} square-set mismatch new={new}")
    check(maxset == BANKED_MAXSET, f"ext N={N} maxset {maxset}")
    for sq, S in found.items():
        if sq in BANKED:
            check(BANKED[sq] == S, f"banked subset mismatch N={N} sq={sq}")
    print(f"EXT census N={N}: {len(found)} squares; duplicates={dup}; "
          f"max-element set {maxset}; new-vs-banked: {new}; "
          f"wall={time.time() - t0:.1f}s cumulative")

el = time.time() - t0
print(f"engine_ext_p14: checks={CHECKS} elapsed={el:.1f}s")
print(f"EXT VERDICT: {'PASS — ZERO FAILURES' if FAIL == 0 else f'FAIL — {FAIL} FAILURES'}")
sys.exit(0 if FAIL == 0 else 1)
