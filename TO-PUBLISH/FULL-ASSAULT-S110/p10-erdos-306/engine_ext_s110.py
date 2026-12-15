#!/usr/bin/env python3
"""
engine_ext_s110.py — FULL-ASSAULT-S110 p10 ENGINE-RUNNER consolidated extension.

TARGET: the attacker battery's 17-open frontier list minus every prime already
killed by an S110 battery (doubter frontier probe: 661, 797, 1453, 1999;
synth TP-2b: 1459) = 12 open frontier primes:
  [397, 457, 773, 787, 1213, 1327, 1447, 1663, 1741, 1753, 1777, 1933]

MISSION: kill >= 1 more frontier prime with the W-laws, at bounds DEEPER than
any S110 battery:
  Stage A  p4-linear certificate, drop pairs < 300, kept c < 6000, p4 <= 1e13
           (S110 bounds were p1<=60..100, p2,p3<=2000, p4<=1e9);
  Stage B  W.alpha residue-class law (Dg | t+1, u,v < 50000 — D-indexed, so the
           kill surface stays finite per target);
  Stage C  W.beta master formula, u,v < 12000, BOTH drop orientations;
  Stage D  p4-linear deeper: drop pairs < 500, c < 6000, p4 <= 1e15;
  Stage E  W-inf 5-window multi-drop, primes < 110, drops of size 1..2.
Every kill dual-method verified (M1 exact Fraction summation == 1/t;
M2 integer certificate cross-multiplication t*A == e_k + window primality +
distinctness). Exit 0 iff >= 1 new frontier kill.
"""
import sys, time
from fractions import Fraction
from math import gcd, isqrt

T0 = time.time()
OUT = []
def say(s=""):
    print(s, flush=True)
    OUT.append(s)

def sieve(n):
    b = bytearray([1]) * (n + 1); b[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if b[i]:
            b[i*i::i] = b"\x00" * (((n - i*i) // i) + 1)
    return [i for i in range(2, n + 1) if b[i]]

PR = sieve(50000)
PRSET = set(PR)
P300 = [p for p in PR if p < 300]
C6000 = [p for p in PR if p < 6000]
P500 = [p for p in PR if p < 500]
P12K = [p for p in PR if p < 12000]
P110 = [p for p in PR if p < 110]

BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
def is_prime(n):
    if n < 2:
        return False
    if n in PRSET:
        return True
    for p in BASES:
        if n % p == 0:
            return False
    d = n - 1; r = 0
    while d % 2 == 0:
        d //= 2; r += 1
    for a in BASES:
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

OPEN12 = [397, 457, 773, 787, 1213, 1327, 1447, 1663, 1741, 1753, 1777, 1933]

def kept_dens(window, drop):
    """Products of the 5 kept pairs (all C(4,2) pairs except the drop pair)."""
    ds = []
    for i in range(4):
        for j in range(i + 1, 4):
            if {window[i], window[j]} == {drop[0], drop[1]}:
                continue
            ds.append(window[i] * window[j])
    return ds

def cert_A(window, drop):
    """A = e2(window) - (product of the two complement primes), independent
    recompute of the certificate summand."""
    e2 = sum(window[i] * window[j] for i in range(4) for j in range(i + 1, 4))
    others = [z for z in window if z not in drop]
    return e2 - others[0] * others[1]

def verify(t, dens, window, drop):
    """Dual-method W-witness verification (4-prime window, one dropped pair)."""
    if len(set(window)) != 4 or len(set(dens)) != 5 or len(dens) != 5:
        return False
    for p in window:
        if not is_prime(p):
            return False
    e4 = 1
    for p in window:
        e4 *= p
    if t * cert_A(window, drop) != e4:          # M2 certificate cross-mult
        return False
    s = Fraction(0)
    for d in dens:
        s += Fraction(1, d)
    return s == Fraction(1, t)                  # M1 exact summation

KILLS = {}
def report(t, law, window, drop):
    dens = sorted(kept_dens(window, drop))
    KILLS[t] = (law, window, drop, dens)
    say(f"FRONTIER KILL 1/{t} [{law}] window={window} drop={drop}")
    say(f"   1/{t} = " + " + ".join(f"1/{d}" for d in dens))
    say(f"   dual-method: cert t*A=e4 cross-mult OK; exact Fraction sum == 1/{t} OK;"
        " window primes prime + distinct OK")

def budget_left():
    return time.time() - T0 < 420

# ===================== STAGE A: p4-linear deep =====================
say("=== STAGE A: p4-linear deep (drop pairs<300, c<6000, p4<=1e13) ===")
CAP_A = 10 ** 13
for t in OPEN12:
    if t in KILLS:
        continue
    hit = None
    for i in range(len(P300)):
        a = P300[i]
        for j in range(i + 1, len(P300)):
            b = P300[j]
            ab = a * b; sab = a + b; tsab = t * sab; tab = t * ab
            for c in C6000:
                if c == a or c == b:
                    continue
                D = ab * c - tsab
                if D <= 0:
                    continue
                num = tab + tsab * c
                if num % D:
                    continue
                d = num // D
                if d < 2 or d > CAP_A or d in (a, b, c) or not is_prime(d):
                    continue
                window = tuple(sorted((a, b, c, d)))
                if verify(t, kept_dens(window, (a, b)), window, (a, b)):
                    hit = (window, (a, b))
                    break
            if hit:
                break
        if hit:
            break
    if hit:
        report(t, "W p4-linear deep", hit[0], hit[1])
    else:
        say(f"   1/{t}: no p4-linear witness in stage-A bounds")
say(f"[stage A elapsed {time.time()-T0:.1f}s; frontier kills so far: {len(KILLS)}]")

# ===================== STAGE B: W.alpha residue-class deep =====================
say("")
say("=== STAGE B: W.alpha deep (residue-class law Dg | t+1, u,v < 50000) ===")
# odd divisors of t+1 (D = uv-u-v is always odd => Dg always odd)
divs = set()
for t in OPEN12:
    n = t + 1
    d = 1
    while d * d <= n:
        if n % d == 0:
            for q in (d, n // d):
                if q % 2 == 1:
                    divs.add(q)
        d += 1
MAXDG = max(divs)
dgt = {}
for t in OPEN12:
    for Dg in divs:
        if (t + 1) % Dg == 0:
            dgt.setdefault(Dg, []).append(t)
say(f"   residue classes in play (odd Dg | t+1): {sorted(divs)}")

npairs = 0
ncand = 0
for i in range(len(PR)):
    u = PR[i]
    for j in range(i + 1, len(PR)):
        v = PR[j]
        usum = u + v; uv = u * v
        D = uv - usum
        if D > MAXDG * usum:        # Dg = D/g >= D/usum > MAXDG: skip
            continue
        npairs += 1
        Dg = D // gcd(D, usum)
        if Dg not in divs:
            continue
        for t in dgt[Dg]:
            if t in KILLS:
                continue
            num = t * usum + uv
            if num % D:
                continue
            w = num // D
            ncand += 1
            if w < 2 or w in (t, u, v) or not is_prime(w):
                continue
            window = tuple(sorted((t, u, v, w)))
            if verify(t, kept_dens(window, (u, v)), window, (u, v)):
                report(t, f"W.alpha deep, Dg={Dg}", window, (u, v))
say(f"   pairs passing the Dg bound: {npairs}; integral w candidates: {ncand}")
say(f"[stage B elapsed {time.time()-T0:.1f}s; frontier kills so far: {len(KILLS)}]")

# ===================== STAGE C: W.beta deep, both orientations =====================
if budget_left():
    say("")
    say("=== STAGE C: W.beta deep (u,v < 12000, both drop orientations) ===")
    for t in OPEN12:
        if t in KILLS or not budget_left():
            continue
        hit = None
        for i in range(len(P12K)):
            u = P12K[i]
            for j in range(i + 1, len(P12K)):
                v = P12K[j]
                uv = u * v; usum = u + v
                num = t * usum + uv
                for (co, E) in ((u, uv - u - t), (v, uv - v - t)):
                    if E <= 0 or num % E:
                        continue
                    w = num // E
                    if w < 2 or w in (t, u, v) or not is_prime(w):
                        continue
                    window = tuple(sorted((t, u, v, w)))
                    drop = (t, co)
                    if verify(t, kept_dens(window, drop), window, drop):
                        hit = (window, drop)
                        break
                if hit:
                    break
            if hit:
                break
        if hit:
            report(t, "W.beta deep", hit[0], hit[1])
        else:
            say(f"   1/{t}: no W.beta witness in stage-C bounds")
    say(f"[stage C elapsed {time.time()-T0:.1f}s; frontier kills so far: {len(KILLS)}]")

# ===================== STAGE D: p4-linear deeper =====================
if budget_left():
    say("")
    say("=== STAGE D: p4-linear deeper (drop pairs<500, c<6000, p4<=1e15) ===")
    CAP_D = 10 ** 15
    for t in OPEN12:
        if t in KILLS or not budget_left():
            continue
        hit = None
        for i in range(len(P500)):
            a = P500[i]
            for j in range(i + 1, len(P500)):
                b = P500[j]
                ab = a * b; sab = a + b; tsab = t * sab; tab = t * ab
                for c in C6000:
                    if c == a or c == b:
                        continue
                    D = ab * c - tsab
                    if D <= 0:
                        continue
                    num = tab + tsab * c
                    if num % D:
                        continue
                    d = num // D
                    if d < 2 or d > CAP_D or d in (a, b, c) or not is_prime(d):
                        continue
                    window = tuple(sorted((a, b, c, d)))
                    if verify(t, kept_dens(window, (a, b)), window, (a, b)):
                        hit = (window, (a, b))
                        break
                if hit:
                    break
            if hit:
                break
        if hit:
            report(t, "W p4-linear deeper", hit[0], hit[1])
        else:
            say(f"   1/{t}: no p4-linear witness in stage-D bounds")
    say(f"[stage D elapsed {time.time()-T0:.1f}s; frontier kills so far: {len(KILLS)}]")

# ===================== STAGE E: W-inf 5-window multi-drop =====================
if not KILLS and budget_left():
    say("")
    say("=== STAGE E: W-inf 5-window multi-drop (primes<110, drops 1..2) ===")
    from itertools import combinations
    for win in combinations(P110, 5):
        e5 = 1
        for p in win:
            e5 *= p
        pairs = list(combinations(win, 2))
        e3 = sum(win[i] * win[j] * win[k]
                 for i in range(3) for j in range(i + 1, 4) for k in range(j + 1, 5))
        comp = {pr: e5 // (pr[0] * pr[1]) for pr in pairs}
        for size in (1, 2):
            for dropset in combinations(pairs, size):
                A = e3 - sum(comp[p] for p in dropset)
                if A <= 0 or A >= e5 or e5 % A:
                    continue
                t = e5 // A
                if t not in OPEN12 or t in KILLS or not is_prime(t):
                    continue
                kept = [p for p in pairs if p not in dropset]
                dens = sorted(a * b for (a, b) in kept)
                s = Fraction(0)
                for d in dens:
                    s += Fraction(1, d)
                if s == Fraction(1, t) and len(set(dens)) == len(dens) \
                        and t * A == e5:
                    KILLS[t] = (f"W-inf 5-window drops={dropset}", win, dropset, dens)
                    say(f"FRONTIER KILL 1/{t} [W-inf, window={win}, drops={dropset}]")
                    say(f"   1/{t} = " + " + ".join(f"1/{d}" for d in dens))
                    say("   dual-method: cert t*A=e5 cross-mult OK;"
                        " exact Fraction sum OK")
    say(f"[stage E elapsed {time.time()-T0:.1f}s; frontier kills so far: {len(KILLS)}]")

# ===================== SUMMARY =====================
say("")
say("=" * 78)
say(f"ENGINE EXTENSION SUMMARY ({time.time()-T0:.1f}s)")
say(f"   targets (12 open frontier primes): {OPEN12}")
say(f"   NEW FRONTIER KILLS: {len(KILLS)} -> {sorted(KILLS)}")
for t in sorted(KILLS):
    law, window, drop, dens = KILLS[t]
    say(f"     1/{t} [{law}] window={window} drop={drop}")
if not KILLS:
    say("   HONEST SCOPE: no kill within these deeper bounds (fix = more depth,")
    say("   not math).")
say("=" * 78)

with open(__file__.replace(".py", "_out.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")
sys.exit(0 if KILLS else 1)
