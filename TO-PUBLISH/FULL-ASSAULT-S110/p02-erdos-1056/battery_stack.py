#!/usr/bin/env python3
"""BATTERY1056_STACK — FULL ASSAULT S110 / D-02 (SYNTHESIZER)

Certifies the two HYBRID LAWS minted this round (SYNTHESIZER.md §3):

  H1 — LADDER-FILTER EQUIVALENCE  [Boss E1/E7 register ⊗ DM_1056.lean
      (DeepMind Formal Conjectures, vendored TO-PUBLISH/deepmind-vendor-S108)]:
      AllModProdEqualsOne p b with k half-open intervals ⟺ k+1 equal-value
      hits at indices b_i − 1 (telescoping on v_{j+1} = (j+1)·v_j);
      the Noll–Simmons `∀ᶠ k in Filter.atTop` form ⟺ sup M = ∞.
  H2 — STØRMER-SEED STACK LAW  [Boss F8/F9/F10e/E6 ⊗ Størmer 1897 ⊗ Schur 1929]:
      same-sign double divisors ⟺ tail unit interval ∏[n+1,m] ≡ 1 (mod p);
      window stack primes = finite, decidable gcd-lattice certificates.

Dual method: batteries are EVIDENCE, never the kill. Kills are the doc-layer
same-breath derivations in SYNTHESIZER.md §3.
"""
import time
from math import gcd, isqrt

T0 = time.time()
LOG = []


def log(s=""):
    print(s)
    LOG.append(s)


GREEN = [0]
RED = [0]


def check(name, cond, detail=""):
    if cond:
        GREEN[0] += 1
        log(f"[GREEN] {name} {detail}")
    else:
        RED[0] += 1
        log(f"[RED]   {name} {detail}")
    return cond


# ---------------------------------------------------------------- utilities
def sieve(limit):
    bs = bytearray([1]) * limit
    bs[0] = bs[1] = 0
    for i in range(2, isqrt(limit - 1) + 1):
        if bs[i]:
            bs[i * i::i] = bytearray(len(range(i * i, limit, i)))
    return [i for i in range(limit) if bs[i]]


PRIMES20K = sieve(20000)
PR6 = sieve(3000000)


def is_pprime(n):
    """Miller–Rabin: deterministic < 3.3e24 on these bases; probable above."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        ok = False
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                ok = True
                break
        if not ok:
            return False
    return True


def factmod(p, n):
    v = 1
    for j in range(1, n + 1):
        v = v * j % p
    return v


def interval_product_mod(a, b, p):
    """∏[a, b] inclusive, mod p."""
    v = 1
    for n in range(a, b + 1):
        v = v * n % p
    return v


def walk(p, track_hist=False):
    """Chain j = 1..p−1. Returns interior event positions ([2, p−3] with
    v = ±1), full multiplicities mult(1), mult(−1), and optional histogram."""
    v = 1
    pos1 = []
    posm = []
    m1 = 0
    mm1 = 0
    cnt = [0] * p if track_hist else None
    for j in range(1, p):
        v = v * j % p
        if track_hist:
            cnt[v] += 1
        if v == 1:
            m1 += 1
            if 2 <= j <= p - 3:
                pos1.append(j)
        elif v == p - 1:
            mm1 += 1
            if 2 <= j <= p - 3:
                posm.append(j)
    return pos1, posm, m1, mm1, cnt


def full_hits(p):
    """All j ∈ [1, p−1] with v_j = ±1 (the Lean hitList convention)."""
    v = 1
    h1 = []
    hm = []
    for j in range(1, p):
        v = v * j % p
        if v == 1:
            h1.append(j)
        elif v == p - 1:
            hm.append(j)
    return h1, hm


def classes(p, pos1, posm):
    """Register classes from interior event positions (E1's A₊/A₋/B/c/c′)."""
    ev = {j: 1 for j in pos1}
    for j in posm:
        ev[j] = -1
    m = (p - 1) // 2
    c = 1 if (p % 4 == 3 and ev.get(m) == 1) else 0
    cp = 1 if (p % 4 == 3 and ev.get(m) == -1) else 0
    Aplus = Aminus = B = viol = 0
    seen = set()
    pairs = []
    for j in sorted(ev):
        if j in seen or j == m:
            continue
        k = p - 1 - j
        if k not in ev:
            viol += 1          # T2 violation: mirror of an event must be an event
            continue
        seen.update((j, k))
        if j % 2 == 1:
            if ev[k] != ev[j]:
                viol += 1
            elif ev[j] == 1:
                Aplus += 1
                pairs.append(("A+", j, k))
            else:
                Aminus += 1
                pairs.append(("A-", j, k))
        else:
            if ev[k] != -ev[j]:
                viol += 1
            else:
                B += 1
                pairs.append(("B", j, k))
    return c, cp, Aplus, Aminus, B, viol, pairs


# ---------------------------------------------------------------- R1: H1 bridge
log("=" * 72)
log("R1 — H1 LADDER-FILTER BRIDGE: DM_1056 textbook instances ⟺ equal-hit systems")
log("=" * 72)

# DM_1056.lean variants.k2: AllModProdEqualsOne 11 ![3, 5, 8]
b2 = [3, 5, 8]
prods = [interval_product_mod(b2[i], b2[i + 1] - 1, 11) for i in (0, 1)]
check("R1a DM k=2 intervals ≡ 1 (mod 11)", prods == [1, 1], f"products {prods}")
hits = [b - 1 for b in b2]
vals = [factmod(11, i) for i in hits]
check("R1b boundary hits equal (value 2)", vals == [2, 2, 2],
      f"v at {hits} = {vals}")
pos1, posm, m1, mm1, cnt = walk(11, True)
M11 = max(cnt[1:]); a11 = cnt[1:].index(M11) + 1
v2hits = [j for j in range(1, 11) if factmod(11, j) == 2]
check("R1c DM k=2 IS the banked k=2 witness (M(11)=3 on value 2)",
      M11 == 3 and a11 == 2 and v2hits == [2, 4, 7],
      f"M={M11} argval={a11} value-2 hits {v2hits}")
c, cp, Ap, Am, B, viol, pr = classes(11, pos1, posm)
check("R1d E1 on 11 (register)", m1 == 2 + c + 2 * Ap + B and mm1 == 1 + cp + 2 * Am + B,
      f"mult(1)={m1} mult(−1)={mm1} c'={cp} A+={Ap} A−={Am} B={B}")

# DM_1056.lean variants.k3: AllModProdEqualsOne 17 ![2, 6, 12, 16] (Makowski)
b3 = [2, 6, 12, 16]
prods = [interval_product_mod(b3[i], b3[i + 1] - 1, 17) for i in (0, 1, 2)]
check("R1e DM k=3 (Makowski) intervals ≡ 1 (mod 17)", prods == [1, 1, 1],
      f"products {prods}")
hits = [b - 1 for b in b3]
vals = [factmod(17, i) for i in hits]
check("R1f boundary hits equal (value 1)", vals == [1, 1, 1, 1],
      f"v at {hits} = {vals}")
h1, hm = full_hits(17)
check("R1g DM k=3 IS the banked k=3 witness", h1 == [1, 5, 11, 15],
      f"hitList 17 1 = {h1} (banked [1, 5, 11, 15])")

# ---------------------------------------------------------------- R2: H2 D2 seeds
log("")
log("=" * 72)
log("R2 — H2 STØRMER-SEED D2 CERTIFICATES: the banked double-divisor stacks")
log("=" * 72)

# 23 | 4!−1 ∧ 23 | 8!−1  (same-sign, even n,m → B-stack, M = 5)
check("R2a 23 | 4!−1 ∧ 23 | 8!−1", factmod(23, 4) == 1 and factmod(23, 8) == 1,
      f"v4={factmod(23, 4)} v8={factmod(23, 8)}")
check("R2b tail law ∏[5,8] ≡ 1 (mod 23)", interval_product_mod(5, 8, 23) == 1,
      f"prod={interval_product_mod(5, 8, 23)}")
h1, hm = full_hits(23)
pos1, posm, m1, mm1, cnt = walk(23, True)
c, cp, Ap, Am, B, viol, pr = classes(23, pos1, posm)
M23 = max(cnt[1:])
check("R2c 23 register: B=2, c=1, mult(1)=5=M", B == 2 and c == 1 and m1 == 5 and M23 == 5,
      f"B={B} c={c} mult(1)={m1} mult(−1)={mm1} M={M23} pairs={pr}")
check("R2d 23 hit lists (banked)", h1 == [1, 4, 8, 11, 21] and hm == [14, 18, 22],
      f"+1 {h1} −1 {hm}")

# 61 | 8!+1 ∧ 61 | 16!+1  (same-sign −1, even → B-stack of 3)
check("R2e 61 | 8!+1 ∧ 61 | 16!+1",
      factmod(61, 8) == 60 and factmod(61, 16) == 60,
      f"v8={factmod(61, 8)} v16={factmod(61, 16)}")
check("R2f tail law ∏[9,16] ≡ 1 (mod 61)", interval_product_mod(9, 16, 61) == 1,
      f"prod={interval_product_mod(9, 16, 61)}")
pos1, posm, m1, mm1, cnt = walk(61, True)
c, cp, Ap, Am, B, viol, pr = classes(61, pos1, posm)
M61 = max(cnt[1:])
check("R2g 61 register: B=3, M=5 (banked)", B == 3 and M61 == 5,
      f"B={B} mult(1)={m1} mult(−1)={mm1} M={M61} pairs={pr}")

# 661: the B=4 stack (banked giant)
pos1, posm, m1, mm1, cnt = walk(661, True)
c, cp, Ap, Am, B, viol, pr = classes(661, pos1, posm)
M661 = max(cnt[1:])
log(f"       661 events: pairs={pr} c={c} c'={cp} B={B} M={M661} "
    f"mult(1)={m1} mult(−1)={mm1}")
check("R2h 661 register: B=4 (banked)", B == 4, f"B={B} M={M661}")
check("R2i 8!+1 = 61·661 → 661 | 8!+1", factmod(661, 8) == 660, f"v8={factmod(661, 8)}")

# Route-2 flank: the 719 equal-product identity (disjoint, NON-adjacent)
log("")
log("       Flank: 719 = 720 − 1, the equal-product identity [2,6] = [8,10] = 720")
check("R2j 719 prime", 719 in PRIMES20K, "")
check("R2k both blocks ≡ 1 (mod 719)",
      interval_product_mod(2, 6, 719) == 1 and interval_product_mod(8, 10, 719) == 1,
      "∏[2,6]=∏[8,10]=720 ≡ 1")
check("R2l NON-adjacent: v6=1, v10=7 (two 2-systems, not one 4-system)",
      factmod(719, 6) == 1 and factmod(719, 10) == 7,
      f"v6={factmod(719, 6)} v10={factmod(719, 10)}")
check("R2m B pair {6, 712} of 719 (T2 mirror)", factmod(719, 712) == 718,
      f"v712={factmod(719, 712)}")
pos1, posm, m1, mm1, cnt = walk(719, True)
M719 = max(cnt[1:])
a719 = cnt[1:].index(M719) + 1
log(f"       719 histogram: M={M719} at value {a719} (banked F8 '6 → 719' data point)")

# ---------------------------------------------------------------- R3: lattice
log("")
log("=" * 72)
log("R3 — H2 WINDOW LATTICE (n ≤ 40): gcd(n!∓1, m!∓1) seeds, all four sign combos")
log("=" * 72)
NW = 40
FAC = [1] * (NW + 1)
for i in range(1, NW + 1):
    FAC[i] = FAC[i - 1] * i
Ams = [FAC[n] - 1 for n in range(NW + 1)]   # n! − 1  (event ε = +1)
Aps = [FAC[n] + 1 for n in range(NW + 1)]   # n! + 1  (event ε = −1)


def split_factors(g):
    out = []
    for q in PR6:
        if q * q > g:
            break
        while g % q == 0:
            out.append((q, False))
            g //= q
    if g > 1:
        out.append((g, g > PR6[-1] ** 2))   # residue flag: possibly composite
    return out


lat = {}       # factor -> set of (n, ε)   [ε = value of v_n: +1 or −1]
lat_pairs = 0
for n in range(3, NW + 1):
    for m in range(n + 2, NW + 1):
        for en, em in ((1, 1), (-1, -1), (1, -1), (-1, 1)):
            g = gcd(Ams[n] if en == 1 else Aps[n], Ams[m] if em == 1 else Aps[m])
            if g > 1:
                lat_pairs += 1
                for f, resid in split_factors(g):
                    if not resid or f < 20000:
                        lat.setdefault(f, set()).update({(n, en), (m, em)})

cross_viol = tail_viol = degen_viol = 0
rows = []
for f in sorted(lat):
    mems = sorted(lat[f])
    gen = [(n, e) for (n, e) in mems if f >= n + 3]
    deg = [(n, e) for (n, e) in mems if f < n + 3]
    for (n, e) in mems:
        if factmod(f, n) != (1 if e == 1 else f - 1):
            cross_viol += 1
        if f == n + 1 and e != -1:
            degen_viol += 1
        if f == n + 2 and e != 1:
            degen_viol += 1
    for i in range(len(mems)):
        for j in range(i + 1, len(mems)):
            (ni, ei), (nj, ej) = mems[i], mems[j]
            same = (ei == ej)
            got = interval_product_mod(ni + 1, nj, f)
            if got != (1 if same else f - 1):
                tail_viol += 1
    rows.append((f, len(gen), gen, deg, is_pprime(f)))

check("R3a lattice certificates: every (n, ε) satisfies n! ≡ ε (mod f)",
      cross_viol == 0, f"members={sum(len(r[2]) + len(r[3]) for r in rows)} violations={cross_viol}")
check("R3b tail law on EVERY lattice pair: ∏[n_i+1, n_j] ≡ ε_i·ε_j",
      tail_viol == 0, f"pairs verified, violations={tail_viol}")
check("R3c degeneracy labels (anchor-dual f=n+1 ⇒ ε=−1; spine f=n+2 ⇒ ε=+1)",
      degen_viol == 0, f"violations={degen_viol}")

log("       WINDOW-40 STACK TABLE (genuine events, f ≥ n+3):")
maxdepth = 0
for f, d, gen, deg, isp in sorted(rows, key=lambda r: (-r[1], r[0])):
    if d >= 1:
        tag = "prime" if isp else "composite-residue?"
        degs = f" degenerates={deg}" if deg else ""
        log(f"         f={f} [{tag}] depth={d} genuine={gen}{degs}")
        maxdepth = max(maxdepth, d)
log(f"       max window-40 stack depth = {maxdepth}  "
    f"(lattice pairs with gcd>1: {lat_pairs})")
check("R3d D2 seeds present (23 and 61 depth ≥ 2)",
      any(f == 23 and d >= 2 for f, d, *_ in rows) and
      any(f == 61 and d >= 2 for f, d, *_ in rows), "")

# ---------------------------------------------------------------- R4/R5: sweeps
log("")
log("=" * 72)
log("R4 — UNIVERSAL SWEEP p < 10000 (full histogram) + R5 band 10000–20000 (events)")
log("=" * 72)


def sweep(lo, hi, track_hist):
    npr = e1v = t2v = e2v = dv = 0
    Fhist = {}
    top = []
    Fbig = []
    Mmax = Mmaxp = Mmaxv = 0
    for p in PRIMES20K:
        if p < 5 or not (lo <= p < hi):
            continue
        pos1, posm, m1, mm1, cnt = walk(p, track_hist)
        c, cp, Ap, Am, B, viol, pairs = classes(p, pos1, posm)
        t2v += viol
        if m1 != 2 + c + 2 * Ap + B or mm1 != 1 + cp + 2 * Am + B:
            e1v += 1
        if B != sum(1 for j in pos1 if j % 2 == 0) or \
           B != sum(1 for j in posm if j % 2 == 0):
            e2v += 1
        if c + cp != (1 if p % 4 == 3 else 0):
            dv += 1
        F = Ap + Am + B + c + cp
        Fhist[F] = Fhist.get(F, 0) + 1
        if F >= 3:
            Fbig.append((p, F, Dn := len(pos1) + len(posm), Ap, Am, B, c, cp))
        if track_hist:
            M = max(cnt[1:])
            arg = cnt[1:].index(M) + 1
            if M > Mmax:
                Mmax, Mmaxp, Mmaxv = M, p, arg
            if M >= 4:
                top.append((M, p, arg))
        npr += 1
    return npr, e1v, t2v, e2v, dv, Fhist, top, Fbig, Mmax, Mmaxp, Mmaxv


n1, e1a, t2a, e2a, da, Fh1, top1, Fbig1, Mm, Mp, Mv = sweep(0, 10000, True)
log(f"R4: primes swept {n1}; E1 violations {e1a}; T2 mirror violations {t2a}; "
    f"E2 pairing violations {e2a}; dichotomy violations {da}")
check("R4a E1/E2/T2/dichotomy ALL CLEAN (p < 10000)",
      e1a == 0 and t2a == 0 and e2a == 0 and da == 0, "")
log(f"     max M = {Mm} at p = {Mp} (value {Mv}); family-event histogram F: {dict(sorted(Fh1.items()))}")
log("     top-M registers (M ≥ 4):")
for M, p, arg in sorted(top1, reverse=True)[:15]:
    tag = ""
    if arg == 19 and M == 6:
        tag = "  ← candidate k=5 rung (value 19, the non-register channel)"
    if arg == 56 and M == 8:
        tag = "  ← candidate k=7 rung (value 56)"
    if arg == 175 and M == 9:
        tag = "  ← candidate k=8 rung (value 175)"
    log(f"       M={M} at p={p} on value {arg}{tag}")
check("R4b 3011 register (banked k=9: A₊=4, extras=8, M=10)",
      any(p == 3011 and M == 10 and arg == 1 for M, p, arg in top1), "")

n2, e1b, t2b, e2b, db, Fh2, _, Fbig2, *_ = sweep(10000, 20000, False)
log(f"R5: band 10000–20000 primes {n2}; E1 violations {e1b}; T2 {t2b}; "
    f"E2 {e2b}; dichotomy {db}")
check("R5a E1/E2/T2/dichotomy ALL CLEAN (10000 ≤ p < 20000)",
      e1b == 0 and t2b == 0 and e2b == 0 and db == 0, "")
log(f"     family-event histogram F (band): {dict(sorted(Fh2.items()))}")
allbig = Fbig1 + Fbig2
log("     stack frontier (F ≥ 3, pair-level family events):")
for p, F, D, Ap, Am, B, c, cp in sorted(allbig, key=lambda t: (-t[1], t[0]))[:14]:
    log(f"       p={p}: F={F} (D_n={D}) A+={Ap} A−={Am} B={B} c={c} c'={cp}")
check("R5b stack frontier F ≥ 4 exists in sweep (the D-ladder data layer)",
      any(F >= 4 for _, F, *_ in allbig), f"max F in sweep = {max(F for _, F, *_ in allbig)}")

# ---------------------------------------------------------------- R6: giants
log("")
log("=" * 72)
log("R6 — GIANT RUNGS (the banked k-ladder witnesses, stack view)")
log("=" * 72)


def giant(p, exp_ap, exp_am, exp_b, exp_c, exp_cpr, exp_m1, exp_mm1, label):
    pos1, posm, m1, mm1, _ = walk(p)
    c, cp, Ap, Am, B, viol, pairs = classes(p, pos1, posm)
    ok = (Ap == exp_ap and Am == exp_am and B == exp_b and c == exp_c and
          cp == exp_cpr and m1 == exp_m1 and mm1 == exp_mm1 and viol == 0 and
          m1 == 2 + c + 2 * Ap + B and mm1 == 1 + cp + 2 * Am + B)
    F = Ap + Am + B + c + cp
    log(f"       {label}: A+={Ap} A−={Am} B={B} c={c} c'={cp} "
        f"mult(1)={m1} mult(−1)={mm1} F(pair-events)={F}")
    return check(f"R6 {label}", ok,
                 f"expected A+={exp_ap} A−={exp_am} B={exp_b} mult(1)={exp_m1} mult(−1)={exp_mm1}")


giant(3011, 4, 0, 0, 0, 1, 10, 2, "3011 (k=9, M=10)")
log("       note: 3011's full two-channel read-out: mult(1) = 10 = M (spine + 4 A₊ pairs),")
log("       mult(−1) = 2 (c′ midpoint {1505} + anchor) — E7 itemized the max channel only.")
giant(52163, 4, 0, 1, 1, 0, 12, 2, "52163 (k=11, M=12)")
giant(2374649, 0, 5, 3, 0, 0, 5, 14, "2374649 (k=13, M=14)")
log("       2374649 pair-level family events F = 5 A₋ + 3 B = 8 (banked rung 8 of D_k)")

# ---------------------------------------------------------------- verdict
log("")
log("=" * 72)
wall = time.time() - T0
if RED[0] == 0:
    log(f"BATTERY1056_STACK_ALL_GREEN — {GREEN[0]} checks, wall {wall:.1f} s")
else:
    log(f"BATTERY1056_STACK_RED — {RED[0]} red / {GREEN[0]} green, wall {wall:.1f} s")
log("=" * 72)

with open("receipts_stack.txt", "w") as fh:
    fh.write("\n".join(LOG) + "\n")
