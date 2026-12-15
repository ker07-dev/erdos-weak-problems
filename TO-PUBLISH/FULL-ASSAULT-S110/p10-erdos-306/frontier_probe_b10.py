#!/usr/bin/env python3
"""frontier_probe_b10.py — deeper bounded W-witness probe for the 35-prime honest frontier.
Bound: p1 <= 60, p2,p3 <= 2000, p4 <= 1e9, exact Fraction verification per witness.
Purpose: independently test the S110 claim '18 of 35 frontier primes killed'."""
from fractions import Fraction
from math import isqrt

def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    return [i for i in range(n + 1) if sieve[i]]

SM = primes_upto(32000)
SMSET = set(SM)

def is_prime(n):
    if n < 2:
        return False
    if n in SMSET:
        return True
    r = isqrt(n)
    for p in SM:
        if p > r:
            break
        if n % p == 0:
            return False
    return True

FRONT35 = [337, 397, 457, 577, 613, 661, 761, 773, 787, 797, 907, 941, 977, 997, 1013, 1021, 1153,
    1181, 1193, 1213, 1237, 1321, 1327, 1361, 1447, 1453, 1459, 1663, 1669, 1741, 1753, 1777, 1933,
    1993, 1999]

P1 = [p for p in SM if p <= 60]
P23 = [p for p in SM if p <= 2000]
P4_CAP = 10**9

def verify(p1, p2, p3, p4, t):
    dens = (p3 * p4, p1 * p3, p1 * p4, p2 * p3, p2 * p4)
    if len(set(dens)) != 5:
        return False
    s = Fraction(0)
    for d in dens:
        s += Fraction(1, d)
    if s != Fraction(1, t):
        return False
    return t * (p1 * p2 + (p1 + p2) * (p3 + p4)) == p1 * p2 * p3 * p4

kills = 0
for t in FRONT35:
    found = None
    for p1 in P1:
        for p2 in P23:
            if p2 == p1:
                continue
            s12 = p1 + p2
            p1p2 = p1 * p2
            base = t * p1p2
            for p3 in P23:
                if p3 == p1 or p3 == p2:
                    continue
                D = p1p2 * p3 - t * s12
                if D <= 0:
                    continue
                num = base + t * s12 * p3
                if num % D:
                    continue
                p4 = num // D
                if p4 < 2 or p4 > P4_CAP:
                    continue
                if not is_prime(p4) or p4 in (p1, p2, p3):
                    continue
                if verify(p1, p2, p3, p4, t):
                    found = (p1, p2, p3, p4)
                    break
            if found:
                break
        if found:
            break
    if found:
        kills += 1
        print(f"FRONTIER KILL 1/{t}: (p1,p2,p3,p4)={found} max den {found[1]*found[3]}")
    else:
        print(f"FRONTIER no-kill 1/{t} (probe bound p1<=60, p2,p3<=2000, p4<=1e9)")
print(f"\nfrontier probe: {kills}/35 killed (bound p1<=60, p2,p3<=2000, p4<=1e9)")
