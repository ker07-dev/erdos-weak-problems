#!/usr/bin/env python3
"""
doubter_b10_wdrop.py — B-10 DOUBTER independent audit (ERDOS #306, S110 W-drop window law).

CONTEXT (checked on disk this round): the S110 WAVE-1 artifacts do NOT exist:
  ATTACKER.md, Erdos306WDropS110.lean, battery_s110_wdrop.py, battery_s110_wdrop_out.txt
  — 0/4 present in TO-PUBLISH/FULL-ASSAULT-S110/p10-erdos-306/ (the dir itself was absent).
This script audits the math claims AS STATED in the S110 doubter briefing, with an
independent method (exact Fraction arithmetic + own witness search), so the repair
front knows exactly what is real before re-forging the attack.

Claimed law (THEOREM W): for distinct primes p1,p2,p3,p4 and integer t>0 with
    CERT:  t * (p1*p2 + (p1+p2)*(p3+p4)) == p1*p2*p3*p4
then
    1/t = 1/(p3*p4) + 1/(p1*p3) + 1/(p1*p4) + 1/(p2*p3) + 1/(p2*p4)
(5 kept pairs; the W-drop is the pair (p1,p2)).
Algebraic core: RHS = [p1p2 + (p1+p2)(p3+p4)] / (p1p2p3p4) = A/N; with t*A = N
the RHS is exactly 1/t. The identity is polynomial; the number-theoretic content
is ONLY the existence of integer t (i.e. A | N).

Also audited: 1/337 frontier breach decomposition and cert (exact);
claimed Lean instances t in {13, 37, 61, 73, 97, 2, 337} (own search);
spot-kill of the first 30 of the 164 round-1 residual primes (own search);
the 35-prime honest frontier (own bounded search, B=500 on p1,p2,p3).
"""
from fractions import Fraction
from math import isqrt
import random

# ---------- utilities ----------
def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    return [i for i in range(n + 1) if sieve[i]]

SM = primes_upto(4000)
SMSET = set(SM)

def is_prime(n):
    if n < 2:
        return False
    if n in SMSET:
        return True
    r = isqrt(n)
    for p in SM:
        if p > r:
            break
        if n % p == 0:
            return False
    return True

# 164 round-1 residual primes (source: LAX/lane-306-F2/battery306f2_out.txt line 12)
RESID164 = [2, 13, 37, 53, 61, 67, 73, 89, 97, 109, 113, 127, 151, 157, 173, 181, 193, 229, 233, 241,
    257, 277, 283, 293, 307, 313, 317, 337, 349, 353, 367, 373, 389, 397, 401, 409, 421, 433, 439,
    449, 457, 487, 509, 541, 547, 557, 571, 577, 587, 593, 601, 607, 613, 643, 653, 661, 673, 677,
    683, 701, 709, 727, 733, 739, 751, 757, 761, 769, 773, 787, 797, 811, 823, 829, 853, 877, 907,
    929, 937, 941, 947, 953, 967, 977, 991, 997, 1009, 1013, 1021, 1033, 1051, 1063, 1069, 1087,
    1093, 1097, 1109, 1117, 1129, 1153, 1163, 1181, 1193, 1201, 1213, 1217, 1237, 1249, 1297, 1307,
    1321, 1327, 1361, 1373, 1381, 1409, 1423, 1429, 1433, 1447, 1453, 1459, 1471, 1489, 1493, 1523,
    1531, 1549, 1553, 1567, 1579, 1597, 1601, 1609, 1613, 1621, 1627, 1637, 1657, 1663, 1669, 1693,
    1699, 1709, 1733, 1741, 1747, 1753, 1777, 1783, 1789, 1801, 1831, 1861, 1867, 1873, 1889, 1901,
    1913, 1933, 1973, 1987, 1993, 1999]

# 35-prime honest frontier (source: LAX/lane-306-F2/battery306f2_universal_out.txt line 62)
FRONT35 = [337, 397, 457, 577, 613, 661, 761, 773, 787, 797, 907, 941, 977, 997, 1013, 1021, 1153,
    1181, 1193, 1213, 1237, 1321, 1327, 1361, 1447, 1453, 1459, 1663, 1669, 1741, 1753, 1777, 1933,
    1993, 1999]

assert len(RESID164) == 164, f"residual list corrupt: {len(RESID164)}"
assert len(FRONT35) == 35, f"frontier list corrupt: {len(FRONT35)}"

def w_terms(p1, p2, p3, p4):
    """The 5 kept-pair denominators of THEOREM W (dropped pair = (p1,p2))."""
    return (p3 * p4, p1 * p3, p1 * p4, p2 * p3, p2 * p4)

def w_cert(p1, p2, p3, p4, t):
    A = p1 * p2 + (p1 + p2) * (p3 + p4)
    return t * A == p1 * p2 * p3 * p4

def w_verify(p1, p2, p3, p4, t):
    """Full independent verification of one claimed W witness: primes, distinct
    denominators, exact 5-term sum == 1/t, cert identity by cross-multiplication."""
    if not all(is_prime(x) for x in (p1, p2, p3, p4)):
        return False, "non-prime parameter"
    dens = w_terms(p1, p2, p3, p4)
    if len(set(dens)) != 5:
        return False, "denominators not distinct"
    s = Fraction(0)
    for d in dens:
        s += Fraction(1, d)
    if s != Fraction(1, t):
        return False, "sum mismatch"
    if not w_cert(p1, p2, p3, p4, t):
        return False, "cert mismatch"
    return True, dens

def w_search(t, P, p4_cap=10**7):
    """Independent W witness search for a given t: solve the linear-in-p4 form
    t*(p1p2 + (p1+p2)*(p3+p4)) = p1p2p3p4 for p4 and test primality + exactness."""
    for i in range(len(P)):
        p1 = P[i]
        for j in range(i + 1, len(P)):
            p2 = P[j]
            s12 = p1 + p2
            p1p2 = p1 * p2
            base = t * p1p2
            for k in range(len(P)):
                p3 = P[k]
                if p3 == p1 or p3 == p2:
                    continue
                D = p1p2 * p3 - t * s12
                if D <= 0:
                    continue
                num = base + t * s12 * p3
                if num % D:
                    continue
                p4 = num // D
                if p4 < 2 or p4 > p4_cap:
                    continue
                if not is_prime(p4):
                    continue
                if p4 in (p1, p2, p3):
                    continue
                ok, dens = w_verify(p1, p2, p3, p4, t)
                if ok:
                    return (p1, p2, p3, p4, dens)
    return None

P500 = primes_upto(500)

print("=" * 78)
print("B-10 DOUBTER INDEPENDENT AUDIT — ERDOS #306 — S110 W-DROP WINDOW LAW")
print("=" * 78)

# ---------- PART A: THEOREM W algebraic identity (exact Fraction, random primes) ----------
print("\n=== PART A: THEOREM W identity — exact random-prime Fraction checks ===")
rng = random.Random(110306)
okA = 0
for _ in range(3000):
    p1, p2, p3, p4 = rng.sample(P500[:25], 4)
    A = p1 * p2 + (p1 + p2) * (p3 + p4)
    N = p1 * p2 * p3 * p4
    lhs = Fraction(1, 1)
    # 1/t with t = N/A needs integrality only for the NUMBER-THEORY claim;
    # the IDENTITY itself: sum == A/N unconditionally:
    s = Fraction(0)
    for d in w_terms(p1, p2, p3, p4):
        s += Fraction(1, d)
    if s == Fraction(A, N):
        okA += 1
print(f"PART A: identity sum(5 kept pairs) == A/N exact on {okA}/3000 random prime quadruples "
      f"(algebra: [p1p2 + (p1+p2)(p3+p4)]/(p1p2p3p4); theorem content = A | N only)")

# ---------- PART B: 1/337 frontier breach — exact verification ----------
print("\n=== PART B: 1/337 frontier breach — exact verification ===")
dens337 = [377, 4381, 17173, 38309, 445177]
s = Fraction(0)
for d in dens337:
    s += Fraction(1, d)
b_sum = (s == Fraction(1, 337))
# parametrization recovered independently: (p1,p2,p3,p4) = (29,337,13,1321)
p1, p2, p3, p4 = 29, 337, 13, 1321
okB, dens_rec = w_verify(p1, p2, p3, p4, 337)
cert_ok = (337 * 498017 == 167831729)
A_check = p1 * p2 + (p1 + p2) * (p3 + p4) == 498017
N_check = p1 * p2 * p3 * p4 == 167831729
print(f"1/337 = 1/377+1/4381+1/17173+1/38309+1/445177 exact: {b_sum}")
print(f"independent (p1,p2,p3,p4)=(29,337,13,1321) full verify: {okB}, dens={sorted(dens_rec)}")
print(f"cert 337*498017 == 167831729: {cert_ok}; A==498017: {A_check}; N==167831729: {N_check}")
print(f"all four parameters prime: {[is_prime(x) for x in (29,337,13,1321)]}")

# ---------- PART C: claimed Lean instances — own search ----------
print("\n=== PART C: claimed Lean instances t in {13,37,61,73,97,2,337} — own search (B=500) ===")
for t in [13, 37, 61, 73, 97, 2, 337]:
    wit = w_search(t, P500)
    if wit:
        p1, p2, p3, p4, dens = wit
        print(f"1/{t}: WITNESS (p1,p2,p3,p4)=({p1},{p2},{p3},{p4}) cert-verified, "
              f"max den {max(dens)}: " + " + ".join(f"1/{d}" for d in sorted(dens)))
    else:
        print(f"1/{t}: NO witness with p1,p2,p3 <= 500, p4 <= 1e7 (own bound)")
# F2-banked cross-checks (ties S110 claims to the F2 receipts)
print("\nF2-banked cross-checks (lane-306-F2 battery receipts):")
for t, q, dens_claim in [(13, (3, 5, 13, 17), [39, 51, 65, 85, 221]),
                          (73, (17, 73, 11, 23), [187, 253, 391, 803, 1679])]:
    ok, _ = w_verify(*q, t)
    s = Fraction(0)
    for d in dens_claim:
        s += Fraction(1, d)
    print(f"1/{t}: F2 witness verify={ok}, claimed dens sum exact: {s == Fraction(1, t)}")

# ---------- PART D: spot-kill — first 30 of the 164 round-1 residual primes ----------
print("\n=== PART D: spot-kill of first 30 of 164 residual primes (own search, exact verify) ===")
killed = 0
tested = 0
for t in RESID164[:30]:
    wit = w_search(t, P500)
    tested += 1
    if wit:
        killed += 1
        p1, p2, p3, p4, dens = wit
        print(f"KILL 1/{t}: (p1,p2,p3,p4)=({p1},{p2},{p3},{p4}) max den {max(dens)}")
    else:
        print(f"NO-KILL 1/{t} (bound: p1,p2,p3<=500)")
print(f"PART D: own W-search kills {killed}/{tested} of the residual primes tested")

# ---------- PART E: frontier 35 — own bounded search ----------
print("\n=== PART E: 35-prime honest frontier — own bounded search (p1,p2,p3 <= 500) ===")
fk = 0
for t in FRONT35:
    wit = w_search(t, P500)
    if wit:
        fk += 1
        p1, p2, p3, p4, dens = wit
        print(f"FRONTIER KILL 1/{t}: (p1,p2,p3,p4)=({p1},{p2},{p3},{p4}) max den {max(dens)}")
    else:
        print(f"FRONTIER no-kill 1/{t} (bound p1,p2,p3<=500)")
print(f"PART E: own bounded W-search kills {fk}/35 of the honest frontier")

# ---------- SUMMARY ----------
print("\n=== SUMMARY ===")
print(f"THEOREM W algebra: exact identity ({okA}/3000) — content is A|N integrality only")
print(f"1/337 breach: decomposition exact={b_sum}, parametrization+cert exact={okB and cert_ok and A_check and N_check}")
print(f"instance kills by own search: see PART C lines")
print(f"spot-kill: {killed}/{tested} residual primes; frontier: {fk}/35 (bound p1,p2,p3<=500, p4<=1e7)")
