#!/usr/bin/env python3
"""ENGINE1056_EXT — E-02 consolidated engine sweep, cheap extension (ENGINE-RUNNER).

Fresh prime window [20000, 30000): stack census (E1 law, T2 mirror, E2 pairing,
midpoint dichotomy, F-histogram, stack frontier, top-M registers) over a window
NO S110 battery swept (battery_eventclass swept 5 <= p < 20000; battery_stack
swept p < 10000 and the 10000-20000 band) — plus in-window re-verification of
the giant register p = 27901 (banked k=10 rung: A+-=0, B=1, c=c'=0,
mult(1)=3, mult(-1)=2, M=11). Machinery is a faithful copy of battery_stack.py's
walk/classes/sweep core; batteries are EVIDENCE, the doc layer stays the kill.
"""
import time
from math import isqrt

T0 = time.time()
LOG = []
GREEN = [0]
RED = [0]


def log(s=""):
    print(s)
    LOG.append(s)


def check(name, cond, detail=""):
    if cond:
        GREEN[0] += 1
        log(f"[GREEN] {name} {detail}")
    else:
        RED[0] += 1
        log(f"[RED]   {name} {detail}")
    return cond


def sieve(limit):
    bs = bytearray([1]) * limit
    bs[0] = bs[1] = 0
    for i in range(2, isqrt(limit - 1) + 1):
        if bs[i]:
            bs[i * i::i] = bytearray(len(range(i * i, limit, i)))
    return [i for i in range(limit) if bs[i]]


PRIMES30K = sieve(30000)


def walk(p, track_hist=False):
    """Chain j = 1..p-1: interior event positions, full multiplicities, histogram."""
    v = 1
    pos1 = []
    posm = []
    m1 = 0
    mm1 = 0
    cnt = [0] * p if track_hist else None
    for j in range(1, p):
        v = v * j % p
        if track_hist:
            cnt[v] += 1
        if v == 1:
            m1 += 1
            if 2 <= j <= p - 3:
                pos1.append(j)
        elif v == p - 1:
            mm1 += 1
            if 2 <= j <= p - 3:
                posm.append(j)
    return pos1, posm, m1, mm1, cnt


def classes(p, pos1, posm):
    """Register classes from interior event positions (E1's A+/A-/B/c/c')."""
    ev = {j: 1 for j in pos1}
    for j in posm:
        ev[j] = -1
    m = (p - 1) // 2
    c = 1 if (p % 4 == 3 and ev.get(m) == 1) else 0
    cp = 1 if (p % 4 == 3 and ev.get(m) == -1) else 0
    Aplus = Aminus = B = viol = 0
    seen = set()
    pairs = []
    for j in sorted(ev):
        if j in seen or j == m:
            continue
        k = p - 1 - j
        if k not in ev:
            viol += 1          # T2 violation: mirror of an event must be an event
            continue
        seen.update((j, k))
        if j % 2 == 1:
            if ev[k] != ev[j]:
                viol += 1
            elif ev[j] == 1:
                Aplus += 1
                pairs.append(("A+", j, k))
            else:
                Aminus += 1
                pairs.append(("A-", j, k))
        else:
            if ev[k] != -ev[j]:
                viol += 1
            else:
                B += 1
                pairs.append(("B", j, k))
    return c, cp, Aplus, Aminus, B, viol, pairs


LO, HI = 20000, 30000
npr = e1v = t2v = e2v = dv = 0
Fhist = {}
Fbig = []
top = []
Mmax = Mmaxp = Mmaxv = 0
g27 = None
for p in PRIMES30K:
    if not (LO <= p < HI):
        continue
    pos1, posm, m1, mm1, cnt = walk(p, True)
    c, cp, Ap, Am, B, viol, pairs = classes(p, pos1, posm)
    t2v += viol
    if m1 != 2 + c + 2 * Ap + B or mm1 != 1 + cp + 2 * Am + B:
        e1v += 1
    if B != sum(1 for j in pos1 if j % 2 == 0) or \
       B != sum(1 for j in posm if j % 2 == 0):
        e2v += 1
    if c + cp != (1 if p % 4 == 3 else 0):
        dv += 1
    F = Ap + Am + B + c + cp
    Fhist[F] = Fhist.get(F, 0) + 1
    if F >= 3:
        Fbig.append((p, F, len(pos1) + len(posm), Ap, Am, B, c, cp))
    M = max(cnt[1:])
    arg = cnt[1:].index(M) + 1
    if M > Mmax:
        Mmax, Mmaxp, Mmaxv = M, p, arg
    if M >= 4:
        top.append((M, p, arg))
    if p == 27901:
        g27 = (c, cp, Ap, Am, B, viol, m1, mm1, M)
    npr += 1

log("=" * 72)
log("ENGINE EXT — FRESH PRIME WINDOW [20000, 30000): stack census (unswept by any S110 battery)")
log("=" * 72)
log(f"primes swept: {npr} (banked pi(30000) - pi(20000) = 3245 - 2262 = 983)")
check("X7 prime count matches banked pi-values (sieve cross-check)",
      npr == 3245 - 2262, f"npr={npr}")
log(f"E1 violations {e1v}; T2 mirror violations {t2v}; E2 pairing violations {e2v}; dichotomy violations {dv}")
check("X1 E1 law clean in fresh window", e1v == 0, "")
check("X2 T2 mirror clean in fresh window", t2v == 0, "")
check("X3 E2 pairing + midpoint dichotomy clean", e2v == 0 and dv == 0, "")
log(f"     family-event histogram F (fresh window): {dict(sorted(Fhist.items()))}")
log(f"     max M = {Mmax} at p = {Mmaxp} (value {Mmaxv})")
log("     top-M registers (M >= 4):")
for M, p, arg in sorted(top, reverse=True)[:12]:
    log(f"       M={M} at p={p} on value {arg}")
big4 = [t for t in Fbig if t[1] >= 4]
log("     stack frontier (F >= 4):")
for p, F, D, Ap, Am, B, c, cp in sorted(big4, key=lambda t: (-t[1], t[0]))[:10]:
    log(f"       p={p}: F={F} (D_n={D}) A+={Ap} A−={Am} B={B} c={c} c'={cp}")
check("X6 stack frontier F >= 4 present in fresh window (the D-ladder data layer)",
      len(big4) > 0, f"max F in window = {max((t[1] for t in Fbig), default=0)}")

log("")
log("== in-window giant re-verification: p = 27901 (banked k=10 rung) ==")
c, cp, Ap, Am, B, viol, m1, mm1, M = g27
log(f"       27901: A+={Ap} A−={Am} B={B} c={c} c'={cp} mult(1)={m1} mult(−1)={mm1} M={M} T2viol={viol}")
check("X4 giant 27901 register reproduced (banked A±=0, B=1, c=c'=0, mult(1)=3, mult(−1)=2)",
      (Ap, Am, B, c, cp, m1, mm1, viol) == (0, 0, 1, 0, 0, 3, 2, 0), "")
check("X5 giant 27901 M = 11 (banked k=10 witness)", M == 11, f"M={M}")

log("")
wall = time.time() - T0
if RED[0] == 0:
    log(f"ENGINE1056_EXT_FRESHWINDOW_ALL_GREEN — {GREEN[0]} checks, wall {wall:.1f} s")
else:
    log(f"ENGINE1056_EXT_RED — {RED[0]} red / {GREEN[0]} green, wall {wall:.1f} s")

with open("receipts_engine_freshwindow.txt", "w") as fh:
    fh.write("\n".join(LOG) + "\n")
