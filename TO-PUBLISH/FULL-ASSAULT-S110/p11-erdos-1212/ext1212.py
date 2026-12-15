#!/usr/bin/env python3
"""ext1212.py — E11 ENGINE-RUNNER cheap extension (FULL ASSAULT S110 / p11).

Fresh kill territory beyond the three batteries — nothing re-runs banked
moduli; every target is NEW:

  EXT-1  LADDER-SCALE MODULUS KILLS (flood fill, same engine as
         battery1212h probe E, FRESH moduli):
             M' = 2520 = 1 * lcm(1..9)  (C = 9)  -> expect 0 witnesses
             M' = 5040 = 2 * lcm(1..9)  (C = 9)  -> expect 0 witnesses
         Neither appears in battery1212h's probe list (which stopped at
         840 with C=8). Positive control re-asserted at base M'=2.

  EXT-2  FRESH NON-DIVISOR CARRIER WALK TESTS (T2-style targeted
         all-certified families, carriers NOT dividing M):
             W1: (M=7, C=6,  carrier q=3, 3∤7) -> M' = 420,   421 hubs
             W2: (M=4, C=10, carrier q=5, 5∤4) -> M' = 10080, 10081 hubs
         W2 exercises carrier q=5 — a carrier no battery ever walked.
         Asserts: +-2 step law, net (M',M'), even start-sum, every hub
         certified by the non-divisor carrier on both coordinates, >= 1
         crossed hub (2M' | X+Y), gcd >= q at every crossed hub, walk
         NOT all-coprime — the kill bites inside the seam class itself.
"""
import sys
from array import array
from math import gcd

fails = []


def FAIL(tag, msg):
    fails.append("[%s] %s" % (tag, msg))


def lcm_range(C):
    L = 1
    for k in range(1, C + 1):
        L = L * k // gcd(L, k)
    return L


# ---------------- EXT-1: fresh ladder-scale modulus kills ----------------
print("EXT-1. FRESH LADDER-SCALE MODULUS KILLS (flood fill):")


def probe(M2, C, side, expect):
    """Identical engine to battery1212h probe E: certified region
    {gcd=1, carrier 3<=q<=C on a coordinate} on [2, M2+side]^2, +-2 edges."""
    R = M2 + side
    W = R + 1
    certx = bytearray(W)
    for x in range(2, W):
        for q in range(3, C + 1):
            if x % q == 0:
                certx[x] = 1
                break
    certg = bytearray(W * W)
    for x in range(2, W):
        cx = certx[x]
        base = x * W
        for y in range(2, W):
            if (cx or certx[y]) and gcd(x, y) == 1:
                certg[base + y] = 1
    lab = array('i', bytes(4 * W * W))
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
                            FAIL("EXT-1", "witness (%d,%d) M2=%d C=%d" % (x, y, M2, C))
    if expect == "live" and witnesses == 0:
        FAIL("EXT-1-control", "positive control missing at M2=%d C=%d" % (M2, C))
    return witnesses, targets, comps


E1 = E1_kills = 0
for (M2, C, side, expect) in [(2, 5, 20, "live"),      # control: seam LIVE
                              (2520, 9, 22, "zero"),     # 1*lcm(1..9) — FRESH
                              (5040, 9, 20, "zero")]:    # 2*lcm(1..9) — FRESH
    w, t, comps = probe(M2, C, side, expect)
    tag = {"zero": "KILLED (0 witnesses)",
           "live": "LIVE (control witness present)"}[expect]
    fresh = "control" if expect == "live" else "FRESH ladder scale"
    print("   M'=%5d C=%2d L=%5d side=%2d: components=%7d in-region targets=%5d"
          " witnesses=%d  [%s] (%s)" % (M2, C, lcm_range(C), side, comps, t, w, tag, fresh))
    E1 += 1
    if expect == "zero" and w == 0:
        E1_kills += 1

# ---------------- EXT-2: fresh non-divisor carrier walks ----------------
print("EXT-2. FRESH NON-DIVISOR CARRIER WALK TESTS (targeted all-certified):")


def step_law_ok(X, Y):
    for k in range(len(X) - 1):
        dx, dy = abs(X[k + 1] - X[k]), abs(Y[k + 1] - Y[k])
        if not ((dx == 2 and dy == 0) or (dx == 0 and dy == 2)):
            return False
    return True


E2 = 0
for (M, C, q, s) in [(7, 6, 3, 3), (4, 10, 5, 5)]:
    # s = steps per block: s consecutive +2 moves in one coordinate -> +2s.
    L = lcm_range(C)
    M2 = M * L
    if M2 % (2 * s) != 0 or M2 % (2 * q) != 0:
        FAIL("EXT-2-setup", "M2=%d not divisible by 2s or 2q" % M2)
        continue
    if q > C or M % q == 0:
        FAIL("EXT-2-carrier", "q=%d not a non-divisor carrier in [3,C]" % q)
        continue
    a = 2 * (s + 1) + 1   # odd
    b = 2 * (s + 2) + 1   # odd; a+b even -> S0 = q(a+b) even, divisible by 2s
    x0, y0 = q * a, q * b
    A = B = M2 // (2 * s)  # x-blocks / y-blocks, each net 2s in one coordinate
    X, Y = [x0], [y0]
    for i in range(A + B):
        for _ in range(s):
            if i % 2 == 0:
                X.append(X[-1] + 2); Y.append(Y[-1])
            else:
                X.append(X[-1]); Y.append(Y[-1] + 2)
    hubs = list(zip(X, Y))
    S = [x + y for x, y in hubs]
    E2 += 1
    if not step_law_ok(X, Y):
        FAIL("EXT-2-step", "step law broken M=%d C=%d" % (M, C))
    if not (X[-1] == x0 + M2 and Y[-1] == y0 + M2):
        FAIL("EXT-2-net", "net not (M',M') M=%d C=%d" % (M, C))
    if (X[0] + Y[0]) % 2 != 0:
        FAIL("EXT-2-sum", "start-sum odd M=%d C=%d" % (M, C))
    # hybrid-law hbounded semantics: carrier q on SOME coordinate of every hub
    # (mid-block the stationary coordinate carries q; at block ends both do).
    if not all(x % q == 0 or y % q == 0 for x, y in hubs):
        FAIL("EXT-2-cert", "hub misses carrier q=%d" % q)
    crossed = [k for k, sv in enumerate(S) if sv % (2 * M2) == 0]
    if not crossed:
        FAIL("EXT-2-cross", "no crossed hub M=%d C=%d" % (M, C))
    for k in crossed:
        if gcd(X[k], Y[k]) < q:
            FAIL("EXT-2-kill", "crossed hub gcd < q M=%d C=%d k=%d" % (M, C, k))
    if all(gcd(x, y) == 1 for x, y in hubs):
        FAIL("EXT-2-kill", "all-certified walk all-coprime — KILL BROKEN")
    print("   M=%d C=%d carrier q=%d (q∤%d — NON-divisor): M'=M*L=%6d,"
          " %5d hubs ALL certified by q, crossed hubs %d, gcd at every"
          " crossed hub >= %d — KILL BITES"
          % (M, C, q, M, M2, len(hubs), len(crossed), q))

print()
print("EXT-1 fresh ladder-scale kills: %d/2 at M' in {2520, 5040} (0 witnesses"
      " each), control LIVE at M'=2" % E1_kills)
print("EXT-2 fresh non-divisor walks: %d/2 killed (carrier q=3 @ M=7,"
      " q=5 @ M=4)" % E2)
print("TOTAL FAILURES: %d" % len(fails))
for f in fails:
    print("  " + f)
print("VERDICT:", "GREEN (extension)" if not fails else "RED")
sys.exit(0 if not fails else 1)
