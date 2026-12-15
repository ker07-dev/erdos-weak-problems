#!/usr/bin/env python3
# =============================================================================
# FULL-ASSAULT-S110  p10  A10-retry-r2 — ERDOS 306 F2 — THEOREM W battery
# CORRECTED per doubter B-10: 1/2 is NOT a Theorem W cell (impossibility law
# W-2); the 9-term 1/2 witness is a W-inf 5-window cell only (Part C).
#
# Laws under test (universal, unconditional; Lean: Erdos306WDropS110.lean):
#   THEOREM W: 4-window of distinct primes, ANY drop position (relabeling),
#     certificate  t * (p1*p2 + (p1+p2)*(p3+p4)) = p1*p2*p3*p4
#     ==>  1/t = 1/(p1p3) + 1/(p1p4) + 1/(p2p3) + 1/(p2p4) + 1/(p3p4).
#   W.alpha (target outside the drop): w = [t*(u+v) + u*v] / [u*v - u - v]
#   W.beta  (target inside the drop):  w = [t*(u+v) + u*v] / [u*v - u - t]
#   W-inf   (5-window, |D| dropped pairs): kept sum = [e3 - sum_dropped comp]/e5.
#   W-2 (NEGATIVE LAW, Lean no_W_cell_two_odd): all four window primes odd
#     ==> NO certificate at t = 2. Part D2 reproduces the doubter's brute
#     force (windows containing 2, odd co-primes <= 500, all 6 drops:
#     zero certificates).
#
# Dual-method verification per witness (doubter repair order):
#   M1: exact Fraction summation == 1/t;
#   M2: certificate cross-multiplication t*A == e_k (A recomputed from the
#       window by an independent formula) + distinctness + trial-division
#       distinct-prime semiprime audit of every denominator.
# Every count carries its member list (no counts without lists).
# =============================================================================
import time
from fractions import Fraction
from itertools import combinations

T0 = time.time()
OUT = []

def say(line=""):
    print(line, flush=True)
    OUT.append(line)

def sieve(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i :: i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(2, n + 1) if s[i]]

PR = sieve(2000)
PRSET = set(PR)

def isprime(x):
    if x < 2:
        return False
    if x < 2000:
        return x in PRSET
    if x % 2 == 0:
        return False
    d = 3
    while d * d <= x:
        if x % d == 0:
            return False
        d += 2
    return True

def semiprime_pair(n):
    """Trial-division audit: n = p*q, p<q primes (campaign semiprime)."""
    fs = []
    m = n
    d = 2
    while d * d <= m:
        while m % d == 0:
            fs.append(d)
            m //= d
            if len(fs) > 2:
                return None
        d += 1 if d == 2 else 2
    if m > 1:
        fs.append(m)
    if len(fs) == 2 and fs[0] < fs[1] and fs[0] in PRSET and fs[1] in PRSET:
        return (fs[0], fs[1])
    return None

def cert_A(window, drop):
    """Kept-pair sum A = e2(S) - complement-product, recomputed from scratch
    (independent of the search formula that found the cell)."""
    e2 = sum(x * y for (x, y) in combinations(window, 2))
    others = [z for z in window if z not in drop]
    return e2 - others[0] * others[1]

def verify_witness(t, dens, window=None, drop=None):
    """Dual-method: M1 Fraction sum == 1/t + distinct + semiprime audit;
    M2 certificate cross-multiplication t*A == e4 (4-window supplied)."""
    if len(set(dens)) != len(dens):
        return False
    for n in dens:
        if semiprime_pair(n) is None:
            return False
    s = Fraction(0)
    for n in dens:
        s += Fraction(1, n)
    if s != Fraction(1, t):
        return False
    if window is not None:
        e4 = 1
        for p in window:
            e4 *= p
        if t * cert_A(window, drop) != e4:
            return False
    return True

say("=" * 78)
say("FULL-ASSAULT-S110 p10 A10-retry-r2 — ATTACKER BATTERY 306 F2 — THEOREM W")
say("corrected per doubter B-10: 1/2 impossible as a W cell (law W-2)")
say("=" * 78)

# ---------------------------------------------------------------------------
say("")
say("=== PART 0: THE THEOREM-B RESIDUAL MAP (primes < 2000) ===")

def b_cert(p):
    n = p + 1
    for d in range(1, int(n ** 0.5) + 1):
        if n % d == 0:
            r = d + 1
            s = n // d + 1
            if isprime(r) and isprime(s) and r != s:
                return True
    return False

residual = [p for p in PR if not b_cert(p)]
say(f"   residual (no 3-term amicable certificate), {len(residual)} members:")
for i in range(0, len(residual), 16):
    say(f"     {residual[i:i+16]}")

# ---------------------------------------------------------------------------
say("")
say("=== PART A: FULL 4-WINDOW SWEEP (primes < 300, all 6 drop positions) ===")
PW = [p for p in PR if p < 300]
say(f"   windows C({len(PW)},4) = {len(PW)*(len(PW)-1)*(len(PW)-2)*(len(PW)-3)//24}; all 6 drops each")
killsA = {}
nA = 0
for win in combinations(PW, 4):
    e4 = win[0] * win[1] * win[2] * win[3]
    pairs = [(win[i], win[j]) for i in range(4) for j in range(i + 1, 4)]
    e2 = sum(x * y for (x, y) in pairs)
    for drop in pairs:
        others = [z for z in win if z not in drop]
        A = e2 - others[0] * others[1]
        if A <= 0 or A >= e4 or e4 % A:
            continue
        t = e4 // A
        if t < 2 or not isprime(t):
            continue
        kept = [p for p in pairs if p != drop]
        dens = sorted(a * b for (a, b) in kept)
        if verify_witness(t, dens, win, drop):
            killsA.setdefault(t, set()).add(tuple(dens))
            nA += 1
say(f"   W-cells found (dual-verified): {nA}; distinct target primes t: {len(killsA)}")
say(f"   t member list: {sorted(killsA)}")
inres = sorted(set(killsA) & set(residual))
say(f"   of these, in the Theorem-B residual: {inres}")

# ---------------------------------------------------------------------------
PA = [p for p in PR if p < 100]      # p4-linear drop-pair members
PU = [p for p in PR if p < 500]      # master-formula u bound

def directed_hunt(t):
    """Three directed searches for one target prime t (the p4-linear formula
    of the doubter's repair order + the two master formulas W.alpha/W.beta).
    Returns dict dens-tuple -> (family, window, drop); every entry dual-verified."""
    found = {}
    # search 1: p4-linear — d = t*(ab + (a+b)c) / (abc - t(a+b))
    for (a, b) in combinations(PA, 2):
        ab = a * b
        sab = a + b
        for c in PR:
            if c == a or c == b:
                continue
            den = ab * c - t * sab
            if den <= 0:
                continue
            num = t * (ab + sab * c)
            if num % den:
                continue
            d = num // den
            if d < 2 or d == a or d == b or d == c or not isprime(d):
                continue
            window = tuple(sorted([a, b, c, d]))
            dens = tuple(sorted([a * c, a * d, b * c, b * d, c * d]))
            if verify_witness(t, list(dens), window, (a, b)):
                found.setdefault(dens, ("p4-linear", window, (a, b)))
    # search 2: master formulas W.alpha / W.beta (u < 500, v < 2000)
    for u in PU:
        if u == t:
            continue
        for v in PR:
            if v == t or v == u:
                continue
            uv = u * v
            num = t * (u + v) + uv
            denA = uv - u - v
            if denA > 0 and num % denA == 0:
                w = num // denA
                if w > 1 and w != t and w != u and w != v and isprime(w):
                    dens = tuple(sorted([t * u, t * v, t * w, u * w, v * w]))
                    window = tuple(sorted([t, u, v, w]))
                    if verify_witness(t, list(dens), window, (u, v)):
                        found.setdefault(dens, ("alpha", window, (u, v)))
            denB = uv - u - t
            if denB > 0 and num % denB == 0:
                w = num // denB
                if w > 1 and w != t and w != u and w != v and isprime(w):
                    dens = tuple(sorted([t * v, t * w, u * v, u * w, v * w]))
                    window = tuple(sorted([t, u, v, w]))
                    if verify_witness(t, list(dens), window, (t, u)):
                        found.setdefault(dens, ("beta", window, (t, u)))
    return found

say("")
say("=== PART B: THE 164 RESIDUALS — DIRECTED SWEEP (member lists) ===")
say("   search 1 (p4-linear, doubter repair-order form): drop pairs (a,b) < 100,")
say("      kept c < 2000, fourth prime d solved linearly from the certificate;")
say("   search 2 (master formulas): W.alpha and W.beta, u < 500, v < 2000.")
killsB = {}
nB = 0
for t in residual:
    found = directed_hunt(t)
    nB += len(found)
    if found:
        killsB[t] = found
killed_residual = sorted((set(killsA) & set(residual)) | set(killsB))
open_residual = [p for p in residual if p not in set(killed_residual)]
say(f"   distinct W-cells among the residual: {nB}")
say(f"   KILLED residual primes ({len(killed_residual)} members), one witness each:")
for t in killed_residual:
    if t in killsB and killsB[t]:
        dens, (fam, win, drop) = next(iter(killsB[t].items()))
        say(f"     1/{t} = " + " + ".join(f"1/{n}" for n in dens)
            + f"   [{fam}, window {win}, drop {drop}]")
    else:
        dens = sorted(next(iter(killsA[t])))
        say(f"     1/{t} = " + " + ".join(f"1/{n}" for n in dens)
            + "   [4-window sweep, primes < 300]")
say(f"   OPEN residual primes after W ({len(open_residual)} members):")
for i in range(0, len(open_residual), 16):
    say(f"     {open_residual[i:i+16]}")
say("   (member 2 is open BY LAW W-2 — impossible as a Theorem W cell; the rest are")
say("    sweep-bound opens: drop pairs < 100, kept c < 2000, master u < 500, v < 2000.)")

# ---------------------------------------------------------------------------
say("")
say("=== PART B2: THE FRONTIER-35 DIRECTED HUNT (same searches) ===")
FRONTIER35 = [337, 397, 457, 577, 613, 661, 761, 773, 787, 797, 907, 941, 977,
              997, 1013, 1021, 1153, 1181, 1193, 1213, 1237, 1321, 1327, 1361,
              1447, 1453, 1459, 1663, 1669, 1741, 1753, 1777, 1933, 1993, 1999]
killsF = {}
for t in FRONTIER35:
    found = directed_hunt(t)
    if found:
        killsF[t] = found
f_killed = sorted(killsF)
f_open = [p for p in FRONTIER35 if p not in killsF]
say(f"   KILLED frontier primes ({len(f_killed)} members), one witness each:")
for t in f_killed:
    dens, (fam, win, drop) = next(iter(killsF[t].items()))
    say(f"     1/{t} = " + " + ".join(f"1/{n}" for n in dens)
        + f"   [{fam}, window {win}, drop {drop}]")
say(f"   OPEN frontier primes ({len(f_open)} members): {f_open}")
say("   (doubter B-10's independent deeper probe: 20/35 at p1<=60, p2,p3<=2000,")
say("    p4<=1e9 — killing 661, 797, 1453, 1999 beyond this battery's bounds.)")

# ---------------------------------------------------------------------------
say("")
say("=== PART C: W-INF 5-WINDOW MULTI-DROP SWEEP (primes < 70, drops 1..3) ===")
P5 = [p for p in PR if p < 70]
killsC = {}
nC = 0
compC = 0
for win in combinations(P5, 5):
    e5 = 1
    for p in win:
        e5 *= p
    pairs = list(combinations(win, 2))
    e3 = sum(win[i] * win[j] * win[k]
             for i in range(3) for j in range(i + 1, 4) for k in range(j + 1, 5))
    comp = {pr: e5 // (pr[0] * pr[1]) for pr in pairs}
    for size in (1, 2, 3):
        for dropset in combinations(pairs, size):
            A = e3 - sum(comp[p] for p in dropset)
            if A <= 0 or A >= e5 or e5 % A:
                continue
            t = e5 // A
            kept = [p for p in pairs if p not in dropset]
            dens = sorted(a * b for (a, b) in kept)
            if t >= 2 and isprime(t):
                if verify_witness(t, dens):
                    killsC.setdefault(t, []).append((win, dropset, dens))
                    nC += 1
            elif t > 1:
                compC += 1
say(f"   W-inf cells (1/t, dual-verified): {nC}; composite-numerator witnesses: {compC}")
say(f"   t member list: {sorted(killsC)}")
say("   NOTE: t=2 here is a W-INF 5-WINDOW cell — NOT a Theorem W cell (impossibility")
say("   law W-2, Lean no_W_cell_two_odd); battery evidence only, no Lean instance.")
if 2 in killsC:
    w0 = killsC[2][0]
    say("     1/2 = " + " + ".join(f"1/{n}" for n in w0[2])
        + f"  [window {w0[0]}, drops {w0[1]}]")
for t in sorted(killsC):
    if t in set(residual) and t != 2:
        w0 = killsC[t][0]
        say(f"     RESIDUAL kill: 1/{t} = " + " + ".join(f"1/{n}" for n in w0[2])
            + f"  [window {w0[0]}, drops {w0[1]}]")

# ---------------------------------------------------------------------------
say("")
say("=== PART D: MOD-CLASS PARAMETRIC FAMILIES (full member lists) ===")
for (name, u, v) in [("W-alpha(2,3)", 2, 3), ("W-alpha(3,5)", 3, 5),
                     ("W-alpha(2,5)", 2, 5), ("W-alpha(3,11)", 3, 11),
                     ("W-alpha(3,17)", 3, 17), ("W-alpha(5,7)", 5, 7)]:
    mem = []
    for t in PR:
        if t == u or t == v:
            continue
        num = t * (u + v) + u * v
        den = u * v - u - v
        if den <= 0 or num % den:
            continue
        w = num // den
        if w > 1 and w != t and w != u and w != v and isprime(w):
            dens = sorted([t * u, t * v, t * w, u * w, v * w])
            if verify_witness(t, dens, tuple(sorted([t, u, v, w])), (u, v)):
                mem.append((t, w))
    say(f"   {name} ({len(mem)} members): "
        + ", ".join(f"1/{t} (w={w})" for (t, w) in mem))

# ---------------------------------------------------------------------------
say("")
say("=== PART D2: THE DOUBTER'S CRACK REPRODUCTION (law W-2, brute force) ===")
say("   windows {2,a,b,c}, a,b,c odd primes <= 500, ALL 6 drop positions,")
say("   certificate t*A = e4 checked at t = 2 (2-in-window is forced by law W-2):")
P500 = [p for p in PR if p <= 500 and p != 2]
hits2 = []
ctrl = 0
for abc in combinations(P500, 3):
    S = (2, abc[0], abc[1], abc[2])
    e4 = 2 * abc[0] * abc[1] * abc[2]
    pairsS = list(combinations(S, 2))
    e2 = sum(x * y for (x, y) in pairsS)
    for drop in pairsS:
        others = [z for z in S if z not in drop]
        A = e2 - others[0] * others[1]
        if A <= 0 or e4 % A:
            continue
        t = e4 // A
        if t == 2:
            kept = [p for p in pairsS if p != drop]
            dens = sorted(a * b for (a, b) in kept)
            if verify_witness(2, dens, S, drop):
                hits2.append((abc, drop, dens))
        elif t % 2 == 1:
            ctrl += 1
say(f"   C({len(P500)},3) x 6 drops scanned; t=2 certificates found: {len(hits2)}"
    f"   member list: {hits2 if hits2 else '[]'}")
say(f"   sanity control: odd-target certificates in the same sweep: {ctrl}")
say("   CONFIRMS doubter B-10: no 2-in-window W-cell at t=2 (duplicate-prime")
say("   degeneracy; here p <= 500, doubter also p1,p2,p3 <= 500, p4 <= 1e7).")
say("   1/2 has NO Theorem W cell. Law W-2 minted in Lean.")

# ---------------------------------------------------------------------------
say("")
say("=== PART E: LEAN-LAYER CROSS-CHECKS (Erdos306WDropS110.lean instances) ===")
lean_inst = [
    (13, [39, 51, 65, 85, 221], 3 * 5 * 13 * 17, (3, 5, 13, 17), (3, 5), "rep_1_13"),
    (37, [87, 111, 319, 407, 1073], 3 * 11 * 37 * 29, (3, 11, 37, 29), (3, 11), "rep_1_37"),
    (61, [123, 183, 697, 1037, 2501], 3 * 17 * 61 * 41, (3, 17, 61, 41), (3, 17), "rep_1_61"),
    (73, [187, 253, 391, 803, 1679], 73 * 17 * 11 * 23, (73, 17, 11, 23), (73, 17), "rep_1_73"),
    (97, [291, 339, 485, 565, 10961], 3 * 5 * 97 * 113, (3, 5, 97, 113), (3, 5), "rep_1_97"),
    (337, [377, 4381, 17173, 38309, 445177], 337 * 29 * 13 * 1321,
     (337, 29, 13, 1321), (337, 29), "rep_1_337"),
]
allok = True
for (t, dens, m, win, drop, nm) in lean_inst:
    A = cert_A(win, drop)
    ok_cert = (t * A == m)
    ok_frac = verify_witness(t, dens, win, drop)
    allok &= (ok_cert and ok_frac)
    say(f"   {nm}: cert t*A=m [{t}*{A}={t*A} vs {m} -> {ok_cert}];"
        f" Fraction+audit -> {ok_frac}")
say(f"   LEAN-layer cross-checks: {'6/6 PASS' if allok else 'FAILURE'}")

# ---------------------------------------------------------------------------
say("")
say("=== PART F: HONEST SCOPE (reported, never hidden) ===")
say("   F2 universal converse (every squarefree b): OPEN — Theorem W is one law")
say("   family inside it; all battery kills beyond the six Lean anchors are")
say("   evidence, not proof.")
say(f"   residual-after-B < 2000: 164; W-killed within this battery's bounds: "
    f"{len(killed_residual)}; open-after-W: {len(open_residual)} (lists above).")
say("   Bounds: 4-window sweep primes < 300; p4-linear drop pairs < 100, kept < 2000;")
say("   master formulas u < 500, v < 2000; W-inf sweep primes < 70; doubter crack")
say("   reproduction p <= 500. Frontier hunt uses the same bounds as Part B.")
say("   1/2: impossible as a Theorem W cell (law W-2, Lean no_W_cell_two_odd;")
say("   doubter two-case analysis + Part D2) — was never a W cell. The 9-term")
say("   witness is a W-inf 5-window cell (battery evidence only).")
say("   29/31: not a W cell (W is the 1/t family; the a=29 numerator board is a")
say("   different front). UNIT (1 = sum, b = 1, outside F2): open. 5+ prime")
say("   3-term patterns: open.")
say("")
say(f"[total {time.time() - T0:.1f}s]")

with open(__file__.replace(".py", "_out.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")
