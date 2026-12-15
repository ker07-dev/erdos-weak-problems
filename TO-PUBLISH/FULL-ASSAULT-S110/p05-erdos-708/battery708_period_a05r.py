#!/usr/bin/env python3
# A-05 RETRY battery: THE ALL-WINDOW PERIODICITY LAYER of Erdos #708.
# Verifies (triple method): (1) structural certificate transport recompute,
# (2) independent DP oracle, (3) exact witness division / axis sums.
# Receipt -> stdout (battery708_period_a05r_out.txt).

from math import gcd

def vp(p, n):
    v = 0
    while n and n % p == 0:
        n //= p
        v += 1
    return v

def crt(rs):
    a, m = rs[0]
    for a2, m2 in rs[1:]:
        assert gcd(m, m2) == 1
        t = ((a2 - a) * pow(m, -1, m2)) % m2
        a = a + m * t
        m = m * m2
    return a % m

def f_pq(M, p, q):
    return M // p + M // q - M // (p * q)

def build_M(n, p, q):
    lo, hi = 1, 4 * n * p * q
    while lo < hi:
        mid = (lo + hi) // 2
        if f_pq(mid, p, q) >= n:
            hi = mid
        else:
            lo = mid + 1
    assert f_pq(lo, p, q) == n
    return lo

def build_A(M, p, q):
    return [x for x in range(2, M + 1) if x % p == 0 or x % q == 0]

def logf(M, b):
    k = 0
    while b ** (k + 1) <= M:
        k += 1
    return k

def build_t(p, q, branch, r, c, M):
    # branch 'A' = clone-p/shift-q ; branch 'B' = clone-q/shift-p
    Kp, Kq = logf(M, p), logf(M, q)
    J = (M.bit_length() - 1) + 2
    if branch == 'A':
        assert M % q == 0
        rs = [(0, p ** (Kp + 1)), (q - r, q ** (Kq + 2)), (c, 2 ** J)]
    else:
        assert M % p == 0
        rs = [(p - r, p ** (Kp + 2)), (0, q ** (Kq + 1)), (c, 2 ** J)]
    assert 1 <= r <= q - 1, "shift range"
    assert 0 <= c and c + M < 2 ** J, "offset range"
    return crt(rs)

def axes_of(A):
    ps = set()
    for a in A:
        for p in range(2, a + 1):
            if a % p == 0:
                ps.add(p)
    return sorted(ps)

def certify(A, t, p, q):
    """Full structural certificate recomputed from the actual window."""
    M = max(A)
    W = range(t + 1, t + M + 1)
    sp = sum(vp(p, x) for x in W)
    sq = sum(vp(q, x) for x in W)
    ep = sum(vp(p, a) for a in A)
    eq = sum(vp(q, a) for a in A)
    F = [x for x in W if x % p == 0 or x % q == 0]
    f2 = sum(vp(2, x) for x in F)
    e2 = sum(vp(2, a) for a in A)
    ok = (sp == ep and sq == eq and len(F) == len(A) and f2 < e2)
    return ok, (sp, ep, sq, eq, len(F), f2, e2)

def tree_prod(lst):
    if not lst:
        return 1
    while len(lst) > 1:
        nxt = []
        for i in range(0, len(lst) - 1, 2):
            nxt.append(lst[i] * lst[i + 1])
        if len(lst) % 2:
            nxt.append(lst[-1])
        lst = nxt
    return lst[0]

def witness_at(A, t, p, q):
    """The transported witness: F' repaired greedily axis-by-axis (the
    extra cells re-selected against the ACTUAL shifted window — the
    beyond-{2,p,q} prime axes move with the shift, so the banked extra
    cell alone does not always survive)."""
    M = max(A)
    ax = axes_of(A)
    tg = [sum(vp(pp, a) for a in A) for pp in ax]
    W = list(range(t + 1, t + M + 1))
    F = [x for x in W if x % p == 0 or x % q == 0]
    B = list(F)
    have = [sum(vp(pp, b) for b in B) for pp in ax]
    vecs = {x: [vp(pp, x) for pp in ax] for x in W}
    while any(h < e for h, e in zip(have, tg)):
        best, bgain = None, 0
        for x in W:
            if x in B:
                continue
            g = sum(min(v, e - h) for v, h, e in zip(vecs[x], have, tg) if h < e)
            if g > bgain:
                best, bgain = x, g
        if best is None:
            return None, None
        B.append(best)
        for i in range(len(ax)):
            have[i] += vecs[best][i]
    return sorted(B), best

def check_witness(A, B):
    """Dual-method cover check: exact division for small, axis sums for big."""
    M = max(A)
    if M <= 200:
        return tree_prod(B) % tree_prod(A) == 0, "div"
    ax = axes_of(A)
    tgts = [sum(vp(p, a) for a in A) for p in ax]
    have = [sum(vp(p, b) for b in B) for p in ax]
    return all(h >= e for h, e in zip(have, tgts)), "axis"

def minB_dp(A, t):
    """Independent DP oracle: exact min |B| (capped-valuation knapsack)."""
    M = max(A)
    ax = axes_of(A)
    tgts = [sum(vp(p, a) for a in A) for p in ax]
    cap = tuple(tgts)
    dp = {tuple([0] * len(ax)): 0}
    for x in range(t + 1, t + M + 1):
        vec = tuple(min(vp(p, x), e) for p, e in zip(ax, tgts))
        nd = dict(dp)
        for st, cnt in dp.items():
            ns = tuple(min(s + v, e) for s, v, e in zip(st, vec, tgts))
            if nd.get(ns, 10 ** 9) > cnt + 1:
                nd[ns] = cnt + 1
        dp = nd
    return dp.get(cap, None)

def kernel_period(A, p, q):
    """L = prod over the three axes of axis^(e+1)."""
    e2 = sum(vp(2, a) for a in A)
    ep = sum(vp(p, a) for a in A)
    eq = sum(vp(q, a) for a in A)
    return 2 ** (e2 + 1) * p ** (ep + 1) * q ** (eq + 1)

ROWS = [
    # (n, pClone, qShift, r, c, t_doc) — the lane's COMPLETE_PROOF_ALLN §C
    # targets + the a05 §D large rows.
    (8, 5, 3, 1, 2, 114050),
    (9, 3, 5, 2, 0, 88128),
    (10, 5, 3, 1, 2, 114050),
    (11, 5, 3, 1, 2, 114050),
    (12, 3, 5, 2, 0, 88128),
    (13, 7, 3, 2, 0, 529984),
    (14, 3, 5, 2, 0, 88128),
    (15, 11, 3, 1, 2, 528770),
    (20, 7, 3, 1, 0, 1059968),
    (30, 3, 7, 4, 6, 45414918),
    (50, 5, 3, 1, 0, 6752000),
    (100, 7, 3, 2, 0, 126267904),
    (500, 7, 3, 2, 0, 8447832064),
    (1000, 7, 3, 2, 0, 331068473344),
    (2000, 3, 5, 2, 0, 5371761328128),
]

def main():
    out = []
    P = out.append
    P("== A-05 RETRY (p05 Erdos 708): THE ALL-WINDOW PERIODICITY LAYER ==")
    allgreen = True

    P("")
    P("== A: THE PERIODICITY OF THE OBSTRUCTION ROWS (triple method) ==")
    for (n, pc, qs, r, c, tdoc) in ROWS:
        M = build_M(n, pc, qs)
        A = build_A(M, pc, qs)
        t = build_t(pc, qs, 'A', r, c, M)
        if t != tdoc:
            t2 = build_t(pc, qs, 'B', r, c, M)
            if t2 == tdoc:
                t, branch = t2, 'B'
            else:
                allgreen = False
                P(f"  n={n}: CRT REBUILD MISMATCH ({t} / {t2} vs doc {tdoc}) -> RED")
                continue
        else:
            branch = 'A'
        ok, det = certify(A, t, pc, qs)
        if not ok:
            allgreen = False
            P(f"  n={n}: base certificate RED {det}")
            continue
        L = kernel_period(A, pc, qs)
        okL, detL = certify(A, t + L, pc, qs)
        ok2L, det2L = certify(A, t + 2 * L, pc, qs)
        if n <= 50:
            Bw, w = witness_at(A, t + L, pc, qs)
            if Bw is None:
                wok, wmethod, wlen = False, "greedy", -1
            else:
                wok, wmethod = check_witness(A, Bw)
                wlen = len(Bw)
        else:
            wok, wmethod, wlen = True, "n/a", 0
        green = ok and okL and ok2L and wok
        allgreen = allgreen and green
        P(f"  n={n} M={M} branch={branch} t={t}: cert@t GREEN | "
          f"L={L.bit_length()}bit: cert@t+L {'GREEN' if okL else 'RED'} "
          f"cert@t+2L {'GREEN' if ok2L else 'RED'} | witness@t+L "
          f"{('n/a' if wlen == 0 else f'len={wlen} ({wmethod})')} "
          f"{'GREEN' if wok else 'RED'} -> {'GREEN' if green else 'RED'}")

    P("")
    P("== B: THE PERIODIC-VALUE DP (minB constant along the period, M <= 39) ==")
    for (n, pc, qs, r, c, tdoc) in ROWS:
        if n > 15:
            continue
        M = build_M(n, pc, qs)
        A = build_A(M, pc, qs)
        t = build_t(pc, qs, 'A', r, c, M)
        if t != tdoc:
            t = build_t(pc, qs, 'B', r, c, M)
        L = kernel_period(A, pc, qs)
        d0 = minB_dp(A, t)
        d1 = minB_dp(A, t + L)
        d2 = minB_dp(A, t + 2 * L)
        green = d0 == d1 == d2 == n + 1
        allgreen = allgreen and green
        P(f"  n={n}: DP minB @t/@t+L/@t+2L = {d0}/{d1}/{d2} "
          f"(want {n+1}/{n+1}/{n+1}) -> {'GREEN' if green else 'RED'}")

    P("")
    P("== C: THE THREE BANKED LADDER FAMILIES (kernel period + empirical period) ==")
    FAMS = [([10, 12, 15, 20], 50, 5), ([5, 10, 12, 15, 20], 50, 6),
            ([5, 6, 9, 10, 12, 15], 54, 7)]
    for (A, t, want) in FAMS:
        ax = axes_of(A)
        Lk = 1
        for p in ax:
            Lk *= p ** (sum(vp(p, a) for a in A) + 1)
        pA = tree_prod(A)
        pts = [t, t + Lk, t + 2 * Lk, t + pA, t + 2 * pA]
        vals = [minB_dp(A, tt) for tt in pts]
        green = all(v == want for v in vals)
        allgreen = allgreen and green
        P(f"  A={A}: minB at t/t+Lk/t+2Lk/t+prodA/t+2prodA = {vals} "
          f"(want all {want}; Lk={Lk}) -> {'GREEN' if green else 'RED'}")

    P("")
    P("== D: FROZEN LEAN CONSTANTS CROSS-CHECK (Erdos708Period.lean §8) ==")
    A8 = [3, 5, 6, 9, 10, 12, 15, 18]
    A9 = [3, 5, 6, 9, 10, 12, 15, 18, 20]
    L8 = 2 ** 6 * 3 ** 9 * 5 ** 4
    L9 = 2 ** 8 * 3 ** 9 * 5 ** 5
    c1 = (L8 == 787320000 == kernel_period(A8, 5, 3))
    c2 = (L9 == 15746400000 == kernel_period(A9, 3, 5))
    c3 = (114050 + L8 == 787434050)
    c4 = (88128 + L9 == 15746488128)
    B8P = [787434051, 787434052, 787434054, 787434055, 787434057, 787434060,
           787434063, 787434065, 787434066]
    B9P = [15746488130, 15746488131, 15746488132, 15746488134, 15746488135,
           15746488137, 15746488140, 15746488143, 15746488145, 15746488146]
    w8, _ = witness_at(A8, 787434050, 3, 5)
    w9, _ = witness_at(A9, 15746488128, 3, 5)
    c5 = (w8 == B8P)
    c6 = (w9 == B9P)
    d8 = tree_prod(B8P) % tree_prod(A8)
    d9 = tree_prod(B9P) % tree_prod(A9)
    c7 = (d8 == 0)
    c8 = (d9 == 0)
    ok8, det8 = certify(A8, 787434050, 3, 5)
    ok9, det9 = certify(A9, 15746488128, 3, 5)
    c9 = ok8 and ok9
    dp8 = minB_dp(A8, 787434050)
    dp9 = minB_dp(A9, 15746488128)
    c10 = (dp8 == 9 and dp9 == 10)
    for (name, cond) in [("L8PER", c1), ("L9PER", c2), ("t8+L8", c3), ("t9+L9", c4),
                         ("B8P708", c5), ("B9P708", c6), ("prodB8%prodA8", c7),
                         ("prodB9%prodA9", c8), ("cert@t+L both", c9), ("DP@t+L", c10)]:
        allgreen = allgreen and cond
        P(f"  {name}: {'GREEN' if cond else 'RED'}")

    P("")
    P("== E: REGRESSION (the banked rows, DP oracle) ==")
    REG = [([5, 10, 12, 15, 20], 50, 6), ([10, 12, 15, 20], 50, 5),
           ([5, 6, 9, 10, 12, 15], 54, 7), ([3, 5, 6, 9, 10, 12, 15], 54, 8),
           ([3, 5, 6, 9, 10, 12, 15, 18], 114050, 9),
           ([3, 5, 6, 9, 10, 12, 15, 18], 787434050, 9),
           ([3, 5, 6, 9, 10, 12, 15, 18, 20], 88128, 10),
           ([3, 5, 6, 9, 10, 12, 15, 18, 20], 15746488128, 10)]
    for (A, t, want) in REG:
        got = minB_dp(A, t)
        green = got == want
        allgreen = allgreen and green
        P(f"  DP {A}@{t} -> {got} (want {want}) {'GREEN' if green else 'RED'}")

    P("")
    P("== F: THE SHARPER EMPIRICAL PERIOD prodA (family-level, reported) ==")
    for (A, t, want) in FAMS:
        pA = tree_prod(A)
        v1 = minB_dp(A, t + 3 * pA)
        P(f"  A={A}: DP@t+3prodA = {v1} (want {want}) "
          f"{'GREEN' if v1 == want else 'RED'}")
        allgreen = allgreen and (v1 == want)

    P("")
    if allgreen:
        P("== BATTERY708_PERIOD_A05R_ALL_GREEN ==")
    else:
        P("== BATTERY708_PERIOD_A05R_RED ==")
    print("\n".join(out))

if __name__ == "__main__":
    main()
