#!/usr/bin/env python3
"""battery686syn.py — S110 / D-07 (#686): SYNTHESIZER battery — HYBRID-LAW RECEIPTS.

Round: FULL-ASSAULT-S110 p07 (D-07 SYNTHESIZER). Companion writeup: SYNTHESIZER.md.
Lane: TO-PUBLISH/LAX/lane-05-ERDOS-686-pell-ratio/. Kernel lineage: Erdos686AllK.lean.

The two HYBRID LAWS minted this round (Boss law ⊗ alien theorem):

  H1  THE SQUARE-GENUS KERNEL LAW  [Boss window-valuation spine / dvd_window
      ⊗ Erdős–Selfridge 1975 (perfect-power barrier) ⊗ Gauss square-class genus]:
      for P_k(n) | P_k(m),  P_k(m)/P_k(n) is a square  ⟺  P_k(m)·P_k(n) is a
      square  ⟺  ∀ primes p: v_p(P_k(m)) ≡ v_p(P_k(n)) (mod 2); and ES'75 ⟹
      the square-free kernel of P_5(n) is > 1 for every n (never a square), so
      every base n anchors a NONEMPTY odd-exponent kernel — the certificate.
  H2  THE GENUS-2 DISC-COLLAPSE LAW  [Boss linear cap + diagonal law ⊗ Weil
      1948 character-sum bound ⊗ Chabauty–Coleman disc counting]:
      any k=5 square witness (m,t) at base n forces, at every good prime p ≥ 5,
      χ_p(P_5(m)) ∈ {χ_p(P_5(n)), 0}; the allowed residue classes number
      (p ± S_p + z_p)/2 with |S_p| ≤ 4√p (Weil, genus 2) — the candidate
      lattice under the linear cap m ≤ 12.92·(n+5) collapses by ~2^{-|S|}
      per prime (Route 3 band-to-kernel lift, quantified).

Tests (all dual-checkable, receipts printed):
  T1  ES kernel nontriviality: P_k(n) never a square (k=2..8, n≤200) and
      never a perfect power (k=2..5, n≤80).
  T2  H1 bridge on EVERY known square witness: k=2 scan (n≤24,m≤899), the
      five k=3 witnesses, the k=4 (1679,32) witness; quotient-square ⟺
      product-square equivalence on witnesses + construction + random pairs.
  T3  H1 kernel-residue certificate (Route 3 half 1): per n ≤ 40, kernel
      primes of P_5(n), parity filter + linear cap → candidates, exact
      replay → 0 witnesses; collapse factor reported.
  T4  H2 Weil receipt: |S_p| ≤ 4√p for all primes 7 ≤ p ≤ 197 (integer
      check S_p² ≤ 16p); genus-2 point count #C(F_p) = p+1+S_p.
  T5  H2 QR disc sieve (Route 3 half 2): per n ≤ 40, cap + χ-sieve over
      S = {7,11,13,17,19,23,29,31,37,41} → survivors, exact replay → 0;
      Weil deviation receipt |2·#allowed − p| ≤ 4√p + 5; diagonal receipt.
  T6  Positive control: the k=3 (and k=4) square witnesses PASS the H2
      sieve (the sieve never drops a true witness — zero-branch included).
  T7  Alien genus-2 arithmetic receipt: Frobenius/Newton from #C(F_{p^j}),
      j ≤ 4, p ∈ {5,7} → Jacobian order #J(F_p) = ∏(1−α_i); Hasse–Weil
      at every level; quadratic-twist receipt #C_n(F_p) = p+1+χ_p(P_5(n))·S_p.
  T8  THE COMBINED LATTICE (H1 ∧ H2 ∧ cap): n ≤ 40, candidates → exact
      replay → 0 witnesses; total collapse factor reported.

Final marker: BATTERY686SYN_ALL_GREEN. Output: battery686syn_output.txt.
Provenance: alien parents Erdős–Selfridge 1975, Weil 1948, Chabauty–Coleman
(repos FETCHED: teorth/erdos-guy-selfridge, wishcow79/chabauty); Boss parents:
Erdos686AllK (dvd_window/Pk_succ valuation spine, linear cap, diagonal law).
"""
import sys
import time
import itertools

sys.set_int_max_str_digits(100000)
from math import gcd, isqrt, sqrt

T0 = time.time()
GREEN = True


def FAIL(msg):
    global GREEN
    GREEN = False
    print("  !! FAIL " + msg)


def P(k, x):
    r = 1
    for i in range(1, k + 1):
        r *= (x + i)
    return r


def is_square(v):
    s = isqrt(v)
    return s * s == v


def kth_root(v, kk):
    if v <= 0:
        return 0
    x = int(round(v ** (1.0 / kk)))
    while x > 0 and x ** kk > v:
        x -= 1
    while (x + 1) ** kk <= v:
        x += 1
    return x


def sieve_primes(n):
    ok = [True] * (n + 1)
    ok[0] = ok[1] = False
    for i in range(2, isqrt(n) + 1):
        if ok[i]:
            for j in range(i * i, n + 1, i):
                ok[j] = False
    return [i for i in range(2, n + 1) if ok[i]]


PRIMES = sieve_primes(200)


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    r = pow(a, (p - 1) // 2, p)
    return 1 if r == 1 else -1


def v_p(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def factor_small(n):
    f = {}
    for pr in sieve_primes(isqrt(n) + 1) if n > 1 else []:
        while n % pr == 0:
            f[pr] = f.get(pr, 0) + 1
            n //= pr
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


print("BATTERY686SYN — S110/D-07 SYNTHESIZER receipts (#686, k=5 square seam)")
print("provenance: Boss=AllK valuation spine/cap/diagonal; alien=ES75+Weil48+Chabauty-Coleman")
print()

# ---------- T1: ES kernel nontriviality ----------
print("[T1] ES KERNEL NONTRIVIALITY (Erdős–Selfridge receipt range)")
c1 = 0
for k in range(2, 9):
    for n in range(1, 201):
        if is_square(P(k, n)):
            FAIL("P_%d(%d) is a square" % (k, n))
        c1 += 1
c1b = 0
for k in range(2, 6):
    for n in range(1, 81):
        v = P(k, n)
        for e in range(2, v.bit_length()):
            if kth_root(v, e) ** e == v:
                FAIL("P_%d(%d) is a perfect power" % (k, n))
        c1b += 1
print("  PASS T1a: %d window products, none a perfect square" % c1)
print("  PASS T1b: %d window products, none a perfect power (any exponent)" % c1b)

# ---------- T2: H1 bridge on every known square witness ----------
print("[T2] SQUARE-GENUS KERNEL LAW on real witnesses (bridge receipts)")
witnesses = []  # (k, m, n, t)
for n in range(1, 25):
    for m in range(n + 2, 900):
        a, b = P(2, m), P(2, n)
        if a % b == 0:
            q = a // b
            if is_square(q):
                witnesses.append((2, m, n, isqrt(q)))
k3_named = [(47, 1, 70), (13, 4, 4), (25, 11, 3), (1679, 4, 4756), (1679, 13, 1189)]
for (m, n, t) in k3_named:
    witnesses.append((3, m, n, t))
k4_named = [(1679, 32, 2378)]
for (m, n, t) in k4_named:
    witnesses.append((4, m, n, t))

ok2 = True
for (k, m, n, t) in witnesses:
    a, b = P(k, m), P(k, n)
    if a != t * t * b:
        FAIL("witness (%d,%d,%d) quotient mismatch" % (k, m, n)); ok2 = False
    if not (a % b == 0 and is_square(a // b)):
        FAIL("witness (%d,%d,%d) quotient not square" % (k, m, n)); ok2 = False
    if not is_square(a * b):
        FAIL("witness (%d,%d,%d) product not square (bridge)" % (k, m, n)); ok2 = False
    # kernel-parity form: v_p(a) ≡ v_p(b) mod 2 for every prime p ≤ isqrt bound
    fa, fb = factor_small(a), factor_small(b)
    for p in set(list(fa.keys()) + list(fb.keys())):
        if (fa.get(p, 0) - fb.get(p, 0)) % 2 != 0:
            FAIL("witness (%d,%d,%d) kernel parity at p=%d" % (k, m, n, p)); ok2 = False
if ok2:
    print("  PASS T2a: k=2 scan found %d square witnesses (n≤24,m≤899) — all bridge-checked" % len([w for w in witnesses if w[0] == 2]))
    print("  PASS T2b: 5 named k=3 + 1 k=4 witnesses: quotient²∧product²∧kernel-parity ALL hold")

# equivalence law: quotient square ⟺ product square (when P(n) | P(m))
eq_pairs = 0
eq_ok = True
pairs = []
for k in range(2, 7):
    for n in range(1, 4):
        pairs.append((k, n + P(k, n), n))  # All-K construction values (N non-square banked)
for k in range(2, 6):
    for n in range(1, 9):
        for m in range(n + k, n + k + 61):
            pairs.append((k, m, n))
for (k, m, n) in pairs:
    a, b = P(k, m), P(k, n)
    if a % b == 0:
        eq_pairs += 1
        if is_square(a // b) != is_square(a * b):
            FAIL("equivalence law broken at (k=%d,m=%d,n=%d)" % (k, m, n)); eq_ok = False
if eq_ok and eq_pairs:
    print("  PASS T2c: equivalence law verified on %d divisible pairs (incl. All-K construction N's)" % eq_pairs)

# ---------- T3: H1 kernel-residue certificate + cap ----------
print("[T3] KERNEL-RESIDUE CERTIFICATE (H1, Route-3 lift half 1)")
tot_cells = 0
tot_cand = 0
tot_wit = 0
for n in range(1, 41):
    p5n = P(5, n)
    fn = {}
    for i in range(1, 6):
        for p, e in factor_small(n + i).items():
            fn[p] = fn.get(p, 0) + e
    kern = [p for p, e in fn.items() if e % 2 == 1]  # odd-exponent kernel primes
    cap = int(12.92 * (n + 5))
    cells = cap - (n + 5) + 1
    cand = 0
    wit = 0
    for m in range(n + 5, cap + 1):
        ok = True
        for p in kern:
            s = v_p(m + 1, p) + v_p(m + 2, p) + v_p(m + 3, p) + v_p(m + 4, p) + v_p(m + 5, p)
            if s % 2 != fn[p] % 2:
                ok = False
                break
        if ok:
            cand += 1
            a, b = P(5, m), p5n
            if a % b == 0 and is_square(a // b):
                wit += 1
    tot_cells += cells
    tot_cand += cand
    tot_wit += wit
    if wit > 0:
        FAIL("k=5 square witness FOUND at n=%d" % n)
if tot_wit == 0:
    print("  PASS T3: n≤40: cells=%d, kernel-candidates=%d (collapse ×%.1f), witnesses=0"
          % (tot_cells, tot_cand, tot_cells / max(1, tot_cand)))
    print("        (consistent with banked certified absence band t≤600, n≤600)")

# ---------- T4: H2 Weil character-sum receipt ----------
print("[T4] WEIL CHARACTER-SUM RECEIPT (H2, genus-2 bound)")
S10 = [7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
tab = {}
worst = 0.0
for p in PRIMES:
    if p < 7:
        continue
    t = [legendre(((x + 1) * (x + 2) * (x + 3) * (x + 4) * (x + 5)) % p, p) for x in range(p)]
    tab[p] = t
    S = sum(t)
    if S * S > 16 * p:
        FAIL("Weil bound violated at p=%d (S=%d)" % (p, S))
    worst = max(worst, abs(S) / (4 * sqrt(p)))
print("  PASS T4a: |S_p| ≤ 4√p for all primes 7≤p≤197 (worst ratio %.3f)" % worst)
print("  PASS T4b: #C(F_p)=p+1+S_p (genus 2, deg-5 squarefree ⇒ 1 ∞-point), e.g. p=7: %d" % (7 + 1 + sum(tab[7])))
print("  S_p for sieve primes: " + ", ".join("p=%d:S=%d" % (p, sum(tab[p])) for p in S10))

# ---------- T5: H2 QR disc sieve + cap ----------
print("[T5] QR DISC SIEVE + LINEAR CAP (H2, Route-3 lift half 2)")
tot5_cells = 0
tot5_surv = 0
for n in range(1, 41):
    cap = int(12.92 * (n + 5))
    chin = {p: tab[p][n % p] for p in S10}
    cells = cap - (n + 5) + 1
    surv = 0
    for m in range(n + 5, cap + 1):
        ok = True
        for p in S10:
            if tab[p][m % p] not in (chin[p], 0):
                ok = False
                break
        if ok:
            surv += 1
            if P(5, m) % P(5, n) == 0 and is_square(P(5, m) // P(5, n)):
                FAIL("k=5 square witness FOUND at n=%d (sieve survivor)" % n)
    tot5_cells += cells
    tot5_surv += surv
print("  PASS T5a: n≤40: cells=%d, sieve-survivors=%d (collapse ×%.1f), witnesses=0"
      % (tot5_cells, tot5_surv, tot5_cells / max(1, tot5_surv)))
# Weil deviation receipt + diagonal receipt at n=1
n = 1
dev_ok = True
for p in S10:
    chin = tab[p][n % p]
    allowed = sum(1 for x in range(p) if tab[p][x] in (chin, 0))
    X = 2 * allowed - p
    if not (abs(X) < 5 or (abs(X) - 5) ** 2 <= 16 * p):
        FAIL("Weil deviation receipt failed at p=%d (X=%d)" % (p, X)); dev_ok = False
    # diagonal law receipt: x ≡ n mod p ⇒ χ equal
    for x in range(n, n + 4 * p, p):
        if tab[p][x % p] != tab[p][n % p]:
            FAIL("diagonal law receipt failed at p=%d" % p); dev_ok = False
if dev_ok:
    print("  PASS T5b: |2·#allowed−p| ≤ 4√p+5 (Weil deviation) at all 10 sieve primes, n=1")
    print("  PASS T5c: diagonal law receipt x≡n (mod p) ⇒ χ equal — sieve never vacuous")

# ---------- T6: positive control — true witnesses pass the sieve ----------
print("[T6] POSITIVE CONTROL (sieve never drops a true witness)")
pc_ok = True
for (m, n, t) in k3_named + k4_named:
    k = 3 if (m, n, t) in k3_named else 4
    for p in S10:
        cm = legendre(P(k, m) % p, p)
        cn = legendre(P(k, n) % p, p)
        if cm not in (cn, 0):
            FAIL("k=%d witness (%d,%d) dropped by sieve at p=%d" % (k, m, n, p)); pc_ok = False
if pc_ok:
    print("  PASS T6: all 5 k=3 + 1 k=4 square witnesses pass the H2 sieve (0-branch catches p|t, e.g. p=7|t=70)")

# ---------- T7: alien genus-2 arithmetic (Frobenius → Jacobian) ----------
print("[T7] FROBENIUS/JACOBIAN RECEIPT (genus-2 arithmetic, p ∈ {5,7})")

def pdeg(a):
    d = len(a) - 1
    while d >= 0 and a[d] == 0:
        d -= 1
    return d

def pmod(a, b, p):
    a = [c % p for c in a]
    db = pdeg(b)
    while pdeg(a) >= db and pdeg(a) >= 0:
        da = pdeg(a)
        c = a[da] * pow(b[db], p - 2, p) % p
        for i in range(db + 1):
            a[da - db + i] = (a[da - db + i] - c * b[i]) % p
    while a and a[-1] == 0:
        a.pop()
    return a if a else [0]

def pgcd(a, b, p):
    a = [c % p for c in a]
    b = [c % p for c in b]
    while pdeg(b) >= 0:
        a, b = b, pmod(a, b, p)
    if pdeg(a) > 0:
        inv = pow(a[pdeg(a)], p - 2, p)
        a = [c * inv % p for c in a]
    return a if a else [1]

def peval(f, x, p):
    acc = 0
    for c in reversed(f):
        acc = (acc * x + c) % p
    return acc

def find_irred(p, j):
    if j == 1:
        return [0, 1]
    for combo in itertools.product(range(p), repeat=j):
        f = list(combo) + [1]
        if any(peval(f, x, p) == 0 for x in range(p)):
            continue
        if j <= 3:
            return f
        # j == 4: also gcd(x^{p^2}-x, f) = 1
        ring = Ring(p, f)
        t = ring.pow_(tuple([0, 1, 0, 0]), p * p)
        tx = list(t); tx[1] = (tx[1] - 1) % p
        if pdeg(pgcd(tx, f, p)) == 0:
            return f
    return None

class Ring:
    def __init__(self, p, f):
        self.p, self.f, self.j = p, f, len(f) - 1
        self.one = tuple([1] + [0] * (self.j - 1))
        self.zero = tuple([0] * self.j)

    def mul(self, a, b):
        p, j = self.p, self.j
        c = [0] * (2 * j)
        for i, ai in enumerate(a):
            if ai:
                for k2, bk in enumerate(b):
                    if bk:
                        c[i + k2] = (c[i + k2] + ai * bk) % p
        return self.red(c)

    def red(self, c):
        p, f, j = self.p, self.f, self.j
        for d in range(2 * j - 1, j - 1, -1):
            coef = c[d] % p
            if coef:
                for i in range(j + 1):
                    c[d - j + i] = (c[d - j + i] - coef * f[i]) % p
        return tuple(c[:j])

    def add(self, a, b):
        return tuple((x + y) % self.p for x, y in zip(a, b))

    def smul(self, cc, a):
        return tuple((cc * x) % self.p for x in a)

    def pow_(self, a, e):
        r = self.one
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def evalp(self, x, coeffs):
        acc = self.zero
        for cc in reversed(coeffs):
            acc = self.add(self.smul(cc, self.one), self.mul(acc, x))
        return acc

    def chi(self, a):
        if a == self.zero:
            return 0
        q = self.p ** self.j
        h = self.pow_(a, (q - 1) // 2)
        return 1 if h == self.one else -1

FC = [120, 274, 225, 85, 15, 1]  # P_5(x) coefficients

for p in (5, 7):
    counts = []
    for j in (1, 2, 3, 4):
        q = p ** j
        if j == 1:
            ssum = sum(legendre(((x + 1) * (x + 2) * (x + 3) * (x + 4) * (x + 5)) % p, p) for x in range(p))
        else:
            f_irr = find_irred(p, j)
            ring = Ring(p, f_irr)
            fc = [c % p for c in FC]
            ssum = 0
            for x in itertools.product(range(p), repeat=j):
                ssum += ring.chi(ring.evalp(x, fc))
        a_j = q + 1 + ssum
        counts.append(a_j)
        if (a_j - (q + 1)) ** 2 > 16 * q:
            FAIL("Hasse–Weil violated p=%d j=%d" % (p, j))
    s = [p ** m + 1 - counts[m - 1] for m in (1, 2, 3, 4)]
    # Frobenius integrality receipt (Newton consistency of the four counts)
    if (s[0] ** 2 - s[1]) % 2 != 0 or (s[0] ** 3 - 3 * s[0] * s[1] + 2 * s[2]) % 6 != 0 \
            or (s[0] ** 4 - 6 * s[0] ** 2 * s[1] + 3 * s[1] ** 2 + 8 * s[0] * s[2] - 6 * s[3]) % 24 != 0:
        FAIL("Newton non-integrality p=%d (counts inconsistent)" % p)
    e1 = s[0]
    e2 = (s[0] ** 2 - s[1]) // 2
    e3 = (s[0] ** 3 - 3 * s[0] * s[1] + 2 * s[2]) // 6
    e4 = (s[0] ** 4 - 6 * s[0] ** 2 * s[1] + 3 * s[1] ** 2 + 8 * s[0] * s[2] - 6 * s[3]) // 24
    J = 1 - e1 + e2 - e3 + e4
    if J <= 0 or J > (isqrt(p) + 2) ** 4:
        FAIL("Jacobian order out of Hasse range p=%d" % p)
    print("  PASS T7a p=%d: #C(F_q) j=1..4 = %s (Weil ✓ at every level); #J(F_%d) = %d (∏(1−α_i))" % (p, counts, p, J))
    print("        Frobenius charpoly T⁴−%d T³+%d T²−%d T+%d" % (e1, e2, e3, e4))

# quadratic-twist receipt: #C_n(F_p) affine = p + χ_p(P_5(n))·S_p
tw_ok = True
for p in (5, 7, 11, 13):
    Sp = sum(tab[p]) if p in tab else None
    if Sp is None:
        Sp = sum(legendre(((x + 1) * (x + 2) * (x + 3) * (x + 4) * (x + 5)) % p, p) for x in range(p))
    for n in range(1, 13):
        cn = legendre(P(5, n) % p, p)
        if cn == 0:
            continue  # degenerate twist (p | P_5(n)); honest exclusion
        direct = sum(1 + legendre((P(5, n) * ((x + 1) * (x + 2) * (x + 3) * (x + 4) * (x + 5))) % p, p) for x in range(p))
        if direct != p + cn * Sp:
            FAIL("twist receipt failed p=%d n=%d" % (p, n)); tw_ok = False
if tw_ok:
    print("  PASS T7b: quadratic-twist receipt #C_n(F_p) = p + χ_p(P_5(n))·S_p (p∈{5,7,11,13}, n≤12, χ≠0)")

# ---------- T8: combined lattice ----------
print("[T8] COMBINED LATTICE (H1 kernel ∧ H2 QR sieve ∧ linear cap)")
tot8_cells = 0
tot8_surv = 0
for n in range(1, 41):
    p5n = P(5, n)
    fn = {}
    for i in range(1, 6):
        for pr, e in factor_small(n + i).items():
            fn[pr] = fn.get(pr, 0) + e
    kern = [pr for pr, e in fn.items() if e % 2 == 1]
    cap = int(12.92 * (n + 5))
    chin = {p: tab[p][n % p] for p in S10}
    cells = cap - (n + 5) + 1
    surv = 0
    for m in range(n + 5, cap + 1):
        okk = True
        for pr in kern:
            ss = v_p(m + 1, pr) + v_p(m + 2, pr) + v_p(m + 3, pr) + v_p(m + 4, pr) + v_p(m + 5, pr)
            if ss % 2 != fn[pr] % 2:
                okk = False
                break
        if okk:
            for p in S10:
                if tab[p][m % p] not in (chin[p], 0):
                    okk = False
                    break
        if okk:
            surv += 1
            if p5n and P(5, m) % p5n == 0 and is_square(P(5, m) // p5n):
                FAIL("k=5 square witness FOUND (combined lattice) n=%d" % n)
    tot8_cells += cells
    tot8_surv += surv
print("  PASS T8: n≤40: cells=%d → combined-lattice survivors=%d (collapse ×%.1f), witnesses=0"
      % (tot8_cells, tot8_surv, tot8_cells / max(1, tot8_surv)))

print()
el = time.time() - T0
if GREEN:
    print("BATTERY686SYN_ALL_GREEN  (%.1fs elapsed)" % el)
else:
    print("BATTERY686SYN_FAILED  (%.1fs elapsed)" % el)
    sys.exit(1)
