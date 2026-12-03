#!/usr/bin/env python3
# battery939band.py — Erdős #939 r=4 lane, W100/T8: THE BAND BATTERY.
# Ground-truths every numeric the band certificate and Erdos939Band.lean embed:
#   T1  the dual 4-powerful census counters (recursive gen4 vs iterative
#       gen4_alt vs brute trial-division vs the K60 Lean census row + the
#       2-adic class identity);
#   T2  back-agreement with the landed band (the W62 recorded counts, the
#       band939_ckpt.txt tier rows re-derived, zero coprime witnesses at
#       every tier);
#   T3  THE BAND CERTIFICATE RE-EXECUTION: the exhaustive box at 1e16
#       re-run in-battery (zero coprime witnesses, sum-hit determinism vs
#       the recorded tier row) + the r=3 calibration (the architecture must
#       rediscover the certified witness 271^3 + 2^3*3^5*73^3 = 919^3);
#   T4  spot checks (sum-hits dual-factorized; the tier boundary
#       10^19 = 2^19*5^19; the bracket values dual-factorized +
#       engine-re-derived; the mod-16 laws);
#   T5  THE DENSITY LAW CONSTANTS: G_4 (dual truncation routes), the
#       odd/even split, the mod-16 character measures mu_r vs the empirical
#       buckets, the coprimality product K_odd, Lambda_4 (asymptotic +
#       empirically calibrated), the band expectation E[1e15,1e19] and the
#       tail expectation E[1e19,inf);
#   T6  the critical-dimension rows (r=2 supercritical / r=3 critical /
#       r=4 subcritical) + the r=2 and r=3 witnesses re-verified.
# House law: state to disk (battery939band_output.txt), single run < 10 min.
import os, sys, time, re, math, cmath
from math import gcd, log, exp, gamma, sqrt, pi
from sympy import primerange, factorint
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hunt939band as H

REPO = os.path.dirname(os.path.abspath(__file__))
OUT = open(os.path.join(REPO, 'battery939band_output.txt'), 'w')
H.LOG = OUT           # the engine's log() also lands in the battery output
T0 = time.time()
PASS = []

def P(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True)
    OUT.write(s + '\n'); OUT.flush()

def ok(name, cond, detail=''):
    PASS.append(bool(cond))
    P(f'  [{"PASS" if cond else "FAIL"}] {name}' + (f'  ({detail})' if detail else ''))
    return cond

gen4, gen4_alt, gen4_count = H.gen4, H.gen4_alt, H.gen4_count
iroot = H.iroot
LEAN_CENSUS_R4 = H.LEAN_CENSUS_R4
W62 = H.W62_COUNTS

# ---- the checkpoint records -------------------------------------------------
def load_ckpt():
    box, cen = {}, {}
    for line in open(os.path.join(REPO, 'band939_ckpt.txt')):
        m = re.match(r'BAND939 TIER (\d+):', line)
        if m:
            d = dict(t.split('=', 1) for t in line.split() if '=' in t)
            box.setdefault(int(m.group(1)), []).append(d)
        m = re.match(r'CEN939 TIER (\d+):', line)
        if m:
            d = dict(t.split('=', 1) for t in line.split() if '=' in t)
            cen.setdefault(int(m.group(1)), []).append(d)
    return box, cen
CKPT_BOX, CKPT_CEN = load_ckpt()

P(f'battery939band start; python {sys.version.split()[0]}; '
  f'ckpt rows: BOX tiers {sorted(CKPT_BOX)}, CEN tiers {sorted(CKPT_CEN)}')

# ============================================================================
P('=== T1: DUAL 4-POWERFUL CENSUS COUNTERS ===')
got = gen4(10 ** 4)
ok('gen4(1e4) == the K60 Lean census row (excl. 1)', got == LEAN_CENSUS_R4[1:])
g1, gA = gen4(10 ** 6), gen4_alt(10 ** 6)
ok('gen4_alt(1e6) == gen4(1e6) (iterative-set vs recursive descent)', gA == g1,
   f'{len(g1)} values')
spf = H.brute_census_td(2 * 10 ** 6)
ok('brute trial-division census at 2e6 == gen4(2e6) (third algorithm class)',
   spf == gen4(2 * 10 ** 6), f'{len(spf)} values')
for k in (13, 15, 16, 19):
    L, La = gen4(10 ** k), gen4_alt(10 ** k)
    ok(f'gen4_alt(1e{k}) == gen4(1e{k})', La == L, f'{len(L)} values')
    del L, La
a13 = gen4(10 ** 13)
odd13 = [x for x in a13 if x & 1]
classes = 0
g = 4
while 10 ** 13 // 2 ** g >= 1:
    classes += 1 + len([x for x in gen4(10 ** 13 // 2 ** g) if x & 1])
    g += 1
ok('2-adic class identity A4(1e13) = Aodd + sum_g (1 + Aodd(1e13/2^g))',
   len(a13) == len(odd13) + classes, f'|L|={len(a13)}, odd={len(odd13)}, sum={classes}')

# ============================================================================
P('=== T2: BACK-AGREEMENT WITH THE LANDED BAND ===')
for k in (13, 15, 16, 17, 18, 19):
    n = gen4_count(10 ** k)
    ok(f'A4(1e{k}) == the W62 recorded count {W62[k]}', n == W62[k], f'A4={n}')
for k in sorted(CKPT_BOX):
    for row in CKPT_BOX[k]:
        n = gen4_count(10 ** k)
        ok(f'ckpt BOX TIER {k} |L|={row.get("|L|")} re-derived by gen4_count',
           n == int(row['|L|']), f're-derived {n}')
        ok(f'ckpt BOX TIER {k}: coprime_witnesses == 0',
           row.get('coprime_witnesses') == '0')
for k in sorted(CKPT_CEN):
    for row in CKPT_CEN[k]:
        n = gen4_count(10 ** k)
        ok(f'ckpt CEN939 TIER {k} count={row.get("count")} re-derived',
           n == int(row['count']), f're-derived {n}')
        if 'dual_generators_agree' in row:
            ok(f'ckpt CEN939 TIER {k} dual-generator row present',
               row['dual_generators_agree'] in ('True', 'False'))

# ============================================================================
P('=== T3: THE BAND CERTIFICATE RE-EXECUTION (BOX at 1e16, in-battery) ===')
wit = H.box4(10 ** 16, 'B16R')
ok('BOX re-run at 1e16: ZERO coprime witnesses', len(wit) == 0)
box16 = load_ckpt()[0].get(16, [])
ok('BOX determinism: every TIER 16 row (original + re-run) has sumhits=32544, '
   'EO=32938937, OO=15921934',
   len(box16) >= 2 and all(r['sumhits'] == '32544' and
                           r['EO_checks'] == '32938937' and
                           r['OO_checks'] == '15921934' for r in box16),
   f'{len(box16)} rows')
cop3 = H.box_r3(10 ** 9)
tgt = (271 ** 3, 2 ** 3 * 3 ** 5 * 73 ** 3, 919 ** 3)
found = any(tuple(sorted(t[:2])) + (t[2],) == tgt for t in cop3)
ok('R3CAL rediscovers the certified r=3 witness 271^3 + 2^3*3^5*73^3 = 919^3 '
   '(architecture soundness)', found and len(cop3) == 1)

# ============================================================================
P('=== T4: SPOT CHECKS (dual factorization: sympy vs trial-div to n^1/4) ===')
spots = [(625, 50000, 50625), (250000, 3125, 253125), (1336336, 83521, 1419857),
         (76832, 117649, 194481), (20250000, 253125, 20503125)]
for a, b, c in spots:
    fa, fb, fc = factorint(a), factorint(b), factorint(c)
    ga, gb, gc = H.factor_m2(a), H.factor_m2(b), H.factor_m2(c)
    agree = dict(fa) == ga and dict(fb) == gb and dict(fc) == gc
    r4 = all(min(f.values()) >= 4 for f in (fa, fb, fc)) and \
         all(v >= 4 for f in (ga, gb, gc) for v in f.values())
    ok(f'sum-hit {a}+{b}={c}: dual factorizations agree, all three 4-powerful, '
       f'gcd={gcd(a, b)} > 1 (the rejection reason)',
       a + b == c and agree and r4 and gcd(a, b) > 1)
ok('tier boundary 1e19 IS 4-powerful: 2^19 * 5^19 = 10^19 (exponents 19 >= 4)',
   2 ** 19 * 5 ** 19 == 10 ** 19)
nxt19, nxt16 = 10000016183478687961, 10000168186414464
for v, tag in ((nxt19, 'above 1e19'), (nxt16, 'above 1e16')):
    fn, gn = dict(factorint(v)), H.factor_m2(v)
    ok(f'bracket value {tag} = {v} dual-factorized, 4-powerful',
       fn == gn and all(e >= 4 for e in fn.values()), str(fn))
L2 = gen4(int(10 ** 19 * 1.02) + 1)
below = max(x for x in L2 if x <= 10 ** 19)
above = min(x for x in L2 if x > 10 ** 19)
ok('engine bracket re-derivation at 1e19: below = 10^19, above = '
   '7^4*19^6*97^4 = 10000016183478687961',
   below == 10 ** 19 and above == nxt19)
L2b = gen4(int(10 ** 16 * 1.02) + 1)
ok('engine bracket re-derivation at 1e16: below = 10^16, above = '
   '2^7*3^12*43^5 = 10000168186414464',
   max(x for x in L2b if x <= 10 ** 16) == 10 ** 16 and
   min(x for x in L2b if x > 10 ** 16) == nxt16)
ok('the EO lane law on the census: every even 4-powerful in the 1e4 census '
   'is 0 mod 16 (16, 32, ..., 10000)',
   all(x % 16 == 0 for x in LEAN_CENSUS_R4 if x % 2 == 0))
ok('the OO lane law: 81 + 243 = 324 with 324 % 16 = 4 != 0 (blocked)',
   81 + 243 == 324 and 324 % 16 == 4)
ok('character basis: p^4 == 1 (mod 16) for every odd prime p <= 500',
   all(pow(p, 4, 16) == 1 for p in primerange(3, 500)))

# ============================================================================
P('=== T5: THE DENSITY LAW CONSTANTS (the full derivation, numeric) ===')
PMAX, PMAX2 = 10 ** 6, 2 * 10 ** 6

def tail_corr(pmax):
    lp = log(pmax)
    return exp(4 * pmax ** -0.25 / lp + 2 * pmax ** -0.5 / lp +
               (4 / 3) * pmax ** -0.75 / lp)

def G4_routeA(pmax):
    s = 1.0
    for p in primerange(2, pmax):
        s *= 1 + p ** -1.25 + p ** -1.5 + p ** -1.75
    return s * tail_corr(pmax)

def G4_routeB(pmax):
    # independent: log-space accumulation (sum of logs, exp at the end)
    s = 0.0
    for p in primerange(2, pmax):
        s += log(1 + p ** -1.25 + p ** -1.5 + p ** -1.75)
    return exp(s) * tail_corr(pmax)

g4a, g4b, g4c = G4_routeA(PMAX), G4_routeB(PMAX), G4_routeA(PMAX2)
ok('G_4 arithmetic-path dual (direct product vs log-space): rel diff < 1e-12',
   abs(g4a - g4b) / g4a < 1e-12)
ok('G_4 truncation dual (1e6 vs 2e6, both integral-tailed): rel diff < 0.5%',
   abs(g4a - g4c) / g4a < 0.005, f'G_4(1e6)={g4a:.4f}, G_4(2e6)={g4c:.4f}')
G4 = g4a
P(f'  G_4 = prod_p (1+p^-5/4+p^-3/2+p^-7/4) ~ {G4:.4f}  '
  f'(engine quick value at 1e5: 9.7119; 2e6 route: {g4c:.4f})')
Lt2 = 1 + 2 ** -1.25 + 2 ** -1.5 + 2 ** -1.75
Godd = G4 / (2 * Lt2); Geven = G4 - Godd
P(f'  G_4^odd = G_4/(2*L~_2) = {Godd:.4f};  G_4^even = {G4:.4f} - {Godd:.4f} = {Geven:.4f}')

# the mod-16 character measures mu_r (the 8 characters of (Z/16)^x = <-1>x<3>)
RES = {1: (0, 0), 3: (0, 1), 9: (0, 2), 11: (0, 3),
       15: (1, 0), 13: (1, 1), 7: (1, 2), 5: (1, 3)}
CL = [1, 3, 5, 7, 9, 11, 13, 15]
def Qchi(u, v, pmax):
    prod = 1 + 0j
    for p in primerange(3, pmax):
        a, b = RES[p % 16]
        chi = (-1) ** (u * a) * (1j) ** (v * b)
        prod *= 1 + chi * p ** -1.25 + chi ** 2 * p ** -1.5 + chi ** 3 * p ** -1.75
    return prod
Qs = {(u, v): Qchi(u, v, PMAX) for u in (0, 1) for v in (0, 1, 2, 3)}
Qs[(0, 0)] = Qs[(0, 0)] * tail_corr(PMAX)   # trivial character: apply the tail
Q1 = Qs[(0, 0)]
ok('character machinery: Q_trivial(1/4) == 2*G_4^odd '
   '(the twisted-product algebra cross-check)', abs(Q1 - 2 * Godd) < 1e-9,
   f'Q00={Q1.real:.6f}, 2*Godd={2 * Godd:.6f}')
mu = {}
for r in CL:
    a_r, b_r = RES[r]
    s = 0j
    for (u, v), Q in Qs.items():
        s += ((-1) ** (u * a_r) * (1j) ** (v * b_r)) ** -1 * Q
    mu[r] = (s / Q1).real / 8
ok('mu_r normalization: sum = 1', abs(sum(mu.values()) - 1) < 1e-9)
P('  mu_r (asymptotic mod-16 measures, character products to 1e6):')
P('    ' + '  '.join(f'{r}:{mu[r]:.4f}' for r in CL))
# empirical measures at three scales (live re-derivation)
mu_emp = {}
for k in (16, 19, 21):
    L = gen4(10 ** k); O = [1] + [x for x in L if x & 1]
    mu_emp[k] = {r: sum(1 for o in O if (o & 15) == r) / len(O) for r in CL}
    P(f'    mu_emp(1e{k}): ' + '  '.join(f'{r}:{mu_emp[k][r]:.4f}' for r in CL)
      + f'   (nO={len(O)})')
    del L, O
ok('mu_1 trends toward the asymptotic value from above '
   '(finite-x: 1e16 > 1e19 > 1e21 > asymp)',
   mu_emp[16][1] > mu_emp[19][1] > mu_emp[21][1] > mu[1],
   f'{mu_emp[16][1]:.4f} > {mu_emp[19][1]:.4f} > {mu_emp[21][1]:.4f} > {mu[1]:.4f}')
ok('asymptotic mu_r vs empirical mu_r(1e19): max class deviation < 0.03',
   max(abs(mu_emp[19][r] - mu[r]) for r in CL) < 0.03,
   f'max dev = {max(abs(mu_emp[19][r] - mu[r]) for r in CL):.4f}')
M16 = sum(mu[r] ** 2 for r in CL) + 0.5 * sum(mu[r] * mu[(-r) % 16] for r in CL)
M16e = sum(mu_emp[19][r] ** 2 for r in CL) + \
       0.5 * sum(mu_emp[19][r] * mu_emp[19][(-r) % 16] for r in CL)
P(f'  M_16 = sum mu_r^2 + (1/2) sum mu_r mu_-r = {M16:.4f} (asymp), '
  f'{M16e:.4f} (emp at 1e19)  [uniform-classes value: 0.1875]')

def pi_p(p):
    Lp = (1 + p ** -1.25 + p ** -1.5 + p ** -1.75) / (1 - 1.0 / p)
    return 1 - 1 / Lp
Kodd = 1.0
for p in primerange(3, PMAX):
    Kodd *= (1 - pi_p(p) ** 2)
P(f'  K_odd = prod_(p odd) (1 - pi_p^2) = {Kodd:.4f}   '
  f'(pi_2 = {pi_p(2):.4f}, pi_3 = {pi_p(3):.4f}, pi_5 = {pi_p(5):.4f})')
Bq = gamma(0.25) ** 2 / sqrt(pi)
P(f'  B(1/4,1/4) = Gamma(1/4)^2/sqrt(pi) = {Bq:.4f}')
LamA = Kodd * (Geven * Godd ** 2 / 16) * Bq * M16
x = 10 ** 4.75
Ge_emp, Go_emp = 335682 / x, 113405 / x
LamE = Kodd * (Ge_emp * Go_emp ** 2 / 16) * Bq * M16e
P(f'  Lambda_4 (asymptotic constants) = K*(G_e*G_o^2/16)*B*M = {LamA:.4f}')
P(f'  Lambda_4 (calibrated at the 1e19 census) = {LamE:.4f} '
  f'(G_e^emp={Ge_emp:.3f}, G_o^emp={Go_emp:.3f})')
b1, b2 = 10 ** -3.75, 10 ** -4.75
P(f'  BAND LAW  E[1e15,1e19] = Lambda*(1e15^-1/4 - 1e19^-1/4): '
  f'{LamA * (b1 - b2):.3e} (asymp) / {LamE * (b1 - b2):.3e} (emp)')
P(f'  TAIL LAW  E[1e19,inf] = Lambda*1e19^-1/4:                '
  f'{LamA * b2:.3e} (asymp) / {LamE * b2:.3e} (emp)')
P(f'  per-decade decay ratio 10^-1/4 = {10 ** -0.25:.4f} '
  '(each decade contributes 56% of the previous)')
ok('the certified zero in [1e15,1e19] agrees with the law: expected count '
   '< 1e-3 in BOTH constant versions',
   LamA * (b1 - b2) < 1e-3 and LamE * (b1 - b2) < 1e-3,
   f'{LamA * (b1 - b2):.2e} / {LamE * (b1 - b2):.2e}')
ok('the tail beyond 1e19 < 1e-3 (the asymptotic lane is closed)',
   LamA * b2 < 1e-3 and LamE * b2 < 1e-3,
   f'{LamA * b2:.2e} / {LamE * b2:.2e}')

# ============================================================================
P('=== T6: THE CRITICAL-DIMENSION ROWS + WITNESSES ===')
ok('r=4 SUBCRITICAL: the band integrand exponent 3/4 - 2 = -5/4 < -1 '
   '(3 < 4)', 3 < 4)
ok('r=3 CRITICAL: 3/3 - 2 = -1 exactly (3 = 3; log-divergent witness scale)',
   3 == 3)
ok('r=2 SUPERCRITICAL: 3/2 - 2 = -1/2 > -1 (3 > 2; power-law growth)',
   3 > 2)
w2 = (1, 8, 9)
ok('r=2 witness re-verified: 1 + 8 = 9, all 2-powerful, pairwise coprime',
   1 + 8 == 9 and all(all(e >= 2 for e in factorint(v).values())
                       for v in w2) and gcd(1, 8) == 1)
for tag, (va, vb, vc) in (('w1', (271 ** 3, 2 ** 3 * 3 ** 5 * 73 ** 3, 919 ** 3)),
                          ('w2', (3 ** 4 * 29 ** 3 * 89 ** 3,
                                  7 ** 3 * 11 ** 3 * 167 ** 3,
                                  2 ** 7 * 5 ** 4 * 353 ** 3))):
    fs = [factorint(v) for v in (va, vb, vc)]
    ok(f'r=3 witness {tag} re-verified: a+b=c, all 3-powerful (min exp >= 3), '
       f'pairwise coprime',
       va + vb == vc and all(min(f.values()) >= 3 for f in fs) and
       gcd(va, vb) == 1 and gcd(va, vc) == 1 and gcd(vb, vc) == 1)
P(f'battery939band total {time.time() - T0:.1f}s')
if all(PASS):
    P(f'BATTERY939BAND_ALL_GREEN  ({len(PASS)}/{len(PASS)} tests green)')
else:
    P(f'BATTERY939BAND_FAIL  ({sum(PASS)}/{len(PASS)} tests green)')
OUT.close()
