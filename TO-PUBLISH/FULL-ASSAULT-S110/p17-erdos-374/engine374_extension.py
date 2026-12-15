#!/usr/bin/env python3
# ENGINE SWEEP EXTENSION — ERDŐS #374 (S110): the NEXT Pell-family member beyond 23763.
# Chain (x,s): x²-6s²=-2; family m=3s²; witness (3, m-2); certificate 3!·(m-2)!·m! = (3sx·(m-2)!)².
# New member: s=881 → m=2,328,483 (2,328× beyond the doubter census window, 98× beyond 23763).
# Method: Legendre valuation parity over ALL primes ≤ m — shares no arithmetic with the
# synthesizer's big-int factorial certificates (independent cross-check at 243 and 23763).
import sys
from math import isqrt

RESULTS = []
def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))

# ---- EXT-1: Pell chain recurrence, 10 members ----
S = [1, 9]; X = [2, 22]
for _ in range(8):
    S.append(10*S[-1] - S[-2]); X.append(10*X[-1] - X[-2])
check("EXT1_pell_chain_x2_minus_6s2_eq_minus2_10_members",
      all(x*x - 6*s*s == -2 for x, s in zip(X, S)),
      f"s = {S}")

# ---- EXT-2: exhaustive scan doubled 5e5 → 1e6; captures the 8th source 854569 ----
found = [s for s in range(1, 1000001) if isqrt(6*s*s - 2)**2 == 6*s*s - 2]
check("EXT2_exhaustive_scan_1e6_doubled_horizon", found == S[:len(found)],
      f"E3-source s-values = {found} (battery horizon 5e5 stopped at 86329)")

# ---- EXT-3: reduced certificate identity 6(m-1)·m = (3sx)², all members ≤ 1e6-source ----
quartet = [(s, isqrt(6*s*s - 2)) for s in found]
check("EXT3_reduced_identity_6m1m_eq_3sx_squared",
      all(6*(3*s*s - 1)*(3*s*s) == (3*s*x)**2 for s, x in quartet),
      f"verified for s ∈ {found}; m=3s² up to 3·854569² ≈ 2.19e12")

# ---- EXT-4: full Legendre-parity perfect-square certificate (no factorials) ----
def legendre(n, p):
    t = 0; q = p
    while q <= n:
        t += n // q; q *= p
    return t

def square_certificate(m):
    """3!·(m-2)!·m! is a perfect square ⟺ every prime valuation even (pure Legendre)."""
    b = bytearray([1])*(m+1); b[0:2] = b"\x00\x00"
    for i in range(2, isqrt(m)+1):
        if b[i]:
            b[i*i::i] = bytearray(len(b[i*i::i]))
    primes_m = [p for p in range(2, m+1) if b[p]]
    for p in primes_m:
        if (legendre(3, p) + legendre(m-2, p) + legendre(m, p)) & 1:
            return False, p, primes_m
    return True, None, primes_m

NEWM = 3*881*881   # 2,328,483
for m in (243, 23763, NEWM):
    ok, bad, _ = square_certificate(m)
    tag = ("cross-check vs big-int battery cert" if m != NEWM
           else f"NEW MEMBER s=881: F(m) ≤ 3, m non-square (isqrt {isqrt(NEWM)})"
                f" → family D₃ 4th, 2328× beyond doubter window")
    check(f"EXT4_parity_square_certificate_3!_m2!_m!_m{m}", ok,
          (f"first odd-valuation prime {bad}" if bad else tag))

# ---- EXT-5: SSL laws at the new member m=2,328,483, witness (3, m-2) ----
_, _, primes_m = square_certificate(NEWM)
b = NEWM // 2
top = [p for p in primes_m if b < p <= NEWM]
ssl1 = all(3 < p <= NEWM - 2 for p in top) and max(top) <= NEWM - 2
ssl2 = all((3//p + (NEWM - 2)//p) % 2 == 1
           for p in primes_m if p <= NEWM and p*p > NEWM and (NEWM // p) % 2 == 1)
check("EXT5_SSL_laws_m2328483", ssl1 and ssl2,
      f"SSL-1 top-band pinning ({len(top)} primes in (m/2,m], max {max(top)} ≤ m-2); "
      f"SSL-2 odd-band parity rung clean")

n_fail = sum(1 for _, ok in RESULTS if not ok)
print(f"\n=== ENGINE EXTENSION BATTERY: {len(RESULTS)-n_fail}/{len(RESULTS)} PASS ===")
print("ERDOS374_ENGINE_EXTENSION_GREEN" if not n_fail else "EXTENSION FAILURES PRESENT")
sys.exit(1 if n_fail else 0)
