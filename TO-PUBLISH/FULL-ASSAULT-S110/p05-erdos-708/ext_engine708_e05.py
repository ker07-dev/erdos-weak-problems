#!/usr/bin/env python3
# E-05 ENGINE EXTENSION: the n=16 row (first hit clone-7/shift-5, r=3, c=12,
# M=50 per strategist_calib sweep) — the row just beyond battery A's n<=15 DP
# band, run through the SAME triple method: structural certificate transport,
# periodic DP oracle (t, t+L, t+2L), exact witness division.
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
        a, m = a + m * t, m * m2
    return a % m

def f_pq(M, p, q):
    return M // p + M // q - M // (p * q)

def build_M(n, p, q):
    lo, hi = 1, 8 * n * p * q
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
    Kp, Kq = logf(M, p), logf(M, q)
    J = (M.bit_length() - 1) + 2
    if branch == 'A':
        assert M % q == 0
        rs = [(0, p ** (Kp + 1)), (q - r, q ** (Kq + 2)), (c, 2 ** J)]
    else:
        assert M % p == 0
        rs = [(p - r, p ** (Kp + 2)), (0, q ** (Kq + 1)), (c, 2 ** J)]
    assert 1 <= r <= q - 1
    assert 0 <= c and c + M < 2 ** J
    return crt(rs)

def axes_of(A):
    ps = set()
    for a in A:
        for p in range(2, a + 1):
            if a % p == 0:
                ps.add(p)
    return sorted(ps)

def certify(A, t, p, q):
    M = max(A)
    W = range(t + 1, t + M + 1)
    sp = sum(vp(p, x) for x in W)
    sq = sum(vp(q, x) for x in W)
    ep = sum(vp(p, a) for a in A)
    eq = sum(vp(q, a) for a in A)
    F = [x for x in W if x % p == 0 or x % q == 0]
    f2 = sum(vp(2, x) for x in F)
    e2 = sum(vp(2, a) for a in A)
    return sp == ep and sq == eq and len(F) == len(A) and f2 < e2

def tree_prod(lst):
    r = 1
    for x in lst:
        r *= x
    return r

def witness_at(A, t, p, q):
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
            return None
        B.append(best)
        for i in range(len(ax)):
            have[i] += vecs[best][i]
    return sorted(B)

def minB_dp(A, t):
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
    e2 = sum(vp(2, a) for a in A)
    ep = sum(vp(p, a) for a in A)
    eq = sum(vp(q, a) for a in A)
    return 2 ** (e2 + 1) * p ** (ep + 1) * q ** (eq + 1)

def main():
    out = []
    P = out.append
    allgreen = True
    n, pc, qs, r, c = 16, 7, 5, 3, 12
    M = build_M(n, pc, qs)
    A = build_A(M, pc, qs)
    P(f"== E-05 EXTENSION: n={n} row (clone-{pc}/shift-{qs}, r={r}, c={c}) ==")
    P(f"  M={M} |A|={len(A)} (want {n}) axes={axes_of(A)}")
    allgreen &= (len(A) == n)
    t = build_t(pc, qs, 'A', r, c, M)
    P(f"  CRT t = {t}")
    ok0 = certify(A, t, pc, qs)
    L = kernel_period(A, pc, qs)
    okL = certify(A, t + L, pc, qs)
    ok2L = certify(A, t + 2 * L, pc, qs)
    P(f"  cert@t {'GREEN' if ok0 else 'RED'} | cert@t+L {'GREEN' if okL else 'RED'} "
      f"| cert@t+2L {'GREEN' if ok2L else 'RED'} | L={L}")
    allgreen &= ok0 and okL and ok2L
    d0, d1, d2 = minB_dp(A, t), minB_dp(A, t + L), minB_dp(A, t + 2 * L)
    g = (d0 == d1 == d2 == n + 1)
    allgreen &= g
    P(f"  DP minB @t/@t+L/@t+2L = {d0}/{d1}/{d2} (want {n+1}/{n+1}/{n+1}) "
      f"-> {'GREEN' if g else 'RED'}")
    Bw = witness_at(A, t + L, pc, qs)
    if Bw is None:
        wok = False
        wl = -1
    else:
        wok = tree_prod(Bw) % tree_prod(A) == 0 and len(Bw) == n + 1
        wl = len(Bw)
    allgreen &= wok
    P(f"  witness@t+L len={wl} exact-division {'GREEN' if wok else 'RED'}")
    P("== EXT708_E05_" + ("ALL_GREEN" if allgreen else "RED") + " ==")
    print("\n".join(out))

if __name__ == "__main__":
    main()
