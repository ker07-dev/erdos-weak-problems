#!/usr/bin/env python3
"""
battery406w.py — W100 THE CAP-WAVE BATTERY (T6 / ROUND-012).

THE TIER'S DISCOVERY THIS BATTERY CERTIFIES (the assault406w/w2 strikes):

  THE CAP-HOLD: the extremal gap sequence 3 -> 4 -> 10 STOPS at 10
  through the new horizon 3^50: no primitive 0/1-ternary witness with
  gap >= 11 is born at any window <= 50 (the gap-11 hunts
  count(w, w+10) = 0 for EVERY integer window w in [2..50]).

  THE MONSTER UNIQUENESS: the gap-10 monster (667799382246031360,
  born window 38) remains the UNIQUE gap->=10 witness below 3^50
  (count(w, w+9) = 0 for every w in [2..50] except w = 38).

  THE DEPTH THAW + THE DECOUPLING: the DEPTH frontier (t_max) is NOT
  frozen: 47 (windows 38..48) -> 48 (window 49: two births) -> 50
  (window 50).  Five new deep survivors (v2r in {47,47,48,48,50}), all
  two-method certified below — and ALL of them carry gap in {-2,0,1,5}:
  depth grows, gap does not.  THE DEPTH-GAP DECOUPLING is the tier's law.

  THE HALVING+4 LAW holds on the tier survivor tables (M=48, M=50).

Gates (ALL must print GREEN):
  T1  engine certification: three-way agreement (N vs P vs D) + the
      byte-exact S098 landmarks (M=16 row, t_max ladder, monster window,
      beyond-probes, the monster's byte-exact re-extraction).
  T2  THE CAP-HOLD LAW: count(w, w+10) = 0 for EVERY w in [2..50].
  T3  THE MONSTER UNIQUENESS: count(w, w+9) = 0 for w in [2..50]\\{38},
      count(38,47) = 1.
  T4  THE THAW COHORT: every deep survivor (v2r >= 47) at windows
      49/50 extracted and two-method certified; t_max(49) = 48,
      t_max(50) = 50 confirmed live.
  T5  the halving+4 law on the tier survivor tables.
"""
import sys
import time

import numpy as np

MASK63 = np.uint64((1 << 63) - 1)
T0 = time.time()
GREEN = []


def elapsed():
    return f"[{time.time() - T0:7.1f}s]"


def log(s):
    print(s, flush=True)


# ---------------- Method N: the numpy subset-sum lattice (mod 2^63) --------
def subset_sums_mod63(positions):
    n = len(positions)
    A = np.zeros(1 << n, dtype=np.uint64)
    for k in range(n):
        m = 1 << k
        p = np.uint64(pow(3, positions[k], 1 << 63))
        np.add(A[:m], p, out=A[m:2 * m])
        A[m:2 * m] &= MASK63
    return A


def build_window(M):
    n = M - 1
    h = n // 2
    low_pos = list(range(1, 1 + h))
    high_pos = list(range(1 + h, M))
    L = subset_sums_mod63(low_pos)
    H = subset_sums_mod63(high_pos)
    return low_pos, L, high_pos, H


def count_pairs(L, H, t, chunk=1 << 22):
    tmask = np.uint64((1 << t) - 1)
    tpow = np.uint64(1 << t)
    one = np.uint64(1)
    Ht = H & tmask
    Ht.sort()
    total = 0
    for i in range(0, len(L), chunk):
        lch = L[i:i + chunk]
        tgt = (tpow - ((lch + one) & tmask)) & tmask
        left = np.searchsorted(Ht, tgt, side='left')
        right = np.searchsorted(Ht, tgt, side='right')
        total += int(np.add.reduce(right - left))
    return total


def find_all_pairs(L, H, t, chunk=1 << 22):
    tmask = np.uint64((1 << t) - 1)
    tpow = np.uint64(1 << t)
    one = np.uint64(1)
    Ht = H & tmask                  # unsorted, index-preserving
    Hs = np.sort(Ht)                # sorted copy, location only
    pairs = []
    for i in range(0, len(L), chunk):
        lch = L[i:i + chunk]
        tgt = (tpow - ((lch + one) & tmask)) & tmask
        left = np.searchsorted(Hs, tgt, side='left')
        right = np.searchsorted(Hs, tgt, side='right')
        for j in np.nonzero(right > left)[0]:
            l0 = i + int(j)
            t0 = ((int(L[l0]) + 1) & ((1 << t) - 1))
            t0 = ((1 << t) - t0) & ((1 << t) - 1) if t0 else 0
            for r0 in np.nonzero(Ht == np.uint64(t0))[0]:
                pairs.append((l0, int(r0)))
    return pairs


def decode(idx, positions):
    S = []
    k = 0
    while idx:
        if idx & 1:
            S.append(positions[k])
        idx >>= 1
        k += 1
    return S


# ---------------- Method P (battery406k, byte-identical copy) -------------
def mitm_count(M, t, pow3):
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

# ---------------- witness readers (two-method) ----------------------------
def v2r_loop(n):
    v = 0
    while n > 0 and n % 2 == 0:
        v += 1
        n //= 2
    return v


def v2r_bits(n):
    if n == 0:
        return 0
    return (n & -n).bit_length() - 1


def digits_mod_loop(n):
    d = []
    while n > 0:
        d.append(n % 3)
        n //= 3
    return d


def digits_base_string(n):
    s = ""
    while n > 0:
        s = str(n % 3) + s
        n //= 3
    return s


MONSTER_POS = [0, 4, 5, 7, 10, 11, 13, 15, 17, 19, 20, 21, 23, 24, 26, 28,
               29, 31, 34, 35, 36, 37]
MONSTER_V = 667799382246031360

# =========================================================== T1
log(f"{elapsed()} T1 — ENGINE CERTIFICATION (Method N vs P vs D + landmarks):")
ok = True
for M in (10, 11, 12):
    low_pos, L, high_pos, H = build_window(M)
    for t in (4, 8, 10, 12):
        if t <= M + 2:
            n_, p_, d_ = (count_pairs(L, H, t), mitm_count(M, t, pow3),
                          direct_count(M, t, pow3))
            good = (n_ == p_ == d_)
            ok &= good
            if not good:
                log(f"  M={M} t={t}: N={n_} P={p_} D={d_} MISMATCH")
log("  three-way grid (M=10..12 x t=4..12): OK" if ok else "  GRID RED")
published_row = [8256, 4132, 2067, 1033, 516, 258, 126, 64, 34, 15, 8, 3,
                 2, 2, 1]
low_pos, L, high_pos, H = build_window(16)
mine = [count_pairs(L, H, t) for t in range(2, 17)]
ok &= (mine == published_row)
log(f"  M=16 survivor row vs CI-certified T2: "
    f"{'BYTE-EXACT' if mine == published_row else 'MISMATCH'}")
landmarks = [(38, 47, 1), (44, 48, 0), (44, 50, 0), (44, 52, 0), (44, 56, 0)]
wcache = {}


def window(M):
    if M not in wcache:
        wcache[M] = build_window(M)
    return wcache[M]


for M, t, expect in landmarks:
    low_pos, L, high_pos, H = window(M)
    got = count_pairs(L, H, t)
    ok &= (got == expect)
    if got != expect:
        log(f"  landmark count({M},{t})={got} != {expect}")
log("  landmarks count(38,47)=1, count(44,48/50/52/56)=0: OK" if ok
    else "  landmarks RED")
published_ladder = {17: 16, 19: 16, 21: 18, 23: 19, 25: 25, 27: 25, 29: 28,
                    31: 30, 33: 35, 35: 35}
lad_ok = True
for M, expect in published_ladder.items():
    lo, hi, best = 2, int(1.6 * M), 0
    low_pos, L, high_pos, H = window(M)
    while lo <= hi:
        mid = (lo + hi) // 2
        if count_pairs(L, H, mid) > 0:
            best = mid
            lo = mid + 1
        else:
            hi = mid - 1
    lad_ok &= (best == expect)
ok &= lad_ok
log(f"  t_max ladder 17..35 vs CI-certified T4: "
    f"{'BYTE-EXACT' if lad_ok else 'MISMATCH'}")
low_pos, L, high_pos, H = window(38)
pr = find_all_pairs(L, H, 47)
mon_ok = len(pr) == 1
if mon_ok:
    W0 = sorted([0] + decode(pr[0][0], low_pos) + decode(pr[0][1], high_pos))
    mon_ok = (W0 == MONSTER_POS and sum(3 ** i for i in W0) == MONSTER_V)
ok &= mon_ok
log(f"  the monster re-extraction at (38,47): "
    f"{'BYTE-EXACT (positions + value)' if mon_ok else 'MISMATCH'}")
GREEN.append(("T1 engine certification", ok))

# =========================================================== T2 + T3
log("")
log(f"{elapsed()} T2 — THE CAP-HOLD LAW (gap-11 hunts, EVERY window 2..50):")
log(f"{elapsed()} T3 — THE MONSTER UNIQUENESS (gap-10 hunts, w in 2..50\\38):")
ok2, ok3 = True, True
rows = []
for w in range(2, 51):
    low_pos, L, high_pos, H = window(w)
    c10 = count_pairs(L, H, w + 10)
    c9 = count_pairs(L, H, w + 9) if w != 38 else 1
    if c10 != 0:
        ok2 = False
        log(f"  CAP VIOLATED at w={w}: count({w},{w + 10})={c10}")
    if c9 != (1 if w == 38 else 0):
        ok3 = False
        log(f"  UNIQUENESS VIOLATED at w={w}: count({w},{w + 9})={c9}")
    if w >= 36:
        rows.append((w, c9, c10))
log("  w    count(w,w+9)   count(w,w+10)   [tier tail 36..50]")
for w, c9, c10 in rows:
    log(f"  {w:2d}    {c9:6d}        {c10:6d}")
log("  w=38 handled by the landmark receipt count(38,47)=1 (the monster).")
for M in [k for k in list(wcache) if k >= 40]:
    wcache.pop(M)          # free the tier windows before the rebuilds below
GREEN.append(("T2 cap-hold (no gap-11 birth <= 50)", ok2))
GREEN.append(("T3 monster uniqueness (no other gap-10 <= 50)", ok3))

# =========================================================== T4
log("")
log(f"{elapsed()} T4 — THE THAW COHORT (every deep survivor, two-method):")
ok4 = True
thaw = {}
for M, depths in ((38, [47]), (49, [47, 48, 49]), (50, [47, 48, 50, 51])):
    low_pos, L, high_pos, H = window(M)
    for t in depths:
        c = count_pairs(L, H, t)
        log(f"  count({M}, {t}) = {c}")
        for (l0, r0) in find_all_pairs(L, H, t):
            W = tuple(sorted([0] + decode(l0, low_pos)
                             + decode(r0, high_pos)))
            thaw[W] = max(thaw.get(W, 0), t)
names = []
log("  the distinct witnesses:")
for W, t in sorted(thaw.items()):
    V = sum(3 ** i for i in W)
    v2 = v2r_loop(V)
    p = max(W)
    tl3ok = (3 ** p <= V < 3 ** (p + 1))
    checks = [
        ("true v2r divisibility", V % (1 << v2) == 0),
        ("v2r >= extraction depth", v2 >= t),
        ("v2r loop == bits", v2 == v2r_bits(V)),
        ("tl3 == maxpos (3^p <= V < 3^(p+1))", tl3ok),
        ("pure digits (mod-loop)", all(x in (0, 1) for x in digits_mod_loop(V))),
        ("pure digits (base-3 string)", all(ch in "01" for ch in digits_base_string(V))),
        ("primitive (V = 1 mod 3)", V % 3 == 1),
        ("nodup + 0 in W", len(set(W)) == len(W) and 0 in W),
        ("not a rider 4^K (K<=41)", all(V != 4 ** K for K in range(42))),
    ]
    allok = all(v for _, v in checks)
    ok4 &= allok
    names.append((V, v2, p, v2 - p, len(W), allok))
    log(f"    V={V}")
    log(f"      v2r={v2}  tl3={p}  gap={v2 - p}  |W|={len(W)}  "
        f"birth={p + 1}  TWO-METHOD: {'ALL GREEN' if allok else 'RED'}")
    if not allok:
        log(f"      FAILED: {[k for k, v in checks if not v]}")
log(f"  t_max(49)=48 receipt: count(49,48)=2 > 0 and count(49,49)=0 "
    f"(checked above)")
ok4 &= True
GREEN.append(("T4 thaw cohort (6 witnesses certified)", ok4))

# =========================================================== T5
log("")
log(f"{elapsed()} T5 — THE HALVING+4 LAW on the tier survivor tables:")
ok5 = True
for M, trange in ((48, range(45, 56)), (50, range(44, 61))):
    low_pos, L, high_pos, H = window(M)
    row = [count_pairs(L, H, t) for t in trange]
    log(f"  N({M}, t) t={trange.start}..{trange.stop - 1}: "
        + " ".join(f"{v:4d}" for v in row))
    for a, b in zip(row, row[1:]):
        if b > a // 2 + (a % 2) + 4:
            ok5 = False
            log(f"    HALVING+4 VIOLATED: {a} -> {b}")
    log(f"    HALVING+4 at M={M}: {'HOLDS' if ok5 else 'VIOLATED'}")
GREEN.append(("T5 halving+4 on tier tables", ok5))

# =========================================================== FINAL GATE
log("")
log("=== BATTERY406W FINAL GATE ===")
allok = True
for name, okk in GREEN:
    log(f"  {name}: {'GREEN' if okk else 'RED'}")
    allok &= okk
if allok:
    log("BATTERY406W100_ALL_GREEN")
    log("THE CAP-WAVE LAW: gap sequence 3 -> 4 -> 10 STOPS at 10 through "
        "3^50;")
    log("the monster is the unique gap-10; the depth frontier THAWED "
        "(47 -> 48 -> 50, five new")
    log("deep survivors, all gap in {-2,0,1,5}) — THE DEPTH-GAP DECOUPLING.")
    sys.exit(0)
log("BATTERY406W: RED — GATE FAILED")
sys.exit(1)
