#!/usr/bin/env python3
"""engine203_budget.py — T9 (W100): THE TIER-2 BUDGET ENGINE for Erdős #203.

The Sierpiński-23 covering reduction (P203 PROOF.md §1, verified S043):
  ∃ m, (m,6)=1, with 2^k·3^l·m+1 composite ∀ k,l ≥ 0
  ⟸ a finite prime family {q_i} + one Λ_{q_i}-coset each covering Z²
  (Λ_q = {(k,l): 2^k 3^l ≡ 1 mod q}, index h_q = |<2,3>_q| = lcm(ord_q 2, ord_q 3)
  — Lemma A). THE DENSITY BUDGET: Σ 1/h_q ≥ 1 is NECESSARY for any covering
  (coset-density subadditivity). The banked census (S043): 1003 primes,
  q ≤ 3·10⁵, h ≤ 4998, budget 2.1444 ≥ 1.

THIS ENGINE (one full tier up, both axes):
  QMAX 3·10⁵ -> 10⁶;  HMAX 4998 -> 9996.
  Method A orders (factor-reduction), EXACT Fraction budget arithmetic,
  growth slices B(x), torus-family budgets at each L-tier (27720, 55440,
  110880, 221760, 360360, 720720), banked-census back-agreement,
  Lemma-A dual sample (BFS closure |<2,3>| vs lcm), order-method-B sample
  (smallest-divisor enumeration). The finite check IS the proof.

Output: budget203_output.txt (log), palette203_tier2.txt (rows q h o2 o3),
budget203_tiers.json (structured tier table for the battery + writeup).
"""
import sys, time, json, math
from fractions import Fraction

T0 = time.time()
HERE = '/home/z/my-project/erdos-weak-problems/problem203-sierpinski-23'
QMAX = 1_000_000
HMAX = 9996
LOG = open(HERE + '/budget203_output.txt', 'w', buffering=1)

def log(s):
    print(s, flush=True)
    LOG.write(s + '\n')

# ---------- Stage 0: SPF sieve to QMAX ----------
log(f'[sieve] SPF to {QMAX}')
spf = list(range(QMAX + 1))
i = 2
while i * i <= QMAX:
    if spf[i] == i:
        for j in range(i * i, QMAX + 1, i):
            if spf[j] == j:
                spf[j] = i
    i += 1
log(f'[sieve] done ({time.time()-T0:.1f}s)')

def factorize(n):
    f = {}
    while n > 1:
        p = spf[n]; c = 0
        while n % p == 0:
            n //= p; c += 1
        f[p] = c
    return f

# ---------- Stage 1: Method-A palette scan ----------
def order_methA(a, q, fac):
    """order of a mod q (Method A: prime-by-prime reduction from q-1)."""
    o = q - 1
    for p in fac:
        while o % p == 0 and pow(a, o // p, q) == 1:
            o //= p
    return o

def lcm(a, b):
    return a // math.gcd(a, b) * b

log(f'[scan] method-A orders for all primes 5..{QMAX} (h <= {HMAX} keep)')
rows = []          # (q, h, o2, o3)
npr = 0
for q in range(5, QMAX + 1):
    if spf[q] != q:
        continue
    npr += 1
    fac = factorize(q - 1)
    o2 = order_methA(2, q, fac)
    o3 = order_methA(3, q, fac)
    h = lcm(o2, o3)
    if h <= HMAX:
        rows.append((q, h, o2, o3))
log(f'[scan] primes scanned {npr}; palette rows (h <= {HMAX}): {len(rows)} ({time.time()-T0:.1f}s)')

rows.sort(key=lambda r: (r[1], r[0]))

# exact budget (Fraction arithmetic)
BUD = Fraction(0)
for (q, h, o2, o3) in rows:
    BUD += Fraction(1, h)
log(f'[budget] TIER-2 palette: {len(rows)} primes, EXACT budget = {BUD} = {float(BUD):.6f}')

# growth slices B(x) at h-cap 9996 and the two-axis tier table
def slice_budget(xmax, hcap):
    b = Fraction(0)
    for (q, h, o2, o3) in rows:
        if q <= xmax and h <= hcap:
            b += Fraction(1, h)
    return b

log('[tiers] === THE BUDGET TABLE (exact rational arithmetic at each tier) ===')
slice_pts = [100_000, 300_000, 500_000, 1_000_000]
for x in slice_pts:
    b = slice_budget(x, HMAX)
    log(f'   B(x={x:>9,d}, h<={HMAX}) = {float(b):.6f}  exact {b}  ({sum(1 for r in rows if r[0]<=x and r[1]<=HMAX)} primes)')
log('   two-axis: banked tier reproduction:')
b_bank = slice_budget(300_000, 4998)
log(f'   B(x=  300,000, h<= 4998) = {float(b_bank):.6f}  exact {b_bank}  ({sum(1 for r in rows if r[0]<=300000 and r[1]<=4998)} primes)')

# ---------- Stage 2: banked-census back-agreement ----------
log('[agree] banked census back-agreement (palette203.txt: 1003 rows / pal_full.txt: 1004 rows)')
tier = {(q, h, o2, o3) for (q, h, o2, o3) in rows}
for fname in ('palette203.txt', 'pal_full.txt'):
    banked = [tuple(map(int, l.split())) for l in open(HERE + '/' + fname) if l.strip()]
    miss = [r for r in banked if r not in tier]
    log(f'   {fname}: {len(banked)} banked rows; missing from tier-2 scan: {len(miss)} {miss[:5]}')
    # is the banked scan complete in its own window? report extras
    bmax = max(r[0] for r in banked)
    extras = [r for r in rows if r[1] <= 4998 and r[0] <= 300_000 and r not in set(banked)]
    log(f'   {fname}: banked max q = {bmax}; tier-2 rows with h<=4998, q<=300000 NOT in banked: {len(extras)}')
# banked exact budget reproduction (the 1003-row THE_CORE number)
banked = [tuple(map(int, l.split())) for l in open(HERE + '/palette203.txt') if l.strip()]
bb = Fraction(0)
for r in banked:
    bb += Fraction(1, r[1])
log(f'   banked 1003-row budget exact: {bb} = {float(bb):.6f} (THE_CORE row: 2.1444)')

# ---------- Stage 3: torus-family budgets at each L-tier ----------
log('[families] torus-tier family budgets (h | L), exact:')
FAMS = {}
for L in (27720, 55440, 110880, 221760, 360360, 720720):
    fam = [(q, h, o2, o3) for (q, h, o2, o3) in rows if L % h == 0]
    fb = Fraction(0)
    for (q, h, _, _) in fam:
        fb += Fraction(1, h)
    FAMS[L] = [[q, h] for (q, h, _, _) in fam]
    log(f'   L={L:>6}: {len(fam):>4} family primes, budget = {float(fb):.6f} exact {fb}  >=1: {fb >= 1}')
    # sub-agreement with the landed hunt state (state27720all.json: 41 layers)
st = json.load(open(HERE + '/work/state27720all.json'))
fam27720 = {q: h for (q, h) in FAMS[27720]}
bad = [x for x in st if fam27720.get(x[0]) != x[1]]
log(f'   L=27720: landed anneal state ({len(st)} layers [q,h,U,V,W]) — h agreement: {"ALL AGREE" if not bad else bad[:5]}')

# monotonicity receipt: families nested along the 2,3,5,7,11-tower
log('[mono] nested-family monotone receipts (append structure):')
seq = [27720, 55440, 110880, 221760]
for a, b in zip(seq, seq[1:]):
    fa = set(map(tuple, FAMS[a])); fb_ = set(map(tuple, FAMS[b]))
    log(f'   family({a}) subset family({b}): {fa <= fb_}')

# ---------- Stage 4: dual-method samples ----------
log('[dual-A] Lemma A sample: |<2,3>_q| by BFS closure vs lcm(o2,o3), 300 primes spread over palette')
rng = sorted(rows)[::max(1, len(rows)//300)][:300]
badA = 0
for (q, h, o2, o3) in rng:
    # BFS closure of <2,3> mod q
    S = {1}; frontier = [1]
    while frontier:
        nf = []
        for x in frontier:
            for y in (x * 2 % q, x * 3 % q):
                if y not in S:
                    S.add(y); nf.append(y)
        frontier = nf
    if len(S) != h:
        badA += 1
        log(f'   MISMATCH q={q}: closure {len(S)} vs lcm {h}')
log(f'[dual-A] Lemma A sample: {len(rng)} primes, mismatches: {badA}')

log('[dual-B] order Method B (smallest divisor d | q-1 with a^d = 1) vs Method A, 500 primes')
def divisors(fac):
    ds = [1]
    for p, e in fac.items():
        ds = [d * p**k for d in ds for k in range(e + 1)]
    return sorted(ds)
rngB = sorted(rows)[::max(1, len(rows)//500)][:500]
badB = 0
for (q, h, o2, o3) in rngB:
    fac = factorize(q - 1)
    ds = divisors(fac)
    o2B = next(d for d in ds if pow(2, d, q) == 1)
    o3B = next(d for d in ds if pow(3, d, q) == 1)
    if (o2B, o3B) != (o2, o3):
        badB += 1
        log(f'   MISMATCH q={q}: methB {(o2B, o3B)} vs methA {(o2, o3)}')
log(f'[dual-B] order dual sample: {len(rngB)} primes, mismatches: {badB}')

# ---------- Stage 5: write artifacts ----------
with open(HERE + '/palette203_tier2.txt', 'w') as f:
    for (q, h, o2, o3) in rows:
        f.write(f'{q} {h} {o2} {o3}\n')
payload = {
    'qmax': QMAX, 'hmax': HMAX, 'rows': [[q, h, o2, o3] for (q, h, o2, o3) in rows],
    'budget_exact': [BUD.numerator, BUD.denominator],
    'budget_float': float(BUD),
    'slices': {str(x): [slice_budget(x, HMAX).numerator, slice_budget(x, HMAX).denominator] for x in slice_pts},
    'banked_repro': [bb.numerator, bb.denominator],
    'families': {str(L): FAMS[L] for L in FAMS},
    'fam_budgets': {str(L): [ (lambda fr: [fr.numerator, fr.denominator])(sum(Fraction(1, hh) for (_, hh) in FAMS[L])) ] for L in FAMS},
    'lemmaA_sample_mismatch': badA, 'orderB_sample_mismatch': badB,
    'nprimes_scanned': npr,
}
json.dump(payload, open(HERE + '/budget203_tiers.json', 'w'))
log(f'[write] palette203_tier2.txt + budget203_tiers.json written ({time.time()-T0:.1f}s total)')
LOG.close()
