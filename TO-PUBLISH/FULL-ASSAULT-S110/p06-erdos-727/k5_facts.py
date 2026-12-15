#!/usr/bin/env python3
"""k5_facts.py -- the fact sheet for the Erdos727K5 kernel generator.

Computes every numeric fact the Lean kernel cites: the quotient Q5, the
binary block decompositions of 252970 and 505930 (the depth-free product
trees), the window prime cascades, digit sums, ternary digit lists, the
tightness profile, the transport lab numbers.
"""
import math, sys
from math import isqrt
sys.set_int_max_str_digits(200000)

N = 252965          # the smallest k=5 witness
K = 5
N2 = 505930         # 2n
TOP = 252970        # n+5

def s_p(m, p):
    s = 0
    while m: s += m % p; m //= p
    return s

def primes_upto(M):
    sieve = bytearray([1])*(M+1); sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(M)+1):
        if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    return [i for i in range(2, M+1) if sieve[i]]

def factorize(m):
    f = {}; d = 2
    while d*d <= m:
        while m % d == 0: f[d] = f.get(d,0)+1; m //= d
        d += 1 if d == 2 else 2
    if m > 1: f[m] = f.get(m,0)+1
    return f

print("=== window factorizations ===")
Wf = [factorize(N+i) for i in range(1, 6)]
for i, f in enumerate(Wf, 1):
    print(f"  n+{i} = {N+i} = " + " * ".join(f"{p}^{e}" if e > 1 else f"{p}" for p, e in sorted(f.items())))

# Q5 = (505930)! / (252970!)^2
print("=== quotient Q5 ===")
Q5, R = divmod(math.factorial(N2), math.factorial(TOP)**2)
print(f"  R == 0: {R == 0}; digits = {len(str(Q5))}; bits = {Q5.bit_length()}")
open("/tmp/witnessQ5.txt", "w").write(str(Q5))

print("=== binary block decomposition (depth-free product trees) ===")
def blocks(M, fuel=20):
    """descending powers-of-2 block chain of M: M = sum w_i, running b."""
    out = []
    b = 0
    for j in range(M.bit_length()-1, -1, -1):
        w = 1 << j
        if b + w <= M:
            out.append((w, b)); b += w
    assert b == M, (b, M)
    return out
B_top = blocks(TOP)
B_bot = blocks(N2)
print(f"  252970 blocks: {B_top}  (sum widths = {sum(w for w,_ in B_top)})")
print(f"  505930 blocks: {B_bot}  (sum widths = {sum(w for w,_ in B_bot)})")

print("=== cascades at all 17 window primes ===")
wprimes = sorted({p for f in Wf for p in f})
def delta_full(n, k, p):
    d = 0; q = p
    while q <= 2*n:
        d += (2*n)//q - 2*((n+k)//q); q *= p
    return d
for p in wprimes:
    print(f"  Delta_{p} = {delta_full(N, K, p)}  (v in window: {max(f.get(p,0) for f in Wf)})")

print("=== the 5-cascade terms ===")
q = 5; j = 1
while q <= N2:
    r = TOP % q
    print(f"  q={q}: r={r}, c = {(2*r-10)//q}, floors: {N2//q} vs 2*{TOP//q}")
    q *= 5
print("=== the 617-cascade ===")
for q in (617, 617*617):
    r = TOP % q
    print(f"  q={q}: r={r}, c = {(2*r-10)//q}; 2n/q = {N2//q}, (n+5)/q = {TOP//q}, 2*that = {2*(TOP//q)}")
print("=== the 317-cascade ===")
for q in (317, 317*317):
    r = TOP % q
    print(f"  q={q}: r={r}, c = {(2*r-10)//q}; 2n/q = {N2//q}, (n+5)/q = {TOP//q}, 2*that = {2*(TOP//q)}")

print("=== digit sums ===")
print(f"  s2(252970) = {s_p(TOP,2)}, s2(505930) = {s_p(N2,2)}")
print(f"  s3(252970) = {s_p(TOP,3)}, s3(505930) = {s_p(N2,3)}")
print(f"  s5(252970) = {s_p(TOP,5)}, s5(505930) = {s_p(N2,5)}")
print(f"  Delta2 = {2*s_p(TOP,2) - s_p(N2,2) - 10}, Delta3 = {(2*s_p(TOP,3) - s_p(N2,3) - 10)//2}, Delta5 = {(2*s_p(TOP,5) - s_p(N2,5) - 10)//4}")

print("=== ternary digit lists ===")
def digits(m, base=3):
    ds = []
    while m: ds.append(m % base); m //= base
    return ds
print(f"  252970 ternary: {digits(TOP)}")
print(f"  505930 ternary: {digits(N2)}")
print(f"  252965 % 3 = {N % 3}")
print(f"  v2r facts: 252969 = 3 * {252969//3} (odd both)")

print("=== full-net tightness (all primes <= 505930) ===")
ps = primes_upto(N2)
neg = [p for p in ps if delta_full(N, K, p) < 0]
tight = sum(1 for p in ps if delta_full(N, K, p) == 0 and p <= TOP)
print(f"  primes = {len(ps)}, neg = {len(neg)}, tight <= n+5 = {tight} ({tight/len(ps):.1%})")
tightall = sum(1 for p in ps if delta_full(N, K, p) == 0)
print(f"  tight overall = {tightall}")

print("=== window-free spot primes (non-window residues >= 5) ===")
for q in (23, 17, 31):
    print(f"  q={q}: (n+5) mod q = {TOP % q}")
