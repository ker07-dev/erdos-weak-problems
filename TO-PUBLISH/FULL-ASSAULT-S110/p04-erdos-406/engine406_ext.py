#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ENGINE extension sweep (E-04 consolidated) for p04-erdos-406.

Cheap extensions beyond the three standing batteries:
  E1  stream-limit digit scan DEPTH 110 -> 140 for heads a in {1,4,7}:
      nesting (downward closure), aperiodicity (no period p<=60 with two full
      cycles, preperiod r<=60), non-termination (highest nonzero digit >= 130).
  E2  re-verification of the 56/120 window kill list on K in [1,120] with
      fresh code: window-empty set == receipt (56 entries), and every
      window-empty K owns a trit 2 in 4^K (unconditional death).
  E3  kill-consistency extended range K in [121,240]: every window-empty K
      owns a trit 2; census of empties reported.

Marker: ERDOS406_ENGINE_EXT_GREEN
"""
import sys

FAIL = []


def chk(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" | " + str(detail)) if detail else ""))
    if not ok:
        FAIL.append(name)


def dig3(n):
    ds = []
    while n:
        ds.append(n % 3)
        n //= 3
    return ds


def c_mod(s, m):
    p = 3 ** (s + 1)
    mm = m * p
    return ((pow(4, 3 ** s, mm) - 1) % mm) // p % m


def stream_class(a, s):
    m = 3 ** (s + 1)
    cs = c_mod(s, m)
    inv = pow((2 * cs) % m, -1, m)
    return ((2 * a - 9) % m) * inv % m


def ceil_div(a, b):
    return -((-a) // b)


# ---- E1: stream digit scan to depth 140 ----
DEPTH = 140
for a in (1, 4, 7):
    classes = [stream_class(a, s) for s in range(DEPTH + 1)]
    okn = all(classes[s] % 3 ** (j + 1) == classes[j]
              for s in range(1, DEPTH + 1) for j in (0, s // 2, s - 1))
    digits = [(classes[s] // 3 ** s) % 3 for s in range(1, DEPTH + 1)]
    nz = [i for i, d in enumerate(digits) if d != 0]
    top_nz = max(nz) if nz else -1
    period_found = None
    for p in range(1, 61):
        for r in range(0, 61):
            if r <= DEPTH - 2 * p and \
                    all(digits[i] == digits[i + p] for i in range(r, DEPTH - p)):
                period_found = (r, p)
                break
        if period_found:
            break
    chk("E1a head a=%d: nesting to depth %d" % (a, DEPTH), okn)
    chk("E1b head a=%d: aperiodic (no period p<=60, preperiod r<=60, 2 full cycles)" % a,
        period_found is None, "first20=%s nonzero=%d/%d" %
        ("".join(map(str, digits[:20])), len(nz), DEPTH))
    chk("E1c head a=%d: non-terminating (highest nonzero digit position >= 130)" % a,
        top_nz >= 130, "top_nz=%d" % top_nz)

# ---- E2: 56/120 kill list re-verification (fresh code) ----
RECEIPT = [2, 3, 6, 7, 10, 11, 13, 14, 15, 17, 18, 19, 21, 22, 25, 26, 29, 30,
           33, 34, 37, 38, 40, 41, 44, 45, 48, 49, 52, 53, 56, 57, 60, 61, 64,
           67, 68, 71, 72, 75, 76, 79, 80, 83, 87, 91, 94, 95, 98, 99, 102, 103,
           106, 110, 114, 118]
kill, crack = [], []
for K in range(1, 121):
    lo, hi = ceil_div(34 * K - 9, 27), (53 * K) // 42
    if lo > hi:
        kill.append(K)
        if 2 not in dig3(4 ** K):
            crack.append(K)
chk("E2a kill list == receipt, exactly 56 of 120", kill == RECEIPT and len(kill) == 56,
    "n=%d" % len(kill))
chk("E2b every window-killed K owns a trit 2 (unconditionally dead)", not crack, crack)

# ---- E3: kill consistency extended to K in [121,240] ----
crack3, empties = [], []
for K in range(121, 241):
    lo, hi = ceil_div(34 * K - 9, 27), (53 * K) // 42
    if lo > hi:
        empties.append(K)
        if 2 not in dig3(4 ** K):
            crack3.append(K)
chk("E3 window-empty => trit 2 in 4^K, K in [121,240] (fresh range)",
    not crack3, "empties in range: %d" % len(empties))

print()
if FAIL:
    print("ERDOS406_ENGINE_EXT_RED : %s" % FAIL)
    sys.exit(1)
print("ERDOS406_ENGINE_EXT_GREEN")
