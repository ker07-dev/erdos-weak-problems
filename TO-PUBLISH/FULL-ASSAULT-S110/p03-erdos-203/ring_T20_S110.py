#!/usr/bin/env python3
# ring_T20_S110.py — D-03 SYNTHESIZER (FULL ASSAULT S110, Erdős #203 lane-203-cover)
#
# THE T20 RING-DOUBLING BATTERY — live ground truth for the hybrid law
#   T20 RING SIGN-SPLIT LAW (Boss T17 palette/gcd-factor ⊗ Mirsky–Newman multiplicity):
#     palette(2N) = palette(N) ⊔ P(Dpp) ⊔ P(Dpm) ⊔ P(Dmp),
#     Dpp = gcd(2^N+1, 3^N+1), Dpm = gcd(2^N+1, 3^N−1), Dmp = gcd(2^N−1, 3^N+1).
# Rings: 277200→554400 (STRATEGIST Route-1 FIRST STRIKE tier) and
#        554400→1108800 (the next ring; the register's 16th tier via T20 alone).
# Dual route everywhere: T20-D-factorization || 1e7 scan; L5' strip completeness.
import math, time, signal, json
from fractions import Fraction
from sympy import factorint

T0 = time.time()
OUT = []
def say(*a):
    line = " ".join(str(x) for x in a)
    OUT.append(line); print(line, flush=True)
def el(): return time.time() - T0

def sieve_primes(n):
    s = bytearray([1]) * n
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n) if s[i]]

def order(a, q):
    o = q - 1
    divs = [1]
    for p, e in factorint(o).items():
        divs = [d * p ** k for d in divs for k in range(e + 1)]
    for d in sorted(divs):
        if pow(a, d, q) == 1:
            return d
    raise RuntimeError("order not found")

def bsgs_dlog(g, x, ordg, q):
    x %= q
    if x == 1:
        return 0
    m = int(ordg ** 0.5) + 1
    table = {}
    e = 1
    for j in range(m):
        table.setdefault(e, j)
        e = e * g % q
    inv = pow(e, -1, q)
    y = x
    for k in range(m + 1):
        if y in table:
            return (k * m + table[y]) % ordg
        y = y * inv % q
    raise RuntimeError("dlog failed")

def uv_of(q):
    o2 = order(2, q); o3 = order(3, q)
    h = o2 * o3 // math.gcd(o2, o3)
    for a in range(0, 64):
        for b in range(0, 64):
            g = pow(2, a, q) * pow(3, b, q) % q
            if order(g, q) == h:
                U = bsgs_dlog(g, 2, h, q)
                V = bsgs_dlog(g, 3, h, q)
                assert o2 == h // math.gcd(h, U) and o3 == h // math.gcd(h, V)
                assert pow(3, U, q) == pow(2, V, q) % q
                return h, U, V
    raise RuntimeError("no generator for q=%d" % q)

def GN(N):  return math.gcd(2 ** N - 1, 3 ** N - 1)
def Dpp(N): return math.gcd(2 ** N + 1, 3 ** N + 1)
def Dpm(N): return math.gcd(2 ** N + 1, 3 ** N - 1)
def Dmp(N): return math.gcd(2 ** N - 1, 3 ** N + 1)
def pfactors(n): return sorted(factorint(n).keys())
def v2(n): return (n & -n).bit_length() - 1
def strip(G, pal):
    C = G
    for q in pal:
        while C % q == 0:
            C //= q
    return C

class TO(Exception): pass
def _alarm(s, f): raise TO()

say("== ring_T20_S110.py — D-03 SYNTHESIZER: T20 ring-doubling battery "
    "(Erdős #203, S110) ==")
say("hybrid: T17 palette/gcd-factor (Boss) ⊗ Mirsky–Newman multiplicity (alien) "
    "= T20 ring sign-split law")

# ---------- 1) small-N falsification sweep of the Lean law ----------
say("\n== PART 1: small-N falsification sweep N=1..12: "
    "P(G_2N) == P(G_N) ∪ P(Dpp) ∪ P(Dpm) ∪ P(Dmp) ==")
for N in range(1, 13):
    lhs = set(pfactors(GN(2 * N)))
    rhs = set(pfactors(GN(N))) | set(pfactors(Dpp(N))) | set(pfactors(Dpm(N))) | set(pfactors(Dmp(N)))
    assert lhs == rhs, (N, lhs, rhs)
    say(f"N={N:3d}: |P(G_2N)|={len(lhs):2d} |union|={len(rhs):2d} EQUAL (law holds)")
say("12/12 — the Lean-stated law survives falsification sweep 1..12")

# ---------- 2) the rings ----------
say("\nsieving primes < 1e7 ...")
P = sieve_primes(10 ** 7)
say(f"sieved {len(P)} primes  [{el():.1f}s]")

def scan(N):
    return [q for q in P if q >= 5 and pow(2, N, q) == 1 and pow(3, N, q) == 1]

bank_rows = {}
RING = [(277200, 554400), (554400, 1108800)]
B_prev = None
for (N, M) in RING:
    say("\n" + "#" * 78)
    say(f"#### RING {N} -> {M}  (doubling; v2: {v2(N)} -> {v2(M)}) ####")
    dpp, dpm, dmp = Dpp(N), Dpm(N), Dmp(N)
    say(f"D-integers: Dpp has {len(str(dpp))} digits, Dpm {len(str(dpm))}, "
        f"Dmp {len(str(dmp))}  [{el():.1f}s]")
    Fpp, Fpm, Fmp = pfactors(dpp), pfactors(dpm), pfactors(dmp)
    say(f"P(Dpp) = {Fpp}")
    say(f"P(Dpm) = {Fpm}")
    say(f"P(Dmp) = {Fmp}")
    newT20 = sorted((set(Fpp) | set(Fpm) | set(Fmp)) - {2, 3})
    say(f"T20-NEW at ring {M}: {newT20}  ({len(newT20)} primes; sign-split "
        f"pp={len(set(Fpp) - {2,3})} pm={len(set(Fpm) - {2,3})} "
        f"mp={len(set(Fmp) - {2,3})})")
    # per-new-prime T20 law verification: sign class, h | 2N, h ∤ N, v2 top, h | q−1
    for q in newT20:
        s2, s3 = pow(2, N, q), pow(3, N, q)
        cls = ("mm(pp)" if (s2 == q - 1 and s3 == q - 1) else
               "pm" if s2 == q - 1 else "mp")
        assert s2 in (1, q - 1) and s3 in (1, q - 1) and q - 1 in (s2, s3), (q, s2, s3)
        h, U, V = uv_of(q)
        assert M % h == 0 and N % h != 0 and v2(h) == v2(M) and (q - 1) % h == 0
        say(f"  q={q}: 2^N%q={s2}, 3^N%q={s3} -> class={cls}; h={h} "
            f"({M}%h=0, {N}%h!=0, v2(h)={v2(h)}=v2({M}), h|q−1); U={U}, V={V}; weight 1/{h}")
        bank_rows[q] = [q, h, U, V, M]
    # dual route: 1e7 scan at M
    scanM = scan(M)
    scanN = scan(N)
    scanM_new = sorted(set(scanM) - set(scanN))
    say(f"scan at N={N}: {len(scanN)} palette primes; scan at M={M}: {len(scanM)} "
        f"[{el():.1f}s]")
    say(f"scan-NEW at M: {scanM_new}")
    assert set(scanM_new) == set(newT20) & set(scanM), "dual-route disagreement (in window)"
    beyond = sorted(set(newT20) - set(scanM))
    if beyond:
        say(f"beyond-window T20-NEW primes (caught by D-factorization alone): {beyond}")
    # L5' strip completeness at M
    G = GN(M)
    res = strip(G, scanM)
    say(f"G_{M}: {len(str(G))} digits; residual after strip: "
        f"{res if res != 1 else '1'}  [{el():.1f}s]")
    if res != 1:
        assert set(pfactors(res)) == set(beyond), (res, beyond)
        say("residual factors exactly to the beyond-window T20-new set: "
            "palette COMPLETE (L5′ + T20)")
    else:
        say(f"palette({M}) COMPLETE (residual strips to 1: L5′ certificate)")
    # budgets (exact rationals)
    hv = {}
    for q in scanN:
        hv[q] = uv_of(q)[0]
    for q in newT20:
        hv[q] = bank_rows[q][1]
    BN = sum(Fraction(1, hv[q]) for q in scanN)
    BM = sum(Fraction(1, hv[q]) for q in set(scanM) | set(beyond))
    dB = BM - BN
    say(f"TRUE B({N}) = {BN} = {float(BN):.6f}")
    say(f"TRUE B({M}) = {BM} = {float(BM):.6f}")
    say(f"RING NEW WEIGHT ΔB({N}->{M}) = {dB} = {float(dB):.6f}")
    cap = Fraction(len(newT20), 2 ** v2(M))
    say(f"T20 weight cap: ΔB <= omega_new / 2^v2({M}) = {len(newT20)}/{2**v2(M)} "
        f"= {float(cap):.6f}   (measured {float(dB):.6f} <= cap: {dB <= cap})")
    assert dB <= cap
    if B_prev is not None:
        say(f"register cross-check: previous-ring B + ΔB == B({M}): "
            f"{(B_prev + dB) == BM}")
        assert (B_prev + dB) == BM
    B_prev = BM
    if BM >= 1:
        verdict = "ALIVE by budget (B >= 1; kill question passes to the T16 room instrument)"
    else:
        verdict = "DEAD by budget (B < 1, T2)"
    say(f"verdict: tier {M}: {verdict}")

# ---------- 3) write bank + receipt ----------
json.dump(sorted(bank_rows.values()),
          open("/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p03-erdos-203/"
               "T20_ring_bank.json", "w"), indent=1)
say(f"\nT20 ring bank: {len(bank_rows)} certified rows (q,h,U,V,ring) written to "
    f"T20_ring_bank.json — the room-run input for the 554400/1108800 first strike")
say(f"[total {el():.1f}s]")
with open("/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p03-erdos-203/"
          "T20_SYNTH_receipt.txt", "w") as f:
    f.write("D-03 SYNTHESIZER T20 RING BATTERY RECEIPT (FULL ASSAULT S110, "
            "Erdos #203)\n" + "\n".join(OUT) + "\n")
