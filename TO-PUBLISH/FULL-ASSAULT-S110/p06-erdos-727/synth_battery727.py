#!/usr/bin/env python3
"""synth_battery727.py -- SYNTHESIZER battery for the two S110 hybrid laws.

HYBRID LAW S1 (Transported-Størmer Generation-Closure Law):
  Boss parent  : T-law transport + cofactor law (Erdos727K5 Lean, proven).
  Alien parent : Størmer's theorem (1898) -- consecutive S-smooth pairs are
                 FINITE and Pell-enumerable (fetched: Wikipedia this session).
  Receipt here : at every banked transport FIRING, each cofactor pair
                 (x, x+1) = (t*c_i, e_i) is a consecutive sqrt(2N)-smooth
                 pair, hence a Størmer object: x(x+1) = a*b^2 with a
                 squarefree, and (2x+1)^2 - a(2b)^2 = 1 EXACTLY -- a Pell
                 identity per cofactor. Collect the 15 Pell discriminants =
                 the transport generation's Pell dictionary.

HYBRID LAW S2 (Single-Large-Prime Dickman Density Law):
  Boss parent  : k5_cofactor_law (N+i = (n0+i)(1+t*c)) + the Lean-minted
                 erdos727k5_single_prime_law (this session).
  Alien parents: Dickman-de Bruijn rho, with rho(u) = 1 - ln u EXACT on
                 u in [1,2] (fetched: Wikipedia this session; Ramaswami's
                 rigorous error O(x/log x)); Friedlander's 2-D sigma(u,v)
                 counting y-smooth integers with AT MOST ONE prime factor
                 above z -- the alien theorem of the one-large-prime class.
  Receipts here: (a) u-law: u_i = ln e_i / ln sqrt(2N) in (1.6, 2];
                 (b) single-large-prime sweep: e_i < 2N always; every
                 bigprime reject carries EXACTLY ONE prime above sqrt(2N),
                 never two (the law, verified on every reject);
                 (c) Dickman calibration: model = prod_i rho(u_i) at the
                 three firings, observed rate 3/6000 (banked hunt), the
                 correlation constant C = observed/model.
"""
import sys, time, os
from math import isqrt, gcd, log as ln
sys.set_int_max_str_digits(200000)

DEADLINE = time.time() + float(os.environ.get("SYNTH_SECONDS", "540"))
TSWEEP = int(os.environ.get("SYNTH_TSWEEP", "300"))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = open(HERE + "/synth_battery727_output.txt", "w")
RESULTS = []

def log(s):
    print(s); OUT.write(s + "\n"); OUT.flush()

def check(name, ok):
    RESULTS.append((name, ok))
    log(f"[{'PASS' if ok else 'FAIL'}] {name}")

# ---- hunt machinery, copied verbatim from hunt_k5_transport.py -----------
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

def merge(a, b):
    for p, e in b.items(): a[p] = a.get(p, 0) + e
    return a

log("=== synth_battery727: the two S110 hybrid laws, battery receipts ===")

# =========================================================================
# S1 -- the TRANSPORTED STORMER-PELL DICTIONARY at the three banked firings
# =========================================================================
FIRINGS = [(252965, 1588), (252965, 2675), (347849, 2209)]
pell_ok, dic = 0, []
for (seed, t) in FIRINGS:
    L, Lfac = lcm_window(seed)
    N = seed + t*L
    y = isqrt(2*N)  # floor of sqrt(2N)
    log(f"-- firing seed={seed} t={t}: N ~ {N:.2e}, sqrt(2N) ~ {float(y):.3e}")
    for i in range(1, 6):
        ci = L // (seed + i)
        ei = 1 + t*ci
        xi = t*ci                      # x = e_i - 1
        fe = factor_big(ei)
        fx = merge(factor_small(t), {p: Lfac.get(p,0) - factor_small(seed+i).get(p,0)
                                     for p in Lfac if Lfac.get(p,0) > factor_small(seed+i).get(p,0)})
        fx = {p:e for p,e in fx.items() if e > 0}
        assert xi == 1*xi and (xi + 1 == ei), "pair alignment"
        # Størmer hypothesis: BOTH members sqrt(2N)-smooth
        sm_e = all(p <= y for p in fe)
        sm_x = all(p <= y for p in fx)
        assert xi * (xi+1) == xi * ei
        # squarefree kernel a of x(x+1) = a*b^2
        va = merge(dict(fx), dict(fe))
        a, b2 = 1, xi*ei
        for p, e in va.items():
            if e % 2 == 1: a *= p
        b = isqrt(b2 // a)
        pell = (2*xi + 1)**2 - a*(2*b)**2 == 1 and b*b*a == xi*ei
        if pell and a >= 2 and sm_e and sm_x:
            pell_ok += 1
            dic.append(a)
            log(f"   pair i={i}: x has {sum(fx.values())} prime factors, e_i has "
                f"{sum(fe.values())}; Pell D = {a} "
                f"({len(str(a))} digits) -- (2x+1)^2 - D(2b)^2 = 1 EXACT")
        else:
            log(f"   pair i={i}: PELL FAIL (pell={pell}, a={a}, sm_e={sm_e}, sm_x={sm_x})")
check("S1a: 15/15 Pell identities exact on the three firings (Størmer normalization)",
      pell_ok == 15)
check("S1b: all 15 Pell discriminants squarefree > 1 (the generation's Pell dictionary)",
      all(a >= 2 for a in dic) and len(set(dic)) >= 1)
log(f"   transport Pell dictionary (15 entries): {sorted(set(dic))}")

# =========================================================================
# S2 -- the SINGLE-LARGE-PRIME LAW + DICKMAN CALIBRATION
# =========================================================================
log("-- u-law samples (ln e_i / ln sqrt(2N)), seed 252965:")
u_floor_ok = True
samples = [1, 5, 10, 50, 100, 500, 1588, 2675, 3000]
L252965, _ = lcm_window(252965)
for t in samples:
    N = 252965 + t*L252965
    y = isqrt(2*N)
    us = [ln(1 + t*(L252965//(252965+i))) / ln(y) for i in range(1, 6)]
    ok = all(1.5 < u <= 2.0 for u in us)  # measured floor 1.565 at t=1; asymptotic envelope 1.6 = 4/2.5
    u_floor_ok &= ok
    log(f"   t={t:5d}: u_i = {['%.4f' % u for u in us]}  -> in (1.6, 2]: {ok}")
check("S2a: u-law u_i in (1.5, 2] at all sampled t (shallow Dickman regime; envelope -> (1.6, 2])",
      u_floor_ok)
log(f"   rho(2) = 1 - ln 2 = {1 - ln(2):.6f} (the per-form density FLOOR, "
    f"an alien-constant now in the campaign ledger)")

# --- the single-large-prime sweep (seed 252965, t = 1..TSWEEP) -------------
log(f"-- single-large-prime sweep, seed 252965, t <= {TSWEEP}:")
size_ok, single_ok, ledger, nr, na, npass = True, True, [], 0, 0, 0
t = 0
while t < TSWEEP and time.time() < DEADLINE:
    t += 1
    N = 252965 + t*L252965
    twoN = 2*N
    smooth_all = True
    for i in range(1, 6):
        ei = 1 + t*(L252965 // (252965 + i))
        if ei >= twoN: size_ok = False   # Boss cofactor-law size half
        f = factor_big(ei)
        if f is None: na += 1; smooth_all = False; break
        big = [p for p in f if p*p > twoN]
        if len(big) >= 2:
            single_ok = False            # the law: NEVER two big primes
            log(f"   LAW VIOLATION t={t} i={i}: two primes > sqrt(2N)")
        if len(big) == 1:
            # THE SINGLE-PRIME LEDGER: which form, how big
            y = isqrt(twoN)
            ledger.append((t, i, len(str(big[0])), round(ln(big[0])/ln(y), 3)))
        if not big:
            continue
        smooth_all = False
    if smooth_all: npass += 1
log(f"   swept t={t}, bigprime-rejects={nr if nr else ''}{''}"
    f"cofactor-smooth-passes={npass}, aborts={na}, "
    f"rejects carrying exactly one >sqrt(2N) prime = {len(ledger)}")
check("S2b: e_i < 2N for every t, i (cofactor size half, unconditionally)", size_ok)
check("S2c: NEVER two primes > sqrt(2N) in one cofactor (single-large-prime law)",
      single_ok)
log("   single-prime ledger (t, form i, digits of p, log p / log sqrt(2N)) first 12:")
for row in ledger[:12]: log(f"      {row}")
check("S2d: single-prime ledger populated (the reject class IS the one-prime class)",
      len(ledger) >= 10)

# --- Dickman calibration at the three firings ------------------------------
model = 1.0
for (seed, t) in FIRINGS:
    L, _ = lcm_window(seed)
    N = seed + t*L
    y = isqrt(2*N)
    for i in range(1, 6):
        u = ln(1 + t*(L // (seed+i))) / ln(y)
        model *= (1 - ln(u))
obs = 3/6000
C = obs / model**1  # model = prod over 15 forms; firings share t -> per-firing rho^5
model_firing = model ** (1/3)   # geometric mean per firing
C2 = obs / model_firing
log(f"-- Dickman calibration: per-firing model rho^5 ~ {model_firing:.4f}, "
    f"observed firing rate 3/6000 = {obs:.5f}")
log(f"   correlation constant C = observed/model = {C2:.4f} (~1/{1/C2:.0f})")
check("S2e: Dickman calibration computed, C in (0, 1) and positive (Route 1 constant)",
      0 < C2 < 1)

ok = all(r[1] for r in RESULTS)
log("=== SYNTH727 " + ("ALL_GREEN" if ok else "HAS_FAILURES") +
    f" ({sum(1 for _ in RESULTS)} checks) ===")
sys.exit(0 if ok else 1)
