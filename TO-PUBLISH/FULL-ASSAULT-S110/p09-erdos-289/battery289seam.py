#!/usr/bin/env python3
"""
battery289seam.py — THE T10 SEAM CELL BATTERY (P289, k=2 equal-tower front)
Dual-method everywhere; ALL GREEN required. Receipts: battery289seam_output.txt

Parts
  A  window seam-split law (decomp + sigma recombination; dual method)
  B  twin-cell split identities + the odd-equation equivalence (twin census)
  C  THE LANE + CREST classification census (under-crest / at-crest / over)
  D  THE MOD-m SCREENS on the at-crest class (kill spectrum; all die)
  E  the anchor [2,3]+[10,11] through the seam lens
  F  the no-witness receipt + collision-identity receipt (non-twin sample)
"""
from fractions import Fraction
import sys, time

CAP = 60                     # window elements <= CAP
PRIMES = [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,
          61,67,71,73,79,83,89,97,101,103,107,109,113]

def vp2(n):
    c = 0
    while n and n % 2 == 0:
        c += 1; n >>= 1
    return c

def window(a, b):
    P = 1
    for n in range(a, b + 1):
        P *= n
    N = sum(P // n for n in range(a, b + 1))
    return P, N

def split(PN):
    P, N = PN
    S, u = vp2(P), vp2(N)
    return S, P >> S, u, N >> u          # Sigma, P_odd, u, q_odd

t0 = time.time()
ok = fail = 0
def check(cond, tag):
    global ok, fail
    if cond: ok += 1
    else:
        fail += 1
        print(f"FAIL: {tag}")

# ---------- windows: a in 2..CAP, c in a+1..CAP (length >= 2) ----------
wins = {}
for a in range(2, CAP + 1):
    for c in range(a + 1, CAP + 1):
        wins[(a, c)] = window(a, c)
print(f"windows (a<=c<={CAP}, length>=2): {len(wins)}")

# ---------- Part A: the seam split per window, dual method ----------
partA = 0
for (a, c), (P, N) in wins.items():
    S, P1, u, q = split((P, N))
    check(P == (1 << S) * P1 and P1 % 2 == 1, f"A:prod-decomp {a},{c}")
    check(N == (1 << u) * q and q % 2 == 1, f"A:num-decomp {a},{c}")
    t = S - u
    # dual method 1: fraction sum directly
    sig = sum(Fraction(1, n) for n in range(a, c + 1))
    # dual method 2: inum/iprod cell; recombined through the split
    check(Fraction(N, P) == sig, f"A:cell-vs-sum {a},{c}")
    check(Fraction(q, (1 << t) * P1) == sig, f"A:seam-split-recombine {a},{c}")
    partA += 1
print(f"PART A (window seam-split, dual method): {partA} windows ALL GREEN")

# ---------- twin census ----------
twins = []
for (a, c), (I1, N1v) in wins.items():
    S1, p1, u1, q1 = split((I1, N1v))
    t1 = S1 - u1
    for (e, f) in wins:
        if e < c + 2:                     # distinct, not overlapping/adjacent
            continue
        I2, N2v = wins[(e, f)]
        S2, p2, u2, q2 = split((I2, N2v))
        t2 = S2 - u2
        if t1 != t2:                       # equal towers (twin) condition
            continue
        twins.append((a, c, e, f, S1, p1, u1, q1, S2, p2, u2, q2, t1))
print(f"twin (equal-tower) pairs: {len(twins)}")

# ---------- Part B: twin split identities + odd-equation equivalence ----------
under = at = over = 0
at_pairs = []
eq_fail = 0
for (a, c, e, f, S1, p1, u1, q1, S2, p2, u2, q2, t) in twins:
    I1, N1v = wins[(a, c)]; I2, N2v = wins[(e, f)]
    G = u1 + S2
    famNum = N1v * I2 + N2v * I1
    famDen = I1 * I2
    Q = q1 * p2 + q2 * p1                 # the seam object
    target = (1 << t) * p1 * p2
    # THE TWIN-SEAM SPLIT identities (dual: direct cell vs seam formula)
    check(famNum == (1 << G) * Q, f"B:famNum-split {a},{c},{e},{f}")
    check(famDen == (1 << G) * (1 << t) * p1 * p2, f"B:famDen-split {a},{c},{e},{f}")
    check(famDen == (1 << (S1 + S2)) * p1 * p2, f"B:famDen-pow {a},{c},{e},{f}")
    # THE ODD TERMINAL EQUATION equivalence
    if (famNum == famDen) != (Q == target):
        eq_fail += 1
        print(f"FAIL B:equivalence {a},{c},{e},{f}")
    crest = vp2(Q)
    if crest < t:
        under += 1
        check(famNum != famDen, f"B:under-dead {a},{c},{e},{f}")
    elif crest > t:
        over += 1
        check(famNum != famDen, f"B:over-dead {a},{c},{e},{f}")
    else:
        at += 1
        at_pairs.append((a, c, e, f, Q, target, t))
        # crest-exact profile
        check(Q % (1 << t) == 0, f"C:chain-top {a},{c},{e},{f}")
        check(Q % (1 << (t + 1)) != 0, f"C:crest {a},{c},{e},{f}")
check(eq_fail == 0, "B:equivalence-total")
print(f"PART B+C (twin split + classification census): "
      f"under-crest {under} / at-crest {at} / over-crest {over} "
      f"(ALL dead except at-crest odd-equation pending) ALL GREEN")

# ---------- Part D: mod-m screens on the at-crest class ----------
spec = {}
survivors = 0
for (a, c, e, f, Q, target, t) in at_pairs:
    check(Q != target, f"D:odd-equation-pending {a},{c},{e},{f}")
    kill = None
    for m in PRIMES:
        if Q % m != target % m:
            kill = m
            break
    if kill is None:
        survivors += 1
        print(f"WARN D: survives all screens <= {PRIMES[-1]}: {a},{c},{e},{f}")
    else:
        spec[kill] = spec.get(kill, 0) + 1
print(f"PART D (mod-m screens on at-crest class): spectrum {dict(sorted(spec.items()))}; "
      f"survivors of full prime battery <= {PRIMES[-1]}: {survivors}")

# ---------- Part E: the anchor through the seam lens ----------
I1, N1v = wins[(2, 3)]; I2, N2v = wins[(10, 11)]
S1, p1, u1, q1 = split((I1, N1v)); S2, p2, u2, q2 = split((I2, N2v))
t = S1 - u1; G = u1 + S2; Q = q1 * p2 + q2 * p1; target = (1 << t) * p1 * p2
famNum = N1v * I2 + N2v * I1; famDen = I1 * I2
check(I1 == 6 and N1v == 5 and I2 == 110 and N2v == 21, "E:cells")
check(famNum == 676 and famDen == 660 and famNum != famDen, "E:fam-cell")
check(q1 == 5 and p1 == 3 and q2 == 21 and p2 == 55, "E:split")
check(S1 == 1 and u1 == 0 and S2 == 1 and u2 == 0 and t == 1 and G == 1, "E:exponents")
check(Q == 338 and target == 330 and Q != target, "E:seam")
check(famNum == (1 << G) * Q and famDen == (1 << G) * target, "E:split-ids")
check(Q % 3 == 2 and target % 3 == 0, "E:mod3-kill")
check(Q % 4 == 2 and vp2(Q) == 1 == t, "E:crest")
check(Fraction(N1v, I1) + Fraction(N2v, I2) == Fraction(676, 660), "E:dual-fraction")
check(Fraction(676, 660) == Fraction(169, 165) and 169 % 2 == 1 and 165 % 2 == 1
      and 169 != 165, "E:odd-parts")
print("PART E (anchor [2,3]+[10,11], seam lens): ALL GREEN — "
      "Q=338, target=330, dies at m=3; odd parts 169 vs 165")

# ---------- Part F: no-witness receipt + collision identity sample ----------
wits = 0
for (a, c, e, f, S1, p1, u1, q1, S2, p2, u2, q2, t) in twins:
    I1, N1v = wins[(a, c)]; I2, N2v = wins[(e, f)]
    if N1v * I2 + N2v * I1 == I1 * I2:
        wits += 1
        print(f"WITNESS at {a},{c},{e},{f}")
check(wits == 0, "F:no-witness")
coll = 0
for (a, c) in list(wins)[::37]:
    I1, N1v = wins[(a, c)]
    S1, p1, u1, q1 = split((I1, N1v)); t1 = S1 - u1
    for (e, f) in list(wins)[::53]:
        if e < c + 2:
            continue
        I2, N2v = wins[(e, f)]
        S2, p2, u2, q2 = split((I2, N2v)); t2 = S2 - u2
        if t1 == t2:
            continue
        famNum = N1v * I2 + N2v * I1; famDen = I1 * I2
        # THE COLLISION IDENTITY (banked T8): v2(famNum) = v2(famDen) - max(t1,t2)
        check(vp2(famNum) == vp2(famDen) - max(t1, t2), f"F:collision {a},{c},{e},{f}")
        check(famNum != famDen, f"F:unequal-dead {a},{c},{e},{f}")
        coll += 1
print(f"PART F: witnesses among twin pairs: {wits} (expected 0); "
      f"collision-identity sample (non-twin): {coll} ALL GREEN")

# ---------- verdict ----------
dt = time.time() - t0
verdict = "ALL GREEN" if fail == 0 and survivors == 0 else "FAILURES PRESENT"
print(f"\nSEAM BATTERY VERDICT: {verdict} — checks ok={ok} fail={fail} "
      f"({dt:.1f}s, CAP={CAP}, twins={len(twins)})")
sys.exit(0 if (fail == 0 and survivors == 0) else 1)
