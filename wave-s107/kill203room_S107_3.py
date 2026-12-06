#!/usr/bin/env python3
"""
kill203room.py — S107-3 THE EXACT-ROOM KILL ENGINE for Erdos #203 (S043) tiers.

MACHINERY (all proved in WALL_ATTACK_S107_3.md):
  L1 (extension lemma): a covering family can be extended to the full tier palette,
      so WLOG the family = P(N) with free targets for every prime.
  L2 (room/-wall law): for a base core C0 subset of the palette with room
      R = im(psi_C0: Z^2 -> Pi Z/h_i), every prime j has an exact "coarse modulus"
      g_j and multiplicity kappa_j = h_j/g_j:
        - kappa_j = 1 (fine): the wall A_j = {x in R: v_j(x) = c_j} covers the whole
          fiber over each of its |R|/h_j points;
        - kappa_j >= 2 (coarse): the wall {x: v_j(x) = c_j mod g_j} covers exactly
          1/kappa_j of the fiber over each of its |R|*kappa_j/h_j points.
      Per-point NECESSARY condition for any covering:
        sum_{fine i} [v_i(x)=c_i] + sum_{coarse j} [v_j(x)=c_j mod g_j]/kappa_j >= 1
        for EVERY x in R (a missed point's whole fiber must be carried by the tail,
        and wall j carries at most 1/kappa_j of any fiber it touches).
  T16 (room-capacity kill criterion): with M = #points of R missed by all fine walls,
      any covering needs M <= TC(M) := sum_{coarse j} min(M, |R|/g_j)/kappa_j.
      TC(M)/M is non-increasing, so the binding assignment is the one minimizing M.
      KILL iff M_min > TC(M_min), where M_min is the EXACT minimum missed count
      over all fine target assignments (MILP, HiGHS, exact optimum).
Everything exact: room by BFS with (k,l) reps; lattice basis by iterated congruence
composition (asserted against the BFS room index); kappa_j from the lattice basis.

Outputs: receipts to stdout (tee to a .txt by the runner).
"""
import json, math, os, sys, time, itertools
from math import gcd
from fractions import Fraction
import numpy as np
import scipy.sparse as sp
from scipy.optimize import milp, LinearConstraint, Bounds

T0 = time.time()
BASE = "/home/z/my-project/TO-PUBLISH/LAX/lane-203-cover"
def el(): return time.time() - T0

import sympy
from sympy import sieve

pal = json.load(open(os.path.join(BASE, "pal_dlog_full.json")))
palD = {int(r[0]): (int(r[1]), int(r[2]), int(r[3])) for r in pal}
def order(a, q):
    n = q - 1; o = n
    for p, e in sympy.factorint(n).items():
        while o % p == 0 and pow(a, o // p, q) == 1: o //= p
    return o

def bsgs_dlog(g, x, ordg, q):
    m = int(math.sqrt(ordg)) + 1
    table = {}; e = 1
    for j in range(m):
        if e not in table: table[e] = j
        e = e * g % q
    inv = pow(pow(g, m, q), -1, q)
    gamma = x % q
    for i in range(m + 1):
        if gamma in table: return (i * m + table[gamma]) % ordg
        gamma = gamma * inv % q
    raise RuntimeError("no dlog")

def uv_of(q):
    if q in palD:
        h, U, V = palD[q]; return h, U, V
    o2 = order(2, q); o3 = order(3, q); h = o2 * o3 // gcd(o2, o3)
    rng = np.random.default_rng(7)
    for _ in range(500):
        a, b = int(rng.integers(0, h)), int(rng.integers(0, h))
        g = pow(2, a, q) * pow(3, b, q) % q
        o = h
        for p, e in sympy.factorint(h).items():
            while o % p == 0 and pow(g, o // p, q) == 1: o //= p
        if o == h:
            U = bsgs_dlog(g, 2, h, q); V = bsgs_dlog(g, 3, h, q)
            assert pow(g, U, q) == 2 % q and pow(g, V, q) == 3 % q
            return h, U, V
    raise RuntimeError("no generator q=%d" % q)

SMALL = list(sieve.primerange(2, 200000))

def exact_tier(N):
    gN = gcd(pow(2, N) - 1, pow(3, N) - 1)
    qs = sorted({p for p in SMALL if gN % p == 0 and p >= 5})
    rest = gN
    for p in SMALL:
        while rest % p == 0: rest //= p
    if rest > 1:
        f = sympy.factorint(rest)
        for p in f:
            if p not in qs: qs.append(p)
    qs = sorted(qs)
    out = []
    for q in qs:
        if q < 5: continue
        h, U, V = uv_of(q)
        out.append((q, h, U, V))
    return out

def banked_tier(N):
    """The campaign's certified workspace palette for tier N: bank rows with
    h | N (structural verification 1004/1004, STATUS_COVER.md). Rows are
    [q, h, U, V, ...] -> (q, h, U, V). Budget cross-checked against the
    banked constants: 27720 -> 1.0563, 55440 -> 1.1628."""
    out = [(int(r[0]), int(r[1]), int(r[2]), int(r[3])) for r in pal
           if int(r[1]) != 0 and N % int(r[1]) == 0 and int(r[0]) >= 5]
    out.sort()
    return out

# ---------- room BFS with (k,l) reps ----------
def room_bfs(primes):
    """im(psi) for primes list [(q,h,U,V)]: BFS in Pi Z/h_i.
    Returns (dict point->(k,l) rep, list of points)."""
    hs = [p[1] for p in primes]; us = [p[2] for p in primes]; vs = [p[3] for p in primes]
    n = len(primes)
    start = tuple([0]*n)
    seen = {start: (0, 0)}
    frontier = [start]
    while frontier:
        nxt = []
        for x in frontier:
            k, l = seen[x]
            for dk, dl in ((1, 0), (0, 1)):
                if dk: y = tuple((x[i] + us[i]) % hs[i] for i in range(n))
                else:  y = tuple((x[i] + vs[i]) % hs[i] for i in range(n))
                if y not in seen:
                    seen[y] = (k + dk, l + dl)
                    nxt.append(y)
        frontier = nxt
    return seen

# ---------- lattice basis by iterated congruence composition ----------
def hnf2(gens):
    """Basis (rows) of the lattice generated by integer 2-vectors gens (own HNF)."""
    vs = [tuple(int(round(a)) for a in g) for g in gens]
    vs = [v for v in vs if v != (0, 0)]
    if not vs:
        return [(0, 0), (0, 0)]
    # gcd-reduce first coordinates to one pivot
    while True:
        xs = [v for v in vs if v[0] != 0]
        if len(xs) <= 1:
            break
        xs.sort(key=lambda v: abs(v[0]))
        piv = xs[0]
        vs = [(v if v is piv or v[0] == 0 else
               (v[0] - (v[0] // piv[0]) * piv[0], v[1] - (v[0] // piv[0]) * piv[1])) for v in vs]
        vs = [v for v in vs if v != (0, 0)]
    xs = [v for v in vs if v[0] != 0]
    A = xs[0] if xs else (0, 0)
    if A != (0, 0) and A[0] < 0:
        A = (-A[0], -A[1])
    rest = [v for v in vs if v[0] == 0]
    ys = [v for v in rest if v[1] != 0]
    while True:
        ys = [v for v in ys if v != (0, 0)]
        if len(ys) <= 1:
            break
        ys.sort(key=lambda v: abs(v[1]))
        piv = ys[0]
        ys = [(v if v is piv else (v[0], v[1] - (v[1] // piv[1]) * piv[1])) for v in ys]
        ys = [v for v in ys if v != (0, 0)]
    B = ys[0] if ys else (0, 0)
    if B != (0, 0) and B[1] < 0:
        B = (0, -B[1])
    if A == (0, 0):
        return [B, (0, 0)]
    if B != (0, 0):
        q = A[1] // B[1]
        A = (A[0], A[1] - q * B[1])
    return [A, B]

def lattice_det(B):
    return abs(B[0][0]*B[1][1] - B[0][1]*B[1][0])

def congruence_lattice(alpha, beta, h):
    """Basis of {(s,t) in Z^2: alpha*s + beta*t = 0 mod h} (2 generators)."""
    if alpha == 0 and beta == 0:
        return [(1, 0), (0, 1)]
    G = gcd(alpha, beta) if (alpha or beta) else 1
    if G == 0: G = 1
    a1, b1 = alpha // G, beta // G   # coprime
    # condition: h | G*(a1 s + b1 t)  <=>  H | a1 s + b1 t, H = h/gcd(G,h)
    g = gcd(G, h) if G else 1
    H = h // g
    if H == 1:
        return [(1, 0), (0, 1)]
    # extended euclid on (a1, b1) coprime
    old_r, r = a1, b1; old_s, s = 1, 0; old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q*r
        old_s, s = s, old_s - q*s
        old_t, t = t, old_t - q*t
    p, q_ = old_s, old_t           # a1*p + b1*q_ = gcd(a1,b1) = 1
    # kernel basis: (b1, -a1) and (H*p, H*q_)
    gens = [(b1, -a1), (H*p, H*q_)]
    return gens

def compose(basis, gen):
    """lattice generated by composing basis (a,b) with (s,t)-generators gen."""
    a, b = basis
    out = []
    for (s, t) in gen:
        out.append((s*a[0] + t*b[0], s*a[1] + t*b[1]))
    return out

def core_lattice(primes, check_rooms=True):
    """Basis of Lambda_{core} = ker psi_core; cross-checked against BFS rooms per prefix."""
    basis = [(1, 0), (0, 1)]
    for i, (q, h, U, V) in enumerate(primes):
        a, b = basis
        alpha = (U*a[0] + V*a[1]) % h
        beta  = (U*b[0] + V*b[1]) % h
        gen = congruence_lattice(alpha, beta, h)
        basis = compose(basis, gen)
        basis = hnf2(basis)
        if check_rooms:
            room = room_bfs(primes[:i+1])
            assert lattice_det(basis) == len(room), \
                ("prefix mismatch", [p[0] for p in primes[:i+1]], lattice_det(basis), len(room))
    return basis

# ---------- per-prime data on the room ----------
def prime_room_data(base, palette, Rrep, Rpts):
    """for each palette prime j (not necessarily in base): (kappa_j, g_j)."""
    Bb = core_lattice(base)
    d = lattice_det(Bb)
    assert d == len(Rpts), ("lattice index %d != room %d" % (d, len(Rpts)))
    out = {}
    for (q, h, U, V) in palette:
        a1 = (U*Bb[0][0] + V*Bb[0][1]) % h
        a2 = (U*Bb[1][0] + V*Bb[1][1]) % h
        gg = gcd(gcd(h, a1), a2)
        kappa = h // gg
        out[q] = (kappa, gg, h)
    return out, Bb

def vvals(base_extra, Rrep, Rpts):
    """v_j(x) = U_j k + V_j l mod h_j for each room point (from BFS reps)."""
    out = {}
    for (q, h, U, V) in base_extra:
        arr = np.array([(U*k + V*l) % h for (k, l) in (Rrep[x] for x in Rpts)], dtype=np.int64)
        out[q] = arr
    return out

# ---------- fine max coverage MILP ----------
def max_cover_milp(fine, vdata, Rpts, hmap, time_limit=600):
    """max over fine target assignments of #covered room points. Returns (maxU, msg, optimal)."""
    idx = {q: i for i, q in enumerate(fine)}
    # variables: y[i, c] for i-th fine prime, c in 0..h_i-1; z[x] for x
    ny = sum(hmap[q] for q in fine)
    nz = len(Rpts)
    nvar = ny + nz
    yoff = {}
    o = 0
    for q in fine:
        yoff[q] = o; o += hmap[q]
    zoff = o
    c = np.zeros(nvar); c[zoff:] = -1.0
    rows, cols, vals, lo, hi = [], [], [], [], []
    r = 0
    for q in fine:   # sum_c y[i,c] = 1
        for cc in range(hmap[q]):
            rows.append(r); cols.append(yoff[q] + cc); vals.append(1.0)
        lo.append(1.0); hi.append(1.0); r += 1
    for xi in range(nz):   # z[x] <= sum_i y[i, v_i(x)]
        rows.append(r); cols.append(zoff + xi); vals.append(1.0)
        for q in fine:
            rows.append(r); cols.append(yoff[q] + int(vdata[q][xi])); vals.append(-1.0)
        lo.append(-np.inf); hi.append(0.0); r += 1
    A = sp.csr_matrix((vals, (rows, cols)), shape=(r, nvar))
    lb = np.zeros(nvar); ub = np.ones(nvar)
    integrality = np.ones(nvar)
    res = milp(c=c, constraints=LinearConstraint(A, lo, hi),
               integrality=integrality, bounds=Bounds(lb, ub),
               options=dict(time_limit=time_limit))
    optimal = (res.status == 0)
    if res.x is None:
        return None, res.message, optimal
    return int(round(res.x[zoff:].sum())), res.message, optimal

# ---------- full per-point MILP (fine + coarse), feasibility ----------
def full_point_milp(fine, coarse, kmap, gmap, hmap, vdata, vgdata, Rpts, time_limit=300):
    """Feasibility of: for all x: sum_fine [v_i(x)=c_i] + sum_coarse [vg_j(x)=cj mod g_j]/kappa_j >= 1."""
    ny = sum(hmap[q] for q in fine)
    nw = sum(gmap[q] for q in coarse)
    nvar = ny + nw
    yoff = {}; o = 0
    for q in fine:
        yoff[q] = o; o += hmap[q]
    woff = {}
    for q in coarse:
        woff[q] = o; o += gmap[q]
    rows, cols, vals, lo, hi = [], [], [], [], []
    r = 0
    for q in fine:
        for cc in range(hmap[q]):
            rows.append(r); cols.append(yoff[q] + cc); vals.append(1.0)
        lo.append(1.0); hi.append(1.0); r += 1
    for q in coarse:
        for cc in range(gmap[q]):
            rows.append(r); cols.append(woff[q] + cc); vals.append(1.0)
        lo.append(1.0); hi.append(1.0); r += 1
    for xi in range(len(Rpts)):
        for q in fine:
            rows.append(r); cols.append(yoff[q] + int(vdata[q][xi])); vals.append(1.0)
        for q in coarse:
            rows.append(r); cols.append(woff[q] + int(vgdata[q][xi])); vals.append(1.0/kmap[q])
        lo.append(1.0); hi.append(np.inf); r += 1
    A = sp.csr_matrix((vals, (rows, cols)), shape=(r, nvar))
    lb = np.zeros(nvar); ub = np.ones(nvar)
    integrality = np.ones(nvar)
    cc = np.zeros(nvar)
    res = milp(c=cc, constraints=LinearConstraint(A, lo, hi),
               integrality=integrality, bounds=Bounds(lb, ub),
               options=dict(time_limit=time_limit))
    return res

# ---------- the analytical criterion ----------
def TC(M, coarse, kmap, gmap, Rsize, dmap=None):
    """Max fiber-fraction the coarse tail can carry over M missed room points.

    Coarse wall j covers #{x in R: v_j(x) = c_j mod g_j} room points; this is
    |R|*d_j/g_j when the target is in the image (d_j = gcd(U_j, V_j, g_j);
    image = d_j Z/g_j of size g_j/d_j) and 0 otherwise. Using |R|*d_j/g_j is
    an UPPER bound on any actual wall size — sound for the necessity direction
    (a larger presumed wall can only INCREASE presumed capacity, making the
    kill criterion HARDER — no false kills)."""
    t = Fraction(0)
    for q in coarse:
        d = dmap[q] if dmap else 1
        s = Fraction(Rsize * d, gmap[q])      # upper bound on coarse wall size
        t += Fraction(min(M, int(s)), kmap[q])
    return t

# =============================== DRIVER ===============================
def analyze_tier(N, base_qs, tag, do_full_milp=True, brute=False):
    print("\n" + "="*78)
    print(f"TIER N={N}   [tag {tag}]   base core C0 = {base_qs}")
    print("="*78)
    palN = banked_tier(N)
    bud = sum(Fraction(1, p[1]) for p in palN)
    print(f"exact palette: {len(palN)} primes; B = {bud} = {float(bud):.6f}; B-1 = {float(bud-1):.6f}")
    bmap = {p[0]: p for p in palN}
    assert all(q in bmap for q in base_qs), "base primes must be in palette"
    base = [bmap[q] for q in base_qs]
    Rrep = room_bfs(base)
    Rpts = list(Rrep.keys())
    Rn = len(Rpts)
    print(f"room |im(psi_C0)| = {Rn}")
    pdata, Bb = prime_room_data(base, palN, Rrep, Rpts)
    fine = [q for q in bmap if pdata[q][0] == 1]
    coarse = [q for q in bmap if pdata[q][0] > 1]
    kmap = {q: pdata[q][0] for q in bmap}
    gmap = {q: pdata[q][1] for q in bmap}
    hmap = {q: bmap[q][1] for q in bmap}
    # fine = base + closure; verify base subset of fine
    assert all(q in fine for q in base_qs)
    print(f"closure T0 (kappa=1, fine walls): {sorted(fine)}")
    print(f"coarse primes: {len(coarse)}")
    if len(fine) > len(base_qs):
        print(f"  closure beyond base: {sorted(set(fine)-set(base_qs))} with h = "
              f"{[hmap[q] for q in sorted(set(fine)-set(base_qs))]}")
    # v_j(x) arrays
    allext = [(q, hmap[q], bmap[q][2], bmap[q][3]) for q in bmap]
    vall = vvals(allext, Rrep, Rpts)
    vdata = {q: vall[q] for q in fine}
    vgdata = {q: (vall[q] % gmap[q]).astype(np.int64) for q in coarse}
    # image-hardening data: d_j = gcd(U_j, V_j, g_j) per coarse prime
    dmap = {}
    for q in coarse:
        q_, h_, U_, V_ = bmap[q]
        dmap[q] = gcd(gcd(U_, V_), gmap[q])
    # sanity: fine wall size (uniformity law — evidence print, non-fatal)
    for q in fine:
        if Rn % hmap[q] != 0:
            print(f"  WARNING: fine prime q={q} h={hmap[q]} does not divide |R|={Rn}")
    # EXACT max coverage by fine walls — inclusion-exclusion enumeration over
    # all target tuples. Fine walls are coordinate sets {x in R: x_i = c_i};
    # |union| = sum over nonempty subsets S of (-1)^{|S|+1} #{x: x_i = c_i for
    # all i in S}. Exact for any target tuple, uniform or not; no solver.
    import itertools as _it
    flist = sorted(fine)
    subsets = [S for r in range(1, len(flist) + 1)
               for S in _it.combinations(flist, r)]
    tables = {}
    for S in subsets:
        tbl = {}
        for xi in range(Rn):
            key = tuple(int(vdata[q][xi]) for q in S)
            tbl[key] = tbl.get(key, 0) + 1
        tables[S] = tbl
    for q in flist:
        cnts = {}
        for xi in range(Rn):
            v = int(vdata[q][xi]); cnts[v] = cnts.get(v, 0) + 1
        uni = (len(cnts) == hmap[q] and all(c == Rn // hmap[q] for c in cnts.values()))
        if not uni:
            print(f"  NOTE: coordinate of q={q} non-uniform on R (image size "
                  f"{len(cnts)} of h={hmap[q]}) — enumeration stays exact")
    maxU = -1; argt = None
    for c in _it.product(*[range(hmap[q]) for q in flist]):
        u = 0
        for S in subsets:
            term = tables[S].get(tuple(c[flist.index(q)] for q in S), 0)
            u += term if (len(S) % 2 == 1) else -term
        if u > maxU:
            maxU = u; argt = c
    print(f"fine max coverage maxU = {maxU} of {Rn}  (EXACT inclusion-exclusion "
          f"over {len(list(_it.product(*[range(hmap[q]) for q in flist])))} tuples; "
          f"argmin target tuple {argt})")
    Mmin = Rn - maxU
    print(f"M_min (exact min missed) = {Mmin}  = {float(Fraction(Mmin, Rn)):.6f} of the room")
    Bfine = sum(Fraction(1, hmap[q]) for q in fine)
    Btail = bud - Bfine
    print(f"B(fine) = {Bfine} = {float(Bfine):.6f};  B(tail) = {Btail} = {float(Btail):.6f}")
    tc = TC(Mmin, coarse, kmap, gmap, Rn, dmap=dmap)
    print(f"TC(M_min) = {tc} = {float(tc):.6f}   [room-units {float(tc)} of {Rn}]"
          f"  (image-hardened: d_j = gcd(U_j,V_j,g_j), d histogram "
          f"{dict(sorted(__import__('collections').Counter(dmap[q] for q in coarse).items()))})")
    verdict = "KILLED" if Mmin > tc else "NOT killed by this criterion"
    print(f"Criterion M_min > TC(M_min): {Mmin} > {float(tc):.4f} ?  -> {verdict}")
    if Mmin > tc:
        kf = Fraction(Mmin) / tc
        print(f"  kill factor = {kf} = {float(kf):.4f}")
    # kappa histogram
    from collections import Counter
    print("kappa histogram (coarse):", dict(Counter(kmap[q] for q in coarse)))
    if do_full_milp:
        print("[full per-point MILP, fine+coarse, feasibility ... ]")
        res = full_point_milp(fine, coarse, kmap, gmap, hmap, vdata, vgdata, Rpts)
        feas = (res.x is not None)
        print(f"  per-point MILP status: {res.status} ({res.message[:80]})")
        if not feas and 'optimization terminated successfully' not in str(res.message).lower():
            print("  -> per-point relaxation INFEASIBLE: TIER DEAD (universal)")
        elif feas:
            print("  -> per-point relaxation feasible (no conclusion); min slack info above")
    return dict(N=N, Rn=Rn, Mmin=Mmin, TC=tc, verdict=verdict, bud=bud,
                fine=fine, coarse=coarse, kmap=kmap, gmap=gmap, hmap=hmap)

if __name__ == "__main__":
    print("kill203room.py S107-3 exact-room kill engine")
    print(f"start {el():.1f}s")
    res27720 = analyze_tier(27720, [5, 7, 11, 13, 23], "re-verify banked T11 kill", do_full_milp=False)
    print(f"\n[elapsed {el():.1f}s]")
    res55440 = analyze_tier(55440, [5, 7, 11, 13, 23], "THE 55440 VERDICT", do_full_milp=False)
    print(f"\n[elapsed {el():.1f}s]")
