#!/usr/bin/env python3
"""
assault406w.py — W100 THE CAP-WAVE TIER EXTENSION (T6 / ROUND-012).

The S098 state (CI-certified battery406k.py, run 46957078976 log):
  extremal gap sequence 3 -> 4 -> 10 (256 / STAR4 / MONSTER),
  t_max(38..44) = 47 (the monster, born 38, alone at M=44 for t=48..56),
  cap floor = 10, horizon certified to window 44.

THE CELL THIS STRIKE STRIKES: the CAP growth question — the wave's
continuation.  Does the maximal gap (v2r - ternaryLog3 on primitive
0/1-ternary numbers) stay bounded?  Drive the next extremal: the sequence
after 10.  This engine extends the survivor-census architecture ONE FULL
TIER: every integer window M in [36..50] (search space 2^49 at M=50 = 16x
the S098 frontier), all hunts certified by a NEW meet-in-the-middle engine
(numpy subset-sum lattice mod 2^63) whose every output is pinned
byte-exact against the CI-certified S098 receipts (the pure-Python MITM,
the t_max ladder, the survivor tables, the monster window, the beyond-
probes) before any new number is believed.

Method N (this engine): in-place doubling subset-sum arrays in uint64,
masked mod 2^63 (exact for every depth t <= 63: reduction mod 2^t factors
through mod 2^63); split [1,M) into low/high halves; per depth t, sort the
high residues mod 2^t and binary-search-match the low targets
(-1 - L) mod 2^t; the pair count IS the survivor count N(M,t) (each
primitive witness W = {0} u W' has a UNIQUE (low, high) split).

Cross-methods: Method P (the CI-certified pure-Python MITM of battery406k,
byte-identical function copy) and Method D (direct brute sweep).  Any
disagreement = hard abort.

Outputs: assault406w_output.txt (tee), assault406w_results.json (ckpt
after every window).  English only.
"""
import json
import sys
import time

import numpy as np

MASK63 = np.uint64((1 << 63) - 1)
T0 = time.time()


def elapsed():
    return f"[{time.time() - T0:7.1f}s]"


# ---------------------------------------------------------------- Method N
def subset_sums_mod63(positions):
    """A[j] = (sum of 3^positions[k] over set bits k of j) mod 2^63.
    In-place doubling; entries stay < 2^63 (sums of two < 2^63 values fit
    uint64 without wraparound, then masked)."""
    n = len(positions)
    A = np.zeros(1 << n, dtype=np.uint64)
    for k in range(n):
        m = 1 << k
        p = np.uint64(pow(3, positions[k], 1 << 63))
        np.add(A[:m], p, out=A[m:2 * m])
        A[m:2 * m] &= MASK63
    return A


def build_window(M):
    """Low/high split of the positions [1, M): W = {0} u W', W' lives on
    [1, M).  Returns (low_positions, L, high_positions, H)."""
    n = M - 1
    h = n // 2
    low_pos = list(range(1, 1 + h))
    high_pos = list(range(1 + h, M))
    L = subset_sums_mod63(low_pos)
    H = subset_sums_mod63(high_pos)
    return low_pos, L, high_pos, H


def count_pairs(L, H, t, chunk=1 << 22):
    """N(M, t) = #{W' subset of [1,M) : 1 + sum(W') = 0 mod 2^t}
    = #{(l, r) : L[l] + H[r] = -1 mod 2^t}.  Exact for t <= 63."""
    tmask = np.uint64((1 << t) - 1)
    tpow = np.uint64(1 << t)
    one = np.uint64(1)
    Ht = H & tmask
    Ht.sort()  # in-place
    total = 0
    for i in range(0, len(L), chunk):
        lch = L[i:i + chunk]
        r1 = (lch + one) & tmask          # (1 + L) mod 2^t
        tgt = (tpow - r1) & tmask         # -(1 + L) mod 2^t
        left = np.searchsorted(Ht, tgt, side='left')
        right = np.searchsorted(Ht, tgt, side='right')
        total += int(np.add.reduce(right - left))
    return total


def find_pair(L, H, t):
    """One (l_idx, r_idx) with L[l] + H[r] = -1 mod 2^t, or None."""
    tmask = np.uint64((1 << t) - 1)
    tpow = np.uint64(1 << t)
    one = np.uint64(1)
    r1 = (L + one) & tmask
    tgt = (tpow - r1) & tmask
    Ht = H & tmask
    Ht.sort()
    left = np.searchsorted(Ht, tgt, side='left')
    right = np.searchsorted(Ht, tgt, side='right')
    hits = np.nonzero(right > left)[0]
    if len(hits) == 0:
        return None
    l0 = int(hits[0])
    r0 = int(np.nonzero(Ht == tgt[l0])[0][0])
    return l0, r0


def decode(idx, positions):
    S = []
    k = 0
    while idx:
        if idx & 1:
            S.append(positions[k])
        idx >>= 1
        k += 1
    return S


def v2r(n):
    v = 0
    while n > 0 and n % 2 == 0:
        v += 1
        n //= 2
    return v


# ------------------------------------------- Method P (battery406k, verbatim)
def mitm_count(M, t, pow3):
    """Pure-Python MITM (byte-identical copy of battery406k.mitm_count —
    the CI-certified S098 engine; import would re-run the battery)."""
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
    """Direct brute sweep (byte-identical copy of battery406k.direct_count)."""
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
RESULTS = {"crosschecks": {}, "landmarks": {}, "sweep": {}, "tables": {},
           "tmax_ladder": {}, "witnesses": []}


def log(s):
    print(s, flush=True)


# ================================================================ PHASE 0
log(f"{elapsed()} W100 TIER ENGINE — Method N (numpy lattice mod 2^63) vs "
    f"Method P (CI-certified pure MITM) vs Method D (direct brute)")
log("")

# --- three-way agreement grid ---
log(f"{elapsed()} PHASE 0a — three-way agreement (N vs P vs D):")
ok = True
for M in (10, 11, 12):
    low_pos, L, high_pos, H = build_window(M)
    for t in (4, 8, 10, 12):
        if t <= M + 2:
            n_ = count_pairs(L, H, t)
            p_ = mitm_count(M, t, pow3)
            d_ = direct_count(M, t, pow3)
            good = (n_ == p_ == d_)
            ok &= good
            log(f"  M={M:2d} t={t:2d}: N={n_:5d} P={p_:5d} D={d_:5d} "
                f"{'OK' if good else 'MISMATCH'}")
            RESULTS["crosschecks"][f"M{M}_t{t}"] = [n_, p_, d_]
if not ok:
    log("FATAL: three-way disagreement"); sys.exit(1)
log(f"{elapsed()} THREE-WAY GRID: ALL OK")

# --- the M=16 survivor row, byte-exact vs the CI-certified T2 table ---
log(f"{elapsed()} PHASE 0b — the M=16 survivor row vs the CI-certified "
    f"T2 table (battery406k run 46957078976):")
published_row = [8256, 4132, 2067, 1033, 516, 258, 126, 64, 34, 15, 8, 3, 2, 2, 1]
low_pos, L, high_pos, H = build_window(16)
mine = [count_pairs(L, H, t) for t in range(2, 17)]
ok = (mine == published_row)
log(f"  published : {published_row}")
log(f"  engine N  : {mine}  {'BYTE-EXACT' if ok else 'MISMATCH'}")
RESULTS["landmarks"]["M16_row"] = mine
if not ok:
    log("FATAL: M=16 row mismatch"); sys.exit(1)

# --- the CI-certified landmarks: monster window + beyond-probes ---
log(f"{elapsed()} PHASE 0c — the S098 landmarks (byte-exact):")
landmarks = [(38, 47, 1), (44, 48, 0), (44, 50, 0), (44, 52, 0), (44, 56, 0)]
cache = {}
for M, t, expect in landmarks:
    if M not in cache:
        cache[M] = build_window(M)
    low_pos, L, high_pos, H = cache[M]
    got = count_pairs(L, H, t)
    ok = (got == expect)
    log(f"  count({M}, {t}) = {got} (expected {expect}) "
        f"{'OK' if ok else 'MISMATCH'}")
    RESULTS["landmarks"][f"count_{M}_{t}"] = got
    if not ok:
        log("FATAL: landmark mismatch"); sys.exit(1)
log(f"{elapsed()} LANDMARKS: ALL BYTE-EXACT")

# --- the t_max ladder 17..35 (odd), byte-exact vs CI-certified T4 ---
log(f"{elapsed()} PHASE 0d — the t_max ladder vs the CI-certified T4:")
published_ladder = {17: 16, 19: 16, 21: 18, 23: 19, 25: 25, 27: 25, 29: 28,
                   31: 30, 33: 35, 35: 35}
ok = True
for M, expect in published_ladder.items():
    lo, hi = 2, int(1.6 * M)
    best = 0
    low_pos, L, high_pos, H = build_window(M)
    while lo <= hi:
        mid = (lo + hi) // 2
        if count_pairs(L, H, mid) > 0:
            best = mid
            lo = mid + 1
        else:
            hi = mid - 1
    good = (best == expect)
    ok &= good
    log(f"  M={M:2d}: t_max={best} (published {expect}) "
        f"{'OK' if good else 'MISMATCH'}")
    RESULTS["tmax_ladder"][str(M)] = best
    if not good:
        log("FATAL: ladder mismatch"); sys.exit(1)
log(f"{elapsed()} LADDER: ALL BYTE-EXACT — Method N is the certified engine")

with open("assault406w_results.json", "w") as f:
    json.dump(RESULTS, f, indent=1)

# ================================================================ PHASE 1
# THE TIER SWEEP — every integer window M in [36..50].
#   freeze   : count(M, 48)  — is anything born with v2r >= 48?
#   hunt10   : count(M, M+9) — gap-10 births (the monster was born at 38)
#   hunt11   : count(M, M+10) — gap-11 births (THE CAP QUESTION)
log("")
log(f"{elapsed()} PHASE 1 — THE TIER SWEEP (windows 36..50, all integers):")
log("  [t_max(w) >= 47 for w >= 38 by the monster; count(M,48)=0 => t_max=47]")
log("  [gap-G witness born at window w <=> caught by count(w, w+G-1)]")
log("  M   count(M,48)   count(M,M+9)   count(M,M+10)   t_max(M)")
sweep = {}
for M in range(36, 51):
    low_pos, L, high_pos, H = build_window(M)
    c48 = count_pairs(L, H, 48)
    c9 = count_pairs(L, H, M + 9)
    c10 = count_pairs(L, H, M + 10)
    if c48 == 0:
        tmax = 47 if M >= 38 else None
        if tmax is None:  # windows 36..37: full binary search
            lo, hi, best = 2, 63, 0
            while lo <= hi:
                mid = (lo + hi) // 2
                if count_pairs(L, H, mid) > 0:
                    best = mid
                    lo = mid + 1
                else:
                    hi = mid - 1
            tmax = best
    else:
        lo, hi, best = 47, 63, 47
        while lo <= hi:
            mid = (lo + hi) // 2
            if count_pairs(L, H, mid) > 0:
                best = mid
                lo = mid + 1
            else:
                hi = mid - 1
        tmax = best
    log(f"  {M:2d}   {c48:6d}        {c9:6d}          {c10:6d}         "
        f"{tmax if tmax is not None else '?'}")
    sweep[M] = {"c48": c48, f"c_M{M}_p9": c9, f"c_M{M}_p10": c10,
                "tmax": tmax}
    RESULTS["sweep"][str(M)] = sweep[M]
    with open("assault406w_results.json", "w") as f:
        json.dump(RESULTS, f, indent=1)
    # extraction path: any nonzero hunt is a BIRTH — pull the witness
    for label, cval, tt in ((f"M{M}+9", c9, M + 9), (f"M{M}+10", c10, M + 10),
                           (f"M{M}/48", c48, 48)):
        if cval > 0:
            log(f"  !! BIRTH at window {M} ({label}, count={cval}) — "
                f"extracting witness...")
            pr = find_pair(L, H, tt)
            if pr is not None:
                l0, r0 = pr
                W = sorted([0] + decode(l0, low_pos) + decode(r0, high_pos))
                V = sum(3 ** i for i in W)
                log(f"     W = {W}")
                log(f"     V = {V}  v2r={v2r(V)}  check V%2^{tt}==0: "
                    f"{V % (1 << tt) == 0}")
                RESULTS["witnesses"].append({"window": M, "depth": tt,
                                             "W": W, "V": V})
                with open("assault406w_results.json", "w") as f:
                    json.dump(RESULTS, f, indent=1)

log("")
log(f"{elapsed()} THE SWEEP VERDICT (raw counts above).")
with open("assault406w_results.json", "w") as f:
    json.dump(RESULTS, f, indent=1)

# ================================================================ PHASE 2
# The survivor tables at the tier (N(M,t) full rows) + halving+4 check.
log(f"{elapsed()} PHASE 2 — the survivor tables at the tier + halving+4:")
for M, trange in ((48, range(42, 58)), (50, range(44, 61))):
    low_pos, L, high_pos, H = build_window(M)
    row = {}
    for t in trange:
        row[t] = count_pairs(L, H, t)
    log(f"  N({M}, t) t={trange.start}..{trange.stop - 1}:")
    log("    " + " ".join(f"{row[t]:6d}" for t in trange))
    ok = True
    ts = sorted(row)
    for a, b in zip(ts, ts[1:]):
        if row[b] > row[a] // 2 + (row[a] % 2) + 4:
            ok = False
            log(f"    HALVING+4 VIOLATED t={a}->{b}: {row[a]} -> {row[b]}")
    log(f"    HALVING+4 LAW at M={M}: "
        f"{'HOLDS on the whole row' if ok else 'VIOLATED'}")
    RESULTS["tables"][f"M{M}"] = {str(t): row[t] for t in trange}
    RESULTS["tables"][f"M{M}_halving4"] = "HOLDS" if ok else "VIOLATED"
    with open("assault406w_results.json", "w") as f:
        json.dump(RESULTS, f, indent=1)

log("")
log(f"{elapsed()} ASSAULT406W COMPLETE — results: assault406w_results.json")
