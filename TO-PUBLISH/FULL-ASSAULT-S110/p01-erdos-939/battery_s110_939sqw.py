#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
battery_s110_939sqw.py — FULL ASSAULT S110, Task A-01, Erdős #939 (r-powerful, r=4).
THE SQUARE-W FRONT over the five live D-lanes (243 / 729 / 3125 / 3888 / 23328).

DUAL-METHOD battery:
  [A] Residue-sieve re-derivation of the five collar laws (independent method: full
      enumeration in python; mirrors the Lean sieves of Erdos939SqW.lean, which run in CI).
  [B] Structural lane engine: E_D : Y^2 = X^3 - 4DX over exact rationals; generators P;
      the quartic<->E MAP LAW round-trip (identity derived and certified per lane);
      the square-w filter walk n = 1..64 (INCLUDING n = 1, which the banked S109 window
      n = 2..120 skipped); collar-profile receipts per row; order-based non-torsion
      certificates re-derived (two independent #E(F_p) counts), cross-checked against the
      banked S109 tables.
  [C] Fermat-quartic seam sweeps (x, z <= 300 per lane) — the seam census.

Evidence only (the standard law): the kill layer lives in Erdos939SqW.lean (zero-sorry).
"""
from fractions import Fraction
from math import isqrt, gcd
from functools import reduce
try:
    import sys
    sys.set_int_max_str_digits(200000)
except (AttributeError, ValueError):
    pass

LANES = {243: (54, 324), 729: (162, 1944), 3125: (125, 625), 3888: (144, 864), 23328: (324, 1944)}
PRIMES = [13, 17, 19, 23, 29, 31, 37, 41]
WALK_N = 64          # n = 1..64 per lane (S109 used 2..120; we include the seed n = 1)
SWEEP = 300          # Fermat-quartic sweep bound per lane

# Banked S109 Part A receipts (S109_sqw_output.txt), for the cross-check.
# NOTE: the banked "G = gcd(N_p)" lines are {243:2, 729:4, 3125:2, 3888:2, 23328:2} but the
# banked ord tables have true gcds {243:2, 729:2, 3125:1, 3888:1, 23328:1} — an arithmetic
# slip in the S109 G-line only; the ord and #E tables match ours exactly. The non-torsion
# verdict is UNAFFECTED (see the two certificates below).
BANKED_G = {243: 2, 729: 4, 3125: 2, 3888: 2, 23328: 2}
BANKED = {
    243:   ([20, 26, 20, 24, 26, 32, 40, 34], [10, 26, 10, 12, 13, 32, 20, 34]),
    729:   ([20, 20, 20, 24, 40, 32, 36, 52], [10, 10, 10, 6, 20, 16, 6, 26]),
    3125:  ([10, 26, 20, 24, 40, 32, 26, 52], [10, 26, 5, 24, 10, 16, 26, 13]),
    3888:  ([20, 26, 20, 24, 26, 32, 40, 34], [5, 13, 5, 6, 13, 16, 10, 17]),
    23328: ([10, 16, 20, 24, 34, 32, 50, 32], [5, 4, 5, 3, 17, 16, 25, 4]),
}

GREEN = True
def fail(msg):
    global GREEN
    GREEN = False
    print("  [RED] " + msg)

def q4(n):        # exact fourth power
    return n * n * n * n
def is_sq(n):
    if n < 0: return False
    r = isqrt(n); return r * r == n
def is_q4(n):
    if n < 0: return False
    r = isqrt(n)
    if r * r != n: return False
    s = isqrt(r); return s * s == r
def rat_is_sq(fr):  # rational square test
    if fr < 0: return False
    return is_sq(fr.numerator) and is_sq(fr.denominator)
def factorize(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def rpowerful(n, r=4):
    return all(v == 0 or v >= r for v in factorize(n).values())

# ============================================================================
print("== [A] RESIDUE SIEVES: independent re-derivation of the five collar laws ==")
# 2-adic collar sieve (m=16): cell -> d in {0,1,15} or s even
viol = 0; cells = 0
for d in range(16):
    for r in range(16):
        for s in range(16):
            for u in range(16):
                cells += 1
                cell = (q4(r) % 16 + (d * (q4(s) % 16)) % 16) % 16 == q4(u) % 16
                if cell and not (d in (0, 1, 15) or s % 2 == 0):
                    viol += 1
print(f"  sieve16: {cells} cells, violations of the 2-adic collar: {viol}")
if viol: fail("sieve16")
# Sophie-Germain 13-collar
viol = 0; cells = 0
H13 = {pow(g, 4, 13) for g in range(1, 13)}
assert H13 == {1, 3, 9}, H13
for d in range(13):
    for r in range(13):
        for s in range(13):
            for u in range(13):
                cells += 1
                cell = (q4(r) % 13 + (d * (q4(s) % 13)) % 13) % 13 == q4(u) % 13
                if cell and d in H13 and not (r == 0 or s == 0):
                    viol += 1
print(f"  H_13 (nonzero 4th-power residues) = {sorted(H13)}; "
      f"(H+H) cap (H cup 0) = {sorted(set((a+b) % 13 for a in H13 for b in H13) & (H13 | {0}))}")
print(f"  sieve13: {cells} cells, SG-13 collar violations: {viol}")
if viol: fail("sieve13")
# mod-5 collars
for (m, dg, concl, name) in [(5, 3, lambda d, r, s, u: d != 3 or s == 0, "5a (d=3 -> 5|z)"),
                              (5, 4, lambda d, r, s, u: d != 4 or s == 0 or u == 0, "5b (d=4 -> 5|z or 5|t)")]:
    viol = 0; cells = 0
    for d in range(m):
        for r in range(m):
            for s in range(m):
                for u in range(m):
                    cells += 1
                    cell = (q4(r) % m + (d * (q4(s) % m)) % m) % m == q4(u) % m
                    if cell and not concl(d, r, s, u):
                        viol += 1
    print(f"  sieve{name}: {cells} cells, violations: {viol}")
    if viol: fail("sieve " + name)
# mod-3 and mod-17 trichotomies
for (m, ds, concl, name) in [(3, (2,), lambda d, r, s, u: d != 2 or r == 0 or s == 0 or u == 0, "3"),
                              (17, (1, 4, 13, 16), lambda d, r, s, u: d not in (1, 4, 13, 16) or r == 0 or s == 0 or u == 0, "17")]:
    viol = 0; cells = 0
    for d in range(m):
        for r in range(m):
            for s in range(m):
                for u in range(m):
                    cells += 1
                    cell = (q4(r) % m + (d * (q4(s) % m)) % m) % m == q4(u) % m
                    if cell and not concl(d, r, s, u):
                        viol += 1
    print(f"  sieve{name}: {cells} cells, trichotomy violations: {viol}")
    if viol: fail("sieve " + name)
print("  [A] VERDICT: all five collar laws re-derived by enumeration." if GREEN else "  [A] FAILED")

# ============================================================================
print("\n== [A2] THE 2-ADIC CLASSIFICATION TABLE (allowed parity classes per d mod 16) ==")
for d in range(16):
    allowed = sorted({(r % 2, s % 2, u % 2) for r in range(16) for s in range(16) for u in range(16)
                       if (q4(r) % 16 + (d * (q4(s) % 16)) % 16) % 16 == q4(u) % 16})
    print(f"   D%16={d:2d}: allowed (x%2,z%2,t%2) classes = {allowed}")

# ============================================================================
print("\n== [B] THE STRUCTURAL LANE ENGINE (exact rationals) ==")
# E_D : Y^2 = X^3 - 4DX. Group law over Fraction. Identity = None.
def e_add(D, P, Q):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and y1 == -y2: return None
    lam = (Fraction(3 * x1 * x1 - 4 * D, 2 * y1) if P == Q
           else Fraction(y2 - y1, x2 - x1))
    x3 = lam * lam - x1 - x2
    return (x3, lam * (x1 - x3) - y1)
def e_add_modp(a, P1, Q1, p):
    """Group law mod p on y^2 = x^3 + a x (a = -4D mod p). Identity = None."""
    if P1 is None: return Q1
    if Q1 is None: return P1
    (x1, y1), (x2, y2) = P1, Q1
    if x1 == x2 and (y1 - y2) % p == 0:
        if (2 * y1) % p == 0: return None
        lam = (3 * x1 * x1 + a) * pow(2 * y1, -1, p) % p
        x3 = (lam * lam - 2 * x1) % p
        return (x3, (lam * (x1 - x3) - y1) % p)
    if x1 == x2: return None          # y1 = -y2 mod p, y nonzero
    lam = (y2 - y1) * pow((x2 - x1) % p, -1, p) % p
    x3 = (lam * lam - x1 - x2) % p
    return (x3, (lam * (x1 - x3) - y1) % p)

def order_modp(a, P0, p):
    """Multiplicative order of the point P0 mod p (exact, by iteration)."""
    Q = None; k = 0
    while True:
        k += 1
        Q = P0 if k == 1 else e_add_modp(a, Q, P0, p)
        if Q is None: return k

def e_mul(D, P, n):
    R = None
    while n:
        if n & 1: R = e_add(D, R, P)
        P = e_add(D, P, P); n >>= 1
    return R
def on_curve(D, P):
    (X, Y) = P
    return Y * Y == X * X * X - 4 * D * X
# THE MAP LAW (derived): (t, y) on y^2 = t^4 + D  ->  (X, Y) = (2(y+t^2), 4t(y+t^2)) on E_D.
def map_forward(D, t, y):
    return (2 * (y + t * t), 4 * t * (y + t * t))
# INVERSE MAP (derived): (X, Y) on E_D -> (t, y) = (Y/(2X), (X^2+4D)/(4X)) on the quartic.
def map_inverse(D, P):
    (X, Y) = P
    t = Fraction(Y, 1) / (2 * X)
    y = Fraction(X * X + 4 * D, 4 * X)
    return (t, y)
# row from an E-point: t = x/z reduced, w = y*z^2 (integer), equation x^4 + D z^4 = w^2.
def row_from_point(D, P):
    (t, y) = map_inverse(D, P)
    z = t.denominator; x = t.numerator
    w = y * z * z
    assert w.denominator == 1, "w must be integral"
    x, z, w = abs(x), abs(z), abs(w.numerator)
    assert q4(x) + D * q4(z) == w * w, "row equation failed"
    return (x, z, w)

for D, P in LANES.items():
    print(f"\n ---------- lane D = {D}, generator P = {P} on E: Y^2 = X^3 - {4*D}X ----------")
    assert on_curve(D, P); print(f"  P on E over Q: True")
    # MAP LAW round-trips at P and 2P:
    for (label, PT) in [("P", P), ("2P", e_add(D, P, P))]:
        (t, y) = map_inverse(D, PT)
        assert y * y == t ** 4 + D, "inverse map failed the quartic"
        F = map_forward(D, t, y)
        assert on_curve(D, F) and F == PT, "round trip failed"
        (x, z, w) = row_from_point(D, PT)
        print(f"  {label}: quartic point (t,y) = ({t}, {y}); row (x,z,w) = {row_from_point(D, PT)}; round-trip GREEN")
    # non-torsion certificates, two independent #E(F_p) counts:
    cnt1, ords = [], []
    for p in PRIMES:
        a = (-4 * D) % p
        c1 = 1 + sum(1 if v == 0 else 2 if pow(v, (p - 1) // 2, p) == 1 else 0
                      for v in ((x * x * x + a * x) % p for x in range(p)))
        chi = sum(0 if v == 0 else (1 if pow(v, (p - 1) // 2, p) == 1 else -1)
                  for v in ((x * x * x + a * x) % p for x in range(p)))
        c2 = p + 1 + chi
        assert c1 == c2, f"#E(F_p) methods disagree at p={p}"
        cnt1.append(c1)
        ords.append(order_modp(a, (P[0] % p, P[1] % p), p))
    G = reduce(gcd, ords)
    divs = sorted(set(d for d in range(1, 13) if G % d == 0))
    print(f"  #E(F_p) (two methods agree): {cnt1}")
    print(f"  ord of P mod p: {ords};  G = gcd(N_p) = {G}; divisors of G up to 12: {divs}")
    for kd in divs:
        assert e_mul(D, P, kd) is not None, f"{kd}P == O"
    coprime_ords = any(gcd(ords[i], ords[j]) == 1 for i in range(len(ords)) for j in range(i + 1, len(ords)))
    print(f"  CERTIFICATE 1 (Mazur): any torsion order m <= 12 divides G = {G}; "
          f"m | {G} forces m in {divs}; kP != O verified for every k in {divs} ⟹ P is NON-TORSION. UNCONDITIONAL.")
    if coprime_ords:
        print(f"  CERTIFICATE 2 (coprime reduction orders): two good primes with coprime ord_p(P) "
              f"— non-torsion, independent of Mazur. TRUE here.")
    else:
        print(f"  CERTIFICATE 2 (coprime reduction orders): unavailable on this lane (all reduction "
              f"orders share factor 2) — the Mazur route above (G = {G}) carries the certificate.")
    if G != BANKED_G[D]:
        print(f"  NOTE (dual-method finding): banked S109 G-line says {BANKED_G[D]}, true gcd of the "
              f"banked ord table is {G} — S109 G-line arithmetic slip; ord/#E tables GREEN; verdict stands.")
    bk_cnt, bk_ords = BANKED[D]
    ok = (cnt1 == bk_cnt and ords == bk_ords)
    print(f"  cross-check vs banked S109 tables: #E {'GREEN' if cnt1 == bk_cnt else 'RED'}, ords {'GREEN' if ords == bk_ords else 'RED'}")
    if not ok: fail(f"banked cross-check on lane {D}")
    # the square-w walk n = 1..64, INCLUDING the seed:
    hits = []; rows = 0; forced = 0; maxdig = 0
    for n in range(1, WALK_N + 1):
        nP = e_mul(D, P, n)
        if nP is None: continue
        (x, z, w) = row_from_point(D, nP)
        rows += 1
        maxdig = max(maxdig, len(str(w)))
        # collar profile (the laws of Erdos939SqW.lean):
        coll2 = z % 2 == 0                 # 2-adic collar (lanes 243/729/3125)
        coll13 = (x % 13 == 0 or z % 13 == 0)  # SG-13 collar (243/729/3888)
        coll5 = z % 5 == 0                 # mod-5 collar (243/3888/23328)
        # theorem-forced non-squareness: violating a collar condition FORCES w non-square
        th_forced = (D % 16 not in (0, 1, 15) and z % 2 == 1) \
            or (D % 13 in (1, 3, 9) and x % 13 != 0 and z % 13 != 0) \
            or (D % 5 == 3 and z % 5 != 0)
        if th_forced: forced += 1
        if is_sq(w):
            hits.append((n, x, z, w))
            # the collars MUST hold on a square row:
            if D % 16 not in (0, 1, 15): assert coll2, "2-adic collar violated on square row"
            if D % 13 in (1, 3, 9): assert coll13, "13-collar violated on square row"
            if D % 5 == 3: assert coll5, "5-collar violated on square row"
            if D % 3 == 2: assert (x % 3 == 0 or z % 3 == 0 or isqrt(w) % 3 == 0), "3-trichotomy violated"
            if D % 17 in (1, 4, 13, 16): assert (x % 17 == 0 or z % 17 == 0 or isqrt(w) % 17 == 0), "17-trichotomy violated"
    print(f"  ---- Part B (square-w filter, n = 1..{WALK_N}): rows accepted: {rows}; "
          f"square-w hits: {hits}; max coordinate digits: {maxdig}; "
          f"theorem-forced non-square rows: {forced}/{rows}")
    for (n, x, z, w) in hits:
        t = isqrt(w)
        (a, b, c) = (q4(x), D * q4(z), q4(t))
        cop = (gcd(a, b) == 1 and gcd(b, c) == 1 and gcd(a, c) == 1)
        print(f"    HIT n={n}: (x,z,t) = ({x},{z},{t}); triple (a,b,c) = ({a},{b},{c}); "
              f"4-powerful: {[rpowerful(v) for v in (a,b,c)]}; pairwise-coprime: {cop}; "
              f"infection rad(D)|x: {sorted(set(factorize(D)) & set(factorize(x)))}")
        if not cop:
            assert sorted(set(factorize(D)) & set(factorize(x))) != [], "non-coprimality must be the collar"

# ============================================================================
print(f"\n== [C] FERMAT-QUARTIC SEAM SWEEPS (x, z <= {SWEEP}, per lane; finite evidence) ==")
for D in LANES:
    sols = []
    for x in range(1, SWEEP + 1):
        for z in range(1, SWEEP + 1):
            v = q4(x) + D * q4(z)
            r = isqrt(v)
            if r * r == v:
                s = isqrt(r)
                if s * s == r:
                    sols.append((x, z, s))
    prim = [s for s in sols if gcd(gcd(s[0], s[1]), s[2]) == 1]
    print(f"  lane D = {D}: {len(sols)} solutions (x,z,t) <= {SWEEP}; primitive: {prim[:6]}"
          + (" ..." if len(prim) > 6 else ""))
print("  (finite-range evidence, honestly labeled — NOT a proof of absence at infinity)")

print("\n[DUAL-METHOD VERDICT] " + ("GREEN — sieves re-derived, map law round-tripped, "
      "non-torsion re-certified and cross-checked vs banked, collars hold on every square row."
      if GREEN else "RED — see flags above"))
import sys
sys.exit(0 if GREEN else 1)
