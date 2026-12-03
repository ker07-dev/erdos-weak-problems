#!/usr/bin/env python3
"""battery686gk.py — T4 (Round 012): the GENERAL-k MASTER ORACLE LAW battery.

Kernel: Erdos686GeneralK.lean (Kernel 686-GK). The law (GENERALK_COMPLETE_PROOF.md):

  LAW 1  centered master identity (both parities, all k >= 2)
  LAW 2  the Pell-oracle channel k in {2,4}: P_k(m)=t^2 P_k(n) <-> U^2 - t^2 V^2 = 1-t^2
         (k=2: U=2m+3, V=2n+3 [LANDED master]; k=4: U=m^2+5m+5, V=n^2+5n+5 [NEW]),
         the divisor oracle (tV-U)(tV+U) = t^2-1, square-form scarcity (band 2<=k<=32)
  LAW 3  the composition law (all k): a->b->c composes, t = t1*t2
  LAW 4  the oracle ratio window (all k): (m+k)/(n+k) < t^(2/k) < (m+1)/(n+1)
  LAW 5  the oracle convergence (all k): m/n -> t^(2/k)

Dual-method receipts:
  M1 (oracle)  the divisor-pair oracle ((tV-U)(tV+U) = t^2-1) — k=2 and k=4.
  M2 (product) the direct k-window product scan (the k=3/k=5 census architecture).

Tests (minimum 5, here 8):
  T1  k=2 back-agreement: master identity + landed witness edges (99/980/2716/9701)
  T2  k=2 back-agreement: the census seal t<=20000 (oracle set == chain set, unique)
  T3  k=3 back-agreement: six witnesses + both landed censuses + the chain law
  T4  k=4 fresh cell: divisor-oracle census t<=10000 (n unbounded, complete per t)
  T5  k=4 dual methods: oracle || product scan, byte-agreement (t<=3000, n<=200)
  T6  k=5 fresh cell: certified absence band (t<=200, n<=150) + master identity
  T7  the general-law identity checks: Law 1 (k=2..8), Law 3 (the k=2/k=3 chains),
      Law 4 (window on every witness), the square-form scarcity band 2<=k<=32
  T8  the cross-k interlock receipts (node 1679 serves k=3 AND k=4)

Final marker: BATTERY686GK_ALL_GREEN. Output: battery686gk_output.txt.
"""
import time
from math import isqrt
from fractions import Fraction

def P(k, x):
    r = 1
    for i in range(1, k + 1):
        r *= x + i
    return r

ok = True
def check(name, cond):
    global ok
    print(("PASS" if cond else "FAIL"), name)
    ok &= cond

def chev(y, j):
    a = [1, y]
    while len(a) <= j:
        a.append(y * a[-1] - a[-2])
    return a[j]

# ---------- the divisor machinery (SPF sieve + factor + divisors) ----------
def build_spf(limit):
    spf = list(range(limit))
    for i in range(2, int(limit ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, limit, i):
                if spf[j] == j:
                    spf[j] = i
    return spf

def make_factor(spf):
    def factor(x):
        f = {}
        while x > 1:
            p = spf[x]
            c = 0
            while x % p == 0:
                x //= p
                c += 1
            f[p] = f.get(p, 0) + c
        return f
    return factor

def merge(a, b):
    r = dict(a)
    for p, e in b.items():
        r[p] = r.get(p, 0) + e
    return r

def divisors(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * (p ** i) for d in ds for i in range(e + 1)]
    return sorted(ds)

def t2m1_factorization(t, spf, factor):
    """Exact factorization of t^2-1 = (t-1)(t+1) via the coprime split."""
    if t % 2 == 0:
        return merge(factor(t - 1), factor(t + 1))          # both odd, gcd 1
    f = merge(factor((t - 1) // 2), factor((t + 1) // 2))   # t odd: 4ab, gcd(a,b)=1
    f[2] = f.get(2, 0) + 2
    return f

# ---------- LAW 2 oracle: k = 2 (U = 2m+3 linear-odd) ----------
def k2_oracle(TMAX, spf, factor):
    sols = {}
    for t in range(2, TMAX + 1):
        M = t * t - 1
        ds = divisors(t2m1_factorization(t, spf, factor))
        pairs = []
        for d1 in ds:
            if d1 * d1 > M:
                break
            d2 = M // d1
            if d1 * d2 != M:
                continue
            S = d1 + d2
            if S % (2 * t) != 0:
                continue
            if (d2 - d1) % 2 != 0:
                continue
            X = (d2 - d1) // 2          # = 2m+3
            Y = S // (2 * t)            # = 2n+3
            if X % 2 == 0 or Y % 2 == 0:
                continue
            if X < 9 or Y < 5 or X < Y + 4:
                continue
            pairs.append(((X - 3) // 2, (Y - 3) // 2))
        if pairs:
            sols[t] = pairs
    return sols

# ---------- LAW 2 oracle: k = 4 (U = m^2+5m+5 parabola) ----------
def k4_oracle(TMAX, spf, factor):
    sols = {}
    for t in range(2, TMAX + 1):
        M = t * t - 1
        ds = divisors(t2m1_factorization(t, spf, factor))
        pairs = []
        for d1 in ds:
            if d1 * d1 > M:
                break
            d2 = M // d1
            if d1 * d2 != M:
                continue
            S = d1 + d2
            if S % (2 * t) != 0:
                continue
            if (d2 - d1) % 2 != 0:
                continue
            V = S // (2 * t)            # = n^2+5n+5
            U = (d2 - d1) // 2           # = m^2+5m+5
            cm2 = 4 * U + 5              # = (2m+5)^2
            r = isqrt(cm2)
            if r * r != cm2 or r % 2 == 0:
                continue
            cn2 = 4 * V + 5              # = (2n+5)^2
            r2 = isqrt(cn2)
            if r2 * r2 != cn2 or r2 % 2 == 0:
                continue
            m = (r - 5) // 2
            n = (r2 - 5) // 2
            if n < 1 or m < n + 4:
                continue
            pairs.append((m, n))
        if pairs:
            sols[t] = pairs
    return sols

# ---------- M2: the product-scan census (all k) ----------
def census(k, TMAX, NMAX):
    out = []
    T2 = TMAX * TMAX
    for n in range(1, NMAX + 1):
        D = P(k, n)
        m = n + k
        v = P(k, m)
        while v <= T2 * D:
            if v % D == 0:
                q = v // D
                r = isqrt(q)
                if r * r == q and 2 <= r <= TMAX:
                    out.append((r, m, n))
            m += 1
            v = P(k, m)
    return out

def window(k, t, m, n):
    """LAW 4: (m+k)/(n+k) < t^(2/k) < (m+1)/(n+1) as exact rational brackets."""
    lo = Fraction(m + k, n + k)       # r_k
    hi = Fraction(m + 1, n + 1)       # r_1
    # t^2 strictly between r_k^k and r_1^k
    return (lo ** k) < Fraction(t * t) < (hi ** k)

t_start = time.time()
print("=== battery686gk.py — the GENERAL-k MASTER ORACLE LAW (T4, Round 012) ===")

# =====================================================================
print("\n--- T1: k=2 back-agreement (master identity + landed witness edges) ---")
spf20 = build_spf(20002)
factor20 = make_factor(spf20)
t0 = time.time()
sol2 = k2_oracle(20000, spf20, factor20)
print("k=2 divisor-oracle census t<=20000: %d representable t, %.1fs" % (len(sol2), time.time() - t0))
LAND_EDGES = {99: [(241, 1)], 980: [(2399, 1)], 2716: [(9407, 2)], 9701: [(23761, 1)]}
check("T1a k=2 landed witness edges byte-exact (99/980/2716/9701)",
      all(sol2.get(t) == v for t, v in LAND_EDGES.items()))
# the master identity on every oracle witness: 4P2(m)+1=(2m+3)^2 AND (2m+3)^2 - t^2 (2n+3)^2 = 1-t^2
mast = all(4 * P(2, m) + 1 == (2 * m + 3) ** 2 and
           (2 * m + 3) ** 2 - t * t * (2 * n + 3) ** 2 == 1 - t * t
           for t, ps in sol2.items() for (m, n) in ps)
check("T1b k=2 master identity on all %d witnesses (X^2-t^2Y^2=1-t^2)" % sum(len(v) for v in sol2.values()), mast)
# direct product identity on every witness
d2 = all(P(2, m) == t * t * P(2, n) and n >= 1 and m >= n + 2
         for t, ps in sol2.items() for (m, n) in ps)
check("T1c k=2 direct product + sizes on all witnesses", d2)
w2 = all(window(2, t, m, n) for t, ps in sol2.items() for (m, n) in ps)
check("T1d k=2 ratio window (Law 4) on all witnesses", w2)

# =====================================================================
print("\n--- T2: k=2 back-agreement (the census seal t<=20000, oracle == chain) ---")
chain = set()
y = 10
while y <= 20000:
    for j in range(1, 20):
        v = chev(y, j)
        if v > 20000:
            break
        chain.add(v)
    y += 4
check("T2a k=2 oracle t-set == Chebyshev-chain set (class theorem T7), t<=20000",
      set(sol2.keys()) == chain)
check("T2b k=2 witness uniqueness (one per t) extends the landed t<=1000 seal to 20000",
      all(len(v) == 1 for v in sol2.values()))
check("T2c k=2 Y-law y=4n+6 spot receipts (t=10:(23,1) t=98:(2399,23) t=99:(241,1))",
      sol2.get(10) == [(23, 1)] and sol2.get(98) == [(2399, 23)] and sol2.get(99) == [(241, 1)])

# =====================================================================
print("\n--- T3: k=3 back-agreement (six witnesses + landed censuses + chain) ---")
WIT3 = [(3, 25, 11), (4, 13, 4), (70, 47, 1),
        (1189, 1679, 13), (1798, 13453, 89), (4756, 1679, 4)]
tri = all(P(3, m) == t * t * P(3, n) and n >= 1 and m >= n + 3 for (t, m, n) in WIT3)
struc = all((P(3, m) // P(3, n) == t * t and P(3, m) % P(3, n) == 0
             and isqrt(P(3, m) // P(3, n)) == t) for (t, m, n) in WIT3)
check("T3a k=3 six witnesses direct + isqrt reconstruction (dual method)", tri and struc)
c3m = all(P(3, x) == (x + 2) * ((x + 2) ** 2 - 1) for x in [1, 4, 11, 13, 32, 47, 89, 1679, 13453])
check("T3b k=3 centered master (Law 1 odd: P3 = z(z^2-1), z=x+2)", c3m)
t0 = time.time()
c300 = census(3, 300, 400)
c5000 = census(3, 5000, 120)
print("k=3 censuses: %.1fs" % (time.time() - t0))
check("T3c k=3 census t<=300 (n<=400) == exactly {(3,25,11),(4,13,4),(70,47,1)}",
      sorted(c300) == [(3, 25, 11), (4, 13, 4), (70, 47, 1)])
check("T3d k=3 census t<=5000 (n<=120) == exactly the landed six",
      sorted(c5000) == sorted(WIT3))
# the chain law (LAW 3 at k=3): 4 -> 13 -> 1679, composite t = 4*1189 = 4756
check("T3e k=3 chain law: c3(13)=16*c3(4), c3(1679)=1189^2*c3(13) => c3(1679)=4756^2*c3(4)",
      P(3, 13) == 16 * P(3, 4) and P(3, 1679) == 1189 * 1189 * P(3, 13)
      and P(3, 1679) == 4756 * 4756 * P(3, 4))
w3 = all(window(3, t, m, n) for (t, m, n) in WIT3)
check("T3f k=3 ratio window (Law 4) on the six witnesses", w3)

# =====================================================================
print("\n--- T4: k=4 fresh cell (divisor-oracle census t<=10000, n unbounded) ---")
spf10 = build_spf(10002)
factor10 = make_factor(spf10)
t0 = time.time()
sol4 = k4_oracle(10000, spf10, factor10)
print("k=4 divisor-oracle census t<=10000: %.1fs" % (time.time() - t0))
WIT4 = (2378, 1679, 32)
check("T4a k=4 census t<=10000 == exactly {(2378, 1679, 32)} — the FIRST k=4 witness",
      sorted((t, m, n) for t, ps in sol4.items() for (m, n) in ps) == [WIT4])
t, m, n = WIT4
check("T4b k=4 witness direct identity P4(1679) = 2378^2 * P4(32)",
      P(4, m) == t * t * P(4, n) and n >= 1 and m >= n + 4)
check("T4c k=4 Pell master (Law 2): (m^2+5m+5)^2 - t^2 (n^2+5n+5)^2 = 1 - t^2",
      (m * m + 5 * m + 5) ** 2 - t * t * (n * n + 5 * n + 5) ** 2 == 1 - t * t)
check("T4d k=4 square form (Law 1 even): P4(x)+1 = (x^2+5x+5)^2 on x in {0..40}+1679",
      all(P(4, x) + 1 == (x * x + 5 * x + 5) ** 2 for x in list(range(41)) + [1679]))
check("T4e k=4 C-form (Law 1): 16 P4(x) = ((2x+5)^2-1)((2x+5)^2-9) on x in {0..40}",
      all(16 * P(4, x) == ((2 * x + 5) ** 2 - 1) * ((2 * x + 5) ** 2 - 9) for x in range(41)))
check("T4f k=4 Pell interlock: (2m+5)^2 - 8*(n^2+5n+5)^2 = 1 (Pell X^2-8Y^2=1 at (3363,1189))",
      (2 * m + 5) ** 2 - 8 * (n * n + 5 * n + 5) ** 2 == 1 and (2 * m + 5, n * n + 5 * n + 5) == (3363, 1189))
check("T4g k=4 oracle ratio window (Law 4): (m+4)/(n+4) < t^(1/2) < (m+1)/(n+1)",
      window(4, t, m, n))
check("T4h k=4 t = 2378 = 2*1189 (the doubled k=3 witness-t)", t == 2 * 1189)

# =====================================================================
print("\n--- T5: k=4 dual methods (oracle || product scan, byte-agreement) ---")
t0 = time.time()
c4 = census(4, 3000, 200)
print("k=4 product scan (t<=3000, n<=200): %.1fs" % (time.time() - t0))
check("T5a k=4 product scan (t<=3000, n<=200) == oracle restricted to the same box",
      sorted(c4) == sorted((tt, mm, nn) for tt, ps in sol4.items() for (mm, nn) in ps
                           if tt <= 3000 and nn <= 200))
check("T5b k=4 both methods agree: the single witness (2378,1679,32) is the only one in box",
      sorted(c4) == [WIT4])

# =====================================================================
print("\n--- T6: k=5 fresh cell (certified absence band + master identity) ---")
t0 = time.time()
c5 = census(5, 200, 150)
print("k=5 census box (t<=200, n<=150, m<= (t^2 P5(n))^(1/5)): %.1fs" % (time.time() - t0))
check("T6a k=5 absence band: ZERO witnesses in the box t<=200, n<=150 (explicit bounds)",
      c5 == [])
c5m = all(P(5, x) == (x + 3) * ((x + 3) ** 2 - 1) * ((x + 3) ** 2 - 4)
          for x in list(range(30)) + [60, 100])
check("T6b k=5 centered master (Law 1 odd: P5 = z(z^2-1)(z^2-4), z=x+3)", c5m)
c6 = census(6, 60, 40)
check("T6c k=6 absence band: ZERO witnesses in the box t<=60, n<=40 (bonus data point)",
      c6 == [])

# =====================================================================
print("\n--- T7: the general-law identity checks (Laws 1,3,4 + scarcity) ---")
law1 = True
for k in range(2, 9):
    for x in [0, 1, 2, 3, 5, 8, 13, 21]:
        v = P(k, x)
        if k % 2 == 1:
            z = x + (k + 1) // 2
            w = z
            for j in range(1, (k - 1) // 2 + 1):
                w *= z * z - j * j
            law1 &= (v == w)
        else:
            C = 2 * x + k + 1
            w = 2 ** k * v
            for j in range(1, k // 2 + 1):
                w2 = (C * C - (2 * j - 1) ** 2)
                w = w
            # compare 2^k P_k(x) with the product of (C^2-(2j-1)^2)
            r = 1
            for j in range(1, k // 2 + 1):
                r *= C * C - (2 * j - 1) ** 2
            law1 &= (2 ** k * v == r)
check("T7a Law 1 centered master identity, k=2..8, both parities (exact integers)", law1)
# Law 3 at k=2: the chain 1 -> 23 -> 2399 (t = 10, 98), composite t = 980
check("T7b Law 3 at k=2: P2(23)=10^2*P2(1), P2(2399)=98^2*P2(23) => P2(2399)=980^2*P2(1) (edge980)",
      P(2, 23) == 100 * P(2, 1) and P(2, 2399) == 98 * 98 * P(2, 23)
      and P(2, 2399) == 980 * 980 * P(2, 1))
# Law 3 abstract (all k): the implication replayed on the two real chains:
comp_ok = (P(2, 2399) == (10 * 98) ** 2 * P(2, 1) and P(3, 1679) == (4 * 1189) ** 2 * P(3, 4))
check("T7c Law 3 composition receipts at k=2 (t=980=10*98) and k=3 (t=4756=4*1189)", comp_ok)
# Law 4 on every witness of every k found above
w_all = (all(window(2, t, m, n) for t, ps in sol2.items() for (m, n) in ps)
         and all(window(3, t, m, n) for (t, m, n) in WIT3)
         and all(window(4, t, m, n) for t, ps in sol4.items() for (m, n) in ps))
check("T7d Law 4 ratio window on every witness at k=2 (all), k=3 (six), k=4 (the witness)", w_all)

# the square-form scarcity, exact rational elimination, even 2<=k<=32
def elem_syms(nums, r):
    from itertools import combinations
    if r == 0:
        return Fraction(1)
    s = Fraction(0)
    for comb in combinations(nums, r):
        p = Fraction(1)
        for c in comb:
            p *= c
        s += p
    return s

def square_form_consistent(k):
    """Is 2^k P_k(x) = W(C)^2 - c solvable (C = 2x+k+1)? Exact rational elimination."""
    l = k // 2
    o = [(2 * j - 1) ** 2 for j in range(1, l + 1)]
    E = [elem_syms(o, r) for r in range(1, l + 1)]
    M = l // 2
    a = [Fraction(1)] + [Fraction(0)] * M
    for j in range(1, l):        # the constant (j=l) is absorbed by c
        target = ((-1) ** j) * E[j - 1]
        val = Fraction(0)
        for p in range(0, M + 1):
            for q in range(0, M + 1):
                if p + q == j:
                    val += a[p] * a[q]
        if j <= M:
            a[j] = (target - val) / 2
        else:
            if val != target:
                return False
    return True

sq = [k for k in range(2, 33, 2) if square_form_consistent(k)]
check("T7e square-form scarcity band: 2^k P_k = W^2-c consistent only at k in {2,4} (2<=k<=32, exact algebra)",
      sq == [2, 4])
check("T7f square-forms at the survivors: k=2 W=C c=1; k=4 W=C^2-5 c=16 (P4 = (x^2+5x+5)^2-1)",
      all(4 * P(2, x) + 1 == (2 * x + 3) ** 2 for x in range(20))
      and all(P(4, x) + 1 == (x * x + 5 * x + 5) ** 2 for x in range(20)))

# =====================================================================
print("\n--- T8: the cross-k interlock receipts (node 1679 serves k=3 AND k=4) ---")
check("T8a the interlock: P3(1679)=1189^2*P3(13) AND P4(1679)=2378^2*P4(32) AND 2378=2*1189",
      P(3, 1679) == 1189 * 1189 * P(3, 13)
      and P(4, 1679) == 2378 * 2378 * P(4, 32) and 2378 == 2 * 1189)
check("T8b the glue identity: c3(13)*(1679+4) = 4*P4(32) (one product serves both squares)",
      P(3, 13) * 1683 == 4 * P(4, 32))
check("T8c the shared node arithmetic: 1680*1681*1682 = 1189^2*3360 and 1680*1681*1682*1683 = 2378^2*1413720",
      P(3, 1679) == 1189 * 1189 * 3360 and P(4, 1679) == 2378 * 2378 * P(4, 32)
      and P(4, 32) == 1413720 == 1189 * 1189 - 1)
check("T8d the Pell tower: (3,1),(17,6),(99,35),(577,204),(3363,1189) all solve X^2-8Y^2=1; 1189=W4(32)",
      all(x * x - 8 * y * y == 1 for (x, y) in [(3, 1), (17, 6), (99, 35), (577, 204), (3363, 1189)])
      and 1189 == 32 * 32 + 5 * 32 + 5)
# the (1, t^2-1) sub-channel: Pell-Y values below 1.4e6 other than 1189 are NOT
# of the form n^2+5n+5 (discriminant 4Y+5 non-square) — the band derivation of §6.2
Ypell = [6, 35, 204, 1189, 6930, 40391, 235416, 1372105]
def on_parabola(Y):
    d = 4 * Y + 5
    r = isqrt(d)
    return r * r == d
check("T8e Pell-Y parabola non-intersection below 1.4e6: only Y=1189 lies on n^2+5n+5",
      [Y for Y in Ypell if on_parabola(Y)] == [1189])

print("\nTotal elapsed: %.1fs" % (time.time() - t_start))
print()
print("BATTERY686GK:", "GREEN" if ok else "RED")
print("BATTERY686GK_ALL_GREEN" if ok else "BATTERY686GK_RED")
raise SystemExit(0 if ok else 1)
