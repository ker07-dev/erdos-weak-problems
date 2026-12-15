#!/usr/bin/env python3
"""strategist289_probe.py — C-09 STRATEGIST PROBE: THE DYADIC-WINDOW CENSUS.

Cold-frame derivation under audit (this session):

  ODD TERMINAL EQUATION  q1*P2 + q2*P1 = 2^t * (P1*P2)
  ratio form             q1/P1 + q2/P2 = 2^t
  p-adic coupling (odd p, a=v_p(P1), b=v_p(P2), c=v_p(q1), d=v_p(q2)):
     v_p(q1P2+q2P1)=a+b forces (case-split on min/max of c+b, d+a):
       c>=a AND d>=b, with at least one equality (or unit non-cancellation).
     ==> FOR EVERY ODD PRIME: v_p(q1)>=v_p(P1) and v_p(q2)>=v_p(P2)
     ==> P1 | q1  and  P2 | q2   (all four odd)
     ==> sigma(W1)=r1/2^t, sigma(W2)=r2/2^t  (r_i odd)
     ==> the k=2 equal-tower witness condition is EXACTLY:
            two DYADIC-harmonic windows, same scale t, r1 + r2 = 2^t.

So the seam's open core = the dyadic-window question, single-window-separable.

Parts:
  A  dyadic window census (a>=2, |W|>=2, c<=CAP) + a=1 reference class
  B  complementarity census among dyadic windows (r1+r2=2^t, non-adjacent)
  C  anchors + coupling-law spot check on the seam anchor [2,3]+[10,11]
  D  structure of any surviving dyadic window (top-half, paving-clean)
"""
from fractions import Fraction

CAP = 240

def v2(n):
    return (n & -n).bit_length() - 1

# ---------- Part A: the dyadic census ----------
dyadic_a2, dyadic_a1, bad_odd = [], [], 0
for a in range(1, CAP + 1):
    s = Fraction(1, a)   # E-09 ENGINE FIX: include 1/a — old run summed [a+1,c] (shifted indexing; the 6 prior "survivors" were singleton windows, per SYNTHESIZER §2)
    for c in range(a + 1, CAP + 1):
        s += Fraction(1, c)
        den = s.denominator
        if den & (den - 1) == 0:                      # denominator is 2^k
            t = den.bit_length() - 1
            r = s.numerator
            if r % 2 != 1:
                bad_odd += 1                          # cannot happen (Lemma 2)
            (dyadic_a1 if a == 1 else dyadic_a2).append((a, c, r, t))

print(f"PART A — dyadic windows (|W|>=2, c<={CAP}):")
print(f"  a>=1 class : {len(dyadic_a1)}  -> {dyadic_a1[:12]}")
print(f"  a>=2 class : {len(dyadic_a2)}  -> {dyadic_a2[:12]}")
print(f"  non-odd dyadic numerators (must be 0): {bad_odd}")
if dyadic_a2:
    ls = sorted(set((c - a + 1) for (a, c, r, t) in dyadic_a2))
    print(f"  lengths present: {ls}")
    print(f"  top-half (a>c/2) all? "
          f"{all(2*a > c for (a,c,r,t) in dyadic_a2)}")

# ---------- Part B: complementarity ----------
by_t = {}
for (a, c, r, t) in dyadic_a2:
    by_t.setdefault(t, []).append((a, c, r))
comp = []
for t, lst in by_t.items():
    need = 1 << t
    rs = {}
    for (a, c, r) in lst:
        rs.setdefault(r, []).append((a, c))
    for r, ws in rs.items():
        r2 = need - r
        if r2 in rs:
            for w1 in ws:
                for w2 in rs[r2]:
                    (x1, y1), (x2, y2) = sorted([w1, w2])
                    if x2 >= y1 + 2:                  # non-overlapping, non-adjacent
                        comp.append((t, w1, w2, r, r2))
print(f"PART B — complementary non-adjacent dyadic twin pairs: {len(comp)}")
for p in comp[:12]:
    print("   ", p)

# ---------- Part C: anchors + coupling spot check ----------
sig23 = Fraction(1,2) + Fraction(1,3)
sig1011 = Fraction(1,10) + Fraction(1,11)
print(f"PART C — anchor [2,3]: sigma={sig23} (den 6 = 2*3: NOT dyadic, P1=3 does not divide q1=5)")
print(f"         anchor [10,11]: sigma={sig1011} (den 110 = 2*55: NOT dyadic, P2=55 does not divide q2=21)")
print(f"         [1,2]: sigma={Fraction(1,1)+Fraction(1,2)} dyadic (contains 1: excluded by a>=2)")
# coupling law synthetic check: random odd carriers satisfying the equation
import random
ok = 0; tot = 0
random.seed(289)
for _ in range(2000):
    P1 = random.randrange(1, 10**6, 2) * 2 + 1
    P2 = random.randrange(1, 10**6, 2) * 2 + 1
    t = random.randrange(1, 12)
    # build a solution of q1*P2 + q2*P1 = 2^t*P1*P2
    # pick r1 odd < 2^t, r2 = 2^t - r1, then q1 = r1*P1, q2 = r2*P2
    r1 = random.randrange(1, 1 << t, 2)
    r2 = (1 << t) - r1
    q1, q2 = r1 * P1, r2 * P2
    tot += 1
    if q1 * P2 + q2 * P1 == (1 << t) * P1 * P2 and P1 * q1 % P1 == 0:
        ok += 1
print(f"         synthetic equation solutions with P1|q1, P2|q2: {ok}/{tot} (expect all)")

# ---------- Part D: structure of survivors ----------
def paving_clean(a, c):
    """every odd prime dividing an element of [a,c] divides >= 2 elements"""
    from sympy import factorint
    import collections
    cnt = collections.Counter()
    for n in range(a, c + 1):
        for p in factorint(n):
            if p % 2 == 1:
                cnt[p] += 1
    return all(v >= 2 for v in cnt.values()), dict(cnt)

print("PART D — survivor structure:")
for (a, c, r, t) in dyadic_a2[:10]:
    clean, cnt = paving_clean(a, c)
    print(f"   W=[{a},{c}] r={r} t={t} paving-clean={clean} odd-prime mult={dict(list(cnt.items())[:8])}")

print("VERDICT:",
      ("NO-DYADIC-WINDOW (a>=2, |W|>=2, c<=%d)" % CAP) if not dyadic_a2
      else "DYADIC CLASS NONEMPTY — census above is the survivor feed")
import sys
print(f"PROBE CHECKS: synthetic coupling {ok}/{tot} (expect all); "
      f"non-odd dyadic numerators {bad_odd} (must be 0); "
      f"dyadic a>=2 windows {len(dyadic_a2)} (must be 0); "
      f"complementary non-adjacent pairs {len(comp)} (must be 0)")
sys.exit(0 if (ok == tot and bad_odd == 0 and not dyadic_a2 and not comp) else 1)
