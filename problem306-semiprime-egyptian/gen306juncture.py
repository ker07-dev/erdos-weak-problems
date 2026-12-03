#!/usr/bin/env python3
"""Generator for Erdos306Juncture.lean §5/§6 blocks (mechanical, verified).
Every emitted identity is asserted with exact Fraction arithmetic before print.
"""
from fractions import Fraction
from math import gcd
from sympy import primerange, factorint

PRIMES = list(primerange(2, 200))

def build_window(w):
    P = [p for p in PRIMES if p <= w]
    L = 1
    for p in P:
        L *= p
    pairs = []
    for i in range(len(P)):
        for j in range(i + 1, len(P)):
            d = P[i] * P[j]
            pairs.append((d, L // d))
    return L, pairs

def is_semiprimeD(n):
    f = factorint(n)
    return len(f) == 2 and all(v == 1 for v in f.values())

def lcm_of(dens):
    lc = 1
    for d in dens:
        lc = lc * d // gcd(lc, d)
    return lc

# ---------------- §5: the window-mass juncture certs ----------------------
print("=== §5 MASS CERTS ===")
for w in (23, 29, 31):
    L, pairs = build_window(w)
    tot = sum(v for _, v in pairs)
    frac = Fraction(tot, L)
    assert sum(Fraction(1, d) for d, _ in pairs) == frac
    lhs = " + ".join(f"{L} / {d}" for d, _ in pairs)
    print(f"theorem mass_{w} : {lhs} = {tot} := by decide")
    print(f"theorem mass_{w}_bound : {tot} {'<'} {L} := by decide"
          if tot < L else
          f"theorem mass_{w}_bound : {L} {'<'} {tot} := by decide")
    print(f"# window {w}: L={L} pairs={len(pairs)} total={tot} total/L={frac}")
    print()

# ---------------- §6: the new witness reps --------------------------------
# (cell -> denominators), from juncture306_results.json (engine B/A output)
import json
d = json.load(open("juncture306_results.json"))
reps = {}
for k, v in d["rep_cells"].items():
    m, n = map(int, k.split("/"))
    reps[(m, n)] = v[1]

sel = [
    (1, 10), (1, 14), (1, 15), (1, 21),          # atomics
    (1, 11), (2, 13), (4, 15), (5, 21), (4, 13), (1, 13),
    (2, 11), (4, 21), (5, 13), (5, 14), (5, 11), (4, 11),
    (11, 21), (6, 13), (10, 21), (7, 15), (8, 15), (8, 13),
    (7, 13), (7, 11), (9, 14), (5, 7), (8, 11), (7, 10), (9, 13),
    (11, 15), (9, 11), (11, 13), (11, 14), (16, 21),
]
print("=== §6 WITNESS REPS ===")
all_dens = set()
for (m, n) in sel:
    dens = sorted(reps[(m, n)])
    assert all(is_semiprimeD(x) for x in dens)
    assert sum(Fraction(1, x) for x in dens) == Fraction(m, n)
    assert len(set(dens)) == len(dens)
    D = lcm_of(dens)
    assert sum(Fraction(D, x) for x in dens) == Fraction(m * D, n)
    all_dens.update(dens)
    lhs = " + ".join(f"{D} / {x}" for x in dens)
    rhs = f"{m} * ({D} / {n})" if m > 1 else f"{D} / {n}"
    print(f"theorem jrep_{m}_{n} : {lhs} = {rhs} := by decide")
    chain = " ∧ ".join(f"{dens[i]} < {dens[i+1]}" for i in range(len(dens) - 1))
    print(f"theorem jrep_{m}_{n}_distinct : {chain} := by decide")
print()
print("# denominators used:", sorted(all_dens))
ROUND1_DENS = {6, 10, 14, 15, 21, 22, 26, 33, 34, 35, 38, 39, 46, 51, 55, 57,
               65, 69, 77, 85, 91, 95, 115, 119, 133, 143, 187, 209, 221, 247,
               299, 323, 391}
new = sorted(all_dens - ROUND1_DENS)
print("# NEW denominators (need certs):", new)
for x in new:
    f = factorint(x)
    ps = list(f.keys())
    print(f"#   {x} = {ps[0]} * {ps[1]}")

# the corollary cell instances for the kernel (impossibility, one per n)
print("\n=== §4 CELL COROLLARY SEEDS ===")
cells = [(1, 4), (3, 4), (3, 8), (2, 9), (5, 12), (1, 16), (1, 18),
         (1, 20), (5, 24), (7, 25), (1, 27), (3, 28)]
for (m, n) in cells:
    assert gcd(m, n) == 1
    print(f"# cell {m}/{n}: p-adic law: "
          f"{'2' if n % 4 == 0 else '3' if n % 9 == 0 else '5' if n % 25 == 0 else '?'}")
print("GEN306JUNCTURE_DONE")
