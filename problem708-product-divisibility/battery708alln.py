#!/usr/bin/env python3
"""battery708alln.py — R13-F2 — Erdos #708 product-divisibility — THE ALL-N LADDER LAW.

Lane: TO-PUBLISH/LAX/lane-06-ERDOS-708-product-divisibility/
Mission: g(n) >= n+1 for EVERY n >= 3. Banked rows cover n = 3..7; this battery
strikes ALL n >= 8 with the parametric obstruction family (the multi-pair engine):

  For a coprime prime pair (p, q):   A(n;p,q) = { x in [2, M] : p | x or q | x }
  M = M(n;p,q) = least M with floor(M/p)+floor(M/q)-floor(M/pq) = n
  (M is automatically a p-or-q multiple, so max(A) = M and |A| = n).
  I = { t+1, ..., t+M } with t by CRT — two branches:
    clone-p / shift-q  (M = 0 mod q): t = 0 (mod p^{Kp+1}), t = q-r (mod q^{Kq+2})
    clone-q / shift-p  (M = 0 mod p): t = p-r'(mod p^{Kp+2}), t = 0 (mod q^{Kq+1})
  and the 2-offset  t = c (mod 2^J),  J = floor(log_2 M)+2, c in [0, 2^J-M-1].
  Kp = floor(log_p M), Kq = floor(log_q M), r in [1, q-1], r' in [1, p-1].

Lemmas (proved in COMPLETE_PROOF_ALLN.md, verified numerically below):
  L1 clone      (t = 0 mod p^{Kp+1})   : p-multiples at s = 0 mod p, v_p(t+s)=v_p(s)
  L2 shiftclone (t = q-r mod q^{Kq+2}) : q-multiples at s = r mod q (count floor(M/q)),
                                          v_q(t+r+qj) = v_q(q(j+1))
  L3 forcing    : exact-supply axes (window supply = e_p) force ALL p-multiples
                  into every cover (sum over B <= sum over window = e_p).
  L4 count      : |F| = floor(M/p)+floor(M/q)-floor(M/pq) = |A| = n (r-constraint:
                  overlap class CRT(0 mod p, r mod q) > M mod pq, validated by len(F)).
  L5 2-gap      : v_2(t+s) = v_2(c+s); the tuning (pair, branch, r, c) is searched
                  so the n forced cells under-supply the 2-axis: sum_F v_2 < e_2.
  L6 exclusion  : any cover B >= F, |F| = n, B = F fails the 2-axis
                  => |B| >= n+1  =>  g(n) >= n+1.

Sections:
  A  banked regression rows (DP oracle): g(4)>=5, g(5)>=6, g(6)>=7, g(7)>=8
  B  periodic-law verification on the banked families (exact periods L)
  C  THE ALL-N OBSTRUCTION at n in {8..15, 20, 30, 50} — dual/triple method
  D  THE SWEEP: every n in [8, N] — structural certificate (multi-pair search)
Final marker: BATTERY708ALLN_ALL_GREEN
"""
import time, sys
from math import gcd, log

T0 = time.time()
def elapsed():
    return time.time() - T0
TLIMIT = 85.0

# ---------------- utilities ----------------
def primes_upto(n):
    sieve = bytearray(b'\x01') * (n + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b'\x00' * ((n - i * i) // i + 1)
    return [i for i in range(n + 1) if sieve[i]]

PR_SMALL = primes_upto(9000)    # for factoring A-elements and method A
PR_BIG = primes_upto(30000)    # for full trial division of window elements (method B)

def v2(x):
    return (x & -x).bit_length() - 1

def vp(x, p):
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v

def crt(pairs):
    R, M = 0, 1
    for r, m in pairs:
        assert gcd(M, m) == 1, (M, m)
        k = ((r - R) * pow(M, -1, m)) % m
        R += M * k
        M *= m
    return R % M, M

def kfloor(b, M):
    k, p = 0, 1
    while p * b <= M:
        p *= b
        k += 1
    return k

def factor_map(A, primes):
    d = {}
    for a in A:
        x = a
        for p in primes:
            if p * p > x:
                break
            while x % p == 0:
                d[p] = d.get(p, 0) + 1
                x //= p
        if x > 1:
            d[x] = d.get(x, 0) + 1
    return d

# ---------------- the pair engine ----------------
PAIRPRIMES = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
PAIRS = sorted([(p, q) for i, p in enumerate(PAIRPRIMES) for q in PAIRPRIMES[i + 1:]],
               key=lambda pq: -(pq[0] + pq[1] - 1) / (pq[0] * pq[1]))

def f_pair(M, p, q):
    return M // p + M // q - M // (p * q)

def M_of_n_pair(n, p, q):
    lo, hi = 1, n * p * q + q
    while lo < hi:
        mid = (lo + hi) // 2
        if f_pair(mid, p, q) >= n:
            hi = mid
        else:
            lo = mid + 1
    M = lo
    assert f_pair(M, p, q) == n and (M % p == 0 or M % q == 0)
    return M

def build_A(M, p, q):
    return [x for x in range(2, M + 1) if x % p == 0 or x % q == 0]

def forced_positions(M, p, q, clonep, r):
    if clonep:      # clone p, shift q
        P = set(s for s in range(1, M + 1) if s % p == 0)
        P |= set(s for s in range(1, M + 1) if s % q == r)
    else:           # clone q, shift p
        P = set(s for s in range(1, M + 1) if s % p == r)
        P |= set(s for s in range(1, M + 1) if s % q == 0)
    return sorted(P)

def build_t(M, p, q, clonep, r, c):
    Kp, Kq, J = kfloor(p, M), kfloor(q, M), kfloor(2, M) + 2
    if clonep:      # clone p, shift q  (needs M = 0 mod q)
        pairs = [(0, p ** (Kp + 1)), (q - r, q ** (Kq + 2)), (c, 2 ** J)]
    else:           # clone q, shift p  (needs M = 0 mod p)
        pairs = [(p - r, p ** (Kp + 2)), (0, q ** (Kq + 1)), (c, 2 ** J)]
    t, mod = crt(pairs)
    if t == 0:
        t = mod
    return t

def valid_shifts(M, p, q, n):
    """(clonep, r) with |F| == n — the L4 count identity, validated by length."""
    out = []
    if M % q == 0:
        for r in range(1, q):
            if len(forced_positions(M, p, q, True, r)) == n:
                out.append((True, r))
    if M % p == 0:
        for r in range(1, p):
            if len(forced_positions(M, p, q, False, r)) == n:
                out.append((False, r))
    return out

# ---------------- method A: structural certificate ----------------
def certificate(n, pair, clonep, r, c, M=None, A=None, dem=None):
    p, q = pair
    if M is None:
        M = M_of_n_pair(n, p, q)
    if A is None:
        A = build_A(M, p, q)
    if dem is None:
        dem = factor_map(A, PR_SMALL)
    t = build_t(M, p, q, clonep, r, c)
    W = list(range(t + 1, t + M + 1))
    ep, eq = dem.get(p, 0), dem.get(q, 0)
    sp = sum(vp(x, p) for x in W)
    sq = sum(vp(x, q) for x in W)
    F = [x for x in W if x % p == 0 or x % q == 0]
    deficits = {}
    for pr in dem:
        e_pr = dem[pr]
        f_pr = sum(vp(x, pr) for x in F)
        if e_pr - f_pr >= 1:
            deficits[pr] = e_pr - f_pr
    ok = (sp == ep and sq == eq and len(F) == n and bool(deficits))
    return dict(n=n, M=M, A=A, dem=dem, t=t, W=W, F=F, pair=pair,
                clonep=clonep, r=r, c=c, sp=sp, ep=ep, sq=sq, eq=eq,
                e2=dem.get(2, 0), F2=sum(vp(x, 2) for x in F),
                deficits=deficits, ok=ok)

def search_row(n, cmax_q=12, cmax_e=96, pairs=None):
    """Search (pair, branch, r, c) with a 2-gap >= 1 (sum_F v2 < e2)."""
    if pairs is None:
        pairs = PAIRS
    # quick pass over all pairs, then extended c range
    for cmax in (cmax_q, cmax_e):
        for pair in pairs:
            p, qq = pair
            M = M_of_n_pair(n, p, qq)
            J = kfloor(2, M) + 2
            cmax_eff = min(cmax, (1 << J) - M - 1)
            A = build_A(M, p, qq)
            e2 = 0
            for a in A:
                e2 += v2(a)
            for clonep, r in valid_shifts(M, p, qq, n):
                P = forced_positions(M, p, qq, clonep, r)
                for c in range(0, cmax_eff + 1):
                    tot = 0
                    for s in P:
                        tot += v2(c + s)
                    if e2 - tot >= 1:
                        return (pair, clonep, r, c), M
    return None, None

# ---------------- method B: full trial-division recheck ----------------
def methodB(cert):
    t, M, A = cert['t'], cert['M'], cert['A']
    W = list(range(t + 1, t + M + 1))
    assert PR_BIG[-1] * PR_BIG[-1] > t + M, "method B prime table too small"
    fac = {}
    for x in W:
        f = {}
        y = x
        for pr in PR_BIG:
            if pr * pr > y:
                break
            while y % pr == 0:
                f[pr] = f.get(pr, 0) + 1
                y //= pr
        if y > 1:
            f[y] = f.get(y, 0) + 1
        fac[x] = f
    demB = factor_map(A, PR_BIG)
    p, q = cert['pair']
    sp = sum(fac[x].get(p, 0) for x in W)
    sq = sum(fac[x].get(q, 0) for x in W)
    F = [x for x in W if fac[x].get(p, 0) or fac[x].get(q, 0)]
    deficits = {}
    for pr in demB:
        e_pr = demB[pr]
        f_pr = sum(fac[x].get(pr, 0) for x in F)
        if e_pr - f_pr >= 1:
            deficits[pr] = e_pr - f_pr
    ok = (sp == demB.get(p, 0) and sq == demB.get(q, 0)
          and len(F) == cert['n'] and bool(deficits))
    return ok, dict(sp=sp, sq=sq, lenF=len(F), deficits=deficits)

# ---------------- method C: witness by big-int product division ----------------
def greedy_witness(cert):
    A, dem, t, M = cert['A'], cert['dem'], cert['t'], cert['M']
    supp = sorted(dem)
    W = list(range(t + 1, t + M + 1))
    F = cert['F']
    B = set(F)
    res = {}
    for pr in supp:
        res[pr] = dem[pr] - sum(vp(x, pr) for x in F)
    steps = 0
    while any(v > 0 for v in res.values()) and steps < 3 * M:
        best, bestsc = None, -1.0
        for x in W:
            if x in B:
                continue
            sc = 0.0
            for pr in supp:
                if res[pr] > 0:
                    sc += min(vp(x, pr), res[pr]) * log(pr)
            if sc > bestsc:
                bestsc, best = sc, x
        if best is None or bestsc <= 0:
            return None
        B.add(best)
        steps += 1
        for pr in supp:
            if res[pr] > 0:
                res[pr] -= vp(best, pr)
    if all(v <= 0 for v in res.values()):
        Bl = sorted(B)
        PA = 1
        for a in A:
            PA *= a
        PB = 1
        for b in Bl:
            PB *= b
        if PB % PA == 0:
            return Bl
    return None

# ---------------- method D: exact DP oracle ----------------
def minB_dp(A, t, dem=None):
    if dem is None:
        dem = factor_map(A, PR_SMALL)
    supp = sorted(dem)
    M = max(A)
    full = tuple(dem[p] for p in supp)
    zero = tuple(0 for _ in supp)
    states = {zero: 0}
    for x in range(t + 1, t + M + 1):
        vec = tuple(min(vp(x, p), dem[p]) for p in supp)
        if not any(vec):
            continue
        new = dict(states)
        for st, cnt in states.items():
            ns = tuple(min(a + b, f) for a, b, f in zip(st, vec, full))
            if new.get(ns, 1 << 30) > cnt + 1:
                new[ns] = cnt + 1
        states = new
    return states.get(full)

# ---------------- battery ----------------
def main():
    print("BATTERY708ALLN — R13-F2 — Erdos #708 — THE ALL-N LADDER LAW (g(n) >= n+1)")
    print("lane: TO-PUBLISH/LAX/lane-06-ERDOS-708-product-divisibility/")
    print("family: A(n;p,q) = {x <= M : p|x or q|x}, M(n;p,q) least M with f=n;")
    print("        window I = {t+1..t+M}, t = CRT(clone/shift/2-offset); L1-L6 below.")
    print()
    ALLGREEN = True

    # ---- Section A: banked regression rows ----
    print("== SECTION A: banked regression rows (DP oracle) ==")
    rowsA = [([10, 12, 15, 20], 50, 5), ([5, 10, 12, 15, 20], 50, 6),
             ([5, 6, 9, 10, 12, 15], 54, 7), ([3, 5, 6, 9, 10, 12, 15], 54, 8)]
    secA = True
    for A, t, expect in rowsA:
        got = minB_dp(A, t)
        ok = (got == expect)
        secA &= ok
        print("  A=%s t=%d -> minB=%d (banked %d) %s" % (A, t, got, expect,
              "GREEN" if ok else "RED"))
    ALLGREEN &= secA
    print("  SECTION A: %s" % ("GREEN" if secA else "RED"))
    print()

    # ---- Section B: periodic-law verification on banked families ----
    print("== SECTION B: periodic laws f(t)=f(t+L) on the banked families ==")
    perB = [([5, 10, 12, 15, 20], [50, 50 + 180000, 50 + 360000], 6),
            ([10, 12, 15, 20], [50, 50 + 36000, 50 + 72000], 5),
            ([5, 6, 9, 10, 12, 15], [54, 54 + 486000, 54 + 972000], 7)]
    secB = True
    for A, ts, hard in perB:
        vals = [minB_dp(A, t) for t in ts]
        ok = all(v == hard for v in vals)
        secB &= ok
        print("  A=%s: minB at %s = %s (hard %d) %s"
              % (A, ts, vals, hard, "GREEN" if ok else "RED"))
    ALLGREEN &= secB
    print("  SECTION B: %s" % ("GREEN" if secB else "RED"))
    print()

    # ---- Section C: THE ALL-N OBSTRUCTION at targets ----
    print("== SECTION C: THE ALL-N OBSTRUCTION (targets n in {8..15, 20, 30, 50}) ==")
    targets = [8, 9, 10, 11, 12, 13, 14, 15, 20, 30, 50]
    secC = True
    for n in targets:
        combo, M = search_row(n)
        if combo is None:
            print("  n=%d: NO TUNING FOUND — RED" % n)
            secC = False
            continue
        pair, clonep, r, c = combo
        cert = certificate(n, pair, clonep, r, c)
        okA = cert['ok']
        okB, binfo = methodB(cert)
        wit = greedy_witness(cert)
        okC = wit is not None
        dp = None
        if cert['M'] <= 60:
            dp = minB_dp(cert['A'], cert['t'])
        br = ("clone-%d/shift-%d" % (pair[0], pair[1])) if clonep else \
             ("clone-%d/shift-%d" % (pair[1], pair[0]))
        line = ("  n=%2d M=%3d %s r=%d c=%2d t=%d | F=%d e%s=%d/s=%d e%s=%d/s=%d "
               "2gap=%d defs=%s | A:%s B:%s wit:%d" %
               (n, cert['M'], br, r, c, cert['t'], len(cert['F']),
                'p', cert['ep'], cert['sp'], 'q', cert['eq'], cert['sq'],
                cert['e2'] - cert['F2'], sorted(cert['deficits'].items()),
                "GREEN" if okA else "RED", "GREEN" if okB else "RED",
                len(wit) if wit else -1))
        if dp is not None:
            line += " dp=%d" % dp
        row_ok = okA and okB and okC and (dp is None or dp >= n + 1)
        secC &= row_ok
        print(line + ("  %s" % ("GREEN" if row_ok else "RED")))
    ALLGREEN &= secC
    print("  SECTION C: %s" % ("GREEN" if secC else "RED"))
    print()

    # ---- Section D: THE SWEEP (structural certificate, every n) ----
    print("== SECTION D: THE SWEEP — structural certificate for every n in [8, N] ==")
    n, swept, fails = 8, 0, []
    while elapsed() < TLIMIT - 15 and n <= 2000:
        combo, M = search_row(n)
        if combo is None:
            fails.append(n)
            n += 1
            continue
        pair, clonep, r, c = combo
        cert = certificate(n, pair, clonep, r, c)
        if not cert['ok']:
            fails.append(n)
        else:
            swept += 1
        n += 1
    print("  swept n in [8, %d]: %d certified rows, %d failures %s"
          % (n - 1, swept, len(fails), fails if fails else "(none)"))
    secD = (len(fails) == 0)
    ALLGREEN &= secD
    print("  SECTION D: %s" % ("GREEN" if secD else "RED"))
    print()
    print("elapsed: %.1fs" % elapsed())
    print("FINAL MARKER: %s" % ("BATTERY708ALLN_ALL_GREEN" if ALLGREEN else
                                "BATTERY708ALLN_FAILURES_PRESENT"))
    return 0 if ALLGREEN else 1

if __name__ == "__main__":
    sys.exit(main())
