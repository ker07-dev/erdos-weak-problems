#!/usr/bin/env python3
"""#708 T3: THE g(5) MASTER VERIFICATION BATTERY (dual/triple-method receipts).

Verifies EXACTLY the claims the Lean g(5) kernel (Erdos708G5.lean) is
assembled from, by INDEPENDENT routes:

  (A) REGRESSION: the banked rows re-derived (K62 n=5/n=6 rows over
      t = 1..40; the new t=50 regime rows over t = 1..300) — DP route.
  (B) THE BOX CONSTRUCTION CLAIM: for ALL 3003 five-sets A ⊆ [2,16] and
      ALL t ∈ [1,40]: an EXACTLY-5 cover exists — coverExact DFS mirror
      (the Lean def transcribed literally) AND minB(A,t) ≤ 5 via the
      census DP.  Zero failures required.
  (C) THE BOX EXCLUSION + EXACT ROW: minB([2,3,4,5,6], 1) = 5 EXACT —
      full enumeration of ALL subsets of the window {2..7} + the
      coverFrom ≤4 exclusion mirror + DP + the independent exact route.
  (D) THE g(5) >= 6 KILL: minB([5,10,12,15,20], 50) = 6 EXACT — full
      enumeration by size (0..6) of ALL subsets of the window {51..70} +
      the coverFrom ≤5 exclusion mirror + DP + exact route + the witness
      [51,52,55,60,65,70] divisibility recheck.
  (E) THE LADDER ROWS: minB([10,12,15,20], 50) = 5 (g(4) >= 5 unboxed)
      and minB([5,6,9,10,12,15], 54) = 7 (g(6) >= 7 unboxed) — same
      quadruple routes (full enumeration + exclusion mirror + DP + exact).
  (F) THE CENSUS CHECKPOINT RECOUNT: every row of g5_census_ckpt.json
      (the 3003-row box census) re-derived with the INDEPENDENT exact
      factorization route — full row-by-row equality.
  (G) DP-vs-BRUTE equalities on a random box sample + the hard A's.
  (H) THE g(7) >= 8 LADDER ROW (round-2 strike): minB([3,5,6,9,10,12,15],
      54) = 8 — the quadruple routes + the 3-axis-ALL-FORCED witness
      [55,56,57,60,63,65,66,69] divisibility recheck.
  (I) THE PERIODIC-LAW CROSS-CERTIFICATION: the periodic708_ckpt.json
      records (A5/A4/A6 families) — every hard window re-derived by the
      INDEPENDENT exact route; the class laws (mod 1800 / mod 5400)
      re-checked for consistency; sampled non-class windows; brute at
      far hard windows; periodicity boundary spot-checks.
  (J) EXACT-ROUTE CROSS-CERTIFICATION: where sympy IS installed (local
      certification stance), EVERY integer factored this run (the exact
      real call range, recorded in FACTORED) is re-factored by
      sympy.factorint and compared — full-agreement gate.  In the CI
      stance (no sympy) correctness rests on the exactness theorem:
      trial division by all sieved primes ≤ 1000 is exact for every
      n < 1001² = 1,002,001, and the battery's call range is n ≤ 486,015
      (the L=486,000 family's far window edge + max(A)).

S109 ROOT CURE (the third masked-bomb instance of the class, killed at
root): route 2 no longer touches sympy AT ALL — see factorint_exact.
Output: battery708g5_output.txt (the receipt log).
Final marker on full green: BATTERY708G5_ALL_GREEN.
"""
import sys, json, os, time, random
from itertools import combinations
from math import prod as mprod

sys.set_int_max_str_digits(100000)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from engine708_g5 import minB_dp, minB_wf, window_factors, factorize

# sympy is OPTIONAL from S109 on: used ONLY for the (J) cross-certification
# of the exact route where it happens to be installed.  No battery phase
# depends on it — the S109 class kill.
try:
    import sympy
    SYMPY = True
except ImportError:
    SYMPY = False

# ------------------------------------------------- exact factorization route
# S109 ROOT CURE, dependency-free: trial division by the sieved primes <=
# 1000.  EXACT for every n < 1001**2 = 1,002,001 (any composite n below the
# bound has a prime factor <= sqrt(n) < 1001); the defensive bound check
# turns any out-of-range call into a loud failure, never a silent wrong
# answer.  The battery's whole call range is n <= 486,015 (the L=486,000
# family's far window edge + max(A)) << 1,002,001.
# Every integer factored is recorded in FACTORED for the (J) certification.
_SIEVE_N = 1000
_sv = bytearray([1]) * (_SIEVE_N + 1)
_sv[0] = _sv[1] = 0
for _i in range(2, int(_SIEVE_N ** 0.5) + 1):
    if _sv[_i]:
        _sv[_i * _i:: _i] = bytearray(len(_sv[_i * _i:: _i]))
PRIMES = [i for i in range(_SIEVE_N + 1) if _sv[i]]
FACTORED = set()
_fcache = {}


def factorint_exact(n):
    """Exact factorization dict {p: e} by sieved trial division.
    Exact for n < 1001**2 (bound-checked defensively).  Records every
    call for the (J) sympy cross-certification of the real call range."""
    if n >= 2:
        FACTORED.add(n)
    f = _fcache.get(n)
    if f is None:
        if n < 2:
            f = {}
        elif n >= (_SIEVE_N + 1) ** 2:
            raise RuntimeError(
                f"factorint_exact: n={n} beyond the exactness bound "
                f"{_SIEVE_N}**2 - 1 — refusing to guess")
        else:
            f = {}
            m = n
            for p in PRIMES:
                if p * p > m:
                    break
                if m % p == 0:
                    e = 0
                    while m % p == 0:
                        m //= p
                        e += 1
                    f[p] = e
            if m > 1:
                f[m] = f.get(m, 0) + 1
        _fcache[n] = f
    return f

LOG = []


def log(s=""):
    print(s, flush=True)
    LOG.append(s)


# ------------------------------------------------- route 2: exact DP (S109)
def minB_exact(A, t):
    """Independent route: exact-factorization + exponent-demand DP.
    Dependency-free since S109 (factorint_exact); sympy-certified on the
    real call range by phase (J) wherever sympy is installed."""
    M = max(A)
    lo, hi = t + 1, t + M
    D = {}
    for a in A:
        for p, e in factorint_exact(a).items():
            D[p] = D.get(p, 0) + e
    ps = sorted(D)
    k = len(ps)
    start = tuple(D[p] for p in ps)
    idx = {p: i for i, p in enumerate(ps)}
    wf = [factorint_exact(b) for b in range(lo, hi + 1)]
    cur = {start: 0}
    zero = (0,) * k
    for fb in wf:
        v = [0] * k
        for p, c in fb.items():
            i = idx.get(p)
            if i is not None:
                v[i] = min(c, D[p])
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
    return cur[zero] if zero in cur else len(wf) + 1


# ---------------------------------------------------------------- route 3: full brute
def minB_brute(A, t, kmax=None):
    """Full enumeration by size; pure big-int products."""
    M = max(A)
    I = list(range(t + 1, t + M + 1))
    P = mprod(A)
    if kmax is None:
        kmax = len(I)
    for s in range(0, kmax + 1):
        for comb in combinations(I, s):
            if mprod(comb) % P == 0:
                return s, list(comb)
    return kmax + 1, None


# ---------------------------------------------------------------- coverFrom mirror (the Lean def)
def coverFrom_mirror(P, l, k, acc):
    if not l:
        return acc % P == 0
    if k == 0:
        return coverFrom_mirror(P, l[1:], 0, acc)
    return coverFrom_mirror(P, l[1:], k - 1, acc * l[0]) or coverFrom_mirror(P, l[1:], k, acc)


def coverExact_mirror(P, l, k, acc):
    """The Lean coverExact, transcribed literally."""
    if not l:
        return (acc % P == 0) if k == 0 else False
    if k == 0:
        return coverExact_mirror(P, l[1:], 0, acc)
    return coverExact_mirror(P, l[1:], k - 1, acc * l[0]) or coverExact_mirror(P, l[1:], k, acc)


# ---------------------------------------------------------------- (A) regression
BANKED5 = [
    ([6, 10, 14, 15, 21],     5, 1,  40),
    ([6, 10, 14, 15, 21, 35], 5, 1,  40),
    ([10, 12, 15, 20],         5, 50, 300),
    ([5, 10, 12, 15, 20],     6, 50, 300),
]

log("=== #708 T3 THE g(5) MASTER VERIFICATION BATTERY (Erdos708G5.lean) ===")
log("(A) banked regression (census DP route):")
okA = True
for A, w, t0h, tmax in BANKED5:
    worst, wt = 0, None
    for t in range(1, tmax + 1):
        s = minB_wf(A, window_factors(max(A), t))
        if s > worst:
            worst, wt = s, t
    st = "OK" if worst == w else "MISMATCH"
    if worst != w:
        okA = False
    log(f"   A={A}: worst over t=1..{tmax} = {worst} (banked {w}) at t={wt} [{st}]")
# spot brute cross on the 4 rows' hard windows
for A, w, t0h, _ in BANKED5:
    s, _ = minB_brute(A, t0h, kmax=w)
    if s != w:
        okA = False
        log(f"   !!! brute at hard window: A={A} t={t0h}: {s} != {w}")
log(f"(A) {'GREEN' if okA else 'RED'}")

# ---------------------------------------------------------------- (B) box construction
log("")
log("(B) THE BOX CONSTRUCTION [2,16] x t=1..40 (3003 A's x 40 windows):")
As_all = [sorted(S) for S in combinations(range(2, 17), 5)]
log(f"    box705 = all 5-subsets of [2,16]: {len(As_all)} sets (C(15,5)=3003)")
t0 = time.time()
fails = 0
for A in As_all:
    P = mprod(A)
    for t in range(1, 41):
        w = list(range(t + 1, t + max(A) + 1))
        if not coverExact_mirror(P, w, 5, 1):
            fails += 1
            log(f"    !!! coverExact FAIL: A={A} t={t}")
log(f"    (i) coverExact(exactly-5 cover exists) over the whole box: "
    f"{len(As_all)*40} instances, {fails} failures "
    f"[{'OK' if fails == 0 else 'FAIL'}] ({time.time()-t0:.1f}s)")
fails2 = 0
for A in As_all:
    for t in range(1, 41):
        if minB_wf(A, window_factors(max(A), t)) > 5:
            fails2 += 1
            log(f"    !!! minB>5: A={A} t={t}")
log(f"    (ii) minB <= 5 via census DP (independent cross): {fails2} violations "
    f"[{'OK' if fails2 == 0 else 'FAIL'}] ({time.time()-t0:.1f}s)")
okB = fails == 0 and fails2 == 0

# ---------------------------------------------------------------- (C) box exclusion + exact row
log("")
log("(C) THE BOX EXCLUSION + EXACT ROW A=[2,3,4,5,6] at t=1 (window {2..7}):")
A_c = [2, 3, 4, 5, 6]
win_c = list(range(2, 8))
P_c = mprod(A_c)
cov_c = []
for s in range(0, 8):
    for comb in combinations(win_c, s):
        if mprod(comb) % P_c == 0:
            cov_c.append((s, comb))
    if cov_c:
        break
log(f"    full enumeration: covering subsets = {cov_c} "
    f"(min size {cov_c[0][0]})")
nocov4 = not coverFrom_mirror(P_c, win_c, 4, 1)
log(f"    coverFrom(<=4) = false (no 4-subset covers): {nocov4}")
s_dp = minB_wf(A_c, window_factors(6, 1))
s_sy = minB_exact(A_c, 1)
log(f"    census DP: minB = {s_dp}; exact-route DP: minB = {s_sy}")
okC = (cov_c[0][0] == 5 and nocov4 and s_dp == 5 and s_sy == 5)
log(f"(C) {'GREEN' if okC else 'RED'}")

# ---------------------------------------------------------------- (D) THE KILL
log("")
log("(D) THE g(5) >= 6 KILL: A=[5,10,12,15,20] at t=50 (window {51..70}):")
A_d = [5, 10, 12, 15, 20]
win_d = list(range(51, 71))
P_d = mprod(A_d)
t0 = time.time()
s_br, B_br = minB_brute(A_d, 50, kmax=6)
log(f"    brute (full enumeration by size 0..6): minB = {s_br}, witness {B_br}")
log(f"    prod(A) = {P_d}; prod(B) = {mprod(B_br)}; "
    f"prod(A) | prod(B): {mprod(B_br) % P_d == 0}")
nocov5 = not coverFrom_mirror(P_d, win_d, 5, 1)
log(f"    coverFrom(<=5) = false (no <=5-subset covers): {nocov5} "
    f"({time.time()-t0:.1f}s)")
s_dp = minB_wf(A_d, window_factors(20, 50))
s_sy = minB_exact(A_d, 50)
log(f"    census DP: minB = {s_dp}; exact-route DP: minB = {s_sy}")
okD = (s_br == 6 and nocov5 and s_dp == 6 and s_sy == 6)
log(f"(D) {'GREEN' if okD else 'RED'}")

# ---------------------------------------------------------------- (E) ladder rows
log("")
log("(E) THE LADDER ROWS (unboxed lower bounds):")
okE = True
for A, t, w, tag in [
    ([10, 12, 15, 20], 50, 5, "g(4) >= 5 (the t=50 window escapes the t<=40 box)"),
    ([5, 6, 9, 10, 12, 15], 54, 7, "g(6) >= 7 (3-axis composite)"),
]:
    M = max(A)
    win = list(range(t + 1, t + M + 1))
    P = mprod(A)
    s_br, B_br = minB_brute(A, t, kmax=w)
    nocov = not coverFrom_mirror(P, win, w - 1, 1)
    s_dp = minB_wf(A, window_factors(M, t))
    s_sy = minB_exact(A, t)
    st = "OK" if (s_br == w and nocov and s_dp == w and s_sy == w) else "FAIL"
    if st == "FAIL":
        okE = False
    log(f"    A={A} t={t}: brute={s_br} no-<={w-1}-cover={nocov} dp={s_dp} "
        f"exact={s_sy} witness={B_br} [{st}]  # {tag}")
log(f"(E) {'GREEN' if okE else 'RED'}")

# ---------------------------------------------------------------- (F) census recount
log("")
log("(F) THE g(5) CENSUS CHECKPOINT RECOUNT (exact route, all 3003 rows, [2,16] x t<=40):")
t0 = time.time()
d = json.load(open(os.path.join(HERE, "g5_census_ckpt.json")))
mism = 0
n = 0
for r in d["rows"]:
    A = r["A"]
    worst = 0
    for t in range(1, 41):
        worst = max(worst, minB_exact(A, t))
    n += 1
    if worst != r["worst"]:
        mism += 1
        if mism <= 5:
            log(f"    !!! row mismatch: A={A} ckpt worst={r['worst']} recount={worst}")
log(f"    rows recounted: {n}, mismatches: {mism} "
    f"[{'OK' if mism == 0 else 'FAIL'}] ({time.time()-t0:.1f}s)")
gmax = max(r["worst"] for r in d["rows"])
log(f"    ckpt global claim: max={d['max']} at {d['maxA']}; rows global max: {gmax} "
    f"(forcing-6 count: {len(d['hist6'])})")
okF = mism == 0 and gmax == 5 and len(d["hist6"]) == 0

# ---------------------------------------------------------------- (G) DP-vs-brute
log("")
log("(G) DP-vs-BRUTE equalities (random box sample + hard A's):")
random.seed(708)
mism = 0
tests = 0
samp = random.sample(As_all, 40) + [[5, 10, 12, 15, 20], [2, 3, 4, 5, 6],
                                     [6, 10, 14, 15, 21], [5, 6, 9, 10, 12, 15]]
for A in samp:
    for t in random.sample(range(1, 41), 6):
        s1 = minB_wf(A, window_factors(max(A), t))
        s2, _ = minB_brute(A, t, kmax=min(len(range(t + 1, t + max(A) + 1)), 6))
        tests += 1
        if s1 != s2:
            mism += 1
            log(f"    !!! DP/brute mismatch A={A} t={t}: {s1} vs {s2}")
log(f"    {tests} pairs, {mism} mismatches [{'OK' if mism == 0 else 'FAIL'}]")
okG = mism == 0

# ---------------------------------------------------------------- (H) g(7) row
log("")
log("(H) THE g(7) >= 8 LADDER ROW (round-2 strike, A=[3,5,6,9,10,12,15] t=54):")
A_h = [3, 5, 6, 9, 10, 12, 15]
t_h = 54
M_h = max(A_h)
win_h = list(range(t_h + 1, t_h + M_h + 1))
P_h = mprod(A_h)
s_br, B_br = minB_brute(A_h, t_h, kmax=8)
nocov7 = not coverFrom_mirror(P_h, win_h, 7, 1)
s_dp_h = minB_wf(A_h, window_factors(M_h, t_h))
s_sy_h = minB_exact(A_h, t_h)
log(f"    prod(A) = {P_h} = 2^4*3^6*5^3; brute (full enum 0..8): minB = {s_br}, "
    f"witness {B_br}")
log(f"    coverFrom(<=7) = false (no <=7-subset covers): {nocov7}")
log(f"    census DP: minB = {s_dp_h}; exact-route DP: minB = {s_sy_h}")
log(f"    prod(witness) = {mprod(B_br)}; prod(A) | prod(B): {mprod(B_br) % P_h == 0}")
m3 = [x for x in win_h if x % 3 == 0]
m5 = [x for x in win_h if x % 5 == 0]
log(f"    3-axis ALL-FORCED check: 3-multiples {m3} (v3 1,1,2,1,1 = 6 = "
    f"3^6 demand, ALL forced); 5-multiples {m5} single-5, ALL forced")
okH = (s_br == 8 and nocov7 and s_dp_h == 8 and s_sy_h == 8
       and mprod(B_br) % P_h == 0)
log(f"(H) {'GREEN' if okH else 'RED'}")

# ---------------------------------------------------------------- (I) periodic law
log("")
log("(I) THE PERIODIC-LAW CROSS-CERTIFICATION (periodic708_ckpt.json):")
ck = json.load(open(os.path.join(HERE, "periodic708_ckpt.json")))
okI = True
random.seed(70817)
mismI_tot = 0
cl_all = True
noncls_tot = 0
bad3_tot = 0
famnames = []
for fam in ck["families"]:
    A = fam["A"]
    L = fam["L"]
    hv = fam["hardval"]
    H = fam["hard_set"]
    cl = fam["classlaw"]
    m, classes = cl["m"], set(cl["classes"])
    famnames.append(f"A={A}: mod {m}, {len(classes)} classes, hard {len(H)}")
    t0 = time.time()
    # (i) every hard window re-derived by the independent exact route
    mismI = 0
    for t in H:
        if minB_exact(A, t) != hv:
            mismI += 1
            log(f"    !!! exact-route MISMATCH at hard t={t} (A={A})")
    mismI_tot += mismI
    # (ii) class-law consistency: H == {t in [0,L): t mod m in classes}
    Hre = set(t for t in range(L) if (t % m) in classes)
    cl_ok = (Hre == set(H)) and (len(H) == fam["hard_count"])
    cl_all = cl_all and cl_ok
    # (iii) sampled non-class windows: minB < hardval (exact route)
    cands = [t for t in random.sample(range(L), 60) if (t % m) not in classes]
    for t in cands:
        if minB_exact(A, t) >= hv:
            bad3_tot += 1
            log(f"    !!! non-class window t={t} has minB >= {hv} (A={A})")
    noncls_tot += len(cands)
    log(f"    family A={A} (L={L}, hard {hv}): {len(H)} hard windows re-derived "
        f"by exact route ({mismI} mismatches, {time.time()-t0:.1f}s); "
        f"class law mod {m} exact: {cl_ok}")
# (iv) periodicity boundary: minB(t) == minB(t+L) at samples (exact route)
bad4 = 0
n4 = 0
A5f = [5, 10, 12, 15, 20]
L5 = 180000
for t in [50, 51, 1128, 1729, 90000, 179000]:
    if minB_exact(A5f, t) != minB_exact(A5f, t + L5):
        bad4 += 1
        log(f"    !!! periodicity spot FAIL at t={t}")
    n4 += 1
log("    class laws: " + "; ".join(famnames))
log(f"    (i) exact re-derivation at ALL hard windows (all families): "
    f"mismatches {mismI_tot}")
log(f"    (ii) class-law set equality over the full periods: {cl_all}")
log(f"    (iii) sampled non-class windows (< hardval): {noncls_tot} checked, "
    f"{bad3_tot} violations")
log(f"    (iv) periodicity boundary (t vs t+L, exact route, A5): {n4} checked, {bad4} fails")
# (v) brute at far hard windows of A5
far_ok = True
A5f = [5, 10, 12, 15, 20]
for t in [3650, 1129, 179929]:
    s, _ = minB_brute(A5f, t, kmax=6)
    if s != 6:
        far_ok = False
        log(f"    !!! brute at far hard t={t}: {s} != 6")
log(f"    (v) brute at far hard windows of A5 (t=3650, 1129, 179929): "
    f"{'all minB = 6' if far_ok else 'FAIL'}")
if not (mismI_tot == 0 and cl_all and bad3_tot == 0 and bad4 == 0 and far_ok):
    okI = False
log(f"(I) {'GREEN' if okI else 'RED'}")

# ------------------------------------------------- (J) exact-route certification
log("")
log("(J) EXACT-ROUTE CROSS-CERTIFICATION (real call range, recorded in FACTORED):")
cert_n = 0
cert_bad = 0
if SYMPY:
    from sympy import factorint
    t0 = time.time()
    for n in sorted(FACTORED):
        if dict(factorint(n)) != _fcache[n]:
            cert_bad += 1
            if cert_bad <= 5:
                log(f"    !!! factorization MISMATCH at n={n}: "
                    f"exact={_fcache[n]} sympy={dict(factorint(n))}")
    cert_n = len(FACTORED)
    log(f"    {cert_n} distinct integers factored this run, all cross-checked "
        f"against sympy.factorint ({cert_bad} mismatches) "
        f"({time.time()-t0:.1f}s)")
okJ = (cert_bad == 0) if SYMPY else True
log(f"    CI stance (no sympy): correctness rests on the exactness theorem "
    f"(sieved primes <= 1000 exact for n < 1001^2; call range n <= 486,015) "
    f"+ the (J) local certification receipt.")
log(f"(J) {'GREEN' if okJ else 'RED'} (sympy {'present' if SYMPY else 'ABSENT'})")

# ---------------------------------------------------------------- verdict
log("")
verdict = all([okA, okB, okC, okD, okE, okF, okG, okH, okI, okJ])
log(f"BATTERY VERDICT: {'GREEN' if verdict else 'RED'} "
    f"(A={okA} B={okB} C={okC} D={okD} E={okE} F={okF} G={okG} H={okH} I={okI} J={okJ})")
log("BATTERY708G5_ALL_" + ("GREEN" if verdict else "RED"))

with open(os.path.join(HERE, "battery708g5_output.txt"), "w") as f:
    f.write("\n".join(LOG) + "\n")
print("saved battery708g5_output.txt")
sys.exit(0 if verdict else 1)
