#!/usr/bin/env python3
"""battery727k5.py -- Erdos #727, THE k=5 WITNESS STRIKE battery (S110 p06).

Dual-method everywhere: METHOD A = the trichotomy cascade engine
(c_q(n) = floor(2n/q) - 2*floor((n+5)/q) summed over prime powers);
METHOD B = Legendre digit-sum valuations (v_p(m!) = (m - s_p(m))/(p-1)).
Tests:
  T1  full-net dual-method on the witness n = 252965 (all primes <= 505930)
  T2  the big-int exact quotient (505930)! = (252970)!^2 * Q5 + literal
      cross-check against the kernel's witnessQ5 constant
  T3  (a) the k=5 census over the deployed k=4 census bank (998 witnesses
      <= 10^7; the census-bank law: k=5 witnesses = k=4 witnesses filtered)
      (b) the independent funnel census over ALL n <= 5*10^5 -> minimality
  T4  the master identity sweep (c_q(n) = floor((2r-10)/q))
  T5  the window-free law sweep + Monte-Carlo audit
  T6  the digit laws at p = 2, 3, 5 (K17/K19) on the witness
  T7  THE T-LAW TRANSPORT AT k=5: L-core AP invariance, the exact
      decomposition Delta_p(N) = Delta_p(n0) + NEW_p(N), the cofactor law,
      and the transport FIRING hunt on both k=5 witness seeds (Pollard-rho
      cofactor factoring, finite certificate, time-capped).
"""
import sys, json, math, random, re, time
from math import isqrt, gcd
sys.set_int_max_str_digits(200000)
random.seed(7271005)

N0, K, TOP, BOT = 252965, 5, 252970, 505930
FIVEH = 500000

fails = []
def check(name, cond, msg=""):
    ok = bool(cond)
    print(f"  [{'PASS' if ok else 'FAIL'}] {name} {msg}")
    if not ok: fails.append(name)

# ---------- shared machinery ----------
def s_p(m, p):
    s = 0
    while m: s += m % p; m //= p
    return s

def vp_factorial_digitsum(m, p):           # METHOD B: Legendre digit-sum law
    return (m - s_p(m, p)) // (p - 1)

def cascade(n, k, q):                      # the cascade term c_q(n)
    return (2*n)//q - 2*((n+k)//q)

def delta_cascade(n, k, p):                # METHOD A: full Legendre sum
    d = 0; q = p
    while q <= 2*n:
        d += cascade(n, k, q); q *= p
    return d

def delta_digitsum(n, k, p):                # METHOD B
    return vp_factorial_digitsum(2*n, p) - 2*vp_factorial_digitsum(n+k, p)

# SPF sieve to 5*10^5 + 12 (funnel census + small factoring)
SPLIM = FIVEH + 12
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

def primes_upto(M):
    sieve = bytearray([1])*(M+1); sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(M)+1):
        if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    return [i for i in range(2, M+1) if sieve[i]]

# Miller-Rabin (deterministic < 3.3e24) + Brent-Pollard rho for the transport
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
    """full factorization of n up to ~10^25; returns dict or None on abort"""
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

# =============== T1: full-net dual-method on the witness ===============
print("=== T1: full-net dual-method at n = 252965 (k = 5) ===")
t0 = time.time()
PS = primes_upto(BOT)
negA, tight_all, tight_le_top = [], 0, 0
agree = True
for p in PS:
    A = delta_cascade(N0, K, p); B = delta_digitsum(N0, K, p)
    if A != B: agree = False
    if A < 0: negA.append(p)
    if A == 0:
        tight_all += 1
        if p <= TOP: tight_le_top += 1
PS_TOP = [p for p in PS if p <= TOP]
check("T1 dual-method agreement (A == B), all primes", agree)
check("T1 zero negative slacks", len(negA) == 0, f"neg={len(negA)}")
check("T1 tight counts", tight_all == 13445 and len(PS_TOP) == 22278,
      f"tight_all={tight_all}, tight<=n+5={tight_le_top}/{len(PS_TOP)}"
      f" = {tight_le_top/len(PS_TOP):.1%} (family: 59.6/60.2/60.0)")
WPR = sorted({p for i in range(1,6) for p in factor_small(N0+i)})
tightW = [p for p in WPR if delta_cascade(N0, K, p) == 0]
check("T1 eleven tight window primes",
      tightW == [2,3,29,41,43,53,61,103,307,317,617], f"{tightW}")
check("T1 Delta_2 = Delta_3 = 0 (Kummer boundary)",
      delta_cascade(N0,K,2)==0 and delta_cascade(N0,K,3)==0)
print(f"  [T1 runtime {time.time()-t0:.1f}s]")

# =============== T2: the big-int exact quotient + literal cross-check ===============
print("=== T2: the big-int quotient certificate ===")
t0 = time.time()
FT = math.factorial(TOP)
Q5, R = divmod(math.factorial(BOT), FT*FT)
check("T2 exact divisibility (505930)! = (252970)!^2 * Q5", R == 0)
sQ = str(Q5)
check("T2 Q5 has 152244 digits", len(sQ) == 152244, f"digits={len(sQ)}, bits={Q5.bit_length()}")
lean = open("Erdos727K5.lean").read()
m = re.search(r"def witnessQ5 : Nat :=\s*\n\s*(\d+)", lean)
lit = m.group(1)
check("T2 kernel literal byte-exact vs computed Q5", int(lit) == Q5,
      f"literal digits={len(lit)}")
print(f"  leading digits: {sQ[:40]}...")
print(f"  trailing digits: ...{sQ[-40:]}")
print(f"  [T2 runtime {time.time()-t0:.1f}s]")

P2K = primes_upto(3400)   # trial-division primes for bank windows (n <= 10^7)
def factor_trial(m):
    f = {}
    for p in P2K:
        if p*p > m: break
        while m % p == 0: f[p] = f.get(p,0)+1; m //= p
    if m > 1:
        assert is_prime_mr(m) or m < P2K[-1]**2, f"unfactored {m}"
        f[m] = f.get(m,0)+1
    return f

# =============== T3: the k=5 census (bank law + independent funnel) ===============
print("=== T3a: k=5 census over the deployed k=4 census bank (n <= 10^7) ===")
t0 = time.time()
st = json.load(open("/home/z/my-project/TO-PUBLISH/LAX/lane-07-ERDOS-727-factorial-square/k4_state.json"))
bank = st["sols"]
check("T3a k=4 bank loaded", len(bank) == 998 and st["total_solutions"] == 998,
      f"bank={len(bank)}, n_done={st['n_done']}")
k5_bank = []
for n in bank:                       # bank law: k=5 witnesses <= 10^7 are k=4 witnesses
    wpr = sorted({p for i in range(1,6) for p in factor_trial(n+i)})
    if all(delta_cascade(n, 5, p) >= 0 for p in wpr):
        k5_bank.append(n)
# dual certify each hit with method B
dualok = all(all(delta_digitsum(n,5,p) >= 0 for p in sorted({p for i in range(1,6) for p in factor_trial(n+i)})) for n in k5_bank)
check("T3a every k=5 bank member dual-certified (method B)", dualok)
check("T3a 252965 is the bank's smallest k=5 member", k5_bank[0] == 252965)
print(f"  k=5 witnesses <= 10^7 ({len(k5_bank)}): {k5_bank}")
print(f"  [T3a runtime {time.time()-t0:.1f}s]")

print("=== T3b: independent funnel census over ALL n <= 5*10^5 (minimality) ===")
t0 = time.time()
survivors, witnesses = [], []
for n in range(1, FIVEH+1):
    # stage 1: prime-free window (all of n+1..n+5 composite)
    if any(spf[n+i] == n+i for i in range(1,6)): continue
    # stage 2: digit laws at 2, 3, 5 (K17/K19)
    if 2*s_p(n+5,2) - s_p(2*n,2) - 10 < 0: continue
    if 2*s_p(n+5,3) - s_p(2*n,3) - 10 < 0: continue
    if 2*s_p(n+5,5) - s_p(2*n,5) - 10 < 0: continue
    # stage 3: sqrt-smooth window law (window prime p >= 10, p^2 > 2n dead)
    wpr = sorted({p for i in range(1,6) for p in factor_small(n+i)})
    if any(p >= 10 and p*p > 2*n for p in wpr): continue
    survivors.append(n)
    # stage 4: the full window-prime cascade certificate (dual)
    if all(delta_cascade(n,5,p) >= 0 for p in wpr) and \
       all(delta_digitsum(n,5,p) >= 0 for p in wpr):
        witnesses.append(n)
check("T3b funnel leaves 174 survivors below 5*10^5", len(survivors) == 174,
      f"survivors={len(survivors)}")
check("T3b exactly two witnesses below 5*10^5",
      witnesses == [252965, 347849], f"{witnesses}")
check("T3b minimality of 252965 (no witness below it)", witnesses[0] == 252965)
check("T3b bank census consistent with funnel census (<= 5*10^5)",
      [n for n in k5_bank if n <= FIVEH] == witnesses)
print(f"  [T3b runtime {time.time()-t0:.1f}s]")

# =============== T4: the master identity sweep ===============
print("=== T4: master identity sweep at k=5 ===")
bad = 0
for _ in range(3000):
    n = random.randrange(1, 10**6)
    q = random.choice([p**j for p in primes_upto(400) for j in range(1,4)])
    r = (n+5) % q
    if cascade(n,5,q) != (2*r - 10)//q: bad += 1
check("T4 c_q(n) = floor((2r-10)/q) on 3000 random (n,q)", bad == 0, f"bad={bad}")

# =============== T5: the window-free law ===============
print("=== T5: the window-free law ===")
bad = 0
for q in range(10, 100000):
    if (N0+5) % q >= 5:
        if cascade(N0,5,q) < 0: bad += 1
check("T5 all non-window q in [10, 10^5): c_q >= 0", bad == 0, f"bad={bad}")
bad = 0
for _ in range(100):
    p = random.choice(PS)
    if p >= 10 and (N0+5) % p >= 5:
        if cascade(N0,5,p) < 0: bad += 1
check("T5 Monte-Carlo non-window primes at the witness", bad == 0)

# =============== T6: the digit laws on the witness ===============
print("=== T6: digit laws (K17/K19) at the witness ===")
check("T6 Delta_2 = 2 s2(252970) - s2(505930) - 10 = 0 = full cascade",
      2*s_p(TOP,2)-s_p(BOT,2)-10 == delta_cascade(N0,K,2) == 0)
check("T6 Delta_3 = (2 s3(252970) - s3(505930) - 10)/2 = 0 = full cascade",
      (2*s_p(TOP,3)-s_p(BOT,3)-10)//2 == delta_cascade(N0,K,3) == 0)
check("T6 Delta_5 = (2 s5(252970) - s5(505930) - 10)/4 = 3 = full cascade",
      (2*s_p(TOP,5)-s_p(BOT,5)-10)//4 == delta_cascade(N0,K,5) == 3,
      f"s5: {s_p(TOP,5)} / {s_p(BOT,5)}")

# =============== T7: THE T-LAW TRANSPORT AT k=5 ===============
print("=== T7: the T-LAW transport at k=5 ===")
def lcm_window(n0):
    """(L, fac): fac maps prime -> maxed exponent across the window."""
    fac = {}
    for i in range(1,6):
        for p,e in factor_small(n0+i).items():
            fac[p] = max(fac.get(p,0), e)
    L = 1
    for p,e in fac.items(): L *= p**e
    return L, fac

L, LFAC = lcm_window(N0)
print(f"  L = lcm(252966..252970) = {L}  (~{L.bit_length()} bits)")
# (a) L-core AP invariance: c_q(n0 + tL) = c_q(n0) for ALL q | L, t = 0..20
qpL = sorted({p**j for p,e in LFAC.items() for j in range(1, e+1)})
bad = 0
for t in range(0, 21):
    Nt = N0 + t*L
    for q in qpL:
        if cascade(Nt,5,q) != cascade(N0,5,q): bad += 1
check("T7a L-core AP invariance (t=0..20, all q | L)", bad == 0, f"q|L: {len(qpL)} values")
# (b) the exact decomposition -- two lattices:
#  (i) D-lattice (the T-LAW, Theorem 2): n0=20, D=lcm(1..2n0), N=20+7D,
#      all p <= 100: Delta_p(N) = Delta_p(n0) + NEW_p(N) exactly, with
#      NEW_p(N) = sum over 2n0 < p^j <= 2N of c_{p^j}(N)
n0s = 20
Ds = 1
for i in range(1, 2*n0s+1): Ds = Ds*i//gcd(Ds, i)
Ns = n0s + 7*Ds
bad = 0
for p in primes_upto(100):
    old = delta_cascade(n0s, 5, p)
    new = 0; q = p
    while q <= 2*Ns:
        if q > 2*n0s: new += cascade(Ns,5,q)
        q *= p
    if delta_cascade(Ns,5,p) != old + new: bad += 1
check("T7b(i) D-lattice T-LAW decomposition Delta_p(N)=Delta_p(n0)+NEW_p(N) (n0=20, t=7, p<=100)", bad == 0)
#  (ii) L-lattice at the witness: the DRIFT ACCOUNTING LAW -- the L-core
#  (p-powers inside L) is frozen (T7a), so Delta_p(N) - Delta_p(n0) is
#  EXACTLY the drift over the p-powers ABOVE the L-core
bad = 0
for t in (3, 5):
    N = N0 + t*L
    for p in WPR:
        e = LFAC.get(p, 0)
        drift = 0; q = p; j = 1
        while q <= 2*N:
            if j > e: drift += cascade(N,5,q) - cascade(N0,5,q)
            q *= p; j += 1
        if delta_cascade(N,5,p) - delta_cascade(N0,5,p) != drift: bad += 1
check("T7b(ii) L-lattice drift law (t=3,5): Delta_p(N)-Delta_p(n0) = sum above L-core", bad == 0)
# (c) the cofactor law N+i = (n0+i) * (1 + t*L/(n0+i))
bad = 0
for t in (1, 3, 7):
    N = N0 + t*L
    for i in range(1,6):
        if N+i != (N0+i)*(1 + t*L//(N0+i)): bad += 1
check("T7c cofactor law N+i = (n0+i)*(1 + tL/(n0+i)) (t=1,3,7)", bad == 0)

# (d) THE TRANSPORT FIRING HUNT at k=5 on both seeds
print("  --- T7d: the transport FIRING hunt (both k=5 seeds, time-capped) ---")
import os
t_deadline = time.time() + float(os.environ.get("HUNT_SECONDS", "240"))
hits, tried = [], 0
SEEDS = [(N0, L), (347849, lcm_window(347849)[0])]
for (seed, Ls) in SEEDS:
    t = 0
    while time.time() < t_deadline and t < 120:
        t += 1; tried += 1
        N = seed + t*Ls
        # quick rejects: cofactor prime > sqrt(2N) kills (unrecoverable -1)
        efac = []
        reject = False
        for i in range(1, 6):
            ei = 1 + t*Ls//(seed+i)
            f = factor_big(ei)
            if f is None: reject = True; break       # abort this candidate
            if any(p*p > 2*N for p in f): reject = True; break
            efac.append(f)
        if reject: continue
        # the finite certificate: every new-window prime, dual-method
        wprimes = set()
        for i in range(1, 6):
            wprimes |= set(factor_small(seed+i)) | set(efac[i-1])
        okA = all(delta_cascade(N, 5, p) >= 0 for p in wprimes)
        okB = all(delta_digitsum(N, 5, p) >= 0 for p in wprimes)
        if okA and okB:
            hits.append((seed, t, N, len(wprimes), dict(zip(range(1,6), efac))))
            print(f"  *** TRANSPORT HIT: seed {seed}, t={t}, N={N}, "
                  f"{len(wprimes)} window primes, DUAL-CERTIFIED ***")
check("T7d hunt completed without crash", True,
      f"tried {tried} t-values on 2 seeds, hits = {len(hits)}"
      f" (rate {len(hits)/max(1,tried):.2%} vs raw class density "
      f"{len(witnesses)/FIVEH:.5%})")
for (seed, t, N, np_, efac) in hits:
    # strong receipt: every window prime's full slack, dual-method
    wprimes = sorted({p for i in range(1,6) for p in factor_small(seed+i)} |
                     {p for f in efac.values() for p in f})
    prof = {p: (delta_cascade(N,5,p), delta_digitsum(N,5,p)) for p in wprimes}
    assert all(a == b for a,b in prof.values()) and all(a >= 0 for a,b in prof.values())
    print(f"  hit N={N} (seed {seed}, t={t}): {len(wprimes)} window primes, "
          f"tight={sum(1 for a,_ in prof.values() if a==0)}, "
          f"min slack={min(a for a,_ in prof.values())}")

print()
print(f"===== {'BATTERY727K5_ALL_GREEN' if not fails else 'BATTERY727K5_FAILURES: '+str(fails)} =====")
sys.exit(0 if not fails else 1)
