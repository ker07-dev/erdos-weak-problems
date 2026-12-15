#!/usr/bin/env python3
# doubter1073.py — B-15 DOUBTER independent audit of the S110 front layer (Erdős #1073).
# ZERO code reuse from battery1073front.py. Different enumeration directions:
#   METHOD I : n-driven — exact big-int n!+1, divisor test over eligible u (P(u) > n).
#   METHOD II: prime-power residue tables (all n <= 360, unpruned) + CRT intersection.
#   BRUTE    : assumption-free full scan (every n <= u+40) for all composite u < 3000.
import math, re, time
from collections import defaultdict, Counter

t0 = time.time()
X = 100000
KERNEL = "/home/z/my-project/erdos-weak-problems/problem1073-factorial-mod/Erdos1073.lean"
NGLOB = 360   # covers [1, P(u)+44] for every composite u < 10^5 (P(u) <= 316)

spf = list(range(X + 1))
for i in range(2, 318):
    if spf[i] == i:
        for j in range(i * i, X + 1, i):
            if spf[j] == j: spf[j] = i
composites = [u for u in range(4, X) if spf[u] != u]

# ---- METHOD I: n-driven exact-factorial divisor collection ----
facts = [math.factorial(n) for n in range(NGLOB + 1)]
cntb = defaultdict(int)
for u in composites: cntb[spf[u]] += 1
cuts = [0] * (NGLOB + 1)
for p, c in cntb.items():
    for n in range(min(p, NGLOB)): cuts[n] += c   # composites with P(u) > n
order = sorted(composites, key=lambda u: -spf[u])
witsI = defaultdict(list)
for n in range(1, NGLOB + 1):
    F = facts[n] + 1
    for u in order[:cuts[n]]:
        if F % u == 0: witsI[u].append(n)

# ---- METHOD II: prime-power tables + intersection, all n <= 360 ----
pps = []
for p in range(2, 318):
    if spf[p] != p: continue
    q = p
    while q <= X: pps.append((q, p)); q *= p
for p in range(318, X // 2 + 1):
    if spf[p] == p: pps.append((p, p))
W = {}
for q, _ in pps:
    f, ws = 1, []
    for n in range(1, NGLOB + 1):
        f = (f * n) % q
        if f == q - 1: ws.append(n)
    W[q] = ws

def pp_factor(u):
    fs, cur = [], u
    while cur > 1:
        p = spf[cur]; q = 1
        while cur % p == 0: cur //= p; q *= p
        fs.append(q)
    return fs

witsII, satviol = {}, []
for u in composites:
    inter = set.intersection(*(set(W[q]) for q in pp_factor(u)))
    if inter:
        witsII[u] = sorted(inter)
        satviol += [(u, n) for n in inter if n >= spf[u]]

print(f"[I]  n-driven exact-factorial scan: {len(witsI)} composite u with witness")
print(f"[II] prime-power intersection scan: {len(witsII)} composite u with witness")
print(f"[XCHK] Method I == Method II (full witness lists): {dict(witsI) == witsII}")
print(f"[II] saturation: witnesses at n >= P(u) (unpruned scan to 360): {len(satviol)}")

counted = witsII
A3 = sum(1 for u in counted if u < 1000)
A4 = sum(1 for u in counted if u < 10 ** 4)
A5 = len(counted)
new = sorted(u for u in counted if u >= 10 ** 4)
print(f"[CENSUS] A(10^3)={A3}  A(10^4)={A4}  A(10^5)={A5}  (doubter-computed)")
print(f"[CENSUS] first 12 members: {sorted(counted)[:12]}")
print(f"[CENSUS] new in [10^4,10^5): {len(new)}; first 12: {new[:12]}")
maxn = max(n for ws in counted.values() for n in ws)
print(f"[CENSUS] max witness n at 10^5: {maxn}; u's with that witness: {sorted(u for u, ws in counted.items() if maxn in ws)}")

viol1 = 0; eqcases = []
for u, ws in counted.items():
    for n in ws:
        if (n + 1) ** 2 > u: viol1 += 1
        if (n + 1) ** 2 == u: eqcases.append((u, n))
viol2 = multi = 0
for u, ws in counted.items():
    for i in range(len(ws) - 1):
        if ws[i + 1] - ws[i] < 3: viol2 += 1
    if len(ws) > 1: multi += 1
viol3 = viol4 = 0
for u, ws in counted.items():
    ps, cur = [], u
    while cur > 1:
        p = spf[cur]; ps.append(p)
        while cur % p == 0: cur //= p
    for n in ws:
        if (n + 1) ** 2 >= X: viol4 += 1
        if not all(n < p < X for p in ps): viol3 += 1
print(f"[L1] sharp-window violations: {viol1}; equality cases (n+1)^2==u: {eqcases}")
print(f"[L2] gap-3 violations: {viol2}; composite u<10^5 with >1 in-window witness: {multi}")
print(f"[L3] portrait violations: {viol3}; [L4] front-master violations: {viol4}")

F12 = math.factorial(12) + 1
print(f"[TIGHT] 4!+1={math.factorial(4)+1}; (4+1)^2=25; 25 | 4!+1: {(math.factorial(4)+1)%25==0}")
print(f"[TIGHT] 12!+1={F12}; (12+1)^2=169; 169 | 12!+1: {F12%169==0}; cofactor={F12//169}  (.lean docstring claims 2834321)")
print(f"[TIGHT] Wilson squares: 4! mod 25 = {math.factorial(4)%25}; 12! mod 169 = {math.factorial(12)%169}")
print(f"[TIGHT] Wilson prime 563: 563^2=316969; 563^2 | 562!+1: {(math.factorial(562)+1)%316969==0}")

# ---- BRUTE: assumption-free, every composite u < 3000, ALL n <= u+40 ----
brutewits = {}
for u in range(4, 3000):
    if spf[u] == u: continue
    f, ws = 1, []
    for n in range(1, u + 41):
        f = (f * n) % u
        if f == u - 1: ws.append(n)
    if ws: brutewits[u] = ws
expected = {u: ws for u, ws in counted.items() if u < 3000}
satbrute = [(u, n) for u, ws in brutewits.items() for n in ws if n >= spf[u]]
print(f"[BRUTE] u<3000 all n<=u+40: window-law violations: {len(satbrute)}; agrees with Method II: {brutewits == expected}")

# ---- RATIO LAW: multi-witness u in [2,2500), primes allowed (frozen law is u >= 2) ----
F25 = [math.factorial(n) for n in range(2500)]
multiu, rbad, rpair, gbad = [], 0, 0, 0
for u in range(2, 2500):
    f, ws = 1, []
    for n in range(1, u + 1):
        f = (f * n) % u
        if f == u - 1: ws.append(n)
    if len(ws) >= 2:
        multiu.append((u, ws))
        for i in range(len(ws)):
            for j in range(i + 1, len(ws)):
                n1, n2 = ws[i], ws[j]
                if n2 - n1 < 3: gbad += 1
                Q = F25[n2] // F25[n1]
                if (Q - 1) % u != 0: rbad += 1
                rpair += 1
print(f"[RATIO] multi-witness u in [2,2500): {len(multiu)}; sample: {multiu[:8]}")
print(f"[RATIO] ratio-law (u | Q-1) violations: {rbad}/{rpair} pairs; gap<3 among them: {gbad}")

# ---- kernel tables ----
kt = open(KERNEL).read()
t28 = [int(x) for x in re.search(r"def T28 : List Nat :=\s*\[(.*?)\]", kt, re.S).group(1).replace("\n", " ").split(",")]
wtxt = re.search(r"def W131 : List \(Nat × Nat\) :=\s*\[(.*?)\]", kt, re.S).group(1)
w131 = [(int(a), int(b)) for a, b in re.findall(r"\((\d+),\s*(\d+)\)", wtxt)]
my4 = sorted(u for u in counted if u < 10 ** 4)
print(f"[KERNEL] T28: {len(t28)} entries; my A(10^4)==T28 set: {set(my4)==set(t28)}; ordered: {my4 == t28}")
badw = 0
for (u, n) in w131:
    if (math.factorial(n) + 1) % u != 0: badw += 1; continue
    d, P = 2, None
    while d * d <= u:
        if u % d == 0: P = d; break
        d += 1
    if P is None or not (n < P and (n + 1) ** 2 <= u): badw += 1; continue
    f, cntw = 1, 0
    for k in range(1, P):
        f = f * k
        if (f + 1) % u == 0: cntw += 1
    if cntw != 1: badw += 1
print(f"[KERNEL] W131: {len(w131)} pairs; exact-factorial full-window failures: {badw}")
print(f"[KERNEL] Wilson squares in W131: (25,4): {(25,4) in w131}; (169,12): {(169,12) in w131}; (316969,562): {(316969,562) in w131}")

hist = Counter(n for ws in counted.values() for n in ws)
print(f"[HIST] n=9:{hist[9]} n=16:{hist[16]} n=18:{hist[18]} n=23:{hist[23]}  (receipt claims 3,6,19,2)")

green = (viol1 == viol2 == viol3 == viol4 == multi == 0 and not satviol and not satbrute
         and dict(witsI) == witsII and brutewits == expected and my4 == t28 and badw == 0
         and A4 == 28 and A5 == 60 and eqcases == [(25, 4), (169, 12)] and rbad == 0
         and new[:12] == [11357, 11983, 12673, 16117, 16343, 19043, 19099, 19879, 21797, 26657, 27343, 28261])
print(f"[VERDICT] DOUBTER independent audit: {'ALL GREEN' if green else 'RED'}   (elapsed {time.time()-t0:.1f}s)")
