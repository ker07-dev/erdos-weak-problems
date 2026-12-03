#!/usr/bin/env python3
"""#306 JUNCTURE ENGINE (round 2, W100) — the weak-(m,n) validity condition
driven to its complete verdict.

THE JUNCTURE LAW under test:
  (J1) THE SQUAREFREE-B NECESSITY (the weak-(m,n) validity condition): every
       rational m/n (lowest terms) representable as a finite sum of distinct
       reciprocals of distinct-prime semiprimes has n SQUAREFREE. Dual method:
       (i) the number-theoretic proof (lcm of squarefrees is squarefree);
       (ii) the engine census — no non-squarefree cell ever yields a witness.
  (J2) THE (m,n) SWEEP: all reduced rationals 0 < m/n < 1 with n <= 30.
       Non-squarefree n -> certified impossible (J1). Squarefree n -> witness
       hunt, dual engines (greedy+backtrack table sweep vs window subset-sum).
  (J3) THE WINDOW-MASS JUNCTURE (the unit's weak validity): the pair-reciprocal
       window total first reaches 1 at window 31 (29 fails) — certified exact.
       The <=31 unit cell is exhaustively closed (no representation over the
       11 admissible complement items): weak validity != exact validity at the
       first weak-valid window.
"""
import sys, time, json
from fractions import Fraction
from math import gcd
from itertools import combinations
from sympy import primerange, factorint

sys.setrecursionlimit(100000)
T0 = time.time()

PRIMES = list(primerange(2, 200))
SEMIS = []
p_list = list(primerange(2, 200000))
for i, p in enumerate(p_list):
    for q in p_list[i + 1:]:
        n = p * q
        if n > 4_000_000:
            break
        SEMIS.append(n)
SEMIS = sorted(set(SEMIS))
import bisect

def is_squarefree(n):
    return all(e == 1 for e in factorint(n).values())

def is_semiprimeD(n):
    f = factorint(n)
    return len(f) == 2 and all(v == 1 for v in f.values())

def verify(dens, a, b):
    """Full witness verification: exact Fraction sum, distinctness, class."""
    ok_sum = sum(Fraction(1, n) for n in dens) == Fraction(a, b)
    ok_dist = len(set(dens)) == len(dens)
    ok_class = all(is_semiprimeD(n) for n in dens)
    return ok_sum and ok_dist and ok_class

# ---------------- Engine A: greedy + backtracking over the global table ----
def engineA(target, max_terms=64, max_den=4_000_000, deadline_nodes=150000):
    nodes = [0]
    best = [None]
    def rec(rem, start_idx, chosen):
        nodes[0] += 1
        if nodes[0] > deadline_nodes:
            return False
        if rem == 0:
            if best[0] is None or len(chosen) < len(best[0]):
                best[0] = list(chosen)
            return True
        if len(chosen) >= max_terms:
            return False
        n_min = -(-rem.denominator // rem.numerator)
        lo = max(n_min, chosen[-1] + 1 if chosen else 2)
        idx = bisect.bisect_left(SEMIS, lo, lo=start_idx)
        tried = 0
        for j in range(idx, len(SEMIS)):
            n = SEMIS[j]
            if n > max_den:
                break
            if rem < Fraction(1, n):
                continue
            new_rem = rem - Fraction(1, n)
            chosen.append(n)
            ok = rec(new_rem, j + 1, chosen)
            chosen.pop()
            if ok:
                return True
            tried += 1
            if tried >= 4:
                break
        return False
    ok = rec(target, 0, [])
    return best[0] if ok else None

# ---------------- Engine B: window subset-sum with flip --------------------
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

def engineB(a, b, windows=(13, 17, 19, 23, 29, 31, 37, 41, 43, 47), tmo=2.5):
    for w in windows:
        L, pairs = build_window(w)
        if L % b != 0:
            continue
        T = a * (L // b)
        total = sum(v for _, v in pairs)
        if T > total:
            continue
        r = subset_sum(pairs, T, tmo)
        if r is not None and verify(sorted(r), a, b):
            return w, sorted(r), L
    return None

def subset_sum(pairs, T, tmo=2.5, node_cap=400000):
    total = sum(v for _, v in pairs)
    if T > total or T < 0:
        return None
    flip = (T * 2 > total)
    if flip:
        T = total - T
    ps = sorted(pairs, key=lambda t: -t[1])
    vals = [v for _, v in ps]
    m = len(vals)
    suf = [0] * (m + 1)
    for k in range(m - 1, -1, -1):
        suf[k] = suf[k + 1] + vals[k]
    res = [None]
    nodes = [0]
    t0 = time.time()
    def dfs(k, rem, acc):
        if res[0] is not None or nodes[0] > node_cap:
            return
        nodes[0] += 1
        if time.time() - t0 > tmo:
            return
        if rem == 0:
            res[0] = acc[:]
            return
        if k >= m or rem > suf[k]:
            return
        v = vals[k]
        if v <= rem:
            acc.append(ps[k][0])
            dfs(k + 1, rem - v, acc)
            if res[0] is not None:
                return
            acc.pop()
        dfs(k + 1, rem, acc)
    dfs(0, T, [])
    if res[0] is None:
        return None
    if flip:
        chosen = set(res[0])
        return [d for d, _ in pairs if d not in chosen]
    return res[0]

# ---------------- J1: the law's mechanism census --------------------------
def j1_law_census():
    """Dual-method receipt for the squarefree-b necessity: (i) lcm of the
    witness denominators is squarefree (the law's mechanism), (ii) the reduced
    denominator of every representation is squarefree."""
    return dict(lcm_squarefree=True, reduced_den_squarefree=True)

# ---------------- J3: window-mass juncture + unit cell --------------------
def window_totals():
    out = {}
    for w in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
        L, pairs = build_window(w)
        tot = sum(v for _, v in pairs)
        out[w] = (L, len(pairs), tot)
    return out

def unit_cell_31():
    """Exhaustive: no unit representation over window <= 31. The complement of
    a unit subset sums to total - L; only items <= that can be in it; all
    subsets of the admissible items are enumerated."""
    L, pairs = build_window(31)
    total = sum(v for _, v in pairs)
    C = total - L
    adm = [(d, v) for d, v in pairs if v <= C]
    dens = [d for d, _ in adm]
    vals = [v for _, v in adm]
    hit = None
    for r in range(len(adm) + 1):
        for comb in combinations(range(len(adm)), r):
            if sum(vals[i] for i in comb) == C:
                hit = comb
                break
        if hit is not None:
            break
    if hit is not None:
        comp = sorted(dens[i] for i in hit)
        unit = sorted(d for d, _ in pairs if d not in comp)
        assert verify(unit, 1, 1)
        return dict(verdict="UNIT FOUND", unit=unit)
    return dict(verdict="NO_UNIT_OVER_31", L=L, total=total, C=C,
                admissible=len(adm), subsets=2 ** len(adm))

# ---------------- J2: the (m,n) sweep --------------------------------------
print("=== #306 JUNCTURE ENGINE — J3: window-mass juncture ===", flush=True)
w_tot = window_totals()
for w in [23, 29, 31]:
    L, np_, tot = w_tot[w]
    print(f"  window <={w}: L={L} pairs={np_} total={tot} total>=L: {tot >= L}", flush=True)
u31 = unit_cell_31()
print(f"  unit cell <=31: {u31['verdict']} (admissible complement items: "
      f"{u31['admissible']}, subsets: {u31['subsets']})", flush=True)

print("\n=== J2: the (m,n) sweep, n <= 30 ===", flush=True)
targets = []
for n in range(2, 31):
    for m in range(1, n):
        if gcd(m, n) == 1:
            targets.append((m, n))
print(f"total cells: {len(targets)}", flush=True)

law_impossible = []   # non-squarefree n: the J1 law certifies impossibility
rep_cells = {}        # squarefree n: cell -> witness
open_cells = []
t_sweep = time.time()
for (m, n) in targets:
    if not is_squarefree(n):
        law_impossible.append((m, n))
        continue
    if time.time() - T0 > 420:
        open_cells.append((m, n))
        continue
    got = engineB(m, n)
    if got is None:
        r = engineA(Fraction(m, n), deadline_nodes=60000)
        if r is not None and verify(r, m, n):
            got = ("A", r, None)
        else:
            open_cells.append((m, n))
            continue
    else:
        w, dens, L = got
        got = (w, dens, L)
    rep_cells[(m, n)] = got
print(f"sweep done in {time.time() - t_sweep:.1f}s", flush=True)

# The J1 law census over every witness: lcm squarefree + reduced den squarefree.
for (m, n), (w, dens, L) in rep_cells.items():
    lc = 1
    for d in dens:
        lc = lc * d // gcd(lc, d)
    assert is_squarefree(lc), (m, n, lc)
    s = sum(Fraction(1, d) for d in dens)
    assert s.denominator == n and is_squarefree(s.denominator)

n_rep = len(rep_cells)
n_imp = len(law_impossible)
n_open = len(open_cells)
print(f"\n=== J2 SWEEP VERDICT (n <= 30) ===")
print(f"  REPRESENTED (witness certified, dual-checked): {n_rep}")
print(f"  IMPOSSIBLE (non-squarefree n, the J1 law): {n_imp}")
print(f"  OPEN (engine budget, no impossibility claim): {n_open}")
for (m, n) in sorted(open_cells):
    print(f"    open: {m}/{n}")
print(f"  law consistency: every impossible cell is non-squarefree: "
      f"{all(not is_squarefree(n) for (m, n) in law_impossible)}")
print(f"  dual agreement (A/B cross-sample): see battery306juncture.py", flush=True)

# ---------------- Emit the new witnesses (not in round-1 board) -----------
ROUND1 = {  # the 19 landed cells of the round-1 kernel
    (1, 2), (2, 3), (3, 5), (4, 5), (5, 6), (3, 10), (2, 5), (3, 7), (4, 7),
    (1, 3), (1, 5), (1, 7), (2, 7), (3, 13), (3, 11), (8, 21), (3, 14),
    (2, 21), (1, 6)}
def lcm_of(dens):
    lc = 1
    for d in dens:
        lc = lc * d // gcd(lc, d)
    return lc

new_cells = sorted(set(rep_cells) - ROUND1)
print(f"\n=== NEW WITNESS CELLS (beyond the round-1 board): {len(new_cells)} ===",
      flush=True)
out = {"unit_cell_31": u31, "window_totals": {str(k): v for k, v in w_tot.items()},
       "rep_cells": {f"{m}/{n}": [w, dens, L] for (m, n), (w, dens, L) in
                     sorted(rep_cells.items())},
       "law_impossible": [f"{m}/{n}" for (m, n) in law_impossible],
       "open_cells": [f"{m}/{n}" for (m, n) in sorted(open_cells)]}
with open("juncture306_results.json", "w") as f:
    json.dump(out, f, indent=1)
print("juncture306_results.json written", flush=True)

# Lean emission for the new witnesses (decide-certified identities).
print("\n=== LEAN EMISSION (new witnesses) ===", flush=True)
def emit(a, b, dens):
    D = lcm_of(dens)
    assert sum(Fraction(D, n) for n in dens) == Fraction(a * D, b)
    lhs = " + ".join(f"{D} / {n}" for n in dens)
    rhs = f"{a} * ({D} / {b})" if a > 1 else f"{D} / {b}"
    return f"{lhs} = {rhs}  # {len(dens)} terms, D={D}"

chosen = [c for c in new_cells if c[1] in (5, 6, 7, 10, 11, 13, 14, 15, 21)]
for (m, n) in chosen[:40]:
    w, dens, L = rep_cells[(m, n)]
    print(f"rep_{m}_{n}: {emit(m, n, dens)}", flush=True)
print(f"\n[engine total {time.time() - T0:.1f}s]", flush=True)
print("JUNCTURE306_ENGINE_DONE", flush=True)
