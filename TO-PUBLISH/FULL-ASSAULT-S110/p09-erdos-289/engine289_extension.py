#!/usr/bin/env python3
"""engine289_extension.py — E-09 ENGINE EXTENSION (FULL-ASSAULT-S110 / p09-erdos-289).
The consolidated sweep's cheap extension, two caps pushed past the bank:
  X1  THE TWIN CENSUS AT CAP 70 (banked cap 60, +10): per-window seam-split law
      (dual method), twin equal-tower pairs, under/at/over-crest classification,
      twin split identities + odd-equation equivalence, at-crest mod-m kill
      screens (primes 3..113, backup band 127..541), witnesses == 0,
      collision-identity sample on non-twin pairs.
  X2  THE DYADIC CLASS EMPTINESS AT CAP 250 (banked cap 240): every window
      [a,c] with a>=2, |W|>=2 has NON-dyadic sigma (0 members); the a=1
      reference class is exactly {[1,2]}.
Exit 0 iff every check green.
"""
from fractions import Fraction
import sys, time

t0 = time.time()
ok = fail = 0

def check(cond, tag):
    global ok, fail
    if cond:
        ok += 1
    else:
        fail += 1
        print(f"FAIL: {tag}")

def vp2(n):
    c = 0
    while n and n % 2 == 0:
        c += 1
        n >>= 1
    return c

PRIMES = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59,
          61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]
BACKUP = [127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181,
          191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251,
          257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317,
          331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397,
          401, 409, 419, 421, 431, 433, 439, 443, 449, 457, 461, 463,
          467, 479, 487, 491, 499, 503, 509, 521, 523, 541]

CAP = 70

# ---------- X1: the twin census at cap 70 ----------
def window(a, b):
    P = 1
    for n in range(a, b + 1):
        P *= n
    N = sum(P // n for n in range(a, b + 1))
    return P, N

def split(PN):
    P, N = PN
    S, u = vp2(P), vp2(N)
    return S, P >> S, u, N >> u

wins = {}
for a in range(2, CAP + 1):
    for c in range(a + 1, CAP + 1):
        wins[(a, c)] = window(a, c)
check(len(wins) == 2346, "X1:window-count-2346")
print(f"X1 — twin census cap {CAP}: windows {len(wins)} (banked cap 60: 1711)")

cells = {}
for (a, c), (P, N) in wins.items():
    S, p1, u, q = split((P, N))
    t = S - u
    cells[(a, c)] = (S, p1, u, q, t)
    check(P == (1 << S) * p1 and p1 % 2 == 1, f"X1:prod-decomp {a},{c}")
    check(N == (1 << u) * q and q % 2 == 1, f"X1:num-decomp {a},{c}")
    sig = sum(Fraction(1, n) for n in range(a, c + 1))
    check(Fraction(q, (1 << t) * p1) == sig, f"X1:seam-split-recombine {a},{c}")
    check(t >= 1, f"X1:kuerschak-tower {a},{c}")

keys = sorted(wins)
twins = []
for (a, c) in keys:
    t1 = cells[(a, c)][4]
    for (e, f) in keys:
        if e < c + 2:
            continue
        if t1 == cells[(e, f)][4]:
            twins.append((a, c, e, f))
print(f"X1 twin (equal-tower) pairs: {len(twins)} (banked cap 60: 72960)")

under = at = over = 0
at_pairs = []
wits = 0
for (a, c, e, f) in twins:
    S1, p1, u1, q1, t = cells[(a, c)]
    S2, p2, u2, q2, _ = cells[(e, f)]
    I1, N1 = wins[(a, c)]
    I2, N2 = wins[(e, f)]
    G = u1 + S2
    famNum = N1 * I2 + N2 * I1
    famDen = I1 * I2
    Q = q1 * p2 + q2 * p1
    target = (1 << t) * p1 * p2
    check(famNum == (1 << G) * Q, f"X1:twinNum-split {a},{c},{e},{f}")
    check(famDen == (1 << G) * target, f"X1:twinDen-split {a},{c},{e},{f}")
    check(famDen == (1 << (S1 + S2)) * p1 * p2, f"X1:twinDen-pow {a},{c},{e},{f}")
    check((famNum == famDen) == (Q == target), f"X1:oddEq-equiv {a},{c},{e},{f}")
    if famNum == famDen:
        wits += 1
    crest = vp2(Q)
    if crest < t:
        under += 1
        check(famNum != famDen, f"X1:under-dead {a},{c},{e},{f}")
    elif crest > t:
        over += 1
        check(famNum != famDen, f"X1:over-dead {a},{c},{e},{f}")
    else:
        at += 1
        at_pairs.append((a, c, e, f, Q, target, t))
        check(Q % (1 << t) == 0, f"X1:chain-top {a},{c},{e},{f}")
        check(Q % (1 << (t + 1)) != 0, f"X1:crest {a},{c},{e},{f}")
print(f"X1 classification: under-crest {under} / at-crest {at} / over-crest {over} "
      f"(banked cap 60: 59089/6933/6938)")

spec = {}
survivors = 0
backkill = 0
for (a, c, e, f, Q, target, t) in at_pairs:
    check(Q != target, f"X1:odd-equation-dead {a},{c},{e},{f}")
    kill = None
    for m in PRIMES:
        if Q % m != target % m:
            kill = m
            break
    if kill is None:
        for m in BACKUP:
            if Q % m != target % m:
                kill = m
                backkill += 1
                break
    if kill is None:
        survivors += 1
        print(f"WARN X1: survives all screens <= 541: {a},{c},{e},{f}")
    else:
        spec[kill] = spec.get(kill, 0) + 1
print(f"X1 mod-m kill screens on at-crest class: spectrum {dict(sorted(spec.items()))}; "
      f"backup-band kills {backkill}; survivors <= 541: {survivors}")

# collision-identity sample on non-twin pairs (strided, as the seam battery)
coll = 0
for (a, c) in keys[::37]:
    S1, p1, u1, q1, t1 = cells[(a, c)]
    I1, N1 = wins[(a, c)]
    for (e, f) in keys[::53]:
        if e < c + 2:
            continue
        S2, p2, u2, q2, t2 = cells[(e, f)]
        if t1 == t2:
            continue
        I2, N2 = wins[(e, f)]
        famNum = N1 * I2 + N2 * I1
        famDen = I1 * I2
        check(vp2(famNum) == vp2(famDen) - max(t1, t2), f"X1:collision {a},{c},{e},{f}")
        check(famNum != famDen, f"X1:unequal-dead {a},{c},{e},{f}")
        coll += 1
print(f"X1 witnesses (famNum == famDen): {wits} (expected 0); "
      f"collision-identity sample (non-twin): {coll}")

# ---------- X2: dyadic class emptiness at cap 250 ----------
CAP2 = 250
ref = []
dyad = 0
scanned = 0
for a in range(1, CAP2 + 1):
    s = Fraction(1, a)
    for c in range(a + 1, CAP2 + 1):
        s += Fraction(1, c)
        d = s.denominator
        if d & (d - 1) == 0:
            if a == 1:
                ref.append((a, c))
            else:
                dyad += 1
                print(f"FAIL X2: dyadic window [{a},{c}] sigma={s}")
        if a >= 2:
            scanned += 1
            check(d & (d - 1) != 0, f"X2:non-dyadic {a},{c}")
check(dyad == 0, "X2:dyadic-class-empty")
check(ref == [(1, 2)], "X2:reference-class-[1,2]")
print(f"X2 — dyadic class at cap {CAP2}: a>=2, |W|>=2 members {dyad} "
      f"(scanned {scanned}); a=1 reference class {ref} — CLASS EMPTY")

dt = time.time() - t0
verdict = "ALL GREEN" if (fail == 0 and wits == 0 and survivors == 0 and dyad == 0) \
    else "FAILURES PRESENT"
print(f"\nENGINE EXTENSION VERDICT: {verdict} — checks ok={ok} fail={fail} "
      f"({dt:.1f}s, X1 cap={CAP}, X2 cap={CAP2}, twins={len(twins)})")
sys.exit(0 if (fail == 0 and wits == 0 and survivors == 0 and dyad == 0) else 1)
