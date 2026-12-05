#!/usr/bin/env python3
"""#708 T3: THE g(5) MASTER ENGINE — hunt + census + dual-method verification.

Problem (corpus #708, Erdos $100, the lane's exact SUBMISSION.md formulation):
  g(n) = min g such that for ANY A (|A|=n, A subset [2,inf)) and ANY interval I
  of max(A) consecutive integers, exists B subset I, |B|=g, prod(A) | prod(B).
  Known ladder: g(2)=2, g(3)=4 (ErSu59); g(4) box-master closed (kernel62).

This engine computes, for fixed 5-set A and window start t (I = {t+1,..,t+M},
M = max(A)), the EXACT min |B| over distinct elements of I with prod(A)|prod(B):
  METHOD 1 (primary, the oracle): exponent-vector demand DP over take/skip
    states — each window element used at most once, exact subset semantics.
  METHOD 2 (dual): itertools.combinations brute force with exact big-int
    products (independent route, cross-validation).

THE NEW REGIME (the t > 40 frontier, discovered in g4_widet_ckpt.json and
brute-verified this round): the hard windows MOVE OUT with max(A) — the
g(4) box (t <= 40) undershoots the true value. Rows:
  A=[10,12,15,20] t=50: minB = 5   (g(4) >= 5, UNBOXED)
  A=[5,10,12,15,20] t=50: minB = 6 (g(5) >= 6, THE KILL OF THIS ROUND)

Modes:
  selftest        : regression vs banked rows (incl. the new t=50 regime) +
                    DP-vs-brute sub-box + boundary laws.
  deepscan A T1 T2: single-A DP scan over t in [T1..T2] (the periodic law).
  probe BIG       : adversarial 5-set families over t = 1..BIG (hunt >= 7).
  census M1 M2 T  : ALL 5-subsets A of [2..M2] with max(A) = M in [M1..M2],
                    windows t = 1..T, worst per A; checkpoint per M block
                    (g5_census_ckpt.json — resume, never restart).

House law compliance: foreground chunks only, checkpoints after every chunk,
absolute paths always, scripts <= ~8 min.
"""
import sys, json, os, time
from itertools import combinations

try:
    import gmpy2
except ImportError:
    gmpy2 = None

sys.set_int_max_str_digits(100000)

HERE = os.path.dirname(os.path.abspath(__file__))
CKPT = os.path.join(HERE, "g5_census_ckpt.json")


# ---------------------------------------------------------------- factorize
def factorize(n):
    """Trial division with a small wheel; exact dict p -> e."""
    fac = {}
    if n < 2:
        return fac
    d = 2
    while d * d <= n:
        while n % d == 0:
            fac[d] = fac.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        fac[n] = fac.get(n, 0) + 1
    return fac


def prod(lst):
    r = 1
    for x in lst:
        r *= x
    return r


# ---------------------------------------------------------------- method 1
FCACHE = {}


def window_factors(M, t):
    key = (M, t)
    if key not in FCACHE:
        lo, hi = t + 1, t + M
        FCACHE[key] = [factorize(b) for b in range(lo, hi + 1)]
    return FCACHE[key]


def minB_dp(A, t):
    """EXACT min |B|: DP over remaining-demand states, each window element
    take/skip exactly once (oracle). Returns (minsize, witness or None)."""
    M = max(A)
    lo, hi = t + 1, t + M
    P = prod(A)
    D = factorize(P)
    ps = sorted(D)
    e = tuple(D[p] for p in ps)
    idx = {p: i for i, p in enumerate(ps)}
    k = len(ps)
    els = []
    for b in range(lo, hi + 1):
        fb = factorize(b)
        v = [0] * k
        for p, c in fb.items():
            if p in idx:
                v[idx[p]] = min(c, e[idx[p]])
        if any(v):
            els.append((b, tuple(v)))
    start = e
    cur = {start: (0, [])}
    for (b, v) in els:
        nxt = dict(cur)
        for s, (c, wit) in cur.items():
            s2 = tuple(max(0, s[i] - v[i]) for i in range(k))
            if s2 == s:
                continue
            cand = (c + 1, wit + [b])
            old = nxt.get(s2)
            if old is None or cand[0] < old[0]:
                nxt[s2] = cand
        cur = nxt
    zero = (0,) * k
    if zero in cur:
        return cur[zero]
    return (M + 1, None)  # uncoverable at this window (would be a scandal —
    # the caller treats > 10 as the no-cover flag and reports it)


def minB_wf(A, wfac):
    """Fast path: min |B| from precomputed window factorizations (no witness)."""
    D = {}
    for a in A:
        for p, c in factorize(a).items():
            D[p] = D.get(p, 0) + c
    ps = sorted(D)
    k = len(ps)
    e = tuple(D[p] for p in ps)
    idx = {p: i for i, p in enumerate(ps)}
    cur = {e: 0}
    zero = (0,) * k
    for fb in wfac:
        v = [0] * k
        for p, c in fb.items():
            i = idx.get(p)
            if i is not None:
                v[i] = min(c, e[i])
        v = tuple(v)
        if not any(v):
            continue
        nxt = dict(cur)
        for s, c in cur.items():
            s2 = tuple(max(0, s[i] - v[i]) for i in range(k))
            if s2 == s:
                continue
            if c + 1 < nxt.get(s2, 10 ** 9):
                nxt[s2] = c + 1
        cur = nxt
    return cur[zero] if zero in cur else len(wfac) + 1


# ---------------------------------------------------------------- method 2
def minB_brute(A, t, kmax=None):
    """Dual method: itertools.combinations + exact big-int mod."""
    M = max(A)
    lo, hi = t + 1, t + M
    I = list(range(lo, hi + 1))
    P = gmpy2.mpz(prod(A)) if gmpy2 else prod(A)
    if kmax is None:
        kmax = len(I)
    for s in range(0, kmax + 1):
        for comb in combinations(I, s):
            x = (gmpy2.mpz(1) if gmpy2 else 1)
            for b in comb:
                x *= b
            if x % P == 0:
                return (s, list(comb))
    return (kmax + 1, None)


# ---------------------------------------------------------------- banked rows
BANKED5 = [
    # (A, certified worst, hard t, t-range) — K62 banked n=5/n=6 rows:
    ([6, 10, 14, 15, 21],     5, 1,  40),
    ([6, 10, 14, 15, 21, 35], 5, 1,  40),
    # THE NEW t>40 REGIME (this round, brute-verified):
    ([10, 12, 15, 20],         5, 50, 300),   # g(4) >= 5 unboxed (widet row)
    ([5, 10, 12, 15, 20],     6, 50, 300),   # g(5) >= 6 — THE KILL
]


def selftest():
    print("=== #708 g5 engine SELFTEST: banked regression + dual-method ===")
    ok = True
    for A, w, t0, tmax in BANKED5:
        worst, wt = 0, None
        for t in range(1, tmax + 1):
            s, _ = minB_dp(A, t)
            if s > worst:
                worst, wt = s, t
        st = "OK" if worst == w else "MISMATCH"
        if worst != w:
            ok = False
        print(f"  A={A}: worst over t=1..{tmax} = {worst} (banked {w}) "
              f"at t={wt} [{st}]")
    # (ii) DP-vs-brute exact equality on a sub-box: all 5-subsets of [2..12]
    #      with max 12, t = 1..12
    mism = 0
    tests = 0
    for S in combinations(range(2, 12), 4):
        A = sorted(S + (12,))
        for t in range(1, 13):
            s1, _ = minB_dp(A, t)
            s2, _ = minB_brute(A, t)
            tests += 1
            if s1 != s2:
                mism += 1
                print(f"  DUAL MISMATCH A={A} t={t}: dp={s1} brute={s2}")
    print(f"  dual-method sub-box (5-sets max=12, t=1..12): {tests} pairs, "
          f"{mism} mismatches [{'OK' if mism == 0 else 'FAIL'}]")
    if mism:
        ok = False
    # (iii) boundary law: at t=1 the window {2..M+1} contains A itself
    #       (A subset [2,16]) -> minB <= 5 for all 5-sets of [2,16]
    bad = 0
    for S in combinations(range(2, 16), 4):
        A = sorted(S + (16,))
        s1, _ = minB_dp(A, 1)
        if s1 > 5:
            print(f"  BOUNDARY FAIL: A={A} at t=1 has minB={s1} > 5")
            bad += 1
    print(f"  boundary t=1 (all 5-sets max=16): {bad} violations of minB<=5 "
          f"[{'OK' if bad == 0 else 'FAIL'}]")
    if bad:
        ok = False
    print("SELFTEST", "GREEN" if ok else "RED")
    return ok


# ---------------------------------------------------------------- deepscan
def deepscan(A, T1, T2):
    print(f"=== #708 g5 DEEPSCAN A={A} over t={T1}..{T2} (the periodic law) ===")
    A = sorted(A)
    M = max(A)
    t0 = time.time()
    worst, wt = 0, None
    hard = []
    dist = {}
    for t in range(T1, T2 + 1):
        s = minB_wf(A, window_factors(M, t))
        dist[s] = dist.get(s, 0) + 1
        if s > worst:
            worst, wt = s, t
        if s >= 6:
            hard.append((t, s))
    print(f"  worst = {worst} at t={wt}; distribution {dict(sorted(dist.items()))}")
    print(f"  >=6 windows in range: {hard[:50]}{'...' if len(hard) > 50 else ''} "
          f"(total {len(hard)})")
    print(f"  ({T2 - T1 + 1} windows in {time.time()-t0:.1f}s)")
    if worst >= 6:
        s, B = minB_dp(A, wt)
        print(f"  worst-window witness: t={wt} minB={s} B={B}")
        # dual: brute-confirm the worst row
        sb, Bb = minB_brute(A, wt, kmax=worst)
        print(f"  brute dual at t={wt}: minB={sb} [{'OK' if sb == worst else 'MISMATCH'}]")
    return worst, wt, hard


# ---------------------------------------------------------------- probe
ADVERSARIAL5 = [
    # the 5-axis family (the t=50 kill structure: 5^4 forced carriers + residual)
    [5, 10, 12, 15, 20],
    [5, 10, 15, 20, 2], [5, 10, 15, 20, 3], [5, 10, 15, 20, 4],
    [5, 10, 15, 20, 6], [5, 10, 15, 20, 8], [5, 10, 15, 20, 9],
    [5, 10, 15, 20, 14], [5, 10, 15, 20, 16], [5, 10, 15, 20, 18],
    # 3-axis and 2-axis forcing structures
    [3, 6, 8, 9, 12], [3, 6, 9, 12, 16], [2, 4, 8, 16, 12], [2, 4, 8, 16, 18],
    [4, 8, 9, 12, 16], [6, 12, 18, 24, 16], [7, 14, 21, 28, 12],
    # the K62 classics extended
    [6, 10, 14, 15, 21], [6, 10, 14, 15, 22], [6, 10, 15, 21, 22],
    [6, 10, 15, 21, 35], [6, 14, 15, 21, 35], [10, 14, 15, 21, 35],
    # the 5^4 family at wider maxes
    [5, 10, 15, 20, 11], [5, 10, 13, 15, 20], [5, 7, 10, 15, 20],
]


def probe(big):
    print(f"=== #708 g5 PROBE: adversarial 5-sets, t = 1..{big} (hunt >= 7) ===")
    found = []
    for A in ADVERSARIAL5:
        A = sorted(set(A))
        if len(A) != 5:
            continue
        M = max(A)
        worst, wt = 0, None
        for t in range(1, big + 1):
            s = minB_wf(A, window_factors(M, t))
            if s > worst:
                worst, wt = s, t
        tag = ""
        if worst >= 6:
            tag = "  <<< FORCING >= 6"
            found.append((A, wt, worst))
        if worst >= 7:
            tag = "  <<< FORCING >= 7 !!!"
        print(f"  A={A}: worst over t=1..{big} = {worst} at t={wt}{tag}")
    if found:
        print("PROBE: forcing rows found:")
        for A, wt, w in found:
            print(f"   A={A} t={wt}: worst = {w}")
    else:
        print(f"PROBE: no forcing-6 found among adversarial list over t=1..{big}")
    return found


# ---------------------------------------------------------------- census
def census(M1, M2, T, resume=True):
    """ALL 5-subsets A of [2..M2] with max(A) = M in [M1..M2]; windows
    t = 1..T. Records worst per A; checkpoint per M block."""
    state = {"done_M": [], "rows": [], "max": 0, "maxA": None, "hist6": []}
    if resume and os.path.exists(CKPT):
        with open(CKPT) as f:
            state = json.load(f)
        print(f"[census5] resuming: {len(state['done_M'])} M-blocks done, "
              f"{len(state['rows'])} rows, max so far {state['max']}", flush=True)
    t_start = time.time()
    for M in range(M1, M2 + 1):
        if M in state["done_M"]:
            continue
        t0 = time.time()
        block = []
        for S in combinations(range(2, M), 4):
            A = sorted(S + (M,))
            worst, wt = 0, None
            for t in range(1, T + 1):
                s = minB_wf(A, window_factors(M, t))
                if s > worst:
                    worst, wt = s, t
            block.append((A, worst, wt))
            if worst > state["max"]:
                state["max"] = worst
                state["maxA"] = [A, wt]
            if worst >= 6:
                state["hist6"].append([A, wt, worst])
                print(f"[census5] !!! FORCING-{worst} FOUND: A={A} t={wt}",
                      flush=True)
        state["rows"].extend([{"A": b[0], "worst": b[1], "t": b[2]}
                              for b in block])
        state["done_M"].append(M)
        with open(CKPT, "w") as f:
            json.dump(state, f)
        wcounts = {}
        for b in block:
            wcounts[b[1]] = wcounts.get(b[1], 0) + 1
        print(f"[census5] M={M}: {len(block)} 5-sets, worst-distribution "
              f"{dict(sorted(wcounts.items()))}, {time.time()-t0:.1f}s "
              f"(elapsed {time.time()-t_start:.0f}s), max-so-far={state['max']} "
              f"at {state['maxA']}", flush=True)
    dist = {}
    for r in state["rows"]:
        dist[r["worst"]] = dist.get(r["worst"], 0) + 1
    print(f"[census5] TOTAL: {len(state['rows'])} 5-sets, "
          f"worst-distribution {dict(sorted(dist.items()))}")
    print(f"[census5] GLOBAL MAX over box (5-sets, max(A) in [{M1},{M2}], "
          f"t=1..{T}): {state['max']} at {state['maxA']}")
    if state["hist6"]:
        print("[census5] FORCING-6+ WITNESSES:")
        for A, wt, w in state["hist6"][:40]:
            print(f"   A={A} t={wt}: worst = {w}")
    return state


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "selftest"
    if mode == "selftest":
        selftest()
    elif mode == "deepscan":
        A = [int(x) for x in sys.argv[2].split(",")]
        T1 = int(sys.argv[3]); T2 = int(sys.argv[4])
        deepscan(A, T1, T2)
    elif mode == "probe":
        probe(int(sys.argv[2]) if len(sys.argv) > 2 else 300)
    elif mode == "census":
        M1 = int(sys.argv[2]); M2 = int(sys.argv[3]); T = int(sys.argv[4])
        census(M1, M2, T)
    else:
        print("modes: selftest | deepscan A T1 T2 | probe BIG | census M1 M2 T")
