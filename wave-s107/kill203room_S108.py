#!/usr/bin/env python3
"""S108 driver: the T16 exact-room escalation to the 65520-class (Erdos #203).

Imports the S107 engine (scripts/kill203room_base.py — byte-identical to the
committed wave-s107/kill203room_S107_3.py except: none; the S107 engine's
closure-display line has a runtime name bug it never hit because closure was
empty at 27720/55440; this driver PRE-COMPUTES the fine closure and injects the
module-global `map` the display line resolves against, so the S108 runs survive
non-empty closure without touching the committed engine bytes).

Cores (T16 exact-room criterion, universal over targets on the workspace
palette — every run prints exact M_min over all fine target tuples by
inclusion-exclusion and the exact rational TC):
  65520:  C1 = [5,7,11,13,17]      C2 = [5,7,11,13,17,19]
  110880: C1 = [5,7,11,23,13]      C2 = [5,7,11,23,13,17]
  138600: C1 = [5,7,11,23,13]      C2 = [5,7,11,23,13,19]
A tier is DEAD iff ANY core's M_min > TC(M_min) (exact rational comparison).
"""
import sys, time, json, os
from math import gcd
from fractions import Fraction

sys.path.insert(0, "/home/z/my-project/scripts")
import kill203room_base as K

T0 = time.time()
def el(): return time.time() - T0

RUNS = [
    (65520, [5, 7, 11, 13, 17], "S108 65520 C1"),
    (65520, [5, 7, 11, 13, 17, 19], "S108 65520 C2 (larger core)"),
    (110880, [5, 7, 11, 23, 13], "S108 110880 C1"),
    (110880, [5, 7, 11, 23, 13, 17], "S108 110880 C2 (larger core)"),
    (138600, [5, 7, 11, 23, 13], "S108 138600 C1"),
    (138600, [5, 7, 11, 23, 13, 19], "S108 138600 C2 (larger core)"),
]

MAX_TUPLES = 6_000_000

print("S108 T16 escalation driver — the 65520-class")
print(f"[start {el():.1f}s]")

for (N, core, tag) in RUNS:
    print("\n" + "#" * 78)
    print(f"### TIER {N}  core {core}  [{tag}]")
    print("#" * 78)
    palN = K.banked_tier(N)
    bmap = {p[0]: p for p in palN}
    bud = sum(Fraction(1, p[1]) for p in palN)
    print(f"palette {len(palN)} primes; B = {bud} = {float(bud):.6f} (B-1 = {float(bud-1):.6f})")
    missing = [q for q in core if q not in bmap]
    if missing:
        print(f"core primes {missing} NOT in palette — SKIPPED")
        continue
    base = [bmap[q] for q in core]
    Rrep = K.room_bfs(base)
    Rpts = list(Rrep.keys())
    print(f"room |im(psi_C0)| = {len(Rpts)}")
    pdata, Bb = K.prime_room_data(base, palN, Rrep, Rpts)
    fine = [q for q in bmap if pdata[q][0] == 1]
    hmap = {q: bmap[q][1] for q in bmap}
    clo = sorted(set(fine) - set(core))
    prod = 1
    for q in fine:
        prod *= hmap[q]
    print(f"fine (kappa=1) count = {len(fine)}; closure beyond base = {clo}")
    print(f"fine tuples = prod(h_fine) = {prod}")
    if prod > MAX_TUPLES:
        print(f"SKIPPED: enumeration cost {prod} tuples > guard {MAX_TUPLES}")
        continue
    # inject the module-global `map` the S107 display line resolves against
    K.map = hmap
    res = K.analyze_tier(N, core, tag, do_full_milp=False)
    print(f"[tier {N} core {core} done in {el():.1f}s]")

print(f"\nALL RUNS COMPLETE {el():.1f}s")
