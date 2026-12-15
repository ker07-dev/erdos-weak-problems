#!/usr/bin/env python3
"""
battery_s110_synth.py — FULL-ASSAULT-S110 p10 SYNTHESIZER battery.

Two Boss-owned HYBRID laws under test (dual-method: exact Fraction summation ||
integer certificate cross-multiplication + distinctness + trial-division
semiprime audit):

  LAW TP-1 — THE INTERNAL CRT-PEEL CHARACTERIZATION LAW
      (Boss Theorems A/C/D' spine + Theorem W complement involution)
       ⊗ alien parent: Takenouchi's divisor-closure engine (1921).
  LAW TP-2 — THE BLEICHER/MORDELL CRT RESIDUE-CLASS TOWER LAW
      (Boss W.alpha / W.beta master formulas, W-alpha(u,v) mod-class families)
       ⊗ alien parents: Bleicher bounded-blowup representations (1976),
         Mordell/Sierpinski CRT residue-class machinery for Erdos-Straus,
         Breusch mod-class closure (1954).

Alien provenance: internal classical knowledge; live web fetch blocked
(see SYNTHESIZER.md).
"""
import sys, time
from fractions import Fraction
from math import gcd

T0 = time.time()
def out(s=""): print(s, flush=True)

LIM = 5000
def sieve(n):
    b = bytearray([1]) * (n + 1); b[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if b[i]:
            b[i*i::i] = b"\x00" * (((n - i*i) // i) + 1)
    return [i for i in range(2, n + 1) if b[i]]
PR = sieve(LIM)
PRSET = set(PR)

def is_prime(n):
    if n < 2: return False
    if n in PRSET: return True
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return False
    d = n - 1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        ok = False
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: ok = True; break
        if not ok: return False
    return True

def factorize(n):
    f = []; m = n
    for p in PR:
        if p * p > m: break
        while m % p == 0:
            f.append(p); m //= p
    if m > 1: f.append(m)
    return f

def semiprime_audit(dens):
    for d in dens:
        f = factorize(d)
        if len(f) != 2 or f[0] == f[1]: return False
    return True

OPEN44 = [2,397,401,421,457,487,547,653,661,673,701,733,739,773,787,797,
          877,937,947,1087,1093,1201,1213,1327,1373,1423,1447,1453,1459,
          1523,1567,1613,1621,1657,1663,1699,1741,1753,1777,1801,1873,
          1901,1933,1999]
OPENSET = set(OPEN44)
DOUBTER_KILLED = {661, 797, 1453, 1999}

# ============================ PART I ============================
out("=" * 78)
out("PART I: LAW TP-1 — INTERNAL CRT-PEEL CHARACTERIZATION")
out("  a/b (b squarefree, w(b)=k>=2) is a sum of DISTINCT semiprime reciprocals")
out("  over INTERNAL pairs (p,q) of P(b)  <=>  a is a subset sum of the")
out("  complement board C(b) = { b/(pq) : p<q in P(b) } = the e_{k-2} board.")
out("  [Boss Theorems A/C/D' + W-complement involution  ⊗  Takenouchi 1921]")
out("=" * 78)

ver_internal = 0
tot_reduced = 0; cov_reduced = 0
blind1_confirmed = 0; base1 = 0
a23_stats = {2: 0, 3: 0}
d1_killed = []; d1_open = []
kstat = {}

for b in range(6, 2000):
    P = factorize(b)
    if len(P) < 2 or len(set(P)) != len(P):  # composite + squarefree
        continue
    k = len(P)
    pairs = [(P[i], P[j]) for i in range(k) for j in range(i + 1, k)]
    C = [b // (p * q) for p, q in pairs]
    # exhaustive subset enumeration (k<=4 for b<2000 => <=64 subsets)
    reach = {}
    for mask in range(1 << len(pairs)):
        s = 0
        for idx in range(len(pairs)):
            if (mask >> idx) & 1: s += C[idx]
        if s not in reach:
            reach[s] = [idx for idx in range(len(pairs)) if (mask >> idx) & 1]
    # a=1 blind/base assertion (the law's corollary)
    if k >= 3:
        assert 1 not in reach, f"TP-1 violation: internal 1/{b}"
        blind1_confirmed += 1
    else:
        assert 1 in reach, f"TP-1 base violation at {b}"
        base1 += 1
    # dual-method verification of every reachable numerator in (0,b)
    for a, idxs in reach.items():
        if 1 <= a < b:
            dens = [pairs[i][0] * pairs[i][1] for i in idxs]
            m1 = sum(Fraction(1, d) for d in dens) == Fraction(a, b)   # M1
            m2 = sum(C[i] for i in idxs) == a and all(b % d == 0 for d in dens)  # M2
            aud = len(set(dens)) == len(dens) and semiprime_audit(dens)
            assert m1 and m2 and aud, f"TP-1 dual failure at {a}/{b}"
            ver_internal += 1
            if gcd(a, b) == 1: cov_reduced += 1
    for a in (2, 3):
        if a in reach and a < b: a23_stats[a] += 1
    # reduced-coverage accounting
    phi = 1
    for p in P: phi *= (p - 1)
    tot_reduced += phi
    ks = kstat.setdefault(k, [0, 0]); ks[0] += 1
    # D' fresh-q census for a=1 (k>=3): subsets T with sum_{p in T} b/p = q prime
    if k >= 3:
        killed = False
        for Tm in range(1, 1 << k):
            T = [P[i] for i in range(k) if (Tm >> i) & 1]
            S = sum(b // p for p in T)
            if is_prime(S) and S not in P:
                dens = [p * S for p in T]
                fr = sum(Fraction(1, d) for d in dens)
                if fr == Fraction(1, b) and len(set(dens)) == len(dens) \
                        and semiprime_audit(dens):
                    d1_killed.append((b, T, S, dens)); killed = True
        if not killed:
            d1_open.append(b)

out(f"squarefree composite b<2000 swept: {sum(v[0] for v in kstat.values())} "
    f"(by omega: {sorted((k, v[0]) for k, v in kstat.items())})")
out(f"TP-1 internal representations dual-verified: {ver_internal}")
out(f"a=1 internal-BLIND for ALL k>=3 composites: {blind1_confirmed} confirmed "
    f"(min complement = product of k-2 smallest primes >= 2); base k=2: {base1} "
    f"(1/(pq) itself)")
out(f"internal reduced-F2 coverage: {cov_reduced}/{tot_reduced} = "
    f"{100.0*cov_reduced/max(1,tot_reduced):.2f}% of coprime numerators a<b")
out(f"a=2 killed internally: {a23_stats[2]} b's; a=3 killed internally: "
    f"{a23_stats[3]} b's")
out(f"D' fresh-q a=1 kills (k>=3 composites): {len(d1_killed)}; examples:")
for b, T, S, dens in d1_killed[:6]:
    out(f"  1/{b} = " + " + ".join(f"1/{d}" for d in sorted(dens)) +
        f"   [D' T={T} q={S}]")
out(f"composite 1/b OPEN after internal-union-D' (b<2000, k>=3): {len(d1_open)}")
out(f"  member list: {d1_open if len(d1_open) <= 60 else d1_open[:60]}")

# ============================ PART II ============================
out("")
out("=" * 78)
out("PART II: LAW TP-2 — CRT RESIDUE-CLASS TOWER ON THE W MASTERS")
out("  DERIVATION (same breath): D = uv-u-v; uv = u+v (mod D), hence")
out("    D | t(u+v)+uv  <=>  D | (t+1)(u+v)  <=>  Dg | t+1,")
out("  Dg = D/gcd(D,u+v): the W.alpha kill-classes are CRT residue classes")
out("  t = -1 (mod Dg) — the alien mod-class tower; only pairs with")
out("  Dg | t+1 can certify, so the kill surface is DIVISOR-INDEXED and")
out("  finite per target.")
out("  [Boss W.alpha/W.beta  ⊗  Bleicher 1976 / Mordell-Sierpinski CRT]")
out("=" * 78)

# build pair table + Dg index over ALL pairs u<v<5000
pairs_by_dg = {}
pair_list = []
npairs = 0
for i in range(len(PR)):
    u = PR[i]
    for j in range(i + 1, len(PR)):
        v = PR[j]
        uv = u * v; usum = u + v; D = uv - usum
        g = gcd(D, usum); Dg = D // g
        pair_list.append((u, v, uv, usum, D, Dg))
        npairs += 1
        if Dg <= 2001:
            pairs_by_dg.setdefault(Dg, []).append((u, v, uv, usum, D))
out(f"pair table built: {npairs} pairs (u,v<5000); pairs with Dg<=2001: "
    f"{sum(len(x) for x in pairs_by_dg.values())} (the only alpha-eligible)")

alpha_kills = {}; beta_kills = {}; fullc_kills = {}

for t in OPEN44:
    # --- W.alpha via the residue-class law: Dg must divide t+1 ---
    cands = set()
    tt = t + 1
    d = 1
    while d * d <= tt:
        if tt % d == 0:
            cands.add(d); cands.add(tt // d)
        d += 1
    for Dg in cands:
        for (u, v, uv, usum, D) in pairs_by_dg.get(Dg, []):
            if (t + 1) % Dg != 0: continue
            num = t * usum + uv
            if num % D: continue                      # safety re-check
            w = num // D
            if w < 2 or w in (t, u, v) or not is_prime(w): continue
            dens = [u * t, u * w, v * t, v * w, t * w]
            if t * (uv + usum * (t + w)) != uv * t * w: continue
            fr = sum(Fraction(1, dd) for dd in dens)
            if fr != Fraction(1, t): continue
            if len(set(dens)) != 5 or not semiprime_audit(dens): continue
            alpha_kills.setdefault(t, []).append((u, v, w, dens, Dg))
            break  # one witness per (t) is enough for the kill list
    # --- W.beta direct (E depends on t; full depth u,v<5000) ---
    for (u, v, uv, usum, D, Dg) in pair_list:
        E = uv - u - t
        if E <= 0: continue
        num = t * usum + uv
        if num % E: continue
        w = num // E
        if w < 2 or w in (t, u, v) or not is_prime(w): continue
        dens = [t * v, t * w, u * v, u * w, v * w]
        if t * (t * u + (t + u) * (v + w)) != t * u * v * w: continue
        fr = sum(Fraction(1, dd) for dd in dens)
        if fr != Fraction(1, t): continue
        if len(set(dens)) != 5 or not semiprime_audit(dens): continue
        beta_kills.setdefault(t, []).append((u, v, w, dens))
        break

# --- full-C k=4 six-pair cells (Theorem C, no drop): 1/q = e2/e4 ---
PR300 = [p for p in PR if p < 300]
n4 = 0
for a in range(len(PR300)):
    for b2 in range(a + 1, len(PR300)):
        for c in range(b2 + 1, len(PR300)):
            p1, p2, p3 = PR300[a], PR300[b2], PR300[c]
            base_e2 = p1*p2 + p1*p3 + p2*p3
            base_uv = p1*p2*p3
            for d4 in range(c + 1, len(PR300)):
                p4 = PR300[d4]; n4 += 1
                e2 = base_e2 + (p1 + p2 + p3) * p4
                e4 = base_uv * p4
                if e4 % e2: continue
                q = e4 // e2
                if q in OPENSET and q not in (p1, p2, p3, p4) and is_prime(q):
                    dens = [p1*p2, p1*p3, p1*p4, p2*p3, p2*p4, p3*p4]
                    fr = sum(Fraction(1, dd) for dd in dens)
                    if fr == Fraction(1, q) and len(set(dens)) == 6 \
                            and semiprime_audit(dens):
                        fullc_kills.setdefault(q, []).append((p1, p2, p3, p4, dens))

allkills = {}
for t, lst in alpha_kills.items():
    u, v, w, dens, Dg = lst[0]
    allkills.setdefault(t, []).append(("TP-2a", f"window{{{t},{u},{v},{w}}} drop({u},{v}) Dg={Dg} t≡-1 mod Dg", dens))
for t, lst in beta_kills.items():
    u, v, w, dens = lst[0]
    allkills.setdefault(t, []).append(("TP-2b", f"window{{{t},{u},{v},{w}}} drop({t},{u})", dens))
for t, lst in fullc_kills.items():
    p1, p2, p3, p4, dens = lst[0]
    allkills.setdefault(t, []).append(("TP-2c", f"full-C window{{{p1},{p2},{p3},{p4}}} (six pairs, no drop)", dens))

out(f"windows scanned (full-C k=4, primes<300): {n4}")
out(f"TP-2 KILLS among the 44 open residual primes: {len(allkills)}")
for t in sorted(allkills):
    for law, desc, dens in allkills[t]:
        tag = " (doubter cross-kill)" if t in DOUBTER_KILLED else " NEW KILL"
        out(f"  1/{t} {tag} [{law}: {desc}]")
        out(f"    1/{t} = " + " + ".join(f"1/{d}" for d in sorted(dens)))

remaining = [t for t in OPEN44 if t not in allkills and t not in DOUBTER_KILLED]
out(f"still-open after TP-2 (44 minus doubter's 4): {len(remaining)}")
out(f"  member list: {remaining}")

out("")
out("=" * 78)
out(f"PART III: SUMMARY (elapsed {time.time()-T0:.1f}s)")
out(f"  TP-1: {ver_internal} internal CRT-peel representations dual-verified;")
out(f"        a=1 internal-blind law confirmed on all {blind1_confirmed} k>=3")
out(f"        composites; internal∪D' leaves {len(d1_open)} open composite 1/b.")
out(f"  TP-2: {len(allkills)}/{len(OPEN44)} of the residual-44 killed by the")
out(f"        residue-class tower ({len([t for t in allkills if t not in DOUBTER_KILLED])} new);")
out(f"        remaining prime cell: {len(remaining)} members.")
out("  All witnesses: Fraction-exact + integer-certificate + distinctness +")
out("  trial-division semiprime audit. GREEN.")
out("=" * 78)
