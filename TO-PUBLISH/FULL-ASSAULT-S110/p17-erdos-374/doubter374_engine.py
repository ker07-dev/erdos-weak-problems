#!/usr/bin/env python3
# B-17 DOUBTER — INDEPENDENT AUDIT ENGINE, ERDŐS #374 D₃/D₄ family volley (S110).
# Shares NO code with battery374_families.py:
#   * masks: direct per-m Legendre parity sums (battery: incremental sigma-XOR rows)
#   * F-classification: position tables + binary search (battery: O(m^2) pair scans)
#   * all family identities re-certified by big-integer factorial arithmetic
# Engine horizon N=1000. Census of F(m) for 2 <= m <= 1000, k=2,3,4.
import math, random
from math import factorial, isqrt
from bisect import bisect_right

N = 1000
FAILS = []
def chk(name, cond, extra=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name}{(' | ' + extra) if extra else ''}")
    if not cond: FAILS.append(name)

# ---------- primes up to N ----------
sv = [True]*(N+1); sv[0] = sv[1] = False
for i in range(2, isqrt(N)+1):
    if sv[i]:
        for j in range(i*i, N+1, i): sv[j] = False
PR = [i for i in range(2, N+1) if sv[i]]
PIDX = {p: i for i, p in enumerate(PR)}

# ---------- mask[m] = parity bitmask of v_p(m!) (direct Legendre) ----------
mask = [0]*(N+1)
for m in range(1, N+1):
    b = 0
    for p in PR:
        if p > m: break
        q = p; e = 0
        while q <= m:
            e ^= (m // q) & 1
            q *= p
        if e: b |= 1 << PIDX[p]
    mask[m] = b

pos_by = {}
for m in range(1, N+1):
    pos_by.setdefault(mask[m], []).append(m)   # ascending by construction
chk("§0 m! is never a square for m>=2 (mask 0 only at m=1; Bertrand shape)", pos_by.get(0) == [1])

# ---------- validation: parity engine vs big-integer arithmetic ----------
random.seed(202602374)
ok = True
for _ in range(400):
    m = random.randint(3, 150)
    b = random.randint(2, m-1)
    a = random.randint(1, b-1)
    par = (mask[a] ^ mask[b] ^ mask[m]) == 0
    P = factorial(a) * factorial(b) * factorial(m)
    if par != (isqrt(P)**2 == P):
        ok = False; print("  MISMATCH at", (a, b, m))
chk("§0 parity-mask engine ≡ big-int factorial arithmetic (400 random triples)", ok)

# ---------- F classification ----------
k2 = [False]*(N+1); k3 = [False]*(N+1); k4 = [False]*(N+1)
F = [0]*(N+1)
for m in range(2, N+1):
    k2[m] = pos_by[mask[m]][0] < m
for m in range(3, N+1):
    if k2[m]: continue
    mm = mask[m]; found = False
    for a in range(1, m-1):
        l2 = pos_by.get(mm ^ mask[a])
        if l2 is not None:
            i = bisect_right(l2, a)
            if i < len(l2) and l2[i] < m:
                found = True; break
    k3[m] = found
# k4 sweep (pairs (a,b) inserted when b = c-1, before querying c)
pd = {}
for c in range(3, N+1):
    b0 = c - 1; mb0 = mask[b0]
    for a in range(1, b0):
        v = mask[a] ^ mb0
        if v not in pd: pd[v] = b0
    mc = mask[c]
    for m2 in range(c+1, N+1):
        if not k4[m2] and (mask[m2] ^ mc) in pd:
            k4[m2] = True
for m in range(2, N+1):
    F[m] = 2 if k2[m] else (3 if k3[m] else (4 if k4[m] else 9))

# ---------- §1 D2 = squares ----------
D2 = [m for m in range(2, N+1) if F[m] == 2]
sqs = [t*t for t in range(2, isqrt(N)+1)]
chk("§1 D₂ ∩ [2,1000] == perfect squares exactly (Erdős–Selfridge shape)", D2 == sqs,
    f"|D2|={len(D2)}")
primes_all9 = all(F[p] == 9 for p in PR)
chk("§1 prime-exclusion law shape: every prime <= 1000 has F >= 5 (no D_k)", primes_all9)

# ---------- §2 census vs kernel tables ----------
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
D3_250 = [m for m in range(2, 251) if F[m] == 3]
D4_250 = [m for m in range(2, 251) if F[m] == 4]
chk("§2 independent D₃ census [1,250] == kernel 38-member table (exact set equality)",
    D3_250 == D3_TABLE_250, f"mine={len(D3_250)} kernel={len(D3_TABLE_250)}")
chk("§2 independent D₄ census [1,250] == kernel 96-member table (exact set equality)",
    D4_250 == D4_TABLE_250, f"mine={len(D4_250)} kernel={len(D4_TABLE_250)}")

# ---------- §3 counts + floors (all n, not samples) ----------
cnt3 = [0]*(N+1); cnt4 = [0]*(N+1)
for n in range(1, N+1):
    cnt3[n] = cnt3[n-1] + (1 if F[n] == 3 else 0)
    cnt4[n] = cnt4[n-1] + (1 if F[n] == 4 else 0)
print(f"  counts: |D3∩[1,500]|={cnt3[500]} |D3∩[1,1000]|={cnt3[1000]} "
      f"|D4∩[1,500]|={cnt4[500]} |D4∩[1,1000]|={cnt4[1000]}")
chk("§3 floor |D₃∩[1,n]| >= ⌊√(n/2)⌋-1 for ALL n in [8,1000] (census-verified)",
    all(cnt3[n] >= isqrt(n//2) - 1 for n in range(8, N+1)))
chk("§3 floor |D₄∩[1,n]| >= ⌊√(n/3)⌋-1 for ALL n in [3,1000] (census-verified)",
    all(cnt4[n] >= isqrt(n//3) - 1 for n in range(3, N+1)))
chk("§3 floor margins: D₃ at n=1000 needs 21 has %d; D₄ at n=1000 needs 17 has %d"
    % (isqrt(500)-1, isqrt(1000//3)-1), cnt3[1000] >= 21 and cnt4[1000] >= 17)

# ---------- §4 the seven D3 families: F == 3 exactly + big-int certificates ----------
D3_FAMS = [(2, 2, 2, 2), (3, 6, 6, 1), (6, 5, 60, 2), (5, 30, 60, 1),
           (7, 35, 420, 1), (8, 70, 1680, 1), (10, 7, 5040, 2)]
D4_FAMS = [(2, 3, 3, 6, 2), (2, 5, 15, 60, 1)]
okf = True; tot = 0; members = set()
for (a, u, c, smin) in D3_FAMS:
    s = smin
    while u*s*s <= N:
        m = u*s*s; tot += 1; members.add(m)
        if F[m] != 3:
            okf = False; print(f"  D₃ FAMILY EXCEPTION u={u} s={s} m={m} F={F[m]}")
        P = factorial(a)*factorial(m-1)*factorial(m)
        if isqrt(P)**2 != P:
            okf = False; print(f"  BIG-INT TAIL CERTIFICATE FAIL at m={m}")
        s += 1
chk("§4 all 7-channel D₃ family members <= 1000: F == 3 EXACTLY + big-int tail certificates",
    okf, f"members={tot} distinct={len(members)}")
chk("§4 combined 7-channel count at n=1000 == 69 (receipt claim), channels disjoint",
    tot == 69 and len(members) == 69)

# ---------- §4b the two D4 families: exactness audit (THE CRACK HUNT) ----------
exc3, exc15 = [], []
okd4 = True
for s in range(2, 19):
    m = 3*s*s
    if m > N: break
    P = factorial(2)*factorial(3)*factorial(m-1)*factorial(m)
    if isqrt(P)**2 != P: okd4 = False; print(f"  BIG-INT D₄ CERT FAIL m={m}")
    if F[m] != 4: exc3.append((s, m, F[m]))
for s in range(1, 9):
    m = 15*s*s
    if m > N: break
    P = factorial(2)*factorial(5)*factorial(m-1)*factorial(m)
    if isqrt(P)**2 != P: okd4 = False; print(f"  BIG-INT D₄ CERT FAIL m={m}")
    if F[m] != 4: exc15.append((s, m, F[m]))
print(f"  3s² exactness exceptions (s, m, F): {exc3}")
print(f"  15s² exactness exceptions (s, m, F): {exc15}")
chk("§4b D₄ family big-int tail certificates (3s² s=2..18, 15s² s=1..8, all <= 1000)", okd4)

# ---------- §5 tail identity + count arithmetic (exhaustive) ----------
spots = [2, 5, 30, 100, 299, 300, 2000]
okt = all(factorial(m-1)*factorial(m) == m*factorial(m-1)**2 for m in spots)
chk("§5 tail identity (m-1)!·m! == m·((m-1)!)² (spots up to 2000, big-int)", okt)
okc = True
for n in range(8, 2001):
    c2 = sum(1 for s in range(2, 45) if 2*s*s <= n)
    c3 = sum(1 for s in range(2, 45) if 3*s*s <= n)
    okc &= (c2 == max(isqrt(n//2) - 1, 0)) and (c3 == max(isqrt(n//3) - 1, 0))
chk("§5 count arithmetic #{s>=2: us²<=n} == ⌊√(n/u)⌋-1 for ALL n in [8,2000], u in {2,3}", okc)
ok2s = all(factorial(2)*factorial(2*s*s-1)*factorial(2*s*s) == (2*s*factorial(2*s*s-1))**2
          for s in range(2, 31))
chk("§5 headline identity 2!·(2s²-1)!·(2s²)! == (2s·(2s²-1)!)² for ALL s in [2,30]", ok2s)
const = sum(1/math.sqrt(u) for (_, u, _, _) in D3_FAMS)
chk("§5 asymptotic constant Σ 1/√u = %.4f ≈ 2.41 (claim)" % const, abs(const - 2.4116) < 0.001)

# ---------- §6 spot identities + unexplained kernel members ----------
okau = (all(factorial(a)*u == c*c for (a, u, c, _) in D3_FAMS)
        and factorial(2)*factorial(3)*3 == 36 and factorial(2)*factorial(5)*15 == 3600)
chk("§6 the nine prefix identities a!·u = c² (7 D₃ + 2 D₄ channels)", okau)
okp = all(factorial(2)*factorial(3)*3*s*s == (6*s)**2 and
          factorial(2)*factorial(5)*15*s*s == (60*s)**2 for s in range(1, 51))
chk("§6 2!·3!·3s² = (6s)² and 2!·5!·15s² = (60s)² for all s in [1,50]", okp)
oksp = (factorial(6)*factorial(7)*factorial(10) == factorial(10)**2 and
        factorial(2)*factorial(7)*factorial(8) == (4*factorial(7))**2 and
        factorial(3)*factorial(5)*factorial(6) == factorial(6)**2 and
        factorial(2)*factorial(3)*factorial(11)*factorial(12) == factorial(12)**2 and
        factorial(6)*factorial(19)*factorial(20) == (120*factorial(19))**2 and
        factorial(2)*factorial(31)*factorial(32) == (8*factorial(31))**2)
chk("§6 six spot certificates incl. 6!·7!·10! == (10!)² (the unexplained kernel member 10)", oksp)
unexpl = [10, 77, 126, 176, 221, 231, 243]
chk("§6 the 7 non-family kernel D₃ members all have F == 3 in the independent engine",
    all(F[m] == 3 for m in unexpl))

print()
print("DOUBTER ENGINE:", "ALL_GREEN" if not FAILS else "FAILURES: " + str(FAILS))
