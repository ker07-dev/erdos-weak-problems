#!/usr/bin/env python3
# battery461_s110.py — FULL ASSAULT S110 / A-16 ATTACKER battery for Erdős–Graham #461.
#
# THE S110 LAYER UNDER TEST (the new unconditional theorem layer, Lean mirror
# Erdos461S110.lean): the G3 COUNTING LAW  f(n,t) >= A(n,t) := #{m in [n+1,n+t] :
# s_t(m) >= t}  for ALL n and ALL t>=1, its ingredients (big-value injectivity,
# spacing), the OMEGA-reduction shape, the anchor density row A(1892,120), the
# 119 kernel achievement rows, and the census EXTENSION t in [121,126].
#
# DUAL METHOD:
#   Method A (sliding incremental census): amortized O(1) window updates,
#     Counter-based distinct tracking, deque-based A-tracking.
#   Method B (independent direct recompute): set-based distinct count and direct
#     per-m big test, no shared state with Method A.
# Every law is asserted on both paths where applicable; receipts are written to
# receipts461_s110.txt and stdout.

import sys, random

OUT = open("/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p16-erdos-461/receipts461_s110.txt", "w")
def emit(s=""):
    print(s); OUT.write(s + "\n"); OUT.flush()

def primes_below(t):
    n = max(t, 2)
    sieve = [True] * n
    sieve[0:2] = [False, False]
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i*i::i] = [False] * len(sieve[i*i::i])
    return [i for i in range(n) if sieve[i]]

def s_component(m, primes):
    # s_t(m): product over p in primes of p^v_p(m).  Independent of t beyond the list.
    s = 1
    for p in primes:
        if p > m:
            break
        while m % p == 0:
            m //= p
            s *= p
    return s

# ---------------------------------------------------------------- Method B ----
def f_direct(n, t, primes):
    vals = [s_component(m, primes) for m in range(n + 1, n + t + 1)]
    return len(set(vals))

def A_direct(n, t, primes):
    return sum(1 for m in range(n + 1, n + t + 1) if s_component(m, primes) >= t)

# ---------------------------------------------------------------- Method A ----
def sliding_census(t, N_MAX):
    """Method A: slide the window [n+1, n+t] for n in [0, N_MAX).
    Returns (min_f, argmin_f, min_A, argmin_A, min_ratio_A_over_t, violations, windows)."""
    from collections import Counter, deque
    primes = primes_below(t)
    dq = deque()               # values of the current window, oldest first
    cnt = Counter()            # value -> multiplicity
    a_cnt = 0                  # number of m in window with s_t(m) >= t
    viol = 0                   # windows where f < A (the G3 law must NEVER break)
    min_f, arg_f = 10**9, -1
    min_A, arg_A = 10**9, -1
    for m in range(1, t + 1):
        v = s_component(m, primes)
        dq.append(v); cnt[v] += 1
        if v >= t: a_cnt += 1
    f = len(cnt)
    if f < a_cnt: viol += 1
    if f < min_f: min_f, arg_f = f, 0
    if a_cnt < min_A: min_A, arg_A = a_cnt, 0
    for n in range(1, N_MAX):
        v_old = dq.popleft(); cnt[v_old] -= 1
        if cnt[v_old] == 0: del cnt[v_old]
        if v_old >= t: a_cnt -= 1
        v_new = s_component(n + t, primes)
        dq.append(v_new); cnt[v_new] += 1
        if v_new >= t: a_cnt += 1
        f = len(cnt)
        if f < a_cnt: viol += 1
        if f < min_f: min_f, arg_f = f, n
        if a_cnt < min_A: min_A, arg_A = a_cnt, n
    return min_f, arg_f, min_A, arg_A, viol

# ------------------------------------------------- kernel ACH table (119 rows)
ACH = [
 (2,0,1),(3,0,2),(4,3,3),(5,9,3),(6,56,4),(7,176,4),(8,1255,5),(9,2515,5),
 (10,2514,6),(11,5034,6),(12,55433,7),(13,55433,7),(14,33,9),(15,352,9),
 (16,81,10),(17,3180,10),(18,56,11),(19,12145,11),(20,2457,12),(21,129272,12),
 (22,2457,13),(23,73515,13),(24,129269,14),(25,30177,15),(26,30177,15),
 (27,192,16),(28,190,17),(29,190,17),(30,183992,17),(31,83358,18),(32,1276,19),
 (33,183991,19),(34,19995,20),(35,9984,21),(36,107433,21),(37,9982,22),
 (38,280,23),(39,107430,23),(40,1281,24),(41,1281,24),(42,1276,25),(43,1276,25),
 (44,1275,26),(45,1276,26),(46,1276,26),(47,1275,27),(48,1274,28),(49,1273,29),
 (50,378,30),(51,1276,30),(52,1275,31),(53,1276,31),(54,533,32),(55,378,33),
 (56,78185,33),(57,392,34),(58,378,35),(59,380,35),(60,533,36),(61,904,36),
 (62,392,37),(63,904,37),(64,533,38),(65,392,39),(66,392,39),(67,380,40),
 (68,1251,40),(69,742,41),(70,904,41),(71,1251,41),(72,651,43),(73,651,43),
 (74,904,44),(75,904,44),(76,903,45),(77,904,45),(78,904,45),(79,904,45),
 (80,903,46),(81,904,46),(82,903,47),(83,902,48),(84,760,50),(85,742,51),
 (86,1128,51),(87,2420,51),(88,756,52),(89,1541,52),(90,1541,52),(91,1540,53),
 (92,752,54),(93,742,55),(94,750,55),(95,1162,55),(96,1541,55),(97,1162,56),
 (98,2420,56),(99,2420,56),(100,2419,57),(101,2420,57),(102,2419,59),
 (103,1541,60),(104,2415,60),(105,1892,61),(106,2415,61),(107,1892,62),
 (108,1281,64),(109,1281,64),(110,2409,64),(111,2408,65),(112,2409,65),
 (113,1771,66),(114,2930,66),(115,1892,67),(116,1892,67),(117,2930,67),
 (118,2929,68),(119,2930,68),(120,1892,69),
]

def main():
    random.seed(20260206)
    emit("=== BATTERY461_S110 — FULL ASSAULT S110 / A-16 / Erdős–Graham #461 ===")
    emit("Dual-method: A = sliding incremental census; B = direct set recompute.")
    emit("")

    # ---- 0. THE ANCHOR DENSITY ROW: K := A(1892,120) (frozen into the Lean layer)
    primes120 = primes_below(120)
    K = A_direct(1892, 120, primes120)
    f_anchor = f_direct(1892, 120, primes120)
    emit(f"[ANCHOR] f(1892,120) = {f_anchor}  (kernel banked: 69)   A(1892,120) = {K}")
    assert f_anchor == 69, "anchor f mismatch vs kernel"
    emit(f"[ANCHOR] A(1892,120) = K = {K}   ratio A/t = {K/120:.4f}   A <= f: {K <= f_anchor}")
    assert K <= f_anchor

    # ---- 1. G3 COUNTING LAW f >= A on all 119 kernel achievement rows (Method B)
    bad = 0; minratio = 10.0; Abox = []
    for (t, n_t, c_t) in ACH:
        primes = primes_below(t)
        fB = f_direct(n_t, t, primes)
        AB = A_direct(n_t, t, primes)
        if fB != c_t: bad += 1; emit(f"  ROW-FAIL t={t} n={n_t} f={fB} vs ACH c={c_t}")
        if AB > fB: bad += 1; emit(f"  G3-FAIL t={t} n={n_t} A={AB} > f={fB}")
        if t >= 14:
            Abox.append((t, AB))
            minratio = min(minratio, AB / t)
    emit(f"[G3/ACH] all 119 rows re-verified by Method B: failures = {bad} (must be 0)")
    assert bad == 0
    emit(f"[G3/DENSITY] box t in [14,120] (107 rows): min A(n_t,t)/t = {minratio:.4f}"
         f"  (doc banked claim: >= 0.263)")
    assert minratio >= 0.263

    # ---- 2. SPACING LAW at the anchor (equal values force spacing >= value)
    vals = {}
    for m in range(1893, 2013):
        v = s_component(m, primes120)
        vals.setdefault(v, []).append(m)
    sp_bad = 0
    for v, ms in vals.items():
        for i in range(len(ms)):
            for j in range(i + 1, len(ms)):
                if abs(ms[i] - ms[j]) < v: sp_bad += 1
    emit(f"[SPACING] anchor window equal-value pairs violating |m-m'| >= v: {sp_bad} (must be 0)")
    assert sp_bad == 0

    # ---- 3. G4 WEIGHTED CENSUS (informational, doc-banked): f >= sum s/(s+t-1)
    import math
    g4_bad = 0
    for n in [1892, 0, 12345, 777777]:
        t = 120
        primes = primes120
        sv = [s_component(m, primes) for m in range(n + 1, n + t + 1)]
        g4 = sum(v / (v + t - 1) for v in sv)
        if f_direct(n, t, primes) < g4: g4_bad += 1; emit(f"  G4-FAIL n={n}")
    emit(f"[G4] weighted census f >= sum s/(s+t-1) on 4 sampled windows (t=120): failures = {g4_bad}")

    # ---- 4. RANDOM SPOT CHECKS (Method B): f >= A everywhere; big-injectivity.
    rbad = 0; bij_bad = 0; ratios = []
    for _ in range(300):
        t = random.randint(14, 126)
        n = random.randint(0, 10**7)
        primes = primes_below(t)
        sv = [s_component(m, primes) for m in range(n + 1, n + t + 1)]
        fB = len(set(sv)); AB = sum(1 for v in sv if v >= t)
        if AB > fB: rbad += 1; emit(f"  RANDOM-G3-FAIL n={n} t={t} A={AB} f={fB}")
        ratios.append(fB / t)
        seen = {}
        for idx, v in enumerate(sv):
            if v >= t:
                seen.setdefault(v, []).append(idx)
        for v, idxs in seen.items():
            if len(idxs) > 1: bij_bad += 1
    emit(f"[G3/RANDOM] 300 random windows (n < 10^7, t in [14,126]): G3 failures = {rbad}, "
         f"big-value multiplicity failures = {bij_bad} (both must be 0)")
    assert rbad == 0 and bij_bad == 0
    emit(f"[RATIO/RANDOM] min f/t over the 300 random windows = {min(ratios):.4f} (informational)")

    # ---- 5. LARGE-n SPOT CHECKS (Method B): the law is uniform in n.
    for n in [10**6, 10**8, 2**31]:
        for t in [40, 120]:
            primes = primes_below(t)
            fB = f_direct(n, t, primes); AB = A_direct(n, t, primes)
            emit(f"[LARGE] n={n} t={t}: f={fB} A={AB} A<=f: {AB <= fB} f/t={fB/t:.3f}")
            assert AB <= fB

    # ---- 6. CENSUS: kernel t-rows re-minimized over n < 2*10^5 (Method A), dual-checked.
    emit("")
    emit("[CENSUS-A] Method A sliding census, n < 200000:")
    for t in [14, 20, 30, 40, 120]:
        mf, af, mAn, aAn, viol = sliding_census(t, 200000)
        emit(f"  t={t:3d}: min f = {mf:3d} at n={af:6d}   min A = {mAn:3d} at n={aAn:6d}"
             f"   min A/t = {mAn/t:.4f}   G3 violations = {viol}")
        assert viol == 0
        # dual-method check of the Method-A minimizer via Method B
        fB = f_direct(af, t, primes_below(t)); AB = A_direct(aAn, t, primes_below(t))
        assert fB == mf, (t, mf, fB)
        assert AB == mAn, (t, mAn, AB)
    ach_expect = {14: (9, 33), 20: (12, 2457), 30: (17, 183992), 40: (24, 1281), 120: (69, 1892)}
    for t, (cf, nf) in ach_expect.items():
        row = [r for r in ACH if r[0] == t][0]
        assert row[1] == nf and row[2] == cf
    emit("[CENSUS-A] all five kernel anchor t-rows matched ACH exactly (min f, argmin n).")

    # ---- 7. CENSUS EXTENSION: t in [121,127] over n < 2*10^5 (NEW rows, battery-receipts).
    # ENGINE-RUN E16: t=127 appended (one more census t-row, battery-level, not Lean).
    emit("")
    emit("[CENSUS-EXT] NEW rows t in [121,127], n < 200000 (battery-level, not Lean):")
    for t in range(121, 128):
        mf, af, mAn, aAn, viol = sliding_census(t, 200000)
        emit(f"  t={t}: min f = {mf} at n={af}   min A = {mAn} at n={aAn}"
             f"   min f/t = {mf/t:.4f}  min A/t = {mAn/t:.4f}   G3 violations = {viol}")
        assert viol == 0
        fB = f_direct(af, t, primes_below(t)); AB = A_direct(aAn, t, primes_below(t))
        assert fB == mf and AB == mAn
    emit("")
    emit("=== BATTERY461_S110 GREEN — all assertions passed, dual-method agreement ===")
    emit(f"FROZEN FOR LEAN: K = A(1892,120) = {K}")
    OUT.close()

if __name__ == "__main__":
    main()
