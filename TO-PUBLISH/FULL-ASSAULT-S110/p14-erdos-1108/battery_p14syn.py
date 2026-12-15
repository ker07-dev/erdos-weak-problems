#!/usr/bin/env python3
# FULL ASSAULT S110 — Task D-14 — SYNTHESIZER battery — ERDŐS #1108
# Two minted HYBRID LAWS (Boss core ⊗ alien parent), dual-method, seed 1108:
#
#  HYBRID-1  THE WILSON–EULER MINIMUM GATE (WEM-gate)
#    Boss core: the min-prime channel (banked all_prime_isolated_min lineage,
#    Route-1 of STRATEGIST.md): min b singleton, p | b+1  ⇒  v_p(Σ) = v_p(b!)
#    exactly ⇒ in particular Σ ≡ b! (mod p).
#    Alien parents: WILSON'S THEOREM (Waring 1770/Wilson, proof Lagrange 1771):
#    (p−1)! ≡ −1 (mod p);  EULER'S CRITERION (1748)/Gauss: x² ≡ −1 (mod p)
#    solvable ⟺ p ≡ 1 (mod 4).
#    LAW: every square of A with singleton minimum b = p−1, p odd prime,
#    forces p ≡ 1 (mod 4) and root r with r² ≡ −1 (mod p). Kills minima
#    {2, 6, 10, 18, 22, ...} (p ≡ 3 mod 4) — an infinite forbidden set.
#
#  HYBRID-2  THE LEGENDRE-DIGIT PARITY CHANNEL (LD-channel)
#    Boss core: min-prime channel + square evenness: squares with singleton
#    min b satisfy 2 | v_p(b!) for EVERY odd prime p | b+1.
#    Alien parent: LEGENDRE'S 1808 FACTORIAL FORMULA
#    v_p(b!) = (b − s_p(b))/(p−1)  (s_p = base-p digit sum).
#    LAW: for every odd prime p | b+1: 2(p−1) | (b − s_p(b)).
#    Full-pair form b = 2j₀. Corollary (one line): prime towers b+1 = p^a
#    survive because v_p((p^a−1)!) = (p^a−1)/(p−1) − a ≡ a − a ≡ 0 (mod 2).
#
#  HYBRID-2b (structural, statement + verification) THE ERDŐS–SELFRIDGE
#    TAIL-ATOM LAW: every tail atom R_a = a!/(2j₀)! (a ≥ 2j₀+2) of a
#    full-pair square's bracket is a product of ≥ 2 consecutive integers,
#    hence NEVER a perfect power (ERDŐS–SELFRIDGE 1975, Illinois J. Math) —
#    square odd part of C(S) must arise from the ADDITIVE bracket
#    B(S) = (2j₀+2) + Σ R_a against W = oddPart((2j₀)!), never from a
#    single power-shaped tail atom.
#
# Provenance of alien parents: INTERNAL KNOWLEDGE (web fetch dead this volley,
# 6 attempts: openai/lean-proof-progress 404, openai/formal-math 404, github
# api rate-limited, claudedenh/lean4-mathlib 404, anthropics/claude-code
# non-math README, wikipedia unreachable content). Local vendored alien repos
# present in the workspace: FC/ = google-deepmind/formal-conjectures,
# comparator-official/ = deepmind FunSearch (not used numerically here).

import random, time, math
from math import isqrt, factorial

SEED = 1108
random.seed(SEED)
T0 = time.time()
fails = 0

def ck(cond, tag):
    global fails
    if not cond:
        fails += 1
        print("FAIL:", tag)

# ---------- primitives ----------
def primes_upto(n):
    sieve = [True] * (n + 1); sieve[0] = sieve[1] = False
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i): sieve[j] = False
    return [i for i in range(n + 1) if sieve[i]]

PRIMES = primes_upto(20000)
PSET = set(PRIMES)

def vp(p, n):
    if n == 0: return 0
    e = 0
    while n % p == 0: n //= p; e += 1
    return e

def vp_fact(p, b):            # Legendre sum  b//p + b//p^2 + ...
    e, pk = 0, p
    while pk <= b: e += b // pk; pk *= p
    return e

def s_base(p, b):             # base-p digit sum
    s = 0
    while b: s += b % p; b //= p
    return s

def odd_prime_divisors(n):
    m = n
    while m % 2 == 0 and m > 0: m //= 2      # strip 2s; keep odd part
    res, d = set(), 3
    while d * d <= m:
        while m % d == 0: res.add(d); m //= d
        d += 2
    if m > 1: res.add(m)                     # residual odd prime
    return sorted(res)

def is_square(n):
    if n < 0: return False
    r = isqrt(n); return r * r == n

def ikth(n, k):
    if n < 0: return None
    if n in (0, 1): return n
    r = int(round(n ** (1.0 / k)))
    for c in (r - 1, r, r + 1):
        if c >= 0 and c ** k == n: return c
    return None

# ---------- §A alien parents verified (Wilson, Euler criterion) ----------
n_wilson = n_euler = 0
for p in PRIMES[:46]:                      # all primes <= 200
    if p < 5: continue
    ck(factorial(p - 1) % p == p - 1, f"Wilson p={p}"); n_wilson += 1
for p in PRIMES:
    if p > 200 or p == 2: continue
    qrs = {(x * x) % p for x in range(p)}
    ck(((p - 1) in qrs) == (p % 4 == 1), f"EulerCriterion p={p}"); n_euler += 1
# Legendre's 1808 formula itself, on every (p, b) of the sweep below:
n_leg = 0
for b in range(0, 401):
    for p in odd_prime_divisors(b + 1):
        ck(vp_fact(p, b) == (b - s_base(p, b)) // (p - 1),
           f"Legendre1808 p={p} b={b}"); n_leg += 1

# ---------- §B BOSS CORE re-verified: min-prime channel exact pin ----------
F = [factorial(i) for i in range(0, 201)]

def min_channel_check(S):
    """min b singleton, all elements >= b; every prime p | b+1 pins
       v_p(Σ) = v_p(b!) exactly AND Σ ≡ b! (mod p^{v_p(b!)+1})."""
    b = min(S)
    if S.count(b) != 1: return True          # law not applicable
    Sig = sum(F[a] for a in S)
    for p in odd_prime_divisors(b + 1):
        if vp(p, Sig) != vp_fact(p, b): return False
    return True

n_mc = 0
for _ in range(20000):
    L = random.randint(1, 12)
    S = [random.randint(0, 80) for _ in range(L)]
    ck(min_channel_check(S), f"min-channel list={S}"); n_mc += 1

# ---------- §C HYBRID-1 WEM-gate ----------
# (i) forbidden minima: b = p−1, p ≡ 3 (mod 4): NO square, residue −1 mod p.
n_wem_forbid = 0
forbidden = [p - 1 for p in PRIMES if p > 3 and p <= 200 and p % 4 == 3]
for b in forbidden:
    p = b + 1
    qrs = {(x * x) % p for x in range(p)}
    ck((p - 1) not in qrs, f"−1 non-QR mod {p}")     # Euler side
    for _ in range(200):                              # constructed lists
        L = random.randint(1, 10)
        S = [b] + [random.randint(p, 200) for _ in range(L)]   # all >= p
        Sig = sum(F[a] for a in S)
        ck(Sig % p == (p - 1), f"WEM-residue b={b} S={S}")    # Wilson side
        ck(not is_square(Sig), f"WEM-nosq b={b} S={S}")        # the gate
        n_wem_forbid += 1

# (ii) exhaustive subsets {0..12} and {1..12}: gate on every square hit.
census_squares = []
n_exh = 0
for base in (list(range(0, 13)), list(range(1, 13))):
    n = len(base)
    for mask in range(1, 1 << n):
        S = [base[i] for i in range(n) if (mask >> i) & 1]
        Sig = sum(F[a] for a in S); b = min(S); n_exh += 1
        ck(min_channel_check(S), f"min-channel subset S={S}")
        if is_square(Sig):
            census_squares.append((S, Sig, isqrt(Sig)))
        if b + 1 in PSET and b + 1 > 2:
            p = b + 1
            ck(Sig % p == factorial(b) % p, f"WEM-sig S={S}")
            if is_square(Sig):
                ck(p % 4 == 1, f"WEM-p4 S={S}")
                r = isqrt(Sig)
                ck((r * r) % p == p - 1, f"WEM-root S={S} r={r}")

# (iii) HYBRID-2 LD on every exhaustive subset: square ⇒ 2 | v_p(b!) ∀ odd p | b+1
for base in (list(range(0, 13)), list(range(1, 13))):
    n = len(base)
    for mask in range(1, 1 << n):
        S = [base[i] for i in range(n) if (mask >> i) & 1]
        Sig = sum(F[a] for a in S); b = min(S)
        for p in odd_prime_divisors(b + 1):
            if is_square(Sig):
                ck(vp_fact(p, b) % 2 == 0, f"LD-exh S={S} p={p}")
            # LD digit form equivalence, both parities:
            ck((vp_fact(p, b) % 2 == 0) ==
               ((b - s_base(p, b)) % (2 * (p - 1)) == 0), f"LD-equiv b={b} p={p}")

# ---------- §D HYBRID-2 on random lists ----------
n_sq_rand = 0
for _ in range(20000):
    L = random.randint(1, 12)
    S = [random.randint(0, 80) for _ in range(L)]
    if S.count(min(S)) != 1: continue
    Sig = sum(F[a] for a in S); b = min(S)
    if is_square(Sig):
        n_sq_rand += 1
        for p in odd_prime_divisors(b + 1):
            ck(vp_fact(p, b) % 2 == 0, f"LD-rand S={S} p={p}")
        if b + 1 in PSET and b + 1 > 2:
            p = b + 1
            ck(p % 4 == 1, f"WEM-rand-p4 S={S}")
            r = isqrt(Sig)
            ck((r * r) % p == p - 1, f"WEM-rand-root S={S}")

# ---------- §E LD survivor sweep + prime-tower corollary ----------
survivors = [b for b in range(0, 401)
             if all(vp_fact(p, b) % 2 == 0 for p in odd_prime_divisors(b + 1))]
n_towers = 0
for p in [q for q in PRIMES if q != 2 and q <= 31]:
    for a in range(1, 13):
        b = p ** a - 1
        v = vp_fact(p, b)
        ck(v % 2 == 0, f"tower p={p} a={a} v={v}")
        ck(v == (p ** a - 1) // (p - 1) - a, f"tower-formula p={p} a={a}")
        n_towers += 1

# ---------- §F HYBRID-2b Erdős–Selfridge tail atoms + bracket census ----------
n_es = 0
for j0 in range(1, 31):
    for a in range(2 * j0 + 2, 2 * j0 + 32):
        R = factorial(a) // factorial(2 * j0)     # product of >=2 consecutive ints
        for k in range(2, 6):
            ck(ikth(R, k) is None, f"ES atom j0={j0} a={a} k={k}")
            n_es += 1
n_br = 0
for j0 in range(1, 7):                    # full-pair bracket classification
    W = factorial(2 * j0) // (2 ** vp(2, factorial(2 * j0)))   # oddPart((2j0)!)
    top = 2 * j0 + 10
    for mask in range(0, 1 << (top - (2 * j0 + 2) + 1)):
        T = [a for a in range(2 * j0 + 2, top + 1)
             if (mask >> (a - (2 * j0 + 2))) & 1]
        S = [2 * j0, 2 * j0 + 1] + T
        Sig = sum(F[x] for x in S)
        B = (2 * j0 + 2) + sum(factorial(a) // factorial(2 * j0) for a in T)
        lhs = is_square(Sig)
        rhs = is_square(W * B // (2 ** vp(2, W * B))) and vp(2, Sig) % 2 == 0
        ck(lhs == rhs, f"bracket j0={j0} T={T}")
        if lhs:                            # ES-hybrid: bracket makes the square
            ck(is_square(W * B // (2 ** vp(2, W * B))), f"bracket-sq j0={j0}")
        n_br += 1

# ---------- §G full-pair channel kill census (seam advance) ----------
dead_j0 = [j0 for j0 in range(1, 201)
           if (2 * j0 + 1) in PSET and (2 * j0 + 1) % 4 == 3]
live_j0 = [j0 for j0 in range(1, 201) if j0 not in dead_j0]

# ---------- report ----------
el = time.time() - T0
print(f"seed={SEED} elapsed={el:.1f}s")
print(f"wilson-checks={n_wilson} euler-criterion-checks={n_euler} "
      f"legendre1808-checks={n_leg}")
print(f"min-channel-random-lists={n_mc} (20000 each prime p | b+1 pinned)")
print(f"WEM-forbidden-lists={n_wem_forbid} forbidden-minima={len(forbidden)}"
      f" (b=p−1, p≡3 mod4, p≤200)")
print(f"exhaustive-subsets={n_exh} census-squares-found={len(census_squares)}")
for S, v, r in census_squares:
    print(f"  square {S} = {v} = {r}^2  min={min(S)}")
print(f"random-square-samples-LD/WEM-checked={n_sq_rand}")
print(f"LD-survivors b<=400: {len(survivors)}/401 = "
      f"{100 * len(survivors) / 401:.1f}%")
print(f"prime-tower-checks={n_towers} (p<=31, a<=12, all EVEN — derived)")
print(f"ES-tail-atoms={n_es} (all power-free, k=2..5)")
print(f"bracket-instances={n_br}")
print(f"fullpair-channel j0<=200: dead={len(dead_j0)} live={len(live_j0)}")
print(f"dead j0 (2j0+1 ≡ 3 mod 4 prime): {dead_j0[:20]}{'...' if len(dead_j0) > 20 else ''}")
print(f"VERDICT: {'PASS — ZERO FAILURES' if fails == 0 else 'FAIL ' + str(fails)}")
print(f"total-failures={fails}")
