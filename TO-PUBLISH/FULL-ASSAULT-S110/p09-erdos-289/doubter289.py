#!/usr/bin/env python3
"""doubter289.py — B-09 DOUBTER (S110 / A09 retry3 audit) — INDEPENDENT audit
of the T10 equal-tower seam claims of battery289seam.py. Method independence:
  (1) windows enumerated by (start, length), not endpoint pairs
  (2) 2-adic extraction by lowest-set-bit (n & -n), no shift loop
  (3) equal-tower test by REDUCED-fraction valuation, not raw-cell t
  (4) prime list by sieve, not hardcoded
  (5) FULL non-twin collision sweep at cap 60 (battery sampled 178)
  (6) rational (Fraction) dual method for the no-witness claim
  (7) a=1 window stress pass (battery starts at a=2)
Exit 0 iff every receipt number reproduces and every law holds.
"""
from fractions import Fraction
import sys, time

CAP = 60
R_WINDOWS, R_TWINS, R_UNDER, R_AT, R_OVER = 1711, 72960, 59089, 6933, 6938
R_SPEC = {3: 233, 5: 691, 7: 825, 11: 1262, 13: 845, 17: 962, 19: 771,
          23: 534, 29: 681, 31: 126, 37: 2, 41: 1}

def sieve(n):
    b = bytearray([1]) * (n + 1)
    b[0] = b[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if b[i]:
            b[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(2, n + 1) if b[i]]

PRIMES = [p for p in sieve(113) if p >= 3]
assert PRIMES == [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59,
                  61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113], PRIMES

def v2(n):
    if n == 0:
        return 1 << 30
    return (n & -n).bit_length() - 1

ok = fail = 0
def check(cond, tag):
    global ok, fail
    if cond:
        ok += 1
    else:
        fail += 1
        print("FAIL:", tag)

t0 = time.time()

def build(a_min):
    W = []
    for a in range(a_min, CAP + 1):
        for L in range(2, CAP - a + 2):
            c = a + L - 1
            P = 1
            for n in range(a, c + 1):
                P *= n
            N = sum(P // n for n in range(a, c + 1))
            sig = sum(Fraction(1, n) for n in range(a, c + 1))
            S, u = v2(P), v2(N)
            tf = v2(sig.denominator) - v2(sig.numerator)   # tower, reduced fraction
            W.append((a, c, P, N, S, P >> S, u, N >> u, S - u, tf, sig))
    return W

def partA(W, tag):
    for w in W:
        a, c, P, N, S, p1, u, q, t, tf, sig = w
        check(Fraction(N, P) == sig, f"{tag}A:cell")
        check(Fraction(q, (1 << t) * p1) == sig, f"{tag}A:recombine")
        check(P == (1 << S) * p1 and p1 % 2 == 1, f"{tag}A:prod-decomp")
        check(N == (1 << u) * q and q % 2 == 1, f"{tag}A:num-decomp")
        check(t == tf, f"{tag}A:tower-law")       # raw-cell == reduced-fraction tower
        check(t >= 1, f"{tag}A:t>=1")             # unique-max-2-adic law

def sweep(W, rational, tag):
    n = len(W)
    twins = under = at = over = wits = pairs = non = 0
    spec, survivors = {}, 0
    for i in range(n):
        a1, c1, P1, N1, S1, p1, u1, q1, t1, tf1, sig1 = W[i]
        for j in range(n):
            Wj = W[j]
            if Wj[0] < c1 + 2:
                continue
            pairs += 1
            a2, c2, P2, N2, S2, p2, u2, q2, t2, tf2, sig2 = Wj
            famNum = N1 * P2 + N2 * P1
            famDen = P1 * P2
            check((t1 == t2) == (u1 + S2 == u2 + S1), f"{tag}:twin-def-law")
            check(famNum != famDen, f"{tag}:no-witness")
            if t1 != t2:
                non += 1
                check(v2(famNum) == S1 + S2 - max(t1, t2), f"{tag}:collision")
                continue
            twins += 1
            t = t1
            G = u1 + S2
            Q = q1 * p2 + q2 * p1
            target = (1 << t) * p1 * p2
            check(famNum == (1 << G) * Q, f"{tag}:twinNum-split")
            check(famDen == (1 << G) * target, f"{tag}:twinDen-split")
            check(famDen == (1 << (S1 + S2)) * p1 * p2, f"{tag}:twinDen-pow")
            check((famNum == famDen) == (Q == target), f"{tag}:oddEq-equiv")
            if rational:
                check((sig1 + sig2 == 1) == (famNum == famDen), f"{tag}:rational-dual")
            if famNum == famDen:
                wits += 1
            c2 = v2(Q)
            if c2 < t:
                under += 1
            elif c2 > t:
                over += 1
            else:
                at += 1
                for s in range(t + 1):
                    check(Q % (1 << s) == 0, f"{tag}:chain-s{s}")
                check(Q % (1 << (t + 1)) != 0, f"{tag}:crest")
                check(Q != target, f"{tag}:at-neq-target")
                kill = None
                for m in PRIMES:
                    if Q % m != target % m:
                        kill = m
                        break
                if kill is None:
                    survivors += 1
                else:
                    spec[kill] = spec.get(kill, 0) + 1
    return dict(pairs=pairs, twins=twins, under=under, at=at, over=over,
                wits=wits, non=non, spec=spec, survivors=survivors)

# ---------- anchor [2,3]+[10,11] from scratch ----------
Wd = {(w[0], w[1]): w for w in build(2)}
wA, wB = Wd[(2, 3)], Wd[(10, 11)]
check(wA[2] == 6 and wA[3] == 5, "E:cell-6-5")
check(wB[2] == 110 and wB[3] == 21, "E:cell-110-21")
check(wA[4] == 1 and wA[5] == 3 and wA[6] == 0 and wA[7] == 5, "E:split-2-3")
check(wB[4] == 1 and wB[5] == 55 and wB[6] == 0 and wB[7] == 21, "E:split-10-11")
check(wA[8] == 1 and wB[8] == 1, "E:towers")
famNumE = 5 * 110 + 21 * 6
famDenE = 6 * 110
QE = 5 * 55 + 21 * 3
tgtE = 2 * (3 * 55)
check(famNumE == 676 and famDenE == 660 and famNumE != famDenE, "E:fam-cell")
check(QE == 338 and tgtE == 330 and QE != tgtE, "E:seam")
check(famNumE == 2 * QE and famDenE == 2 * tgtE, "E:split-ids")
check(QE % 3 == 2 and tgtE % 3 == 0, "E:mod3-kill")
check(QE % 4 == 2 and v2(QE) == 1, "E:crest")
check(676 >> 2 == 169 and 660 >> 2 == 165 and 169 % 2 == 1 and 165 % 2 == 1
      and 169 != 165, "E:odd-parts")
check(Fraction(5, 6) + Fraction(21, 110) == Fraction(169, 165), "E:rational")
print(f"anchor [2,3]+[10,11]: Q=338 target=330 dies at m=3 — verified from scratch")

# ---------- PASS 1: a>=2 census, reproduce every receipt number ----------
W2 = build(2)
check(len(W2) == R_WINDOWS, "count-windows-1711")
partA(W2, "P1")
r1 = sweep(W2, rational=True, tag="P1")
check(r1["twins"] == R_TWINS, f"P1:twins {r1['twins']}")
check(r1["under"] == R_UNDER, f"P1:under {r1['under']}")
check(r1["at"] == R_AT, f"P1:at {r1['at']}")
check(r1["over"] == R_OVER, f"P1:over {r1['over']}")
check(r1["wits"] == 0, "P1:no-witness")
check(r1["survivors"] == 0, "P1:survivors-0")
check(r1["spec"] == R_SPEC, f"P1:spectrum {r1['spec']}")
print(f"PASS1 (a>=2, cap 60): windows {len(W2)}, pairs {r1['pairs']}, "
      f"twins {r1['twins']}, non-twin {r1['non']}, "
      f"under/at/over {r1['under']}/{r1['at']}/{r1['over']}, wits {r1['wits']}, "
      f"survivors {r1['survivors']}")
print(f"PASS1 spectrum: {dict(sorted(r1['spec'].items()))} "
      f"(receipt match: {r1['spec'] == R_SPEC})")

# ---------- PASS 2: a=1 stress (windows battery never touches) ----------
W1 = build(1)
partA(W1, "P2")
r2 = sweep(W1, rational=False, tag="P2")
check(r2["wits"] == 0, "P2:no-witness")
print(f"PASS2 (a>=1 stress): windows {len(W1)}, pairs {r2['pairs']}, "
      f"twins {r2['twins']}, non-twin {r2['non']}, "
      f"under/at/over {r2['under']}/{r2['at']}/{r2['over']}, wits {r2['wits']}, "
      f"survivors {r2['survivors']}")

dt = time.time() - t0
verdict = "DOUBTER ALL GREEN" if fail == 0 else "DOUBTER RED — FAILURES PRESENT"
print(f"\nDOUBTER VERDICT: {verdict} — checks ok={ok} fail={fail} ({dt:.1f}s)")
sys.exit(0 if fail == 0 else 1)
