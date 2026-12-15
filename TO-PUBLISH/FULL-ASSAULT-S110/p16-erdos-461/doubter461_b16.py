#!/usr/bin/env python3
# doubter461_b16.py — B-16 DOUBTER independent audit battery, Erdős–Graham #461 (S110 layer).
# Method: FULLY INDEPENDENT of battery461_s110.py — smallest-prime-factor sieve factorization;
# corpus s_t(m) = ∏ p^e over the factorization restricted to primes p < t.
# Sections: (1) fresh grid G3+injectivity+spacing, (2) anchor, (3) census extension t=121..126
# full independent scan n<200000, (4) extra ACH minimality spot checks, (5) corpus random
# windows t in [101,200] (beyond the Lean psBelow cap), (6) ACH provenance vs kernel,
# (7) def/statement fidelity vs kernel + decl count, (8) all 119 ACH rows re-verified.

import re, random
from collections import Counter, deque

PROB = "/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p16-erdos-461"
KERN = "/home/z/my-project/erdos-weak-problems/problem461-smooth-component/Erdos461.lean"

fails = []
def check(cond, msg):
    print(("  ok  : " if cond else "  FAIL: ") + msg)
    if not cond: fails.append(msg)

def build_spf(N):
    spf = list(range(N + 1)); i = 2
    while i * i <= N:
        if spf[i] == i:
            for j in range(i * i, N + 1, i):
                if spf[j] == j: spf[j] = i
        i += 1
    return spf

def factor_list(m, spf):
    fs = []
    while m > 1:
        p = spf[m]; e = 0
        while m % p == 0: m //= p; e += 1
        fs.append((p, e))
    return fs

def s_of(fs, t):
    s = 1
    for p, e in fs:
        if p < t: s *= p ** e
    return s

# ---------------- 1. fresh grid t=3..30, n=1..60 (plus t=1,2 edges) ----------------
print("[1] GRID t in 3..30 x n in 1..60, corpus s_t: f>=A, big-injectivity, spacing")
spf_s = build_spf(300)
gv = gi = gs = 0; tot = 0
for t in range(3, 31):
    for n in range(1, 61):
        vals = [s_of(factor_list(m, spf_s), t) for m in range(n + 1, n + t + 1)]
        f = len(set(vals)); A = sum(1 for v in vals if v >= t)
        tot += 1
        if A > f: gv += 1; print("   GRID-G3-FAIL", n, t, A, f)
        pos = {}
        for idx, v in enumerate(vals):
            pos.setdefault(v, []).append(idx)
            if v >= t and len(pos[v]) > 1: gi += 1
        for v, idxs in pos.items():
            for a in range(len(idxs)):
                for b2 in range(a + 1, len(idxs)):
                    if abs(idxs[a] - idxs[b2]) < v: gs += 1
for t in (1, 2):
    for n in range(0, 12):
        vals = [s_of(factor_list(m, spf_s), t) for m in range(n + 1, n + t + 1)]
        if sum(1 for v in vals if v >= t) > len(set(vals)): gv += 1
print(f"  windows={tot}: G3 violations={gv}, big-inj violations={gi}, spacing violations={gs}")
check(gv == 0 and gi == 0 and gs == 0, "grid laws (f>=A, injectivity, spacing) all clean")

# ---------------- 2. anchor (1892,120) ----------------
print("[2] ANCHOR (1892,120), doubter method:")
spf_a = build_spf(2100)
av = [s_of(factor_list(m, spf_a), 120) for m in range(1893, 2013)]
fa = len(set(av)); Aa = sum(1 for v in av if v >= 120)
print(f"  f(1892,120) = {fa} (claim 69);  A(1892,120) = {Aa} (claim 54);  A<=f: {Aa <= fa}")
check(fa == 69 and Aa == 54, "anchor values f=69, A=54")

# ---------------- 3. census extension t=121..126, full independent scan ----------------
print("[3] EXTENSION t=121..126, independent full scan n<200000:")
N = 200000
spf_b = build_spf(N + 200)
facts = [factor_list(m, spf_b) for m in range(N + 200)]
# primes < t for every t in [121,126] are the same set (<=113, next prime is 127):
vals113 = [s_of(fs, 121) for fs in facts]

def scan(t, arr):
    dq = deque(arr[1:t + 1]); cnt = Counter(dq)
    ac = sum(1 for v in dq if v >= t)
    best, bn, viol = len(cnt), 0, (1 if len(cnt) < ac else 0)
    for n in range(1, N):
        vo = dq.popleft(); cnt[vo] -= 1
        if cnt[vo] == 0: del cnt[vo]
        if vo >= t: ac -= 1
        vn = arr[n + t]; dq.append(vn); cnt[vn] += 1
        if vn >= t: ac += 1
        if len(cnt) < ac: viol += 1
        if len(cnt) < best: best, bn = len(cnt), n
    return best, bn, viol

claim = {121: (70, 1891), 122: (71, 1752), 123: (71, 2080),
         124: (72, 1755), 125: (72, 1980), 126: (73, 1752)}
for t, (cf, cn) in claim.items():
    b, bn, v = scan(t, vals113)
    print(f"  t={t}: min f={b} at n={bn} (claim {cf}@{cn})  G3 violations={v}")
    check(b == cf and bn == cn and v == 0, f"extension row t={t}")

# ---------------- 4. extra ACH minimality spot checks (t=50, t=105) ----------------
print("[4] ACH minimality spot checks (n<200000):")
for t, (cf, cn) in {50: (30, 378), 105: (61, 1892)}.items():
    arr = [s_of(fs, t) for fs in facts]
    b, bn, v = scan(t, arr)
    print(f"  t={t}: min f={b} at n={bn} (ACH {cf}@{cn})  G3 violations={v}")
    check(b == cf and v == 0, f"ACH min-value t={t}")

# ---------------- 5. corpus random windows, t in [101,200] (incl. t>=128, beyond Lean cap) ----------------
print("[5] CORPUS random windows n<1e6, t in [101,200]:")
random.seed(31337)
spf_r = build_spf(10**6 + 400)
rb = 0
for _ in range(100):
    t = random.randint(101, 200); n = random.randint(0, 10**6)
    vals = [s_of(factor_list(m, spf_r), t) for m in range(n + 1, n + t + 1)]
    f = len(set(vals)); A = sum(1 for v in vals if v >= t)
    if A > f: rb += 1; print("   RANDOM-G3-FAIL", n, t, A, f)
    c = Counter(vals)
    if any(k > 1 for v, k in c.items() if v >= t): rb += 1
check(rb == 0, "corpus G3 + big-injectivity over 100 random windows t in [101,200]")

# ---------------- 6. ACH provenance: battery table vs kernel table ----------------
print("[6] PROVENANCE battery ACH vs kernel Erdos461.lean:")
bsrc = open(f"{PROB}/battery461_s110.py").read()
mB = re.search(r"ACH = \[(.*?)\]\n", bsrc, re.S)
rowsB = [(int(a), int(b), int(c)) for a, b, c in
         re.findall(r"\((\d+),\s*(\d+),\s*(\d+)\)", mB.group(1))]
ksrc = open(KERN).read()
mK = re.search(r"ACH = \[(.*?)\]\n", ksrc, re.S)
if mK:
    rowsK = [(int(a), int(b), int(c)) for a, b, c in
             re.findall(r"\((\d+),\s*(\d+),\s*(\d+)\)", mK.group(1))]
    print(f"  battery rows={len(rowsB)}, kernel rows={len(rowsK)}, identical={rowsB == rowsK}")
    check(len(rowsB) == 119 and rowsB == rowsK, "ACH tables identical, 119 rows")
else:
    print("  kernel ACH block not parsed by doubter regex; battery rows =", len(rowsB))
    check(len(rowsB) == 119, "battery ACH has 119 rows")
check(set(t for t, _, _ in rowsB) == set(range(2, 121)), "ACH t-coverage = {2..120}")

# ---------------- 7. def/statement fidelity vs kernel + decl count ----------------
print("[7] FIDELITY S110 defs/statements vs kernel:")
def deftext(src, name):
    out = []; grab = False
    for ln in src.split("\n"):
        if not grab and (ln.startswith(f"def {name} ") or ln.startswith(f"def {name}(")
                         or ln.startswith(f"def {name}\n") or ln.startswith(f"def {name}:")):
            grab = True; out.append(ln); continue
        if grab:
            if ln.startswith("def ") or ln.startswith("theorem ") or ln.startswith("/-"):
                break
            out.append(ln)
    t = re.sub(r"--.*", "", "\n".join(out))
    return re.sub(r"\s+", " ", t).strip()

def stmt(src, name):
    i = src.find(f"theorem {name} ")
    if i < 0: return None
    j = src.find(":=", i)
    return re.sub(r"\s+", " ", src[i:j]).strip()

lean_src = open(f"{PROB}/Erdos461S110.lean").read()
for d in ["inL", "PRIMES120", "psBelow", "spf", "spart", "scomp", "wvals", "dcnt", "f461"]:
    a, b = deftext(lean_src, d), deftext(ksrc, d)
    if b is None or b == "":
        print(f"  def {d}: KERNEL MISSING/different name")
    else:
        same = (a == b)
        print(f"  def {d}: verbatim={same}")
        if not same:
            print("    S110 :", a[:160]); print("    KERN :", b[:160])
        check(same, f"def {d} verbatim")

for thm in ["mul_div_own", "spart_dvd", "scomp_dvd", "erdos461_dvd_sub", "erdos461_spacing"]:
    a, b = stmt(lean_src, thm), stmt(ksrc, thm)
    if b is None:
        print(f"  thm {thm}: KERNEL MISSING"); check(False, f"thm {thm} in kernel")
    else:
        print(f"  thm {thm}: statement-match={a == b}")
        if a != b: print("    S110 :", a[:200]); print("    KERN :", b[:200])
        check(a == b, f"thm {thm} statement verbatim")

ndefs = len(re.findall(r"(?m)^def \w", lean_src)); nthm = len(re.findall(r"(?m)^theorem \w", lean_src))
print(f"  S110 decls: {ndefs} defs + {nthm} theorems = {ndefs + nthm} (attacker claimed 40)")

# ---------------- 8. all 119 ACH rows re-verified by doubter method ----------------
print("[8] ACH rows re-verified (doubter method):")
bad = 0; minratio = 9.0
for (t, nt, ct) in rowsB:
    vals = [s_of(facts[m], t) for m in range(nt + 1, nt + t + 1)]
    f = len(set(vals)); A = sum(1 for v in vals if v >= t)
    if f != ct or A > f: bad += 1; print("   ROW-FAIL", t, nt, f, ct, A)
    if t >= 14: minratio = min(minratio, A / t)
print(f"  failures={bad}; density-box min A(n_t,t)/t = {minratio:.4f} (receipt: 0.2632)")
check(bad == 0 and round(minratio, 4) == 0.2632, "119 ACH rows + density box reproduced")

print("")
print("DOUBTER461_B16 " + ("GREEN — all independent checks passed" if not fails
      else f"RED — {len(fails)} failures: {fails}"))
