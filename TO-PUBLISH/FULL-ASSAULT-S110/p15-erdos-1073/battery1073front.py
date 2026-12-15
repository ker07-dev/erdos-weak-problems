#!/usr/bin/env python3
# battery1073front.py — S110 FRONT LAYER battery (Erdos #1073, A-15 attacker volley)
# DUAL-METHOD verification:
#   Method A: incremental modular factorial  f <- (f * n) % u   (O(1) per step)
#   Method B: exact big-int math.factorial(n) % u               (independent path)
# Laws under test (the S110 front layer, frozen in Erdos1073Front.lean):
#   L1 SHARP WINDOW : every composite u with witness n satisfies (n+1)^2 <= u
#                     (equality cases logged — sharpness certificate)
#   L2 RATIO/GAP-3  : witnesses of the same composite u are pairwise >= 3 apart
#   L3 PORTRAIT     : every prime divisor p of a counted u < x lies in (n, x)
#   L4 FRONT MASTER : every counted u < x has witness n with (n+1)^2 < x
#   L5 SATURATION   : no witness n >= P(u) (kernel T2 echo, window [1, P(u)))
#   C1 CENSUS       : A(10^4) == 28 and the counted set == kernel T28 (read
#                     directly from the CI-green kernel Erdos1073.lean)
#   C2 W131         : all 131 kernel (u, n) pairs at 10^6 verified by BOTH
#                     methods; each u has EXACTLY ONE in-window witness
#   C3 EXTENSION    : A(10^5) (new honest datum) + witness histogram
import math, re, sys, time

KERNEL = "/home/z/my-project/erdos-weak-problems/problem1073-factorial-mod/Erdos1073.lean"
OUT = []

def log(*a):
    s = " ".join(str(x) for x in a)
    print(s); OUT.append(s)

def spf_sieve(N):
    spf = list(range(N + 1))
    for i in range(2, int(N ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, N + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf

def witnesses_methodA(u, nmax):
    """incremental modular factorial; returns witness list n in [1, nmax]."""
    ws, f = [], 1
    for n in range(1, nmax + 1):
        f = (f * n) % u
        if (f + 1) % u == 0:
            ws.append(n)
    return ws

def witnesses_methodB(u, nmax):
    """exact big-int factorial; independent."""
    ws, f = [], 1
    for n in range(1, nmax + 1):
        f = math.factorial(n) % u
        if (f + 1) % u == 0:
            ws.append(n)
    return ws

def prime_factors(u):
    fs, d = [], 2
    while d * d <= u:
        while u % d == 0:
            fs.append(d); u //= d
        d += 1
    if u > 1: fs.append(u)
    return fs

# ---------- read kernel tables (T28, W131) ----------
ktext = open(KERNEL).read()
t28 = [int(x) for x in re.search(r"def T28 : List Nat :=\s*\[(.*?)\]", ktext, re.S).group(1).replace("\n", " ").split(",")]
w131 = re.search(r"def W131 : List \(Nat × Nat\) :=\s*\[(.*?)\]", ktext, re.S).group(1)
w131pairs = [(int(a), int(b)) for a, b in re.findall(r"\((\d+),\s*(\d+)\)", w131)]
log(f"kernel T28 read: {len(t28)} entries; first 6: {t28[:6]}")
log(f"kernel W131 read: {len(w131pairs)} pairs; first 6: {w131[:6]}")

t0 = time.time()

# ---------- sweep to 10^5 ----------
X = 100000
spf = spf_sieve(X)
counted = {}          # u -> witness list (composite u < X with witness)
sat_viol = []         # L5: witnesses found at n >= P(u) (must stay empty; scan P(u)..P(u)+15)
prime_hit = 0         # primes with Wilson-style witnesses (context datum, not a law violation)
for u in range(4, X):
    p = spf[u]
    if p == u:        # prime
        continue
    nmax = p + 15     # scan window [1, P(u)) plus saturation margin
    ws = witnesses_methodA(u, nmax)
    inwin = [n for n in ws if n < p]
    sat_viol += [n for n in ws if n >= p]
    if inwin:
        counted[u] = inwin
    if ws and p == u:
        prime_hit += 1

log(f"\n=== C1 CENSUS (dual source: full recompute vs kernel T28) ===")
u4 = sorted(u for u in counted if u < 10000)
log(f"A(10^4) recomputed (Method A full sweep) = {len(u4)}")
log(f"kernel T28 length = {len(t28)}; sets identical: {set(u4) == set(t28)}")
log(f"counted set < 10^4 == T28: {u4 == t28}")
A5 = sorted(counted)
log(f"=== C3 EXTENSION ===")
log(f"A(10^5) = {len(A5)}   (new honest datum this volley)")
new_in_5th = [u for u in A5 if u >= 10000]
log(f"new members in [10^4, 10^5): {len(new_in_5th)}; sample: {new_in_5th[:12]}")

log(f"\n=== L1 SHARP WINDOW + L4 FRONT MASTER + L3 PORTRAIT (all counted u < 10^5) ===")
viol_L1 = viol_L4 = viol_L3 = eq_cases = 0
for u, ws in counted.items():
    for n in ws:
        if (n + 1) * (n + 1) > u: viol_L1 += 1
        if (n + 1) * (n + 1) >= u:  # equality attainable only as == ; strict > is a violation
            if (n + 1) * (n + 1) == u: eq_cases += 1
        if (n + 1) * (n + 1) >= X: viol_L4 += 1
        for p in prime_factors(u):
            if not (n < p < X): viol_L3 += 1
log(f"L1 sharp-window violations: {viol_L1}; equality cases (n+1)^2 == u: {eq_cases}")
eq_list = [(u, ws[0]) for u, ws in counted.items() if any((n + 1) ** 2 == u for n in ws)]
log(f"equality witnesses: {eq_list}")
log(f"L4 front-master violations ((n+1)^2 < x failed): {viol_L4}")
log(f"L3 portrait violations: {viol_L3}")

log(f"\n=== L2 GAP-3 WITNESS SEPARATION ===")
viol_L2 = multi = 0
for u, ws in counted.items():
    ws = sorted(ws)
    for i in range(len(ws) - 1):
        if ws[i + 1] - ws[i] < 3: viol_L2 += 1
    if len(ws) > 1: multi += 1
log(f"L2 gap-3 violations: {viol_L2}")
log(f"composite u < 10^5 with >1 witness: {multi} (witness-uniqueness census)")
log(f"L5 saturation violations (witness at n >= P(u), margin +15): {len(sat_viol)}")

log(f"\n=== DUAL-METHOD cross-check (Method A vs exact Method B) ===")
base = sorted(counted)[::3][:120]
equs = [u for u, _ in eq_list]
sample = sorted(set(base + equs))
mism = 0
for u in sample:
    nmax = spf[u] + 3
    if witnesses_methodA(u, nmax) != witnesses_methodB(u, nmax):
        mism += 1
log(f"Method A vs Method B on {len(sample)} composite u (incl. all equality cases): {mism} mismatches")

log(f"\n=== C2 W131 KERNEL TABLE AT 10^6 (both methods, full window) ===")
bad = multi131 = 0
for (u, n) in w131pairs:
    # spf of u by trial division (u up to 10^6)
    p, d = None, 2
    while d * d <= u:
        if u % d == 0: p = d; break
        d += 1
    if p is None: p = u          # prime — kernel table must contain composites only
    if p == u:
        bad += 1; continue
    if math.factorial(n) % u != 1 % u and (math.factorial(n) + 1) % u != 0:
        bad += 1; continue        # Method B divisibility fails
    f, okB = 1, False
    for k in range(1, n + 1): f = (f * k) % u
    okB = (f + 1) % u == 0
    win = witnesses_methodA(u, p - 1)
    if not okB or n not in win or (n + 1) ** 2 > u or n >= p or len(win) != 1:
        bad += 1
        log(f"  W131 FAIL at (u={u}, n={n}): okB={okB} win={win}")
log(f"W131 pairs checked: {len(w131pairs)}; failures: {bad}")
log(f"(each W131 u has exactly one in-window witness, window = [1, P(u))): "
    f"verified by full-window scan" if bad == 0 else "SEE FAILURES")

log(f"\n=== witness histogram at 10^5 (front layer: effective window) ===")
hist = {}
for u, ws in counted.items():
    for n in ws: hist[n] = hist.get(n, 0) + 1
top = sorted(hist.items())[:12]
log(f"witness n -> #counted u (first 12): {top}")
log(f"max witness n at 10^5: {max(hist)}  (sqrt(10^5) ~ {int(math.sqrt(100000))}); "
    f"all witnesses satisfy (n+1)^2 < 10^5: {all((n+1)**2 < 100000 for n in hist)}")

log(f"\n=== battery verdict ===")
ok = (viol_L1 == 0 and viol_L2 == 0 and viol_L3 == 0 and viol_L4 == 0
      and len(sat_viol) == 0 and mism == 0 and bad == 0 and set(u4) == set(t28))
log(f"ALL CHECKS: {'GREEN' if ok else 'RED'}   (elapsed {time.time()-t0:.1f}s)")

with open("/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p15-erdos-1073/receipts1073front.txt", "w") as fh:
    fh.write("\n".join(OUT) + "\n")
sys.exit(0 if ok else 1)
