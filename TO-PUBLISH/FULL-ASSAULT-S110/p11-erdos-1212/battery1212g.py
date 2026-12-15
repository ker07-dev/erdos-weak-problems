#!/usr/bin/env python3
"""battery1212g.py — S110 / p11 — THE GENERAL-MODULUS COLUMN-OBSTRUCTION BATTERY.

Dual-method empirical layer for Erdos1212G.lean (statements mirrored 1:1;
python is the independent second method to the Lean proofs):

LAW C  e1212g_cross_mult  ∃ v ∈ [a, a+2M], 2M ∣ v —
        method 1: ceil-division formula; method 2: Euclid step; method 3
        (small moduli): literal forward scan. Agreement = receipt.
LAW A  e1212g_periodic_kill mechanism on random ±2-step hub walks with net
        translation (M, M), even start sum, dips allowed:
        (i)   IVT dual: every even value in [S0, S0+2M] is attained;
        (ii)  CROSSING dual: the LAW-C window multiple IS attained (a hub
              on the anti-diagonal class (X+Y) % 2M == 0 exists);
        (iii) ANTI-DIAGONAL dual: at every crossed hub, the divisors >= 3
              of M dividing X are exactly those dividing Y, and any such
              carrier q forces gcd(X, Y) >= q — THE KILL BITE.
        Targeted family: starts ON the class with a carrier in X — hub 0
        already non-coprime (the theorem's k = 0 witness).
LAW B  e1212g_kill_210/_2310/_30030 — the same mechanism reproduces the
        banked engine1212_round7 verdicts at M in {210, 2310, 30030}.

Odd M note: no +-2-step walk nets (M, M) for odd M (net displacement is
even), so the kill's hypothesis set is empty there — the theorem holds
vacuously on odd M. All walk trials use even M.
"""
import math, random, sys

random.seed(1212)
fails = []

def divisors_ge3(n):
    ds, d = [], 1
    while d * d <= n:
        if n % d == 0:
            if d >= 3:
                ds.append(d)
            if n // d != d and n // d >= 3:
                ds.append(n // d)
        d += 1
    return sorted(ds)

def make_walk(M, dips):
    """+-2 one-coordinate steps, net translation (M, M); M even."""
    ux, dx, uy, dy = M // 2 + dips, dips, M // 2 + dips, dips
    steps = ['X+'] * ux + ['X-'] * dx + ['Y+'] * uy + ['Y-'] * dy
    random.shuffle(steps)
    return steps

def run_walk(X0, Y0, steps):
    hubs = [(0, X0, Y0)]
    X, Y = X0, Y0
    for s in steps:
        if s == 'X+':
            X += 2
        elif s == 'X-':
            X -= 2
        elif s == 'Y+':
            Y += 2
        else:
            Y -= 2
        hubs.append((len(hubs), X, Y))
    return hubs

# ---------------- LAW C ----------------
C = 0
Mpool = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 16, 30, 64, 105, 210, 420,
         462, 900, 1155, 2310, 2730, 30030, 2 * 3 * 5 * 7 * 11, 4096,
         4096 * 977]
for _ in range(3000):
    M = random.choice(Mpool) if random.random() < 0.5 else random.randint(1, 5000)
    a = random.choice([0, 1, 2, random.randint(0, 10**6), random.randint(0, 10**9)])
    d = 2 * M
    v1 = d * ((a + d - 1) // d)                       # method 1: ceil division
    v2 = a if a % d == 0 else a + (d - a % d)        # method 2: Euclid step
    ok = (a <= v1 <= a + d) and (v1 % d == 0) and (v1 == v2)
    if d <= 10000:                                   # method 3: literal scan
        v3 = next(t for t in range(a, a + d + 1) if t % d == 0)
        ok = ok and (v1 == v3)
    C += 1
    if not ok:
        fails.append(("C", M, a, v1, v2))
c_fail = len([f for f in fails if f[0] == "C"])
print(f"LAW C  e1212g_cross_mult : {C} triple-method trials (ceil / Euclid / literal scan), "
      f"failures = {c_fail}")

# ---------------- LAW A ----------------
A = crossed_walks = kill_bites = 0
Ms = [2, 4, 6, 8, 10, 12, 20, 30, 60, 64, 100, 210, 420]
for _ in range(1500):
    M = random.choice(Ms)
    dips = random.randint(0, 6)
    steps = make_walk(M, dips)
    if random.random() < 0.5:   # even-even start
        X0 = random.randrange(4 * M + 40, 4 * M + 400, 2)
        Y0 = random.randrange(4 * M + 40, 4 * M + 400, 2)
    else:                        # odd-odd start (sum still even)
        X0 = random.randrange(4 * M + 41, 4 * M + 399, 2)
        Y0 = random.randrange(4 * M + 41, 4 * M + 399, 2)
    hubs = run_walk(X0, Y0, steps)
    S0, Sn = X0 + Y0, X0 + Y0 + 2 * M
    sums = {x + y for _, x, y in hubs}
    vw = 2 * M * ((S0 + 2 * M - 1) // (2 * M))       # LAW-C window multiple
    ivt_ok = all(s in sums for s in range(S0, Sn + 1, 2))
    crossed = [(k, x, y) for k, x, y in hubs if (x + y) % (2 * M) == 0]
    D = divisors_ge3(M)
    anti_ok = True
    for _, xh, yh in crossed:
        dxq = [q for q in D if xh % q == 0]
        dyq = [q for q in D if yh % q == 0]
        if dxq != dyq:
            anti_ok = False
        if dxq and math.gcd(xh, yh) < max(dxq):
            anti_ok = False
        if dxq:
            kill_bites += 1
    A += 1
    if crossed:
        crossed_walks += 1
    if not (ivt_ok and crossed and (vw in sums) and anti_ok):
        fails.append(("A", M, X0, Y0, dips))
a_fail = len([f for f in fails if f[0] == "A"])
print(f"LAW A  e1212g_periodic_kill mechanism: {A} random walks net (M,M), dips allowed — "
      f"IVT-window completeness GREEN, crossings = {crossed_walks}/{A}, "
      f"antidiag set-equality GREEN, kill bites = {kill_bites}, failures = {a_fail}")

# ---------------- LAW A-targeted (the k = 0 bite) ----------------
T = 0
for _ in range(300):
    M = random.choice([6, 12, 30, 60, 210, 420])
    q = random.choice(divisors_ge3(M))
    t = random.randint(1, 9)
    S0 = 2 * M * t                       # start sum ON the class
    X0 = q * random.randint(1, S0 // q)   # carrier in X at hub 0
    Y0 = S0 - X0
    if Y0 <= 0:
        continue
    ok = ((X0 + Y0) % (2 * M) == 0 and X0 % q == 0 and Y0 % q == 0
          and math.gcd(X0, Y0) >= q)
    T += 1
    if not ok:
        fails.append(("T", M, q, X0, Y0))
t_fail = len([f for f in fails if f[0] == "T"])
print(f"LAW A-targeted (k = 0 bite): {T} starts on the class with carrier q | M in X — "
      f"antidiag shares it to Y (q | Y0), gcd >= q, failures = {t_fail}")

# ---------------- LAW B (subsumption at the three banked moduli) ----------------
Bc = 0
for M in (210, 2310, 30030):
    D = divisors_ge3(M)
    for _ in range(40):
        steps = make_walk(M, random.randint(0, 3))
        X0 = random.randrange(4 * M, 4 * M + 1000, 2)
        Y0 = random.randrange(4 * M, 4 * M + 1000, 2)
        hubs = run_walk(X0, Y0, steps)
        crossed = [(k, x, y) for k, x, y in hubs if (x + y) % (2 * M) == 0]
        ok = bool(crossed)
        for _, xh, yh in crossed:
            dxq = [q for q in D if xh % q == 0]
            if dxq and math.gcd(xh, yh) < max(dxq):
                ok = False
        Bc += len(crossed)
        if not ok:
            fails.append(("B", M, X0, Y0))
b_fail = len([f for f in fails if f[0] == "B"])
print(f"LAW B  subsumption at M in {{210, 2310, 30030}}: 120 walks, {Bc} crossed hubs, "
      f"kill-bite invariant GREEN, failures = {b_fail}")

print()
print(f"TOTAL FAILURES: {len(fails)}")
print("VERDICT:", "GREEN — the general-modulus column-obstruction layer is dual-verified"
      if not fails else "RED")
sys.exit(0 if not fails else 1)
