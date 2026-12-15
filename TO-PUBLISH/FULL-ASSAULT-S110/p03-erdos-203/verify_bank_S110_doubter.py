#!/usr/bin/env python3
"""
B-03 DOUBTER independent audit -- Erdos #203 seam (large-prime seam, S110 wave).
CONTEXT: the S110 attack dir (ATTACKER.md, kill203_S110.py, verify_bank_S110retry.py,
S110_output.txt, S110retry_receipt.txt, pal_dlog_ext_S110.json, Erdos203CoverS110.lean)
is ABSENT from FULL-ASSAULT-S110. This script audits the verifiable mathematical core
the S110 wave must reproduce, with exact big-int arithmetic (no scan-only claims):

  [A] T17 PALETTE/GCD-FACTOR LAW: palette(N) := prime divisors of gcd(2^N-1, 3^N-1);
      boundary tiers N=1,2 (palettes empty).
      Completeness certificate: strip every scan prime p (p | G iff 2^N=p=1 and
      3^N=p=1 for p>=5) from G; cofactor must be 1, else a prime factor beyond the
      scan limit exists and any "COMPLETE palette" claim is FALSE.
  [B] T16 KILL TIERS: direct big-int budget arithmetic on the banked tier receipts
      (27720 / 83160 / 55440, S107_3 lineage): M_min = room - maxfine; KILLED iff
      M_min > TC(M_min); kill_factor = M_min / TC must equal the claimed rationals
      (27720: 12845/9707).
  [C] COMPLETE palettes + large-prime caps for all six banked kill tiers
      (27720, 83160, 55440, 65520, 110880, 138600): exact counts, max palette prime.
  [D] order-law cross-check: p in palette(N) <=> lcm(ord_p(2), ord_p(3)) | N,
      for N in {6, 12, 60, 2520, 27720} over all primes < 10^4.
"""
import sys
from math import gcd, lcm
from fractions import Fraction
from sympy import sieve, n_order

LIMIT_SMALL = 10**6
LIMIT_BIG = 10**7

def palette_scan(N, limit):
    # p>=5; p | gcd(2^N-1, 3^N-1)  <=>  2^N = 1 = 3^N (mod p)
    return [p for p in sieve.primerange(5, limit)
            if pow(2, N, p) == 1 and pow(3, N, p) == 1]

def audit(N, limit):
    G = gcd(2**N - 1, 3**N - 1)
    pal = palette_scan(N, limit)
    C = G
    for p in pal:
        while C % p == 0:
            C //= p
    return G, pal, C

failures = []

print("=== [A] PALETTE/GCD-FACTOR LAW + boundary tiers (exact) ===")
for N in [1, 2, 3, 6, 12, 60, 120, 360, 2520, 5040, 10080]:
    G, pal, C = audit(N, LIMIT_SMALL)
    tag = "COMPLETE" if C == 1 else "INCOMPLETE(cofactor>1)"
    ps = str(pal) if len(pal) <= 14 else f"{len(pal)} primes, max={pal[-1]}"
    print(f"N={N:6d}: |palette|={len(pal):3d}  {tag:26s} {ps}")
    if N in (1, 2):
        if G != 1 or pal != []:
            failures.append(f"boundary N={N}: palette not empty")
        else:
            print(f"         boundary N={N}: G=1, palette EMPTY  [degenerate tier OK]")
if audit(6, LIMIT_SMALL)[1] != [7]:
    failures.append("N=6 palette != {7} (order-table row 7:6,3,6)")

print()
print("=== [B] T16 KILL TIERS -- direct big-int budget arithmetic ===")
tiers = [
    ("N=27720", 4250,  7920,  Fraction(19414, 7), Fraction(12845, 9707)),
    ("N=83160", 4250,  7920,  Fraction(8990, 3),   Fraction(1101, 899)),
    ("N=55440", 18170, 31680, Fraction(12458, 1),  Fraction(6755, 6229)),
]
for tag, cov, room, TC, kf_claim in tiers:
    M = room - cov
    killed = M > TC
    kf = Fraction(M, 1) / TC
    match = "MATCH" if kf == kf_claim else "MISMATCH"
    print(f"{tag}: M_min={M:6d}  TC={TC}  KILLED={'YES' if killed else 'NO'}  "
          f"kill_factor={kf} ({float(kf):.6f})  claimed={kf_claim} -> {match}")
    if not killed or kf != kf_claim:
        failures.append(f"{tag}: kill arithmetic mismatch")

print()
print("=== [C] COMPLETE palettes + large-prime caps, six banked kill tiers ===")
claims = {27720: 42, 83160: 57, 55440: 55}
for N in (27720, 83160, 55440, 65520, 110880, 138600):
    G, pal, C = audit(N, LIMIT_BIG)
    n = len(pal)
    verdict = "CERTIFIED-COMPLETE" if C == 1 else "CRACK: cofactor > 1 (prime factor > 1e7)"
    cl = f"  claimed {claims[N]}" if N in claims else "  (no S110 claim on file)"
    print(f"N={N:6d}: |palette|={n:3d}{cl}  {verdict}")
    print(f"          max palette prime (large-prime cap) = {pal[-1]}; "
          f"beyond-1e6 primes = {[p for p in pal if p > 10**6]}")
    if N in claims and C == 1 and n != claims[N]:
        failures.append(f"N={N}: complete palette {n} != claimed {claims[N]}")
    if N in claims and C != 1:
        failures.append(f"N={N}: claimed COMPLETE palette but cofactor>1")

print()
print("=== [D] order-law cross-check (lcm(ord2,ord3) | N <=> p | G) ===")
for N in (6, 12, 60, 2520, 27720):
    via_ord = set()
    for p in sieve.primerange(5, 10**4):
        if N % lcm(n_order(2, p), n_order(3, p)) == 0:
            via_ord.add(p)
    via_gcdscan = set(palette_scan(N, 10**4))
    ok = via_ord == via_gcdscan
    print(f"N={N:6d}: order-route {sorted(via_ord)}  ==  gcd-route {sorted(via_gcdscan)}  "
          f"-> {'LAW HOLDS' if ok else 'LAW FAILS'}")
    if not ok:
        failures.append(f"N={N}: order/gcd palette laws disagree")

print()
if failures:
    print("DOUBTER AUDIT FAILURES:")
    for f in failures:
        print("  -", f)
    sys.exit(1)
print("ALL DOUBTER CHECKS PASSED. Core 203 seam arithmetic is exact; "
      "S110 wave artifacts remain ABSENT (see DOUBTER.md).")
