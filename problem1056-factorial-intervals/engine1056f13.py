#!/usr/bin/env python3
"""
#1056 k=13 FRONTIER HUNT ENGINE (T5 / ROUND-012) — the Python tier of the
M >= 14 hunt: scans primes for the alert tier min{q prime : M(q) >= 14}
(a 13-interval system on q iff M(q) >= 14, by the structure law T1).

Extends engine1056_k12.py's architecture with the CONVENTION FIX the census
audit mandated (COMPLETE_PROOF.md, adversarial audit): the chain range is
the structure-law cut-point range j = 1..p-1 (1! = 1 counted — the old
engine's j = 2..p-1 undercounted value-1 chains by the j=1 Wilson anchor),
matching census1056f13.c / census1056k12.c byte-for-byte on M and argmax
(argmax = smallest argmax value, same tie-break as the C engine).

Per prime p: build f_j = j! mod p (j = 1..p-1), tabulate value frequencies,
report M(p) and the argmax; ALERT on any M >= 14 (a k=13 witness candidate).
Dual-method partner of the C engine census1056f13.c (the heavy weapon); the
battery battery1056f13.py is the full dual verification layer.
"""
import sys


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    q = 3
    while q * q <= n:
        if n % q == 0:
            return False
        q += 2
    return True


def scan(p):
    """(M, argmax) of the j! mod p chain over the structure-law range
    j = 1..p-1; argmax = the smallest value attaining M (C tie-break)."""
    freq = {}
    f = 1
    freq[1] = 1                      # j = 1 (1! = 1) — the anchor fix
    for j in range(2, p):
        f = (f * j) % p
        freq[f] = freq.get(f, 0) + 1
    M = 0
    arg = 1
    for v in range(1, p):             # ascending: first max wins (C tie-break)
        c = freq.get(v, 0)
        if c > M:
            M = c
            arg = v
    return M, arg


if __name__ == "__main__":
    lo = int(sys.argv[1]) if len(sys.argv) > 1 else 1000001
    hi = int(sys.argv[2]) if len(sys.argv) > 2 else 2000000
    mode = sys.argv[3] if len(sys.argv) > 3 else "alert"
    best_overall = 0
    for p in range(lo, hi + 1):
        if p % 6 not in (1, 5):
            continue
        if not is_prime(p):
            continue
        M, v = scan(p)
        if M >= 14:
            print(f"#1056 k=13 ALERT: p={p} maxfreq={M} value={v}", flush=True)
        if mode == "full":             # the census-convention dump (dual check)
            print(f"{p} {M} {v}", flush=True)
        if M > best_overall:
            best_overall = M
    print(f"#1056 k=13 hunt [{lo},{hi}]: best frequency = {best_overall}")
