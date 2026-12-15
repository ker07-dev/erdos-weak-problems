#!/usr/bin/env python3
"""battery1212h.py — SYNTHESIZER D-11 battery for the MINTED HYBRID LAWS
(Erdos #1212 coprime-composite walks; FULL ASSAULT S110 / p11).

HYBRID LAWS TESTED (minted statements in SYNTHESIZER.md):
  H1  e1212h_bounded_carrier_kill — THE LCM-SCALED CARRIER-COLLAPSE KILL:
      no net-(M*LN(C), M*LN(C)) +-2 one-coordinate walk with even start-sum,
      all hubs coprime and all hubs carrier-bounded (3 <= q <= C; the carrier
      is NOT required to divide M — the exact S110 non-divisor seam) exists.
      Parents: Boss e1212g_periodic_kill (LAW C + IVT + anti-diagonal) and
      Boss e291_LN_dvd (the lcm ladder) with alien named parents Jacobsthal
      1926 / Kanold 1953 (carrier-window function, machine certificates at
      github.com/albenweeks/JacobsthalFunction) + CRT period superposition.
  H2  e1212h_aggregate — THE CRT PERIOD-AGGREGATION SPLICE LAW: P copies of
      any net-(M,M) +-2 walk splice into ONE net-(M*P, M*P) +-2 walk; at
      P = LN(C) every bounded carrier 3 <= q <= C becomes a DIVISOR of the
      aggregate modulus — the S110 non-divisor seam is forced into the
      divisor class exactly at ladder scale.

TESTS
  A  THE LCM LADDER (e291_LN_dvd re-verified): every q in [3,C] divides
     lcm(1..C), C = 3..40.
  B  SCALED SELECTION (LAW C at modulus M*L): multiple of 2*M*L in
     [a, a+2*M*L] — ceil-formula vs floor-step methods (+ literal scan when
     the window is small).
  C  SPLICE (H2): P concatenated copies of a net-(M,M) walk: net (M*P,M*P),
     +-2 step law preserved (including seams), hub identity X_k + j*M.
  D  KILL MECHANISM at the scaled modulus: random net-(M*L,M*L) walks —
     IVT-window completeness, crossing attainment, ladder divisibility and
     anti-diagonal set-equality at crossed hubs, kill/dichotomy census.
  E  THE THEOREM PROBE (flood fill): the certified region
     {min>=2, gcd=1, carrier q in [3..C] on some coordinate} with +-2
     single-coordinate edges; a witness is a start s with s+(M',M') in the
     same component. LADDER-THRESHOLD census: witnesses BELOW ladder scale
     (the S110 blind seam — positive control at M'=2), ZERO witnesses at
     and above ladder scale M' = M*LN(C).
  F  JACOBSTHAL CARRIER-WINDOW CENSUS (alien law, evidence only, scan
     [1,4096]): max run of consecutive integers each divisible by some
     q in [3..C] — the enemy's bounded-carrier column resource is finite
     and small; scan-bounded, NOT a bound.
  G  SEAM DEMO: the S110-blind walk (5,3)->(7,3)->(7,5) at M=2 (carriers
     {3,5}, neither divides 2 — e1212g_periodic_kill's hcar is
     unsatisfiable, the seam is LIVE at base scale) versus its dead
     aggregate class at M' = 2*lcm(1..5) = 120 (probe E).
  T2 TARGETED ALL-CERTIFIED NON-DIVISOR FAMILY: alternating x-triple /
     y-triple (+6,+6) walks with every hub certified by the NON-DIVISOR
     carrier q=3 (q does not divide M), killed at aggregate scale: at every
     crossed hub gcd >= 3 — the kill biting inside the seam class itself.

HONEST SCOPE: odd-M content is vacuous (+-2-step walks net even
displacement); L = lcm(1..C) is even for C >= 2, so the aggregate modulus
M*L is even and the class is non-vacuous. Probes are bounded-region flood
fills (a probe can only find genuine in-region witnesses — truncation
removes edges, never adds). Jacobsthal census F is scan-bounded evidence.
"""

import random
from math import gcd

rng = random.Random(0xD11)
fails = []


def FAIL(tag, msg):
    fails.append("[%s] %s" % (tag, msg))
    print("  FAIL [%s] %s" % (tag, msg))


def lcm_range(C):
    L = 1
    for k in range(1, C + 1):
        L = L * k // gcd(L, k)
    return L


def gen_net_walk(Mnet, r, extra=3, X0=None, Y0=None):
    """Random net-(Mnet,Mnet) walk: +-2 one-coordinate steps, even start-sum.
    Returns parallel hub lists X, Y of length n+1."""
    half = Mnet // 2
    xd = r.randint(0, extra)
    yd = r.randint(0, extra)
    xu, yu = xd + half, yd + half
    moves = [0] * xu + [1] * xd + [2] * yu + [3] * yd
    r.shuffle(moves)
    if X0 is None:
        X0 = r.randint(Mnet + 2 * extra + 8, 4 * Mnet + 64)
    if Y0 is None:
        Y0 = r.randint(Mnet + 2 * extra + 8, 4 * Mnet + 64)
    if (X0 + Y0) % 2:
        Y0 += 1
    X, Y = [X0], [Y0]
    for m in moves:
        x, y = X[-1], Y[-1]
        if m == 0:
            X.append(x + 2); Y.append(y)
        elif m == 1:
            X.append(x - 2); Y.append(y)
        elif m == 2:
            X.append(x); Y.append(y + 2)
        else:
            X.append(x); Y.append(y - 2)
    return X, Y


def step_law_ok(X, Y):
    n = len(X) - 1
    for k in range(n):
        dx, dy = abs(X[k + 1] - X[k]), abs(Y[k + 1] - Y[k])
        if not ((dx == 2 and dy == 0) or (dx == 0 and dy == 2)):
            return False
    return True


# ---------------------------------------------------------------- Test A
print("A. LCM LADDER (e291_LN_dvd re-verified, C = 3..40):")
A_checked = 0
for C in range(3, 41):
    L = lcm_range(C)
    for q in range(3, C + 1):
        A_checked += 1
        if L % q != 0:
            FAIL("A-ladder", "C=%d q=%d does not divide L=%d" % (C, q, L))
print("   %d divisibility checks, fails so far: %d" % (A_checked, len(fails)))

# ---------------------------------------------------------------- Test B
print("B. SCALED SELECTION (LAW C at modulus M*L, 2000 trials):")
B_trials, B_literal = 0, 0
for _ in range(2000):
    C = rng.randint(3, 16)
    L = lcm_range(C)
    M = rng.randint(1, 40)
    M2 = M * L
    D = 2 * M2
    a = rng.randint(0, 5000)
    v1 = a if a % D == 0 else (a // D + 1) * D
    v2 = (a // D) * D
    while v2 < a:
        v2 += D
    if not (v1 == v2 and a <= v1 <= a + D and v1 % D == 0):
        FAIL("B-select", "a=%d D=%d v1=%d v2=%d" % (a, D, v1, v2))
    if D <= 4096:
        B_literal += 1
        v3 = a
        while v3 % D != 0:
            v3 += 1
        if v3 != v1:
            FAIL("B-literal", "a=%d D=%d v3=%d v1=%d" % (a, D, v3, v1))
    B_trials += 1
print("   %d trials (%d literal-scan cross-checks), fails so far: %d"
      % (B_trials, B_literal, len(fails)))

# ---------------------------------------------------------------- Test C
print("C. CRT PERIOD-AGGREGATION SPLICE (H2, 400 trials):")
C_trials = 0
for _ in range(400):
    Mnet = 2 * rng.randint(1, 8)
    X, Y = gen_net_walk(Mnet, rng, extra=6)
    n = len(X) - 1
    P = rng.randint(1, 4)
    Xf, Yf = [], []
    for j in range(P):
        ks = range(0, n + 1) if j == 0 else range(1, n + 1)
        for k in ks:
            Xf.append(X[k] + j * Mnet)
            Yf.append(Y[k] + j * Mnet)
    ok = (len(Xf) == P * n + 1 and step_law_ok(Xf, Yf)
          and Xf[0] == X[0] and Yf[0] == Y[0]
          and Xf[-1] == X[0] + P * Mnet and Yf[-1] == Y[0] + P * Mnet)
    if not ok:
        FAIL("C-splice", "structure broken Mnet=%d P=%d" % (Mnet, P))
    for j in range(P):
        for k in range(0, n + 1):
            if Xf[j * n + k] != X[k] + j * Mnet or Yf[j * n + k] != Y[k] + j * Mnet:
                FAIL("C-hub", "hub identity broken j=%d k=%d" % (j, k))
    C_trials += 1
print("   %d splices verified (net, step law, seam steps, hub identity), fails so far: %d"
      % (C_trials, len(fails)))

# ---------------------------------------------------------------- Test D
print("D. KILL MECHANISM at scaled modulus (300 random net-(M*L,M*L) walks):")
D_trials, crossings, bites, allbounded, coprime_walks, dichotomy = 0, 0, 0, 0, 0, 0
nondc = 0
for _ in range(300):
    C = rng.choice([4, 5, 6, 8, 10])
    L = lcm_range(C)
    M = rng.choice([2, 4, 6])
    M2 = M * L
    X, Y = gen_net_walk(M2, rng, extra=3)
    n = len(X) - 1
    S = [x + y for x, y in zip(X, Y)]
    S0 = S[0]
    hubs = list(zip(X, Y))
    D_trials += 1
    if S[-1] != S0 + 2 * M2:
        FAIL("D-net", "sum net wrong")
    got = set(S)
    for v in range(S0, S0 + 2 * M2 + 1, 2):
        if v not in got:
            FAIL("D-ivt", "parity value v=%d not attained (M2=%d)" % (v, M2))
            break
    crossed = [k for k, s in enumerate(S) if s % (2 * M2) == 0]
    if not crossed:
        FAIL("D-cross", "no crossed hub (M2=%d)" % M2)
    crossings += len(crossed)
    for k in crossed:
        for q in range(3, C + 1):
            if X[k] % q == 0 or Y[k] % q == 0:
                if S[k] % q != 0:
                    FAIL("D-ladder", "carrier q=%d not dividing crossed sum" % q)
                if (X[k] % q == 0) != (Y[k] % q == 0):
                    # anti-diagonal: q | S and q | one coordinate forces q | both
                    FAIL("D-antidiag", "sharing broken q=%d k=%d" % (q, k))
                if M % q != 0 and M2 % q == 0:
                    nondc += 1
    cert = all(any(x % q == 0 or y % q == 0 for q in range(3, C + 1))
               for x, y in hubs)
    if cert:
        allbounded += 1
        if all(gcd(x, y) == 1 for x, y in hubs):
            FAIL("D-kill", "all-bounded all-coprime walk EXISTS (C=%d M=%d M2=%d)" % (C, M, M2))
        else:
            bites += 1
    if all(gcd(x, y) == 1 for x, y in hubs):
        coprime_walks += 1
        if not any(all(x % q != 0 and y % q != 0 for q in range(3, C + 1))
                   for x, y in hubs):
            FAIL("D-dichotomy", "all-coprime walk with no C-rough hub (C=%d)" % C)
        else:
            dichotomy += 1
print("   %d walks; crossings attained %d; anti-diagonal sharing GREEN;"
      " ladder divisibility GREEN" % (D_trials, crossings))
print("   random-walk census: all-bounded walks %d (kill bites %d),"
      " all-coprime walks %d (C-rough escape hub present %d),"
      " non-divisor-of-M carrier hits at crossed hubs %d" %
      (allbounded, bites, coprime_walks, dichotomy, nondc))

# ---------------------------------------------------------------- Test E
print("E. THE THEOREM PROBE (flood fill, ladder-threshold census):")


def probe(M2, C, side, expect):
    """Flood-fill the certified region on [2, M2+side]^2 with +-2 edges.
    expect = 'zero' (assert no witnesses), 'live' (assert >= 1 witness),
    'census' (no assert)."""
    R = M2 + side
    W = R + 1
    certg = bytearray(W * W)
    for x in range(2, W):
        base = x * W
        for y in range(2, W):
            if gcd(x, y) == 1:
                for q in range(3, C + 1):
                    if x % q == 0 or y % q == 0:
                        certg[base + y] = 1
                        break
    lab = [0] * (W * W)
    comps = 0
    for i in range(W * W):
        if certg[i] and lab[i] == 0:
            comps += 1
            lab[i] = comps
            stack = [i]
            while stack:
                j = stack.pop()
                x, y = divmod(j, W)
                for nx, ny in ((x + 2, y), (x - 2, y), (x, y + 2), (x, y - 2)):
                    if 2 <= nx < W and 2 <= ny < W:
                        m = nx * W + ny
                        if certg[m] and lab[m] == 0:
                            lab[m] = comps
                            stack.append(m)
    witnesses, targets = 0, 0
    for x in range(2, W - M2):
        for y in range(2, W - M2):
            if (x + y) % 2 == 0 and certg[x * W + y]:
                t = (x + M2) * W + (y + M2)
                if certg[t]:
                    targets += 1
                    if lab[t] == lab[x * W + y]:
                        witnesses += 1
                        if expect == "zero":
                            FAIL("E-probe", "witness (%d,%d) M2=%d C=%d" % (x, y, M2, C))
    if expect == "live" and witnesses == 0:
        FAIL("E-control", "positive control missing at M2=%d C=%d" % (M2, C))
    return witnesses, targets, comps


probes = [
    (2, 5, 20, "live"),     # base modulus: the S110-blind seam is LIVE
    (6, 5, 24, "census"),
    (12, 5, 30, "census"),
    (30, 5, 40, "census"),  # below ladder scale L=60
    (60, 5, 52, "zero"),    # = 1*lcm(1..5)
    (120, 5, 52, "zero"),   # = 2*lcm(1..5) — carriers 3,5 do NOT divide 2
    (240, 5, 40, "zero"),
    (420, 5, 30, "zero"),   # = 7*lcm(1..5) — carriers 3,4,5 do NOT divide 7
    (840, 8, 20, "zero"),   # = 1*lcm(1..8)
    (12, 4, 40, "zero"),    # = 1*lcm(1..4)
    (120, 4, 52, "zero"),   # = 10*lcm(1..4)
    (180, 6, 30, "zero"),   # = 3*lcm(1..6)
]
for (M2, C, side, expect) in probes:
    w, t, comps = probe(M2, C, side, expect)
    tag = {"zero": "KILLED (0 witnesses)", "live": "LIVE (seam witness present)",
           "census": "census"}[expect]
    print("   M'=%4d C=%2d L=%5d side=%2d: components=%6d in-region targets=%5d"
          " witnesses=%d  [%s]" % (M2, C, lcm_range(C), side, comps, t, w, tag))

# ---------------------------------------------------------------- Test F
print("F. JACOBSTHAL CARRIER-WINDOW CENSUS (alien law, scan [1,4096]):")
for C in range(3, 21):
    best, cur = 0, 0
    for t in range(1, 4097):
        if any(t % q == 0 for q in range(3, C + 1)):
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 0
    print("   C=%2d: max consecutive carrier-certified run = %d" % (C, best))

# ---------------------------------------------------------------- Test G
print("G. SEAM DEMO — the S110-blind walk at base modulus M = 2:")
walkG = [(5, 3), (7, 3), (7, 5)]
okG = (walkG[0][0] + walkG[0][1]) % 2 == 0
for k in range(2):
    dx, dy = abs(walkG[k + 1][0] - walkG[k][0]), abs(walkG[k + 1][1] - walkG[k][1])
    okG = okG and ((dx == 2 and dy == 0) or (dx == 0 and dy == 2))
netG = (walkG[-1][0] - walkG[0][0], walkG[-1][1] - walkG[0][1])
copG = all(gcd(x, y) == 1 for x, y in walkG)
certG = all(any(x % q == 0 or y % q == 0 for q in (3, 5)) for x, y in walkG)
nodiv = all(q % 2 != 0 for q in (3, 5))
if not (okG and netG == (2, 2) and copG and certG and nodiv):
    FAIL("G-seam", "seam-demo walk failed its checks")
print("   walk (5,3)->(7,3)->(7,5): steps +-2 OK, net (2,2), start-sum 8 even,")
print("   all hubs coprime, all hubs certified by carriers {3,5} with"
      " 3∤2 and 5∤2 — e1212g_periodic_kill hcar (q | M) UNSATISFIABLE:")
print("   the S110 kill cannot fire at M=2 — the seam is LIVE at base scale.")
print("   its aggregate class M' = 2*lcm(1..5) = 120: probe E reports 0"
      " witnesses — seam DEAD at ladder scale (the hybrid's advance).")

# ---------------------------------------------------------------- Test T2
print("T2. TARGETED ALL-CERTIFIED NON-DIVISOR FAMILY (carrier q=3, killed"
      " at aggregate scale):")
T2_bites = 0
for (M, C) in [(2, 5), (1, 4), (3, 6), (2, 8), (5, 10)]:
    L = lcm_range(C)
    M2 = M * L
    if M2 % 6 != 0:
        FAIL("T2-setup", "M2=%d not divisible by 6" % M2)
        continue
    a = 2 * rng.randint(1, 40) + 1
    b = 2 * rng.randint(1, 40) + 1     # a+b even => start-sum 3(a+b) even
    x0, y0 = 3 * a, 3 * b
    A = B = M2 // 6                    # x-triples / y-triples, each net (6,0)/(0,6)
    moves = []
    for i in range(A + B):
        moves.extend([0, 0, 0] if i % 2 == 0 else [2, 2, 2])
    X, Y = [x0], [y0]
    for m in moves:
        x, y = X[-1], Y[-1]
        if m == 0:
            X.append(x + 2); Y.append(y)
        else:
            X.append(x); Y.append(y + 2)
    n = len(X) - 1
    S = [x + y for x, y in zip(X, Y)]
    hubs = list(zip(X, Y))
    if not (step_law_ok(X, Y) and X[-1] == x0 + M2 and Y[-1] == y0 + M2):
        FAIL("T2-struct", "M=%d C=%d" % (M, C))
    if not all(any(x % q == 0 or y % q == 0 for q in range(3, C + 1)) for x, y in hubs):
        FAIL("T2-cert", "some hub uncertified M=%d C=%d" % (M, C))
    crossed = [k for k, s in enumerate(S) if s % (2 * M2) == 0]
    if not crossed:
        FAIL("T2-cross", "no crossed hub M=%d C=%d" % (M, C))
    for k in crossed:
        if gcd(X[k], Y[k]) < 3:
            FAIL("T2-kill", "crossed hub gcd < 3 — KILL BROKEN (M=%d C=%d k=%d)" % (M, C, k))
    if all(gcd(x, y) == 1 for x, y in hubs):
        FAIL("T2-kill", "all-certified walk all-coprime — KILL BROKEN")
    T2_bites += 1
    print("   M=%d C=%d: M'=M*L=%d, %d hubs, ALL certified by q=3 (%s —"
          " carrier class exercised), crossed hubs %d, gcd at every crossed hub >= 3"
          " — KILL BITES" % (M, C, M2, n + 1,
          ("3∤%d — NON-divisor carrier" % M) if M % 3 != 0 else ("3∣%d — divisor carrier" % M),
          len(crossed)))
print("   targeted family: %d/5 aggregate-scale walks killed inside the"
      " non-divisor seam class" % T2_bites)

# ---------------------------------------------------------------- Summary
print("")
print("TOTAL FAILURES: %d" % len(fails))
if len(fails) == 0:
    print("VERDICT: GREEN")
else:
    for f in fails:
        print("  " + f)
    print("VERDICT: RED")
import sys
sys.exit(0 if len(fails) == 0 else 1)
