#!/usr/bin/env python3
# hunt939band.py — Erdős #939 r=4 lane, W100/T8: THE BAND EXTENSION ENGINE.
#
# PROBLEM (verbatim from the lane records — hunt939c.py W61 header; the K60
# Lean kernel `rpow`): do there exist pairwise-coprime 4-powerful a, b with
# a+b also 4-powerful?  (4-powerful: every prime divisor p of n satisfies
# p^4 | n; the pairwise-coprime triple a+b=c, all three 4-powerful.)
#
# ARCHITECTURE (the certified pair-sieve, hunt939d.py W62 — the CORRECTED
# engine after the AUDIT939 enumeration bug):
#   * gen4: TRUE 4-powerful enumerator (exponents 4,5,6,... freely) — validated
#     FIVE ways: the K60 Lean census row at 1e4; an independent SPF-sieve
#     brute census at 2e6 (different algorithm class: full factorization of
#     every n); an independent iterative generator gen4_alt; the 2-adic class
#     identity A4(X) = Aodd(X) + sum_{g>=4} Aodd(X//2^g); back-agreement with
#     the W62 recorded counts at 1e13..1e19.
#   * The exhaustive box (SOUND & COMPLETE for pairwise-coprime triples with
#     c <= LIMIT; numpy uint64, exact — all intermediates bounded by LIMIT
#     <= 1e19 < 2^63):
#       EE pairs (both even) die by gcd >= 2 — never enumerated.
#       EO lane: e even 4-pow (=> 16|e), o odd 4-pow, c=e+o odd 4-pow;
#         c ≡ o (mod 16) automatic (16|e); sweep (o,c) in the same mod-16
#         bucket with c > o, test e = c-o for E-membership. Every EO solution
#         has c = o+e > o and c ≡ o (mod 16) => found exactly once.
#       OO lane: a,b odd, c=a+b even 4-pow => 16|c (K60 mod-16 obstruction)
#         => b ≡ -a (mod 16); sweep complementary buckets, b > a, a+b<=LIMIT,
#         test c for E-membership. Every OO solution found exactly once
#         (iterate over the smaller element).
#       a=1 included in O (the corner the prior engine omitted; 1 is
#         4-powerful vacuously per `rpow 4 1 = true`).
#     Pairwise coprimality ⟺ gcd(a,b)=1 (gcd(a,c)=gcd(a,b)=:g; K60 law).
#   * The certificate of each tier = its run log line: |L| census, EO/OO check
#     counts, sum-hit census (with gcd rejections), witnesses.
#
# PHASES (env PHASES, comma-separated; env TIERS for BOX, default "15,16"):
#   CAL    validation battery + per-decade sum-hit receipts (density law) +
#          the G_4 Euler-product constant (quick; battery refines).
#   R3CAL  the r=3 calibration box: same architecture, must rediscover the
#          certified witness 271^3 + 2^3*3^5*73^3 = 919^3 (c < 1e9).
#   BOX    one tier per exponent in TIERS; ckpt line per tier to
#          band939_ckpt.txt; log to hunt939band_output.txt (append if APPEND=1).
#   CEN    dual-generator census counts at 1e13..1e20.
import os, sys, time, math
from sympy import primerange, factorint
import numpy as np

REPO = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
LOG = None

def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True)
    if LOG is not None:
        LOG.write(s + '\n'); LOG.flush()

isqrt = math.isqrt
def iroot(n, k):
    """Integer k-th root (no gmpy2 in this sandbox: float seed + correction)."""
    if n <= 1:
        return max(0, n)
    x = int(round(float(n) ** (1.0 / k)))
    while x > 1 and x ** k > n:
        x -= 1
    while (x + 1) ** k <= n:
        x += 1
    return x

LEAN_CENSUS_R4 = [1, 16, 32, 64, 81, 128, 243, 256, 512, 625, 729, 1024, 1296, 2048,
                  2187, 2401, 2592, 3125, 3888, 4096, 5184, 6561, 7776, 8192, 10000]
W62_COUNTS = {13: 11653, 15: 40048, 16: 73698, 17: 135058, 18: 246652, 19: 449087}

# ----------------------------------------------------------------------------
# The 4-powerful enumerator (verbatim hunt939d.py — the certified correct one)
# ----------------------------------------------------------------------------
def gen4(limit, mod4=None):
    r4 = iroot(limit, 4)
    P = list(primerange(2, r4 + 2))
    if mod4 == 1:
        P = [p for p in P if p % 4 == 1]
    out = []
    ap = out.append
    def rec(i, val):
        ap(val)
        for j in range(i, len(P)):
            v = val * P[j] ** 4
            if v > limit:
                break
            while v <= limit:          # exponents 4, 5, 6, ... — THE FIX
                rec(j + 1, v)
                v *= P[j]
    rec(0, 1)
    out = [x for x in out if 1 < x <= limit]
    out.sort()
    return out

def gen4_alt(limit):
    """Independent code path: iterative stack + set-dedup (vs the recursive
    prime-by-prime descent of gen4). Same mathematical set, different traversal
    and different data structures."""
    r4 = iroot(limit, 4)
    P = list(primerange(2, r4 + 2))
    seen = set([1])
    stack = [1]
    while stack:
        v = stack.pop()
        for p in P:
            w = v * p ** 4
            if w > limit:
                break
            while w <= limit:
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
                w *= p
    return sorted(x for x in seen if 1 < x <= limit)

def gen4_count(limit):
    r4 = iroot(limit, 4)
    P = list(primerange(2, r4 + 2))
    cnt = [0]
    def rec(i, val):
        cnt[0] += 1
        for j in range(i, len(P)):
            v = val * P[j] ** 4
            if v > limit:
                break
            while v <= limit:
                rec(j + 1, v)
                v *= P[j]
    rec(0, 1)
    return cnt[0] - 1   # exclude the val=1 root visit

def gen_r(limit, r):
    """General r-powerful enumerator (r=3 calibration box)."""
    rr = iroot(limit, r)
    P = list(primerange(2, rr + 2))
    out = []
    ap = out.append
    def rec(i, val):
        ap(val)
        for j in range(i, len(P)):
            v = val * P[j] ** r
            if v > limit:
                break
            while v <= limit:
                rec(j + 1, v)
                v *= P[j]
    rec(0, 1)
    out = [x for x in out if 1 < x <= limit]
    out.sort()
    return out

# ----------------------------------------------------------------------------
# Independent census: brute trial-division factorization of every n (a third
# algorithm class: no enumeration recursion at all — every n factorized)
# ----------------------------------------------------------------------------
def brute_census_td(N):
    out = []
    primes_14 = list(primerange(2, iroot(N, 4) + 2))
    for n in range(16, N + 1):
        m = n
        ok = True
        for p in primes_14:
            if p * p * p * p > m:
                break
            if m % p == 0:
                e = 0
                while m % p == 0:
                    m //= p
                    e += 1
                if e < 4:
                    ok = False
                    break
        if ok and m > 1:
            ok = False   # a prime > n^(1/4) survives -> exponent 1 < 4
        if ok:
            out.append(n)
    return out

# ----------------------------------------------------------------------------
# Two-method witness verification (sympy + independent trial division to n^1/4)
# ----------------------------------------------------------------------------
def factor_m2(n, r=4):
    """Independent factorization by trial division to n^(1/r): COMPLETE for
    r-powerful n (all its prime factors satisfy p^r|n => p <= n^(1/r))."""
    n = int(n)
    f = {}
    for p in primerange(2, iroot(n, r) + 2):
        while n % p == 0:
            n //= p
            f[p] = f.get(p, 0) + 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def verify_triple(a, b, c, tag, r=4):
    log(f'  VERIFY[{tag}] a={a} b={b} c={c}')
    fa = factorint(a); fb = factorint(b); fc = factorint(c)
    ga = factor_m2(a, r); gb = factor_m2(b, r); gc = factor_m2(c, r)
    agree = (dict(fa) == ga and dict(fb) == gb and dict(fc) == gc)
    okv = lambda f: all(v >= r for v in f.values())   # empty (n=1) -> True
    m1 = okv(fa) and okv(fb) and okv(fc)
    m2 = okv(ga) and okv(gb) and okv(gc)
    cop = math.gcd(a, b) == 1 and math.gcd(a, c) == 1 and math.gcd(b, c) == 1
    ok = (a + b == c) and m1 and m2 and agree and cop
    log(f'    M1 (sympy): a={dict(fa)} b={dict(fb)} c={dict(fc)}')
    log(f'    M2 (trial div to n^(1/4)): a={ga} b={gb} c={gc}  agree={agree}')
    log(f'    a+b==c:{a+b==c}  m1:{m1} m2:{m2}  pairwise-coprime:{cop}')
    log(f'    *** WITNESS {tag} {"VERIFIED" if ok else "REJECTED"} ***')
    return ok

# ----------------------------------------------------------------------------
# The bucketed exhaustive box (r=4)
# ----------------------------------------------------------------------------
def box4(LIMIT, tag):
    t0 = time.time()
    L = gen4(LIMIT)
    E = [x for x in L if not (x & 1)]
    O = [1] + [x for x in L if (x & 1)]     # 1 included: the a=1 corner
    exp10 = int(round(math.log10(LIMIT)))
    E_np = np.array(E, dtype=np.uint64)
    nE = len(E)
    buckets = {r: np.array([o for o in O if (o & 15) == r], dtype=np.uint64)
               for r in (1, 3, 5, 7, 9, 11, 13, 15)}
    log(f'=== BOX[{tag}]: TRUE box c <= 1e{exp10}: |L|={len(L)} '
        f'(E={len(E)} even, O={len(O)} odd incl. 1) ===')
    log(f'[B{tag}] odd mod-16 buckets: ' +
        ' '.join(f'{r}:{buckets[r].size}' for r in (1, 3, 5, 7, 9, 11, 13, 15)))
    sumhits = []
    # ---- EO lane: (o, c) same mod-16 bucket, c > o, e = c - o in E ----
    nEO = 0
    tbeat = time.time(); nO = len(O)
    for io, o in enumerate(O):
        if io % 20000 == 0:
            log(f'[B{tag}] EO heartbeat {io}/{nO} ({time.time()-tbeat:.0f}s)')
        bk = buckets[o & 15]
        lo = int(np.searchsorted(bk, np.uint64(o), side='right'))
        if lo >= bk.size:
            continue
        cands = bk[lo:]
        diffs = cands - np.uint64(o)
        pos = np.searchsorted(E_np, diffs)
        np.clip(pos, 0, nE - 1, out=pos)
        hit = E_np[pos] == diffs
        nEO += int(cands.size)
        if hit.any():
            for k in np.nonzero(hit)[0]:
                c = int(cands[k]); e = int(diffs[k])
                sumhits.append((e, o, c))
    log(f'[B{tag}] EO lane: {nEO} (o,c) pair-checks; sum-hits so far {len(sumhits)}')
    # ---- OO lane: complementary mod-16 buckets, b > a, c = a+b in E ----
    nOO = 0
    tbeat = time.time()
    for ia, a in enumerate(O):
        if ia % 20000 == 0:
            log(f'[B{tag}] OO heartbeat {ia}/{nO} ({time.time()-tbeat:.0f}s)')
        bk = buckets[(-a) & 15]
        lo = int(np.searchsorted(bk, np.uint64(a), side='right'))
        hi = int(np.searchsorted(bk, np.uint64(LIMIT - a), side='right'))
        if lo >= hi:
            continue
        cands = bk[lo:hi]
        sums = cands + np.uint64(a)
        pos = np.searchsorted(E_np, sums)
        np.clip(pos, 0, nE - 1, out=pos)
        hit = E_np[pos] == sums
        nOO += int(cands.size)
        if hit.any():
            for k in np.nonzero(hit)[0]:
                b = int(cands[k]); c = int(sums[k])
                sumhits.append((a, b, c))
    log(f'[B{tag}] OO lane: {nOO} (a,b) pair-checks; total sum-hits {len(sumhits)}')
    ncop = 0; nrej = 0; wit = []
    for t in sumhits:
        g = math.gcd(t[0], t[1])
        if g == 1:
            ncop += 1
            wit.append(t)
            log(f'[B{tag}] *** WITNESS CANDIDATE {t} ***')
            verify_triple(t[0], t[1], t[2], f'BOX{tag}')
        else:
            nrej += 1
    log(f'[B{tag}] sum-hit census: {len(sumhits)} total; {ncop} COPRIME '
        f'(witnesses); {nrej} rejected (gcd > 1). First 12:')
    for t in sumhits[:12]:
        log(f'[B{tag}]   sum-hit: {t[0]} + {t[1]} = {t[2]}  (gcd = {math.gcd(t[0], t[1])})')
    # tier bracket: largest 4-powerful <= LIMIT and smallest > LIMIT
    L2 = gen4(int(LIMIT * 1.02) + 1)
    below = max(x for x in L2 if x <= LIMIT)
    above = min(x for x in L2 if x > LIMIT)
    log(f'[B{tag}] bracket: largest 4-powerful <= 1e{exp10} = {below}; '
        f'smallest above = {above}')
    dt = time.time() - t0
    ckpt = (f'BAND939 TIER {exp10}: LIMIT=1e{exp10} |L|={len(L)} E={len(E)} '
            f'O={len(O)} EO_checks={nEO} OO_checks={nOO} sumhits={len(sumhits)} '
            f'coprime_witnesses={len(wit)} bracket=[{below},{above}] t={dt:.1f}s')
    log('[ckpt] ' + ckpt)
    with open(os.path.join(REPO, 'band939_ckpt.txt'), 'a') as fh:
        fh.write(ckpt + '\n')
    return wit

# ----------------------------------------------------------------------------
# The r=3 calibration box (same architecture, mod-8 lanes)
# ----------------------------------------------------------------------------
def box_r3(LIMIT):
    t0 = time.time()
    L = gen_r(LIMIT, 3)
    E = [x for x in L if not (x & 1)]
    O = [1] + [x for x in L if (x & 1)]
    E_np = np.array(E, dtype=np.uint64)
    nE = len(E)
    bk8 = {r: np.array([o for o in O if (o & 7) == r], dtype=np.uint64)
           for r in (1, 3, 5, 7)}
    log(f'=== R3CAL: r=3 box c <= {LIMIT:g}: |L|={len(L)} (E={len(E)}, O={len(O)}) ===')
    log(f'[R3] 3-powerful mod-8 buckets: ' +
        ' '.join(f'{r}:{bk8[r].size}' for r in (1, 3, 5, 7)))
    hits = []
    nEO = 0; nOO = 0
    for o in O:                                    # EO: c ≡ o (mod 8)
        bk = bk8[o & 7]
        lo = int(np.searchsorted(bk, np.uint64(o), side='right'))
        if lo >= bk.size:
            continue
        cands = bk[lo:]
        diffs = cands - np.uint64(o)
        pos = np.searchsorted(E_np, diffs)
        np.clip(pos, 0, nE - 1, out=pos)
        hit = E_np[pos] == diffs
        nEO += int(cands.size)
        if hit.any():
            for k in np.nonzero(hit)[0]:
                hits.append((int(diffs[k]), o, int(cands[k])))
    for a in O:                                    # OO: b ≡ -a (mod 8)
        bk = bk8[(-a) & 7]
        lo = int(np.searchsorted(bk, np.uint64(a), side='right'))
        hi = int(np.searchsorted(bk, np.uint64(LIMIT - a), side='right'))
        if lo >= hi:
            continue
        cands = bk[lo:hi]
        sums = cands + np.uint64(a)
        pos = np.searchsorted(E_np, sums)
        np.clip(pos, 0, nE - 1, out=pos)
        hit = E_np[pos] == sums
        nOO += int(cands.size)
        if hit.any():
            for k in np.nonzero(hit)[0]:
                hits.append((a, int(cands[k]), int(sums[k])))
    log(f'[R3] EO={nEO} OO={nOO} checks; sum-hits {len(hits)}')
    for t in hits[:20]:
        log(f'[R3]   sum-hit: {t[0]} + {t[1]} = {t[2]}  gcd={math.gcd(t[0], t[1])}')
    cop = [t for t in hits if math.gcd(t[0], t[1]) == 1]
    log(f'[R3] coprime triples found: {len(cop)}')
    target = (271 ** 3, 2 ** 3 * 3 ** 5 * 73 ** 3, 919 ** 3)
    found = any(tuple(sorted(t[:2])) + (t[2],) == target for t in cop)
    log(f'[R3] CALIBRATION TARGET 271^3 + 2^3*3^5*73^3 = 919^3: '
        f'{target[0]} + {target[1]} = {target[2]}  found={found}')
    for t in cop:
        log(f'[R3] *** WITNESS {t} ***')
        verify_triple(t[0], t[1], t[2], 'R3CAL', r=3)
    log(f'[R3] r3cal done ({time.time()-t0:.1f}s)')
    return cop

# ----------------------------------------------------------------------------
# Brute all-lane reference (a < b; includes EE) — cross-validation + receipts
# ----------------------------------------------------------------------------
def brute_box_all(LIMIT, decs=()):
    L = [1] + gen4(LIMIT)     # 1 included, matching the box's a=1 corner
    Lset = set(L) - {1}
    hits = []
    for i, a in enumerate(L):
        if 2 * a > LIMIT:
            break
        for b in L[i + 1:]:
            if a + b > LIMIT:
                break
            if (a + b) in Lset:
                hits.append((a, b, a + b))
    lane = lambda x, y: 'EE' if not (x & 1) and not (y & 1) else \
                         ('OO' if (x & 1) and (y & 1) else 'EO')
    log(f'[brute] all-lane (a<b) box <= {LIMIT:g}: |L|={len(L)}, '
        f'sum-hits {len(hits)}')
    if decs:
        for k in decs:
            sub = [t for t in hits if 10 ** k <= t[2] < 10 ** (k + 1)]
            lanes = {}
            for t in sub:
                lanes[lane(t[0], t[1])] = lanes.get(lane(t[0], t[1]), 0) + 1
            log(f'[brute] sum-hits c in [1e{k}, 1e{k+1}): {len(sub)}  '
                f'by-lane {lanes}')
    for t in hits[:8]:
        log(f'[brute]   {t[0]} + {t[1]} = {t[2]}  lane={lane(t[0], t[1])} '
            f'gcd={math.gcd(t[0], t[1])}')
    copr = [t for t in hits if math.gcd(t[0], t[1]) == 1]
    log(f'[brute] coprime among them: {len(copr)}')
    return hits

# ----------------------------------------------------------------------------
# The G_4 Euler product (quick; battery refines): prod_p (1+p^-5/4+p^-3/2+p^-7/4)
# ----------------------------------------------------------------------------
def G4_constant(pmax=100000):
    s = 1.0
    for p in primerange(2, pmax):
        lp = math.log(p)
        s *= 1.0 + math.exp(-1.25 * lp) + math.exp(-1.5 * lp) + math.exp(-1.75 * lp)
    # tail: sum_{p>pmax} p^-5/4 + p^-3/2 + p^-7/4  ~  integral with ln-t
    lp = math.log(pmax)
    tail = (4.0 * pmax ** -0.25 / lp) + (2.0 * pmax ** -0.5 / lp) \
           + ((4.0 / 3.0) * pmax ** -0.75 / lp)
    return s * math.exp(tail)

# ----------------------------------------------------------------------------
def phase_CAL():
    log('=== PHASE CAL: validation battery ===')
    got = gen4(10 ** 4)
    log(f'[A] gen4(1e4) == K60 Lean census row (excl. 1): {got == LEAN_CENSUS_R4[1:]}')
    gA = gen4_alt(10 ** 6)
    g1 = gen4(10 ** 6)
    log(f'[A] gen4_alt(1e6) == gen4(1e6): {gA == g1} ({len(g1)} values)')
    spf = brute_census_td(2 * 10 ** 6)
    log(f'[A] brute trial-division census at 2e6 == gen4(2e6): '
        f'{spf == gen4(2 * 10 ** 6)} ({len(spf)} values)')
    a13 = gen4(10 ** 13)
    odd13 = [x for x in a13 if x & 1]
    # identity: class gamma >= 4 contributes {1} (m=1 -> n=2^gamma) plus the
    # odd 4-powerfuls <= 1e13/2^gamma
    classes = 0
    g = 4
    while 10 ** 13 // 2 ** g >= 1:
        classes += 1 + len([x for x in gen4(10 ** 13 // 2 ** g) if x & 1])
        g += 1
    ident = len(a13) == len(odd13) + classes
    log(f'[A] 2-adic class identity A4(1e13) = Aodd + sum_g (1 + Aodd(1e13/2^g)): '
        f'{ident} (|L|={len(a13)}, odd={len(odd13)}, class-sum={classes})')
    # box-vs-brute cross-validation at 1e7 (all-lane brute reference)
    ref = brute_box_all(10 ** 7)
    refmix = sorted([tuple(sorted(t[:2])) + (t[2],) for t in ref
                     if (t[0] & 1) != (t[1] & 1) or (t[0] & 1) and (t[1] & 1)])
    boxw = []
    Lx = gen4(10 ** 7)
    Ox = [1] + [x for x in Lx if x & 1]
    Ex = [x for x in Lx if not (x & 1)]
    E_npx = np.array(Ex, dtype=np.uint64); nEx = len(Ex)
    obx = {r: np.array([o for o in Ox if (o & 15) == r], dtype=np.uint64)
           for r in (1, 3, 5, 7, 9, 11, 13, 15)}
    for o in Ox:
        bk = obx[o & 15]
        lo = int(np.searchsorted(bk, np.uint64(o), side='right'))
        if lo >= bk.size:
            continue
        cands = bk[lo:]
        diffs = cands - np.uint64(o)
        pos = np.searchsorted(E_npx, diffs)
        np.clip(pos, 0, nEx - 1, out=pos)
        hit = E_npx[pos] == diffs
        for k in np.nonzero(hit)[0]:
            c = int(cands[k]); e = int(diffs[k])
            boxw.append(tuple(sorted((e, o))) + (c,))
    for a in Ox:
        bk = obx[(-a) & 15]
        lo = int(np.searchsorted(bk, np.uint64(a), side='right'))
        hi = int(np.searchsorted(bk, np.uint64(10 ** 7 - a), side='right'))
        if lo >= hi:
            continue
        cands = bk[lo:hi]
        sums = cands + np.uint64(a)
        pos = np.searchsorted(E_npx, sums)
        np.clip(pos, 0, nEx - 1, out=pos)
        hit = E_npx[pos] == sums
        for k in np.nonzero(hit)[0]:
            boxw.append((a, int(cands[k]), int(sums[k])))
    okx = sorted(set(boxw)) == refmix
    log(f'[A] bucketed lanes == brute (EO+OO mixed/odd sum-hits) at 1e7: {okx} '
        f'({len(set(boxw))} vs {len(refmix)})')
    if not okx:
        log(f'[A]   lane-only: {sorted(set(boxw) - set(refmix))}')
        log(f'[A]   brute-only: {sorted(set(refmix) - set(boxw))}')
    # per-decade sum-hit receipts for the density law
    brute_box_all(10 ** 10, decs=(8, 9))
    # the G_4 quick constant
    g4 = G4_constant(100000)
    log(f'[A] G_4 = prod_p (1 + p^-5/4 + p^-3/2 + p^-7/4) ~ {g4:.4f} '
        f'(primes to 1e5 + integral tail)')
    log(f'[A] CAL done ({time.time()-T0:.1f}s)')

def phase_R3CAL():
    box_r3(10 ** 9)

def phase_BOX(tiers):
    for k in tiers:
        box4(10 ** int(k), str(k))

def phase_CEN():
    for k in (13, 15, 16, 17, 18, 19):
        t = time.time()
        L = gen4(10 ** k)
        La = gen4_alt(10 ** k) if k <= 16 else None
        both = (La == L) if La is not None else None
        w62 = W62_COUNTS.get(k)
        log(f'[CEN] 4-powerful <= 1e{k}: {len(L)}  '
            f'(gen4_alt agrees: {both}; W62 back-agreement: {len(L) == w62}) '
            f'({time.time()-t:.1f}s)')
    c20 = gen4_count(10 ** 20)
    log(f'[CEN] 4-powerful <= 1e20 (count-only): {c20}')

# ----------------------------------------------------------------------------
# phase CEN2 (W100/T8 continuation): THE CENSUS PUSH past 1e20 — dual
# generators (recursive descent vs iterative set-based) at 1e19/1e20/1e21,
# count-only frontier at 1e22/1e23, and the effective-constant trend table
# (the density law's census side: A4(x)/x^(1/4) -> G_4 ~ 9.712 from below).
# ----------------------------------------------------------------------------
def phase_CEN2():
    counts = {}
    for k in (13, 15, 16, 17, 18):
        counts[k] = gen4_count(10 ** k)
    for k in (19, 20, 21):
        t = time.time()
        L = gen4(10 ** k)
        La = gen4_alt(10 ** k)
        dual = (La == L)
        counts[k] = len(L)
        dt = time.time() - t
        log(f'[CEN2] 4-powerful <= 1e{k}: {len(L)}  dual gen4==gen4_alt: {dual} '
            f'({dt:.1f}s)')
        with open(os.path.join(REPO, 'band939_ckpt.txt'), 'a') as fh:
            fh.write(f'CEN939 TIER {k}: LIMIT=1e{k} count={len(L)} '
                     f'dual_generators_agree={dual} t={dt:.1f}s\n')
        del L, La
    for k in (22, 23):
        t = time.time()
        c = gen4_count(10 ** k)
        counts[k] = c
        dt = time.time() - t
        log(f'[CEN2] 4-powerful <= 1e{k} (count-only frontier): {c}  ({dt:.1f}s)')
        with open(os.path.join(REPO, 'band939_ckpt.txt'), 'a') as fh:
            fh.write(f'CEN939 TIER {k}: LIMIT=1e{k} count={c} count_only=True '
                     f't={dt:.1f}s\n')
    log('[CEN2] effective constant trend A4(1e{k})/10^(k/4) '
        '(density law calibration; target G_4 ~ 9.712):')
    for k in sorted(counts):
        eff = counts[k] / 10 ** (k / 4)
        log(f'[CEN2]   k={k}: A4={counts[k]}  A4/10^(k/4) = {eff:.4f}')

def main():
    global LOG
    phases = os.environ.get('PHASES', 'CAL').split(',')
    mode = 'a' if os.environ.get('APPEND') == '1' else 'w'
    LOG = open(os.path.join(REPO, 'hunt939band_output.txt'), mode)
    log(f'hunt939band start (phases {phases}); python {sys.version.split()[0]}')
    if 'CAL' in phases:
        phase_CAL()
    if 'R3CAL' in phases:
        phase_R3CAL()
    if 'BOX' in phases:
        phase_BOX([t for t in os.environ.get('TIERS', '15,16').split(',') if t])
    if 'CEN' in phases:
        phase_CEN()
    if 'CEN2' in phases:
        phase_CEN2()
    log(f'hunt939band total {time.time()-T0:.1f}s')
    LOG.close()

if __name__ == '__main__':
    main()
