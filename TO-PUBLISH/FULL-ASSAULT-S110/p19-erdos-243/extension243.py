#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# E243 ENGINE EXTENSION — consolidated sweep add-on (FULL ASSAULT S110 / E-19).
#
# EXTENSION A — deeper family enumeration: window families taken one level
#   deeper, depth 5 -> 6 (d0 in {2,3,4,5}, slack in {0,1,2,4}:
#   4*4^5 = 4096 families), same dual-method law battery as battery243r2
#   (METHOD A integer cross-multiplied + METHOD B exact rationals).
# EXTENSION B — one more split-chain instance at k = 5:
#   n = P(5) = 10650056950806; increment child n+1 = sv(6) = 10650056950807
#   (window-tight successor); product child n(n+1) = P(6) = edge(sv(6)) - 1
#   (one-below); unit witness {sv(0..5), P(5)} sums to exactly 1.
# EXTENSION C — canonical saturation certified one level deeper (k <= 8).
import itertools
from fractions import Fraction

OUT = []
def log(s):
    OUT.append(s)
    print(s)

def sylvester(depth):
    s = [2]
    for _ in range(depth - 1):
        s.append(s[-1] * (s[-1] - 1) + 1)
    return s

def prod_prefix(ds):
    P = [1]
    for d in ds:
        P.append(P[-1] * d)
    return P

def num_prefix(ds):
    P = prod_prefix(ds)
    N = [0]
    for k, d in enumerate(ds):
        N.append(N[k] * d + P[k])
    return N

def method_A(ds):
    """Integer cross-multiplied checks (mirrors the Lean kernel)."""
    P = prod_prefix(ds)
    N = num_prefix(ds)
    ok_surpass = all(P[k] + 1 <= ds[k] for k in range(len(ds)))
    ok_deficit = all(N[k] + 1 <= P[k] for k in range(len(ds) + 1))
    ok_strict = all(N[k] != P[k] for k in range(len(ds) + 1))
    sat_k = [k for k in range(1, len(ds) + 1) if N[k] + 1 == P[k]]
    ok_rigid = all(ds[i] == P[i] + 1 for k in sat_k for i in range(k))
    sv = sylvester(len(ds))
    ok_coincide = all(ds[i] == sv[i] for k in sat_k for i in range(k))
    return ok_surpass, ok_deficit, ok_strict, ok_rigid, ok_coincide, sat_k

def method_B(ds):
    """Exact-rational checks (independent path)."""
    P = prod_prefix(ds)
    ok_deficit = True
    sat_k = []
    for k in range(len(ds) + 1):
        total = sum(Fraction(1, d) for d in ds[:k])
        if not (total + Fraction(1, P[k]) <= 1):
            ok_deficit = False
        if k >= 1 and total == 1 - Fraction(1, P[k]):
            sat_k.append(k)
    ok_strict = all(sum(Fraction(1, d) for d in ds[:k]) != 1
                    for k in range(1, len(ds) + 1))
    sv = sylvester(len(ds))
    ok_coincide = all(ds[i] == sv[i] for k in sat_k for i in range(k))
    return ok_deficit, ok_strict, sat_k, ok_coincide

def enumerate_families(d0_choices, deltas, depth):
    for d0 in d0_choices:
        for combo in itertools.product(deltas, repeat=depth - 1):
            ds = [d0]
            for delta in combo:
                last = ds[-1]
                ds.append(last * (last - 1) + 1 + delta)
            yield ds

CHECKS = 0
def tick(n=1):
    global CHECKS
    CHECKS += n

failures = 0
fams = 0
saturators = set()

log("== E243 ENGINE EXTENSION: depth-6 sweep + k=5 split chain ==")

# --- EXTENSION A: depth-6 window-family sweep, dual-method ---
for ds in enumerate_families([2, 3, 4, 5], [0, 1, 2, 4], 6):
    fams += 1
    a = method_A(ds)
    b = method_B(ds)
    tick(8)
    if not (a[0] and a[1] and a[2] and a[3] and a[4] and b[0] and b[1] and b[3]):
        failures += 1
        log("FAIL depth-6 " + str(ds[:4]) + "... " + str(a) + " " + str(b))
    if a[5]:
        for k in a[5]:
            saturators.add(tuple(ds[:k]))
log("EXTENSION A: depth-6 families swept: %d (4*4^5 = %d), failures: %d"
    % (fams, 4 * 4**5, failures))

sv8 = sylvester(8)
P8 = prod_prefix(sv8)
only_sv = all(list(s) == sv8[:len(s)] for s in saturators)
log("depth-6 saturating prefixes: %d; all Sylvester prefixes: %s"
    % (len(saturators), only_sv))
tick(1)

# --- EXTENSION B: one more split-chain instance, k = 5 ---
def edge(n):
    return n * n - n + 1

k = 5
n = P8[k + 1]                    # P(5) = prod sv(0..5) = 10650056950806
d1, d2 = n + 1, n * (n + 1)
sc = {}
sc["split closure k=5 (A)"] = (d1 * d2 == n * d2 + n * d1)
sc["split identity k=5 (B)"] = (Fraction(1, n) ==
                                Fraction(1, d1) + Fraction(1, d2))
sc["increment child = sv(6)"] = (d1 == sv8[6])
sc["tight: edge(sv(5)) = sv(6)"] = (edge(sv8[5]) == sv8[6])
sc["product child = P(6)"] = (d2 == P8[k + 2])
sc["ONE-BELOW: d2 = edge(sv(6)) - 1"] = (d2 == edge(sv8[6]) - 1)
sc["distance profile k=5 = {0,-1}"] = ((sv8[6] - edge(sv8[5]),
                                        d2 - edge(sv8[6])) == (0, -1))
witness = sv8[:k + 1] + [n]     # {sv(0..5), P(5)}
sc["unit witness {sv(0..5), P(5)} = 1"] = (
    sum(Fraction(1, d) for d in witness) == 1)
log("EXTENSION B: split-chain instance k=5 (n = P(5) = %d):" % n)
for name, ok in sc.items():
    tick(1)
    log("  [%s] %s" % ("PASS" if ok else "FAIL", name))
    if not ok:
        failures += 1

# --- EXTENSION C: canonical saturation one level deeper (k <= 8) ---
N8 = num_prefix(sv8)
canon = all(N8[j] + 1 == P8[j] for j in range(1, 9))
tel = all(sum(Fraction(1, x) for x in sv8[:j]) == 1 - Fraction(1, P8[j])
          for j in range(1, 9))
tick(16)
log("EXTENSION C: canonical saturates every depth k<=8: %s; telescope: %s"
    % (canon, tel))
log("sv(6) = %d, sv(7) = %d (exact)" % (sv8[6], sv8[7]))

verdict = (failures == 0 and only_sv and canon and tel)
log("EXTENSION CHECKS: %d" % CHECKS)
log("EXTENSION VERDICT: %s" % ("GREEN — depth-6 sweep + k=5 split chain hold"
                               if verdict else "RED"))
log("E243_ENGINE_EXTENSION_GREEN" if verdict else "E243_EXTENSION_RED")

with open("/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p19-erdos-243/"
          "receipts/extension243_output.txt", "w") as f:
    f.write("\n".join(OUT) + "\n")
