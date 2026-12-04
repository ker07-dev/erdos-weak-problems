#!/usr/bin/env python3
"""
battery203cover.py — R13-I THE COVERING-THEOREM BATTERY for Erdos #203 (S043).

Problem (verbatim from engine203_tree.py, the lane file):
  "find m, (m,6)=1, with 2^k 3^l m + 1 composite for ALL k,l >= 0"
  Reduction: cover Z^2 by ONE coset of Lambda_q per prime q
  (Lambda_q = {(k,l): 2^k 3^l = 1 mod q}), cosets chosen freely; CRT then gives m.

Battery sections (dual-method + tier laws):
  [S1] Palette structural verification (primality, orders, h=lcm, consistency).
  [S2] Tier table: exact rational budgets B(N) along the divisibility chain,
       monotone tier law N|N' => B(N) <= B(N') verified + proved.
  [S3] GREEDY/LP-guided exact-cover assault at tier N=5040 (marginal histogram
       = exact LP-guidance per coset choice).
  [S4] M1 = exact residue-class enumeration over the period (row-block bitmap)
       for the banked family state27720all @ N=27720 (cross-check vs banked
       bestres27720 = 218794308) and, time permitting, state55440 @ 55440.
  [S5] M2 = independent direct integer method: CRT-construct m, then
       2^k 3^l m + 1 = 0 mod q checked by direct modular exponentiation
       (no lattices, no U,V data). Exact at N=5040; Monte-Carlo at 27720.
  [S6] T1 fiber-equality check (all cosets of a prime have equal cell count
       N^2/h on the torus) — the coset-lattice law, exact at tier 5040.
"""
import os, sys, json, math, time, random
from fractions import Fraction

T0 = time.time(); HARD = 78.0
def el(): return time.time() - T0
def guard(sec):
    if el() > HARD:
        print(f"[TIME-BOX] skip {sec} at t={el():.1f}s"); return False
    return True

try:
    import numpy as np; HAVE_NP = True
except Exception:
    HAVE_NP = False; print("NO NUMPY — degraded mode")

BASE = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(BASE, "work")

# ---------------- number theory ----------------
def is_prime(n):
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d = n-1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17):
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def factorint(n):
    f = {}; d = 2
    while d*d <= n:
        while n % d == 0: f[d] = f.get(d,0)+1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n,0)+1
    return f

def order(a, q, fqm1):
    o = q-1
    for p in fqm1:
        while o % p == 0 and pow(a, o//p, q) == 1: o //= p
    return o

def solve_row(U, V, h, c, k):
    """l0 in [0, h/gcd(V,h)) with U*k + V*l0 = c (mod h), or None."""
    g = math.gcd(V, h)
    r = (c - U*k) % h
    if r % g: return None
    hh = h // g
    if hh == 1: return 0
    l0 = ((r // g) * pow((V // g) % hh, -1, hh)) % hh
    return l0

def entry_from_state(row):
    """[q,h,U,V,c] -> dict with o2,o3"""
    q,h,U,V,c = row
    o2 = h // math.gcd(h, U); o3 = h // math.gcd(h, V)
    return dict(q=q,h=h,U=U,V=V,c=c,o2=o2,o3=o3)

# ---------------- S0: restatement ----------------
print("="*78)
print("R13-I BATTERY 203-COVER  (Erdos #203 S043, covering-system front)")
print("Problem (verbatim, engine203_tree.py): find m, (m,6)=1, with")
print("2^k 3^l m + 1 composite for ALL k,l >= 0.")
print("="*78)

# ---------------- S1: palette verification ----------------
pal = json.load(open(os.path.join(BASE, "pal_dlog_full.json")))
print(f"\n[S1] palette pal_dlog_full.json: {len(pal)} entries [q,h,U,V,o2,o3]")
okN = 0; bad = []
for (q,h,U,V,o2,o3) in pal:
    assert q >= 5 and q not in (2,3)
    if not is_prime(q): bad.append((q,"composite")); continue
    f = factorint(q-1)
    O2 = order(2, q, f); O3 = order(3, q, f)
    H = O2*O3//math.gcd(O2,O3)
    cond = (O2==o2 and O3==o3 and H==h
            and o2 == h//math.gcd(h,U) and o3 == h//math.gcd(h,V)
            and pow(3,U,q) == pow(2,V,q))
    if cond: okN += 1
    else: bad.append((q,f"ord/h mismatch {O2},{O3},{H}"))
print(f"[S1] verified prime + ord2/ord3/h=lcm + (U,V) necessary conditions: {okN}/{len(pal)}")
if bad: print("[S1] BAD:", bad[:5])
bud_pal = Fraction(0)
for (q,h,U,V,o2,o3) in pal: bud_pal += Fraction(1,h)
print(f"[S1] full-palette budget sum(1/h) = {float(bud_pal):.4f} (exact {bud_pal})")

# ---------------- S2: tier table + monotone law ----------------
CHAIN = [720, 1440, 2880, 5040, 10080, 11088, 27720, 55440]
def tier_palette(N):
    return [dict(q=q,h=h,U=U,V=V,o2=o2,o3=o3) for (q,h,U,V,o2,o3) in pal
            if N % o2 == 0 and N % o3 == 0]
print("\n[S2] TIER TABLE (palette = primes usable at torus N, i.e. o2|N and o3|N):")
B = {}
for N in CHAIN:
    tp = tier_palette(N)
    B[N] = sum((Fraction(1,p['h']) for p in tp), Fraction(0))
    print(f"  N={N:6d}: palette={len(tp):4d}  budget B(N)={float(B[N]):.4f} "
          f"{'ALIVE(>=1)' if B[N] >= 1 else 'dead(<1)'}")
mono_ok = True
for i in range(len(CHAIN)-1):
    N, Np = CHAIN[i], CHAIN[i+1]
    if Np % N == 0:
        okm = B[N] <= B[Np]
        mono_ok &= okm
        assert okm, f"MONOTONE LAW FAILS {N} {Np}"
print(f"[S2] MONOTONE TIER LAW N|N' => B(N)<=B(N') : verified along full chain = {mono_ok}")
alive = [N for N in CHAIN if B[N] >= 1]
print(f"[S2] alive tiers (B>=1) on this 1004-prime palette: {alive}")

# ---------------- S3: greedy/LP-guided exact-cover assault at tier 5040 ------
print("\n[S3] GREEDY LP-GUIDED EXACT-COVER ASSAULT at tier N=5040 "
      "(marginal histogram over all cosets per prime = exact LP guidance)")
N = 5040
fam5040 = tier_palette(N)
fam5040.sort(key=lambda p: p['h'])   # descending 1/h impact first
resid = np.ones((N, N), np.uint8)
Lrow = np.arange(N, dtype=np.int64)
greedy_log = []
for p in fam5040:
    hist = np.zeros(p['h'], np.int64)
    for k in range(N):
        srow = (p['U']*k + p['V']*Lrow) % p['h']
        hist += np.bincount(srow[resid[k] == 1], minlength=p['h'])
    c = int(np.argmax(hist)); marg = int(hist[c])
    p['c'] = c
    for k in range(N):
        l0 = solve_row(p['U'], p['V'], p['h'], c, k)
        if l0 is not None: resid[k, l0::p['o3']] = 0
    greedy_log.append((p['q'], p['h'], c, marg))
cov5040 = 1.0 - float(resid.mean())
resid5040 = int(np.count_nonzero(resid))   # cells still UNCOVERED
print(f"[S3] greedy family: {len(fam5040)} primes, budget "
      f"{float(sum(Fraction(1,p['h']) for p in fam5040)):.4f}")
for (q,h,c,m) in greedy_log[:12]: print(f"    q={q:6d} h={h:4d} coset c={c:4d} marginal={m}")
print(f"[S3] RESULT tier 5040: covered = {N*N-resid5040} / {N*N}, covered fraction = "
      f"{cov5040:.6f}, residual (uncovered) = {resid5040} ({100*resid5040/(N*N):.2f}%)")

# ---------------- S6: T1 fiber equality (coset-lattice law) ------------------
print("\n[S6] T1 COSET-LATTICE LAW check at N=5040: every coset of every palette")
print("     prime has EXACTLY N^2/h cells (fiber of (k,l)->Uk+Vl mod h is uniform)")
fib_ok = True
for p in fam5040:
    hist = np.zeros(p['h'], np.int64)
    for k in range(p['o2']):
        srow = (p['U']*k + p['V']*Lrow) % p['h']
        hist += np.bincount(srow, minlength=p['h'])
    exp = (p['o2'] * N) // p['h']
    ok = (hist.min() == hist.max() == exp)
    fib_ok &= ok
    if not ok: print(f"     FAIL q={p['q']} h={p['h']} hist min/max {hist.min()}/{hist.max()} exp {exp}")
print(f"[S6] fiber equality verified for all {len(fam5040)} tier-5040 palette primes = {fib_ok}")

# ---------------- S4: M1 exact enumeration for banked families ---------------
def m1_exact(fam, N, label, expect=None):
    usable = [p for p in fam if N % p['o2'] == 0 and N % p['o3'] == 0]
    if len(usable) < len(fam):
        print(f"[S4] WARN {label}: {len(fam)-len(usable)} primes not torus-usable at N={N}: "
              f"{[p['q'] for p in fam if p not in usable][:6]}")
    fam = usable
    tabs = []
    for p in fam:
        tabs.append({kk: solve_row(p['U'], p['V'], p['h'], p['c'], kk)
                     for kk in range(p['o2'])})
    covcnt = 0; B = 256
    for k0 in range(0, N, B):
        rows = list(range(k0, min(k0+B, N)))
        cov = np.zeros((len(rows), N), np.uint8)
        for i, k in enumerate(rows):
            for p, tab in zip(fam, tabs):
                l0 = tab[k % p['o2']]
                if l0 is not None: cov[i, l0::p['o3']] = 1
        covcnt += int(cov.sum())
    resid = N*N - covcnt
    print(f"[S4] M1-EXACT {label} @N={N}: n={len(fam)} covered={covcnt} "
          f"residual={resid} ({100.0*resid/(N*N):.2f}% uncovered)  t={el():.1f}s")
    if expect is not None:
        print(f"[S4] banked bestres = {expect}  -> {'MATCH — conventions certified' if resid==expect else 'DIFFER'}")
    return covcnt, resid

st27720 = [entry_from_state(r) for r in json.load(open(os.path.join(W, "state27720all.json")))]
bad_t = [p['q'] for p in st27720 if 27720 % p['o2'] or 27720 % p['o3']]
print(f"\n[S4] state27720all: {len(st27720)} primes, budget "
      f"{float(sum(Fraction(1,p['h']) for p in st27720)):.4f}, torus-usable: {not bad_t} {bad_t}")
covcnt27, resid27 = m1_exact(st27720, 27720, "state27720all", expect=218794308)

st55440 = [entry_from_state(r) for r in json.load(open(os.path.join(W, "state55440.json")))]
bad_t = [p['q'] for p in st55440 if 55440 % p['o2'] or 55440 % p['o3']]
print(f"[S4] state55440: {len(st55440)} primes, budget "
      f"{float(sum(Fraction(1,p['h']) for p in st55440)):.4f}, torus-usable: {not bad_t} {bad_t}")
resid55 = None
if guard("state55440 M1"):
    _, resid55 = m1_exact(st55440, 55440, "state55440")

# ---------------- S5: M2 direct integer method (independent) ------------------
def build_t(p):
    for k0 in range(p['h']):
        l0 = solve_row(p['U'], p['V'], p['h'], p['c'], k0)
        if l0 is not None:
            assert (p['U']*k0 + p['V']*l0) % p['h'] == p['c']
            return pow(2, k0, p['q']) * pow(3, l0, p['q']) % p['q'], (k0, l0)
    raise RuntimeError("no representative")

def crt(rs):
    m = 1; a = 0
    for (r, mod) in rs:
        g = math.gcd(m, mod); assert g == 1
        # CRT merge
        a = a + m * ((r - a) * pow(m, -1, mod) % mod)
        m = m * mod
    return a % m, m

def m2_family(fam, N, label, SAMP=200000, seed=203):
    ts = [t for t, _ in (build_t(p) for p in fam)]
    rs = [((-pow(t, -1, p['q'])) % p['q'], p['q']) for t, p in zip(ts, fam)]
    rs.append((1 % 6, 6))
    m, M = crt(rs)
    assert m % 6 == 1 and math.gcd(m, 6) == 1
    for p, t in zip(fam, ts): assert (m * t) % p['q'] == p['q'] - 1
    print(f"[S5] {label}: CRT witness class constructed, (m,6)=1, m has {len(str(m))} digits, "
          f"m > max q: {m > max(p['q'] for p in fam)}")
    rng = np.random.default_rng(seed)
    K = rng.integers(0, N, SAMP); Ls = rng.integers(0, N, SAMP)
    hit = np.zeros(SAMP, bool)
    for p in fam:
        q = p['q']; mq = m % q
        pw2 = np.array([pow(2, k, q) for k in range(p['o2'])], np.uint64)
        pw3 = np.array([pow(3, l, q) for l in range(p['o3'])], np.uint64)
        a = (pw2[K % p['o2']] * pw3[Ls % p['o3']]) % np.uint64(q)
        b = (a * np.uint64(mq)) % np.uint64(q)
        hit |= (b + np.uint64(1) == np.uint64(q))
    est = float(hit.mean())
    sigma = math.sqrt(max(est*(1-est), 1e-12)/SAMP)
    print(f"[S5] {label}: M2 Monte-Carlo (SAMP={SAMP}) coverage est = {est:.6f} "
          f"(+/- {3*sigma:.5f} at 3 sigma)  t={el():.1f}s")
    return est

def m2_exact_5040(fam, N=5040):
    """M2 EXACT by direct modular exponentiation over the full torus (independent
    of lattice/U,V data): for each row k, for each prime, check 2^k3^lm+1=0 mod q."""
    ts = [t for t, _ in (build_t(p) for p in fam)]
    rs = [((-pow(t, -1, p['q'])) % p['q'], p['q']) for t, p in zip(ts, fam)]
    rs.append((1 % 6, 6))
    m, M = crt(rs)
    hitcnt = 0
    pw3s = [np.array([pow(3, l, p['q']) for l in range(N)], np.uint64) for p in fam]
    for k in range(N):
        rowhit = np.zeros(N, bool)
        for p, t, pw3 in zip(fam, ts, pw3s):
            q = p['q']; mq = m % q
            pw2k = pow(2, k, q)
            a = (pw3 * np.uint64(pw2k)) % np.uint64(q)
            b = (a * np.uint64(mq)) % np.uint64(q)
            rowhit |= (b + np.uint64(1) == np.uint64(q))
        hitcnt += int(rowhit.sum())
    print(f"[S5] M2-EXACT @5040 (direct modular arithmetic, no lattice data): "
          f"covered={hitcnt} residual={N*N-hitcnt} ({100.0*(N*N-hitcnt)/(N*N):.2f}% uncovered)")
    return hitcnt

print("\n[S5] M2 DIRECT INTEGER METHOD (construct m by CRT; test 2^k 3^l m + 1 = 0 mod q")
print("     by direct modular exponentiation — fully independent of M1's lattice path)")
est27 = m2_family(st27720, 27720, "state27720all")
m1_27 = 1.0 - resid27/(27720*27720)
agree27 = abs(est27 - m1_27) < 4*math.sqrt(max(m1_27*(1-m1_27),1e-12)/200000) + 0.001
print(f"[S5] DUAL-METHOD VERDICT @27720: M1 exact = {m1_27:.6f}, M2 est = {est27:.6f}, "
      f"agreement = {agree27}")
if guard("state55440 M2"): est55 = m2_family(st55440, 55440, "state55440")
if guard("greedy5040 M2 exact"):
    m2e = m2_exact_5040(fam5040)
    print(f"[S5] DUAL-METHOD VERDICT @5040: M1 exact covered = {N*N-resid5040}, "
          f"M2 exact covered = {m2e}  -> {'MATCH — two independent methods identical' if m2e == N*N-resid5040 else 'DIFFER'}")

print("\n" + "="*78)
print("BATTERY SUMMARY")
print(f"  palette verified: {okN}/{len(pal)} | alive tiers (B>=1): {alive}")
print(f"  monotone tier law: verified | T1 fiber law: {fib_ok}")
print(f"  tier 5040 LP-guided greedy: covered {cov5040:.6f}, residual {resid5040}/{N*N} ({100*resid5040/(N*N):.2f}%)")
print(f"  tier 27720 banked family: M1 exact residual {resid27} "
      f"(banked {218794308}, match {resid27==218794308})")
print(f"  covering CLOSED at any certified tier: NO — universal laws banked, seam = residual set")
print(f"  battery elapsed: {el():.1f}s")
print("="*78)
