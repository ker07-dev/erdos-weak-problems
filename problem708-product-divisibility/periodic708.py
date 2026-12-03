#!/usr/bin/env python3
"""#708 T3 (round 2): THE PERIODIC-LAW ENGINE — exact all-t window laws.

THE REDUCTION LEMMA (exact periodicity; pure arithmetic, full proof in
G5_COMPLETE_PROOF.md §4.5):

  Let A (finite, elements >= 2) have prime support S = {p_1..p_k} and
  demand exponents e_j = v_{p_j}(prod A).  For x >= 1 let cap_{p_j}(x) =
  min(v_{p_j}(x), e_j) — the capped valuation.  Then:

  (P1) for any finite B of window elements, prod(A) | prod(B) iff
        sum_{x in B} cap_{p_j}(x) >= e_j for every j (termwise capping
        preserves the >= test — see proof doc);

  (P2) cap_{p_j}(x) is a function of x mod p_j^{e_j};

  (P3) hence t -> minB(A, t) is PERIODIC with period
        L = prod_j p_j^{e_j} (each window element x at t+L has the same
        capped valuations as x at t, so the DP input — and output — is
        identical).

FAMILIES SWEPT (full period, capped-DP; cross-verified):
  A5 = [5, 10, 12, 15, 20]:  demand 2^5 3^2 5^4 -> L5 = 32*9*625 = 180,000
        (THE KILL family; the hard windows are minB = 6);
  A4 = [10, 12, 15, 20]:     demand 2^5 3^2 5^3 -> L4 = 32*9*125 = 36,000
        (the g(4) >= 5 family; hard = minB 5);
  A6 = [5, 6, 9, 10, 12, 15]: demand 2^4 3^5 5^3 -> L6 = 16*243*125 = 486,000
        (the g(6) >= 7 family; hard = minB 7; run under a time guard).

THE THEOREM MINTED: for each family, the EXACT hard-window set H over one
full period [0, L) (capped-DP sweep), re-verified at EVERY hard t by the
independent full-factorization DP route, brute-verified at sampled hard t;
by the reduction lemma the law extends to ALL integers t:
  minB(A, t) = hard-value  <=>  (t mod L) in H
  and  minB(A, t) <= hard-value for ALL t (the family-global upper bound).

House law: single script <= ~8 min; ckpt periodic708_ckpt.json.
"""
import sys, os, json, time, random
from itertools import combinations
from math import prod as mprod

HERE = "/home/z/my-project/TO-PUBLISH/LAX/lane-06-ERDOS-708-product-divisibility"
sys.path.insert(0, HERE)
from engine708_g5 import minB_wf, minB_dp, factorize

OUT = []
def say(s=""):
    print(s, flush=True)
    OUT.append(s)

CKPT_PATH = os.path.join(HERE, "periodic708_ckpt.json")


def demand(A):
    D = {}
    for a in A:
        for p, c in factorize(a).items():
            D[p] = D.get(p, 0) + c
    return D


def capped_dp_sweep(A, L, hardval):
    """Sweep t in [0, L): capped-DP minB. Returns (hard list, dist, maxv)."""
    D = demand(A)
    ps = sorted(D)
    if ps != [2, 3, 5]:
        raise RuntimeError(f"family must have support {{2,3,5}}, got {ps}")
    e2, e3, e5 = D[2], D[3], D[5]
    M = max(A)
    # capped valuations for x in [1, L+M] (precomputed once)
    NX = L + M + 2
    t0 = time.time()
    va = [0] * NX
    vb = [0] * NX
    vc = [0] * NX
    for x in range(2, NX):
        y, k = x, 0
        while y % 2 == 0 and k < e2:
            y //= 2; k += 1
        va[x] = k
        y, k = x, 0
        while y % 3 == 0 and k < e3:
            y //= 3; k += 1
        vb[x] = k
        y, k = x, 0
        while y % 5 == 0 and k < e5:
            y //= 5; k += 1
        vc[x] = k
    say(f"  capped valuations precomputed for x in [1,{NX-1}] ({time.time()-t0:.1f}s)")
    # subtraction table SUB[s][v]: s, v encoded a*(e3+1)*(e5+1)+b*(e5+1)+c
    n2, n3, n5 = e2 + 1, e3 + 1, e5 + 1
    NS = n2 * n3 * n5

    def enc(a, b, c):
        return (a * n3 + b) * n5 + c
    SUB = [[0] * NS for _ in range(NS)]
    for s in range(NS):
        a, r = divmod(s, n3 * n5)
        b, c = divmod(r, n5)
        for v in range(NS):
            va_, r = divmod(v, n3 * n5)
            vb_, vc_ = divmod(r, n5)
            SUB[s][v] = enc(max(0, a - va_), max(0, b - vb_), max(0, c - vc_))
    # MOVE[v][s] = SUB[s][v]: from state s, element with capped-valuation v
    MOVE = [[SUB[s][v] for s in range(NS)] for v in range(NS)]
    start = enc(e2, e3, e5)
    hard, dist, maxv = [], {}, 0
    t0 = time.time()
    for t in range(0, L):
        cur = {start: 0}
        for x in range(t + 1, t + M + 1):
            v = (va[x] * n3 + vb[x]) * n5 + vc[x]
            if v == 0:
                continue
            nxt = dict(cur)
            subs = MOVE[v]
            for s, c in cur.items():
                s2 = subs[s]
                if s2 == s:
                    continue
                nc = c + 1
                if nc < nxt.get(s2, 99):
                    nxt[s2] = nc
            cur = nxt
        m = cur.get(0, M + 1)
        if m > maxv:
            maxv = m
        dist[m] = dist.get(m, 0) + 1
        if m == hardval:
            hard.append(t)
    say(f"  swept t in [0,{L}) in {time.time()-t0:.1f}s: dist {dict(sorted(dist.items()))}, "
        f"max = {maxv}, hard-{hardval} count = {len(hard)}")
    return hard, dist, maxv


def brute(A, t, kmax):
    M = max(A)
    I = list(range(t + 1, t + M + 1))
    P = mprod(A)
    for s in range(0, kmax + 1):
        for comb in combinations(I, s):
            if mprod(comb) % P == 0:
                return s, list(comb)
    return kmax + 1, None


def family(name, A, hardval, budget_deadline=None):
    say(f"\n=== {name}: A = {A} (full-period periodic law) ===")
    D = demand(A)
    L = (2 ** D[2]) * (3 ** D[3]) * (5 ** D[5])
    say(f"  demand 2^{D[2]} * 3^{D[3]} * 5^{D[5]}; period L = {L}")
    if budget_deadline is not None and time.time() > budget_deadline:
        say("  TIME GUARD hit — family SKIPPED this run (follow-up).")
        return None
    hard, dist, maxv = capped_dp_sweep(A, L, hardval)
    # route 2: independent full-factorization DP at EVERY hard t
    t0 = time.time()
    mism = 0
    for t in hard:
        if minB_wf(A, window_factors(max(A), t)) != hardval:
            mism += 1
            say(f"  !!! full-factorize route MISMATCH at hard t={t}")
    say(f"  route-2 re-verify at all {len(hard)} hard t (full-factorize DP): "
        f"{mism} mismatches [{time.time()-t0:.1f}s]")
    # route 2b: capped-DP == full-factorize-DP equality at 200 random t
    random.seed(708)
    mism2 = 0
    for t in random.sample(range(L), 200):
        s_full = minB_wf(A, window_factors(max(A), t))
        s_cap = capped_single(A, t, D)
        if s_full != s_cap:
            mism2 += 1
            say(f"  !!! capped-vs-full MISMATCH at t={t}: {s_cap} vs {s_full}")
    say(f"  capped-vs-full-factorize DP equality at 200 random t: {mism2} mismatches")
    # route 3: brute at sampled hard windows (incl. first/last + per residue)
    res = sorted(set(t % 600 for t in hard))
    say(f"  hard residues mod 600: {res}")
    sample_t = sorted(set([hard[0], hard[-1]] +
                          [hard[len(hard) * i // max(1, len(res))] for i in range(len(res))]))
    okb = True
    for t in sample_t[:8]:
        s, _ = brute(A, t, hardval)
        if s != hardval:
            okb = False
            say(f"  !!! brute MISMATCH at t={t}: {s} != {hardval}")
    say(f"  route-3 brute at {min(8, len(sample_t))} sampled hard t: "
        f"{'all OK' if okb else 'FAIL'}")
    # the class structure of H
    cls = {}
    for t in hard:
        cls.setdefault(t % 600, []).append(t)
    cls_str = {r: (len(v), v[0], v[-1]) for r, v in sorted(cls.items())}
    say(f"  hard-set structure: {len(hard)} windows in one period = "
        f"{len(cls)} residues mod 600: "
        + ", ".join(f"r{r}x{n}" for r, (n, _, _) in sorted(cls_str.items())))
    # verify periodicity claim on the boundary: minB(t) == minB(t+L) spot
    okp = True
    for t in [0, 1, hard[0], L // 2, L - 25, L - 1] if hard else [0, 1]:
        s1 = capped_single(A, t % L, D)
        s2 = minB_wf(A, window_factors(max(A), t % L + L))
        if s1 != s2:
            okp = False
            say(f"  !!! periodicity spot FAIL at t={t}: {s1} vs {s2}")
    say(f"  periodicity spot-check (t vs t+L, full-factorize route): "
        f"{'OK' if okp else 'FAIL'}")
    # corollary: family-global upper bound
    say(f"  COROLLARY: max over ALL windows (one full period) = {maxv} "
        f"=> minB(A,t) <= {maxv} for ALL integers t")
    # THE CLASS LAW: smallest m | L with H exactly a union of residue classes mod m
    hs = set(hard)
    clean = []
    for m in range(1, L):
        if L % m == 0:
            blocks = L // m
            if len(hard) % blocks:
                continue
            cls = set(h % m for h in hard)
            if len(cls) * blocks != len(hard):
                continue
            if all(((t % m) in cls) == (t in hs) for t in range(L)):
                clean.append(m)
    if clean:
        m0 = min(clean)
        cls0 = sorted(set(h % m0 for h in hard))
        say(f"  CLASS LAW: hard <==> t mod {m0} in {cls0} "
            f"({len(cls0)} classes x {L//m0} blocks = {len(hard)}; exact over the full period)")
        classlaw = {"m": m0, "classes": cls0, "clean_moduli": clean}
    else:
        say("  CLASS LAW: no proper clean modulus (H stated explicitly)")
        classlaw = {"m": L, "classes": sorted(hard), "clean_moduli": []}
    rec = {"A": A, "L": L, "demand": {str(k): v for k, v in D.items()},
           "hardval": hardval, "hard_count": len(hard),
           "hard_residues_mod600": {str(r): cls_str[r][0] for r in cls_str},
           "hard_first_last": [hard[0], hard[-1]], "dist": {str(k): v for k, v in dist.items()},
           "max": maxv, "route2_mism": mism, "route2b_mism": mism2,
           "route3_ok": okb, "periodicity_spot_ok": okp,
           "hard_sample": sample_t[:8], "hard_set": hard, "classlaw": classlaw}
    return rec


def capped_single(A, t, D=None):
    """minB via capped valuations at a single t (independent re-derivation)."""
    if D is None:
        D = demand(A)
    e2, e3, e5 = D[2], D[3], D[5]
    n3, n5 = e3 + 1, e5 + 1
    M = max(A)

    def enc3(a, b, c):
        return (a * n3 + b) * n5 + c
    start = enc3(e2, e3, e5)
    cur = {start: 0}
    for x in range(t + 1, t + M + 1):
        y, a = x, 0
        while y % 2 == 0 and a < e2:
            y //= 2; a += 1
        y, b = x, 0
        while y % 3 == 0 and b < e3:
            y //= 3; b += 1
        y, c = x, 0
        while y % 5 == 0 and c < e5:
            y //= 5; c += 1
        v = enc3(a, b, c)
        if (a, b, c) == (0, 0, 0):
            continue
        nxt = dict(cur)
        for s, cc in cur.items():
            sa, r = divmod(s, n3 * n5)
            sb, sc = divmod(r, n5)
            s2 = enc3(max(0, sa - a), max(0, sb - b), max(0, sc - c))
            if s2 == s:
                continue
            if cc + 1 < nxt.get(s2, 99):
                nxt[s2] = cc + 1
        cur = nxt
    return cur.get(0, M + 1)


def window_factors(M, t):
    """mirror of engine's (imported name clash guard: rebuild locally)"""
    lo, hi = t + 1, t + M
    return [factorize(b) for b in range(lo, hi + 1)]


if __name__ == "__main__":
    t_start = time.time()
    say("=== #708 T3 periodic708 — THE PERIODIC-LAW ENGINE (full-period sweeps) ===")
    recs = []
    r5 = family("FAMILY A5 (THE KILL)", [5, 10, 12, 15, 20], 6)
    recs.append(r5)
    r4 = family("FAMILY A4", [10, 12, 15, 20], 5)
    recs.append(r4)
    r6 = family("FAMILY A6 (time-guarded)", [5, 6, 9, 10, 12, 15], 7,
                budget_deadline=t_start + 300)
    recs.append(r6)
    with open(CKPT_PATH, "w") as f:
        json.dump({"wall": time.time() - t_start, "families": recs}, f)
    say(f"\nPERIODIC708 VERDICT: "
        f"{'GREEN' if all(r and r['route2_mism']==0 and r['route2b_mism']==0 and r['route3_ok'] and r['periodicity_spot_ok'] for r in recs[:2]) else 'RED'}"
        f" (A5/A4 mandatory; A6 best-effort under time guard)")
    say(f"total {time.time()-t_start:.1f}s; ckpt {CKPT_PATH}")
    with open(os.path.join(HERE, "periodic708_out.txt"), "w") as f:
        f.write("\n".join(OUT) + "\n")
