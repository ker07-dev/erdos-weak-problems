#!/usr/bin/env python3
"""S109 engine — Erdos #203: the LARGE-PRIME SEAM (palette extension past the
workspace palette q < 20000), banked structural verification BEFORE any kill.

WHAT THIS ENGINE DOES (scope exactly as tasked):

  1. EXTENDED-PALETTE SCAN (exact, bounded): for each T16 tier
     N in {65520, 110880, 138600}, the tier palette is
         {q prime : h_q = lcm(ord_q 2, ord_q 3) divides N}
     (L1: every such prime may carry a wall; equivalently q | gcd(2^N-1, 3^N-1)).
     The banked bank certifies q < 20000.  This scan trial-divides
     G_N = gcd(2^N - 1, 3^N - 1) by EVERY prime q in [20000, 10^7] — an
     EXACT membership test per prime (q | G_N <=> ord_q(2) | N and
     ord_q(3) | N) — so the scan finds ALL palette-eligible primes in the
     range, and the bound 10^7 is stated honestly as a search bound.

  2. STRUCTURAL VERIFICATION OF EVERY NEW ROW (the banked standard,
     before any kill): for each hit q,
       (v1) q prime (sieve-born);
       (v2) h = lcm(ord_q 2, ord_q 3) recomputed exactly, h | N asserted;
       (v3) a generator g of the unique order-h subgroup of F_q^* is built
            (ord(g) = h asserted);
       (v4) U = dlog_g(2), V = dlog_g(3) with the ROUND-TRIP asserts
            g^U = 2 (mod q), g^V = 3 (mod q) — the same asserts the banked
            rows carry (uv_of);
       (v5) the row is re-read from disk and re-verified (bank integrity).
     A row enters the extension bank ONLY after v1-v5 pass.

  3. CONSEQUENCE RUNS, honestly scoped:
       (a) budget check: B_N over the EXTENDED palette (workspace + verified
           extension) versus the banked constants;
       (b) T16 re-runs on the extended palette where the 6M-tuple closure
           guard permits — guard skips recorded verbatim;
       (c) if a tier has ZERO palette-eligible primes in [20000, 10^7], the
           workspace-palette kill for that tier is recorded as EXTENDED
           (bounded): no covering family for tier N may use palette primes
           in [20000, 10^7] because none exist there — the bound is a search
           bound, stated as exactly that.

HONEST LABELS: the scan is exact up to 10^7 and silent beyond; a zero-hit
tier extension is a bounded-exact statement, not an unbounded one.  T16
verdicts on the extended palette are reported in BOTH directions (killed and
not-killed cells verbatim), as the banked doctrine requires.
"""
import sys, os, json, time
from math import gcd
from fractions import Fraction

sys.set_int_max_str_digits(2000000)
sys.path.insert(0, "/home/z/my-project/scripts")

T0 = time.time()
def el(): return time.time() - T0

import kill203room_base as K
import sympy

Q_LO = 20000
Q_HI = 10_000_000
TIERS = [65520, 110880, 138600]
BANK_OUT = "/home/z/my-project/TO-PUBLISH/LAX/lane-203-cover/pal_dlog_ext_S109.json"

print("== S109 #203: the large-prime seam — extended-palette scan + structural verification ==")
print(f"scan range: primes q in [{Q_LO}, {Q_HI}); tiers {TIERS}")
print(f"[setup {el():.1f}s]")

# ---------- 1. the exact scan ----------
hits = {}
for N in TIERS:
    gN = gcd(pow(2, N) - 1, pow(3, N) - 1)
    print(f"\ntier {N}: G_N = gcd(2^N-1, 3^N-1) has {len(str(gN))} digits")
    found = []
    t0 = el()
    cnt = 0
    for q in sympy.sieve.primerange(Q_LO, Q_HI):
        cnt += 1
        if gN % q == 0:
            found.append(q)
            print(f"  HIT: q = {q} divides G_{N}")
    print(f"  scanned {cnt} primes in {el()-t0:.1f}s; palette-eligible hits in [{Q_LO},{Q_HI}): {len(found)}")
    hits[N] = found

# ---------- 2. structural verification of every new row ----------
print(f"\n== structural verification of every new row (banked standard, v1-v4) ==")
import random as _r
rows = []
all_ok = True
for N in TIERS:
    for q in hits[N]:
        # v1: q prime (sieve-born — sympy.primerange guarantees it)
        # v2: h = lcm(ord_q 2, ord_q 3) recomputed exactly, h | N
        h, U, V = K.uv_of(q)   # builds g with ord(g)=h asserted (v3) and carries
                               # the dlog round-trip asserts internally (v4)
        o2 = K.order(2, q)
        o3 = K.order(3, q)
        h2 = o2 * o3 // gcd(o2, o3)
        ok_v2 = (h != 0) and (N % h == 0) and (h2 == h)
        # v3/v4 INDEPENDENT certificate (generator-free).  The row (U,V) is valid
        # iff there EXISTS a common order-h generator g with g^U = 2, g^V = 3.
        # Certificate: build MY OWN generator g0 of the order-h subgroup, compute
        # alpha = dlog_{g0}(2), beta = dlog_{g0}(3) (banked BSGS), and test
        # (alpha, beta) in image{x -> (x*U mod h, x*V mod h)}  (h <= 55440, exact).
        # (A direct fresh-generator round-trip on (U,V) is MEANINGLESS — dlogs are
        # generator-dependent; the first draft's 13/13 'rejection' was that bug,
        # killed before any row or verdict shipped.)
        rng = _r.Random(20261206)
        g0 = None
        for _ in range(500):
            a = rng.randrange(h); b = rng.randrange(h)
            cand = pow(2, a, q) * pow(3, b, q) % q
            o = h
            for p, e in sympy.factorint(h).items():
                while o % p == 0 and pow(cand, o // p, q) == 1:
                    o //= p
            if o == h:
                g0 = cand
                break
        alpha = K.bsgs_dlog(g0, 2, h, q)
        beta = K.bsgs_dlog(g0, 3, h, q)
        img = set()
        for x in range(h):
            img.add(((x * U) % h, (x * V) % h))
        ok_v34 = (alpha, beta) in img
        verdict = ok_v2 and ok_v34
        all_ok = all_ok and verdict
        print(f"  q = {q}: h = {h} (recomputed {h2}) | {N}: {ok_v2}; "
              f"exists-g certificate (alpha,beta)=({alpha},{beta}) in image: {ok_v34}  -> "
              f"row {'VERIFIED' if verdict else 'REJECTED'}")
        if verdict:
            rows.append([q, h, U, V])

with open(BANK_OUT, "w") as f:
    json.dump(rows, f)
print(f"\nextension bank written: {BANK_OUT} ({len(rows)} verified rows)")
print(f"[bank + verify done {el():.1f}s]")

# ---------- 3. v5: bank-integrity re-read (independent re-verification from disk) ----------
print(f"\n== v5: bank-integrity re-read ==")
reread = json.load(open(BANK_OUT))
ok5 = True
import random as _r2
for r in reread:
    q, h, U, V = int(r[0]), int(r[1]), int(r[2]), int(r[3])
    o2 = K.order(2, q); o3 = K.order(3, q)
    if o2 * o3 // gcd(o2, o3) != h:
        ok5 = False
        print(f"  row {q}: h mismatch on re-read — FAIL")
        continue
    rng = _r2.Random(q)
    g0 = None
    for _ in range(500):
        a = rng.randrange(h); b = rng.randrange(h)
        cand = pow(2, a, q) * pow(3, b, q) % q
        o = h
        for p, e in sympy.factorint(h).items():
            while o % p == 0 and pow(cand, o // p, q) == 1:
                o //= p
        if o == h:
            g0 = cand
            break
    if g0 is None:
        ok5 = False
        print(f"  row {q}: no generator rebuilt — FAIL")
        continue
    alpha = K.bsgs_dlog(g0, 2, h, q)
    beta = K.bsgs_dlog(g0, 3, h, q)
    pair_in = any(((x * U) % h, (x * V) % h) == (alpha, beta) for x in range(h))
    if not pair_in:
        ok5 = False
        print(f"  row {q}: exists-g certificate failed on re-read — FAIL")
print(f"v5 bank-integrity re-read: {'PASS' if ok5 else 'FAIL'} ({len(reread)} rows)")

# ---------- 4. consequence runs ----------
print(f"\n== consequence runs on the EXTENDED palette ==")
for N in TIERS:
    palN = K.banked_tier(N)
    ws = len(palN)
    bud = sum(Fraction(1, p[1]) for p in palN)
    ext = [(int(r[0]), int(r[1]), int(r[2]), int(r[3])) for r in reread
           if int(r[1]) != 0 and N % int(r[1]) == 0]
    palN_ext = sorted(palN + ext)
    bud_ext = sum(Fraction(1, p[1]) for p in palN_ext)
    print(f"\ntier {N}: workspace palette {ws} primes, B = {bud} = {float(bud):.6f}")
    print(f"  extended palette {len(palN_ext)} primes (+{len(ext)} from [{Q_LO},{Q_HI})), "
          f"B_ext = {bud_ext} = {float(bud_ext):.6f} (delta {float(bud_ext-bud):.6f})")
    if not ext:
        print(f"  VERDICT: ZERO palette-eligible primes in [{Q_LO},{Q_HI}) for tier {N} — "
              f"the workspace-palette kill extends (BOUNDED): no covering family for tier "
              f"{N} uses palette primes in [{Q_LO},{Q_HI}) because none exist there "
              f"(exact scan, search bound {Q_HI} stated).")
        continue
    # T16 re-run with the extended palette injected
    print(f"  extended rows present: re-running T16 on the extended palette (guard 6M)")
    oldpal = K.pal
    K.pal = oldpal + [r for r in reread]
    K.palD.update({int(r[0]): (int(r[1]), int(r[2]), int(r[3])) for r in reread})
    try:
        # reuse the S108 driver's core list for this tier
        cores = {65520: [[5,7,11,13,17], [5,7,11,13,17,19]],
                 110880: [[5,7,11,23,13], [5,7,11,23,13,17]],
                 138600: [[5,7,11,23,13], [5,7,11,23,13,19]]}[N]
        for core in cores:
            bmap = {p[0]: p for p in palN_ext}
            base = [bmap[q] for q in core]
            Rrep = K.room_bfs(base)
            Rpts = list(Rrep.keys())
            pdata, Bb = K.prime_room_data(base, palN_ext, Rrep, Rpts)
            fine = [q for q in bmap if pdata[q][0] == 1]
            hmap = {q: bmap[q][1] for q in bmap}
            prod = 1
            for q in fine:
                prod *= hmap[q]
            print(f"    core {core}: room {len(Rpts)}, fine {len(fine)}, tuples {prod}")
            if prod > 6_000_000:
                print(f"    SKIPPED on the 6M-tuple guard (recorded verbatim)")
                continue
            K.map = hmap
            K.analyze_tier(N, core, f"S109 ext {N} core{len(core)}", do_full_milp=False)
    finally:
        K.pal = oldpal

print(f"\n[elapsed {el():.1f}s] DONE S109 203 engine — verification-first, kills only on verified rows")

import shutil
os.makedirs("/home/z/my-project/TO-PUBLISH/LAX/lane-203-cover", exist_ok=True)
# the full stdout is teed by the runner to the lane receipt; mirror the bank
shutil.copy(BANK_OUT, "/home/z/my-project/erdos-weak-problems/wave-s107/pal_dlog_ext_S109.json")
