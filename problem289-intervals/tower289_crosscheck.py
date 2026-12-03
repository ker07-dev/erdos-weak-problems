#!/usr/bin/env python3
"""tower289_crosscheck.py — T7 INDEPENDENT CROSS-CHECK (the second head of
the dual-method verification for the 2-adic tower cell).

Independent implementations throughout (no shared code with battery289tower.py):
  * vtwo via bit tricks (n & -n), not division loops;
  * dSeq/mSeq via iterated tuples;
  * window sums via Fraction harmonic prefix, reduced, and the raw
    product/numerator pair computed independently;
  * the family tie laws via exact Fraction totals of random legal families.

CHECKS:
  [X1] D-TOWER  v2(d_n) == v2(n+1), n <= 200           (bit-trick method)
  [X2] M-TOWER  v2(m_n) == v2(n+1)+v2(n+2), n <= 200   (bit-trick method)
  [X3] DOUBLING LAW both forms, k <= 60 (independent recompute)
  [X4] WINDOW TOWER LAW: 3000 random windows (a <= 5000, len 2..40):
       (i) reduced sigma: numerator ODD, v2(den) == M (champion);
       (ii) raw pair:     v2(inum) + M == v2(iprod);
       (iii) the two methods AGREE on every sampled window.
  [X5] FAMILY TIE LAWS (the writeup §4): 4000 random legal families
       (k = 2..6 non-adjacent windows, length >= 2):
       (L1) v2(total) >= -M*  (M* = max block champion valuation);
       (L2) if the M*-block is UNIQUE then v2(total) == -M*  (equality);
       (L3) ties at M* may only RAISE the valuation (never lower);
       (L4) THE FILTER: any exact total 1/d forces vtwo(d) <= M*.
  [X6] TOWER RUNG band: d_{2^a-1} for a = 1..7 (v2 = a), m-side rungs.
  [X7] CASCADE BLOCK CHAMPIONS: the block [m_n, m_n+1] has unique champion
       m_n with v2 = v2(n+1)+v2(n+2) for n <= 60; the family champion
       index profile of the k-block cascade (max over i of v2(i+1)+v2(i+2)).
"""
import random
from fractions import Fraction

random.seed(289289)
FAIL = []

def v2(n):
    if n == 0:
        return 0
    return (n & -n).bit_length() - 1

# ---- independent sequence construction (tuple iteration) ----
D, M = [1, 6], [2]
for _ in range(220):
    D.append(6 * D[-1] - D[-2])
for n in range(200):
    M.append(2 * D[n + 1] + M[n])

ok1 = all(v2(D[n]) == v2(n + 1) for n in range(201))
ok2 = all(v2(M[n]) == v2(n + 1) + v2(n + 2) for n in range(201))
ok3 = all(D[2 * k + 3] + 2 * D[k] * D[k + 1] == 6 * D[k + 1] ** 2
           and D[2 * k + 4] + D[k] * D[k + 2] + D[k + 1] ** 2
               == 6 * D[k + 1] * D[k + 2]
           and D[2 * k + 3] == 2 * D[k + 1] * (3 * D[k + 1] - D[k])
           for k in range(61))
for name, cond in [("X1 d-tower", ok1), ("X2 m-tower", ok2),
                   ("X3 doubling", ok3)]:
    if not cond:
        FAIL.append(name)
print(f"[X1] D-TOWER n<=200: {ok1}")
print(f"[X2] M-TOWER n<=200: {ok2}")
print(f"[X3] DOUBLING k<=60 (both forms): {ok3}")

# ---- [X4] the window tower law, two independent methods ----
HP = [Fraction(0)]
for k in range(1, 5200):
    HP.append(HP[-1] + Fraction(1, k))

def sigma_red(a, b):        # method (i): reduced fraction
    return HP[b] - HP[a - 1]

def raw_pair(a, b):         # method (ii): raw (inum, iprod)
    h, p = 0, 1
    for i in range(a, b + 1):
        h = h * i + p
        p = p * i
    return h, p

okW = okR = okA = True
for _ in range(3000):
    a = random.randint(1, 5000)
    L = random.randint(2, min(40, 5200 - a))
    b = a + L - 1
    s = sigma_red(a, b)
    Mx = max(v2(n) for n in range(a, b + 1))
    okW &= (s.numerator % 2 == 1) and (v2(s.denominator) == Mx)
    okW &= (s.denominator != 1)          # never an integer
    h, p = raw_pair(a, b)
    okR &= (v2(h) + Mx == v2(p))
    okA &= (Fraction(h, p) == s)
for name, cond in [("X4 reduced law", okW), ("X4 raw law", okR),
                   ("X4 agreement", okA)]:
    if not cond:
        FAIL.append(name)
print(f"[X4] WINDOW LAW 3000 random windows (a<=5000, len<=40): "
      f"reduced={okW} raw={okR} agree={okA}")

# ---- [X5] the family tie laws ----
def random_family(k):
    """k non-adjacent windows, each length >= 2, inside [1, 3000]."""
    slots = sorted(random.sample(range(1, 3000), 2 * k))
    fam = []
    for j in range(k):
        a, b = slots[2 * j], slots[2 * j + 1]
        if b - a + 1 < 2:
            b = a + 1
        fam.append((a, b))
    # enforce non-adjacency (gap >= 1)
    for j in range(k - 1):
        need = fam[j][1] + 2
        if fam[j + 1][0] < need:
            fam[j + 1] = (need, max(need + 1, fam[j + 1][1]))
    return fam

okL1 = okL2 = okL3 = okL4 = True
tie_count = 0
for _ in range(4000):
    fam = random_family(random.randint(2, 6))
    total = Fraction(0)
    Ms = []
    for (a, b) in fam:
        total += sigma_red(a, b)
        Ms.append(max(v2(n) for n in range(a, b + 1)))
    Mstar = max(Ms)
    # v2 of the total (rational): numerator/denominator
    vt = v2(total.numerator) - v2(total.denominator)
    okL1 &= (vt >= -Mstar)
    if Ms.count(Mstar) == 1:
        okL2 &= (vt == -Mstar)
        okL3 &= True
    else:
        tie_count += 1
        okL3 &= (vt >= -Mstar)      # ties may only raise, never lower
    if total.numerator == 1 and total.denominator > 1:
        # total == 1/d exactly: the FILTER law vtwo(d) <= M*
        d = total.denominator
        okL4 &= (v2(d) <= Mstar)
        if v2(d) > Mstar:
            print("FILTER VIOLATION", d, Mstar, fam)
for name, cond in [("X5 L1", okL1), ("X5 L2", okL2),
                   ("X5 L3", okL3), ("X5 L4", okL4)]:
    if not cond:
        FAIL.append(name)
print(f"[X5] FAMILY TIE LAWS 4000 random families: L1={okL1} L2(unique)={okL2} "
      f"L3={okL3} L4(filter)={okL4} (tied-at-M* families seen: {tie_count})")

# ---- [X6] rung band a = 1..7 ----
ok6 = all(v2(D[2 ** a - 1]) == a for a in range(1, 8))
ok6 &= all(v2(M[2 ** a - 2]) == a for a in range(1, 8))  # m-side rungs
ok6 &= (D[63] % (2 ** 6) == 0) and (D[63] // 64) % 2 == 1
ok6 &= (M[62] % (2 ** 6) == 0) and (M[62] // 64) % 2 == 1
if not ok6:
    FAIL.append("X6 rungs")
print(f"[X6] RUNGS d_(2^a-1) a=1..7 + m-side: {ok6}")

# ---- [X7] cascade block champions + family champion profile ----
ok7 = all(v2(M[n]) == v2(n + 1) + v2(n + 2) and v2(M[n] + 1) == 0
          for n in range(61))
prof = {}
for k in (5, 7, 9):
    Ms = [v2(M[i]) for i in range(k)]
    prof[k] = (max(Ms), Ms.index(max(Ms)), Ms.count(max(Ms)))
    ok7 &= all(M[i + 1] >= M[i] + 3 for i in range(k - 1))
if not ok7:
    FAIL.append("X7 cascade champions")
print(f"[X7] CASCADE BLOCK CHAMPIONS n<=60: {ok7} | family champion "
      f"(M*, index, multiplicity) k=5/7/9: {prof[5]}, {prof[7]}, {prof[9]}")

print()
if FAIL:
    print("CROSSCHECK FAILED:", FAIL)
    raise SystemExit(1)
print("TOWER289_CROSSCHECK_ALL_GREEN")
