#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ext348masks.py — E-12 ENGINE SWEEP EXTENSION (FULL ASSAULT S110).

Fresh deletion-mask survival test at a LARGER J than every prior battery
(doubter348_brute.py stopped at J=5 exhaustive / J=5 per-cardinality;
battery348parent.py stopped at J<=22 with random c<=12 masks).

  EXT-A  EXHAUSTIVE per-cardinality masks at J=6 (L=27): every deletion
         mask of cardinality c = 0..4 (20,854 masks) of wG(6) — the survivor
         must keep every n in [c, 6] BOTH as a surviving TERM and as a
         subset sum (bitset DP), and sum(survivor)+1 must be unreachable
         (tail law).
  EXT-B  LARGE-J random masks: J in {25, 30} (L in {350, 495}) with
         deletion counts c up to 22 — bitset subset-sum coverage + term
         survival + tail law; at J=25 an independent forward set DP
         (Method B) cross-checks the bitset (dual-method agreement).
  EXT-C  Exact recount of doubter348_brute.py check count (pure loop-
         structure mirror, no recompute of the heavy math).

Fixed seeds; JSON verdict -> receipts348ext.txt; exit 0 iff PASS.
"""
import itertools
import json
import math
import random
import sys
import time

random.seed(348110)


def wG(J):
    out = []
    for k in range(1, J + 1):
        out.extend([k] * (k + 1))
    return out


def bitset_sums(xs):
    """Method A: bitset subset-sum DP (integer bitmask, bit n = sum n)."""
    R = 1
    for x in xs:
        R |= R << x
    return R


def set_dp_sums(xs):
    """Method B: independent forward subset-sum set DP."""
    cur = {0}
    for x in xs:
        cur = cur | {s + x for s in cur}
    return cur


def main():
    t0 = time.time()
    fails = []
    counts = {}

    # -------------------------------------------------- EXT-A: J=6 exhaustive
    J = 6
    L = J * (J + 3) // 2  # 27
    assert len(wG(J)) == L
    W = wG(J)
    masks = 0
    a_checks = 0
    for c in range(0, 5):
        for pos in itertools.combinations(range(L), c):
            drop = set(pos)
            surv = [W[i] for i in range(L) if i not in drop]
            masks += 1
            R = bitset_sums(surv)
            for n in range(c, J + 1):
                a_checks += 2
                if n >= 1 and n not in surv:
                    fails.append(("A-term", c, pos, n))
                if not ((R >> n) & 1):
                    fails.append(("A-sum", c, pos, n))
            a_checks += 1
            if (R >> (sum(surv) + 1)) & 1:
                fails.append(("A-tail", c, pos))
    counts["EXT_A_masks_J6_c0_4"] = masks
    counts["EXT_A_checks"] = a_checks

    # --------------------------------------------- EXT-B: large-J random masks
    b_checks = 0
    b_masks = 0
    for J in (25, 30):
        L = J * (J + 3) // 2
        W = wG(J)
        for _ in range(40):
            c = random.randint(0, min(J, 22))
            pos = random.sample(range(L), c) if c else []
            drop = set(pos)
            surv = [W[i] for i in range(L) if i not in drop]
            b_masks += 1
            R = bitset_sums(surv)
            if J == 25:  # first J=25 mask: dual-method cross-check
                B = set_dp_sums(surv)
                for n in range(0, sum(surv) + 1):
                    b_checks += 1
                    if (((R >> n) & 1) != (n in B)):
                        fails.append(("B-dual", J, c, n))
                break_after_dual = None
            for n in range(c, J + 1):
                b_checks += 2
                if n >= 1 and n not in surv:
                    fails.append(("B-term", J, c, n))
                if not ((R >> n) & 1):
                    fails.append(("B-sum", J, c, n))
            b_checks += 1
            if (R >> (sum(surv) + 1)) & 1:
                fails.append(("B-tail", J, c))
    counts["EXT_B_masks_J25_J30"] = b_masks
    counts["EXT_B_checks"] = b_checks

    # --------------------------------------- EXT-C: doubter check count recount
    d_checks = 0
    lists = [list(v) for nlen in range(5)
             for v in itertools.product([1, 2, 3], repeat=nlen)]
    rng = random.Random(99)
    for _ in range(400):
        lists.append([rng.randint(1, 9) for _ in range(rng.randint(0, 8))])
    for l in lists:  # check1: 1 max + 3 coverage per prefix
        d_checks += 4 * (len(l) + 1)
    for Jx in range(1, 6):  # check2: k=1..J per mask
        d_checks += (2 ** (Jx * (Jx + 3) // 2)) * Jx
    for Jx in range(1, 4):  # check3: coverage + 1 max per mask
        Lx = Jx * (Jx + 3) // 2
        for dmask in range(1 << Lx):
            c = Lx - bin(dmask).count("1")
            d_checks += (Jx + 1 - c) + 1
    Lx = 14  # check3b: J=4, all masks: coverage + 4 term checks
    for dmask in range(1 << Lx):
        c = Lx - bin(dmask).count("1")
        d_checks += (5 - c) + 4
    for c in range(0, 6):  # check3c: J=5 per-cardinality c<=5
        d_checks += math.comb(20, c) * ((6 - c) + 5)
    d_checks += 6 * 2  # check4
    d_checks += 1      # check5
    counts["EXT_C_doubter348_brute_checks_recount"] = d_checks

    receipt = {
        "verdict": "PASS" if not fails else "FAIL",
        "extension": "deletion-mask survival at J=6 exhaustive (c<=4) "
                     "+ J in {25,30} random c<=22, dual-method",
        "counts": counts,
        "failures": fails[:8],
        "fail_count": len(fails),
        "elapsed_s": round(time.time() - t0, 2),
        "python": sys.version.split()[0],
    }
    out = json.dumps(receipt, indent=1)
    print(out)
    with open("receipts348ext.txt", "w") as f:
        f.write(out + "\n")
    return 0 if receipt["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
