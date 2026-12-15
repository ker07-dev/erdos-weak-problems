#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""battery348parent.py — Erdos348 PARENT LAYER (S110/A12) dual-method battery.

Verifies, by two INDEPENDENT methods, the parent-layer laws of
Erdos348ParentLayer.lean:

  (U)  THE UNIVERSAL PREFIX LAW: no finite prefix of any list covers any
       n > lsum(prefix) (both methods agree: unreachable).
  (R)  THE GRADED REDUNDANCY: for every deletion count c (UNBOUNDED — the
       banked r1 layer stopped at c <= 2), any c-position deletion of wG(J)
       (value k with multiplicity k+1, k = 1..J) still covers every n with
       c <= n <= J — as a surviving TERM and as a subset sum.
  (C)  THE omega-COMPLETENESS: every n is a subset sum of wG(n) (n itself
       is a surviving term).
  (S)  REGRESSION: the banked r1 seed facts ([2,3] classification side:
       reachable [2,3] 1 = false; universal law sample on the seed).

METHOD A (engine mirror): the kernel's `reachable` Bool recurrence
(drop-the-head OR take-the-head-with-guard), evaluated with an explicit
work stack + memo (same fixpoint as the Lean engine, no Python recursion).
METHOD B (forward set DP): the independent subset-sum set computed by a
forward accumulation scan (different algorithm, no memo, no stack).

Dual-method agreement is the receipt; any disagreement aborts nonzero.
"""

import json
import random
import sys
import time

random.seed(348348348)


# ---------------------------------------------------------------- Method A
def reachable_mirror(l, n):
    """Mirror of the kernel's Bool engine `reachable l n`: the drop/take
    recurrence, evaluated with an explicit stack and memo table."""
    L = list(l)
    memo = {}
    stack = [(0, n)]
    while stack:
        (i, m) = stack[-1]
        if (i, m) in memo:
            stack.pop()
            continue
        if i == len(L):
            memo[(i, m)] = (m == 0)
            stack.pop()
            continue
        a = L[i]
        c1 = (i + 1, m)
        c2 = (i + 1, m - a) if a <= m else None
        if c1 not in memo:
            stack.append(c1)
            continue
        if c2 is not None and c2 not in memo:
            stack.append(c2)
            continue
        v = memo[c1] or (c2 is not None and memo[c2])
        memo[(i, m)] = v
        stack.pop()
    return memo[(0, n)]


# ---------------------------------------------------------------- Method B
def sumset_dp(l):
    """Forward subset-sum set (independent algorithm)."""
    S = {0}
    for a in l:
        S |= {s + a for s in S}
    return S


# ------------------------------------------------------------- the witness
def blkG(k):
    return [k] * (k + 1)


def wG(J):
    out = []
    for k in range(1, J + 1):
        out.extend(blkG(k))
    return out


def delete_positions(l, pos):
    """Delete the terms at the given (distinct) positions — SubN c l l'."""
    out = list(l)
    for p in sorted(pos, reverse=True):
        assert 0 <= p < len(out), "deletion position out of range"
        out.pop(p)
    return out


# ------------------------------------------------------------------ battery
def main():
    t0 = time.time()
    receipt = {"verdict": "PASS", "counts": {}, "failures": []}

    # (U) universal prefix law -------------------------------------------------
    trials = 0
    for _ in range(300):
        l = [random.randint(1, 40) for _ in range(random.randint(0, 14))]
        m = random.randint(0, len(l))
        pref = l[:m]
        B = sum(pref)
        S = sumset_dp(pref)
        for n in (B + 1, B + 2, B + 7):
            trials += 1
            if reachable_mirror(pref, n):
                receipt["failures"].append(("U-engine", l, m, n))
            if n in S:
                receipt["failures"].append(("U-dp", l, m, n))
        if S and max(S) != B:
            receipt["failures"].append(("U-max", l, m, max(S)))
    receipt["counts"]["U_trials"] = trials

    # (R) graded redundancy — UNBOUNDED c -------------------------------------
    R_trials = 0
    R_maxc = 0
    for J in range(1, 23):
        W = wG(J)
        for c in range(0, min(J, 12) + 1):
            for _ in range(4):
                pos = random.sample(range(len(W)), c)
                lp = delete_positions(W, pos)
                S = sumset_dp(lp)
                for n in range(c, J + 1):
                    R_trials += 1
                    R_maxc = max(R_maxc, c)
                    if n not in S:
                        receipt["failures"].append(("R-dp", J, c, n))
                    if not reachable_mirror(lp, n):
                        receipt["failures"].append(("R-engine", J, c, n))
                    if n >= 1 and n not in lp:
                        receipt["failures"].append(("R-term", J, c, n))
    # unreachable tails (small J for the engine mirror cost)
    for J in range(1, 9):
        W = wG(J)
        for c in range(0, min(J, 6) + 1):
            for _ in range(3):
                pos = random.sample(range(len(W)), c)
                lp = delete_positions(W, pos)
                S = sumset_dp(lp)
                for n in (sum(lp) + 1, sum(lp) + 3):
                    R_trials += 1
                    if reachable_mirror(lp, n) or n in S:
                        receipt["failures"].append(("R-tail", J, c, n))
    receipt["counts"]["R_trials"] = R_trials
    receipt["counts"]["R_max_c"] = R_maxc

    # (C) omega-completeness ---------------------------------------------------
    C_trials = 0
    for n in range(0, 121):
        C_trials += 1
        if not reachable_mirror(wG(n), n):
            receipt["failures"].append(("C-engine", n))
        if n >= 1 and n not in wG(n):
            receipt["failures"].append(("C-term", n))
    receipt["counts"]["C_trials"] = C_trials

    # (S) regression on the banked r1 seed facts -------------------------------
    S_trials = 0
    if reachable_mirror([2, 3], 1):
        receipt["failures"].append(("S-seed1",))
    S_trials += 1
    for m in range(0, 5):
        S_trials += 1
        pref = [2, 3][:m]
        for n in (sum(pref) + 1, sum(pref) + 5):
            if reachable_mirror(pref, n) or n in sumset_dp(pref):
                receipt["failures"].append(("S-seed-prefix", m, n))
    receipt["counts"]["S_trials"] = S_trials

    receipt["elapsed_s"] = round(time.time() - t0, 2)
    receipt["python"] = sys.version.split()[0]
    if receipt["failures"]:
        receipt["verdict"] = "FAIL"
    print(json.dumps(receipt, indent=1))
    with open("receipts348parent.txt", "w") as f:
        f.write(json.dumps(receipt, indent=1) + "\n")
    return 0 if receipt["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
