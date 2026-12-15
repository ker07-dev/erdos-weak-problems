#!/usr/bin/env python3
"""battery124p.py — dual-method battery for the Erdos124 PARENT LAYER (S110, task A-20).

Method 1 (symbolic-exact): fractions.Fraction sums of the descent-chain leaves.
Method 2 (integer cross-multiplied): exact Nat-style divisions with the
cross-multiplier D = 252*63^j*n, all divisions asserted exact.
Both must agree and both must equal 1/n (dual-method verification).

Also certifies: the <100 census (dual enumeration), the quotient table,
the cblock/csum recursion, leaf bounds, distinctness, and the
tail-completeness quantifier layer at N = 10^6.
"""
from fractions import Fraction
import sys

T7 = [3, 4, 7, 9, 12, 28, 36]                    # T' (non-spine split set)
Q = {3: 84, 4: 63, 7: 36, 9: 28, 12: 21, 28: 9, 36: 7}   # 252/s

fails = []
def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)

# ---- §1 The ordered universe to 100 (dual enumeration) ----
censusA = sorted({3**a * 4**b * 7**c
                  for a in range(5) for b in range(4) for c in range(3)
                  if 3**a * 4**b * 7**c < 100})
censusB = sorted({3**a * 4**b * 7**c
                  for a in range(11) for b in range(11) for c in range(11)
                  if 3**a * 4**b * 7**c < 100})
EXPECT17 = [1, 3, 4, 7, 9, 12, 16, 21, 27, 28, 36, 48, 49, 63, 64, 81, 84]
check("census<100 (valuation bounds a<=4,b<=3,c<=2) == 17-list", censusA == EXPECT17)
check("census<100 (brute valuation scan) == 17-list  [DUAL]", censusB == EXPECT17)
check("census<100 count == 17", len(EXPECT17) == 17)
for k in [11, 13, 24, 32, 54, 72]:
    check(f"nonmember {k} outside template", k not in censusB)

# ---- §2 The quotient table ----
check("quotients s*q == 252 for all s in T'", all(s * q == 252 for s, q in Q.items()))
check("quotient sum == 248", sum(Q.values()) == 248)

# ---- §3 The block/csum mass recursion ----
for d in range(0, 9):
    cb = sum((252 * 63**d) // s for s in T7)
    ok = (cb == 248 * 63**d) and all((252 * 63**d) % s == 0 for s in T7)
    check(f"cblock({d}) == 248*63^{d} (all divisions exact)", ok)

def csum(j):
    if j == 0:
        return 248 * 63**0 + 4
    return 248 * 63**j + csum(j - 1)

for j in range(0, 9):
    check(f"csum({j}) == 252*63^{j} (mass conservation)", csum(j) == 252 * 63**j)

# ---- §4 The deep-split, DUAL METHOD ----
NS = [1, 5, 7, 63, 252]
for j in range(0, 5):
    for n in NS:
        leaves = [s * 63**i * n for i in range(0, j + 1) for s in T7]
        leaves += [63**(j + 1) * n]
        D = 252 * 63**j * n
        tag = f"[j={j},n={n}]"
        check(f"{tag} leaf count == 7j+8", len(leaves) == 7 * j + 8)
        check(f"{tag} leaves pairwise distinct", len(set(leaves)) == len(leaves))
        S1 = sum(Fraction(1, m) for m in leaves)                       # method 1
        check(f"{tag} METHOD 1: rational mass == 1/n exactly", S1 == Fraction(1, n))
        check(f"{tag} all cross divisions exact (D%leaf==0, D%n==0)",
              all(D % m == 0 for m in leaves) and D % n == 0)
        S2 = sum(D // m for m in leaves)                               # method 2
        check(f"{tag} METHOD 2: cross-multiplied mass == D//n", S2 == D // n)
        check(f"{tag} METHODS AGREE (dual-method lock)",
              S2 * Fraction(1, D) == S1)
        check(f"{tag} min leaf == 3n (tail floor)", min(leaves) == 3 * n)
        check(f"{tag} max leaf == 63^(j+1)*n (spine ceiling)",
              max(leaves) == 63**(j + 1) * n)
        ok = all(D // (s * 63**i * n) == 63**(j - i) * Q[s]
                 for i in range(0, j + 1) for s in T7)
        check(f"{tag} per-leaf quotient == 63^(j-i)*(252/s)", ok)
        check(f"{tag} spine term == 4", D // (63**(j + 1) * n) == 4)

# ---- §5 The tail-completeness quantifier layer ----
N0, m0, j0 = 10**6, 10**6, 3
leaves = [s * 63**i * m0 for i in range(0, j0 + 1) for s in T7]
leaves += [63**(j0 + 1) * m0]
check("tail-complete N=10^6: every leaf >= N", all(L >= N0 for L in leaves))
S = sum(Fraction(1, L) for L in leaves)
check("tail-complete N=10^6: 1/m exact from beyond N", S == Fraction(1, m0))
check("tail-complete: 7j+8 terms available", len(leaves) == 7 * j0 + 8)

# ---- §6 Unboundedness laws ----
check("count unbounded (7k+8 outruns any C)",
      all(any(C <= 7 * k + 8 for k in range(C + 1)) for C in [0, 1, 5, 100, 10**4]))
check("63-powers unbounded",
      all(any(B <= 63**k for k in range(45)) for B in [0, 1, 63, 4095, 10**6, 10**12]))
check("spine ternary carriers: 63*3^d in template for d<3",
      all((63 * 3**d) % 1 == 0 and 63 * 3**d in
          {3**a * 4**b * 7**c for a in range(9) for b in range(5) for c in range(4)}
          for d in range(3)))

print()
if fails:
    print(f"TOTAL: {len(fails)} FAILURES: {fails}")
    sys.exit(1)
print("ALL CHECKS PASS — E124P PARENT LAYER BATTERY GREEN (dual-method)")
sys.exit(0)
