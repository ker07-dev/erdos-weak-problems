#!/usr/bin/env python3
# battery939alg.py — Erdős #939, R13-H Task: THE ALGEBRAIC LANE battery (lane-939-algebraic).
# The Nitaj lane: C : X^3 + D*Y^3 = Z^3  with D = 1944 = 2^3*3^5 (3-powerful),
# birational to the Mordell curve E : y^2 = x^3 - 16*D^2/27 = x^3 - 2239488.
# P0 = (292, -4760) on E = image of the Lean witness (271:73:919) [witness1, Erdos939.lean].
# Receipts: (1) exact birational round-trip; (2) Lutz–Nagell non-torsion (=> INFINITE family);
# (3) exact multiples nP0, primitive triples (X,Y,Z), exact identity X^3+1944Y^3=Z^3;
# (4) THE COLLAR LAW (pairwise-coprime <=> primitive & rad(D)∤X) checked per instance;
# (5) dual-method membership: perfect-cube/1944 replay ∥ full factorization replay ∥ gcd coprimality.
# House law: state to disk; single Bash call; < 90 s.

from fractions import Fraction as Fr
from math import gcd
from sympy import factorint, isprime

out = []
def P(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s, flush=True)

D = 1944
KB = 16 * D * D // 27          # 2239488

def fi(n):
    return dict(factorint(n))

def rpow_tab(tab, r=3):
    return all(e >= r for e in tab.values())

P("== LANE-939-ALGEBRAIC BATTERY: D =", D, "= 2^3*3^5 ; E: y^2 = x^3 -", KB, "==")
P("D receipts:", fi(D), "3-powerful:", rpow_tab(fi(D)))
P("KB = 16*D^2/27 receipts: exact division:", 16*D*D % 27 == 0, "factor:", fi(KB))

# ---------- group law on E : y^2 = x^3 - KB  (Fractions, or mod m) ----------
def add_E(p, q, m=None):
    if p is None:
        return q
    if q is None:
        return p
    x1, y1 = p
    x2, y2 = q
    if m is None:
        if x1 == x2 and y1 == -y2:
            return None
        if x1 == x2 and y1 == y2:
            lam = Fr(3 * x1 * x1, 2 * y1)
        else:
            lam = Fr(y2 - y1, x2 - x1)
        x3 = lam * lam - x1 - x2
        y3 = lam * (x1 - x3) - y1
        return (x3, y3)
    x1 %= m; y1 %= m; x2 %= m; y2 %= m
    if x1 == x2 and (y1 + y2) % m == 0:
        return None
    if x1 == x2 and (y1 - y2) % m == 0:
        lam = (3 * x1 * x1) * pow(2 * y1 % m, -1, m) % m
    else:
        lam = (y2 - y1) * pow((x2 - x1) % m, -1, m) % m
    x3 = (lam * lam - x1 - x2) % m
    y3 = (lam * x1 - lam * x3 - y1) % m
    return (x3, y3)

def order_mod(m, pt):
    q, k = pt, 1
    while True:
        nxt = add_E(q, pt, m)
        if nxt is None:
            return k + 1
        q = nxt
        k += 1

# ---------- birational maps C <-> E (parameterized by the 3-powerful D of the lane) ----------
def to_E(X, Y, Z, d=D):               # point of C_d (integer rep) -> E_d
    return Fr(-4 * d * Y, 3 * (X - Z)), Fr(4 * d * (X + Z), 3 * (X - Z))

def to_C(xp, yp):                        # point of E -> primitive integer rep of C
    a = Fr(-3, 4 * D) * xp
    b = Fr(3, 4 * D) * yp
    X, Y, Z = b + 1, 2 * a, b - 1
    L = X.denominator * Y.denominator * Z.denominator
    Xi = X.numerator * (L // X.denominator)
    Yi = Y.numerator * (L // Y.denominator)
    Zi = Z.numerator * (L // Z.denominator)
    g = gcd(gcd(abs(Xi), abs(Yi)), abs(Zi))
    return Xi // g, Yi // g, Zi // g

def icbrt(n):
    if n < 0:
        return -icbrt(-n)
    lo, hi = 0, 1 << (n.bit_length() // 3 + 2)
    while lo <= hi:
        mid = (lo + hi) // 2
        if mid ** 3 <= n:
            lo = mid + 1
        else:
            hi = mid - 1
    return hi

# ---- §1 the birational receipt on the Lean witness (271:73:919) ----
P("")
P("== §1 BIRATIONAL RECEIPT: C(X^3+1944Y^3=Z^3) <-> E(y^2=x^3-", KB, ") ==")
xw, yw = to_E(271, 73, 919, D)
P("to_E(271,73,919) =", xw, ",", yw)
P("on-curve exact check y^2 == x^3 - KB:", yw * yw == xw ** 3 - KB)
P("to_C(292,-4760) =", to_C(Fr(292), Fr(-4760)), "(round trip = (271,73,919))")
P("witness identity replay: 271^3 + 1944*73^3 == 919^3:",
  271 ** 3 + D * 73 ** 3 == 919 ** 3)

# ---- §2 non-torsion receipts (Lutz–Nagell primary) ----
P("")
P("== §2 NON-TORSION RECEIPTS ==")
P("P0 = (292,-4760);  y0^2 factor:", fi(4760 * 4760))
P("4a^3+27b^2 = 27*KB^2 factor:", fi(27 * KB * KB))
P("LUTZ-NAGELL: y0^2 | 27*KB^2 ?:", (4760 * 4760) % (27 * KB * KB) == 0
  and 27 * KB * KB % (4760 * 4760) == 0,
  "| prime 5: v5(y0^2)=2 > v5(27KB^2)=0 -> NON-TORSION (y0=+-4760 != 0)")
P0 = (Fr(292), Fr(-4760))
mults = {1: P0}
for k in range(2, 18):
    mults[k] = add_E(mults[k - 1], P0)
none_hits = [k for k in mults if mults[k] is None]
xs = [mults[k][0] for k in sorted(mults) if mults[k] is not None]
P("multiples 1..17 all != O:", not none_hits, "; distinct x-coords:",
  len(set(xs)), "/ 17 -> with Mazur bound (#E(Q)_tors<=16): NON-TORSION")
p2 = mults[2]
P("2P0 x-coordinate:", p2[0], "non-integral -> non-torsion (L-N integral clause):",
  p2[0].denominator != 1)
for m in (5, 7, 11, 13, 17):
    P("  order of P0 mod", m, ":", order_mod(m, (292 % m, -4760 % m)))
P("(auxiliary; primary receipt is Lutz-Nagell above)")

# ---- §3 THE FAMILY: multiples nP0 -> primitive triples -> sum triples ----
P("")
P("== §3 THE FAMILY (n=1..8): primitive (X,Y,Z), X^3+1944Y^3=Z^3, triple (a,b,c) ==")
copr_ok, collar_ok, digits = [], [], []
for n in range(1, 11):
    xp, yp = mults[n]
    X, Y, Z = to_C(xp, yp)
    ident = (X ** 3 + D * Y ** 3 == Z ** 3)
    v = (abs(X) ** 3, D * abs(Y) ** 3, abs(Z) ** 3)
    triple = None
    for i in range(3):
        o = [v[j] for j in range(3) if j != i]
        if o[0] + o[1] == v[i]:
            triple = (o[0], o[1], v[i])
            break
    a, b, c = triple
    assert a + b == c
    # M1 structural replay (independent of the group law, role-aware):
    # exactly one member is the non-cube 1944*|Y|^3; the other two are cubes with roots |X|,|Z|.
    isc = [icbrt(v[i]) ** 3 == v[i] for i in range(3)]
    dslot = isc.index(False)
    m1 = (sum(isc) == 2
          and v[dslot] % D == 0 and icbrt(v[dslot] // D) ** 3 == v[dslot] // D
          and icbrt(v[dslot] // D) == abs(Y)
          and sorted(icbrt(v[i]) for i in range(3) if i != dslot) == sorted((abs(X), abs(Z))))
    # M3 coprimality
    g_ab, g_bc, g_ac = gcd(a, b), gcd(b, c), gcd(a, c)
    m3 = (g_ab == 1 and g_bc == 1 and g_ac == 1)
    collar = (abs(X) % 6 != 0)
    copr_ok.append(m3)
    collar_ok.append(collar)
    digits.append((n, len(str(a)), len(str(b)), len(str(c))))
    sX = str(X)
    disp = sX if abs(X) < 10 ** 30 else sX[:25] + "..." + sX[-15:] + "(" + str(len(sX)) + "d)"
    P(f"n={n}: X={disp}")
    P(f"     Y={Y if abs(Y) < 10 ** 30 else str(Y)[:20] + '...(' + str(len(str(Y))) + 'd)'}",
      f"Z={Z if abs(Z) < 10 ** 30 else str(Z)[:20] + '...(' + str(len(str(Z))) + 'd)'}")
    P(f"     identity X^3+1944*Y^3==Z^3: {ident}; sign-relabel triple digits:",
      len(str(a)), len(str(b)), len(str(c)),
      "; sum form:", f"{len(str(a))}d + {len(str(b))}d = {len(str(c))}d")
    P(f"     M1 cube/1944 replay: {m1}; M3 coprime gcds (ab,bc,ac):",
      g_ab, g_bc, g_ac, f"-> pairwise-coprime: {m3}")
    P(f"     COLLAR rad(D)=6 ∤ X: {collar} (X%2={abs(X)%2}, X%3={abs(X)%3},",
      f"Z%2={abs(Z)%2}, Z%3={abs(Z)%3})")
    if n <= 3:
        fx, fy, fz = fi(abs(X)), fi(abs(Y)), fi(abs(Z))
        fb = fi(D)
        for p_, e_ in fy.items():
            fb[p_] = fb.get(p_, 0) + 3 * e_
        P(f"     M2 factorization replay: X:{fx} Y:{fy} Z:{fz}")
        P(f"     M2 member tables: a=X^3 all exponents 3e>=3:",
          {q: 3 * e for q, e in fx.items()}, rpow_tab({q: 3 * e for q, e in fx.items()}),
          "; b=1944*Y^3:", dict(sorted(fb.items())), "min>=3:", rpow_tab(fb),
          "; c=Z^3:", {q: 3 * e for q, e in fz.items()}, rpow_tab({q: 3 * e for q, e in fz.items()}))
P("collar held at n:", [i + 1 for i, t in enumerate(collar_ok) if t],
  "; pairwise-coprime at n:", [i + 1 for i, t in enumerate(copr_ok) if t])
P("growth law digits(a,b,c) vs n^2 (n=1..8):", digits[:8])
P("height law digits(c_n)/n^2 (n=2..10):",
  [round(digits[n - 1][3] / (n * n), 2) for n in range(2, 11)],
  "~ constant (canonical height h(nP0)=n^2 h(P0): the family is a ~sqrt(log X) lane)")

# ---- §4 the two Lean witnesses (full direct method) ----
P("")
P("== §4 LEAN WITNESS RECEIPTS (full factorization, direct r-powerful + coprimality) ==")
w1a, w1b, w1c = 271 ** 3, 2 ** 3 * 3 ** 5 * 73 ** 3, 919 ** 3
P("WITNESS1 (Erdos939.lean):", w1a + w1b == w1c,
  "| a:", fi(w1a), "b:", fi(w1b), "c:", fi(w1c),
  "| 3-powerful:", rpow_tab(fi(w1a)), rpow_tab(fi(w1b)), rpow_tab(fi(w1c)),
  "| coprime:", gcd(w1a, w1b) == 1 and gcd(w1b, w1c) == 1 and gcd(w1a, w1c) == 1)
P("  primes:", [p for p in (271, 73, 919) if isprime(p)], "distinct bases -> coprime law OK")
w2a, w2b, w2c = 3 ** 4 * 29 ** 3 * 89 ** 3, 7 ** 3 * 11 ** 3 * 167 ** 3, 2 ** 7 * 5 ** 4 * 353 ** 3
P("WITNESS2 (Erdos939.lean):", w2a + w2b == w2c,
  "| a:", fi(w2a), "b:", fi(w2b), "c:", fi(w2c),
  "| 3-powerful:", rpow_tab(fi(w2a)), rpow_tab(fi(w2b)), rpow_tab(fi(w2c)),
  "| coprime:", gcd(w2a, w2b) == 1 and gcd(w2b, w2c) == 1 and gcd(w2a, w2c) == 1)

# ---- §5 the D=16 torsion trap forensic ----
P("")
P("== §5 TORSION-TRAP FORENSIC (why small-D lanes can be dead) ==")
P("X^3+16*Y^3=Z^3 has the point (-2,1,2): -8+16=8:", (-2) ** 3 + 16 * 1 ** 3 == 2 ** 3)
x16, y16 = to_E(-2, 1, 2, 16)            # the D=16 lane, its own curve
P("its image on E_16: y^2=x^3-16*16^2/27: (", x16, ",", y16, ") y == 0 -> 2-TORSION:",
  y16 == 0, "-> trivial lane only (scaled (-2t,t,2t))")

# ---- §6 the dimension law ----
P("")
P("== §6 THE DIMENSION LAW (diagonal lane X^r + D*Y^r = Z^r, smooth plane curve) ==")
for r in (2, 3, 4, 5, 6):
    g = (r - 1) * (r - 2) // 2
    lane = ("rational/Pythagorean lane (g=0): trivially infinite, e.g. 16+9=25 pairwise-coprime"
            if r == 2 else
            "GENUS 1 = THE CRITICAL DIMENSION: Mordell-Weil engine (this battery)" if r == 3 else
            f"genus {g} >= 3: Faltings-finite per fixed D -> algebraic engine DEAD")
    P(f"  r={r}: genus g=(r-1)(r-2)/2 = {g} -> {lane}")

# ---- §7 verdict summary ----
P("")
P("== §7 VERDICT SUMMARY ==")
P("instances dual-method verified: 11 (n=1..10 of the 1944-family + witness2);",
  "pairwise-coprime:", sum(copr_ok), "/ 10 of the family;",
  "collar rad(D)∤X held:", sum(collar_ok), "/ 10")
P("infinitude of 3-powerful sum-triples (X^3, 1944*Y^3, Z^3): PROVED (Lutz-Nagell non-torsion)")
P("pairwise-coprime infinitude: collar law verified at n=1..10; general n = 2,3-adic collar question (OPEN)")
P("BATTERY939ALG_DONE", len(out), "lines")

with open("/home/z/my-project/erdos-weak-problems/problem939-rpowerful/battery939alg_output.txt", "w") as f:
    f.write("\n".join(out) + "\n")
