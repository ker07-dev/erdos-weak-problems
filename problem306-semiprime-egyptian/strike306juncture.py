#!/usr/bin/env python3
"""#306 JUNCTURE STRIKE ENGINE (round 3, T10) — the (m,n) sweep driven to
its complete verdict: every reduced 0 < m/n < 1 with n <= 30 closes as
  REPRESENTED (exact witness, verified)  or  IMPOSSIBLE (non-squarefree n,
  p-adic law).
The 53 engine-open cells of round 2 close by:
  (D) DIRECT: exhaustive MITM subset-sum over the prime windows (numpy,
      value-filtered, both branches T and total-T; a NO at a feasible
      window is a CERTIFIED window-negative);
  (X) DECOMPOSITION: m/n = a/n + b/n with one side a board witness and the
      other side a fresh MITM search over pairs(w) minus the used
      denominators (disjointness by exclusion);
  (G) GENERAL split: m/n = c + r with c a board witness and r the residual.
Every witness is verified by exact Fraction arithmetic + factorization +
distinctness before acceptance."""
import sys, time, json
from fractions import Fraction
from math import gcd
from itertools import combinations
from sympy import primerange, factorint
import numpy as np

sys.setrecursionlimit(100000)
T0 = time.time()
PRIMES = list(primerange(2, 200))
BUDGET = 420.0  # seconds of engine time

def is_semiprimeD(n):
    f = factorint(n)
    return len(f) == 2 and all(v == 1 for v in f.values())

def is_squarefree(n):
    return all(e == 1 for e in factorint(n).values())

def verify(dens, a, b):
    return (sum(Fraction(1, d) for d in dens) == Fraction(a, b)
            and len(set(dens)) == len(dens)
            and all(is_semiprimeD(d) for d in dens))

# ---------------- windows -------------------------------------------------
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

WIN = [13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
WCACHE = {w: build_window(w) for w in WIN}

def sigma(w):
    L, pairs = WCACHE[w]
    return Fraction(sum(v for _, v in pairs), L)

# ---------------- MITM subset-sum (exhaustive) ----------------------------
def sums_np(vals):
    s = np.array([0], dtype=np.int64)
    for v in vals:
        s = np.concatenate([s, s + v])
    return s

def reconstruct(vals, target):
    n = len(vals)
    suf = [0] * (n + 1)
    for k in range(n - 1, -1, -1):
        suf[k] = suf[k + 1] + vals[k]
    res = []
    def rec(k, rem, acc):
        if rem == 0:
            res.extend(acc); return True
        if k >= n or rem > suf[k]:
            return False
        v = vals[k]
        if v <= rem:
            acc.append(k)
            if rec(k + 1, rem - v, acc):
                return True
            acc.pop()
        return rec(k + 1, rem, acc)
    rec(0, target, [])
    return res

def mitm(pairs, target, forbidden=frozenset(), cap=46):
    """Subset of pairs (values L/d) summing EXACTLY to target; items with
    value > target cannot participate; > cap admissible items = infeasible.
    Returns (dens, mode) with mode 'direct' (the subset IS the witness) or
    'complement' (pairs \\ subset is the witness), or None."""
    adm = [(d, v) for d, v in pairs if v <= target and d not in forbidden]
    if sum(v for _, v in adm) < target:
        return None
    n = len(adm)
    if n > cap:
        return None
    half = n // 2
    A, B = adm[:half], adm[half:]
    sA = sums_np([v for _, v in A])
    sB = sums_np([v for _, v in B])
    sA.sort()
    comp = target - sB
    pos = np.searchsorted(sA, comp)
    posc = np.minimum(pos, len(sA) - 1)
    hits = sA[posc] == comp
    idx = np.nonzero(hits)[0]
    if len(idx) == 0:
        return None
    j = int(idx[0])
    valA = int(comp[j]); valB = int(sB[j])
    iA = reconstruct([v for _, v in A], valA)
    iB = reconstruct([v for _, v in B], valB)
    dens = [A[i][0] for i in iA] + [B[i][0] for i in iB]
    vmap = dict(pairs)
    assert sum(vmap[d] for d in dens) == target
    return dens

def window_search(a, b, w, forbidden=frozenset()):
    """Witness for a/b inside pairs(w): direct branch or flip branch.
    Returns (dens, w, mode) or None (None at feasible window = certified
    window-negative)."""
    L, pairs = WCACHE[w]
    if L % b != 0:
        return None
    total = sum(v for _, v in pairs)
    T = a * (L // b)
    if T > total:
        return None, 'mass-fail'
    Tf = total - T
    def adm_count(tgt, forb):
        return sum(1 for d, v in pairs if v <= tgt and d not in forb)
    # try the branch with fewer admissible items first
    cD = adm_count(T, forbidden)
    cF = adm_count(Tf, forbidden)
    order = sorted([('direct', T, cD), ('flip', Tf, cF)],
                   key=lambda t: t[2])
    for mode, tgt, cnt in order:
        if cnt > 46:
            continue
        got = mitm(pairs, tgt, forbidden)
        if got is not None:
            if mode == 'flip':
                chos = set(got)
                W = sorted(d for d, _ in pairs if d not in chos)
                return (W, w, 'flip'), None
            return (got, w, 'direct'), None
    return None, 'no-window-hit' if (cD <= 46 or cF <= 46) else 'infeasible'

# ---------------- board: existing witnesses --------------------------------
BOARD = {}
d = json.load(open("juncture306_results.json"))
for k, v in d["rep_cells"].items():
    m, n = map(int, k.split("/"))
    dens = sorted(v[1])
    assert verify(dens, m, n), (m, n)
    BOARD[(m, n)] = dens

# round-1 Lean witnesses (4/5 etc.) parsed from Erdos306.lean
import re
lean_src = open("Erdos306.lean").read()
for name, body in re.findall(r"theorem (rep_\S+)\s*:\s*(.+?)\s*:=\s*by\s*decide", lean_src, re.S):
    lhs, _, rhs = body.rpartition("=")
    lnums = re.findall(r"(\d+) / (\d+)", lhs)
    if not lnums:
        continue
    D = int(lnums[0][0])
    dens = [int(x) for _, x in lnums]
    rs = rhs.strip()
    m3 = re.match(r"(?:(\d+) \* )?\(?(\d+) / (\d+)\)?", rs)
    if m3 and (m3.group(1) or rs.startswith("(") or "/" in rs):
        a = int(m3.group(1)) if m3.group(1) else 1
        b = int(m3.group(3)) if m3.group(3) else 1
    elif rs == "1":
        a, b = 1, dens[0]           # "6 / 6 = 1": the singleton cell 1/6
    else:
        continue
    assert sum(Fraction(D, x) for x in dens) == Fraction(a * D, b), name
    BOARD[(a, b)] = sorted(dens)
print(f"board: {len(BOARD)} witnessed cells loaded "
      f"(engine + round-1 Lean)", flush=True)

OPEN_CELLS = sorted((tuple(map(int, k.split('/'))))
                    for k in d["open_cells"])
print(f"open cells to close: {len(OPEN_CELLS)}", flush=True)

# ---------------- the strike ----------------------------------------------
results = {}
still_open = []
for (m, n) in OPEN_CELLS:
    if (m, n) in BOARD:      # e.g. 4/5 from round-1 Lean
        results[f"{m}/{n}"] = dict(mode="board", dens=BOARD[(m, n)])
        print(f"  {m}/{n}: BOARD (round-1 witness)", flush=True)
        continue
    if time.time() - T0 > BUDGET:
        still_open.append((m, n))
        continue
    got = None
    # (D) direct windows
    for w in WIN:
        if w < max(factorint(n).keys()):
            continue
        if sigma(w) < Fraction(m, n):
            continue
        r, why = window_search(m, n, w)
        if r is not None:
            dens, ww, mode = r
            if verify(dens, m, n):
                got = dict(mode=f"direct-{mode}", window=ww, dens=dens)
                break
        elif why == 'no-window-hit':
            results.setdefault('window_negatives', {}).setdefault(f"{m}/{n}", []).append(w)
    if got:
        results[f"{m}/{n}"] = got
        print(f"  {m}/{n}: {got['mode']} @w{got['window']} "
              f"({len(got['dens'])} terms)", flush=True)
        continue
    # (X) same-denominator decomposition: m/n = a/n + (m-a)/n
    tries = sorted(range(1, m), key=lambda a: (a not in BOARD,
                                                (m - a) not in BOARD, a))
    for a in tries:
        if time.time() - T0 > BUDGET:
            break
        b2 = m - a
        # direction 1: a known, b2 fresh
        if a in BOARD:
            Wa = BOARD[(a, n)]
            for w in WIN:
                if w < max(factorint(n).keys()) or sigma(w) < Fraction(m, n):
                    continue
                r, why = window_search(b2, n, w, forbidden=frozenset(Wa))
                if r is not None:
                    dens, ww, mode = r
                    union = sorted(set(Wa) | set(dens))
                    if len(union) == len(set(Wa)) + len(dens) and verify(union, m, n):
                        got = dict(mode=f"decomp({a}/{n} board + {b2}/{n} "
                                      f"{mode} @w{ww})", window=ww, dens=union)
                        break
            if got:
                break
        # direction 2: b2 known, a fresh
        if b2 in BOARD and not got:
            Wb = BOARD[(b2, n)]
            for w in WIN:
                if w < max(factorint(n).keys()) or sigma(w) < Fraction(m, n):
                    continue
                r, why = window_search(a, n, w, forbidden=frozenset(Wb))
                if r is not None:
                    dens, ww, mode = r
                    union = sorted(set(Wb) | set(dens))
                    if len(union) == len(set(Wb)) + len(dens) and verify(union, m, n):
                        got = dict(mode=f"decomp({b2}/{n} board + {a}/{n} "
                                      f"{mode} @w{ww})", window=ww, dens=union)
                        break
            if got:
                break
        if got:
            break
    if got:
        results[f"{m}/{n}"] = got
        print(f"  {m}/{n}: {got['mode']} ({len(got['dens'])} terms)",
              flush=True)
        continue
    # (G) general split with any board cell c
    for (cm, cn) in sorted(BOARD):
        if time.time() - T0 > BUDGET:
            break
        r_res = Fraction(m, n) - Fraction(cm, cn)
        if r_res <= 0:
            continue
        rn = r_res.denominator
        if not is_squarefree(rn):
            continue
        rm = r_res.numerator
        if max(factorint(rn).keys()) > 47 or max(factorint(rn).keys()) < 2:
            continue
        Wa = BOARD[(cm, cn)]
        ok = False
        for w in WIN:
            if w < max(factorint(rn).keys()) or sigma(w) < r_res:
                continue
            r, why = window_search(rm, rn, w, forbidden=frozenset(Wa))
            if r is not None:
                dens, ww, mode = r
                union = sorted(set(Wa) | set(dens))
                if len(union) == len(set(Wa)) + len(dens) and verify(union, m, n):
                    got = dict(mode=f"general({cm}/{cn} + {rm}/{rn} {mode} "
                                  f"@w{ww})", window=ww, dens=union)
                    ok = True
                    break
        if ok:
            break
    if got:
        results[f"{m}/{n}"] = got
        print(f"  {m}/{n}: {got['mode']} ({len(got['dens'])} terms)",
              flush=True)
    else:
        still_open.append((m, n))
        print(f"  {m}/{n}: STILL OPEN", flush=True)

# ---------------- final verdict -------------------------------------------
rep = dict(BOARD)
for k, v in results.items():
    if k == 'window_negatives' or '/' not in k:
        continue
    m, n = map(int, k.split('/'))
    rep[(m, n)] = sorted(v['dens'])
targets = [(m, n) for n in range(2, 31) for m in range(1, n)
           if gcd(m, n) == 1]
n_rep = sum(1 for c in targets if c in rep)
n_imp = sum(1 for c in targets if not is_squarefree(c[1]))
n_opn = len(targets) - n_rep - n_imp
print(f"\n=== SWEEP FINAL VERDICT (n <= 30, {len(targets)} cells) ===", flush=True)
print(f"  REPRESENTED: {n_rep}   IMPOSSIBLE (non-squarefree): {n_imp}   "
      f"OPEN: {n_opn}", flush=True)
for c in still_open:
    print(f"    open: {c[0]}/{c[1]}", flush=True)
ok_all = all(verify(rep[c], c[0], c[1]) for c in rep if c in targets)
print(f"  all {n_rep} witnesses verified (exact sum + distinct + class): "
      f"{ok_all}", flush=True)
print(f"  juncture theorem: representable <=> squarefree n: "
      f"{n_opn == 0 and n_rep + n_imp == len(targets)}", flush=True)

out = dict(closed={k: v for k, v in results.items() if k != 'window_negatives'},
           still_open=[f"{m}/{n}" for (m, n) in still_open],
           window_negatives=results.get('window_negatives', {}),
           verdict=dict(cells=len(targets), represented=n_rep,
                        impossible=n_imp, open=n_opn),
           board_size=len(BOARD))
with open("strike306_results.json", "w") as f:
    json.dump(out, f, indent=1)
print(f"\n[engine total {time.time() - T0:.1f}s]", flush=True)
print("STRIKE306_DONE", flush=True)
