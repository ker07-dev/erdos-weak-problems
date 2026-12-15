#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# DOUBTER B-19 — INDEPENDENT adversarial audit of E243R2 (Erdős #243, round 2).
# Written from scratch by the doubter; shares no code with battery243r2.py.
# Method: EXACT Fraction arithmetic only; pure rational statements of every
# round-2 law; independent Sylvester generator (PRODUCT recursion
# a_{n+1} = a_0...a_n + 1, NOT the battery's pairwise form — the agreement
# of the two forms is itself audited); wider enumeration than the battery
# (d0 in 2..7, slacks {0,1,2,3,5,8,40}, depth 5; deep d0=2 depth 6;
# 400 random big-jump window families depth 5-7; full tight chain depth 7).
import itertools
import random
from fractions import Fraction

random.seed(243243)
LOG = []

def log(s):
    LOG.append(s)
    print(s)

# ---------- independent generators ----------
def sylv_product(k):          # product recursion a_{n+1} = prod + 1
    s, p = [], 1
    for _ in range(k):
        s.append(p + 1)
        p *= s[-1]
    return s

def sylv_pairwise(k):         # the battery's pairwise form
    s = [2]
    for _ in range(k - 1):
        s.append(s[-1] * (s[-1] - 1) + 1)
    return s

def window(ds):               # Takenouchi growth window
    return ds[0] >= 2 and all(ds[i + 1] >= ds[i] * (ds[i] - 1) + 1
                              for i in range(len(ds) - 1))

def prods(ds):
    out, p = [1], 1
    for d in ds:
        p *= d
        out.append(p)
    return out

def sums(ds):
    out, s = [Fraction(0)], Fraction(0)
    for d in ds:
        s += Fraction(1, d)
        out.append(s)
    return out

def lean_num(ds):             # Lean's dNum recursion (encoding fidelity)
    P = prods(ds)
    N = [0]
    for k, d in enumerate(ds):
        N.append(N[k] * d + P[k])
    return N

FAILS = []
SATURATORS = set()

def check_family(ds, label):
    if not window(ds):
        FAILS.append(("not-window", label, tuple(ds)))
        return
    P, S, N = prods(ds), sums(ds), lean_num(ds)
    for k in range(len(ds) + 1):
        if not (S[k] + Fraction(1, P[k]) <= 1):          # deficit (rational)
            FAILS.append(("deficit", label, k, tuple(ds)))
        if Fraction(N[k], P[k]) != S[k]:                 # encoding link
            FAILS.append(("encoding", label, k, tuple(ds)))
        if not (N[k] + 1 <= P[k]):                       # Lean deficit form
            FAILS.append(("lean-deficit", label, k, tuple(ds)))
        if k >= 1 and S[k] == 1:                          # unit unreachable
            FAILS.append(("unit-reached", label, k, tuple(ds)))
    for k in range(len(ds)):                              # surpass P(k)+1<=d_k
        if not (P[k] + 1 <= ds[k]):
            FAILS.append(("surpass", label, k, tuple(ds)))
    for k in range(1, len(ds) + 1):
        sat = (S[k] == 1 - Fraction(1, P[k]))
        tight = all(ds[i] == P[i] + 1 for i in range(k))  # product recursion
        if sat != tight:                                  # saturation <=> tight
            FAILS.append(("sat_iff_tight", label, k, tuple(ds)))
        if sat:
            SATURATORS.add(tuple(ds[:k]))
            if k >= 2:                                    # forcing: both slacks
                if (S[k - 1] != 1 - Fraction(1, P[k - 1])
                        or ds[k - 1] != P[k - 1] + 1):
                    FAILS.append(("forcing", label, k, tuple(ds)))

def enum(d0s, slacks, depth):
    for d0 in d0s:
        for combo in itertools.product(slacks, repeat=depth - 1):
            ds = [d0]
            for delta in combo:
                last = ds[-1]
                ds.append(last * (last - 1) + 1 + delta)
            yield ds

# ---------- 1. enumeration audits ----------
fams = 0
for ds in enum([2, 3, 4, 5, 6, 7], [0, 1, 2, 3, 5, 8, 40], 5):
    fams += 1
    check_family(ds, "wide5")
for ds in enum([2], [0, 1, 2, 9], 6):
    fams += 1
    check_family(ds, "deep6")
for _t in range(400):                 # adversarial big-jump window families
    depth = random.randint(5, 7)
    ds = [random.randint(2, 6)]
    for _i in range(depth - 1):
        last = ds[-1]
        ds.append(last * (last - 1) + 1
                  + random.choice([0, 1, 2, random.randint(0, 10**6)]))
    fams += 1
    check_family(ds, "rand")
check_family(sylv_product(7), "tight7")
fams += 1
log("families independently enumerated: %d" % fams)
log("independent law failures: %d" % len(FAILS))
if FAILS:
    log("FAIL DETAILS (first 10): %s" % [f[:3] for f in FAILS[:10]])

# ---------- 2. structural audits ----------
a = sylv_product(8)
b = sylv_pairwise(8)
log("product/pairwise recursion agreement (depth 8): %s" % (a == b))
log("canonical table: %s" % a[:7])
P, S, N = prods(a), sums(a), lean_num(a)
tel = all(S[k] == 1 - Fraction(1, P[k]) for k in range(9))
satk = all(N[k] + 1 == P[k] for k in range(9))
log("telescope sum(1/s_i) = 1 - 1/P at every k<=8: %s" % tel)
log("Lean dNum+1 = dProd at every k<=8 (canonical saturates): %s" % satk)
log("canonical N = P - 1 for k=1..8: %s"
    % all(N[k] == P[k] - 1 for k in range(1, 9)))
only_sv = all(list(s) == sylv_product(len(s)) for s in SATURATORS)
log("saturating prefixes found: %d; all Sylvester prefixes: %s"
    % (len(SATURATORS), only_sv))
log("battery space arithmetic 4*4^4 + 2^6 = %d (claimed 1088): %s"
    % (4 * 4**4 + 2**6, 4 * 4**4 + 2**6 == 1088))

# ---------- 3. out-of-window honesty probes ----------
probes = [[2, 3, 7, 42], [2, 3, 6], [2, 3, 7, 43, 1806],
          [2, 3, 7, 43, 1807, 3263442], [1, 2], [3, 4]]
for ds in probes:
    S = sums(ds)
    log("probe %s: window=%s full_sum=%s deficit_holds=%s"
        % (ds, window(ds), S[len(ds)],
           all(S[k] + Fraction(1, prods(ds)[k]) <= 1
               for k in range(len(ds) + 1))))
honest = (sums([2, 3, 7, 42])[4] == 1 and sums([2, 3, 6])[3] == 1
          and sums([2, 3, 7, 43, 1806])[5] == 1
          and sums([2, 3, 7, 43, 1807, 3263442])[6] == 1
          and not window([2, 3, 7, 42]))
log("out-of-window exact-unit representations confirmed "
    "(1/2+1/3+1/7+1/42 = 1 etc.), all outside the window: %s" % honest)

verdict = (len(FAILS) == 0 and a == b and only_sv and honest and tel and satk)
log("DOUBTER INDEPENDENT VERDICT: %s" % ("GREEN" if verdict else "RED"))
log("DOUBTER243_INDEPENDENT_GREEN" if verdict else "DOUBTER243_RED")

with open("/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p19-erdos-243/"
          "receipts/doubter243_independent_output.txt", "w") as f:
    f.write("\n".join(LOG) + "\n")
