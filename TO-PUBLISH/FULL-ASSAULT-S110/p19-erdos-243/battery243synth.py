#!/usr/bin/env python3
"""D-19 SYNTHESIZER battery — Erdos #243 round 3, hybrid-law verification.

Dual-method: METHOD A = division-free integer mirrors (cross-multiplied),
METHOD B = exact rationals (fractions.Fraction). Tests:
  A  DOUBTER witnesses all sum to exactly 1 (greedy prefix + split chain).
  B  SPLIT-CHAIN ONE-BELOW LAW (Hybrid Law 1): increment child = sv(k+1)
     window-tight; product child = edge(sv(k+1)) - 1 exactly.
  C  split-child window arithmetic: small-child deficit n(n-2),
     big-child surplus 2n-1.
  D  PRIMARY-PSEUDOPERFECT SATURATOR BRIDGE (Hybrid Law 2): {2,6,42,1806,
     47058} satisfy 1/N + sum(1/p) = 1; P(4) = 3263442 does NOT
     (compositeness divergence: 1807 = 13*139).
  E  TAIL CENSUS of 1/6 and 1/42 (denominators <= 300): non-split tails
     exist => split chain is a proper canonical subfamily (Botts scope).
"""
from fractions import Fraction
from itertools import combinations

PASS, FAIL = 0, 0
def check(name, ok, detail=""):
    global PASS, FAIL
    PASS += ok; FAIL += (not ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")

# --- Sylvester machinery (mirrors Erdos243R2 defs sv/dProd/sv_prod). ---
def sv(k):
    s = 2
    for _ in range(k): s = s * s - s + 1
    return s
def P(k):  # dProd sv k
    r = 1
    for i in range(k + 1): r *= sv(i)
    return r
assert [sv(i) for i in range(6)] == [2, 3, 7, 43, 1807, 3263443]
assert [P(i) for i in range(5)] == [2, 6, 42, 1806, 3263442]
assert all(P(k) == sv(k + 1) - 1 for k in range(5)), "sv_prod law"

def edge(n): return n * n - n + 1   # Takenouchi window right edge

print("== A. DOUBTER witnesses = greedy prefix + split chain (METHOD B) ==")
witnesses = {
    "[2,3,6]":            [2, 3, 6],
    "[2,3,7,42]":          [2, 3, 7, 42],
    "[2,3,7,43,1806]":     [2, 3, 7, 43, 1806],
    "[2,3,7,43,1807,3263442]": [2, 3, 7, 43, 1807, 3263442],
}
for name, ds in witnesses.items():
    s = sum((Fraction(1, d) for d in ds), Fraction(0))
    check(f"witness {name}", s == 1, f"sum={s}")

print("== B. HYBRID LAW 1: split closure + ONE-BELOW profile, k=0..4 ==")
for k in range(5):
    n = P(k)
    d1, d2 = n + 1, n * (n + 1)
    # METHOD A: division-free split closure d1*d2 = n*d2 + n*d1
    check(f"split closure k={k} (A)", d1 * d2 == n * d2 + n * d1)
    # METHOD B: exact identity
    check(f"split identity k={k} (B)", Fraction(1, n) == Fraction(1, d1) + Fraction(1, d2))
    # (ii) increment child = window-tight Sylvester successor
    check(f"increment child = sv({k+1}) k={k}", d1 == sv(k + 1))
    check(f"tight: edge(sv({k})) = sv({k+1})", edge(sv(k)) == sv(k + 1))
    # (iii) ONE-BELOW: product child = edge(sv(k+1)) - 1 = P(k+1)
    check(f"product child = P({k+1})", d2 == P(k + 1))
    check(f"ONE-BELOW: d2 = edge(sv({k+1})) - 1", d2 == edge(sv(k + 1)) - 1)
    # window distance profile of the chain tail {sv(k+1), P(k+1)}
    dist_sv = sv(k + 1) - edge(sv(k))      # 0 (tight successor)
    dist_P = d2 - edge(sv(k + 1))           # -1 (one below)
    check(f"distance profile k={k} = {{0,-1}}", (dist_sv, dist_P) == (0, -1),
          f"distances=({dist_sv},{dist_P})")
    # telescope residue consumption: prefix + product child P(k) closes unit
    if k >= 1:
        pre = sum((Fraction(1, sv(i)) for i in range(k + 1)), Fraction(0))
        check(f"telescope: prefix + 1/P({k}) = 1", pre + Fraction(1, P(k)) == 1)

print("== C. split-child window arithmetic (small deficit n(n-2), surplus 2n-1) ==")
for n in [6, 42, 1806, 3263442, 7, 2]:
    d1, d2 = n + 1, n * (n + 1)
    check(f"n={n}: small-child deficit n(n-2)", edge(n) - d1 == n * (n - 2),
          f"deficit={edge(n)-d1}")
    check(f"n={n}: big-child surplus 2n-1", d2 - edge(n) == 2 * n - 1,
          f"surplus={d2-edge(n)}")

print("== D. HYBRID LAW 2: primary-pseudoperfect saturator bridge ==")
def factorize(m):
    fs, d = [], 2
    while d * d <= m:
        while m % d == 0: fs.append(d); m //= d
        d += 1
    if m > 1: fs.append(m)
    return fs
def pp_eq(N):
    ps = set(factorize(N))
    return Fraction(1, N) + sum((Fraction(1, p) for p in ps), Fraction(0))
for N in [2, 6, 42, 1806, 47058]:
    check(f"pp saturator N={N}", pp_eq(N) == 1, f"sum={pp_eq(N)} primes={sorted(set(factorize(N)))}")
v = pp_eq(3263442)
check("P(4)=3263442 NOT pp (divergence)", v != 1, f"sum={v} (prime-set overshoot; 1807=13*139)")
check("compositeness witness 1807 = 13*139", factorize(1807) == [13, 139])

print("== E. tail census: representations of 1/6, 1/42, denominators <= 300 ==")
def census(target, B):
    found = []
    # 2-term: 1/a + 1/b = target  =>  (a-t)(b-t) = t^2 with t = denominator of target
    t = target.denominator
    for d in range(1, t + 1):
        if t * t % d == 0:
            a, b = t + d, t + t * t // d
            if a < b <= B and Fraction(1, a) + Fraction(1, b) == target:
                found.append((a, b))
    # 3-term: fix smallest a, solve 2-term residual greedily by scan
    for a in range(t + 1, B // 3 + 1):
        r = target - Fraction(1, a)
        if r <= 0: break
        for b in range(a + 1, B // 2 + 1):
            r2 = r - Fraction(1, b)
            if r2 <= 0: break
            if r2.numerator == 1 and r2.denominator > b and r2.denominator <= B:
                found.append((a, b, r2.denominator))
    return found
for tname, t, split in [("1/6", Fraction(1, 6), (7, 42)),
                         ("1/42", Fraction(1, 42), (43, 1806))]:
    reps = census(t, 300)
    non_split = [r for r in reps if tuple(r) != split]
    # split tail verified directly (independent of census bound): the split
    # product child (e.g. 1806 for 1/42) EXCEEDS the bounded census window —
    # itself the one-below growth receipt.
    split_ok = Fraction(1, split[0]) + Fraction(1, split[1]) == t
    check(f"census {tname}: split tail exact (direct, unbounded)", split_ok,
          f"split={split}")
    check(f"census {tname}: non-split tails EXIST (Botts scope)", len(non_split) > 0,
          f"e.g. {non_split[:3]} of {len(reps)} reps")
    print(f"    {tname}: {len(reps)} representations <= 300; split-chain tail {split} "
          f"({'in-window' if max(split) <= 300 else 'product child ' + str(max(split)) + ' > 300 bound (growth)'}); "
          f"proper subfamily confirmed ({len(non_split)} non-split in-window)")

print()
print(f"VERDICT: {'GREEN' if FAIL == 0 else 'RED'} — {PASS} passed, {FAIL} failed.")
print("E243SYNTH_HYBRID_GREEN" if FAIL == 0 else "E243SYNTH_HYBRID_RED")
