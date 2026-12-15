#!/usr/bin/env python3
"""battery289hybrid.py — D09 SYNTHESIZER BATTERY (FULL-ASSAULT-S110 / p09-erdos-289).

TWO HYBRID LAWS UNDER TEST (Boss-owned; alien parents named in SYNTHESIZER.md):

HYBRID-1  THE EXTINCTION PAVING LAW
  (alien: Bertrand-Chebyshev + Sylvester + Kuerchak)  ⊗  (Boss: T9 unique-divisor paving)
  For every window W=[a,c] with 2<=a<c: sigma(W) is NOT dyadic; constructively,
  a unique-divisor ODD prime p (element n, depth e) is exhibited with
  v_p(sigma(W)) = -e < 0  (the T9 paving cell). Branches:
    BERTRAND  2a<=c : p in (c/2, c)                     [Bertrand's postulate]
    SYLVESTER a>=l+1 : p >= l dividing an element       [Sylvester 1892]
    BORDER    a==l   : p >= l from the last l-1 elements [Sylvester on l-1]

HYBRID-2  THE CROSS-PAVING SYMMETRY LAW
  (alien: Erdos-Graham 1980)  ⊗  (Boss: T10 seam + T8 equal towers)
  For any two windows with sigma1 + sigma2 = 1:  v_p(sigma1) = v_p(sigma2)
  for every prime p with v_p(sigma1) < 0  (shared hole profiles; p=2 is the
  T8 equal-tower condition). Kills the naive coupling lemma
  (witness implies P1|q1 AND P2|q2): FALSIFIED by carriers (1,3,11,3,2).

Parts:
  A  HYBRID-1 census at cap 240: certificates, branch split, exact v_p, dyadic=0
  B  HYBRID-2 synthetic (2000 complementary fractions) + falsification receipt
  C  anchor receipts ([2,3]+[10,11] hole mismatch at p=3)
  D  twin census at cap 60: hole-profile kill lane, residual class, witnesses=0
"""
from fractions import Fraction
from sympy import factorint, isprime
import random, time

t0 = time.time()
CHECKS = 0
FAILS = 0

def check(cond, tag):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print(f"FAIL: {tag}")

CAP_EXT = 240      # extinction census cap (matches strategist probe)
CAP_PAIR = 60      # twin census cap (matches battery289seam)

def vp(n, p):
    e = 0
    while n and n % p == 0:
        n //= p
        e += 1
    return e

def vpf(fr, p):
    return vp(fr.numerator, p) - vp(fr.denominator, p)

ODDPRIMES = [p for p in range(3, 240) if isprime(p)]
ODDFACT = {n: [p for p in factorint(n) if p % 2 == 1] for n in range(2, CAP_EXT + 1)}

# ============ PART A — HYBRID-1: extinction paving census ============
print(f"PART A — HYBRID-1 extinction paving (2<=a<c, c<={CAP_EXT})")
branch = {"BERTRAND": 0, "SYLVESTER": 0, "BORDER": 0}
totw = 0
certw = 0
dyadic = 0
ber_half = top_half = 0
for a in range(2, CAP_EXT + 1):
    s = Fraction(1, a)          # window [a,c] includes a
    for c in range(a + 1, CAP_EXT + 1):
        s += Fraction(1, c)
        totw += 1
        d = s.denominator
        if d & (d - 1) == 0:
            dyadic += 1          # dyadic window in our class — expect 0
        ell = c - a + 1
        if 2 * a <= c:
            ber_half += 1
            nm, lo = "BERTRAND", None
        else:
            top_half += 1
            if a == ell:
                nm, lo = "BORDER", a + 1
            else:
                nm, lo = "SYLVESTER", a
        found = None
        if nm == "BERTRAND":
            for p in range(c // 2 + 1, c):
                if p % 2 == 1 and p in ODDPRIMES:
                    found = (p, p)
                    break
        else:
            for n in range(lo, c + 1):
                for p in ODDFACT[n]:
                    if p >= ell:              # p > ell-1 = window span
                        found = (p, n)
                        break
                if found:
                    break
        if found is None:
            check(False, f"A:cert-exists {a},{c}")
            continue
        p, n = found
        branch[nm] += 1
        check(p % 2 == 1 and p in ODDPRIMES, f"A:odd {a},{c},{p}")
        mult = sum(1 for m in range(a, c + 1) if m % p == 0)
        check(mult == 1, f"A:unique {a},{c},{p}")
        e = vp(n, p)
        check(vpf(s, p) == -e, f"A:paving {a},{c},{p}")   # exact T9 paving cell
        certw += 1
check(dyadic == 0, "A:dyadic-class-empty")
print(f"  windows: {totw}; certified unique-divisor odd prime: {certw}; "
      f"paving-clean survivors: {totw - certw}")
print(f"  branch split: {branch}; bottom-half {ber_half} / top-half {top_half}")
print(f"  dyadic windows (a>=2,|W|>=2): {dyadic}  [HYBRID-1 verdict: class EMPTY]")

# ============ PART B — HYBRID-2: cross-paving symmetry, synthetic ============
print("PART B — HYBRID-2 cross-paving symmetry (synthetic)")
random.seed(289)
ok = 0
for _ in range(2000):
    primes = random.sample([p for p in ODDPRIMES[:20]], k=random.randint(1, 4))
    w = 1
    for p in primes:
        w *= p ** random.randint(1, 3)
    u = random.randrange(1, 10 ** 6) * 2 + 1
    x = Fraction(u, w)
    y = Fraction(1) - x
    good = all(vpf(y, p) == vpf(x, p)
               for p in factorint(x.denominator) if p % 2 == 1 and vpf(x, p) < 0)
    good = good and (vpf(y, 2) == vpf(x, 2) if vpf(x, 2) < 0 else True)
    if good:
        ok += 1
check(ok == 2000, "B:symmetry-2000")
print(f"  shared-hole symmetry on complementary pairs: {ok}/2000")
# falsification receipt: naive coupling law DEAD at carrier level
q1, P1, q2, P2, t = 1, 3, 11, 3, 2
eqn = (q1 * P2 + q2 * P1 == (1 << t) * P1 * P2)
naive = (P1 % q1 == 0 and P2 % q2 == 0)
print(f"  FALSIFICATION: carriers (q1,P1,q2,P2,t)=({q1},{P1},{q2},{P2},{t}): "
      f"equation holds={eqn}, naive P1|q1 & P2|q2={naive}")
print(f"    sigma1 = q1/(2^t*P1) = {Fraction(q1, (1<<t)*P1)}  "
      f"sigma2 = {Fraction(q2, (1<<t)*P2)}  (BOTH non-dyadic, sum=1)")
check(eqn and not naive, "B:naive-coupling-falsified")
s1 = Fraction(q1, (1 << t) * P1)
s2 = Fraction(q2, (1 << t) * P2)
check(all(vpf(s2, p) == vpf(s1, p) for p in factorint(s1.denominator) if p % 2 == 1),
      "B:counterexample-still-shares-holes")

# ============ PART C — anchor receipts ============
print("PART C — anchor receipts")
sig23 = Fraction(1, 2) + Fraction(1, 3)
sig1011 = Fraction(1, 10) + Fraction(1, 11)
h23 = {p: vpf(sig23, p) for p in factorint(sig23.denominator) if p % 2 == 1}
h1011 = {p: vpf(sig1011, p) for p in factorint(sig1011.denominator) if p % 2 == 1}
print(f"  [2,3]: sigma={sig23} holes={h23}")
print(f"  [10,11]: sigma={sig1011} holes={h1011}")
check(3 in h23 and h23[3] < 0 and h1011.get(3, 0) == 0, "C:anchor-hole-mismatch")
check(sig23 + sig1011 != 1, "C:anchor-nonwitness")

# ============ PART D — twin census cap 60 with the hole-profile lane ============
print(f"PART D — twin census at cap {CAP_PAIR} (hole-profile kill lane)")
wins = {}
for a in range(2, CAP_PAIR + 1):
    for c in range(a + 1, CAP_PAIR + 1):
        I = 1
        for n in range(a, c + 1):
            I *= n
        N = sum(I // n for n in range(a, c + 1))
        wins[(a, c)] = (I, N)

def split(PN):
    P, N = PN
    S = 0
    x = P
    while x % 2 == 0:
        x //= 2
        S += 1
    P1 = x
    u = 0
    y = N
    while y % 2 == 0:
        y //= 2
        u += 1
    return S, P1, u, y

cells = {}
for (a, c), PN in wins.items():
    S1, p1, u1, q1 = split(PN)
    sig = Fraction(PN[1], PN[0])
    holes = {}
    for pp in factorint(sig.denominator):
        if pp % 2 == 1:
            e = vp(sig.denominator, pp) - vp(sig.numerator, pp)
            if e > 0:
                holes[pp] = -e
    cells[(a, c)] = (S1, p1, u1, q1, sig, holes)

twins = []
for (a, c), (S1, p1, u1, q1, s1v, h1) in cells.items():
    t1 = S1 - u1
    for (e, f), (S2, p2, u2, q2, s2v, h2) in cells.items():
        if e < c + 2:
            continue
        if t1 != S2 - u2:
            continue
        twins.append((a, c, e, f, t1))
print(f"  twin (equal-tower) pairs: {len(twins)}")

# kill lane: exists odd prime with mismatched valuations and min != 0
def kill_prime(h1, h2):
    for pp in set(h1) | set(h2):
        v1, v2 = h1.get(pp, 0), h2.get(pp, 0)
        if v1 != v2 and min(v1, v2) != 0:
            return pp
    return None

hole_kills = 0
residual = []
at_crest = 0
at_crest_res = 0
wits = 0
for (a, c, e, f, t) in twins:
    S1, p1, u1, q1, s1v, h1 = cells[(a, c)]
    S2, p2, u2, q2, s2v, h2 = cells[(e, f)]
    I1, N1 = wins[(a, c)]
    I2, N2 = wins[(e, f)]
    Q = q1 * p2 + q2 * p1
    target = (1 << t) * p1 * p2
    if Q == target:
        wits += 1
    check(t >= 1, f"D:kuerschak-tower {a},{c},{e},{f}")  # v2(sigma)<0 always
    kp = kill_prime(h1, h2)
    if kp is not None:
        hole_kills += 1
    else:
        residual.append((a, c, e, f, t, h1))
    if vp(Q, 2) == t:
        at_crest += 1
        if kp is None:
            at_crest_res += 1
check(wits == 0, "D:witnesses-0")
print(f"  witnesses (Q == 2^t*P1*P2): {wits} (expected 0)")
print(f"  killed by hole-profile mismatch (HYBRID-2 lane): {hole_kills}")
print(f"  residual (hole profiles MATCH, equal towers): {len(residual)}")
print(f"  at-crest pairs: {at_crest}; at-crest with matching holes: {at_crest_res}")
if residual:
    for (a, c, e, f, t, h1) in residual[:8]:
        print(f"    residual pair [{a},{c}] + [{e},{f}] t={t} holes={h1}")
    hset = {}
    for r in residual:
        key = tuple(sorted(r[5].items()))
        hset.setdefault(key, 0)
        hset[key] += 1
    print(f"    residual hole-profile histogram: {hset}")

print(f"BATTERY289HYBRID VERDICT: CHECKS {CHECKS}, FAILS {FAILS}, "
      f"({time.time() - t0:.1f}s, capA={CAP_EXT}, capD={CAP_PAIR})")
print("ALL GREEN" if FAILS == 0 else "RED — INSPECT")
