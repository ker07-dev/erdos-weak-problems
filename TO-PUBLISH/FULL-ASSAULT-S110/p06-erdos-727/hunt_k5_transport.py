#!/usr/bin/env python3
"""hunt_k5_transport.py -- the k=5 TRANSPORT FIRING HUNT (long run).

Rides the T-LAW on both banked k=5 witness seeds (252965, 347849):
N = seed + t*L, L = lcm(window). Cofactors e_i = 1 + t*L/(seed+i) are
factored (Miller-Rabin + Brent-Pollard); candidates with any cofactor
prime > sqrt(2N) are rejected (unrecoverable -1 at j=1 -- the
sqrt-smooth window law); survivors run the FULL finite certificate at
every new-window prime (old window primes U cofactor primes), dual
method: cascade engine || Legendre digit-sum. A HIT is a k=5 witness at
transport scale (~10^29) -- far beyond every census bank.
"""
import sys, time, os
from math import isqrt, gcd
sys.set_int_max_str_digits(200000)

DEADLINE = time.time() + float(os.environ.get("HUNT_LONG_SECONDS", "1500"))
TMAX = int(os.environ.get("HUNT_TMAX", "3000"))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = open(HERE + "/hunt_k5_transport_output.txt", "w")

def log(s):
    print(s); OUT.write(s + "\n"); OUT.flush()

def s_p(m, p):
    s = 0
    while m: s += m % p; m //= p
    return s
def vp_fact(m, p): return (m - s_p(m, p)) // (p - 1)
def cascade(n, k, q): return (2*n)//q - 2*((n+k)//q)
def delta_cascade(n, k, p):
    d = 0; q = p
    while q <= 2*n: d += cascade(n, k, q); q *= p
    return d
def delta_digitsum(n, k, p):
    return vp_fact(2*n, p) - 2*vp_fact(n+k, p)

SPLIM = 500012
spf = list(range(SPLIM))
for i in range(2, isqrt(SPLIM)+1):
    if spf[i] == i:
        for j in range(i*i, SPLIM, i):
            if spf[j] == j: spf[j] = i

def factor_small(m):
    f = {}
    while m > 1:
        p = spf[m]; c = 0
        while m % p == 0: m //= p; c += 1
        f[p] = f.get(p, 0) + c
    return f

_MR_BASES = [2,3,5,7,11,13,17,19,23,29,31,37]
def is_prime_mr(n):
    if n < 2: return False
    for p in _MR_BASES:
        if n % p == 0: return n == p
    d, s = n-1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in _MR_BASES:
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def _pollard(n):
    if n % 2 == 0: return 2
    if n % 3 == 0: return 3
    for c in range(1, 24):
        x, y, d = 2, 2, 1
        f = lambda v: (v*v + c) % n
        while d == 1:
            x = f(x); y = f(f(y))
            d = gcd(abs(x-y), n)
        if d != n: return d
    return n

def factor_big(n):
    if n == 1: return {}
    stack, out = [n], {}
    guard = 0
    while stack:
        m = stack.pop(); guard += 1
        if guard > 4000: return None
        if is_prime_mr(m): out[m] = out.get(m, 0) + 1; continue
        d = _pollard(m)
        if d == m or d == 1: return None
        stack += [d, m//d]
    return out

def lcm_window(n0):
    fac = {}
    for i in range(1, 6):
        for p, e in factor_small(n0+i).items():
            fac[p] = max(fac.get(p, 0), e)
    L = 1
    for p, e in fac.items(): L *= p**e
    return L, fac

log("=== hunt_k5_transport: the k=5 transport FIRING hunt (long run) ===")
SEEDS = [(252965, lcm_window(252965)), (347849, lcm_window(347849))]
hits, tried, rejects = [], 0, {"bigprime": 0, "abort": 0, "cert": 0}
for (seed, (L, _fac)) in SEEDS:
    t = 0
    while time.time() < DEADLINE and t < TMAX:
        t += 1; tried += 1
        N = seed + t*L
        efac, reject = [], False
        for i in range(1, 6):
            ei = 1 + t*L//(seed+i)
            f = factor_big(ei)
            if f is None: rejects["abort"] += 1; reject = True; break
            if any(p*p > 2*N for p in f):
                rejects["bigprime"] += 1; reject = True; break
            efac.append(f)
        if reject: continue
        wprimes = set()
        for i in range(1, 6):
            wprimes |= set(factor_small(seed+i)) | set(efac[i-1])
        okA = all(delta_cascade(N, 5, p) >= 0 for p in wprimes)
        okB = all(delta_digitsum(N, 5, p) >= 0 for p in wprimes)
        if okA and okB:
            hits.append((seed, t, N, wprimes, efac))
            log(f"*** TRANSPORT HIT: seed {seed}, t={t}, N={N} "
                f"({N.bit_length()} bits), {len(wprimes)} window primes, "
                f"DUAL-CERTIFIED ***")
            for i in range(1, 6):
                log(f"    N+{i} = {N+i} = (seed+{i}) * e_{i}; "
                    f"e_{i} = " + " * ".join(
                        f"{p}^{e}" if e > 1 else f"{p}"
                        for p, e in sorted(efac[i-1].items())))
            prof = {p: delta_cascade(N, 5, p) for p in sorted(wprimes)}
            log(f"    slacks: {prof}")
            log(f"    tight: {sum(1 for v in prof.values() if v == 0)}"
                f"/{len(prof)}")
        else:
            rejects["cert"] += 1
        if tried % 50 == 0:
            log(f"  progress: tried={tried}, hits={len(hits)}, "
                f"rejects={rejects}")
log(f"=== hunt complete: tried {tried} t-values, hits = {len(hits)} "
    f"(rate {len(hits)/max(1,tried):.3%}), rejects={rejects} ===")
OUT.close()
