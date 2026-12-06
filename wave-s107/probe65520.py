#!/usr/bin/env python3
"""S108 probe: the 65520-class palette, budget, and core candidates for the
T16 exact-room escalation (Erdos #203, lane-203-cover).

Loads the certified workspace palette (pal_dlog_full.json, banked rows with
h | N), prints the budget B = sum 1/h over the palette, and ranks candidate
core primes by h (small h = small room product = feasible exact IE). For each
candidate core it computes the room size and the fine-closure size so the
escalation run picks cores whose enumeration cost is bounded.
"""
import json, os, sys, time
from math import gcd
from fractions import Fraction

T0 = time.time()
BASE = "/home/z/my-project/TO-PUBLISH/LAX/lane-203-cover"
sys.path.insert(0, "/home/z/my-project/erdos-weak-problems/wave-s107")

pal = json.load(open(os.path.join(BASE, "pal_dlog_full.json")))
palD = {int(r[0]): (int(r[1]), int(r[2]), int(r[3])) for r in pal}

def banked_tier(N):
    out = [(int(r[0]), int(r[1]), int(r[2]), int(r[3])) for r in pal
           if int(r[1]) != 0 and N % int(r[1]) == 0 and int(r[0]) >= 5]
    out.sort()
    return out

def room_size(primes):
    """|im(psi)| by BFS over the product of Z/h_i (same construction as T16)."""
    hs = [p[1] for p in primes]; us = [p[2] for p in primes]; vs = [p[3] for p in primes]
    n = len(primes)
    start = tuple([0]*n)
    seen = {start}
    frontier = [start]
    while frontier:
        nxt = []
        for x in frontier:
            for dk, dl in ((1, 0), (0, 1)):
                y = tuple((x[i] + (us[i] if dk else vs[i])) % hs[i] for i in range(n))
                if y not in seen:
                    seen.add(y); nxt.append(y)
        frontier = nxt
    return len(seen)

for N in (65520, 110880, 138600):
    palN = banked_tier(N)
    bud = sum(Fraction(1, p[1]) for p in palN)
    print(f"\n=== tier {N}: {len(palN)} palette primes, B = {bud} = {float(bud):.6f}, "
          f"B-1 = {float(bud-1):.6f} ===")
    # candidate core primes: smallest h first (feasibility ranking)
    ranked = sorted(palN, key=lambda p: (p[1], p[0]))
    print("smallest-h palette primes (q, h):",
          [(p[0], p[1]) for p in ranked[:16]])
    # core growth probe: greedy by smallest h, track room size and closure cost
    core = []
    prod = 1
    for (q, h, U, V) in ranked:
        if prod * h > 10**7:
            break
        core.append((q, h, U, V))
        prod *= h
        r = room_size(core)
        print(f"  +q={q:<6} h={h:<5} core={len(core)} prod(h)={prod:<10} room={r}")
        if len(core) >= 8:
            break
    print(f"[probe tier {N} done in {time.time()-T0:.1f}s]")
print(f"\nTOTAL {time.time()-T0:.1f}s")
