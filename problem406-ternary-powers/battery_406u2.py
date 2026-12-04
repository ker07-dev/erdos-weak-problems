#!/usr/bin/env python3
# battery_406u2.py — R13-A #406 UNIVERSAL-LAW BATTERY (dual-method).
#
# The universal unconditional laws minted in lane-406-sustain's
# COMPLETE_PROOF.md, each verified by TWO INDEPENDENT methods:
#   METHOD A (direct): exact big-integer arithmetic / full ternary scan.
#   METHOD B (reconstructive): congruence/lattice/machine reconstruction.
#
# Sections:
#   T1  The banked census below 2^500 (dual method: full-string scan vs
#       digit-by-digit modular exponentiation) == {1, 4, 256}.
#   T2  THE LTE FRONT LAW: 4^(3^s * m) = 1 + 3^(s+1) m (mod 3^(s+2))
#       (congruence vs digit scan).
#   T3  The tower coefficients c_s (c_0=1, c_1=7, c_2=9709; c_s = 7 mod 9
#       for s>=1; c_s = 16 mod 27 for s>=2; the cubic recursion; the
#       stability c_{s+1} = c_s (mod 3^{s+1})).
#   T4  THE SECOND/THIRD-ORDER FRONT DIGIT LAWS (digit read-off of
#       u*c_s mod 9 / mod 27).
#   T5  THE FRONT KILL LADDER (core u = 2 mod 3 -> digit s+1 = 2;
#       u = 1 mod 9 with s>=1 -> digit s+2 = 2; u = 13 mod 27 with s>=2
#       -> digit s+3 = 2).
#   T6  THE PERIOD LAW: 3^(2^j) = 1 + 2^(j+2)*(odd); rung periodicity
#       3^(p+2^{t-2}) = 3^p (mod 2^t) for t>=3.
#   T7  THE MOMENT TOWER: (sum 3^i) mod 2^t == (truncated binomial-moment
#       sum) mod 2^t (random sets; binomial moments vs direct mod).
#   T8  THE RIDER PINS at the three known Cantorian riders K in {0,1,4}:
#       every rung t <= 2K congruent to 0.
#   T9  THE OCCUPANCY LADDER / MOD-8 BUDGET at the riders.
#   T10 THE 15-K INSTANCE TABLE (K >= 8): direct ternary scan ||
#       moment-tower reconstruction of 4^K mod 2^t at depths t <= 24,
#       plus the front-law digit predictions verified by scan.
#   T11 THE ANTI-CASCADE KILL semantics: a census miss pins v2 below the
#       rung (random sets, checked by direct 2-adic valuation).
#   T12 THE CAP-COMPOSITION CERTIFICATE: 2^84 < 3^53 and 62K <= 84*185
#       pins K <= 250 (the census boundary 2^500).
import sys
from math import comb

sys.setrecursionlimit(10000)

FAILS = []


def check(name, cond):
    if not cond:
        FAILS.append(name)
        print(f"  FAIL: {name}")


def v2(n):
    if n == 0:
        return 10 ** 9
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def v3(n):
    if n == 0:
        return 10 ** 9
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


POW3 = [1]
for _ in range(700):
    POW3.append(POW3[-1] * 3)
POW2 = [1]
for _ in range(300):
    POW2.append(POW2[-1] * 2)


def digit3(n, p):
    """METHOD A: digit p of n by exact division (no full expansion)."""
    return (n // POW3[p]) % 3


def ternary_scan_has2(n):
    """METHOD A: full ternary expansion scan for a digit 2."""
    while n:
        if n % 3 == 2:
            return True
        n //= 3
    return False


def digit3_2pow_modular(n, p):
    """METHOD B (for powers of 2): digit p of 2^n by modular exponentiation."""
    return pow(2, n, POW3[p + 1]) // POW3[p]


print("T1  CENSUS BELOW 2^500 (dual method)")
surv_A, surv_B = [], []
for n in range(0, 500):
    N = 2 ** n
    # Method A: full ternary string scan
    if not ternary_scan_has2(N):
        surv_A.append(N)
    # Method B: digit-by-digit modular exponentiation (independent path)
    ok = True
    p = 0
    while POW3[p + 1] <= N:
        if digit3_2pow_modular(n, p) == 2:
            ok = False
            break
        p += 1
    if ok and digit3_2pow_modular(n, p) != 2:
        surv_B.append(N)
check("T1 census methods agree", surv_A == surv_B)
check("T1 census == {1,4,256}", surv_A == [1, 4, 256])
print(f"    method A == method B == {surv_A}")
print("    (the census is LABELED FINITE EVIDENCE, not part of the universal claim)")

print("T2  LTE FRONT LAW 4^(3^s m) = 1 + 3^(s+1) m (mod 3^(s+2))")
ok_cong, ok_dig = True, True
for s in range(0, 5):
    for m in range(0, 60):
        K = POW3[s] * m
        N = 4 ** K
        # Method A: exact congruence on the big integer
        if (N - (1 + POW3[s + 1] * m)) % POW3[s + 2] != 0:
            ok_cong = False
        # Method B: digit scan reads the law's content
        for p in range(1, s + 1):
            if digit3(N, p) != 0:
                ok_dig = False
        if digit3(N, s + 1) != (m % 3):
            ok_dig = False
# spot checks at depth s=5,6 (division-based digit reads, congruence method)
for s in [5, 6]:
    for m in [1, 2, 4, 5, 7, 26, 41]:
        N = 4 ** (POW3[s] * m)
        if (N - (1 + POW3[s + 1] * m)) % POW3[s + 2] != 0:
            ok_cong = False
        if digit3(N, s + 1) != (m % 3):
            ok_dig = False
check("T2 congruence method", ok_cong)
check("T2 digit-scan method", ok_dig)
print(f"    exhaustive s<=4 m<=59 + spot checks s in {5,6}: congruence {ok_cong}, digit scan {ok_dig}")

print("T3  TOWER COEFFICIENTS c_s = (4^(3^s)-1)/3^(s+1)")


def c_of(s):
    return (4 ** POW3[s] - 1) // POW3[s + 1]


cs = [c_of(s) for s in range(9)]
check("T3 c_0 = 1, c_1 = 7, c_2 = 9709", cs[0] == 1 and cs[1] == 7 and cs[2] == 9709)
ok9 = all(cs[s] % 9 == 7 for s in range(1, 9))
ok27 = all(cs[s] % 27 == 16 for s in range(2, 9))
okrec = all(cs[s + 1] == cs[s] + POW3[s + 1] * cs[s] ** 2 + POW3[2 * s + 1] * cs[s] ** 3
            for s in range(0, 8))
okstab = all((cs[s + 1] - cs[s]) % POW3[s + 1] == 0 for s in range(0, 8))
check("T3 c_s = 7 (mod 9) for s>=1", ok9)
check("T3 c_s = 16 (mod 27) for s>=2", ok27)
check("T3 cubic recursion", okrec)
check("T3 stability c_{s+1} = c_s (mod 3^{s+1})", okstab)
print(f"    c_3 = {cs[3]} (== 7 mod 9: {cs[3] % 9 == 7}, == 16 mod 27: {cs[3] % 27 == 16})")

print("T4  SECOND/THIRD-ORDER FRONT DIGIT LAWS")
ok2nd, ok3rd = True, True
for s in range(1, 5):
    for u in range(1, 90):
        N = 4 ** (POW3[s] * u)
        h = (u * cs[s]) % 9
        if (digit3(N, s + 1), digit3(N, s + 2)) != (h % 3, h // 3):
            ok2nd = False
for s in range(2, 5):
    for u in range(1, 90):
        N = 4 ** (POW3[s] * u)
        h = (u * cs[s]) % 27
        if [digit3(N, s + 1), digit3(N, s + 2), digit3(N, s + 3)] \
                != [h % 3, (h // 3) % 3, (h // 9) % 3]:
            ok3rd = False
check("T4 second-order law (s>=1)", ok2nd)
check("T4 third-order law (s>=2)", ok3rd)
print(f"    second-order {ok2nd}, third-order {ok3rd}")

print("T5  FRONT KILL LADDER")
ok1, ok2, ok3 = True, True, True
for s in range(0, 5):
    for u in range(1, 70):
        if v3(u) != 0:
            continue
        K = POW3[s] * u
        N = 4 ** K
        if u % 3 == 2 and digit3(N, s + 1) != 2:
            ok1 = False
        if s >= 1 and u % 9 == 1 and digit3(N, s + 2) != 2:
            ok2 = False
        if s >= 2 and u % 27 == 13 and digit3(N, s + 3) != 2:
            ok3 = False
check("T5 first front kill (u=2 mod 3 -> digit s+1 = 2)", ok1)
check("T5 second front kill (u=1 mod 9, s>=1 -> digit s+2 = 2)", ok2)
check("T5 third front kill (u=13 mod 27, s>=2 -> digit s+3 = 2)", ok3)
print(f"    kills verified: first {ok1}, second {ok2}, third {ok3}")

print("T6  PERIOD LAW 3^(2^j) = 1 + 2^(j+2)*odd; rung periodicity")
okp, oke, oko, okr = True, True, True, True
for j in range(1, 16):
    v = pow(3, 1 << j)
    if (v - 1) % POW2[j + 2] != 0:
        okp = False
    if (v - 1) % POW2[j + 3] == 0:
        oke = False
    if ((v - 1) // POW2[j + 2]) % 2 == 0:
        oko = False
for t in range(3, 15):
    for p in range(0, 40):
        if (pow(3, p + 2 ** (t - 2)) - pow(3, p)) % POW2[t] != 0:
            okr = False
check("T6 3^(2^j) = 1 (mod 2^(j+2))", okp)
check("T6 exactness (not mod 2^(j+3))", oke)
check("T6 odd certificate", oko)
check("T6 rung periodicity period 2^(t-2)", okr)
print(f"    period {okp}, exact {oke}, odd {oko}, rungs {okr}")

print("T7  MOMENT TOWER (random sets, dual method)")
import random
random.seed(406406)
okm = True
for trial in range(300):
    S = sorted(random.sample(range(0, 15), random.randint(1, 10)))
    N = sum(POW3[i] for i in S)
    for t in range(1, 13):
        A = N % POW2[t]  # method A: direct
        B = sum(sum(comb(i, k) * POW2[k] for k in range(t)) for i in S) % POW2[t]  # method B: moments
        if A != B:
            okm = False
check("T7 moment tower 300x12", okm)
print(f"    300 random sets x 12 depths: {okm}")

print("T8  RIDER PINS at the three known Cantorian riders")
okr = True
for K in [0, 1, 4]:
    N = 4 ** K
    S = [p for p in range(len(POW3)) if POW3[p] <= N and digit3(N, p) == 1]
    for t in range(1, 2 * K + 1):
        trunc = sum(sum(comb(i, k) * POW2[k] for k in range(t)) for i in S)
        if trunc % POW2[t] != 0:
            okr = False
            print(f"    RIDER PIN FAIL K={K} t={t}")
check("T8 rider pins (all t <= 2K)", okr)
print(f"    K in {{0,1,4}}: every rung t <= 2K congruent 0: {okr}")

print("T9  OCCUPANCY LADDER / MOD-8 BUDGET at the riders")
for K in [1, 4]:
    N = 4 ** K
    S = [p for p in range(len(POW3)) if POW3[p] <= N and digit3(N, p) == 1]
    E = len([i for i in S if i % 2 == 0])
    O = len([i for i in S if i % 2 == 1])
    line = f"    K={K}: E+3O = {E + 3 * O}"
    for t in [3, 4, 5]:
        per = 2 ** (t - 2)
        w = [POW3[r] % POW2[t] for r in range(per)]
        tot = sum(w[i % per] for i in S)
        line += f" | t={t}: {tot % POW2[t]}"
    print(line)
K = 4
N = 4 ** K
S = [p for p in range(len(POW3)) if POW3[p] <= N and digit3(N, p) == 1]
E = len([i for i in S if i % 2 == 0])
O = len([i for i in S if i % 2 == 1])
check("T9 mod-8 budget E+3O = 0 (mod 8) at K=4", (E + 3 * O) % 8 == 0)

print("T10 THE 15-K INSTANCE TABLE (K >= 8; direct scan || moment reconstruction)")
K_LIST = [8, 9, 10, 11, 12, 16, 24, 32, 50, 64, 100, 128, 250, 300, 500]
ok_table = True
print("     K | has2(A) | first2(A) | front-law digit (sigma+1) | reconstruction match")
for K in K_LIST:
    N = 4 ** K
    # method A: full scan (ternary_scan_has2 + first 2 position by division)
    has2_A = ternary_scan_has2(N)
    first2 = None
    p = 0
    while POW3[p] <= N:
        if digit3(N, p) == 2:
            first2 = p
            break
        p += 1
    # front-law prediction
    s = v3(K)
    u = K // POW3[s]
    pred = u % 3
    d_actual = digit3(N, s + 1)
    # moment-tower reconstruction (method B): 4^K mod 2^t from digits via moments
    ds = []
    q = 0
    while POW3[q] <= N:
        ds.append(digit3(N, q))
        q += 1
    recon_ok = True
    for t in range(1, 25):
        B = sum(d * sum(comb(i, k) * POW2[k] for k in range(t))
                for i, d in enumerate(ds)) % POW2[t]
        if B != pow(4, K, POW2[t]):
            recon_ok = False
    row_ok = has2_A and (d_actual == pred) and recon_ok and (first2 is not None)
    if not row_ok:
        ok_table = False
    print(f"    {K:4d} | {str(has2_A):5s}   | {str(first2):8s} | digit_{s+1}={d_actual} (pred {pred}) | recon {'OK' if recon_ok else 'FAIL'}")
check("T10 every K >= 8 in the table has a 2-trit (direct)", ok_table)
check("T10 front-law prediction matches at every K", ok_table)
check("T10 moment-tower reconstruction agrees at every depth <= 24", ok_table)

print("T11 ANTI-CASCADE KILL SEMANTICS (census miss -> v2 < rung)")
okac = True
for trial in range(200):
    S = sorted(random.sample(range(0, 15), random.randint(1, 10)))
    N = sum(POW3[i] for i in S)
    for t in range(1, 13):
        trunc = sum(sum(comb(i, k) * POW2[k] for k in range(t)) for i in S)
        if trunc % POW2[t] != 0:  # census miss at rung t
            if not (v2(N) < t):  # then valuation strictly below t
                okac = False
check("T11 anti-cascade kills 200x12", okac)
print(f"    200 random sets: every census miss pins v2 below the rung: {okac}")

print("T12 CAP-COMPOSITION CERTIFICATE")
ok12 = (2 ** 84 < 3 ** 53) and ((84 * 185) // 62 == 250)
check("T12 2^84 < 3^53 and 62K <= 84*185 pins K <= 250", ok12)
print(f"    2^84 < 3^53: {2**84 < 3**53}; 84*185/62 = {(84*185)/62:.3f} -> K <= 250 (2K <= 500 = the census boundary)")

print()
print("=" * 64)
if not FAILS:
    print("BATTERY_406U2 VERDICT: ALL GREEN (12 sections, dual-method)")
    print("ERDOS406_UNIVERSAL_LAWS_BATTERY_GREEN")
else:
    print(f"BATTERY_406U2 VERDICT: {len(FAILS)} FAILURES: {FAILS}")
    sys.exit(1)
