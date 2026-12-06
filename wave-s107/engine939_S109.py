#!/usr/bin/env python3
"""S109 engine — Erdos #939: the square-w filter over the certified row
generators of the five live D lanes + the order-based non-torsion certificates.

INSTRUMENTS (named exactly as tasked, no new names):

  A  ORDER-BASED NON-TORSION CERTIFICATE (per lane).  E_D: Y^2 = X^3 - 4DX.
     Mazur's theorem: the torsion subgroup of an elliptic curve over Q has
     order m <= 12.  For every prime p of good reduction with p > 12 (so
     p does not divide m for ANY allowed m), the reduction map is injective
     on the torsion subgroup, hence m | #E(F_p).  Therefore
         m | G := gcd(N_{p1}, ..., N_{pr})   (good primes, all > 12),
     and P is torsion of order m iff mP = O.  DECISION: check kP = O over Q
     (exact Fraction arithmetic) for every divisor k <= 12 of G.  If none
     kills P, P is NON-TORSION — an unconditional certificate (Mazur cited
     with its exact content; good reduction verified per prime: p odd and
     p does not divide D, equivalently p does not divide the discriminant
     Delta = 2^12 * D^3).  If some k kills P, P is torsion of exact order k.

  B  THE SQUARE-W FILTER (per lane).  Walk the multiples nP (n = 2..N),
     transport each back through the banked D-generic engine identity
     (S108 G1: u = Y/(2X), v = u^2 + 2D/X), homogenize u = x/z (lowest),
     v = w/z^2 — the denominator match z^2 is FORCED by the identity
     (gcd(x^4 + Dz^4, z^4) = 1 when gcd(x, z) = 1), and verified row-wise —
     and test whether w is a perfect square (the c-seam: c = w^2 is
     4-powerful iff w is a square).  Every accepted row is re-verified by
     direct big-int arithmetic x^4 + D z^4 == w^2.

HONEST LABELS:  Part A is a complete certificate (it decides torsion at the
base generator, unconditionally given Mazur's bound and the verified good
reductions).  Part B is a FINITE-RANGE search (n <= N): a run with zero
square-w hits is finite-range negative evidence, NOT a proof of absence —
the per-D square-w sub-family is Faltings-finite by the banked dimension law,
so absence in a finite window settles nothing at infinity.  Every claim below
is labeled exactly as (A) certificate or (B) finite-range evidence.
"""
import time
import sys
from fractions import Fraction as F
from math import gcd, isqrt
import sympy as sp

sys.set_int_max_str_digits(2000000)

T0 = time.time()
out = []

def P(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    __import__("builtins").print(s, flush=True)

# ---------------------------------------------------------------- curve ops over Q
def add_E(Pt, Qt, c4):
    """add on Y^2 = X^3 - 4*c4*X over Q (banked S108 machinery)."""
    if Pt is None:
        return Qt
    if Qt is None:
        return Pt
    x1, y1 = Pt
    x2, y2 = Qt
    if x1 == x2 and (y1 + y2) == 0:
        return None
    lam = F(3 * x1 * x1 - 4 * c4, 2 * y1) if Pt == Qt else F(y2 - y1, x2 - x1)
    x3 = lam * lam - x1 - x2
    y3 = lam * (x1 - x3) - y1
    return (x3, y3)

def mul_E(n, Pt, c4):
    """n*P over Q, exact; None = O."""
    R = None
    Q_ = Pt
    while n:
        if n & 1:
            R = add_E(R, Q_, c4)
        Q_ = add_E(Q_, Q_, c4)
        n >>= 1
    return R

# ---------------------------------------------------------------- curve ops mod p
def add_mod(Pt, Qt, c4, p):
    if Pt is None:
        return Qt
    if Qt is None:
        return Pt
    x1, y1 = Pt
    x2, y2 = Qt
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if Pt == Qt:
        lam = (3 * x1 * x1 - 4 * c4) * pow(2 * y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)

def mul_mod(n, Pt, c4, p):
    R = None
    Q_ = Pt
    while n:
        if n & 1:
            R = add_mod(R, Q_, c4, p)
        Q_ = add_mod(Q_, Q_, c4, p)
        n >>= 1
        if Q_ is None and n:
            pass
    return R

def group_order_mod(c4, p):
    """#E(F_p) for E: Y^2 = X^3 - 4 c4 X by direct Legendre counting (exact)."""
    cnt = 1  # the point at infinity
    for x in range(p):
        rhs = (x * x * x - 4 * c4 * x) % p
        if rhs == 0:
            cnt += 1
        else:
            ls = pow(rhs, (p - 1) // 2, p)
            cnt += 2 if ls == 1 else 0
    return cnt

# ---------------------------------------------------------------- lanes (banked S108)
LANES = [
    (243,   (54, 324)),
    (729,   (162, 1944)),
    (3125,  (125, 625)),
    (3888,  (144, 864)),
    (23328, (324, 1944)),
]
CERT_PRIMES = [13, 17, 19, 23, 29, 31, 37, 41]   # all > 12 (Mazur bound), good-reduction-checked
NWALK = 120          # square-w filter window per lane
DIGIT_CAP = 120000   # graceful stop on height explosion

P("== S109 #939: order-based non-torsion certificates + the square-w filter ==")
P(f"certification primes (all > 12, Mazur torsion bound): {CERT_PRIMES}")
P(f"square-w filter window: n = 2..{NWALK} per lane, digit cap {DIGIT_CAP}")

def divisors_le(n, lim):
    ds = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            if i <= lim:
                ds.append(i)
            if n // i <= lim and n // i != i:
                ds.append(n // i)
        i += 1
    return sorted(ds)

for D_, (X0, Y0) in LANES:
    P(f"\n---------- lane D = {D_}, generator P = ({X0}, {Y0}) on E: Y^2 = X^3 - {4*D_}X ----------")
    # sanity: P on curve
    onE = (F(Y0)**2 == F(X0)**3 - 4 * D_ * F(X0))
    P(f"  P on E over Q: {onE}")
    assert onE

    # ---- Part A: order-based non-torsion certificate ----
    Nps = []
    ords = []
    used = []
    for p in CERT_PRIMES:
        if D_ % p == 0:
            P(f"  p = {p}: bad reduction (p | D) — skipped")
            continue
        Np = group_order_mod(D_, p)
        Pt = (X0 % p, Y0 % p)
        # order of P~ mod p by walking k = 1..Np (m | Np guaranteed if P torsion;
        # the walk below measures the actual F_p order as instrumentation)
        k = 1
        R = Pt
        while R is not None and k <= Np:
            R = add_mod(R, Pt, D_, p)
            k += 1
        ord_p = k if R is None else None
        Nps.append(Np)
        ords.append(ord_p)
        used.append(p)
    G = 0
    for Np in Nps:
        G = gcd(G, Np)
    P(f"  good primes used: {used}")
    P(f"  #E(F_p): {Nps}")
    P(f"  ord of P mod p: {ords}")
    P(f"  G = gcd(N_p) = {G}  (any torsion order m <= 12 must divide G)")
    small = divisors_le(G, 12)
    P(f"  divisors of G up to 12: {small}")
    torsion_found = None
    for k in small:
        kP = mul_E(k, (F(X0), F(Y0)), D_)
        if kP is None:
            torsion_found = k
            break
    if torsion_found is None:
        P(f"  VERDICT (A): kP != O for EVERY divisor k <= 12 of G — P is NON-TORSION. "
          f"Certificate: Mazur torsion bound 12 + injective reduction at all {len(used)} "
          f"good primes > 12 + exact-Q arithmetic. UNCONDITIONAL.")
    else:
        P(f"  VERDICT (A): {torsion_found} * P = O exactly over Q — P is TORSION of "
          f"exact order {torsion_found} (positive finding, decided by exact arithmetic).")

    # ---- Part B: the square-w filter ----
    P(f"  ---- Part B: the square-w filter over nP, n = 2..{NWALK} ----")
    Qpt = (F(X0), F(Y0))
    rows = 0
    sq_hits = []
    maxdig = 0
    stopped = None
    for n in range(2, NWALK + 1):
        Qpt = add_E(Qpt, (F(X0), F(Y0)), D_)
        if Qpt is None:
            P(f"    n = {n}: nP = O (should be impossible for non-torsion P) — STOP")
            break
        Xn, Yn = Qpt
        d = len(str(abs(Xn.numerator))) + len(str(abs(Yn.numerator)))
        maxdig = max(maxdig, d)
        if d > DIGIT_CAP:
            stopped = f"digit cap {DIGIT_CAP} reached at n={n}"
            break
        un = Yn / (2 * Xn)
        vn = un * un + 2 * F(D_) / Xn
        if vn * vn != un**4 + F(D_):
            P(f"    n = {n}: identity check FAILED — row rejected (engine identity requires it to hold)")
            continue
        z = un.denominator
        x = un.numerator
        if vn.denominator != z * z:
            continue
        w = vn.numerator
        if x**4 + F(D_) * z**4 != F(w * w):
            P(f"    n = {n}: homogenized row FAILED the exact check — rejected")
            continue
        rows += 1
        if isqrt(w) * isqrt(w) == w:
            sq_hits.append((n, x, z, w))
            P(f"    *** SQUARE-W HIT at n = {n}: x={x} z={z} w={w} (c-seam row)")
    if stopped:
        P(f"    filter stopped early: {stopped}")
    P(f"    rows accepted (exact solutions of x^4 + {D_} z^4 = w^2): {rows}")
    P(f"    square-w hits (c-seam rows): {len(sq_hits)}")
    P(f"    max coordinate digits reached: {maxdig}")
    if not sq_hits:
        P(f"    VERDICT (B): NO square-w row in n = 2..{NWALK} — FINITE-RANGE negative "
          f"evidence, NOT a proof of absence (the per-D square-w sub-family is "
          f"Faltings-finite by the banked dimension law; absence in a finite window "
          f"settles nothing at infinity).")
    else:
        P(f"    VERDICT (B): square-w ROWS EXIST for this lane — each hit is an exact "
          f"certified (a,b,c) 4-powerful triple member with c = w^2 4-powerful "
          f"(finite-range positive evidence, each row machine-verified).")

P(f"\n[elapsed {time.time()-T0:.1f}s] DONE S109 939 engine "
  f"(A = unconditional certificates; B = finite-range evidence, honestly labeled)")

import os, shutil
os.makedirs("/home/z/my-project/TO-PUBLISH/LAX/lane-939-algebraic", exist_ok=True)
with open("/home/z/my-project/TO-PUBLISH/LAX/lane-939-algebraic/S109_sqw_output.txt", "w") as f:
    f.write("\n".join(out) + "\n")
shutil.copy("/home/z/my-project/TO-PUBLISH/LAX/lane-939-algebraic/S109_sqw_output.txt",
            "/home/z/my-project/erdos-weak-problems/wave-s107/S109_sqw_output.txt")
print("receipt written (lane + wave-s107 mirror)")
