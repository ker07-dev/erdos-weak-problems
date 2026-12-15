#!/usr/bin/env python3
# FULL ASSAULT S110 — p17 — ERDOS #374 — SYNTHESIZER battery (D-17)
# Two hybrid laws: SSL (Sylvester-Saturation Band Law) + PTC (Pell-Tail Cascade Law).
# Independent parity engine (Legendre valuation rows as bitmask ints).
import sys, hashlib
from math import isqrt, factorial

RESULTS = []
def check(name, ok, detail=""):
    RESULTS.append((name, ok, detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))

# ---------------------------------------------------------------- engine
def sieve(n):
    b = bytearray([1])*(n+1); b[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n)+1):
        if b[i]:
            b[i*i::i] = bytearray(len(b[i*i::i]))
    return [i for i in range(2, n+1) if b[i]]

def parity_masks(N):
    """par[x] = bitmask over primes<=N: bit i = v_{p_i}(x!) mod 2 (Legendre rows)."""
    primes = sieve(N); idx = {p: i for i, p in enumerate(primes)}
    par = [0]*(N+1)                       # par[0]=par[1]=0 (0!=1!=1)
    for x in range(2, N+1):
        v = x; m = 0
        while v % 2 == 0: v //= 2; m ^= 1  # v_2 parity toggles per factor
        for d in range(3, isqrt(x)+1, 2):
            while v % d == 0:
                v //= d; m ^= 1 << idx[d]
        if v > 1: m ^= 1 << idx[v]
        par[x] = par[x-1] ^ m
    return par, primes, idx

def witnesses(par, m, amin=1):
    """all (a,b): amin<=a<b<m, par(a!)^par(b!)^par(m!)==0"""
    pos = {}
    for a in range(amin, m):
        pos.setdefault(par[a], []).append(a)
    out = []
    tgt = par[m]
    for b in range(amin+1, m):
        lst = pos.get(par[b] ^ tgt)
        if lst and lst[0] < b:      # minimal a with this parity, a < b
            out.append((lst[0], b))
    return out

def top_band_primes(primes, m):
    """T(m) = {p prime : m/2 < p <= m}"""
    return [p for p in primes if m//2 < p <= m]

def odd_band_primes(primes, m):
    """C(m) = {p <= m : p*p > m and (m//p) % 2 == 1}"""
    return [p for p in primes if p <= m and p*p > m and (m // p) % 2 == 1]

# ---------------------------------------------------------------- LAW 1: SSL
# SSL-1 (top-band saturation): EVERY prime p in (m/2,m] lies in (a,b]; hence
#   b >= P(m) = largest prime <= m  (the b-slot pinning).
# SSL-2 (odd-band parity rung): every prime p with p^2 > m and floor(m/p) ODD
#   satisfies floor(a/p) + floor(b/p) odd.  The (a,b]-form holds iff p > m/2
#   (the battery itself killed the stronger claim at m=35, p=7, a=7, b=34).
N1 = 1200
par, primes, idx = parity_masks(N1)
ssl_ok = ssl_ct = b1_ok = 0
viol = []
for m in range(4, N1+1):
    ws = witnesses(par, m, amin=1)
    for (a, b) in ws:
        ssl_ct += 1
        for p in top_band_primes(primes, m):
            if not (a < p <= b): viol.append((m, a, b, p, 'SSL1'))
        if not b*2 > m: b1_ok -= 1; viol.append((m, a, b, 'B1'))
        for p in odd_band_primes(primes, m):
            if (a//p + b//p) % 2 != 1: viol.append((m, a, b, p, 'SSL2'))
check("SSL_saturation_N1200", not viol and b1_ok == 0,
      f"witness-slots checked={ssl_ct} (a>=1, incl. non-minimal slots)")
# B1 receipt cross-check: 44 three-witness m <= 250 (ATTACKER B-1 receipt, a>=2)
nm250 = 0
for m in range(4, 251):
    if witnesses(par, m, amin=2): nm250 += 1
check("B1_receipt_44_witnesses_le_250", nm250 == 44, f"count(a>=2)={nm250}")
# 23763 engine: witness (3, 23761) is the ONLY one; top-band pinning is TIGHT
N2 = 23763
par2, primes2, _ = parity_masks(N2)
ws2 = witnesses(par2, N2, amin=1)
T2 = top_band_primes(primes2, N2)
sat_tight = all(3 < p <= 23761 for p in T2) and max(T2) == 23761
rung2 = all((3//p + 23761//p) % 2 == 1 for p in odd_band_primes(primes2, N2))
check("SSL_Pell_witness_23763", ws2 == [(3, 23761)] and sat_tight and rung2,
      f"witnesses={ws2}, P(m)={max(T2)}=b tight, top-band primes={len(T2)}, parity rung ok")

# ---------------------------------------------------------------- LAW 2: PTC
# Pell chain x^2-6s^2=-2 by recurrence; exhaustive scan; identities; certificates
S = [1, 9]; X = [2, 22]
for _ in range(8):
    S.append(10*S[-1]-S[-2]); X.append(10*X[-1]-X[-2])
chain_ok = all(x*x - 6*s*s == -2 for x, s in zip(X, S)) and \
           all(S[k+1] == 10*S[k] - S[k-1] for k in range(1, len(S)-1))
check("PTC_pell_chain_x2_minus_6s2_eq_minus2", chain_ok, f"s = {S}")
found = [s for s in range(1, 500001) if isqrt(6*s*s-2)**2 == 6*s*s-2]
check("PTC_exhaustive_scan_5e5", found == S[:len(found)],
      f"m-2-channel exception set = Pell sequence exactly; found {found}")
# tail m-2 rung algebra: a!*(m-2)!*m! = ((m-2)!)^2 * a!*(m-1)*m  (identity, m<=300)
alg_ok = all(factorial(a)*factorial(m-2)*factorial(m) ==
              factorial(m-2)**2 * factorial(a)*(m-1)*m
              for m in range(4, 301) for a in range(1, min(4, m-2)+1))
check("PTC_tail_m2_rung_algebra", alg_ok, "a!*(m-2)!*m! = ((m-2)!)^2 * (a!*(m-1)m), m<=300")
# full big-int witness certificates
c243 = factorial(3)*factorial(241)*factorial(243) == (594*factorial(241))**2
c23763 = factorial(3)*factorial(23761)*factorial(23763) == (58206*factorial(23761))**2
check("PTC_certificate_m243", c243, "3!*241!*243! = (594*241!)^2")
check("PTC_certificate_m23763", c23763, "3!*23761!*23763! = (58206*23761!)^2, 24x beyond doubter window")
# exception censuses (parity engine to 1e4)
par4, primes4, _ = parity_masks(10000)
e3 = sorted(set(s for s in range(2, 58) if witnesses(par4, 3*s*s, amin=2)))
e15 = [s for s in range(1, 26) if witnesses(par4, 15*s*s, amin=2)]
check("PTC_E3_census_le_1e4", e3 == [9], f"E3 = {e3} (243 only; s=89 lands at m=23763>1e4)")
check("PTC_E15_census_le_1e4", e15 == [], f"E15 = {e15} (zero, matches doubter)")
# 15s^2 m-2-channel: no a<=30, s<=300 makes a!*15s^2*(15s^2-1) a square
h15 = [(a, s) for a in range(1, 31) for s in range(1, 301)
       if isqrt((n := factorial(a)*15*s*s*(15*s*s-1)))**2 == n]
check("PTC_15ssq_m2_channel_empty", h15 == [], f"hits={h15}")
# corrected D4 floor: Pell correction term o(sqrt(n)) numerically
def pi3(n):  # #{Pell s : 3s^2 <= n}
    c = 0
    for s in S:
        if 3*s*s <= n: c += 1
    return c
import math
surv = all(pi3(n) <= 2*math.log10(n) and pi3(n)*100 <= isqrt(n//3)
           for n in (10**6, 10**12, 10**18))
check("PTC_D4floor_survives_correction", surv,
      f"Pi3(1e6)={pi3(10**6)}, Pi3(1e12)={pi3(10**12)}, Pi3(1e18)={pi3(10**18)} = O(log n) = o(sqrt n)")

n_fail = sum(1 for _, ok, _ in RESULTS if not ok)
print(f"\n=== SYNTHESIZER BATTERY: {len(RESULTS)-n_fail}/{len(RESULTS)} PASS ===")
sys.exit(1 if n_fail else 0)
