#!/usr/bin/env python3
# ERDŐS #374 — THE D₃/D₄ INFINITE-FAMILY LAYER: DUAL-METHOD BATTERY (S110).
# Method A: big-integer exact arithmetic (math.factorial / math.isqrt).
# Method B: Legendre parity rows (independent GF(2) engine) + F-classification.
# Cross-checks: the Kernel 33 banked tables (38-member D₃, 96-member D₄ ≤ 250).
import math, sys
from math import factorial, isqrt

RESULTS = []
def check(name, cond):
    RESULTS.append((name, bool(cond)))
    print(f"[{'PASS' if cond else 'FAIL'}] {name}")

# ---- §0 the Kernel 33 banked tables (hardcoded from COMPLETE_PROOF.md §9/§10) ----
D3_TABLE_250 = [6, 8, 10, 18, 20, 24, 28, 30, 32, 35, 45, 50, 54, 63, 70, 72,
                77, 80, 96, 98, 112, 120, 125, 126, 128, 140, 150, 162, 175,
                176, 180, 200, 216, 221, 231, 242, 243, 245]
D4_TABLE_250 = [12, 14, 15, 21, 22, 26, 27, 33, 34, 38, 39, 40, 42, 44, 48,
                51, 52, 55, 56, 57, 60, 62, 66, 68, 75, 76, 78, 82, 84, 85,
                88, 90, 91, 92, 95, 99, 102, 104, 105, 108, 110, 116, 117,
                122, 124, 132, 133, 135, 136, 138, 141, 142, 143, 146, 147,
                148, 152, 153, 154, 155, 156, 160, 164, 165, 168, 170, 171,
                172, 182, 184, 188, 189, 190, 192, 194, 198, 203, 204, 207,
                208, 210, 212, 220, 222, 224, 226, 228, 230, 232, 234, 236,
                240, 244, 246, 248, 250]
d3set, d4set = set(D3_TABLE_250), set(D4_TABLE_250)

# ---- the families: D₃ (a, u, c, smin) with a!·u = c²; D₄ (a, b, u, c, smin) ----
D3_FAMS = [(2, 2, 2, 2), (3, 6, 6, 1), (6, 5, 60, 2), (5, 30, 60, 1),
           (7, 35, 420, 1), (8, 70, 1680, 1), (10, 7, 5040, 2)]
D4_FAMS = [(2, 3, 3, 6, 2), (2, 5, 15, 60, 1)]
CH = [u for (_, u, _, _) in D3_FAMS]

# ---- Method B machinery: Legendre parity rows κ(n) (incremental GF(2) build) ----
N = 400
sieve = [True] * (N + 1); sieve[0] = sieve[1] = False
for i in range(2, isqrt(N) + 1):
    if sieve[i]:
        for j in range(i * i, N + 1, i):
            sieve[j] = False
PRIMES = [i for i in range(2, N + 1) if sieve[i]]
PIDX = {p: k for k, p in enumerate(PRIMES)}

def sigma(n):
    m, bits = n, 0
    for p in PRIMES:
        if p * p > m:
            break
        e = 0
        while m % p == 0:
            m //= p; e ^= 1
        if e:
            bits |= (1 << PIDX[p])
    if m > 1:
        bits |= (1 << PIDX[m])
    return bits

KAPPA = [0] * (N + 1)
for n in range(1, N + 1):
    KAPPA[n] = KAPPA[n - 1] ^ sigma(n)

def sq(x):
    return isqrt(x) ** 2 == x

def has_k2(m):
    return any(KAPPA[t] == KAPPA[m] for t in range(1, m))

def has_k3(m):
    km = KAPPA[m]
    for a in range(2, m - 1):
        ka = KAPPA[a]
        for b in range(a + 1, m):
            if ka ^ KAPPA[b] == km:
                return True
    return False

# ---- §1 family identities, Method A (big integers, u·s² ≤ 250) ----
ok = True; tot = 0
for (a, u, c, smin) in D3_FAMS:
    s = smin
    while u * s * s <= 250:
        m = u * s * s
        ok &= factorial(a) * factorial(m - 1) * factorial(m) == \
              (c * s * factorial(m - 1)) ** 2
        tot += 1; s += 1
check(f"§1 D₃ family identities big-int, all {tot} members ≤ 250 (7 channels)", ok)
ok = True; tot = 0
for (a, b, u, c, smin) in D4_FAMS:
    s = smin
    while u * s * s <= 250:
        m = u * s * s
        ok &= factorial(a) * factorial(b) * factorial(m - 1) * factorial(m) == \
              (c * s * factorial(m - 1)) ** 2
        tot += 1; s += 1
check(f"§1 D₄ family identities big-int, all {tot} members ≤ 250 (3s², 15s²)", ok)

# ---- §2 master tail law identity (algebraic spot certificates) ----
ok = True
for (a, m) in [(2, 8), (3, 6), (6, 20), (10, 28), (5, 30), (7, 35)]:
    ok &= factorial(a) * factorial(m - 1) * factorial(m) == \
          (factorial(a) * m) * factorial(m - 1) ** 2
check("§2 master tail law: a!·(m-1)!·m! == (a!·m)·((m-1)!)² (spot 6)", ok)

# ---- §3 family members ≤ 400: parity certificate + a!·m square + no k=2 ----
okpar = oksqfam = oknk2 = True; nfam = 0
fam_members = {}
for (a, u, c, smin) in D3_FAMS:
    s = smin; ms = []
    while u * s * s <= N:
        m = u * s * s; ms.append(m); nfam += 1
        okpar &= (KAPPA[a] ^ KAPPA[m - 1] ^ KAPPA[m] == 0)
        oksqfam &= sq(factorial(a) * m)
        oknk2 &= (not has_k2(m))
        s += 1
    fam_members[u] = ms
check(f"§3 parity cert κ(a)⊕κ(m-1)⊕κ(m)=0, all {nfam} D₃ family members ≤ 400", okpar)
check("§3 a!·m is a perfect square for every family member (big-int)", oksqfam)
check("§3 no k=2 row-collision for any D₃ family member ≤ 400 (F > 2)", oknk2)

okpar4 = oksq4 = True; nfam4 = 0
for (a, b, u, c, smin) in D4_FAMS:
    s = smin
    while u * s * s <= N:
        m = u * s * s; nfam4 += 1
        okpar4 &= (KAPPA[a] ^ KAPPA[b] ^ KAPPA[m - 1] ^ KAPPA[m] == 0)
        oksq4 &= sq(factorial(a) * factorial(b) * m)
        s += 1
check(f"§3 parity cert κ(a)⊕κ(b)⊕κ(m-1)⊕κ(m)=0, all {nfam4} D₄ members ≤ 400", okpar4)
check("§3 a!·b!·m is a perfect square for every D₄ family member (big-int)", oksq4)

# ---- §4 cross-check against the banked Kernel 33 tables (≤ 250) ----
ok = True; n_in = 0
for u, ms in fam_members.items():
    for m in ms:
        if m <= 250:
            ok &= (m in d3set)
            n_in += 1
check(f"§4 all {n_in} D₃ family members ≤ 250 inside the 38-member kernel D₃ table"
      f" ({n_in}/38 of the table is family-explained)", ok)
ok = True
for (a, b, u, c, smin) in D4_FAMS:
    s = smin
    while u * s * s <= 250:
        m = u * s * s
        ok &= (m in d3set or m in d4set)   # F ≤ 4: D₃ or D₄
        s += 1
check("§4 every D₄ family member ≤ 250 inside the kernel D₃∪D₄ tables (F ≤ 4)", ok)
# exact F for the 3s² family ≤ 250: F=4 exactly except 243 (=3·9², in D₃ table)
exact4 = [m for (a, b, u, c, smin) in [(2, 3, 3, 6, 2)] for s in range(2, 10)
          if (m := 3 * s * s) <= 250]
ok = all((not has_k2(m)) and (has_k3(m) == (m in d3set)) for m in exact4)
check(f"§4 3s² members ≤ 250: k=2 excluded; k=3 exists ⟺ m ∈ kernel D₃ table "
      f"(243 is D₃; {len(exact4) - 1} are F=4 exactly)", ok)

# ---- §5 growth floors (the frozen informal claims) ----
ok = True
for n in [8, 100, 125, 250, 400, 1000, 10000]:
    n2 = len([s for s in range(2, 200) if 2 * s * s <= n])
    ok &= (n2 == max(isqrt(n // 2) - 1, 0))
check("§5 count arithmetic: #{s ≥ 2 : 2s² ≤ n} = ⌊√(n/2)⌋-1 (n up to 10⁴)", ok)
ok = True
for n in [12, 100, 250, 400, 1000, 10000]:
    n3 = len([s for s in range(2, 200) if 3 * s * s <= n])
    ok &= (n3 == max(isqrt(n // 3) - 1, 0))
check("§5 count arithmetic: #{s ≥ 2 : 3s² ≤ n} = ⌊√(n/3)⌋-1 (n up to 10⁴)", ok)
ok = True
for n in [125, 250, 400]:
    cnt = sum(1 for u, ms in fam_members.items() for m in ms if m <= n)
    ok &= (cnt >= isqrt(n // 2) - 1)
check("§5 verified members ≤ 400 already meet the ⌊√(n/2)⌋-1 floor at n ∈ {125,250,400}", ok)
comb = sum(len([s for s in range(smin, 200) if u * s * s <= 1000])
               for (_, u, _, smin) in D3_FAMS)
const = sum(1 / math.sqrt(u) for u in CH)
check(f"§5 combined 7-channel floor at n=1000: {comb} members "
      f"(asymptotic constant Σ 1/√u = {const:.3f}·√n ≈ {const * math.sqrt(1000):.0f})",
      comb == 69)
# channel disjointness (distinct squarefree parts ⇒ disjoint families)
sets = [set(ms) for ms in fam_members.values()]
ok = all(len(sets[i] & sets[j]) == 0 for i in range(len(sets)) for j in range(i + 1, len(sets)))
check("§5 the seven D₃ channels are pairwise disjoint (≤ 400 census)", ok)

# ---- §6 spot certificates (banked + new family samples) ----
spots = [
    ("2!·7!·8! = (4·7!)²  [2s², s=2]", factorial(2) * factorial(7) * factorial(8) == (4 * factorial(7)) ** 2),
    ("3!·5!·6! = (6!)²    [6s², s=1]", factorial(3) * factorial(5) * factorial(6) == factorial(6) ** 2),
    ("2!·3!·11!·12! = (12!)²  [3s²-adjacent, banked]", factorial(2) * factorial(3) * factorial(11) * factorial(12) == factorial(12) ** 2),
    ("6!·19!·20! = (120·19!)²  [5s²-adjacent, banked]", factorial(6) * factorial(19) * factorial(20) == (120 * factorial(19)) ** 2),
    ("2!·31!·32! = (8·31!)²  [2s², s=4]", factorial(2) * factorial(31) * factorial(32) == (8 * factorial(31)) ** 2),
]
for nm, cond in spots:
    check(f"§6 spot {nm}", cond)

fails = [nm for nm, c in RESULTS if not c]
print()
print(f"D3-FAMILIES BATTERY: {len(RESULTS) - len(fails)}/{len(RESULTS)} PASS")
if fails:
    print("FAILS:", fails)
    sys.exit(1)
print("ERDOS374_D3_FAMILIES_BATTERY_GREEN")
