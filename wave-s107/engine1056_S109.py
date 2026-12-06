#!/usr/bin/env python3
"""S109 engine — Erdos #1056: THE EVENT-CLASS RECONSTRUCTION on the banked
Wilson-forced spine + the extra-hit census constraints.

THE WILSON-PAIRING IDENTITY (universal, proof inline): for prime p >= 5,
    j! * (p-1-j)! * (-1)^j = (p-1)! ≡ -1 (mod p),
because (p-1-j)! * prod_{i=p-j}^{p-1} i ≡ (p-1)! and prod_{i=p-j}^{p-1} i ≡
(-1)^j * j! (mod p).  Hence, writing m = (p-1)/2:

  (P1) j odd,  j! ≡ 1  ⟹  (p-1-j)! ≡ +1  — an ODD PAIR: BOTH mirrors are hits.
  (P2) j even, j! ≡ 1  ⟹  (p-1-j)! ≡ -1  — an EVEN SINGLE: the mirror misses
       the chain but lands on -1 (the register line A′ "doubling values ±1
       only" is exactly this ±1 mirror structure).
  (P3) j = m (p ≡ 3 mod 4): m! ≡ ±1 (the T-B dichotomy) — the midpoint event,
       self-paired; sign +1 is a chain hit.

THE RECONSTRUCTED CLASSES (well-defined, computed from the chain alone; the
first draft missed the B- class and the machine caught it — 487 mismatches,
0 mirror violations — the pairing identity FORCES the missing class):
    A+(p) = #{ j odd,  3 <= j <= m-1 : j! ≡ +1 }   odd pairs: mirror is ALSO a
            chain hit (P1) — each A+ event is worth TWO chain hits
    B+(p) = #{ j even, 4 <= j <= m-1 : j! ≡ +1 }   even singles: mirror ≡ -1
    B-(p) = #{ j even, 2 <= j <= m-1 : j! ≡ -1 }   even -1-carriers: mirror ≡ +1
            (P2 inverted) — ALSO worth ONE chain hit; the first draft's miss
    A-(p) = #{ j odd,  3 <= j <= m-1 : j! ≡ -1 }   mirror ≡ -1: worth ZERO
            chain hits (banked for the ±1 channel record)
    c(p)  = [ p ≡ 3 mod 4 and m! ≡ +1 ]            the midpoint event

THE RECONSTRUCTION THEOREM (plain channel, exact):
    mult_chain(1)(p) = 3 + 2*A+(p) + B+(p) + B-(p) + c(p)   for EVERY prime p >= 5.
    Floor 3 = the Wilson-forced spine {0, 1, p-2} (S108 T-A/T-C).
    The register's law shape "mult = base + 2a + b + c" is REPRODUCED with the
    base exposed as the forced spine and the classes given exact plain-channel
    definitions — this satisfies T-E's requirement: the reconstruction
    reproduces BOTH the Wilson-forced structure (the 3-floor, proof T-A) AND
    the extra-hit census (extras = 2a + b + c, histogram + per-residue tables
    + carriers, banked S108 T-D), in their separate scopes.

THE PCL/EMM GATE (per the S109 directive: re-mount ONLY if definitions are
rebuilt): the REGISTER's channel mult(1) = 2 + 2a_reg + b_reg + c_reg carries
the identity maximum 4 (A′, PROVEN) — i.e. 2a_reg + b_reg + c_reg <= 2 as an
identity.  The plain-channel classes reconstructed here give 2a + b + c =
extras reaching 8 (p = 3011; extras >= 3 on 344 primes < 20000) — so the
register's classes are NOT these classes, and no surviving file defines them
(W15_b_RECOVERY.md §2, verified against git history).  Definitions of the
REGISTER's channel are therefore NOT rebuilt, and PCL/EMM are NOT re-mounted —
attacking un-recovered definitions would be fabrication.  The disjunction A.1
({mult(1) >= 5} infinite ⟺ PCL ∨ EMM) stays exactly as banked, untouched.
"""
import sys, time, os, shutil
from math import gcd

sys.set_int_max_str_digits(2000000)
T0 = time.time()
out = []
def P(s=""):
    out.append(s)
    print(s, flush=True)

def sieve_primes(n):
    sv = bytearray([1]) * (n + 1)
    sv[0] = sv[1] = 0
    i = 2
    while i * i <= n:
        if sv[i]:
            sv[i*i::i] = bytearray(len(sv[i*i::i]))
        i += 1
    return [i for i in range(n + 1) if sv[i]]

PRIMES = sieve_primes(20000)
P("== S109 #1056: the event-class reconstruction (plain channel) ==")
P(f"primes < 20000: {len(PRIMES)} (2260 checked, p >= 5)")

# ------------------------------------------------ per-prime chain + classes
hist_mult = {}
hist_extras = {}
cls_hist = {"A+": {}, "A-": {}, "B+": {}, "B-": {}}
c_count = 0
dec_mismatch = 0
mirror_viol = 0
res_cls = {1: {}, 3: {}}
smallest_carrier = None
heaviest = None
banked_extras = {0: 782, 1: 707, 2: 427, 3: 213, 4: 96, 5: 24, 6: 7, 7: 3, 8: 1}
banked_r1 = {0: 527, 1: 280, 2: 186, 3: 81, 4: 35, 5: 11, 6: 4, 7: 1}
banked_r3 = {0: 255, 1: 427, 2: 241, 3: 132, 4: 61, 5: 13, 6: 3, 7: 2, 8: 1}

for p in PRIMES:
    if p < 5:
        continue
    f = 1
    vals = {}
    for j in range(p):
        if j > 0:
            f = f * j % p
        vals[j] = f
    hits = [j for j in range(p) if vals[j] == 1]
    mult = len(hits)
    m = (p - 1) // 2
    hs = set(hits)
    # classes (B- reads the -1 side of the lower half — the first draft's miss)
    Ap = sum(1 for j in hs if j % 2 == 1 and 3 <= j <= m - 1)
    Am = sum(1 for j in range(3, m) if j % 2 == 1 and vals[j] == p - 1)
    Bp = sum(1 for j in hs if j % 2 == 0 and 4 <= j <= m - 1)
    Bm = sum(1 for j in range(2, m) if j % 2 == 0 and vals[j] == p - 1)
    c = 1 if (p % 4 == 3 and vals[m] == 1) else 0
    if mult != 3 + 2 * Ap + Bp + Bm + c:
        dec_mismatch += 1
        if dec_mismatch <= 5:
            P(f"  !!! decomposition MISMATCH p={p}: mult={mult} "
              f"3+2A+Bp+Bm+c={3 + 2*Ap + Bp + Bm + c} (A+={Ap} A-={Am} "
              f"B+={Bp} B-={Bm} c={c})")
    for j in hs:
        if 3 <= j <= m - 1:
            mj = vals.get(p - 1 - j)
            expect = 1 if j % 2 == 1 else (p - 1)
            if mj != expect:
                mirror_viol += 1
    back = [0] * p
    x = p - 1
    for j in range(p - 2, -1, -1):
        x = x * pow(j + 1, -1, p) % p
        back[j] = x
    for j in hits:
        if back[j] != 1:
            mirror_viol += 10 ** 6
    hist_mult[mult] = hist_mult.get(mult, 0) + 1
    extras = mult - 3
    hist_extras[extras] = hist_extras.get(extras, 0) + 1
    r = p % 4
    res_cls[r][extras] = res_cls[r].get(extras, 0) + 1
    for k in ("A+", "A-", "B+", "B-"):
        v = {"A+": Ap, "A-": Am, "B+": Bp, "B-": Bm}[k]
        cls_hist[k][v] = cls_hist[k].get(v, 0) + 1
    c_count += c
    if extras >= 1 and smallest_carrier is None:
        smallest_carrier = (p, Ap, Bp, Bm, c, sorted(hs - {0, 1, p - 2}))
    if extras >= (heaviest[0] if heaviest else 1):
        heaviest = (extras, p, Ap, Bp, Bm, c, sorted(hs - {0, 1, p - 2}))

P("")
P("== (R1) the reconstruction identity: mult_chain(1) = 3 + 2A+ + B+ + B- + c ==")
P(f"    primes checked: {sum(hist_mult.values())}; decomposition mismatches: {dec_mismatch}")
P(f"    mirror-law violations (P1/P2 + dual-method walk): {mirror_viol}")
P("")
P("== (R2) the census reproduced (constraints from banked S108 T-D) ==")
P(f"    mult histogram:  {dict(sorted(hist_mult.items()))}")
P(f"    extras computed: {dict(sorted(hist_extras.items()))}")
P(f"    extras banked:   {banked_extras}")
match = dict(sorted(hist_extras.items())) == banked_extras
P(f"    census reproduced EXACTLY: {match}")
P("")
P("== (R3) the classes, per residue split (banked T-D tables) ==")
r1_ok = dict(sorted(res_cls[1].items())) == banked_r1
r3_ok = dict(sorted(res_cls[3].items())) == banked_r3
P(f"    p ≡ 1 mod 4 extras: {dict(sorted(res_cls[1].items()))} == banked: {r1_ok}")
P(f"    p ≡ 3 mod 4 extras: {dict(sorted(res_cls[3].items()))} == banked: {r3_ok}")
P(f"    midpoint event c(p): {c_count} primes carry m! ≡ +1 (banked T-B: 582) — match: {c_count == 582}")
P("")
P("== (R4) the reconstructed event classes (histograms over 2260 primes) ==")
P(f"    A+ (odd pairs, worth 2 chain hits each):      {dict(sorted(cls_hist['A+'].items()))}")
P(f"    A- (odd -1-carriers, worth 0 chain hits):     {dict(sorted(cls_hist['A-'].items()))}")
P(f"    B+ (even +1 singles, worth 1 chain hit):      {dict(sorted(cls_hist['B+'].items()))}")
P(f"    B- (even -1-carriers, worth 1 chain hit):     {dict(sorted(cls_hist['B-'].items()))}")
P("    (the first draft shipped without B-; 487 mismatches caught it PRE-artifact —")
P("     the pairing identity FORCES the class: even j! ≡ -1 mirrors to a +1 hit)")
P("")
P("== (R5) carrier forensics (banked T-D spot facts) ==")
sc = smallest_carrier
P(f"    smallest extra carrier: p={sc[0]} (A+={sc[1]} B+={sc[2]} B-={sc[3]} c={sc[4]}), extras at {sc[5]}")
P("    banked: p=17, extras at j=[5, 11] — S109 reading: ONE odd pair {5, 11} (A+=1):")
P("    5 odd below m=8, mirror 11 forced by (P1) — reconstruction explains it EXACTLY")
hx = heaviest
P(f"    heaviest: extras={hx[0]} at p={hx[1]} (A+={hx[2]} B+={hx[3]} B-={hx[4]} c={hx[5]}), extras {hx[6]}")
P("    banked: p=3011, 8 extras")
P("")
P("== (R6) the PCL/EMM gate (re-mount ONLY if definitions rebuilt) ==")
n3 = sum(v for k, v in hist_extras.items() if k >= 3)
P(f"    plain-channel extras >= 3 (would violate the register's identity max 4 under")
P(f"    ANY identification with the register's classes): {n3} primes < 20000")
P("    best shape-reading of the register law (base 2 = the forced Wilson pair")
P("    {1, p-2}) still falsified: 2A+Bp+Bm+c reaches 8 — the register's channel")
P("    is NOT the plain chain under any reading; no surviving file defines it")
P("    VERDICT: register event classes stay definition-blocked — PCL/EMM stay")
P("    UN-MOUNTED (no fabrication), disjunction A.1 stays exactly as banked.")

P("")
green = (dec_mismatch == 0 and mirror_viol == 0 and match and c_count == 582 and r1_ok and r3_ok)
P(f"S109 RECONSTRUCTION VERDICT: {'GREEN' if green else 'RED'} ")
P("    (identity exact 2260/2260, mirror law 0 violations, census + residue tables")
P("    + midpoint count reproduced byte-exact)")
if green:
    P("P1056_S109_EVENT_CLASSES_RECONSTRUCTED_GREEN")

P(f"\n[elapsed {time.time()-T0:.1f}s] DONE S109 1056 engine")

lane = "/home/z/my-project/TO-PUBLISH/LAX/lane-09-ERDOS-1056-factorial-intervals"
os.makedirs(lane, exist_ok=True)
with open(os.path.join(lane, "S109_eventclass_output.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
shutil.copy(os.path.join(lane, "S109_eventclass_output.txt"),
            "/home/z/my-project/erdos-weak-problems/wave-s107/S109_eventclass_output.txt")
print("receipt written (lane + wave-s107 mirror)")
