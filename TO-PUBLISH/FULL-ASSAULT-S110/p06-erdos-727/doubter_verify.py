#!/usr/bin/env python3
"""DOUBTER independent audit of the k=5 witness strike. Zero code reuse
from the attacker: primary method = Legendre FLOOR-SUM (not their digit-sum);
own sieve, own funnel re-derivation, own Pollard/MR for the transport hits."""
import sys, math, re, json
from math import isqrt, gcd
sys.set_int_max_str_digits(400000)
DIR = "/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p06-erdos-727"
FAILS = []
def ck(name, cond, msg=""):
    print(f"  [{'PASS' if cond else 'FAIL'}] {name} {msg}")
    if not cond: FAILS.append(name)

def primes_upto(M):
    sieve = bytearray([1])*(M+1); sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(M)+1):
        if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    return [i for i in range(2, M+1) if sieve[i]]

def vp_fs(m, p):                      # METHOD DOUBTER-A: pure floor-sum
    v, q = 0, p
    while q <= m: v += m//q; q *= p
    return v

def delta_fs(n, k, p):                # v_p((2n)!) - 2 v_p((n+k)!)
    return vp_fs(2*n, p) - 2*vp_fs(n+k, p)

def s_p(m, p):                        # DOUBTER-B: digit-sum Legendre (dual)
    s = 0
    while m: s += m % p; m //= p
    return s
def delta_ds(n, k, p):
    return ((2*n - s_p(2*n, p)) - 2*(n+k - s_p(n+k, p))) // (p-1)

# ---------- A. THE WITNESS: full p-adic sweep, every prime <= 505930 ----------
print("=== A. floor-sum p-adic check, ALL primes <= 505930 ===")
PS = primes_upto(505930)
ck("A prime count below 505930 = 41989", len(PS) == 41989, f"got {len(PS)}")
neg = [p for p in PS if delta_fs(252965, 5, p) < 0]
tight = [p for p in PS if delta_fs(252965, 5, p) == 0]
ptop = [p for p in PS if p <= 252970]
ck("A v_p((505930)!) - 2 v_p((252970)!) >= 0 for EVERY prime p", len(neg) == 0,
   f"neg={neg[:5]}")
ck("A tight-all = 13445 and tight<=n+5 = 13445/22278",
   len(tight) == 13445 and len(ptop) == 22278 and
   sum(1 for p in tight if p <= 252970) == 13445)
wfac = {}
for m in (252966, 252967, 252968, 252969, 252970):
    f, mm = {}, m
    for p in primes_upto(isqrt(252970)+1):
        while mm % p == 0: f[p] = f.get(p, 0)+1; mm //= p
    if mm > 1: f[mm] = f.get(mm, 0)+1
    wfac[m] = f
ck("A window factorizations", wfac == {252966:{2:1,3:1,7:1,19:1,317:1},
   252967:{11:1,13:1,29:1,61:1}, 252968:{2:3,103:1,307:1},
   252969:{3:1,37:1,43:1,53:1}, 252970:{2:1,5:1,41:1,617:1}})

# ---------- B. exact big-int division + literal + L ----------
print("=== B. exact division + kernel literal ===")
FT = math.factorial(252970)
Q5, R = divmod(math.factorial(505930), FT*FT)
ck("B (505930)! = (252970)!^2 * Q5 exactly (R=0)", R == 0)
sQ = str(Q5)
ck("B Q5 digits = 152244, bits = 505741",
   len(sQ) == 152244 and Q5.bit_length() == 505741)
ck("B leading digits match ATTACKER", sQ.startswith("1333352676403619145767104922556615569254"))
ck("B trailing digits match ATTACKER", sQ.endswith("5960328338232045958125662312925701326625"))
lean = open(DIR + "/Erdos727K5.lean").read()
lit = re.search(r"witnessQ5 : Nat :=\s*\n\s*(\d+)", lean).group(1)
ck("B Lean witnessQ5 literal == computed Q5", int(lit) == Q5, f"lit digits={len(lit)}")
L = 1
for m in range(252966, 252971):
    for p, e in wfac[m].items():
        pe = p**e
        if L % pe: L *= pe // gcd(L, pe)
ck("B L = lcm(252966..252970) = 86327008157293556060848440", L == 86327008157293556060848440)

# ---------- C. 347849 exact division; D-LAW cross-check ----------
print("=== C. second witness 347849 exact division ===")
Q2, R2 = divmod(math.factorial(695698), math.factorial(347854)**2)
ck("C (695698)! = (347854)!^2 * Q exactly (R=0)", R2 == 0)

# ---------- D. funnel reproduction <= 5e5 + independent census <= 1e6 ----------
print("=== D. funnel reproduction (174 survivors) + own census <= 1e6 ===")
M = 1000006
spf = list(range(M))
for i in range(2, isqrt(M)+1):
    if spf[i] == i:
        for j in range(i*i, M, i):
            if spf[j] == j: spf[j] = i
def fact_spf(m):
    f = {}
    while m > 1:
        p = spf[m]; c = 0
        while m % p == 0: m //= p; c += 1
        f[p] = f.get(p, 0)+c
    return f
surv, wit, wit6 = [], [], []
for n in range(1, M-6):
    if any(spf[n+i] == n+i for i in range(1, 6)):  # stage 1: prime-free window
        continue
    if 2*(n+5).bit_count() < 10 + (2*n).bit_count(): continue   # stage 2 law p=2
    bad = False
    for p in (3, 5):                                # stage 2 laws p=3,5
        if 2*s_p(n+5, p) - 10 < s_p(2*n, p): bad = True; break
    if bad: continue
    wpr = sorted({p for i in range(1, 6) for p in fact_spf(n+i)})
    # stage 3 (sound necessary condition): window prime p>=10 with p^2>2n is dead
    if any(p >= 10 and p*p > 2*n for p in wpr): continue
    if n <= 500000: surv.append(n)
    # full certificate (complete proof): all window primes floor-sum >= 0
    if all(delta_fs(n, 5, p) >= 0 for p in wpr):
        if n <= 500000: wit.append(n)
        if n <= 1000000: wit6.append(n)
ck("D 4-stage funnel leaves 174 survivors <= 5e5", len(surv) == 174,
   f"got {len(surv)}")
ck("D full census < 5e5 = exactly [252965, 347849]", wit == [252965, 347849])
ck("D MINIMALITY: no k=5 witness below 252965", wit[0] == 252965)
ck("D my census < 1e6 = first four members", wit6 == [252965, 347849, 681546, 844964],
   f"got {wit6}")

# ---------- E. census of 60 <= 1e7, re-derived from the bank independently ----------
print("=== E. 60-member census <= 1e7, floor-sum certificate ===")
W60 = json.loads(open(DIR + "/../p06-erdos-727/w60.json").read()) if False else None
W60 = [252965,347849,681546,844964,1371365,1532387,1576680,1742144,2144465,2615493,2630048,2975132,3354010,3386976,3457610,3648835,3648836,3724872,3776055,3784382,3953074,3953075,4085739,4112341,4153175,4957669,5272529,5380716,5484113,5665642,6090028,6188700,6212750,6274052,6609783,7138093,7141713,7141714,7193965,7625143,7627720,7791038,7797502,7979084,8015886,8046827,8305980,8330681,8372248,8465524,8574444,8924849,9154564,9162673,9262053,9493622,9557962,9557963,9596499,9785966]
P3k = primes_upto(3200)
def fact_td(m):
    f, mm = {}, m
    for p in P3k:
        if p*p > mm: break
        while mm % p == 0: f[p] = f.get(p, 0)+1; mm //= p
    if mm > 1: f[mm] = f.get(mm, 0)+1
    return f
def window_primes(n):
    return sorted({p for i in range(1, 6) for p in fact_td(n+i)})
cert = all(all(delta_fs(n, 5, p) >= 0 for p in window_primes(n)) for n in W60)
dual10 = all(all(delta_ds(n, 5, p) >= 0 for p in window_primes(n)) for n in W60[:10])
ck("E all 60 members certified by floor-sum (complete window certificate)", cert)
ck("E first 10 members dual-certified by digit-sum Legendre", dual10)
bank = set(json.load(open("/home/z/my-project/TO-PUBLISH/LAX/lane-07-ERDOS-727-factorial-square/k4_state.json"))["sols"])
redone = [n for n in sorted(bank) if all(delta_fs(n, 5, p) >= 0 for p in window_primes(n))]
ck("E my independent bank-filter reproduces exactly the 60-list", redone == W60,
   f"got {len(redone)}")
pairs = [(3648835,3648836),(3953074,3953075),(7141713,7141714),(9557962,9557963)]
ck("E four consecutive pairs present in census", all(a in redone and b in redone and b == a+1 for a, b in pairs))

# ---------- F. the three transported ~10^29 witnesses ----------
print("=== F. transported witnesses: own L, own factoring, floor-sum cert ===")
_MR = [2,3,5,7,11,13,17,19,23,29,31,37]
def is_prime_mr(n):
    if n < 2: return False
    for p in _MR:
        if n % p == 0: return n == p
    d, s = n-1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in _MR:
        x = pow(a, d, n)
        if x in (1, n-1): continue
        ok = False
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: ok = True; break
        if not ok: return False
    return True
def pollard(n):
    if n % 2 == 0: return 2
    for c in range(1, 40):
        x, y, d = 2, 2, 1
        while d == 1:
            x = (x*x + c) % n; y = (y*y + c) % n; y = (y*y + c) % n
            d = gcd(abs(x-y), n)
        if d != n: return d
    return n
def factor_big(n):
    stack, out = [n], {}
    while stack:
        m = stack.pop()
        if is_prime_mr(m): out[m] = out.get(m, 0)+1; continue
        d = pollard(m)
        if d == m or d == 1: raise RuntimeError(f"factor fail {m}")
        stack += [d, m//d]
    return out
HITS = [(252965, 1588, 137087288953782167024627575685),
        (252965, 2675, 230924746820760262462769829965),
        (347849, 2209, 937533928370356025647940649149)]
receipt_slacks = []
for line in open(DIR + "/hunt_k5_transport_output.txt"):
    if line.strip().startswith("slacks:"):
        receipt_slacks.append(eval(line.strip()[8:]))
for idx, (seed, t, Nrec) in enumerate(HITS):
    Ls = 1
    for m in range(seed+1, seed+6):
        for p, e in fact_td(m).items():
            pe = p**e
            if Ls % pe: Ls *= pe // gcd(Ls, pe)
    N = seed + t*Ls
    if N != Nrec:
        ck(f"F{idx} N = seed + t*L matches receipt", False, f"{N} vs {Nrec}"); continue
    ck(f"F{idx} N = seed + t*L matches receipt ({Nrec})", True)
    ok = True; allf = set()
    for i in range(1, 6):
        e = (N+i) // (seed+i)
        if (N+i) % (seed+i) or e != 1 + t*Ls//(seed+i): ok = False
        fe = factor_big(e)
        if math.prod(p**x for p, x in fe.items()) != e: ok = False
        allf |= set(fe)
    old = set()
    for i in range(1, 6): old |= set(fact_td(seed+i))
    prof = {p: delta_fs(N, 5, p) for p in sorted(old | allf)}
    ck(f"F{idx} cofactor law exact + factors multiply back", ok)
    ck(f"F{idx} FULL floor-sum certificate: every window prime >= 0",
       all(v >= 0 for v in prof.values()),
       f"primes={len(prof)}, tight={sum(1 for v in prof.values() if v == 0)}")
    ck(f"F{idx} slack profile == hunt receipt (byte values)", prof == receipt_slacks[idx])

print()
print("===== DOUBTER:", "ALL GREEN" if not FAILS else f"FAILURES {FAILS}", "=====")
sys.exit(0 if not FAILS else 1)
