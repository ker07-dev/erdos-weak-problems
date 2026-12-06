#!/usr/bin/env python3
"""S107 W15-c: exact verification of banked Theorem IT-15 (#939 D=15 engine)
+ the collar/squarefull evidence sweep along the doubled sequence.

Checks:
  V1  P0 = (7/4, 79/16) lies on v^2 = u^4 + 15 (exact rationals).
  V2  The quartic-to-cubic map X = 2D/(v-u^2), Y = 4Du/(v-u^2), D = 15,
      sends P0 to (16, 56), and Y^2 = X^3 - 60X holds there (exact rationals).
  V3  The map is a birational identity: substituting v^2 = u^4 + 15,
      Y^2 - X^3 + 60X vanishes identically (sympy factorization), and the
      inverse u = Y/(2X), v = u^2 + 2D/X round-trips P0 exactly.
  V4  Lutz-Nagell non-torsion: E: Y^2 = X^3 - 60X, a = -60, b = 0,
      Delta = -16(4a^3 + 27b^2) = 13824000; y = 56 does not divide Delta
      AND y does not divide 4a^3 + 27b^2 = -864000 (both classical variants);
      y != 0. => (16,56) non-torsion.
  V5  Multiples 2P..8P are rational points; homogenizing (u,v) = (x/z, w/z^2)
      yields integer solutions of x^4 + 15 z^4 = w^2 (exact bigint check).
  V6  COLLAR EVIDENCE (labeled EVIDENCE, not proof): gcd structure of the
      homogenized triples (x, 15z^2..., w) and prime-support overlap.
"""
import sys
from fractions import Fraction as F
from math import gcd

import sympy as sp

u, v, X, Y = sp.symbols("u v X Y")
D = 15

print("V1: P0 on the quartic")
u0, v0 = F(7, 4), F(79, 16)
lhs = v0**2
rhs = u0**4 + 15
print("  v^2 =", lhs, " u^4+15 =", rhs, " equal:", lhs == rhs)

print("V2: map lands on (16,56) on E: Y^2 = X^3 - 60X")
den = v0 - u0**2
X0 = 2 * D / den
Y0 = 4 * D * u0 / den
print("  X0 =", X0, " Y0 =", Y0)
on_E = (Y0**2 == X0**3 - 60 * X0)
print("  Y^2 = X^3 - 60X at P0:", on_E)

print("V3: birational identity + inverse round-trip")
Xm = 2 * D / (v - u**2)
Ym = 4 * D * u / (v - u**2)
expr = sp.together(Ym**2 - Xm**3 + 60 * Xm)
# multiply by (v-u^2)^3 to clear denominators
num = sp.factor(sp.together(expr * (v - u**2) ** 3).as_numer_denom()[0])
num_sub = sp.factor(num.subs(v**2, u**4 + 15))
print("  numerator factorization:", num)
print("  after substituting v^2 -> u^4+15:", num_sub)
# proper reduction: reduce modulo v^2 - (u^4+15)
red = sp.rem(sp.Poly(num, v), sp.Poly(v**2 - (u**4 + 15), v)).as_expr()
red = sp.factor(red)
print("  remainder mod (v^2 - u^4 - 15):", red)
u_inv = Y / (2 * X)
v_inv = u_inv**2 + 2 * D / X
ui = u_inv.subs({X: X0, Y: Y0})
vi = v_inv.subs({X: X0, Y: Y0})
print("  inverse(P0') -> (u, v) =", ui, ",", vi, " matches P0:",
      ui == u0 and vi == v0)

print("V4: Lutz-Nagell non-torsion of (16, 56)")
a, b = -60, 0
Delta = -16 * (4 * a**3 + 27 * b**2)
An = 4 * a**3 + 27 * b**2
y = 56
print("  Delta =", Delta, " 4a^3+27b^2 =", An, " y^2 =", y**2)
print("  y^2 | Delta:", Delta % (y**2) == 0,
      " y^2 | 4a^3+27b^2:", An % (y**2) == 0, " y = 0:", y == 0)

print("V5: multiples 2P..8P -> homogenized integer solutions of x^4+15z^4=w^2")
E = sp.EllipticCurve("y^2 = x^3 - 60*x" if False else None) if False else None
# point arithmetic by hand on Y^2 = X^3 - 60X over Q
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2 and (y1 + y2) == 0: return None
    if P != Q:
        lam = F(y2 - y1, x2 - x1)
    else:
        lam = F(3 * x1 * x1 - 60, 2 * y1)
    x3 = lam * lam - x1 - x2
    y3 = lam * (x1 - x3) - y1
    return (x3, y3)

P = (F(16), F(56))
Q = P
sols = []
for n in range(2, 9):
    Q = add(Q, P)
    xn, yn = Q
    # inverse map: u = Y/(2X), v = u^2 + 30/X
    un = yn / (2 * xn)
    vn = un**2 + 2 * D / xn
    ok = vn * vn == un**4 + 15
    # homogenize u = x/z (denominators), v = w/z^2
    zu = un.denominator
    x = un.numerator
    # force v = w/z^2 form: v = w/zv^2
    zv = vn.denominator
    assert zv == zu**2, (n, zu, zv)
    w = vn.numerator
    lhs = x**4 + 15 * zu**4
    ok2 = (lhs == w * w)
    g = gcd(gcd(x, zu), w)
    sols.append((n, x, zu, w, ok, ok2, g))
    print(f"  {n}P: u={un} v={vn} on-quartic={ok} | x={x} z={zu} w={w} "
          f"x^4+15z^4=w^2: {ok2} gcd={g}")

print("V6: COLLAR EVIDENCE — prime supports of (x^4, 15*z^4, w^2) per solution")
for (n, x, z, w, ok, ok2, g) in sols:
    sx = set(sp.factorint(x).keys())
    sz = set(sp.factorint(z).keys())
    sw = set(sp.factorint(w).keys())
    inter_xz = sx & sz
    inter_xw = sx & sw
    inter_zw = sz & sw
    print(f"  {n}P: primes(x)={sorted(sx)} primes(z)={sorted(sz)} "
          f"primes(w)={sorted(sw)} | x&z={sorted(inter_xz)} "
          f"x&w={sorted(inter_xw)} z&w={sorted(inter_zw)}")
print("DONE S107 W15-c verification")
