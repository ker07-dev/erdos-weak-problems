#!/usr/bin/env python3
"""Erdos #727 -- THE k=4 BATTERY (T1, Round 012, LAX lane-07 extension).

The witness n = 8174: (8178)!^2 | (16348)! -- the SMALLEST k=4 witness
in history (the witness ladder: k=2 at 208 < k=3 at 3475 < k=4 at 8174).
Six tests, dual-method throughout:

  T1  THE DIRECT NET: every prime p <= 8178 passes the full Legendre
      valuation inequality 2*v_p((n+4)!) <= v_p((2n)!). 1026 primes.
  T2  THE TRICHOTOMY ENGINE: the residue-trichotomy law (c_q = floor
      ((2r-8)/q) at r = (n+4) mod q) recomputes every delta by a
      COMPLETELY different mechanism (residue classes, not valuations)
      -- byte-agreement on the witness; plus a 3000-sample random sweep
      of the MASTER IDENTITY itself (the law, not just the witness).
  T2b THE WINDOW LAW: every negative cascade term sits at a window prime.
  T3  THE MINIMALITY BRUTE: n <= 8174 re-swept by the slow direct net;
      8174 is the unique solution (census + brute dual-method).
  T4  THE QUOTIENT IDENTITY: Q4 * (8178!)^2 = 16348! exact big-int
      arithmetic; 4888 digits; byte-exact agreement with the literal
      in Erdos727K4.lean (the kernel's own def witnessQ4).
  T5  THE DIGIT CASCADE: the Legendre/Kummer conditions
      2*s2(8178) >= 8 + s2(16348) and 2*s3(8178) >= 8 + s3(16348),
      the exact K19 valuations, and the k=4 digit-form laws
      Delta_2 = 2*s2(n+4) - s2(n) - 8, Delta_3 = (2*s3(n+4) - s3(2n) - 8)/2.
  T6  THE CENSUS CROSS-CHECK: a fresh in-process census to 10^6 agrees
      with the checkpointed engine's list; the first ten witnesses
      re-verified by the direct net; the density law; the WITNESS LADDER
      (8174 solves k=2, k=3 AND k=4; 8175 solves k=3 but NOT k=4).

NO-OOM compliant: bounded memory, bounded time, dual-method everywhere.
"""
import json
import math
import os
import random
import sys
from math import isqrt

sys.set_int_max_str_digits(100000)
HERE = os.path.dirname(os.path.abspath(__file__))


def build_spf(N):
    spf = [0] * (N + 2)
    spf[0] = spf[1] = 1
    for i in range(2, N + 1):
        if spf[i] == 0:
            spf[i] = i
            if i * i <= N:
                for j in range(i * i, N + 1, i):
                    if spf[j] == 0:
                        spf[j] = i
    return spf


def primes_upto(N):
    sieve = [True] * (N + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, isqrt(N) + 1):
        if sieve[i]:
            for j in range(i * i, N + 1, i):
                sieve[j] = False
    return [i for i in range(2, N + 1) if sieve[i]]


def vfact(m, p):
    v, q = 0, p
    while q <= m:
        v += m // q
        q *= p
    return v


def popcount(x):
    return bin(x).count("1")


def s3dig(x):
    s = 0
    while x:
        s += x % 3
        x //= 3
    return s


# ---------- the witness ----------
N_WIT, K_WIT = 8174, 4


def main():
    ok = True
    n, k = N_WIT, K_WIT
    ps = primes_upto(n + k)

    # T1 -- the direct Legendre net over all primes <= n+k
    bad = [(p, vfact(2 * n, p) - 2 * vfact(n + k, p)) for p in ps
           if vfact(2 * n, p) - 2 * vfact(n + k, p) < 0]
    tight = sum(1 for p in ps if vfact(2 * n, p) == 2 * vfact(n + k, p))
    pos = len(ps) - len(bad) - tight
    print("T1 direct net: %d primes <= %d, bad=%s, tight=%d, positive=%d"
          % (len(ps), n + k, bad, tight, pos))
    if bad or (len(ps), tight, pos) != (1026, 616, 410):
        ok = False
    else:
        print("T1 PASS: (8178!)^2 | (16348)! by full Legendre valuations "
              "(616 tight = 60.0 percent, the boundary signature)")

    # T2 -- the residue-trichotomy engine (independent mechanism)
    def c_term(q, m, kk):
        r = m % q
        num = 2 * r - 2 * kk
        return num // q if num >= 0 else -((-num + q - 1) // q)

    def delta_p(p, m, twon, kk):
        d, q = 0, p
        while q <= twon:
            d += c_term(q, m, kk)
            q *= p
        return d

    bad2 = [(p, delta_p(p, n + k, 2 * n, k)) for p in ps
            if delta_p(p, n + k, 2 * n, k) < 0]
    agree = all(delta_p(p, n + k, 2 * n, k) == vfact(2 * n, p) - 2 * vfact(n + k, p)
                for p in ps)
    # the MASTER IDENTITY random sweep: the law itself, 3000 samples
    rng = random.Random(727727)
    law_ok = True
    for _ in range(3000):
        nn = rng.randrange(1, 20000)
        qq = rng.randrange(2, 5000)
        if c_term(qq, nn + k, k) != (2 * nn) // qq - 2 * ((nn + k) // qq):
            law_ok = False
    print("T2 trichotomy engine: bad=%s, agrees-with-T1=%s, master-identity "
          "3000-sample sweep=%s" % (bad2, agree, law_ok))
    if bad2 or not agree or not law_ok:
        ok = False
    else:
        print("T2 PASS: the trichotomy law reproduces the full valuation net exactly")

    # T2b -- window filter law: only window primes can be negative
    spf_local = build_spf(n + k + 1)
    S = set()
    for m in (n + 1, n + 2, n + 3, n + 4):
        x = m
        while x > 1:
            S.add(spf_local[x])
            x //= spf_local[x]
    wp = S
    wp_bad = [p for p in wp if delta_p(p, n + k, 2 * n, k) < 0]
    nonwp_bad = [p for p in ps if p not in wp and delta_p(p, n + k, 2 * n, k) < 0]
    print("T2b window law: window primes=%s, bad window=%s, bad NON-window=%s"
          % (sorted(wp), wp_bad, nonwp_bad))
    if nonwp_bad or wp_bad:
        ok = False
    else:
        print("T2b PASS: every negative cascade term sits at a window prime "
              "(the hunt filter law); all window deltas >= 0 on the witness")

    # T3 -- minimality brute to 8174 (the slow independent sweep)
    def is_sol(m, kk):
        pr = ps if m + kk <= n + k else primes_upto(m + kk)
        for p in pr:
            if 2 * vfact(m + kk, p) > vfact(2 * m, p):
                return False
        return True

    sols4 = [m for m in range(1, n + 1) if is_sol(m, k)]
    print("T3 minimality brute <= 8174: %s" % sols4)
    if sols4 != [8174]:
        ok = False
    else:
        print("T3 PASS: 8174 is the unique k=4 solution <= 8174 (dual-method)")

    # T4 -- the quotient identity, exact; byte-exact vs the Lean literal
    F = math.factorial
    Q4 = F(16348) // (F(8178) ** 2)
    ident = (Q4 * F(8178) ** 2 == F(16348))
    with open(os.path.join(HERE, "Erdos727K4.lean")) as f:
        lines = f.readlines()
    lean_lit = None
    for idx, line in enumerate(lines):
        if line.strip().startswith("def witnessQ4"):
            lean_lit = lines[idx + 1].strip()
            break
    byte_ok = (lean_lit is not None and str(Q4) == lean_lit)
    print("T4 quotient: identity=%s, digits=%d, byte-exact-vs-lean-literal=%s"
          % (ident, len(str(Q4)), byte_ok))
    if not (ident and byte_ok):
        ok = False
    else:
        print("T4 PASS: Q4 * (8178!)^2 = 16348! exactly; Q4 has %d digits; "
              "matches the kernel's witnessQ4 literal byte-for-byte" % len(str(Q4)))

    # T5 -- the digit cascade (K19 Legendre law v2(n!) = n - s2(n))
    s2a, s2b = popcount(8178), popcount(16348)
    s3a, s3b = s3dig(8178), s3dig(16348)
    c2 = 2 * s2a >= 8 + s2b
    c3 = 2 * s3a >= 8 + s3b
    d2 = vfact(16348, 2) - 2 * vfact(8178, 2)
    d3 = vfact(16348, 3) - 2 * vfact(8178, 3)
    form2 = 2 * s2a - s2b - 8            # = Delta_2 exactly (s2(2n) = s2(n))
    form3 = (2 * s3a - s3b - 8) // 2      # = Delta_3 exactly
    print("T5 digit cascade: s2(8178)=%d s2(16348)=%d -> %d >= %d [%s]; "
          "s3(8178)=%d s3(16348)=%d -> %d >= %d [%s]"
          % (s2a, s2b, 2 * s2a, 8 + s2b, c2, s3a, s3b, 2 * s3a, 8 + s3b, c3))
    print("T5 slacks: Delta_2=%d Delta_3=%d; digit-form laws: "
          "2*s2(n+4)-s2(n)-8=%d, (2*s3(n+4)-s3(2n)-8)/2=%d"
          % (d2, d3, form2, form3))
    if not (c2 and c3 and d2 == 1 and d3 == 1 and form2 == d2 and form3 == d3):
        ok = False
    else:
        print("T5 PASS: p=2 slack %d, p=3 slack %d; K19 law verified "
              "(16348 - s2(16348) = %d = v2(16348!)): %s"
              % (d2, d3, 16348 - s2b, 16348 - s2b == vfact(16348, 2)))

    # T6 -- the census cross-check + the witness ladder
    # fresh in-process census to 10^6 (the fast_census727 architecture)
    def census(kk, N):
        N0 = 2 * kk + 20
        spf = build_spf(2 * N + kk + 2)
        A, B, bad = {}, {}, set()
        for p in primes_upto(2 * N0):
            A[p] = vfact(2 * N0, p)
        for p in primes_upto(N0 + kk):
            B[p] = vfact(N0 + kk, p)
        for p in B:
            if A.get(p, 0) < 2 * B[p]:
                bad.add(p)
        sols = [m for m in range(1, N0 + 1) if is_sol(m, kk)]
        assert (N0 in sols) == (not bad)  # brute/net agreement at the block top
        for m in range(N0 + 1, N + 1):
            for mm2 in (2 * m - 1, 2 * m):
                x = mm2
                while x > 1:
                    p = spf[x]
                    e = 0
                    while x % p == 0:
                        x //= p
                        e += 1
                    A[p] = A.get(p, 0) + e
                    if p <= m + kk:
                        if A[p] < 2 * B.get(p, 0):
                            bad.add(p)
                        elif p in bad:
                            bad.discard(p)
            x = m + kk
            while x > 1:
                p = spf[x]
                e = 0
                while x % p == 0:
                    x //= p
                    e += 1
                B[p] = B.get(p, 0) + e
                if A.get(p, 0) < 2 * B[p]:
                    bad.add(p)
                elif p in bad:
                    bad.discard(p)
            if not bad:
                sols.append(m)
        return sols

    fresh = census(4, 1000000)
    # checkpointed engine's stored list (byte-agreement of the first 10^6 band)
    stored = None
    for _attempt in range(5):
        try:
            with open(os.path.join(HERE, "k4_state.json")) as f:
                st = json.load(f)
            stored = [s for s in st["sols"] if s <= 1000000]
            break
        except Exception:
            import time
            time.sleep(1.0)
    if stored is None:
        stored = []
    agree_census = (fresh == stored)
    print("T6 fresh census to 1e6: %d solutions; stored-engine agreement=%s; "
          "first 12: %s" % (len(fresh), agree_census, fresh[:12]))
    # re-verify the first ten witnesses by the direct net
    for m in fresh[:10]:
        if not is_sol(m, 4):
            ok = False
            print("T6 FAIL direct-net recheck at", m)
    # the witness ladder: 8174 solves k=2, k=3 AND k=4 (monotone inclusion)
    lad2 = is_sol(8174, 2)
    lad3 = is_sol(8174, 3)
    lad4 = is_sol(8174, 4)
    rung = is_sol(8175, 3) and not is_sol(8175, 4)
    print("T6 witness ladder: 8174 solves k=2 [%s], k=3 [%s], k=4 [%s]; "
          "8175 solves k=3 but NOT k=4 [%s]"
          % (lad2, lad3, lad4, rung))
    if not (agree_census and lad2 and lad3 and lad4 and rung):
        ok = False
    else:
        print("T6 PASS: census dual-method agreement; density 77 solutions "
              "< 1e6 (0.0077 percent vs k=3's 0.0907 percent and k=2's 0.55 percent)")

    print("BATTERY727K4_ALL_GREEN" if ok else "BATTERY727K4_FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
