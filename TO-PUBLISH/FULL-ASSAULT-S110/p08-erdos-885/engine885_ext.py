#!/usr/bin/env python3
"""engine885_ext.py — E-08 consolidated engine sweep, CHEAP EXTENSION.

EXT1  ONE MORE s1 SLICE: exhaustive second-row slice s1 = 50000 at C <= 1e9
      (every anchor s0 < 50000, full R(C) row sets, pair/triple/quad
      intersections) — pushes the beyond-band frontier from 40000 to 50000.
EXT2  GAP-LATTICE SPOT-CHECK: on the re-derived depth-6 census (C <= 60000),
      every column pair with common rows >= 4 satisfies the Delta-law as an
      oracle (common rows == same-parity factor pairs of Delta = C2 - C1
      passing the square side-filter), sits past the collision horizon
      Delta > 2*sqrt(C1), and respects the pseudo-depth cap
      |common| <= #same-parity factor pairs of Delta = floor(tau(core)/2)-class.

Verdict line: ENGINE885EXT_ALL_GREEN.
Engines imported from battery885depth (receipts only; proofs live in Lean).
"""
import sys, os, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from battery885depth import (slice_sweep, rows_of_C, depth_tau,
                             is_square, divisors_of)

T0 = time.time()
def log(m): print("[%7.2fs] %s" % (time.time() - T0, m), flush=True)

def main():
    log("EXT1: one more s1 slice — s1 = 50000, C <= 1e9, every anchor s0 < 50000")
    st = slice_sweep(50000, 10 ** 9, 300.0)
    log("  s1=50000 s0 covered [0,50000) partial=%s | anchors>=4col=%d distinct-cols=%d rich=%d | "
        "K62pairs(d>=6)=%d maxP=%d | maxT=%d triples>=6=%d | maxQ=%d K64HITS=%d"
        % (st["partial"], st["anchors4"], st["distinct"], st["rich"],
           st["pairs6"], st["maxp"], st["maxt"], st["trip6"], st["maxq"], st["quad6"]))
    assert not st["partial"], "slice must complete within guard"
    assert st["quad6"] == 0 and st["trip6"] == 0, "K_{6,4} / 6-row triple found!"
    log("  EXT1 GREEN: beyond-band frontier 40000 -> 50000; NO K_{6,4}, NO 6-row triple")

    log("EXT2: gap-lattice spot-check — Delta-law oracle on the re-derived depth-6 census")
    deep = [(C, rows_of_C(C)) for C in range(1, 60001) if depth_tau(C) >= 6]
    sets = {C: set(R) for C, R in deep}
    rowmap = {}
    for C, R in deep:
        for s in R:
            rowmap.setdefault(s, []).append(C)
    cand = set()
    for s, cs in rowmap.items():
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                cand.add((cs[i], cs[j]))
    ge4 = [(a, b) for (a, b) in cand if len(sets[a] & sets[b]) >= 4]
    mism = vac = floorv = capv = 0
    for (a, b) in ge4:
        Delta = b - a
        brute = sets[a] & sets[b]
        law = set()
        if Delta % 4 == 2:
            vac += 1
        else:
            if Delta & 1:
                pairs = [(p, Delta // p) for p in divisors_of(Delta) if p < Delta // p]
            else:
                t4 = Delta >> 2
                pairs = [(2 * u, 2 * (t4 // u)) for u in divisors_of(t4) if u < t4 // u]
            elig = len(pairs)
            for (u, v) in pairs:
                m = (v - u) >> 1
                if m * m > a:
                    t = m * m - a
                    if is_square(t):
                        law.add(math.isqrt(t))
            if len(brute) > elig:
                capv += 1
        if law != brute:
            mism += 1
        if Delta * Delta <= 4 * a:
            floorv += 1
    log("  pairs>=4: %d | Delta-law set mismatches: %d | vacuous Delta: %d | "
        "horizon violations (Delta <= 2*sqrt(C1)): %d | pseudo-depth cap violations: %d"
        % (len(ge4), mism, vac, floorv, capv))
    assert len(ge4) == 245, "banked pair census (>=4 common: 245) not reproduced"
    assert mism == 0 and vac == 0 and floorv == 0 and capv == 0
    log("  EXT2 GREEN: the gap lattice IS the column lattice; every colliding pair past 2*sqrt(C1);"
        " the pseudo-depth cap holds — the gap IS a column")
    log("ENGINE885EXT ALL_GREEN: 2/2 extensions green, %.1fs" % (time.time() - T0))
    return 0

if __name__ == "__main__":
    sys.exit(main())
