#!/usr/bin/env python3
"""Erdos #727 -- THE k=4 CHECKPOINTED CENSUS ENGINE (T1, Round 012, LAX lane-07).

Architecture (the trichotomy-driven valuation net, k-general, k=4 mounted):

  A[p] = v_p((2n)!),  B[p] = v_p((n+4)!)  -- maintained INCREMENTALLY:
  step n adds v_p(2n-1)+v_p(2n) to A and v_p(n+4) to B (spf factorization).
  bad = {p <= n+4 : A[p] < 2*B[p]};  sol(n) iff bad empty iff (n+4)!^2 | (2n)!.
  Only window primes can ever sit in bad (the WINDOW-FREE law, c_q = floor
  ((2r-2k)/q) at r = (n+k) mod q: non-window residue >= k+1 => c_q >= 0),
  so the engine is O(log n) per candidate in the factor work.

CHECKPOINTING (mission requirement): state in k4_state.json; each run resumes
at n_done, REBUILDS A/B/bad from scratch by DIRECT Legendre sums (the
independent method -- every resume is a fresh dual-method derivation), sweeps
toward TARGET under a wall-clock budget, then runs the BOUNDARY
CROSS-VALIDATION: incremental A[p]/B[p] vs direct vfact for EVERY prime
p <= n+k at the chunk boundary, plus per-solution brute verification.

Usage:  python3 k4_engine.py TARGET [BUDGET_SECONDS=420]
"""
import json
import os
import sys
import time
from math import isqrt

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "k4_state.json")
LOG = os.path.join(HERE, "k4_census_log.txt")

K = 4
N0 = 2 * K + 20  # initial brute block (same as fast_census727.py)


def log(msg):
    line = "[k4-engine %s] %s" % (time.strftime("%H:%M:%S"), msg)
    print(line)
    with open(LOG, "a") as f:
        f.write(line + "\n")


def build_spf(N):
    """Smallest-prime-factor table up to N (inclusive)."""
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
    """v_p(m!) -- direct Legendre sum (the independent method)."""
    v, q = 0, p
    while q <= m:
        v += m // q
        q *= p
    return v


def solve_brute(n, k, primes):
    """The direct per-prime verdict: (n+k)!^2 | (2n)! by full Legendre net."""
    for p in primes:
        if p > n + k:
            break
        if 2 * vfact(n + k, p) > vfact(2 * n, p):
            return False
    return True


def main():
    target = int(sys.argv[1])
    budget = float(sys.argv[2]) if len(sys.argv) > 2 else 420.0
    t_start = time.time()

    # ---- state ----
    # n_start = N0 for a fresh start (the n <= N0 block is brute-certified);
    # a resumed run restarts from the checkpointed n_done.
    if os.path.exists(STATE):
        with open(STATE) as f:
            st = json.load(f)
        assert st["k"] == K
        n_start, sols = st["n_done"], st["sols"]
        log("resumed from checkpoint: n_done=%d, sols so far=%d" % (n_start, len(sols)))
    else:
        n_start, sols = N0, []
        log("fresh start (no checkpoint)")
    if target <= n_start:
        log("target %d already swept (n_done=%d) -- nothing to do" % (target, n_start))
        return

    # ---- sieve + primes ----
    t0 = time.time()
    spf = build_spf(2 * target + K + 2)
    log("spf sieve to %d built in %.1fs" % (2 * target + K + 2, time.time() - t0))

    # ---- state build at n_start: A/B/bad BY DIRECT LEGENDRE SUMS ----
    # (dual-method: the incremental state is derived from scratch every run;
    #  for a fresh start this is exactly the fast_census727 init at N0.)
    # brute-certify the initial block n <= N0 (fresh start only).
    if n_start == N0:
        sols = [n for n in range(1, N0 + 1) if solve_brute(n, K, primes_upto(N0 + K))]
        for n in sols:
            log("SOLUTION (brute block n<=%d): n=%d" % (N0, n))
    t0 = time.time()
    A, B, bad = {}, {}, set()
    for p in primes_upto(2 * n_start):
        A[p] = vfact(2 * n_start, p)
    for p in primes_upto(n_start + K):
        B[p] = vfact(n_start + K, p)
    for p in B:
        if A.get(p, 0) < 2 * B[p]:
            bad.add(p)
    log("state built by direct Legendre at n=%d in %.1fs (%d primes in A, bad=%d)"
        % (n_start, time.time() - t0, len(A), len(bad)))

    # ---- the incremental sweep ----
    t0 = time.time()
    chunk_sols = []
    n = n_start
    stop = "target"
    while n < target:
        if time.time() - t_start > budget:
            stop = "budget"
            break
        n += 1
        for m in (2 * n - 1, 2 * n):
            mm = m
            while mm > 1:
                p = spf[mm]
                e = 0
                while mm % p == 0:
                    mm //= p
                    e += 1
                A[p] = A.get(p, 0) + e
                if p <= n + K:
                    if A[p] < 2 * B.get(p, 0):
                        bad.add(p)
                    elif p in bad:
                        bad.discard(p)
        mm = n + K
        while mm > 1:
            p = spf[mm]
            e = 0
            while mm % p == 0:
                mm //= p
                e += 1
            B[p] = B.get(p, 0) + e
            if A.get(p, 0) < 2 * B[p]:
                bad.add(p)
            elif p in bad:
                bad.discard(p)
        if not bad:
            # candidate witness -- IMMEDIATE brute verification (dual method)
            if solve_brute(n, K, primes_upto(n + K)):
                sols.append(n)
                chunk_sols.append(n)
                log("SOLUTION n=%d VERIFIED by direct Legendre net" % n)
            else:
                log("FATAL: incremental claimed n=%d but brute net disagrees -- ABORT" % n)
                sys.exit(2)
        if n % 100000 == 0:
            log("sweep progress n=%d (%.0fs elapsed, %.1f n/s), sols=%d"
                % (n, time.time() - t0, n / max(time.time() - t_start, 1e-9), len(sols)))

    # ---- boundary cross-validation (the certificate core) ----
    # incremental A/B vs DIRECT vfact for EVERY prime p <= n+K at the boundary.
    t0 = time.time()
    pl = primes_upto(n + K)
    mism = 0
    for p in pl:
        if A.get(p, 0) != vfact(2 * n, p) or B.get(p, 0) != vfact(n + K, p):
            mism += 1
    bad_direct = {p for p in pl if vfact(2 * n, p) < 2 * vfact(n + K, p)}
    agree = (mism == 0) and (bad_direct == {p for p in bad if p <= n + K})
    log("boundary cross-validation at n=%d: A/B mismatches=%d, bad-set agreement=%s (%.1fs)"
        % (n, mism, agree, time.time() - t0))
    if not agree:
        log("FATAL: incremental state diverged from direct net -- ABORT (state NOT saved)")
        sys.exit(2)

    # ---- per-chunk solution re-verification (already brute-verified live) ----
    # ---- save state ----
    st = {
        "k": K,
        "n_done": n,
        "sols": sols,
        "band": "n <= %d" % n,
        "stop_reason": stop,
        "total_solutions": len(sols),
        "validation": "boundary direct-net cross-validation at n=%d: CLEAN" % n,
        "history": (json.load(open(STATE))["history"] if os.path.exists(STATE) else [])
                   + [{"chunk_end": n, "stop": stop, "sols_total": len(sols)}],
    }
    with open(STATE, "w") as f:
        json.dump(st, f)
    log("checkpoint saved: n_done=%d, total sols=%d, stop=%s" % (n, len(sols), stop))
    log("first 25 solutions: %s" % (sols[:25],))
    if len(sols) > 25:
        log("last 6 solutions: %s" % (sols[-6:],))

    # density ledger
    if n >= 100000:
        log("density ledger: %d solutions <= 1e5; %d <= min(n,1e6 if swept)"
            % (sum(1 for s in sols if s <= 100000), min(n, 10**6)))


if __name__ == "__main__":
    main()
