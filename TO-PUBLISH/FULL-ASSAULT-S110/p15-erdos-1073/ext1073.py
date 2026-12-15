#!/usr/bin/env python3
# ext1073.py — E-15 ENGINE cheap extension: partial A(2*10^5) census + dual Wilson-square
# verification (47^2 = 2209, 613^2 = 375769), each by exact big-int AND incremental modular.
import math, sys, time

T0 = time.time()
X = 2 * 10 ** 5
OUT = []
def log(*a):
    s = " ".join(str(x) for x in a)
    print(s); OUT.append(s)

log("=== EXT: partial A(2*10^5) census (Method A, full window [1, P(u))) ===")
spf = list(range(X + 1))
for i in range(2, int(X ** 0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, X + 1, i):
            if spf[j] == j:
                spf[j] = i
counted = {}
for u in range(4, X):
    p = spf[u]
    if p == u:
        continue
    f, ws = 1, []
    for n in range(1, p):
        f = (f * n) % u
        if (f + 1) % u == 0:
            ws.append(n)
    if ws:
        counted[u] = ws
A2 = len(counted)
new = sorted(u for u in counted if u >= 10 ** 5)
log(f"A(2*10^5) = {A2}   (A(10^5) = 60 + new {len(new)})")
log(f"new members in [10^5, 2*10^5): {new}")

ok_cons = A2 == 60 + len(new)
viol_L1 = viol_L4 = viol_uniq = viol_gap = 0
for u in new:
    ws = counted[u]
    for n in ws:
        if (n + 1) ** 2 > u: viol_L1 += 1
        if (n + 1) ** 2 >= X: viol_L4 += 1
    if len(ws) != 1: viol_uniq += 1
    for a, b in zip(ws, ws[1:]):
        if b - a < 3: viol_gap += 1
mism = sum(1 for u in new if math.factorial(counted[u][0]) % u != u - 1)
log(f"consistency A(2e5) == 60 + new: {ok_cons}")
log(f"L1 sharp-window violations on new: {viol_L1}; L4 master violations: {viol_L4}")
log(f"uniqueness violations: {viol_uniq}; gap-3 violations: {viol_gap}")
log(f"Method B dual (u | n!+1) mismatches on new: {mism}")

log("=== EXT: Wilson-square verification, dual method ===")
def wsq(u, n):
    exact = (math.factorial(n) + 1) % u == 0
    f = 1
    for k in range(1, n + 1):
        f = (f * k) % u
    inc = (f + 1) % u == 0
    return exact, inc
r47 = wsq(2209, 23)     # 47^2 | 23!+1
r613 = wsq(375769, 229)  # 613^2 | 229!+1
log(f"2209 = 47^2 divides 23!+1: exact={r47[0]} incremental={r47[1]}")
log(f"375769 = 613^2 divides 229!+1: exact={r613[0]} incremental={r613[1]}")

ok = (ok_cons and viol_L1 == 0 and viol_L4 == 0 and viol_uniq == 0
      and viol_gap == 0 and mism == 0 and all(r47) and all(r613))
log(f"EXT VERDICT: {'GREEN' if ok else 'RED'}   (elapsed {time.time()-T0:.1f}s)")
with open("/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p15-erdos-1073/ext1073receipt.txt", "w") as fh:
    fh.write("\n".join(OUT) + "\n")
sys.exit(0 if ok else 1)
