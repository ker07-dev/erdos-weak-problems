#!/usr/bin/env python3
"""DOUBTER B-08 — independent audit of p08 Erdos-885 depth layer.
ZERO code reuse from battery885depth.py. Own engines throughout:
  brute (s,m)-pair generation for full row maps (no factorization);
  own sieve/trial-division factorization (exact <= 1e9 via primes <= 31623);
  own divisor-pair row parametrization, cross-checked against brute;
  own 2-adic reader via trailing-zero bit ops;
  D8 slices re-derived from the DEFINITION: m2-enumeration of all columns
  containing row s1, anchor membership read off full row sets.
"""
import time
from math import isqrt
from collections import defaultdict

T0 = time.time()
def log(m): print("[%6.1fs] %s" % (time.time()-T0, m), flush=True)
FAIL = []
def check(name, cond, detail=""):
    if cond: log("  OK   %s" % name)
    else:
        log("  ***FAIL %s | %s" % (name, detail)); FAIL.append(name)

def sieve(n):
    bs = bytearray([1])*(n+1); bs[0]=bs[1]=0
    for i in range(2, isqrt(n)+1):
        if bs[i]: bs[i*i::i] = bytearray(len(bs[i*i::i]))
    return [i for i in range(n+1) if bs[i]]
PRIMES = sieve(31623)
def factorize(n):
    f = {}; m = n
    for p in PRIMES:
        if p*p > m: break
        while m % p == 0: f[p] = f.get(p,0)+1; m //= p
    if m > 1: f[m] = f.get(m,0)+1
    return f
def divisors(f):
    ds = [1]
    for p,e in f.items(): ds = [d*p**k for d in ds for k in range(e+1)]
    ds.sort(); return ds
def tau(f):
    r = 1
    for e in f.values(): r *= e+1
    return r
def isq(n):
    r = isqrt(n); return r*r == n
def tz(n):
    if n == 0: return 0
    return (n & -n).bit_length() - 1

def rows_divisor(C):
    """Own divisor-pair parametrization of R(C), rows >= 1."""
    if C % 4 == 2: return []
    if C % 2 == 1:
        ds = divisors(factorize(C)); L = len(ds); R = []
        for k in range(L//2): R.append((ds[L-1-k]-ds[k])//2)
        return sorted(set(R))
    f = factorize(C); v = f.get(2,0); assert v >= 2
    fc = dict(f)
    if v == 2: fc.pop(2)
    else: fc[2] = v-2
    ds = divisors(fc); L = len(ds); R = []
    for k in range(L//2): R.append(ds[L-1-k]-ds[k])
    return sorted(set(R))

# ================= P1: brute map, walls, census, kernel =================
B = 60000
log("P1: brute (s,m)-pair map for ALL C <= %d" % B)
rowsmap = {}; npairs = 0
for s in range(1, (B-1)//2 + 1):
    s2 = s*s; m = s+1
    while m*m - s2 <= B:
        rowsmap.setdefault(m*m - s2, []).append(s); m += 1; npairs += 1
log("  %d square pairs; %d inhabited columns" % (npairs, len(rowsmap)))

bad = 0
for C in range(1, B+1):
    if rows_divisor(C) != rowsmap.get(C, []): bad += 1; break
check("divisor-param rows == BRUTE rows on ALL C <= 60000 (dual-method, full sweep)", bad == 0, bad)

q_ok = h_ok = v_ok = g16_ok = g3_ok = True
for C, R in rowsmap.items():
    if C % 4 == 2: v_ok = False
    c16 = C % 16
    for s in R:
        if C % 4 == 0 and not 4*(s+1) <= C: q_ok = False
        if C % 2 == 1 and not 2*s+1 <= C: h_ok = False
        if c16 in (1,4,9) and s % 4 != 0: g16_ok = False
        if c16 in (5,12,13) and s % 4 != 2: g16_ok = False
        if c16 in (3,7,8,11,15) and s % 2 != 1: g16_ok = False
        if C % 3 == 1 and s % 3 != 0: g3_ok = False
check("QUARTER WALL 4(s+1)<=C: every row of every 4-div column <= 60000", q_ok)
check("ODD HALF-WALL 2s+1<=C: every row of every odd column <= 60000", h_ok)
check("VACUOUS CLASS: zero inhabited C = 2 mod 4 (<= 60000)", v_ok)
check("MOD-16 LATTICE: 1,4,9->s=0(4); 5,12,13->s=2(4); 3,7,8,11,15->s odd; 0 free", g16_ok)
check("MOD-3 GATE: C=1(3) -> every row = 0(3)", g3_ok)

deep = sorted(C for C,R in rowsmap.items() if len(R) >= 6)
ev = [C for C in deep if C % 4 == 0]; od = [C for C in deep if C % 2 == 1]
check("DEPTH-6 CENSUS: 9028 columns (4835 even / 4193 odd) by brute row count",
      len(deep)==9028 and len(ev)==4835 and len(od)==4193, (len(deep),len(ev),len(od)))
check("MINIMALITY: min even = 240, min odd = 315, NO depth-6 column < 240",
      ev[0]==240 and od[0]==315 and min(deep)==240)
check("rows(240) = [4,7,11,17,28,59]", rowsmap[240]==[4,7,11,17,28,59])
check("rows(315) = [3,13,19,29,51,157]", rowsmap[315]==[3,13,19,29,51,157])
check("walls TIGHT: 4*(59+1)==240 and 2*157+1==315 with square cells",
      4*(59+1)==240 and 59*59+240==61*61 and 2*157+1==315 and 157*157+315==158*158)

sets = {C: set(rowsmap[C]) for C in deep}
rowmap = defaultdict(list)
for C in deep:
    for s in rowsmap[C]: rowmap[s].append(C)
pairs = set()
for s, cs in rowmap.items():
    for i in range(len(cs)):
        for j in range(i+1,len(cs)): pairs.add((cs[i],cs[j]))
mx=0; c4=c5=c6=0
for a,b in pairs:
    d = len(sets[a]&sets[b])
    if d>mx: mx=d
    if d>=4: c4+=1
    if d>=5: c5+=1
    if d>=6: c6+=1
check("K_{6,2}-KERNEL HUNT (own row sets): max common=5; >=4:245; >=5:5; >=6:0",
      mx==5 and c4==245 and c5==5 and c6==0, (mx,c4,c5,c6))

ok=True; coup=0
for C in range(1,B+1):
    R = rowsmap.get(C,[])
    if C % 4 == 2: continue
    core = C if C%2 else C//4
    t = tau(factorize(core))
    if len(R) != t//2: ok=False; break
    if R:
        if C%2==0 and (R[-1] != C//4-1 or t not in (2*len(R), 2*len(R)+1)): ok=False; break
        if C%2==1 and (R[-1] != (C-1)//2 or t not in (2*len(R), 2*len(R)+1)): ok=False; break
        coup += 1
check("TAU ORACLE |R|=tau(core)//2 + extreme coupling + tau in {2d,2d+1} on ALL C<=60000 (%d inhabited)" % coup, ok)

check("v2r(4n) = 2 + v2r(n) on 1<=n<5000 (own bit reader)", all(tz(4*n)==2+tz(n) for n in range(1,5000)))
adm20 = [C for C in rowsmap if C < 20000]  # battery D4 domain: range(1,20000) => C <= 19999
check("admissible columns C < 20000 (battery D4 domain): own count 14997", len(adm20)==14997, len(adm20))
check("2-ADIC COLUMN LAW: v2r != 1 on EVERY admissible column; v2r >= 2 when 4|C (<= 20000)",
      all(tz(C)!=1 for C in adm20) and all(not(C%4==0 and tz(C)<2) for C in adm20))
def foldr3(w):
    acc=0
    for d in reversed(w): acc = d + 3*acc
    return acc
check("TERNARY WORDS: 2020_3 = 60, 102200_3 = 315 (own base-3 reader + foldr)",
      int("2020",3)==60 and int("102200",3)==315 and foldr3([0,2,0,2])==60 and foldr3([0,0,2,2,0,1])==315)
cnt = sum(1 for s in range(1,400) for m in range(s+1,800) if 0 < m*m-s*s <= 200000)
check("D1 pair census 119950 (s<400, m<800, C<=2e5)", cnt==119950, cnt)
carr = sum(len(rowsmap[C]) for C in range(1,20000,3) if C in rowsmap)
check("carry census: 12350 rows on C=1(3), C<20000", carr==12350, carr)

# ================= P2: D8 slices, fully independent derivation =================
log("P2: D8 slices — m2-enumeration of ALL columns containing row s1, C <= 1e9")
CAP = 10**9
EXPECT = {25000:(5043,10435,43236,113,7,3,0,0,0),
          30000:(4722,8859,39860,284,8,3,0,0,0),
          40000:(4443,7660,33545,56,7,2,0,0,0)}
for s1 in (25000,30000,40000):
    tS = time.time()
    cols = []; m2 = s1+1; hi = isqrt(s1*s1+CAP)
    while m2 <= hi:
        cols.append(m2*m2 - s1*s1); m2 += 1
    Rmap = {}; anchor_cols = defaultdict(list)
    for C in cols:
        assert C % 4 != 2
        R = rows_divisor(C); assert s1 in R
        Rmap[C] = R
        anch = [s for s in R if s < s1]
        if isq(C): anch = [0] + anch
        for s0 in anch: anchor_cols[s0].append(C)
    # spot definition-level brute validation of row sets at 1e9 scale
    okspot = True
    for C in cols[::max(1,len(cols)//8)][:8]:
        R = Rmap[C]
        for s in R:
            if not isq(s*s+C): okspot = False
        br = [s for s in range(1,s1) if isq(s*s+C)]
        if br != [s for s in R if s < s1]: okspot = False
    anchors4=0; distinct=set(); rich_t=0
    pairs6=0; maxP=0; maxT=0; trip6=0; maxQ=0; quad6=0
    for s0 in range(0, s1):
        cl = anchor_cols.get(s0, [])
        if len(cl) < 4: continue
        anchors4 += 1; distinct.update(cl)
        rich = [Rmap[C] for C in cl if len(Rmap[C]) >= 6]
        rich_t += len(rich)
        n = len(rich); S = [set(R) for R in rich]
        thr = 5 if s0 == 0 else 6
        pw = [[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i+1,n):
                d = len(S[i]&S[j]); pw[i][j]=pw[j][i]=d
                if d > maxP: maxP = d
                if d >= thr: pairs6 += 1
        for i in range(n):
            for j in range(i+1,n):
                if pw[i][j] < thr-1: continue
                for k in range(j+1,n):
                    if pw[i][k] < thr-1 or pw[j][k] < thr-1: continue
                    d = len(S[i]&S[j]&S[k])
                    if d > maxT: maxT = d
                    if d >= thr: trip6 += 1
        if n >= 4:
            for a in range(n):
                for b in range(a+1,n):
                    if pw[a][b] < thr: continue
                    for c in range(b+1,n):
                        if pw[a][c] < thr or pw[b][c] < thr: continue
                        for e in range(c+1,n):
                            if pw[a][e] < thr or pw[b][e] < thr or pw[c][e] < thr: continue
                            d = len(S[a]&S[b]&S[c]&S[e])
                            if d > maxQ: maxQ = d
                            if d >= thr: quad6 += 1
    got = (anchors4, len(distinct), rich_t, pairs6, maxP, maxT, trip6, maxQ, quad6)
    log("  s1=%-6d cols=%d spotdef=%s | anchors4=%d distinct=%d rich=%d | "
        "K62(d>=thr)=%d maxP=%d maxT=%d trip6=%d maxQ=%d K64HITS=%d  [%.1fs]"
        % (s1, len(cols), okspot, anchors4, len(distinct), rich_t, pairs6, maxP, maxT,
           trip6, maxQ, quad6, time.time()-tS))
    check("D8 slice s1=%d INDEPENDENT == receipt %s" % (s1, EXPECT[s1]),
          got == EXPECT[s1] and okspot, got)

# ============ P3: battery g_columns ALGORITHM vs DEFINITION (small grid) ============
log("P3: g_columns algorithm vs definition (s1<=40, cap 2000)")
def g_cols_algo(s0,s1,cap):
    D = s1*s1 - s0*s0
    out = []
    if D <= 0: return []
    if D % 2 == 1:
        for p in divisors(factorize(D)):
            if p*p > D: break
            q = D//p; m = (q-p)//2; C = m*m - s0*s0
            if 1 <= C <= cap: out.append(C)
    elif D % 4 == 0:
        t = D//4
        for a in divisors(factorize(t)):
            if a*a > t: break
            b = t//a; m2 = a+b; C = m2*m2 - s1*s1
            if 1 <= C <= cap: out.append(C)
    return sorted(set(out))
okg = True
for s1 in range(2,41):
    for s0 in range(0,s1):
        brute = [C for C in range(1,2001) if isq(s0*s0+C) and isq(s1*s1+C)]
        if brute != g_cols_algo(s0,s1,2000):
            okg = False; log("  mismatch at (%d,%d)" % (s0,s1))
check("g_columns algorithm == DEFINITION (all anchors s1<=40, cap 2000)", okg)

log("FAILS: %s" % (FAIL if FAIL else "NONE"))
print("DOUBTER_VERDICT:", "GREEN" if not FAIL else "RED")
