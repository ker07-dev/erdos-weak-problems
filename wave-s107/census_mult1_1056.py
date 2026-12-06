#!/usr/bin/env python3
"""S107 W15-b: fresh dual-method mult(1) census for #1056 (all primes < 20000).

mult(1)(p) = #{0 <= j < p : j! = 1 (mod p)}.
Method 1: forward factorial walk (j! -> (j+1)! by multiply).
Method 2: backward product recurrence from Wilson ((p-1)! = -1; step down).
Cross-checked byte-equal per prime. Reports: histogram, primes with
mult(1) >= 4 (the identity-pattern tier), any fifth hit (mult(1) >= 5).
"""
import sympy
from math import prod

LIM = 20000
primes = list(sympy.primerange(5, LIM))
print(f"primes < {LIM}: {len(primes)}")

def mult1_forward(p):
    f = 1
    cnt = 0
    for j in range(p):
        if j > 0:
            f = f * j % p
        if f == 1:
            cnt += 1
    return cnt

def mult1_backward(p):
    # values of j! for j = p-1 down to 0 via division recurrence:
    # (j+1)! = (j+1) * j!  =>  j! = (j+1)! * inverse(j+1)
    vals = [0] * p
    f = sympy.factorial(p - 1) % p  # Wilson: should be p-1
    assert f == p - 1
    for j in range(p - 1, -1, -1):
        vals[j] = f
        f = f * pow(j, -1, p) % p if j > 0 else f
    # careful: after loop, f should be 0! = 1 check:
    assert vals[0] == 1
    return sum(1 for v in vals if v == 1)

bad = 0
hist = {}
m4 = []
m5plus = []
for i, p in enumerate(primes):
    a = mult1_forward(p)
    b = mult1_backward(p)
    if a != b:
        bad += 1
        print("DUAL MISMATCH", p, a, b)
    hist[a] = hist.get(a, 0) + 1
    if a >= 4:
        m4.append((p, a))
    if a >= 5:
        m5plus.append((p, a))

print(f"dual-method mismatches: {bad}")
print("mult(1) histogram:", dict(sorted(hist.items())))
print(f"primes with mult(1) >= 4: {len(m4)}; first 8: {m4[:8]}")
print(f"FIFTH HITS (mult(1) >= 5) below {LIM}: {m5plus if m5plus else 'NONE'}")
maxm = max(hist)
print(f"max mult(1) below {LIM}: {maxm}")
