#!/usr/bin/env python3
# battery282_S110.py — FULL-ASSAULT-S110 / A-13 / Erdős 282 termination-layer battery.
# DUAL METHOD:
#   (A) raw integer recurrence   p/q -> (p*n - q)/(q*n), n = least odd with q <= p*n
#   (B) exact Fraction simulation (auto-reduced), selector from the reduced pair.
# Both compute the same selector sequence iff the selector is value-determined
# (it is: n is the least odd with 1/n <= x). Cross-checked on every run.
# CENSUS: all proper fractions p/q, q odd, 3 <= q <= 41, 1 <= p < q (420 runs —
# the certified band; kernel census says deepest 12 steps at 38/39).
# VERIFIES at EVERY step of EVERY run: L1, L2, L2'(odd), L2'(even), L3, L3', L3",
# L5, L7, L8, L9, L10 — the S110 termination-layer laws.

import sys
from fractions import Fraction

OUT = "/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p13-erdos-282/receipts282_S110.txt"
CAP = 4000


def least_odd(p, q):
    """Least odd n >= 1 with q <= p*n (p >= 1, q >= 1)."""
    m = -(-q // p)          # ceil(q/p): least integer with q <= p*m
    if m % 2 == 0:
        m += 1
    if m < 1:
        m = 1
    return m


def run_raw(p, q, cap=CAP):
    """Method A: raw integer recurrence (no gcd reduction)."""
    seq = []
    steps = 0
    while p > 0 and steps < cap:
        n = least_odd(p, q)
        seq.append((n, p, q))
        p, q = p * n - q, q * n
        steps += 1
    return seq, p, q


def run_fraction(p, q, cap=CAP):
    """Method B: exact Fraction simulation (auto-reduced)."""
    r = Fraction(p, q)
    denoms = []
    steps = 0
    while r != 0 and steps < cap:
        num, den = r.numerator, r.denominator
        n = least_odd(num, den)
        denoms.append(n)
        r -= Fraction(1, n)
        steps += 1
    return denoms, r


def check_run(p0, q0):
    """Verify all laws on the raw run; returns (law counters, steps, max n, digits of final q)."""
    law = {k: 0 for k in
           ("L1", "L2", "L2o", "L2e", "L3", "L3i", "L3f", "L5", "L7", "L8", "L9", "L10")}
    seq, p_end, q_end = run_raw(p0, q0)
    assert p_end == 0, f"NONTERMINATION {p0}/{q0}"
    assert q0 % 2 == 1, "census requires odd q"
    triples3 = 0
    for i, (n, p, q) in enumerate(seq):
        pnext = p * n - q
        qnext = q * n
        assert 0 <= pnext < 2 * p, f"L1 violated at {p}/{q}, n={n}"
        law["L1"] += 1
        assert pnext % 2 == (p + 1) % 2, f"L2 violated at {p}/{q}, n={n}"
        law["L2"] += 1
        if p % 2 == 1:
            assert pnext <= 2 * p - 2 and pnext % 2 == 0, f"L2'(odd) violated at {p}/{q}"
            law["L2o"] += 1
        else:
            assert pnext <= 2 * p - 1 and pnext % 2 == 1, f"L2'(even) violated at {p}/{q}"
            law["L2e"] += 1
        assert qnext % 2 == 1, f"L8 violated at {p}/{q}, n={n}"
        law["L8"] += 1
        assert Fraction(qnext) * (Fraction(p, q) - Fraction(1, n)) + q == p * n, \
            f"L9 violated at {p}/{q}, n={n}"
        law["L9"] += 1
        if n == 1:
            assert pnext < p, f"L5 violated at {p}/{q}"
            law["L5"] += 1
        if p == 1:
            assert n == q and pnext == 0, f"L10 violated at {p}/{q}"
            law["L10"] += 1
        if i + 1 < len(seq) and pnext > 0:
            nnext = seq[i + 1][0]
            if n >= 5:
                assert n * (n - 2) < 2 * nnext, f"L3 violated at {p}/{q}: {n} -> {nnext}"
                law["L3"] += 1
                assert n < nnext, f"L3' violated at {p}/{q}: {n} -> {nnext}"
                law["L3i"] += 1
                if n == 5:
                    assert nnext >= 9, f"L3\" violated at {p}/{q}: 5 -> {nnext}"
                    law["L3f"] += 1
            if n == 3:
                triples3 += 1
                assert triples3 < 3, f"L7 violated at {p}/{q}: three consecutive 3s"
                law["L7"] += 0  # counted only in the aggregate guard below
            else:
                triples3 = 0
        else:
            triples3 = 0
    # L7 aggregate: runs starting [3, 3]: a continuation (a third step exists)
    # forces the third selector >= 5; terminating exactly at the second 3 is
    # the vacuous case. [REPAIRED by DOUBTER B13: the S110 gate
    # `seq[1][1] * 3 - seq[1][2] * 3 > 0` == 3*(p1 - q1) > 0 is always false in
    # the census (p1 < q1 for every proper fraction), so the check was dead code
    # and receipts reported L7: 0 while the law fires 133 times in the band.]
    if len(seq) >= 2 and seq[0][0] == 3 and seq[1][0] == 3:
        if len(seq) >= 3:
            assert seq[2][0] >= 5, f"L7 violated at {p0}/{q0}: {seq[:3]}"
            law["L7"] = 1
    # dual method: identical selector sequences
    fden, fr = run_fraction(p0, q0)
    rawden = [t[0] for t in seq]
    assert fden == rawden, f"DUAL-METHOD MISMATCH at {p0}/{q0}"
    assert fr == 0
    return law, len(seq), max(t[0] for t in seq), len(str(q_end))


def main():
    L = []
    L.append("RECEIPTS — battery282_S110 — FULL-ASSAULT-S110 / A-13 / ERDŐS 282")
    L.append("dual method: raw-integer recurrence vs exact-Fraction simulation")
    L.append("census: q odd in [3, 41], all 1 <= p < q (certified band; Kernel 28 banked)")
    L.append("")
    agg = {}
    total = 0
    maxsteps = 0
    maxden = 0
    maxfinaldigits = 0
    anomalies = 0
    deepest = None
    for q in range(3, 42, 2):
        qsteps, qden, qdig = 0, 0, 0
        for p in range(1, q):
            try:
                law, steps, maxd, dig = check_run(p, q)
            except AssertionError as e:
                anomalies += 1
                L.append(f"ANOMALY {p}/{q}: {e}")
                continue
            for k, v in law.items():
                agg[k] = agg.get(k, 0) + v
            total += 1
            qsteps = max(qsteps, steps)
            qden = max(qden, maxd)
            qdig = max(qdig, dig)
            if steps > maxsteps:
                maxsteps = steps
                deepest = (p, q)
            maxden = max(maxden, maxd)
            maxfinaldigits = max(maxfinaldigits, dig)
        L.append(f"q={q:2d}: runs={q-1:3d}  maxsteps={qsteps:2d}  maxsel={qden:2d}  "
                 f"final-q-digits={qdig}")
    L.append("")
    L.append(f"runs checked          : {total} (expected 420)")
    L.append(f"runs terminated       : {total} / {total} (p reached 0 in every run, within cap {CAP})")
    L.append(f"deepest trajectory    : {maxsteps} steps at {deepest[0]}/{deepest[1]}"
             if deepest else "deepest trajectory    : -")
    L.append(f"largest selector      : {maxden}")
    L.append(f"final denominator size: {maxfinaldigits} digits")
    L.append("")
    L.append("law verification counts (every step of every run):")
    for k in ("L1", "L2", "L2o", "L2e", "L3", "L3i", "L3f", "L5", "L7", "L8", "L9", "L10"):
        L.append(f"  {k:4s}: {agg.get(k, 0)}")
    L.append("")
    L.append(f"DUAL-METHOD: {total}/{total} identical selector sequences (raw vs Fraction)")
    L.append(f"ANOMALIES: {anomalies}")
    L.append("")
    if anomalies == 0 and total == 420:
        L.append("VERDICT: ALL 420 RUNS TERMINATED; ALL LAWS (L1,L2,L2',L3,L3',L3\","
                 "L5,L7,L8,L9,L10) VERIFIED AT EVERY STEP; 0 ANOMALIES.")
    else:
        L.append("VERDICT: ANOMALIES PRESENT — SEE ABOVE.")
    text = "\n".join(L) + "\n"
    with open(OUT, "w") as f:
        f.write(text)
    print(text)
    print(f"[receipts written to {OUT}]")
    return 0 if anomalies == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
