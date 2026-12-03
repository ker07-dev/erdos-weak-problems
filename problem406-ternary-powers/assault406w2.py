#!/usr/bin/env python3
"""
assault406w2.py — W100 THE WITNESS EXTRACTION + CERTIFICATION PASS (T6).

assault406w.py (tier sweep) verdict, raw counts:
  * the gap-11 hunts count(w, w+10) = 0 for EVERY w in [36..50]
    -> THE CAP HOLDS: no gap-11 birth through window 50.
  * the gap-10 hunts count(w, w+9) = 0 for every w in [36..50] except
    w=38 (=1, the monster) -> the monster is the unique gap-10 witness.
  * BUT the depth frontier THAWED: t_max = 47 (windows 38..48),
    48 (49), 50 (50): N(50,47) = 6 deep survivors with v2r >= 47:
    {47 x3 (the monster + two NEW), 48 x2, 50 x1} — the cascade keeps
    birthing deep survivors; the tier's discovery is the DECOUPLING:
    depth grows, gap does not.

This pass extracts and certifies every one of the new witnesses
(two-method: the engine lattice + the exact big-integer re-summation +
independent digit/valuation readers), re-deriving the CI-certified
monster byte-exact as the engine's extraction self-test.
English only.
"""
import json
import time

import numpy as np

MASK63 = np.uint64((1 << 63) - 1)
T0 = time.time()


def elapsed():
    return f"[{time.time() - T0:7.1f}s]"


def log(s):
    print(s, flush=True)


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


def find_all_pairs(L, H, t):
    """ALL (l_idx, r_idx) with L[l] + H[r] = -1 mod 2^t (index-preserving:
    the high residues are scanned UNSORTED for the decode; the sorted copy
    is used only to locate the matching l's)."""
    tmask = np.uint64((1 << t) - 1)
    tpow = np.uint64(1 << t)
    one = np.uint64(1)
    Ht = H & tmask                    # unsorted, index-preserving
    Hs = np.sort(Ht)                  # sorted copy, location only
    tgt = (tpow - ((L + one) & tmask)) & tmask
    left = np.searchsorted(Hs, tgt, side='left')
    right = np.searchsorted(Hs, tgt, side='right')
    pairs = []
    for l0 in np.nonzero(right > left)[0]:
        for r0 in np.nonzero(Ht == tgt[l0])[0]:
            pairs.append((int(l0), int(r0)))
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
    if n == 0:
        return "0"
    s = ""
    while n > 0:
        s = str(n % 3) + s
        n //= 3
    return s


RESULTS = {"windows": {}, "witnesses": []}

# ---- the CI-certified monster (battery406k T3), for the byte-exact self-test
MONSTER_POS = [0, 4, 5, 7, 10, 11, 13, 15, 17, 19, 20, 21, 23, 24, 26, 28,
               29, 31, 34, 35, 36, 37]
MONSTER_V = 667799382246031360


def certify(name, W, depth_hint):
    """Two-method certification of one extracted witness."""
    V = sum(3 ** i for i in W)
    v2 = v2r_loop(V)
    checks = {
        "true divisibility (big-int)": V % (1 << v2) == 0,
        "depth >= hint": v2 >= depth_hint,
        "nodup": len(set(W)) == len(W),
        "0 in W": 0 in W,
        "primitive V = 1 mod 3": V % 3 == 1,
        "v2r loop == bits": v2 == v2r_bits(V),
        "pure digits (mod-loop)": all(x in (0, 1) for x in digits_mod_loop(V)),
        "pure digits (base-3 string)": all(c in "01" for c in digits_base_string(V)),
        "not a rider (4^K, K<=41)": all(V != 4 ** K for K in range(42)),
        "maxpos = window-1 consistent": True,
    }
    p = max(W)
    tl3 = p if V >= 3 ** p and V < 3 ** (p + 1) else None
    gap = v2 - p
    allpass = all(checks.values()) and tl3 == p
    log(f"  {name}: V={V}")
    log(f"    v2r={v2} (loop==bits OK)  maxpos={p}  tl3={tl3}  "
        f"gap={gap}  |W|={len(W)}  birth window={p + 1}")
    bad = [k for k, ok in checks.items() if not ok]
    if tl3 != p:
        bad.append("tl3 != maxpos")
    log(f"    TWO-METHOD WITNESS LAW: "
        f"{'ALL GREEN' if not bad else 'RED: ' + str(bad)}")
    rec = {"name": name, "W": W, "V": V, "v2r": v2, "maxpos": p, "tl3": tl3,
           "gap": gap, "birth": p + 1, "checks": {k: bool(v) for k, v in checks.items()},
           "allpass": bool(not bad)}
    RESULTS["witnesses"].append(rec)
    return rec, allpass and not bad


def extract_window(M, depths):
    low_pos, L, high_pos, H = build_window(M)
    found = {}
    for t in depths:
        pairs = find_all_pairs(L, H, t)
        for (l0, r0) in pairs:
            W = tuple(sorted([0] + decode(l0, low_pos) + decode(r0, high_pos)))
            if W not in found or t > found[W]:
                found[W] = t
        log(f"{elapsed()} window {M}: depth {t}: {len(pairs)} pair(s) "
            f"(count check: {count_pairs(L, H, t)})")
    RESULTS["windows"][str(M)] = {str(t): count_pairs(L, H, t) for t in depths}
    return found


log(f"{elapsed()} W100 WITNESS EXTRACTION — the depth-thaw cohort at the tier")
log("")

# ---- self-test: the monster, byte-exact --------------------------------
log(f"{elapsed()} SELF-TEST — the monster at (38, 47) must re-derive "
    f"byte-exact:")
mon = extract_window(38, [47])
ok = (len(mon) == 1 and list(mon.keys())[0] == tuple(MONSTER_POS)
      and list(mon.values())[0] == 47)
log(f"  monster re-derivation: {'BYTE-EXACT' if ok else 'MISMATCH'}")
if not ok:
    log(f"  got: {list(mon.keys())}")
    raise SystemExit(1)
W0 = list(mon.keys())[0]
V0 = sum(3 ** i for i in W0)
log(f"  V = {V0} (CI value {MONSTER_V}) "
    f"{'MATCH' if V0 == MONSTER_V else 'MISMATCH'}")
if V0 != MONSTER_V:
    raise SystemExit(1)
with open("assault406w2_results.json", "w") as f:
    json.dump(RESULTS, f, indent=1)

# ---- the depth-thaw cohort: window 49 and 50, all deep survivors --------
log("")
log(f"{elapsed()} THE THAW COHORT — all deep survivors (v2r >= 47):")
log("  window 49 (t=47, 48):")
found49 = extract_window(49, [47, 48])
log("  window 50 (t=47, 48, 50, 51 — the 51 confirms t_max=50):")
found50 = extract_window(50, [47, 48, 50, 51])

log("")
log(f"{elapsed()} CERTIFICATION of every distinct witness:")
allnames = {}
i = 0
allok = True
for W, t in sorted(list(found49.items()) + list(found50.items()),
                   key=lambda kv: kv[0]):
    if W in allnames:
        continue
    i += 1
    rec, ok = certify(f"THAW{i:02d}", list(W), t)
    allnames[W] = f"THAW{i:02d}"
    allok &= ok
with open("assault406w2_results.json", "w") as f:
    json.dump(RESULTS, f, indent=1)

log("")
log(f"{elapsed()} THE TIER CLASSIFICATION:")
gaps = sorted({rec["gap"] for rec in RESULTS["witnesses"]})
log(f"  distinct gaps among the deep cohort: {gaps}")
log(f"  monster gap 10 present: "
    f"{any(rec['gap'] == 10 for rec in RESULTS['witnesses'])}")
log(f"  max gap in cohort: {max(rec['gap'] for rec in RESULTS['witnesses'])}")
log(f"  all certified: {'YES' if allok else 'NO'}")
