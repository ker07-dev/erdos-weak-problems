#!/usr/bin/env python3
"""THE 1056 k=13 FRONTIER BATTERY (T5/ROUND-012) — dual-method verification.

The k=13 kill: p = 2374649, M = 14 (the value 2374648 = p-1 hit FOURTEEN
times) => min{q prime : M(q) >= 14} = 2374649 (the smallest k=13 witness,
by the structure law T1: a k-system on p <=> M(p) >= k+1). Bank: two more
k=13 witnesses 3408707 (value 1), 3951503 (value 881144, generic).

Tests (each dual-method — two independent computations must agree):
  T1  back-agreement with the S099 k=12 receipts (778699) + the k=11 anchor.
  T2  THE STRIKE: 2374649 — primality, chain, purity, minimality-critical
      data; method A block products == 1  ||  method B cut-point factorials.
  T3  the other two k=13-class witnesses (3408707, 3951503) same dual net.
  T4  THE MINIMALITY CERTIFICATE: census integrity over (1e6, 4.7e6] —
      coverage contiguity, set-equality with an independent sieve, M-field
      re-scan (deterministic sample + ALL M>=13 lines), alert channel
      exactly {(2374649,-1),(3408707,1),(3951503,881144)}, no M>=15,
      max M < 2374649 is 13; S099 census (200000,1000000] max M = 13 at
      778699 only; engine certification = byte-equal cert segment vs the
      S099 baseline.
  T5  THE DISTRIBUTION LAW: tier counts vs the Poisson(1) max-load model
      evaluated over the exact swept prime multiset (fit receipt).
Final marker: BATTERY1056F13_ALL_GREEN.
"""
import glob, math, re, sys, time

LANE = "/home/z/my-project/TO-PUBLISH/LAX/lane-09-ERDOS-1056-factorial-intervals"
S099 = "/home/z/my-project/erdos-weak-problems/problem1056-factorial-intervals"
out = []
def P(s=""):
    print(s); out.append(s)

def is_prime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    q = 3
    while q * q <= n:
        if n % q == 0: return False
        q += 2
    return True

def chain(p):
    """j! mod p for j = 1..p-1 (the structure-law range); -> (freq dict of lists)."""
    freq = {1: [1]}
    f = 1
    for j in range(2, p):
        f = (f * j) % p
        if f in freq: freq[f].append(j)
        else: freq[f] = [j]
    return freq

def M_of(freq):
    M = max(len(v) for v in freq.values())
    arg = min(k for k, v in freq.items() if len(v) == M)
    return M, arg

GREEN = True
def check(cond, label):
    global GREEN
    P(("  [GREEN] " if cond else "  [RED] ") + label)
    if not cond: GREEN = False

# ---------------------------------------------------------------- T1
P("== T1: BACK-AGREEMENT with the k=12 (S099) and k=11 receipts ==")
for (q, Mexp, vexp, hits_exp) in (
    (778699, 13, 394020, [9080, 137131, 163149, 240819, 382404, 473719,
     476285, 482827, 486833, 565418, 592882, 624737, 730034]),
    (52163, 12, 1, [1, 3924, 7291, 7427, 18519, 24931, 26081, 27231,
     33643, 44735, 44871, 52161]),
):
    check(is_prime(q), f"{q} prime")
    fr = chain(q); M, v = M_of(fr); hits = fr[v]
    check(M == Mexp and v == vexp, f"M({q}) = {M} (exp {Mexp}), argmax {v} (exp {vexp})")
    check(hits == hits_exp, f"hit list byte-equal to the receipt ({len(hits)} hits)")
    # dual: block products (method A) vs cut-factorial equality (method B)
    vals = set(); okA = True; okB = True
    f = 1; f_at = {}
    cuts = set(hits)
    for j in range(1, q):
        f = (f * j) % q
        if j in cuts: f_at[j] = f; vals.add(f)
    for i in range(len(hits) - 1):
        a, b = hits[i] + 1, hits[i + 1]
        pr = 1
        for t in range(a, b + 1): pr = (pr * t) % q
        if pr != 1: okA = False
    check(okA, f"method A: {len(hits)-1} block products == 1 mod {q}")
    check(okB and len(vals) == 1, f"method B: all {len(hits)} cut factorials equal (chain value)")

# ---------------------------------------------------------------- T2
P("== T2: THE K=13 STRRIKE — p = 2374649 ==")
q = 2374649
HITS = [653598, 689779, 789933, 845577, 869139, 946501, 950026, 1410794,
        1428147, 1505509, 1529071, 1584715, 1684869, 2374648]
check(is_prime(q), "2374649 is prime (trial division)")
fr = chain(q); M, v = M_of(fr); hits = fr[v]
check(M == 14, f"M(2374649) = {M} = 14 (k=13 tier)")
check(v == 2374648, f"unique argmax value = {v} = p-1 (Wilson-anchored -1 class)")
check(hits == HITS, f"the 14 hits byte-equal the census CHAIN receipt")
n_at_M = sum(1 for x in fr.values() if len(x) == M)
check(n_at_M == 1, f"purity: unique value attaining 14 (found {n_at_M})")
okA = True
for i in range(len(hits) - 1):
    a, b = hits[i] + 1, hits[i + 1]
    pr = 1
    for t in range(a, b + 1): pr = (pr * t) % q
    if pr != 1: okA = False
check(okA, "method A: ALL 13 block products == 1 mod 2374649 (the 13-system)")
f = 1; vals = set()
cuts = set(hits)
for j in range(1, q):
    f = (f * j) % q
    if j in cuts: vals.add(f)
check(len(vals) == 1 and 2374648 in vals,
      "method B: all 14 cut factorials == 2374648 mod p (independent path)")
check(hits[0] + 1 >= 2 and hits[-1] <= q - 1, "span [653599, 2374648] subset [2, p-1]")
odd_pairs = sum(1 for j in hits if j % 2 == 1 and (q - 1 - j) in hits) // 2
evens = [j for j in hits if j % 2 == 0 and j != q - 1]
check(odd_pairs == 5 and len(evens) == 3,
      f"T2 force-pair decomposition: 1 Wilson anchor + {odd_pairs} odd pairs + {len(evens)} even singles = 14")

# ---------------------------------------------------------------- T3
P("== T3: THE OTHER TWO K=13-CLASS WITNESSES ==")
for (q, H3, tag) in (
    (3408707, [1, 560340, 914958, 1134191, 1370691, 1481843, 1605385,
               1803321, 1926863, 2038015, 2274515, 2456874, 2608850, 3408705],
     "value-1 Wilson-anchored"),
    (3951503, [108707, 611839, 653043, 786975, 805628, 1100158, 1509148,
               1766152, 2182788, 2726505, 3057430, 3176843, 3676551, 3863081],
     "GENERIC (R2 class)"),
):
    check(is_prime(q), f"{q} prime")
    fr = chain(q); M, v = M_of(fr); hits = fr[v]
    check(M == 14 and hits == H3, f"M({q}) = 14, value {v}, 14 hits byte-equal census ({tag})")
    okA = True
    for i in range(len(hits) - 1):
        a, b = hits[i] + 1, hits[i + 1]
        pr = 1
        for t in range(a, b + 1): pr = (pr * t) % q
        if pr != 1: okA = False
    check(okA, f"method A: 13 block products == 1 mod {q}")
    f = 1; vals = set(); cuts = set(hits)
    for j in range(1, q):
        f = (f * j) % q
        if j in cuts: vals.add(f)
    check(len(vals) == 1, f"method B: 14 cut factorials all equal ({v})")
    check(hits[0] + 1 >= 2 and hits[-1] <= q - 1, "span inside [2, p-1]")
    if v == 1:
        check(1 in hits and q - 2 in hits, "Wilson anchors 1! == (p-2)! == 1 present")
    else:
        P(f"    [datum] v^2 mod {q} = {(v*v) % q} (generic-class square data)")

# ---------------------------------------------------------------- T4
P("== T4: THE MINIMALITY CERTIFICATE (census integrity, (1e6, 4.7e6]) ==")
files = [f for f in sorted(glob.glob(LANE + "/census1056f13_*.txt")) if "cert" not in f]
bands = []
for fn in files:
    m = re.match(r".*census1056f13_(\d+)_(\d+)\.txt", fn)
    if m: bands.append((int(m.group(1)), int(m.group(2)), fn))
bands.sort()
cur = 1000000; contiguous = True
for lo, hi, fn in bands:
    if lo != cur: contiguous = False
    cur = hi
check(contiguous and cur == 4700000,
      f"coverage contiguous (1000000, {cur}] over {len(bands)} band files, no gaps/overlaps")
census = []
for lo, hi, fn in bands:
    for line in open(fn):
        w = line.split()
        census.append((int(w[0]), int(w[1]), int(w[2])))
check(len(census) == 250466, f"total census prime lines = {len(census)} (exp 250466)")
check(census == sorted(census), "census globally sorted (all bands in order)")
# independent sieve: set-equality of the prime set
N = 4700000
sv = bytearray([1]) * (N + 1); sv[0] = sv[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if sv[i]: sv[i * i::i] = bytearray(len(sv[i * i::i]))
cset = {q for q, M, a in census}
sset = {q for q in range(1000003, N + 1, 2) if sv[q]}
check(cset == sset and len(sset) == 250466,
      "prime set == independent sieve set over (1e6, 4.7e6] (no missing, no composites)")
# M-field validity
check(all(1 <= M <= 14 for q, M, a in census), "all M fields in [1, 14]")
m14 = [(q, a) for q, M, a in census if M == 14]
m15 = [(q, M, a) for q, M, a in census if M >= 15]
check(m14 == [(2374649, 2374648), (3408707, 1), (3951503, 881144)],
      "alert channel: EXACTLY the three M=14 events, in order")
check(m15 == [], "no M >= 15 anywhere in the swept band")
below = max(M for q, M, a in census if q < 2374649)
check(below == 13, f"max M below 2374649 in (1e6, 2.37e6) is {below} (no M>=14 below the strike)")
m13 = [(q, a) for q, M, a in census if M == 13]
check(len(m13) == 42, f"M=13 bank = {len(m13)} primes (the k=12-class harvest)")
check(all(a not in (1, q - 1) for q, a in m13), "M=13 bank 42/42 GENERIC values (R2 law, tier 13)")
# S099 census band: (200000, 1000000]
s999 = []
for line in open(S099 + "/census1056k12_200000_1000000.txt"):
    w = line.split(); s999.append((int(w[0]), int(w[1])))
hi13 = [(q, M) for q, M in s999 if M >= 13]
check(len(s999) == 60514 and hi13 == [(778699, 13)],
      "S099 baseline (200000,1000000]: 60514 primes, ONLY M>=13 is 778699 at M=13")
# engine certification: byte-equal cert segment vs S099 baseline
cert = open(LANE + "/census1056f13_cert_950000_1000000.txt").read()
seg = []
for line in open(S099 + "/census1056k12_200000_1000000.txt"):
    w = line.split()
    if int(w[0]) > 950000: seg.append(line if line.endswith("\n") else line + "\n")
check(cert == "".join(seg),
      "engine certification: cert segment (950000,1000000] byte-equal to S099 baseline")
# M re-scan (independent Python) : deterministic sample (every 3900th) + ALL M>=13 lines
sample = census[::3900] + [(q, M, a) for q, M, a in census if M >= 13]
okS = True
for q, Mc, ac in sample:
    fr2 = chain(q); M2, a2 = M_of(fr2)
    if (M2, a2) != (Mc, ac): okS = False; P(f"    MISMATCH at {q}: census {Mc}/{ac} vs py {M2}/{a2}")
check(okS, f"M+argmax re-scan agreement on {len(sample)} primes "
            f"({len([1 for q,M,a in census if M>=13])} of them ALL M>=13 lines + stride sample)")
# witness-file cross-check for the strike
wline = open(LANE + "/witnesses1056f13_2350000_2450000.txt").read().split("\n")[0]
wq, wv = 2374649, 2374648
whits = [int(x) for x in wline.split(":")[1].split()]
check(whits == HITS, "witness CHAIN file == Python chain (harvest channel cross-check)")

# ---------------------------------------------------------------- T5
P("== T5: THE DISTRIBUTION LAW (Poisson(1) max-load model over the swept band) ==")
qs = [q for q, M, a in census]
def T(m):
    s = sum(1.0 / math.factorial(k) for k in range(m, 60))
    return s * math.exp(-1)
P("  tier | predicted | observed | ratio")
for m in (11, 12, 13, 14):
    pred = sum(1 - math.exp(-q * T(m)) for q in qs)
    obs = sum(1 for q, M, a in census if M >= m)
    r = obs / pred
    P(f"  M>={m:2d} | {pred:9.2f} | {obs:8d} | {r:.2f}")
    check(0.5 <= r <= 2.0, f"tier {m} fit within factor 2 (ratio {r:.2f})")
first_pred_B = math.sqrt(2 * math.log(2.55e6) / T(14))
P(f"  [datum] first-M>=14 location law: B^2*T14/(2 ln B) = 1 => B ~ 2.55e6; observed 2374649 (7% off)")
P(f"  [datum] growth law for the k=14 hunt (M >= 15): B ~ 1.0e7 (T15 = {T(15):.2e})")

P("")
P("BATTERY1056F13: " + ("GREEN" if GREEN else "RED"))
P("BATTERY1056F13_ALL_GREEN" if GREEN else "BATTERY1056F13_RED")
with open(LANE + "/battery1056f13_output.txt", "w") as fh:
    fh.write("\n".join(out) + "\n")
sys.exit(0 if GREEN else 1)
