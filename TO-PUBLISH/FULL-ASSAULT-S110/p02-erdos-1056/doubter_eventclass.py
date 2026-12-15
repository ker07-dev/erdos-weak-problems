#!/usr/bin/env python3
"""B-02 DOUBTER — independent verification battery for ERDOS #1056 event-class laws.

STATUS OF THE AUDIT TARGET: the WAVE-1 attacker artifacts for this task
(ATTACKER.md, FI_EventClass*.lean x3, battery_eventclass.py,
receipts_eventclass.txt) are ABSENT from this directory. This battery is the
doubter-built floor: it re-derives and machine-checks every mathematical
claim the attack was supposed to carry, by a DIFFERENT method.

METHOD (independent of the S109 engine and of any unseen attacker battery):
  * one direct forward factorial-chain walk per prime builds the FULL value
    table val[j] = j! mod p for 0 <= j <= p-1 (no recurrence tricks, no
    sympy, no identity assumed anywhere in classification);
  * classes are read off the table by SIGN x PARITY over the LOWER HALF
    2 <= j < m (m = (p-1)/2), each event projected to the full chain by
    DIRECT LOOKUP of its mirror value val[p-1-j];
  * the Wilson pairing identity val[j]*val[p-1-j] = (-1)^(j+1) is used ONLY
    as an emergent cross-check (CHK-5), never to classify;
  * direct counts are compared against the class formulas — that IS the law
    test.

CLAIMS UNDER AUDIT (as relayed in the B-02 doubter brief):
  Reconstruction Law:  mult(1)  = 2 + c + 2A+ + B        (1-band, B = B+ + B-)
                       mult(-1) = 1 + c' + 2A- + B
  Plain-channel dual:  mult(1)  = 3 + 2A+ + B+ + B- + c   (0-band)
                       mult(-1) = 1 + 2A- + B+ + B- + c'
  Register duality read-outs at the giant witnesses:
      17 = A+ + spine,  23 = c + 2B,  71 = 3A-,  3011 = 4A+,
      52163 = 4A+ + B + c,  2374649 = 5A- + 3B
  Band boundary: p = 5 is the minimal band (forced triple distinct).
"""
import os, time, sys

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def P(*a):
    s = " ".join(str(x) for x in a)
    OUT.append(s); print(s, flush=True)

# ---------------------------------------------------------------- scope
LIMIT = 5000
GIANTS = [11, 17, 23, 71, 109, 599, 673, 3011, 27901, 52163, 2374649]
READOUT_PRIMES = [17, 23, 71, 3011, 52163, 2374649]

def is_prime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0: return False
        d += 2
    return True

sieve = bytearray([1]) * LIMIT
sieve[0] = sieve[1] = 0
for i in range(2, int(LIMIT ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
base_primes = [i for i in range(2, LIMIT) if sieve[i]]

P("== B-02 DOUBTER battery: independent event-class verification ==")
P(f"scope: ALL primes < {LIMIT} (p >= 5 band) + named witnesses {GIANTS}")
P("giants primality: " + ", ".join(f"{g}:{'PRIME' if is_prime(g) else 'COMPOSITE'}" for g in GIANTS))

# ------------------------------------------------------------- one prime
def audit_prime(p):
    """Returns dict with counts, classes, violation flags."""
    v = {}
    val = [0] * p
    cur = 1
    val[0] = 1
    for j in range(1, p):
        cur = cur * j % p
        val[j] = cur
    m = (p - 1) // 2
    one, mo = 1, p - 1

    # direct counts (both bands)
    mult1_0 = sum(1 for j in range(p) if val[j] == one)
    mult1_1 = sum(1 for j in range(1, p) if val[j] == one)
    multm1   = sum(1 for j in range(p) if val[j] == mo)

    # forced floor
    forced_ok = val[0] == 1 and val[1] == 1 and val[p - 2] == 1 and val[p - 1] == mo

    # classes over the lower half 2 <= j < m, by sign x parity, lookup-verified
    Ap = Am = Bp = Bm = 0
    lookup_bad = 0
    for j in range(2, m):
        mir = val[p - 1 - j]
        if val[j] == one:
            if j % 2 == 1:
                Ap += 1
                if mir != one: lookup_bad += 1        # odd +1 event: mirror must be +1
            else:
                Bp += 1
                if mir != mo: lookup_bad += 1          # even +1 single: mirror must be -1
        elif val[j] == mo:
            if j % 2 == 1:
                Am += 1
                if mir != mo: lookup_bad += 1          # odd -1 pair: mirror must be -1
            else:
                Bm += 1
                if mir != one: lookup_bad += 1         # even -1 carrier: mirror must be +1
    c  = 1 if val[m] == one else 0
    cp = 1 if val[m] == mo else 0
    # p = 1 mod 4: midpoint is a square root of -1, never +-1
    mid_ok = (val[m] != one and val[m] != mo) if p % 4 == 1 else True

    # full-range extras by DIRECT count
    ex1 = mult1_0 - 3           # 0-band hits beyond {0, 1, p-2}
    exm1 = multm1 - 1           # -1 hits beyond {p-1}
    proj1  = 2 * Ap + Bp + Bm + c     # class projection, +1 channel
    projm1 = 2 * Am + Bp + Bm + cp    # class projection, -1 channel

    # Wilson pairing identity — emergent cross-check only
    id_bad = 0
    for j in range(p):
        want = one if (j + 1) % 2 == 0 else mo       # (-1)^(j+1)
        if (val[j] * val[p - 1 - j]) % p != want:
            id_bad += 1

    # max residue visit count, 1-band (the k-witness table's currency)
    vis = {}
    for j in range(1, p):
        r = val[j]
        vis[r] = vis.get(r, 0) + 1
    maxvis = max(vis.values()) if vis else 0

    v.update(p=p, mult1_0=mult1_0, mult1_1=mult1_1, multm1=multm1,
             forced_ok=forced_ok, Ap=Ap, Am=Am, Bp=Bp, Bm=Bm, c=c, cp=cp,
             mid_ok=mid_ok, lookup_bad=lookup_bad, id_bad=id_bad,
             ex1=ex1, exm1=exm1, proj1=proj1, projm1=projm1, maxvis=maxvis,
             m=m, val=val)
    return v

# ------------------------------------------------------------- sweep
targets = [p for p in base_primes if p >= 5] + [g for g in GIANTS if g >= LIMIT]
law1_bad = law2_bad = law3_bad = law4_bad = 0
proj1_bad = projm1_bad = 0
forced_bad = mid_bad = lookup_bad_t = id_bad_t = band_bad = 0
detail = {}
n = 0
for p in targets:
    r = audit_prime(p)
    n += 1
    if not r["forced_ok"]: forced_bad += 1
    if not r["mid_ok"]: mid_bad += 1
    lookup_bad_t += r["lookup_bad"]
    id_bad_t += r["id_bad"]
    # CHK-1 (0-band +1): mult1_0 = 3 + 2A+ + B+ + B- + c
    if r["mult1_0"] != 3 + 2 * r["Ap"] + r["Bp"] + r["Bm"] + r["c"]: law1_bad += 1
    # CHK-2 (-1 channel): multm1 = 1 + 2A- + B+ + B- + c'
    if r["multm1"] != 1 + 2 * r["Am"] + r["Bp"] + r["Bm"] + r["cp"]: law2_bad += 1
    # CHK-3 (claimed law, 1-band): mult(1) = 2 + c + 2A+ + B   with B = B+ + B-
    if r["mult1_1"] != 2 + r["c"] + 2 * r["Ap"] + (r["Bp"] + r["Bm"]): law3_bad += 1
    # CHK-4 (claimed law): mult(-1) = 1 + c' + 2A- + B
    if r["multm1"] != 1 + r["cp"] + 2 * r["Am"] + (r["Bp"] + r["Bm"]): law4_bad += 1
    # band consistency: 0-band = 1-band + 1 (the 0! hit)
    if r["mult1_0"] != r["mult1_1"] + 1: band_bad += 1
    # class projection vs direct extra count
    if r["ex1"] != r["proj1"]: proj1_bad += 1
    if r["exm1"] != r["projm1"]: projm1_bad += 1
    if p in READOUT_PRIMES or p in GIANTS:
        detail[p] = r

P(f"\n== sweep verification core ({n} primes: all p >= 5 below {LIMIT} + giants) ==")
P(f"CHK-1  0-band law mult(1)=3+2A+ +B+ +B- +c : mismatches {law1_bad} (must be 0)")
P(f"CHK-2  law mult(-1)=1+2A- +B+ +B- +c'       : mismatches {law2_bad} (must be 0)")
P(f"CHK-3  CLAIMED mult(1)=2+c+2A+ +B  (1-band) : mismatches {law3_bad} (must be 0)")
P(f"CHK-4  CLAIMED mult(-1)=1+c'+2A- +B         : mismatches {law4_bad} (must be 0)")
P(f"CHK-5  Wilson pairing identity (all j)      : violations {id_bad_t} (must be 0)")
P(f"CHK-6  mirror lookups of classified events   : violations {lookup_bad_t} (must be 0)")
P(f"CHK-7  class projection vs direct extras    : +1 {proj1_bad}, -1 {projm1_bad} (must be 0)")
P(f"forced floor / midpoint dichotomy / band    : {forced_bad} / {mid_bad} / {band_bad} (must be 0)")

# ------------------------------------------------------- band boundary
P("\n== boundary: the minimal band p = 5 ==")
r5 = audit_prime(5)
P(f"p=5: val table j! mod 5 = {[r5['val'][j] for j in range(5)]}; forced {{0,1,3}} distinct: "
  f"{r5['forced_ok']}; midpoint m=2, 2! = 2 (sqrt(-1), neither +-1): c=c'=0: "
  f"{r5['c'] == 0 and r5['cp'] == 0 and r5['mid_ok']}")
P(f"p=5: mult(1) 0-band = {r5['mult1_0']} (=3), 1-band = {r5['mult1_1']} (=2), mult(-1) = {r5['multm1']} (=1)")
P(f"p=5: all four laws hold: "
  f"{r5['mult1_0'] == 3 and r5['mult1_1'] == 2 and r5['multm1'] == 1 and r5['Ap'] == r5['Am'] == r5['Bp'] == r5['Bm'] == 0}")
P("p=3 excluded: forced triple collapses (p-2 = 1), floor 3 fails at p=3 — the p >= 5 band is exact")

# ---------------------------------------------------- the six read-outs
P("\n== the register duality read-outs, adjudicated on ground truth ==")
claims = {
    17:       ("A+ + spine",   dict(Ap=1, Am=0, B=0, c=0, mult1_1=4)),
    23:       ("c + 2B",       dict(Ap=0, Am=0, B=2, c=1, mult1_1=5)),
    71:       ("3A-",          dict(Ap=0, Am=3, B=0, cp=0, multm1=7)),
    3011:     ("4A+",          dict(Ap=4, Am=0, B=0, c=0, mult1_1=10)),
    52163:    ("4A+ + B + c",  dict(Ap=4, Am=0, B=1, c=1, mult1_1=12)),
    2374649:  ("5A- + 3B",     dict(Ap=0, Am=5, B=3, cp=0, multm1=14)),
}
for p in READOUT_PRIMES:
    r = detail[p]
    P(f"p={p}: classes A+={r['Ap']} A-={r['Am']} B+={r['Bp']} B-={r['Bm']} c={r['c']} c'={r['cp']}"
      f" | mult(1): 0-band {r['mult1_0']}, 1-band {r['mult1_1']}; mult(-1) {r['multm1']}"
      f" | max residue visit (1-band) {r['maxvis']}")
for p, (txt, cl) in claims.items():
    r = detail[p]
    ok = True
    for k, want in cl.items():
        got = {"Ap": r["Ap"], "Am": r["Am"], "B": r["Bp"] + r["Bm"], "c": r["c"],
               "cp": r["cp"], "mult1_1": r["mult1_1"], "multm1": r["multm1"]}[k]
        if got != want: ok = False
    P(f"read-out p={p}: claimed '{txt}' -> "
      f"{'CONFIRMED' if ok else 'REFUTED'} "
      f"(ground truth A+={r['Ap']} A-={r['Am']} B={r['Bp'] + r['Bm']} c={r['c']} c'={r['cp']}"
      f" mult(1)1b={r['mult1_1']} mult(-1)={r['multm1']})")

# ----------------------------------------------- k-witness table cross-check
P("\n== k-witness table cross-check (smallest-witness table, THE_LIST S030) ==")
ktab = {11: 3, 17: 4, 23: 5, 109: 6, 71: 7, 673: 8, 599: 9, 3011: 10, 27901: 11, 52163: 12}
ok_tab = True
for p, want in ktab.items():
    got = detail[p]["maxvis"]
    if got != want: ok_tab = False
    P(f"p={p}: banked max-visit count {want}, observed {got} -> {'OK' if got == want else 'MISMATCH'}")
P(f"2374649: banked k=13 witness (one value visited 14 times): observed max visit = "
  f"{detail[2374649]['maxvis']}, realized on the -1 channel: mult(-1) = {detail[2374649]['multm1']} "
  f"= 1 + 2*5 + 3 (the 5A- + 3B read-out); mult(1) 1-band = {detail[2374649]['mult1_1']} -> "
  f"{'OK' if detail[2374649]['maxvis'] == 14 and detail[2374649]['multm1'] == 14 else 'MISMATCH'}")
P(f"k-table cross-check overall: {'ALL OK' if ok_tab and detail[2374649]['maxvis'] == 14 else 'MISMATCH FOUND'}")

# ---------------------------------------------------------------- verdict
core_ok = (law1_bad == law2_bad == law3_bad == law4_bad == id_bad_t == 0
           and lookup_bad_t == proj1_bad == projm1_bad == 0
           and forced_bad == mid_bad == band_bad == 0)
ro_ok = True
for p, (txt, cl) in claims.items():
    r = detail[p]
    for k, want in cl.items():
        got = {"Ap": r["Ap"], "Am": r["Am"], "B": r["Bp"] + r["Bm"], "c": r["c"],
               "cp": r["cp"], "mult1_1": r["mult1_1"], "multm1": r["multm1"]}[k]
        if got != want: ro_ok = False

P("\n== DOUBTER VERDICT (mathematical floor only; the ATTACKER artifacts are ABSENT) ==")
P(f"independent laws (CHK-1..7): {'ALL GREEN' if core_ok else 'VIOLATIONS PRESENT'} on {n} primes")
P(f"six register duality read-outs: {'ALL CONFIRMED' if ro_ok else 'REFUTED(S) PRESENT'}")
P(f"k-witness table: {'REPRODUCED' if ok_tab and detail[2374649]['maxvis'] == 14 else 'MISMATCH'}")
P("PCL/EMM status: un-mounted (no register-channel definitions rebuilt here; nothing fabricated)")
P(f"B02_DOUBTER_INDEPENDENT_{'GREEN' if core_ok and ro_ok and ok_tab and detail[2374649]['maxvis'] == 14 else 'RED'}"
  f"_ATTACKER_ARTIFACTS_ABSENT")
P(f"[elapsed {time.time() - T0:.1f}s] DONE B-02 doubter battery")

path = os.path.join(HERE, "receipts_eventclass_doubter.txt")
with open(path, "w") as f:
    f.write("\n".join(OUT) + "\n")
print(f"receipt written: {path}")
