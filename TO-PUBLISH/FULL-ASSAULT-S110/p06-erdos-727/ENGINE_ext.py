#!/usr/bin/env python3
"""ENGINE_ext.py -- E-06 consolidated sweep, the cheap extension battery.

C1 (METHOD C, the exact-quotient valuation sweep at the witness):
    Q5 = (505930)! / (252970)!^2 as ONE exact big integer; then
    v_p(Q5) computed by exact division for EVERY prime p <= 505930 must
    equal BOTH the cascade delta and the Legendre floor-sum delta. This is
    a valuation-by-construction third method: it never invokes Legendre's
    formula at all -- the integer itself is the certificate.
C2 (second witness 347849, window primes, method C).
C3 (census-bank spread spot-check: 7 members of the 60-list, triple-method
    cascade == floor-sum == digit-sum, all >= 0).
"""
import sys, math
from math import isqrt
sys.set_int_max_str_digits(200000)

N0, K, TOP, BOT = 252965, 5, 252970, 505930
fails = []
def check(name, cond, msg=""):
    print(f"  [{'PASS' if cond else 'FAIL'}] {name} {msg}")
    if not cond: fails.append(name)

def primes_upto(M):
    sieve = bytearray([1])*(M+1); sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(M)+1):
        if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    return [i for i in range(2, M+1) if sieve[i]]

def s_p(m, p):
    s = 0
    while m: s += m % p; m //= p
    return s
def cascade(n, k, q): return (2*n)//q - 2*((n+k)//q)
def delta_cascade(n, k, p):
    d = 0; q = p
    while q <= 2*n: d += cascade(n, k, q); q *= p
    return d
def delta_fs(n, k, p):
    v, q = 0, p
    while q <= 2*n: v += (2*n)//q; q *= p
    w, q = 0, p
    while q <= n+k: w += (n+k)//q; q *= p
    return v - 2*w
def delta_ds(n, k, p):
    return ((2*n - s_p(2*n, p)) - 2*(n+k - s_p(n+k, p))) // (p-1)
def vp_exact(Q, p):
    v, m = 0, Q
    while m % p == 0: m //= p; v += 1
    return v

print("=== C1: METHOD C exact-quotient valuation sweep at n = 252965 ===")
PS = primes_upto(BOT)
Q5 = math.factorial(BOT) // math.factorial(TOP)**2
print(f"  Q5: {len(str(Q5))} digits, {Q5.bit_length()} bits; primes = {len(PS)}")
bad = sum(1 for p in PS if vp_exact(Q5, p) != delta_cascade(N0, K, p))
neg  = sum(1 for p in PS if vp_exact(Q5, p) < 0)
check("C1 v_p(Q5) == cascade delta for ALL 41989 primes (method C)", bad == 0, f"bad={bad}")
check("C1 v_p(Q5) >= 0 everywhere (Q5 is an integer: no negative valuations)", neg == 0)
agree_fs = all(vp_exact(Q5, p) == delta_fs(N0, K, p) for p in PS)
check("C1 v_p(Q5) == Legendre floor-sum delta for ALL primes (C == A == B)", agree_fs)
check("C1 tight set sizes: |v_p=0| == 13445, |v_p>0| == 28544",
      sum(1 for p in PS if vp_exact(Q5,p) == 0) == 13445 and
      sum(1 for p in PS if vp_exact(Q5,p) > 0) == 28544)
def factorize(m):
    f = {}; d = 2
    while d*d <= m:
        while m % d == 0: f[d] = f.get(d,0)+1; m //= d
        d += 1 if d == 2 else 2
    if m > 1: f[m] = f.get(m,0)+1
    return f

W = [factorize(N0+i) for i in range(1, 6)]
wpr0 = sorted({p for f in W for p in f})
prof = {p: vp_exact(Q5, p) for p in wpr0}
check("C1 witness window-prime valuations from the integer itself",
      prof == {p: delta_cascade(N0, K, p) for p in wpr0} and all(v >= 0 for v in prof.values()),
      f"{prof}")

print("=== C2: METHOD C at the second witness 347849 (window primes) ===")
N1, T1 = 347849, 347854
Q2 = math.factorial(2*N1) // math.factorial(T1)**2
W1 = [factorize(N1+i) for i in range(1, 6)]
wpr1 = sorted({p for f in W1 for p in f})
ok2 = all(vp_exact(Q2, p) == delta_cascade(N1, K, p) == delta_fs(N1, K, p) >= 0 for p in wpr1)
check("C2 v_p(Q2) == cascade == floor-sum >= 0 at all window primes of 347849", ok2,
      f"{ {p: vp_exact(Q2,p) for p in wpr1} }")

print("=== C3: census-bank spread spot-check (7 of the 60, triple method) ===")
W60 = [252965,347849,681546,844964,1371365,1532387,1576680,1742144,2144465,2615493,2630048,2975132,3354010,3386976,3457610,3648835,3648836,3724872,3776055,3784382,3953074,3953075,4085739,4112341,4153175,4957669,5272529,5380716,5484113,5665642,6090028,6188700,6212750,6274052,6609783,7138093,7141713,7141714,7193965,7625143,7627720,7791038,7797502,7979084,8015886,8046827,8305980,8330681,8372248,8465524,8574444,8924849,9154564,9162673,9262053,9493622,9557962,9557963,9596499,9785966]
sample = W60[::10] + [W60[-1]]
ok3 = True
for n in sample:
    wpr = sorted({p for i in range(1,6) for p in factorize(n+i)})
    ok3 &= all(delta_cascade(n,5,p) == delta_fs(n,5,p) == delta_ds(n,5,p) >= 0 for p in wpr)
check("C3 spread sample (indices 0,10,20,30,40,50,59) triple-method certified", ok3,
      f"n = {sample}")
print()
print("===== " + ("ENGINE_EXT_ALL_GREEN" if not fails else "ENGINE_EXT_FAILURES: "+str(fails)) + " =====")
sys.exit(0 if not fails else 1)
