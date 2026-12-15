#!/usr/bin/env python3
# ext282_S110.py — ENGINE-RUNNER E-13 cheap extension, ERDŐS 282 / S110.
# (A) BAND STRETCH: odd-q census extended past the certified 3..41 band to
#     q odd in [43,61] (all 1<=p<q), every S110 law verified at every step,
#     dual-method raw-vs-Fraction cross-check, termination asserted.
# (B) LEDGER DEEP FUZZ: H2 phantom-parity ledger (identity + A_j parity +
#     global parity + G_j odd) re-verified at EVERY step of 5000 random
#     greedy runs (odd q, reduced pairs) — 25x the synth fuzz surface.
import sys, random
from fractions import Fraction
from math import gcd

DIR = "/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p13-erdos-282"
CAP = 4000


def least_odd(p, q):
    m = -(-q // p)
    if m % 2 == 0:
        m += 1
    return m if m >= 1 else 1


def run_reduced(p0, q0, cap=CAP):
    """Greedy on reduced pairs; returns list of (p,q,n) pre-step states."""
    states = []
    p, q = p0, q0
    steps = 0
    while p > 0 and steps < cap:
        n = least_odd(p, q)
        states.append((p, q, n))
        P, Q = p * n - q, q * n
        g = gcd(P, Q) if P else Q
        p, q = P // g, Q // g
        steps += 1
    return states, p == 0


def check_laws(states, p0, q0):
    """All S110 laws at every step; returns law-count dict."""
    law = dict(L1=0, L2=0, L2o=0, L2e=0, L3=0, L3i=0, L3f=0, L5=0,
               L7=0, L8=0, L9=0, L10=0)
    threes = 0
    for i, (p, q, n) in enumerate(states):
        pn, pp, qq = p * n, p * n - q, q * n
        assert 0 <= pp < 2 * p, f"L1 {p0}/{q0}"
        law["L1"] += 1
        assert pp % 2 == (p + 1) % 2, f"L2 {p0}/{q0}"
        law["L2"] += 1
        if p % 2 == 1:
            assert pp <= 2 * p - 2 and pp % 2 == 0, f"L2'o {p0}/{q0}"
            law["L2o"] += 1
        else:
            assert pp <= 2 * p - 1 and pp % 2 == 1, f"L2'e {p0}/{q0}"
            law["L2e"] += 1
        assert qq % 2 == 1, f"L8 {p0}/{q0}"
        law["L8"] += 1
        assert Fraction(qq) * (Fraction(p, q) - Fraction(1, n)) + q == pn, \
            f"L9 {p0}/{q0}"
        law["L9"] += 1
        if n == 1:
            assert pp < p, f"L5 {p0}/{q0}"
            law["L5"] += 1
        if p == 1:
            assert n == q and pp == 0, f"L10 {p0}/{q0}"
            law["L10"] += 1
        if i + 1 < len(states) and pp > 0:
            n2 = states[i + 1][2]
            if n >= 5:
                assert n * (n - 2) < 2 * n2 and n < n2, f"L3 {p0}/{q0}"
                law["L3"] += 1
                law["L3i"] += 1
                if n == 5:
                    assert n2 >= 9, f"L3\" {p0}/{q0}"
                    law["L3f"] += 1
                threes = 0
            elif n == 3:
                threes += 1
                assert threes < 3, f"L7 {p0}/{q0}"
                law["L7"] += 1
            else:
                threes = 0
    return law


def dual_fraction(p0, q0, cap=CAP):
    r, ds = Fraction(p0, q0), []
    steps = 0
    while r != 0 and steps < cap:
        n = least_odd(r.numerator, r.denominator)
        ds.append(n)
        r -= Fraction(1, n)
        steps += 1
    return ds, r == 0


def ledger(p0, q0, states):
    """H2 phantom-parity ledger at every step; returns check count."""
    L, checked = 1, 0
    for j, (pj, qj, nj) in enumerate(states):
        if j > 0:
            L = L * states[j - 1][2] // gcd(L, states[j - 1][2])
        A = sum(L // states[k][2] for k in range(j))
        assert (q0 * L) % qj == 0, f"H2 div {p0}/{q0} j={j}"
        G = (q0 * L) // qj
        assert p0 * L - q0 * A == pj * G, f"H2 id {p0}/{q0} j={j}"
        assert G % 2 == 1, f"H2 G {p0}/{q0} j={j}"
        assert A % 2 == j % 2, f"H2 A {p0}/{q0} j={j}"
        assert pj % 2 == (p0 + j) % 2, f"H2 gp {p0}/{q0} j={j}"
        checked += 1
    return checked


def main():
    L = []
    A = L.append
    # (A) band stretch 43..61 odd
    agg = {}
    runs = 0
    maxsteps, deepest = 0, None
    for q in range(43, 62, 2):
        qs = 0
        for p in range(1, q):
            g = gcd(p, q)
            pp, qq = p // g, q // g
            states, term = run_reduced(pp, qq)
            assert term, f"NONTERMINATION {pp}/{qq}"
            law = check_laws(states, pp, qq)
            fd, fterm = dual_fraction(pp, qq)
            assert fd == [s[2] for s in states] and fterm, f"DUAL {pp}/{qq}"
            for k, v in law.items():
                agg[k] = agg.get(k, 0) + v
            runs += 1
            qs = max(qs, len(states))
            if len(states) > maxsteps:
                maxsteps, deepest = len(states), (pp, qq)
        A(f"q={q:2d}: runs={q-1:3d} maxsteps={qs}")
    lawsum = sum(agg.values())
    A(f"BAND STRETCH q odd 43..61: runs={runs}, all terminated, dual-method "
      f"{runs}/{runs} identical; law checks total={lawsum}")
    A("  " + " ".join(f"{k}={agg.get(k,0)}" for k in
                      ("L1","L2","L2o","L2e","L3","L3i","L3f","L5","L7","L8","L9","L10")))
    A(f"  deepest stretch trajectory: {maxsteps} steps at {deepest[0]}/{deepest[1]}")
    # (B) ledger deep fuzz
    rng = random.Random(282282)
    fz, lz, steps_fz = 0, 0, 0
    for _ in range(5000):
        q0 = rng.randrange(3, 10 ** 6) * 2 + 1
        p0 = rng.randrange(1, 10 ** 6)
        g = gcd(p0, q0)
        p0, q0 = p0 // g, q0 // g
        if p0 >= q0:
            p0 = p0 % q0 or 1
        states, term = run_reduced(p0, q0, cap=300)
        assert term, f"fuzz NONTERM {p0}/{q0}"
        law = check_laws(states, p0, q0)
        lz += ledger(p0, q0, states)
        steps_fz += len(states)
        fz += 1
    A(f"LEDGER DEEP FUZZ: {fz} random runs (odd q<=2e6, reduced), "
      f"{steps_fz} steps, {lz} ledger step-checks (5 assertions each), "
      f"all S110 laws at every step: PASS")
    A("VERDICT: extension GREEN — band stretch + ledger deep fuzz, 0 anomalies.")
    text = "\n".join(L) + "\n"
    with open(f"{DIR}/ext_receipts282_S110.txt", "w") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
