#!/usr/bin/env python3
"""R13-J #306 F2-SUFFICIENCY BATTERY — dual-method law verification.
Lane: lane-306-F2. F2 cell = a/b reduced, 0 < a/b < 1, b squarefree
(campaign interpretation, Erdos306.lean header, verbatim):
  denominators n_i = p*q with p < q DISTINCT primes, distinct denominators,
  finite sums, target rationals a/b with b squarefree.

DUAL METHOD DESIGN (per mission spec):
  M1 — representation search (Engine G: greedy+backtracking over a semiprime
        table; Engine W: pair-window remainder DFS) — finds witnesses.
  M2 — the theorem's structural prediction (Theorem B certificate
        (r-1)(s-1)=p+1; integer cross-multiplication; integer lcm
        arithmetic; trial-division structural audit) — predicts/verifies.
Parts:
  0. re-verify the banked round-1 witnesses (46, embedded from
     EVIDENCE_306.txt) by both methods.
  1. THEOREM B sweep, primes p < 2000 — instances + residual prime map.
  2. THEOREM C k=3 window law (amicable triples) board.
  3. frontier witness extension beyond the banked 181 (b <= 30):
     new 3-term witnesses for every B-hit prime p > 30, plus engine-cracked
     hard targets (residual 1/p, a/31, a/42, a/105, a/210 boards).
Honesty law: engine-capped targets are reported as capped, never as misses.
"""
import time, bisect, itertools
from fractions import Fraction
from math import gcd
import sympy

T0 = time.time()
def elapsed(): return time.time() - T0

def td_primes(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0: return False
        d += 2
    return True

def td_factors(n):
    f, d = [], 2
    while d * d <= n:
        while n % d == 0:
            f.append(d); n //= d
        d += 1
    if n > 1: f.append(n)
    return f

def P(s=""):
    print(s, flush=True)

P("=" * 78)
P("R13-J BATTERY306F2 — Erdos #306 F2 SUFFICIENCY FRONT — dual-method battery")
P("F2 cell: a/b reduced, 0<a/b<1, b squarefree | conjecture: F2 => representable")
P("=" * 78)

# ---------------- PART 0: banked round-1 witnesses (46), dual-verified -------
BANK = """1/26 = 1/26
1/22 = 1/22
1/21 = 1/21
1/19 = 1/33 + 1/57 + 1/209
1/15 = 1/15
1/14 = 1/14
1/11 = 1/21 + 1/33 + 1/77
2/21 = 1/15 + 1/35
1/10 = 1/10
2/19 = 1/14 + 1/38 + 1/133
3/26 = 1/10 + 1/65
3/22 = 1/21 + 1/22 + 1/33 + 1/77
1/7 = 1/15 + 1/21 + 1/35
2/13 = 1/10 + 1/26 + 1/65
1/6 = 1/6
3/17 = 1/14 + 1/21 + 1/34 + 1/51 + 1/119
5/26 = 1/6 + 1/39
1/5 = 1/10 + 1/14 + 1/35
6/29 = 1/10 + 1/14 + 1/35 + 1/145
4/19 = 1/10 + 1/14 + 1/35 + 1/95
3/14 = 1/6 + 1/21
5/22 = 1/6 + 1/21 + 1/77
3/13 = 1/6 + 1/26 + 1/39
7/30 = 1/6 + 1/15
4/17 = 1/6 + 1/26 + 1/39 + 1/221
5/21 = 1/6 + 1/14
5/19 = 1/6 + 1/14 + 1/57 + 1/133
4/15 = 1/6 + 1/10
3/11 = 1/6 + 1/21 + 1/22 + 1/77
8/29 = 1/6 + 1/21 + 1/22 + 1/77 + 1/319
2/7 = 1/6 + 1/14 + 1/21
5/17 = 1/6 + 1/14 + 1/21 + 1/119
1/3 = 1/6 + 1/10 + 1/15
10/29 = 1/6 + 1/10 + 1/15 + 1/87
9/26 = 1/6 + 1/14 + 1/26 + 1/35 + 1/39 + 1/65
8/23 = 1/6 + 1/10 + 1/15 + 1/69
6/17 = 1/6 + 1/10 + 1/15 + 1/51
4/11 = 1/6 + 1/10 + 1/15 + 1/33
11/30 = 1/6 + 1/10 + 1/14 + 1/35
7/19 = 1/6 + 1/10 + 1/15 + 1/33 + 1/209
8/21 = 1/6 + 1/10 + 1/15 + 1/21
5/13 = 1/6 + 1/15 + 1/21 + 1/26 + 1/35 + 1/39 + 1/91
9/22 = 1/6 + 1/10 + 1/15 + 1/22 + 1/33
13/30 = 1/6 + 1/10 + 1/14 + 1/15 + 1/35
10/23 = 1/6 + 1/10 + 1/15 + 1/22 + 1/33 + 1/46 + 1/253
5/11 = 1/6 + 1/10 + 1/15 + 1/22 + 1/26 + 1/33 + 1/143"""

def verify_full(a, b, dens):
    """M1 Fraction-sum; M2 integer lcm-arithmetic; M3 structural audit."""
    t = Fraction(a, b)
    m1 = sum(Fraction(1, n) for n in dens) == t
    L = 1
    for n in dens: L = L * n // gcd(L, n)
    m2 = all(L % n == 0 for n in dens) and (sum(L // n for n in dens)) * b == a * L
    m3 = (len(set(dens)) == len(dens)
          and all(len(td_factors(n)) == 2 and len(set(td_factors(n))) == 2 for n in dens))
    return m1 and m2 and m3

P("")
P("=== PART 0: banked round-1 witnesses (46 embedded from EVIDENCE_306.txt) ===")
bank_ok = 0
for line in BANK.strip().splitlines():
    lhs, rhs = line.split(" = ")
    a, b = map(int, lhs.split("/"))
    dens = [int(term.strip().split("/")[1]) for term in rhs.split("+")]
    assert verify_full(a, b, dens), line
    bank_ok += 1
P(f"banked witnesses re-verified dual-method (Fraction-sum + integer-lcm + audit): {bank_ok}/46  PASS")

# ---------------- PART 1: THEOREM B sweep --------------------------------------
P("")
P("=== PART 1: THEOREM B (Amicable Prime-Pair Split Law) sweep, primes p<2000 ===")
P("Law: primes p,r,s (pairwise distinct, r<s): 1/p = 1/(pr)+1/(ps)+1/(rs)  <=>  (r-1)(s-1) = p+1")
B_inst, B_fail = [], []
for p in sympy.primerange(2, 2000):
    m = p + 1
    hit = None
    d = 1
    while d * d <= m:
        if m % d == 0:
            e = m // d
            r, s = d + 1, e + 1
            if r < s and td_primes(r) and td_primes(s) and r != p and s != p:
                hit = (r, s); break
        d += 1
    if hit: B_inst.append((p, hit[0], hit[1]))
    else: B_fail.append(p)
P(f"primes<2000: {len(B_inst)} carry a Theorem-B certificate; {len(B_fail)} residual (no 3-term split of this shape)")
P(f"residual primes (the >=4-term frontier map): {B_fail}")
okc = 0
for (p, r, s) in B_inst:
    m1 = Fraction(1, p*r) + Fraction(1, p*s) + Fraction(1, r*s) == Fraction(1, p)
    m2 = (p * (r + s + p) == p * r * s) and ((r-1)*(s-1) == p + 1)
    m3 = len({p*r, p*s, r*s}) == 3 and all(
        len(td_factors(x)) == 2 and len(set(td_factors(x))) == 2 for x in (p*r, p*s, r*s))
    assert m1 and m2 and m3, (p, r, s)
    okc += 1
P(f"THEOREM B instances verified dual-method (M1 Fraction | M2 certificate+integer cross-mult | M3 audit): {okc}/{len(B_inst)}")
P("first 12 instances:")
for (p, r, s) in B_inst[:12]:
    P(f"   1/{p} = 1/{p*r} + 1/{p*s} + 1/{r*s}   [certificate (r-1)(s-1) = {r-1}*{s-1} = {p+1}]")
new_witnesses_beyond_181 = [(p, r, s) for (p, r, s) in B_inst if p > 30]
P(f"NEW 3-term witnesses beyond the banked 181 (b<=30): {len(new_witnesses_beyond_181)} (every B-hit prime p>30)")
for (p, r, s) in new_witnesses_beyond_181[:8]:
    P(f"   1/{p} = 1/{p*r} + 1/{p*s} + 1/{r*s}")

# ---------------- PART 1b: THEOREM B' (general-numerator split) ----------------
P("")
P("=== PART 1b: THEOREM B' (General-Numerator Amicable Split Law) sweep ===")
P("Law: primes m,r,s pairwise distinct, integer a>=1: a/m = 1/(rm)+1/(sm)+1/(rs) <=> (ar-1)(as-1) = am+1")
Bp_inst = []
for a in (2, 3):
    for m in sympy.primerange(5, 1000):
        if a >= m: continue
        M = a * m + 1
        d = 1
        while d * d <= M:
            if M % d == 0:
                u, v = d, M // d
                if (u + 1) % a == 0 and (v + 1) % a == 0:
                    r, s = (u + 1) // a, (v + 1) // a
                    if r < s and td_primes(r) and td_primes(s) and r != m and s != m:
                        Bp_inst.append((a, m, r, s)); break
            d += 1
ok2 = 0
for (a, m, r, s) in Bp_inst:
    m1 = Fraction(1, r*m) + Fraction(1, s*m) + Fraction(1, r*s) == Fraction(a, m)
    m2 = (a * r * s == r + s + m) and ((a*r - 1) * (a*s - 1) == a*m + 1)
    m3 = (len({r*m, s*m, r*s}) == 3 and all(
        len(td_factors(x)) == 2 and len(set(td_factors(x))) == 2 for x in (r*m, s*m, r*s)))
    assert m1 and m2 and m3, (a, m, r, s)
    ok2 += 1
P(f"THEOREM B' instances (a in {{2,3}}, m prime < 1000): {ok2} dual-verified")
for (a, m, r, s) in Bp_inst[:8]:
    P(f"   {a}/{m} = 1/{r*m} + 1/{s*m} + 1/{r*s}   [certificate (ar-1)(as-1) = {a*r-1}*{a*s-1} = {a*m+1}]")
new2 = [(a, m, r, s) for (a, m, r, s) in Bp_inst if m > 30]
P(f"NEW witnesses beyond the banked 181 from Theorem B': {len(new2)} (a/m, m>30)")

# ---------------- PART 1c: THEOREM D' (subset-e prime split law) ----------------
P("")
P("=== PART 1c: THEOREM D' (Subset-e Prime Split Law for squarefree composites) ===")
P("Law: m squarefree, T a subset of m's primes, q prime, q>m's primes in T, sum_{p in T} m/p = a*q")
P("      => a/m = sum_{p in T} 1/(p*q)   [|T| distinct squarefree semiprimes]")
D_inst = {}
for m in range(6, 5001):
    f = td_factors(m)
    if len(set(f)) != len(f): continue  # squarefree only
    om = len(f)
    if om > 6: continue
    for mask in range(1, 1 << om):
        T = [f[i] for i in range(om) if (mask >> i) & 1]
        S = sum(m // p for p in T)
        for (a, q) in ((1, S), (2, S // 2)):
            if a == 2 and S % 2: continue
            if not td_primes(q): continue
            if q in f or q <= max(T): continue
            dens = sorted(p * q for p in T)
            tgt = Fraction(a, m)
            if verify_full(tgt.numerator, tgt.denominator, dens):
                key = (tgt.numerator, tgt.denominator)
                if key not in D_inst:
                    D_inst[key] = (a, m, q, T, dens)
P(f"THEOREM D' instances (m<=5000, a in {{1,2}}, subset T): {len(D_inst)} dual-verified")
shown = 0
for k in sorted(D_inst, key=lambda x: x[1]):
    (a, m, q, T, dens) = D_inst[k]
    P(f"   {a}/{m} = " + " + ".join(f"1/{n}" for n in dens) + f"   [T={T}, q={q}, sum m/p={q*a}]")
    shown += 1
    if shown >= 25:
        P(f"   ... ({len(D_inst) - 25} further D' instances suppressed)")
        break
newd = [k for k in D_inst if k[1] > 30]
P(f"NEW witnesses beyond the banked 181 from Theorem D': {len(newd)} (b>30: 1/42, 1/66, 1/78, 1/105, ...) — 1/105 CRACKED BY LAW (engine-capped target)")

# ---------------- PART 2: THEOREM C k=3 window law ---------------------------
P("")
P("=== PART 2: THEOREM C (k=3 window law / amicable triples), dual-method ===")
P("Law: distinct primes a<b<c: 1/(ab)+1/(ac)+1/(bc) = (a+b+c)/(abc)")
trip_ok = 0
anchors = []
for (a, b, c) in itertools.combinations([2,3,5,7,11,13,17,19], 3):
    m1 = Fraction(1, a*b) + Fraction(1, a*c) + Fraction(1, b*c) == Fraction(a+b+c, a*b*c)
    L = a*b*c
    m2 = (L//(a*b) + L//(a*c) + L//(b*c)) == (a+b+c) and (a+b+c) * (a*b*c) == (a+b+c) * L
    assert m1 and m2
    anchors.append((a, b, c, Fraction(a+b+c, a*b*c)))
    trip_ok += 1
P(f"amicable triples dual-verified: {trip_ok}/56")
P("anchor board (the prior Lean amicable certs, generalized):")
for (a, b, c, v) in anchors:
    if v in (Fraction(1,3), Fraction(1,5), Fraction(1,7), Fraction(2,7)):
        P(f"   {{{a},{b},{c}}}: 1/{a*b}+1/{a*c}+1/{b*c} = {v}")

# ---------------- PART 3: frontier engines ------------------------------------
P("")
P("=== PART 3: FRONTIER — engine witnesses beyond b<=30 (dual-verified) ===")
t1 = time.time()
plist = list(sympy.primerange(2, 2_100_000))
SEMIS = []
for i, p in enumerate(plist):
    if p > 2000: break
    for q in plist[i+1:]:
        n = p * q
        if n > 4_000_000: break
        SEMIS.append(n)
SEMIS.sort()
P(f"semiprime table (p<q, sqfree): {len(SEMIS)} entries, max {SEMIS[-1]} [{time.time()-t1:.1f}s]")

def engineG(target, max_terms=60, max_den=4_000_000, node_cap=150_000, tmo=2.5):
    nodes = [0]; best = [None]; t0 = time.time()
    def rec(rem, start_idx, chosen):
        if nodes[0] > node_cap or time.time() - t0 > tmo: return False
        nodes[0] += 1
        if rem == 0:
            best[0] = list(chosen); return True
        if len(chosen) >= max_terms: return False
        n_min = -(-rem.denominator // rem.numerator)
        lo = chosen[-1] + 1 if chosen else 2
        j = bisect.bisect_left(SEMIS, max(n_min, lo), lo=start_idx)
        tried = 0
        while j < len(SEMIS):
            n = SEMIS[j]
            if n > max_den: break
            if rem < Fraction(1, n): break
            chosen.append(n)
            ok = rec(rem - Fraction(1, n), j + 1, chosen)
            chosen.pop()
            if ok: return True
            tried += 1
            if tried >= 4: break
            j += 1
        return False
    rec(target, 0, [])
    return best[0]

def engineW(a, b, windows=(11, 13, 17, 19, 23, 29), node_cap=150_000, tmo=1.2):
    bf = sorted(set(td_factors(b)))
    for W in windows:
        S = sorted(set(sympy.primerange(2, W + 1)) | set(bf))
        L = 1
        for x in S: L *= x
        if L % b: continue
        N = a * (L // b)
        pairs = [(S[i], S[j]) for i in range(len(S)) for j in range(i+1, len(S))]
        vals = [L // (p * q) for (p, q) in pairs]
        order = sorted(range(len(pairs)), key=lambda i: -vals[i])
        vv = [vals[i] for i in order]; pp = [pairs[i] for i in order]
        suf = [0] * (len(vv) + 1)
        for k in range(len(vv) - 1, -1, -1): suf[k] = suf[k+1] + vv[k]
        res = [None]; nodes = [0]; t0 = time.time()
        def dfs(k, rem, acc):
            if res[0] is not None or nodes[0] > node_cap or time.time() - t0 > tmo: return
            nodes[0] += 1
            if rem == 0: res[0] = acc[:]; return
            if k >= len(vv) or rem < 0 or rem > suf[k]: return
            v = vv[k]
            if v <= rem:
                acc.append(pp[k]); dfs(k+1, rem - v, acc)
                if res[0] is not None: return
                acc.pop()
            dfs(k+1, rem, acc)
        dfs(0, N, [])
        if res[0] is not None:
            return W, sorted(p * q for (p, q) in res[0])
    return None, None

resid = [x for x in B_fail if 13 <= x <= 150]
P(f"residual primes in [13,150] (no Theorem-B certificate): {resid}")
frontier = [(1, 13), (1, 37), (1, 53), (1, 61), (1, 67), (1, 73),
            (1, 31), (15, 31), (29, 31), (2, 37),
            (1, 42), (5, 42), (1, 105), (2, 105), (1, 210)]
found, capped = [], []
for (a, b) in frontier:
    if elapsed() > 62:
        capped.append((a, b, "global budget")); break
    dens = engineG(Fraction(a, b))
    eng = "G"
    if dens is None:
        W, dens = engineW(a, b)
        eng = f"W{W}" if dens else "W--"
    if dens and verify_full(a, b, dens):
        found.append((a, b))
        show = dens if len(dens) <= 8 else dens[:8] + ["..."]
        P(f"   {a}/{b}: {len(dens)} terms [{eng}], max den {dens[-1]}: " +
          " + ".join(f"1/{n}" for n in show) + ("" if len(dens) <= 8 else f" (+{len(dens)-8} more)"))
        assert sum(Fraction(1, n) for n in dens) == Fraction(a, b)
    else:
        capped.append((a, b, eng))
        P(f"   {a}/{b}: CAPPED (engine budget {eng}) — honest: no witness this round")
P(f"frontier: {len(found)} cracked + dual-verified; {len(capped)} capped: {capped}")

# ---------------- PART 3b: hard-target escalation -----------------------------
P("")
P("=== PART 3b: HARD-TARGET ESCALATION (capped targets; micro-windows + deep DFS) ===")
from itertools import combinations
small_pool = list(sympy.primerange(2, 48))

def subset_dfs(values, N, tmo=0.05, node_cap=40_000):
    m = len(values)
    order = sorted(range(m), key=lambda i: -values[i])
    vv = [values[i] for i in order]
    suf = [0] * (m + 1)
    for k in range(m - 1, -1, -1): suf[k] = suf[k + 1] + vv[k]
    res = [None]; nodes = [0]; t0 = time.time()
    def dfs(k, rem, acc):
        if res[0] is not None or nodes[0] > node_cap or time.time() - t0 > tmo: return
        nodes[0] += 1
        if rem == 0: res[0] = acc[:]; return
        if k >= m or rem < 0 or rem > suf[k]: return
        v = vv[k]
        if v <= rem:
            acc.append(order[k]); dfs(k + 1, rem - v, acc)
            if res[0] is not None: return
            acc.pop()
        dfs(k + 1, rem, acc)
    dfs(0, N, [])
    return res[0]

def solve_window(a, b, S, mode="direct", tmo=0.05, node_cap=40_000):
    L = 1
    for x in S: L *= x
    if L % b: return None
    pairs = [(S[i], S[j]) for i in range(len(S)) for j in range(i + 1, len(S))]
    vals = [L // (p * q) for (p, q) in pairs]
    N = a * (L // b)
    idxs = None
    if mode == "complement":
        C = sum(vals) - N
        if C >= 0: idxs = subset_dfs(vals, C, tmo, node_cap)
        if idxs is None: return None
        drop = set(idxs)
        return sorted(pairs[i][0] * pairs[i][1] for i in range(len(pairs)) if i not in drop)
    idxs = subset_dfs(vals, N, tmo, node_cap)
    if idxs is None: return None
    return sorted(pairs[i][0] * pairs[i][1] for i in idxs)

def micro_sets(b):
    bf = set(td_factors(b))
    base = sorted(bf)
    pool = [p for p in small_pool if p not in bf]
    sets_ = [sorted(set(base))]
    for k in (1, 2, 3, 4):
        src = pool if k <= 3 else pool[:9]
        for ext in combinations(src, k):
            S = sorted(set(base) | set(ext))
            if 4 <= len(S) <= 7:
                sets_.append(S)
    return sets_

hard = [(1, 42), (1, 105), (2, 105), (1, 210), (29, 31), (1, 37), (1, 61)]
b3_found, capped2 = [], []
for (a, b) in hard:
    if elapsed() > 70:
        capped2.append((a, b, "3b global budget")); continue
    sol = None; how = None
    for S in micro_sets(b):
        if elapsed() > 70: break
        sol = solve_window(a, b, S, "direct", tmo=0.04, node_cap=40_000)
        if sol: how = f"micro S={S}"; break
    if sol is None:
        for W in (19, 23, 29, 31, 37, 41):
            if elapsed() > 70: break
            S = sorted(set(sympy.primerange(2, W + 1)) | set(td_factors(b)))
            for mode in ("direct", "complement"):
                sol = solve_window(a, b, S, mode, tmo=0.5, node_cap=400_000)
                if sol: how = f"{mode} W={W}"; break
            if sol: break
    if sol and verify_full(a, b, sol):
        b3_found.append((a, b))
        show = sol if len(sol) <= 10 else sol[:10] + ["..."]
        P(f"   {a}/{b}: {len(sol)} terms [{how}], max den {sol[-1]}: " + " + ".join(f"1/{n}" for n in show))
    else:
        capped2.append((a, b, "3b exhausted"))
        P(f"   {a}/{b}: still CAPPED after 3b escalation — honest: no witness this round")
P(f"3b escalation: {len(b3_found)} cracked + dual-verified; capped: {capped2}")

# ---------------- VERDICT ------------------------------------------------------
P("")
P("=" * 78)
P("VERDICT (dual-method counts):")
P(f"- Theorem B 3-term split law: {okc} instances, 2 independent methods each (>=30 required: {'PASS' if okc >= 30 else 'FAIL'})")
P(f"- Theorem B' general-numerator split law: {ok2} instances dual-verified")
P(f"- Theorem C amicable-triple window law: {trip_ok} triples dual-verified")
P(f"- Banked round-1 witnesses re-verified: {bank_ok}/46")
tot_new = len(new_witnesses_beyond_181) + len(new2) + len(found) + len(b3_found) + len(newd)
P(f"- NEW witnesses beyond the banked 181: {tot_new} total = {len(new_witnesses_beyond_181)} (B, p>30) + {len(new2)} (B', m>30) + {len(found)} (engine frontier) + {len(b3_found)} (3b escalation) + {len(newd)} (D', b>30)")
P(f"- Theorem D' subset-e split law: {len(D_inst)} instances dual-verified (incl. 1/42, 1/105, 2/1155-class)")
P(f"- Theorem A (validity law / parent NO, universal): algebraic proof — see COMPLETE_PROOF_F2.md")
P(f"- F2 SUFFICIENCY universal law: still the live front; residual prime map + engine caps reported honestly")
P(f"[total {elapsed():.1f}s]")
