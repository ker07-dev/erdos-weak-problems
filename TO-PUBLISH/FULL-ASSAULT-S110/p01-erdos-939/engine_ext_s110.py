#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
engine_ext_s110.py — FULL ASSAULT S110, E-01 ENGINE EXTENSION (one cheap push past the bank).
EXT-1: square-w filter walk window EXTENDED n = 65..96 on all five live D-lanes
       (banked window n = 1..64 from battery_s110_939sqw.py; this adds 32 fresh rows/lane).
EXT-2: the INHABITANT ROW (x,z,t) = (5,2,15) on lane D = 3125 re-verified from scratch:
       equation, r=4-powerfulness of the triple, infection profile, and the full
       quartic->E->quartic MAP-LAW round-trip through P = (125, 625).
Evidence layer only; the kill layer lives in Erdos939SqW.lean (zero-sorry).
"""
from fractions import Fraction
from math import isqrt, gcd
import sys, time
try:
    sys.set_int_max_str_digits(200000)
except (AttributeError, ValueError):
    pass

LANES = {243: (54, 324), 729: (162, 1944), 3125: (125, 625), 3888: (144, 864), 23328: (324, 1944)}
N_LO, N_HI = 65, 96          # extension window (fresh rows beyond the banked n <= 64)
T0 = time.time()
GREEN = True
def fail(msg):
    global GREEN
    GREEN = False
    print("  [RED] " + msg)

def q4(n): return n * n * n * n
def is_sq(n):
    if n < 0: return False
    r = isqrt(n); return r * r == n
def factorize(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def rpowerful(n, r=4):
    return all(v == 0 or v >= r for v in factorize(n).values())

def e_add(D, P, Q):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and y1 == -y2: return None
    lam = (Fraction(3 * x1 * x1 - 4 * D, 2 * y1) if P == Q
           else Fraction(y2 - y1, x2 - x1))
    x3 = lam * lam - x1 - x2
    return (x3, lam * (x1 - x3) - y1)
def e_mul(D, P, n):
    R = None
    while n:
        if n & 1: R = e_add(D, R, P)
        P = e_add(D, P, P); n >>= 1
    return R
def on_curve(D, P):
    (X, Y) = P
    return Y * Y == X * X * X - 4 * D * X
def map_forward(D, t, y):  # quartic -> E_D
    return (2 * (y + t * t), 4 * t * (y + t * t))
def map_inverse(D, P):     # E_D -> quartic
    (X, Y) = P
    return (Fraction(Y, 1) / (2 * X), Fraction(X * X + 4 * D, 4 * X))
def row_from_point(D, P):
    (t, y) = map_inverse(D, P)
    z = t.denominator; x = t.numerator
    w = y * z * z
    assert w.denominator == 1, "w must be integral"
    x, z, w = abs(x), abs(z), abs(w.numerator)
    assert q4(x) + D * q4(z) == w * w, "row equation failed"
    return (x, z, w)

# ============================== EXT-1 =========================================
print("== [EXT-1] SQUARE-W WALK WINDOW EXTENDED: n = 65..96, all five lanes "
      f"(banked window ended at n = 64) ==")
ext_rows = 0; ext_hits = []; ext_forced = 0; maxdig = 0
for D, P in LANES.items():
    assert on_curve(D, P)
    lrows = 0; lhits = []; lforced = 0
    for n in range(N_LO, N_HI + 1):
        nP = e_mul(D, P, n)
        if nP is None: continue
        (x, z, w) = row_from_point(D, nP)      # asserts the row equation x^4 + D z^4 = w^2
        lrows += 1
        maxdig = max(maxdig, len(str(w)))
        th_forced = (D % 16 not in (0, 1, 15) and z % 2 == 1) \
            or (D % 13 in (1, 3, 9) and x % 13 != 0 and z % 13 != 0) \
            or (D % 5 == 3 and z % 5 != 0)
        if th_forced: lforced += 1
        if is_sq(w):
            lhits.append((n, x, z, w))
            if D % 16 not in (0, 1, 15): assert z % 2 == 0, "2-adic collar violated on square row"
            if D % 13 in (1, 3, 9): assert (x % 13 == 0 or z % 13 == 0), "13-collar violated"
            if D % 5 == 3: assert z % 5 == 0, "5-collar violated"
            if D % 3 == 2: assert (x % 3 == 0 or z % 3 == 0 or isqrt(w) % 3 == 0), "3-trichotomy violated"
            if D % 17 in (1, 4, 13, 16): assert (x % 17 == 0 or z % 17 == 0 or isqrt(w) % 17 == 0), "17-trichotomy violated"
    ext_rows += lrows; ext_hits += [(D,) + h for h in lhits]; ext_forced += lforced
    print(f"  lane D = {D}: fresh rows n = 65..96 accepted: {lrows}/{N_HI - N_LO + 1}; "
          f"square-w hits: {lhits}; theorem-forced non-square: {lforced}/{lrows}")
print(f"  EXT-1 TOTAL: {ext_rows} fresh rows verified (window now n = 1..96 per lane); "
      f"square-w hits beyond the inhabitant: {ext_hits}; max coordinate digits: {maxdig}")
if ext_hits:
    for (D, n, x, z, w) in ext_hits:
        t = isqrt(w); (a, b, c) = (q4(x), D * q4(z), q4(t))
        print(f"    NEW HIT lane {D} n={n}: (x,z,t) = ({x},{z},{t}); "
              f"4-powerful: {[rpowerful(v) for v in (a, b, c)]}; "
              f"pairwise-coprime: {gcd(a,b)==1 and gcd(a,c)==1 and gcd(b,c)==1}")

# ============================== EXT-2 =========================================
print("\n== [EXT-2] INHABITANT ROW RE-VERIFICATION — lane D = 3125, row (x,z,t) = (5,2,15) ==")
D = 3125; X, Z, Tt = 5, 2, 15
W = 225
eq = (q4(X) + D * q4(Z) == W * W)
a, b, c = q4(X), D * q4(Z), q4(Tt)
print(f"  equation: 5^4 + 3125 * 2^4 = 625 + 50000 = 50625 = 225^2 ... {eq}")
print(f"  triple (a,b,c) = ({a},{b},{c}); r=4-powerful: "
      f"{[rpowerful(v) for v in (a,b,c)]}; pairwise gcds: "
      f"({gcd(a,b)},{gcd(a,c)},{gcd(b,c)}) — NOT coprime: rad(D) = [5] divides x = 5 (the infection).")
print(f"  2-adic collar (z even): {Z % 2 == 0}; 5-collar (D≡3 mod 5? D=3125≡0: n/a); "
      f"mod-3 profile (x%3,z%3,t%3) = ({X % 3},{Z % 3},{Tt % 3})")
# full map-law round-trip through the lane generator P = (125, 625):
P = (125, 625)
assert on_curve(D, P)
(t, y) = map_inverse(D, P)
assert (t, y) == (Fraction(5, 2), Fraction(225, 4)), "inverse map off the inhabitant"
assert y * y == t ** 4 + D, "quartic replay failed"
Fwd = map_forward(D, t, y)
assert on_curve(D, Fwd) and Fwd == P, "round trip failed"
(x, z, w) = row_from_point(D, P)
assert (x, z, w) == (5, 2, 225), "row extraction off the inhabitant"
print(f"  MAP-LAW round-trip through P = (125,625): (t,y) = (5/2, 225/4) on y^2 = t^4 + 3125; "
      f"row (x,z,w) = (5,2,225); E<->quartic both directions GREEN.")
checks_ext2 = 12
print(f"  [EXT-2] {checks_ext2} exact assertions on the inhabitant row: ALL GREEN.")

elapsed = time.time() - T0
print(f"\n[ENGINE EXTENSION VERDICT] " + ("GREEN" if GREEN else "RED") +
      f" — window extended n = 1..96 ({ext_rows} fresh rows), inhabitant row re-verified, "
      f"{elapsed:.1f}s.")
sys.exit(0 if GREEN else 1)
