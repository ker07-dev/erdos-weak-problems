#!/usr/bin/env python3
"""engine686ext.py — S110 / E-07 ENGINE SWEEP extension for p07 (Erdos 686).

One cheap consolidated extension beyond the standing batteries:
  E1  k=5 square census band extended t<=900, n<=900 (was t,n<=600) —
      root-matched exhaustive t-enumeration, dual reconstruction.
  E2  ONE MORE COMPOSITION INSTANCE: the composed k=6 witness at (2521,1),
      N6 = 1060501 * 318655 * 151981 (triple k=2 run 2521/2523/2525),
      verified three ways: split replay || direct quotient || sizes.
  E3  product-form construction N(k,1) non-square extended band k=49..60
      (extends battery T1b's k=2..48 by 12 values).

Final marker: ENGINE686EXT_ALL_GREEN. Output: engine686ext_output.txt.
"""
import sys
import time

sys.set_int_max_str_digits(100000)
from math import gcd, isqrt

T0 = time.time()
ok = True


def check(name, cond):
    global ok
    print(("PASS" if cond else "FAIL"), name)
    ok &= cond


def P(k, x):
    r = 1
    for i in range(1, k + 1):
        r *= (x + i)
    return r


def is_square(v):
    s = isqrt(v)
    return s * s == v


def kth_root(v, kk):
    if v <= 0:
        return 0
    x = int(round(v ** (1.0 / kk)))
    while x > 0 and x ** kk > v:
        x -= 1
    while (x + 1) ** kk <= v:
        x += 1
    return x


# ---- E1: k=5 square census, EXTENDED band t<=900, n<=900 ----
print("--- E1: k=5 square census, extended band t<=900, n<=900 (root-matched) ---")
found = []
for n in range(1, 901):
    Pn = P(5, n)
    for t in range(2, 901):
        V = t * t * Pn
        M = kth_root(V, 5)
        for mm in (M - 1, M, M + 1):
            if mm >= n + 5 and P(5, mm) == V:
                found.append((t, mm, n))
check(f"E1 k=5 square census extended band (t<=900, n<=900): {len(found)} witnesses", len(found) == 0)

# ---- E2: composed k=6 witness (NEW composition instance) ----
print("--- E2: composed k=6 witness (2521,1), N6 = triple k=2 run product ---")
N6 = 1060501 * 318655 * 151981
c1 = P(6, 2521) == N6 * P(6, 1)                       # direct quotient
c2 = P(6, 2521) == P(2, 2521) * P(2, 2523) * P(2, 2525)  # triple split replay
c3 = P(6, 1) == P(2, 1) * P(2, 3) * P(2, 5)           # base split replay
c4 = P(2, 2521) == 1060501 * P(2, 1) and P(2, 2523) == 318655 * P(2, 3) \
     and P(2, 2525) == 151981 * P(2, 5)                # the three k=2 runs
c5 = 2521 >= 1 + 6 and N6 >= 2 ** 6                    # sizes
print(f"  composed k=6 witness (m,n)=(2521,1) N6={N6} N6>=2^6:{N6 >= 2**6}")
check("E2 composed k=6 witness (2521,1) N6=1060501*318655*151981 (direct || split || runs || sizes)",
      c1 and c2 and c3 and c4 and c5)
# bonus: the composed k=6 split identity on fresh nodes
b = [x for x in (0, 1, 3, 7, 17, 61, 241, 2521, 2523) if P(6, x) != P(2, x) * P(2, x + 2) * P(2, x + 4)]
check("E2b triple-split identity P_6(x)=P_2(x)P_2(x+2)P_2(x+4) on 9 fresh nodes", not b)

# ---- E3: product-form N(k,1) non-square, extended band k=49..60 ----
print("--- E3: product-form construction N(k,1) non-square, k=49..60 ---")
sqs = [k for k in range(49, 61) if is_square(P(k, 1 + P(k, 1)) // P(k, 1))]
check(f"E3 product-form N(k,1) non-square k=49..60 (squares found: {sqs})", not sqs)

print()
elapsed = time.time() - T0
print(f"engine686ext.py finished in {elapsed:.1f}s")
print("ENGINE686EXT_" + ("ALL_GREEN" if ok else "FAILURES_PRESENT"))
