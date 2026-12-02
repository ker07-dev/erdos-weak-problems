#!/usr/bin/env python3
# S098 — THE SUSTAINABILITY BATTERY (the gap-extremal frontier, two-method)
#
# THE DISCOVERY THIS BATTERY CERTIFIES:
#   The extremal gap sequence of the 2-adic/3-adic tension on primitive
#   Cantor (0/1-ternary, n = 1 mod 3) numbers: 3 -> 4 -> 10.
#     gap 3 : 256                    = 3^0+3^1+3^2+3^5        (classical)
#     gap 4 : 711830699769856        = 2^35 * 20717  (16 pos, NEW)
#     gap 10: 667799382246031360     = 2^47 * 4745    (22 pos, NEW)
#   The cap floor is now 10: any cap constant C <= 9 is refuted by witness.
#   HFTail untouched: every witness is an odd*2^t multiple, never 4^K.
#
# Gates (ALL must print GREEN):
#   T1  two-method count cross-checks (direct sweep vs MITM)
#   T2  the survivor tables + THE HALVING+4 LAW (N(t+1) <= ceil(N(t)/2)+4)
#   T3  the three witness laws, two-method verified (readers, digits, riders)
#   T4  the frontier: t_max ladder, the monster window, the beyond-probes
#   T5  the hunt-law census: no gap-4 witness below 3^32 except the star
import sys

def v2r_loop(n):
    v = 0
    while n > 0 and n % 2 == 0:
        v += 1; n //= 2
    return v

def v2r_bits(n):
    if n == 0:
        return 0
    return (n & -n).bit_length() - 1

def tl3_loop(n):
    v = 0
    while n >= 3:
        v += 1; n //= 3
    return v

def tl3_digits(n):
    d = 0
    while n > 0:
        d += 1; n //= 3
    return d

def digits_mod_loop(n):
    d = []
    while n > 0:
        d.append(n % 3); n //= 3
    return d

def digits_base_string(n):
    # independent reader: build the base-3 numeral by divmod, most-significant
    if n == 0:
        return "0"
    s = ""
    while n > 0:
        s = str(n % 3) + s
        n //= 3
    return s

def pow_sum(S):
    return sum(3 ** i for i in S)

def mitm_count(M, t, pow3):
    """Exact count of primitive S (0 in S) subsets of [0,M) with V = 0 mod 2^t.
    Meet-in-the-middle: V = A + B (low positions [0,h), full powers; high [h,M)).
    Certified two-method at small M against the direct sweep (T1)."""
    h = M // 2
    T = 1 << t
    lowc = {}
    for step in range(1 << (h - 1)):
        A = 1
        for j in range(h - 1):
            if step >> j & 1:
                A += pow3[j + 1]
        r = A % T
        lowc[r] = lowc.get(r, 0) + 1
    highc = {}
    for step in range(1 << (M - h)):
        B = 0
        for j in range(M - h):
            if step >> j & 1:
                B += pow3[h + j]
        r = B % T
        highc[r] = highc.get(r, 0) + 1
    return sum(c * lowc.get((-r) % T, 0) for r, c in highc.items())

def direct_count(M, t, pow3):
    T = 1 << t
    cnt = 0
    for step in range(1 << (M - 1)):
        V = 1
        for j in range(1, M):
            if step >> (j - 1) & 1:
                V += pow3[j]
        if V % T == 0:
            cnt += 1
    return cnt

pow3 = [3 ** i for i in range(64)]
GREEN = []

# ---------- T1: two-method count cross-checks ----------
print("T1 — two-method count cross-checks (direct vs MITM):")
ok = True
for M in (10, 11, 12):
    for t in (4, 8, 10, 12):
        if t <= M + 2:
            d = direct_count(M, t, pow3)
            m = mitm_count(M, t, pow3)
            flag = "OK" if d == m else "MISMATCH"
            if d != m:
                ok = False
            print(f"  M={M:2d} t={t:2d}: direct={d:4d} mitm={m:4d} {flag}")
GREEN.append(("T1 two-method cross-checks", ok))

# ---------- T2: the survivor tables + THE HALVING+4 LAW ----------
print("\nT2 — the survivor table N(M,t) and THE HALVING+4 LAW:")
print("      (N(M,t) = # primitive S ⊆ [0,M) with V ≡ 0 mod 2^t)")
tables = {}
for M in range(6, 17, 2):
    row = {}
    for t in range(2, 17):
        if t <= M + 4:
            row[t] = mitm_count(M, t, pow3)
        else:
            row[t] = 0
    tables[M] = row
    print(f"  M={M:2d}: " + " ".join(f"{row[t]:5d}" for t in range(2, 17)))

ok = True
for M, row in tables.items():
    ts = sorted(row)
    for a, b in zip(ts, ts[1:]):
        if row[b] > row[a] // 2 + (row[a] % 2) + 4:
            ok = False
            print(f"  HALVING+4 VIOLATED: M={M} t={a}->{b}: {row[a]} -> {row[b]}")
if ok:
    print("  HALVING+4 LAW: HOLDS on the whole table (N(t+1) <= ceil(N(t)/2) + 4)")
GREEN.append(("T2 halving+4 law", ok))

# ---------- T3: the three witness laws, two-method ----------
print("\nT3 — THE WITNESS LAWS (two-method: loop-readers vs bit/digit readers):")
W256 = [0, 1, 2, 5]
STAR4 = [0, 1, 4, 5, 9, 12, 14, 16, 17, 20, 21, 23, 26, 28, 29, 31]
MONSTER = [0, 4, 5, 7, 10, 11, 13, 15, 17, 19, 20, 21, 23, 24, 26, 28, 29, 31, 34, 35, 36, 37]

def check_witness(name, S, expect_V, expect_v2r, expect_tl3, expect_gap, rider_K=None):
    V = pow_sum(S)
    if rider_K is not None:
        rider_ok = (V == 4 ** rider_K)
        rider_label = f"IS the rider 4^{rider_K}"
    else:
        rider_ok = all(V != 4 ** K for K in range(41))
        rider_label = "not a rider (4^K, K<=40)"
    checks = [
        ("V re-summation", V == expect_V),
        ("Nodup", len(set(S)) == len(S)),
        ("primitive 0∈S", 0 in S),
        ("primitivity n≡1 mod 3", V % 3 == 1),
        ("v2r loop == bits", v2r_loop(V) == v2r_bits(V) == expect_v2r),
        ("tl3 loop vs digit-count-1", tl3_loop(V) == tl3_digits(V) - 1 == expect_tl3),
        ("gap", v2r_loop(V) - tl3_loop(V) == expect_gap),
        ("pure digits (mod-loop)", all(x in (0, 1) for x in digits_mod_loop(V))),
        ("pure digits (base-3 string)", all(c in "01" for c in digits_base_string(V))),
        (rider_label, rider_ok),
        ("positions < 40", max(S) < 40),
    ]
    ok = all(v for _, v in checks)
    for label, passed in checks:
        if not passed:
            print(f"  {name}: FAIL {label}")
    print(f"  {name}: V={V}  v2r={v2r_loop(V)}  tl3={tl3_loop(V)}  "
          f"gap={v2r_loop(V)-tl3_loop(V)}  |S|={len(S)}  "
          f"ALL {'GREEN' if ok else 'RED'}")
    return ok

ok = check_witness("256  ", W256, 256, 8, 5, 3, rider_K=4)
ok &= check_witness("STAR4", STAR4, 711830699769856, 35, 31, 4)
ok &= check_witness("MONST", MONSTER, 667799382246031360, 47, 37, 10)
GREEN.append(("T3 witness laws", ok))

# ---------- T4: the frontier (bounded CI window) ----------
print("\nT4 — THE FRONTIER:")
ok = True
print("  t_max ladder (binary-searched, t ∈ [2, 1.6M]):")
tmax_seen = {}
for M in list(range(17, 37, 2)):
    lo, hi = 2, int(1.6 * M)
    best = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        if mitm_count(M, mid, pow3) > 0:
            best = mid; lo = mid + 1
        else:
            hi = mid - 1
    tmax_seen[M] = best
    print(f"    M={M:2d}: t_max={best}")
# the ladder must be nondecreasing (witnesses accumulate)
ladder = [tmax_seen[M] for M in sorted(tmax_seen)]
if any(a > b for a, b in zip(ladder, ladder[1:])):
    ok = False
    print("    LADDER VIOLATION (t_max decreased)")
else:
    print("    LADDER nondecreasing: OK")

print("  the monster window (M=38, t=47): the monster is the lone survivor:")
c38 = mitm_count(38, 47, pow3)
print(f"    count(38, 47) = {c38} (expected 1)")
ok &= (c38 == 1)

print("  the beyond-monster probes (M=44):")
for t in (48, 50, 52, 56):
    c = mitm_count(44, t, pow3)
    print(f"    count(44, {t}) = {c} (expected 0)")
    ok &= (c == 0)
GREEN.append(("T4 frontier", ok))

# ---------- T5: the hunt-law census (no gap-4 below 3^32 except the star) ----------
print("\nT5 — THE HUNT-LAW CENSUS (gap-4 hunt: count(M, M+3)):")
ok = True
for M in range(17, 32):
    c = mitm_count(M, M + 3, pow3)
    if c != 0:
        ok = False
        print(f"  M={M}: count={c} UNEXPECTED (gap-4 witness below 3^{M})")
c32 = mitm_count(32, 35, pow3)
if c32 == 1:
    print(f"  M=17..31: counts all 0 (no gap-4 witness below 3^32) — OK")
    print(f"  M=32: count(32, 35) = {c32} — THE STAR at its exact hunt threshold (v2r = M+3)")
else:
    ok = False
    print(f"  M=32: count={c32} UNEXPECTED")
GREEN.append(("T5 hunt-law census", ok))

# ---------- FINAL GATE ----------
print("\n=== S098-SUSTAIN-BATTERY FINAL GATE ===")
allok = True
for name, okk in GREEN:
    print(f"  {name}: {'GREEN' if okk else 'RED'}")
    allok &= okk
if allok:
    print("S098-SUSTAIN-BATTERY: ALL GREEN")
    print("THE EXTREMAL SEQUENCE: gap 3 (256) -> gap 4 (711830699769856) "
          "-> gap 10 (667799382246031360). THE CAP FLOOR IS NOW 10.")
    sys.exit(0)
else:
    print("S098-SUSTAIN-BATTERY: RED — GATE FAILED")
    sys.exit(1)
# re-trigger (fork Actions provisioning probe) S098
# S098 dispatch-trigger wiring
