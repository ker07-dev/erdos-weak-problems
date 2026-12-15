#!/usr/bin/env python3
"""doubter_crack1212.py — B-11 DOUBTER independent crack hunt (S110 / p11).
Independent of battery1212g.py: own RNG, own walk generator, NEW moduli.
Probes:
 1. LAW C directly for random (a, M), M up to 1e12.
 2. LAW A kill mechanism on NEW moduli (NOT the banked three): random
    net-(M,M) walks — IVT completeness, crossing attainment, anti-diagonal
    set-equality, kill bite.
 3. LAW B: same mechanism at the banked three moduli (my generator).
 4. Odd-M vacuity (parity of ±2-step net displacement).
 5. Kill-bite unit tests (antidiag core) at random crossed hubs.
 6. THE THEOREM PROBE: BFS over the region {coprime ∧ carrier-certified} —
    (a) EVEN start-sum (the kill's hS0 class): a net-(M,M) witness would
        CRACK the theorem; expect ZERO.
    (b) ODD start-sum (outside hS0): is hS0 load-bearing? witnesses here
        would show the generalization has a real parity seam.
"""
import math, random, sys
from collections import deque

random.seed(0xB11D)
fails = []

def divs_ge3(M):
    ds, d = [], 1
    while d * d <= M:
        if M % d == 0:
            if d >= 3: ds.append(d)
            if M // d != d and M // d >= 3: ds.append(M // d)
        d += 1
    return sorted(set(ds))

# ---------- 1. LAW C direct ----------
cN = 0
for _ in range(8000):
    M = random.choice([random.randint(1, 10**6), random.randint(1, 10**12),
                       2*3*5*7*11*17, 2*5*13, 2*3*7*11, 2*17, 2*997, 1, 2,
                       10**9 + 7])
    a = random.choice([0, 1, 2, random.randint(0, 10**9), random.randint(0, 10**15)])
    d = 2 * M
    j = a // d
    hit = [t * d for t in (j - 1, j, j + 1, j + 2) if a <= t * d <= a + d]
    v1 = d * ((a + d - 1) // d)
    if not (hit and a <= v1 <= a + d and v1 % d == 0):
        fails.append(("C", M, a))
    cN += 1
c_f = len([f for f in fails if f[0] == "C"])
print(f"[1] LAW C direct: {cN} random (a,M) (M up to 1e12): fails = {c_f}")

# ---------- 2. LAW A mechanism at NEW moduli ----------
NEW = [2*3*5*7*11*17, 2*5*13, 2*3*7*11, 2*17, 2*3*101, 2*997,
       2*9, 2*49, 2*25*2, 2*11*13, 2*3*5*7*11*17*2]

def gen_walk(M, dips):
    """Independent generator: random interleaving with drift bookkeeping."""
    need = {'X+': M // 2 + dips, 'X-': dips, 'Y+': M // 2 + dips, 'Y-': dips}
    moves = []
    while any(need.values()):
        choices = [m for m, c in need.items() if c > 0]
        m = random.choice(choices)
        need[m] -= 1
        moves.append(m)
    return moves

def audit_walk(M, X0, Y0, moves):
    X, Y = X0, Y0
    sums = {X0 + Y0}
    hubs = [(X0, Y0)]
    for mv in moves:
        if   mv == 'X+': X += 2
        elif mv == 'X-': X -= 2
        elif mv == 'Y+': Y += 2
        else:            Y -= 2
        sums.add(X + Y)
        hubs.append((X, Y))
    S0 = X0 + Y0
    ok_ivt = all(s in sums for s in range(S0, S0 + 2 * M + 1, 2))
    crossed = [(x, y) for x, y in hubs if (x + y) % (2 * M) == 0]
    ok_cross = len(crossed) > 0
    D = divs_ge3(M)
    ok_anti, bites = True, 0
    for xh, yh in crossed:
        dxq = [q for q in D if xh % q == 0]
        dyq = [q for q in D if yh % q == 0]
        if dxq != dyq: ok_anti = False
        if dxq and math.gcd(xh, yh) < max(dxq): ok_anti = False
        if dxq: bites += 1
    return (ok_ivt and ok_cross and ok_anti, ok_ivt, ok_cross, ok_anti,
            len(crossed), bites)

tot = crossed_w = bites_w = 0
for M in NEW:
    trials = 2 if M > 10**5 else 4 if M > 10**4 else 25
    for _ in range(trials):
        dips = random.randint(0, 6)
        moves = gen_walk(M, dips)
        if random.random() < 0.5:   # even-even start (S0 even, hS0 class)
            X0 = random.randrange(2 * M + 20, 2 * M + 400, 2)
            Y0 = random.randrange(2 * M + 20, 2 * M + 400, 2)
        else:                        # odd-odd start (S0 still even)
            X0 = random.randrange(2 * M + 21, 2 * M + 399, 2)
            Y0 = random.randrange(2 * M + 21, 2 * M + 399, 2)
        res = audit_walk(M, X0, Y0, moves)
        tot += 1
        if res[4] > 0: crossed_w += 1
        bites_w += res[5]
        if not res[0]:
            fails.append(("A", M, X0, Y0, dips))
a_f = len([f for f in fails if f[0] == "A"])
print(f"[2] LAW A @ NEW moduli {[2*3*5*7*11*17, 130, 462, 34, 606, 1994, 18, 98, 100, 286, 39270*2]}: "
      f"{tot} walks — IVT/crossing/antidiag fails = {a_f}, "
      f"crossed {crossed_w}/{tot}, kill bites = {bites_w}")

# ---------- 3. LAW B at the banked three, my generator ----------
bN = bcr = 0
for M in (210, 2310, 30030):
    for _ in range(4 if M < 10**4 else 2):
        moves = gen_walk(M, random.randint(0, 3))
        X0 = random.randrange(4 * M, 4 * M + 1000, 2)
        Y0 = random.randrange(4 * M, 4 * M + 1000, 2)
        res = audit_walk(M, X0, Y0, moves)
        bN += 1
        bcr += res[4]
        if not res[0]:
            fails.append(("B", M, X0, Y0))
b_f = len([f for f in fails if f[0] == "B"])
print(f"[3] LAW B @ banked {{210, 2310, 30030}} (my generator): {bN} walks, "
      f"{bcr} crossed hubs, fails = {b_f}")

# ---------- 4. Odd-M vacuity ----------
vac_ok = all((2 * (u - d)) % 2 == 0 for u in range(60) for d in range(60))
odd_ms = [M for M in range(1, 400, 2)
          if any(2 * (u - d) == M for u in range(200) for d in range(200))]
print(f"[4] Odd-M vacuity: ±2-step net is always even (checked {vac_ok}); "
      f"odd M in 1..399 reachable by a net-(M,M) ±2 walk: {len(odd_ms)} "
      f"(expect 0)")

# ---------- 5. Kill-bite unit tests (antidiag core) ----------
uN = 0
for _ in range(5000):
    M = random.choice(NEW + [210, 2310, 30030, 12, 24, 2 * 3 * 5 * 7])
    D = divs_ge3(M)
    if not D: continue
    q = random.choice(D)
    t = random.randint(1, 200)
    X = q * random.randint(1, 400)
    Y = 2 * M * t - X          # crossed hub: 2M | X+Y
    if (X + Y) % (2 * M) != 0 or X <= 0 or Y <= 0: continue
    ok = (X % q == 0) and (Y % q == 0) and math.gcd(X, Y) >= q
    uN += 1
    if not ok:
        fails.append(("U", M, q, X, Y))
u_f = len([f for f in fails if f[0] == "U"])
print(f"[5] Kill-bite unit tests: {uN} random crossed hubs with carrier q|M in "
      f"one coordinate — q shared + gcd>=q, fails = {u_f}")

# ---------- 6. THE THEOREM PROBE (component labeling over region) ----------
def probe(M, want_odd_sum, box=36, slack=16):
    """Flood-fill connected components of the region graph
    {gcd=1 ∧ (∃ q>=3, q|M, q|X or q|Y)} on [0,cap]^2 with ±2 single-coord
    edges. A witness = valid start s whose OWN target s+(M,M) lies in the same
    component (all-hubs-coprime + all-hubs-certified net-(M,M) walk)."""
    D3 = divs_ge3(M)
    if not D3:
        return ("vacuous", None)
    cap = box + M + slack
    cert = [False] * (cap + 1)
    for i in range(cap + 1):
        cert[i] = any(i % q == 0 for q in D3)
    def ok(x, y):
        return math.gcd(x, y) == 1 and (cert[x] or cert[y])
    comp = {}
    cid = 0
    for sx in range(cap + 1):
        for sy in range(cap + 1):
            if (sx, sy) in comp or not ok(sx, sy):
                continue
            cid += 1
            comp[(sx, sy)] = cid
            dq = deque([(sx, sy)])
            while dq:
                x, y = dq.popleft()
                for nx, ny in ((x + 2, y), (x - 2, y), (x, y + 2), (x, y - 2)):
                    if 0 <= nx <= cap and 0 <= ny <= cap and (nx, ny) not in comp \
                       and ok(nx, ny):
                        comp[(nx, ny)] = cid
                        dq.append((nx, ny))
    starts = [(sx, sy) for sx in range(1, box + 1) for sy in range(1, box + 1)
              if (sx + sy) % 2 == (1 if want_odd_sum else 0) and ok(sx, sy)]
    for s in starts:
        t = (s[0] + M, s[1] + M)
        if ok(t[0], t[1]) and comp.get(t) == comp.get(s):
            return ("FOUND", (s, t))
    return ("none", None)

EVEN_MS = [M for M in range(4, 201, 2)] + [210, 420, 462, 660, 840]
cracks = []
for M in EVEN_MS:
    st, w = probe(M, want_odd_sum=False)   # hS0 class: witness = CRACK
    if st == "FOUND":
        cracks.append(("KILL", M, w))
for M in EVEN_MS:
    st, w = probe(M, want_odd_sum=True)    # outside hS0: seam probe
    if st == "FOUND":
        cracks.append(("ODD-SUM", M, w))
k_cr = [c for c in cracks if c[0] == "KILL"]
o_cr = [c for c in cracks if c[0] == "ODD-SUM"]
print(f"[6] THEOREM PROBE, even start-sum (hS0 class), {len(EVEN_MS)} moduli "
      f"(M=4..200 even + {{210,420,462,660,840}}), box 36, region BFS: "
      f"witnesses = {len(k_cr)} (any witness = CRACK of the kill)"
      + (f" -> {k_cr[:3]}" if k_cr else ""))
print(f"    seam probe, ODD start-sum (outside hS0), same moduli: "
      f"witnesses = {len(o_cr)}"
      + (f" -> {o_cr[:3]} (hS0 is LOAD-BEARING)" if o_cr
         else " (none found: hS0 looks REMOVABLE — hardening lane)"))

print()
print(f"TOTAL FAILURES: {len(fails)}" + (f" {fails[:5]}" if fails else ""))
print("VERDICT:", "GREEN (doubter probe)" if not fails and not k_cr else "RED")
sys.exit(0 if not fails and not k_cr else 1)
