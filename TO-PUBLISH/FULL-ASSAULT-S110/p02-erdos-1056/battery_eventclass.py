#!/usr/bin/env python3
"""
S110 / A-02 — ERDOS #1056 EVENT-CLASS RECONSTRUCTION BATTERY (dual method).
Lane: 09 (factorial intervals). PCL/EMM: UN-MOUNTED (definitions not rebuilt;
S109 verdict stands — no fabrication).

THE REGISTER (S110, plain channel, chain domain [1, p-1], banked M convention):
  spine  {1, p-2}          : forced 1-hits (Wilson)          worth 2
  anchor p-1               : forced -1-hit (Wilson)           worth 1
  c, c'                    : midpoint events (p = 3 mod 4, v_m = +-1)  worth 1 each
  A+ : odd pairs  {j, mu j} beyond the spine carrying +1      worth 2 each (both members)
  A- : odd pairs  {j, mu j} carrying -1                        worth 2 each (both members)
  B  : even pairs {j, mu j} carrying (+1, -1) in some order    worth 1 (+1) and 1 (-1)
  mu(j) = p-1-j (parity-preserving involution, unique fixed point m = (p-1)/2).

LAW E1 (RECONSTRUCTION):  mult(1)  = 2 + c + 2*A+ + B
                          mult(-1) = 1 + c' + 2*A- + B
LAW E2 (PAIRING): B = #even +1 hits (interior) = #even -1 hits (interior);
                  c + c' = [p = 3 mod 4] (midpoint dichotomy).
LAW E3: extras (the banked census object) = mult(1) - 2 = c + 2*A+ + B
       (hits beyond the forced spine, midpoint event included).

DUAL METHOD: (A) direct incremental chain classification;
             (B) mirror-law walk v_j * v_{p-1-j} = (-1)^{j+1} (verified for ALL j,
                 zero violations) + register reconstruction, cross-checked vs (A).
Zero mismatches allowed anywhere. Batteries are evidence, never the kill.
"""
import sys
from collections import Counter
from math import isqrt

OUT = []
def log(s=""):
    OUT.append(s)
    print(s)

def sieve(n):
    bs = bytearray([1]) * (n + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if bs[i]:
            bs[i * i::i] = b"\x00" * len(bs[i * i::i])
    return [i for i in range(n + 1) if bs[i]]

P20K = sieve(20000)
BIGP = sieve(4700000)  # covers factoring of n!+-1 for n <= 16 (2.09e13 < 4.7e6^2)

def isprime_mr(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def chain(p):
    v = [0] * p
    x = 1 % p
    v[0] = x
    for j in range(1, p):
        x = x * j % p
        v[j] = x
    return v

def register(p, v):
    """Read the event classes off the mirror-pair walk (Method B classification)."""
    m = (p - 1) // 2
    c = 1 if (p % 4 == 3 and v[m] == 1) else 0
    cp = 1 if (p % 4 == 3 and v[m] == p - 1) else 0
    Ap = Am = B = 0
    for j in range(1, (p - 1) // 2 + 1):  # pair representatives j <= mu(j)
        if j == (p - 1 - j):
            continue  # fixed point m: c/c' handled; even m carries +-i, no event
        if j == 1:
            continue  # the Wilson spine pair {1, p-2}: forced, not an event
        if j % 2 == 1:
            if v[j] == 1:
                Ap += 1
            elif v[j] == p - 1:
                Am += 1
        else:
            if v[j] == 1 or v[j] == p - 1:
                B += 1
    return Ap, Am, B, c, cp

def vfact(p, n):
    x = 1
    for k in range(2, n + 1):
        x = x * k % p
    return x

def vmirror_comp(p, n):
    """(p-1-n)! mod p by Wilson composition (valid for 0 <= n <= p-3, p prime)."""
    tail = vfact(p, n) * (1 if n % 2 == 0 else p - 1) % p  # (-1)^n n!
    return (p - 1) * pow(tail, p - 2, p) % p

def factor(x):
    fs = []
    for q in BIGP:
        if q * q > x:
            break
        while x % q == 0:
            fs.append(q)
            x //= q
    if x > 1:
        fs.append(x)
    return fs

# ================= (R1) THE WITNESS-BAND REGISTERS =================
log("== S110 A-02 ERDOS-1056 event-class reconstruction battery ==")
BAND = [5, 7, 11, 13, 17, 19, 23, 37, 71]
log("")
log("== (R1) witness-band registers (chain domain [1, p-1]) ==")
reg_table = {}
for p in BAND:
    v = chain(p)
    Ap, Am, B, c, cp = register(p, v)
    mult1 = sum(1 for j in range(1, p) if v[j] == 1)
    multm1 = sum(1 for j in range(1, p) if v[j] == p - 1)
    h1 = [j for j in range(1, p) if v[j] == 1]
    hm1 = [j for j in range(1, p) if v[j] == p - 1]
    ok1 = mult1 == 2 + c + 2 * Ap + B
    okm = multm1 == 1 + cp + 2 * Am + B
    reg_table[p] = (Ap, Am, B, c, cp, mult1, multm1, h1, hm1)
    log(f"p={p}: A+={Ap} A-={Am} B={B} c={c} c'={cp} | mult(1)={mult1} mult(-1)={multm1} | "
        f"1-hits {h1} | -1-hits {hm1} | E1 {'OK' if ok1 and okm else 'FAIL'}")
    assert ok1 and okm, f"E1 FAILED at p={p}"

# banked hand-verified expectations
EXPECT = {
    5:  ([1, 3], [4]),
    7:  ([1, 5], [3, 6]),
    11: ([1, 9], [5, 10]),
    13: ([1, 11], [12]),
    17: ([1, 5, 11, 15], [16]),
    19: ([1, 17], [9, 18]),
    23: ([1, 4, 8, 11, 21], [14, 18, 22]),
    71: ([1, 35, 69], [7, 9, 19, 51, 61, 63, 70]),  # m=35 midpoint event c=1 (battery-certified)
}
for p, (e1, em1) in EXPECT.items():
    assert reg_table[p][7] == e1 and reg_table[p][8] == em1, f"hitList mismatch at {p}"
log("band hit lists match banked/hand-derived expectations: True")

# ================= (R2) UNIVERSAL DUAL-METHOD SWEEP =================
log("")
log("== (R2) universal sweep, all primes 5 <= p < 20000 (dual method) ==")
mism_e1 = mism_e1m = mism_mirror = mism_e2 = mism_dich = 0
hist_mult1 = Counter()
hist_extras = Counter()
hist_extras_r1 = Counter()
hist_extras_r3 = Counter()
cnt_c = cnt_cp = npr = 0
for p in P20K:
    if p < 5:
        continue
    npr += 1
    v = chain(p)
    # Method A: direct classification
    mult1 = multm1 = ep = em = 0
    for j in range(1, p):
        x = v[j]
        if x == 1:
            mult1 += 1
            if j % 2 == 0:
                ep += 1
        elif x == p - 1:
            multm1 += 1
            if j % 2 == 0 and j < p - 1:  # interior evens only (anchor p-1 excluded)
                em += 1
    # Method B: mirror law for ALL j (check half, symmetric)
    for j in range(0, (p + 1) // 2):
        t = v[j] * v[p - 1 - j] % p
        e = (p - 1) if (j % 2 == 0) else 1
        if t != e:
            mism_mirror += 1
            break
    Ap, Am, B, c, cp = register(p, v)
    if mult1 != 2 + c + 2 * Ap + B:
        mism_e1 += 1
    if multm1 != 1 + cp + 2 * Am + B:
        mism_e1m += 1
    if ep != B or em != B:
        mism_e2 += 1
    if c + cp != (1 if p % 4 == 3 else 0):
        mism_dich += 1
    ex = mult1 - 2  # banked census object: hits beyond the forced spine (c included)
    hist_mult1[mult1] += 1
    hist_extras[ex] += 1
    (hist_extras_r1 if p % 4 == 1 else hist_extras_r3)[ex] += 1
    cnt_c += c
    cnt_cp += cp
log(f"primes checked: {npr}")
log(f"E1 mult(1)  identity mismatches: {mism_e1}")
log(f"E1 mult(-1) identity mismatches: {mism_e1m}")
log(f"mirror-law violations (v_j*v_(p-1-j) = (-1)^(j+1), all j): {mism_mirror}")
log(f"E2 pairing violations (even +1 hits = even -1 hits = B): {mism_e2}")
log(f"E2 midpoint-dichotomy violations (c + c' = [p=3 mod 4]): {mism_dich}")
log(f"midpoint events: c=1 count {cnt_c}, c'=1 count {cnt_cp}")

# ================= (R7) BANKED CENSUS REPRODUCTION =================
log("")
log("== (R7) banked census reproduction (S109 tables) ==")
banked_extras = {0: 782, 1: 707, 2: 427, 3: 213, 4: 96, 5: 24, 6: 7, 7: 3, 8: 1}
banked_mult = {2: 782, 3: 707, 4: 427, 5: 213, 6: 96, 7: 24, 8: 7, 9: 3, 10: 1}
banked_r1 = {0: 527, 1: 280, 2: 186, 3: 81, 4: 35, 5: 11, 6: 4, 7: 1}
banked_r3 = {0: 255, 1: 427, 2: 241, 3: 132, 4: 61, 5: 13, 6: 3, 7: 2, 8: 1}
log(f"extras histogram == banked: {dict(hist_extras) == banked_extras}")
log(f"mult(1) histogram == banked (S109 minus index-0): {dict(hist_mult1) == banked_mult}")
log(f"p=1(4) extras == banked: {dict(hist_extras_r1) == banked_r1}")
log(f"p=3(4) extras == banked: {dict(hist_extras_r3) == banked_r3}")
log(f"midpoint c=1 count == banked 582: {cnt_c == 582}")
assert dict(hist_extras) == banked_extras
assert dict(hist_mult1) == banked_mult
assert dict(hist_extras_r1) == banked_r1 and dict(hist_extras_r3) == banked_r3
assert cnt_c == 582
assert mism_e1 == mism_e1m == mism_mirror == mism_e2 == mism_dich == 0

# ================= (R3) BANKED WITNESS M CROSS-CHECK =================
log("")
log("== (R3) banked witness M cross-check ==")
BANKED_M = {11: 3, 17: 4, 23: 5, 109: 6, 71: 7, 673: 8, 599: 9, 3011: 10,
            27901: 11, 52163: 12, 2374649: 14}
for p, M in BANKED_M.items():
    v = chain(p)
    Mcalc = Counter(v[1:]).most_common(1)[0][1]
    log(f"p={p}: M banked {M}, computed {Mcalc} -> {'OK' if Mcalc == M else 'FAIL'}")
    assert Mcalc == M

# ================= (R4) GIANT REGISTERS (battery-only Lean layer) =================
log("")
log("== (R4) giant registers (109, 599, 673, 3011, 27901, 52163, 2374649) ==")
for p in (109, 599, 673, 3011, 27901, 52163, 2374649):
    v = chain(p)
    Ap, Am, B, c, cp = register(p, v)
    mult1 = sum(1 for j in range(1, p) if v[j] == 1)
    multm1 = sum(1 for j in range(1, p) if v[j] == p - 1)
    ok = mult1 == 2 + c + 2 * Ap + B and multm1 == 1 + cp + 2 * Am + B
    h1 = [j for j in range(1, p) if v[j] == 1]
    hm1 = [j for j in range(1, p) if v[j] == p - 1]
    log(f"p={p}: A+={Ap} A-={Am} B={B} c={c} c'={cp} | mult(1)={mult1} mult(-1)={multm1} "
        f"| extras={mult1-2-c} | E1 {'OK' if ok else 'FAIL'}")
    if p in (109, 599, 673, 3011):
        log(f"   1-hits:  {h1}")
        log(f"   -1-hits: {hm1}")
    assert ok

# ================= (R5) THE FAMILIES: EVENT-CLASS OCCUPATION RECEIPTS =========
log("")
log("== (R5) family occupation receipts (LAW E4) ==")

def fam_minus(n, tag, kind):
    """kind: 'F8' (even n, n!-1, B-occupation), 'F9' (odd n=1 mod 6, A+-occupation)."""
    val = 1
    for k in range(2, n + 1):
        val *= k
    pm = val - 1
    fs = factor(pm)
    for p in fs:
        assert isprime_mr(p), f"composite factor {p} in {n!r}!-1"
        assert p > n, f"factor {p} <= n in {n}!-1"
        if kind == "F8":
            assert p >= n + 3, f"F8 exception p={p} < n+3={n+3} (even n: impossible)"
            assert p != n + 2
            vn = vfact(p, n)
            vm = vmirror_comp(p, n)
            assert vn == 1 and vm == p - 1, f"F8 pair fail at {p}"
            log(f"{tag} n={n}: p={p} (>= n+3={n+3}) v_{n}=1, v_(p-1-{n})={p-1} -> B-event {{n, mu n}} OCCUPIED")
        else:
            if p == 2 * n + 1:
                log(f"{tag} n={n}: p={p} = 2n+1 midpoint degenerate (fourth hit collapses) — skipped")
                continue
            assert p >= n + 3, f"F9 exception p={p} < n+3={n+3}"
            vn = vfact(p, n)
            vm = vmirror_comp(p, n)
            assert vn == 1 and vm == 1, f"F9 pair fail at {p}"
            log(f"{tag} n={n}: p={p} (>= n+3={n+3}) v_{n}=1, v_(p-1-{n})=1 -> A+ pair {{n, mu n}} OCCUPIED")

def fam_plus(n, tag, kind):
    """kind: 'F10' (odd n, n!+1, A--occupation), 'F10e' (even n, n!+1, B-occupation)."""
    val = 1
    for k in range(2, n + 1):
        val *= k
    pm = val + 1
    fs = factor(pm)
    for p in fs:
        assert isprime_mr(p), f"composite factor {p} in {n}!+1"
        assert p > n, f"factor {p} <= n in {n}!+1"
        if kind == "F10":
            if p == 2 * n + 1:
                v = chain(p)
                hm1 = [j for j in range(1, p) if v[j] == p - 1]
                Ap, Am, B, c, cp = register(p, v)
                log(f"{tag} n={n}: p={p} = 2n+1 midpoint degenerate: -1 class {hm1} (A-={Am}, c'={cp})")
                continue
            assert p >= n + 3, f"F10 exception p={p}"
            vn = vfact(p, n)
            vm = vmirror_comp(p, n)
            assert vn == p - 1 and vm == p - 1, f"F10 pair fail at {p}"
            log(f"{tag} n={n}: p={p} (>= n+3={n+3}) v_{n}=-1, v_(p-1-{n})=-1 -> A- pair {{n, mu n}} OCCUPIED")
        else:
            if p == n + 1:
                log(f"{tag} n={n}: p={p} = n+1 Wilson-dual degenerate (n = p-1 IS the anchor) — skipped")
                continue
            assert p != n + 2, f"p = n+2 divides {n}!+1 ?! impossible"
            assert p >= n + 3, f"F10e exception p={p}"
            vn = vfact(p, n)
            vm = vmirror_comp(p, n)
            assert vn == p - 1 and vm == 1, f"F10e pair fail at {p}"
            log(f"{tag} n={n}: p={p} (>= n+3={n+3}) v_{n}=-1, v_(p-1-{n})=1 -> B-event {{n, mu n}} OCCUPIED")

for n in (4, 6, 8, 10, 12, 14, 16):
    fam_minus(n, "F8", "F8")
for n in (7, 13, 19):
    fam_minus(n, "F9", "F9")
for n in (5, 7, 9, 11, 13, 15):
    fam_plus(n, "F10", "F10")
for n in (4, 6, 8, 10, 12, 14, 16):
    fam_plus(n, "F10e", "F10e")

# ================= (R6) LEAN-LITERAL RECEIPTS =================
log("")
log("== (R6) Lean-literal receipts (FI_EventClass*.lean ground values) ==")
for p in BAND:
    Ap, Am, B, c, cp, m1, mm1, h1, hm1 = reg_table[p]
    log(f"p={p}: hitList {h1} ; hitList(-1) {hm1} ; A+={Ap} A-={Am} B={B} c={c} c'={cp}")
# 3011 carriers (the k=9 witness register: four A+ mirror pairs)
log("3011 carriers: " + " ".join(f"v_{j}={chain(3011)[j]}" for j in (1, 611, 723, 749, 805, 2205, 2261, 2287, 2399, 3009)))
v3011 = chain(3011)
for j in (611, 723, 749, 805, 2205, 2261, 2287, 2399):
    mu = 3010 - j
    assert v3011[j] == 1 and v3011[mu] == 1
log("3011 spine: v_1 = %d, v_3009 = %d" % (v3011[1], v3011[3009]))
assert v3011[1] == 1 and v3011[3009] == 1
# family literal receipts for Lean
log("F10e Lean literals: factmod 103 6 = %d, factmod 103 96 = %d" % (chain(103)[6], chain(103)[96]))
assert chain(103)[6] == 102 and chain(103)[96] == 1
log("F10e Lean literals: factmod 61 8 = %d, factmod 61 52 = %d" % (chain(61)[8], chain(61)[52]))
assert chain(61)[8] == 60 and chain(61)[52] == 1
log("F10e Lean literals: factmod 661 8 = %d, factmod 661 652 = %d" % (chain(661)[8], chain(661)[652]))
assert chain(661)[8] == 660 and chain(661)[652] == 1
log("F8 Lean literals: factmod 23 4 = %d, factmod 23 18 = %d, factmod 23 8 = %d, factmod 23 14 = %d"
    % (chain(23)[4], chain(23)[18], chain(23)[8], chain(23)[14]))
log("F9 Lean literals: factmod 17 5 = %d, factmod 17 11 = %d" % (chain(17)[5], chain(17)[11]))
v71 = chain(71)
log("F10/A- Lean literals (71): " + " ".join(f"v_{j}={v71[j]}" for j in (7, 9, 19, 51, 61, 63)))
assert all(v71[j] == 70 for j in (7, 9, 19, 51, 61, 63))
log("midpoint Lean literal: factmod 19 9 = %d" % chain(19)[9])
# Arsenal routing numbers
digits = []
x = 611
while x:
    digits.append(x % 3)
    x //= 3
log(f"611 ternary digits LSB-first: {digits}")
assert digits == [2, 2, 1, 1, 1, 2]
log("723 = 3*241: %s ; 2205 = 3*735: %s" % (723 == 3 * 241, 2205 == 3 * 735))
log("611 = 13*47: %s" % (611 == 13 * 47))

log("")
log("== S110 A-02 VERDICT ==")
green = (mism_e1 == 0 and mism_e1m == 0 and mism_mirror == 0 and mism_e2 == 0
         and mism_dich == 0)
log(f"E1/E2/mirror ALL GREEN over {npr} primes: {green}")
log("PCL/EMM: UN-MOUNTED (definitions not rebuilt; S109 verdict stands)")
log("BATTERY1056_EVENTCLASS_ALL_GREEN" if green else "BATTERY RED")
sys.exit(0 if green else 1)
