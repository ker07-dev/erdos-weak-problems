#!/usr/bin/env python3
"""battery885k5.py — ROUND-012 T2: the dual-method battery for the k=5 cell
(Erdős #885, lane-08). Verifies EVERY exact claim of the cell:

  T1  oracle regression + row-formula identity (the factor-pair row law vs
      the direct isqrt scan, complete for C <= 1e4) + G-set machinery
      agreement (independent trial-division engine vs the lane oracle).
  T2  the three frontier witnesses dual-certified (k3x5, k9x3, k11x3):
      Method 1 (square criterion 4N+d^2=m^2 + explicit factor pair
      a*b=N, a-b=d) AND Method 2 (independent lane-core divisor full
      D-sets via p885core.divisors_sorted — sympy-certified byte-equal on
      the sweep receipt receipt_sd_stdlib.txt, exact intersection recount).
  T3  the necessity lemma (tau >= 8 gate soundness) verified exhaustively:
      every n <= 10^6 via the full tau sieve; the same-parity pair-count
      formula vs direct divisor-pair enumeration for all n <= 3*10^4 plus
      2,000 random n <= 10^6.
  T4  the mini-band independent brute (own engine, own factorization,
      own clique hunt; anchors s1 <= 60, C <= 1e5): G-sets and row sets
      IDENTICAL to the lane oracle on every anchor; ZERO K_{6,4} —
      agreement with the full-band certificate.
  T5  the absence-state assembly: every phase checkpoint COMPLETE, hit and
      thirds files empty, bank line arithmetic (29302 + 36397 = 65699),
      phase-E/census anchor-count identity, sampled bank entries
      re-verified exactly against independent lane-core divisor row sets
      (sympy-certified; all 12 deep pairs included).
  T6  every frontier grid re-verified (K_{12,2}, K_{10,2}, K_{4,4}, the
      K_{5,3} family incl. the k=4 witness grid): all sums squares, both
      methods.

Final marker: BATTERY885K5_ALL_GREEN.
"""
import sys, os, json, random
from math import isqrt
from itertools import combinations

LANE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, LANE)
import p885core as P
from p885core import divisors_sorted as sd

random.seed(885012)
FAIL = []


def check(name, ok):
    print(f"[battery885k5] {name}: {'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        FAIL.append(name)


# ===================================================================== T1
def t1():
    ce = P.ColEngine(need_rows=6)
    # (a) k4-witness oracle regression (banked receipt)
    rA, rB, rC = ce.rows(24135111), ce.rows(2514375), ce.rows(15992775)
    ok_a = {267, 1525, 3165, 5475, 27915} <= set(rA) & set(rB) & set(rC)
    # (b) row-formula identity: factor-pair rows == direct isqrt scan
    #     (COMPLETE for C <= 1e4: every row of C is <= (C-1)/2 <= 5e3)
    ok_b = True
    sample = [random.randrange(1, 10 ** 4) for _ in range(300)]
    for C in sample:
        if C % 2 == 1:
            base, odd = C, True
        elif C % 4 == 0:
            base, odd = C // 4, False
        else:
            base, odd = None, None
        if base is None:
            rows_f = set()
        else:
            rows_f = set()
            for x in sd(base):
                y = base // x
                if x < y:
                    rows_f.add((y - x) // 2 if odd else y - x)
        rows_s = set()
        for s in range(1, C // 2 + 2):
            t = s * s + C
            if isqrt(t) ** 2 == t:
                rows_s.add(s)
        if rows_f != rows_s:
            ok_b = False
            print("  T1b mismatch", C, sorted(rows_f), sorted(rows_s))
            break
    # (c) G-set machinery agreement: independent trial-division engine
    #     vs the lane oracle G_candidates.
    def my_divisors(n):
        ds = []
        d = 1
        while d * d <= n:
            if n % d == 0:
                ds.append(d)
                if d != n // d:
                    ds.append(n // d)
            d += 1
        return sorted(ds)

    def my_G(s0, s1, cap):
        Dlt = s1 * s1 - s0 * s0
        out = set()
        if Dlt % 2 == 1:
            for p in my_divisors(Dlt):
                q = Dlt // p
                if p < q:
                    m0 = (q - p) // 2
                    if m0 > s0 and m0 * m0 - s0 * s0 <= cap:
                        out.add(m0 * m0 - s0 * s0)
        elif Dlt % 4 == 0:
            t = Dlt // 4
            for p in my_divisors(t):
                q = t // p
                if p < q:
                    m0 = q - p
                    if m0 > s0 and m0 * m0 - s0 * s0 <= cap:
                        out.add(m0 * m0 - s0 * s0)
        return out
    ok_c = True
    for _ in range(120):
        s1 = random.randrange(2, 300)
        s0 = random.randrange(1, s1)
        cap = 10 ** random.randint(3, 7)
        if sorted(my_G(s0, s1, cap)) != sorted(P.G_candidates(s0, s1, cap)):
            ok_c = False
            print("  T1c G mismatch", s0, s1, cap)
            break
    check("T1 oracle regression + row-formula identity + G agreement",
          ok_a and ok_b and ok_c)
    return ok_a and ok_b and ok_c


# ===================================================================== T2
WITNESSES = [
    ("k3x5 (3 numbers, 5 differences)",
     [1198800, 2695680, 22269520], [432, 1134, 2256, 3696, 10992], 5),
    ("k9x3 (9-number chain)",
     [2675673, 3090388, 11925760, 16391808, 19450368, 50338420,
      393627520, 458316928, 15667622425], [792, 9528, 11352], 3),
    ("k11x3 (11-number chain)",
     [1212192, 5101837, 16790976, 35420476, 76636476, 125518140,
      197948205, 229724476, 372002976, 401500476, 6940454976],
     [636, 16764, 33636], 3),
]


def t2():
    allok = True
    for tag, Ns, ds, need in WITNESSES:
        ok = all(Ns[i] < Ns[i + 1] for i in range(len(Ns) - 1))
        ok = ok and sorted(set(ds)) == ds and len(set(ds)) == len(ds)
        # Method 1: square criterion + explicit factor pair
        for d in ds:
            for N in Ns:
                t = 4 * N + d * d
                m = isqrt(t)
                ok = ok and m * m == t
                a, b = (m + d) // 2, (m - d) // 2
                ok = ok and a * b == N and a - b == d
        # Method 2: independent lane-core divisor full D-sets, exact recount
        inter = {abs(x - Ns[0] // x) for x in sd(Ns[0])}
        for N in Ns[1:]:
            inter &= {abs(x - N // x) for x in sd(N)}
        ok = ok and all(d in inter for d in ds)
        ok = ok and len(inter) == need
        print(f"  T2 {tag}: |full intersection| = {len(inter)} "
              f"(expected {need}) -> {sorted(inter)}", flush=True)
        allok = allok and ok
    check("T2 frontier witnesses dual-certified (M1 square criterion + "
          "M2 divisor-pair recount)", allok)
    return allok


# ===================================================================== T3
def t3():
    # pure-Python tau sieve (S107: the numpy strided-slice version is
    # unavailable on the CI runner — no third-party imports in this battery).
    # tau[n] = #{d in [1, LIM] : d | n}, identical semantics to the old
    # np.zeros + tau[d::d] += 1 over d in [1, LIM].
    LIM = 10 ** 6
    tau = [1] * (LIM + 1)      # every n >= 1 has divisor 1
    tau[0] = 0
    for d in range(2, LIM + 1):
        for m in range(d, LIM + 1, d):
            tau[m] += 1
    # (a) tau sieve vs p885core exact_tau on 2,000 random n
    ok_a = all(tau[n] == P.exact_tau(n)
               for n in (random.randrange(1, LIM + 1) for _ in range(2000)))

    def sp_pairs(n):          # same-parity factor pairs p < q of n, direct
        out = 0
        for p in my_div(n):
            q = n // p
            if p < q and p % 2 == q % 2:
                out += 1
        return out

    def my_div(n):
        ds = []
        d = 1
        while d * d <= n:
            if n % d == 0:
                ds.append(d)
                if d != n // d:
                    ds.append(n // d)
            d += 1
        return ds

    def formula(n):
        if n % 2 == 1:
            return int(tau[n]) // 2
        if n % 4 == 2:
            return 0
        return int(tau[n // 4]) // 2
    # (b) formula vs direct enumeration: all n <= 3e4 + 2000 random <= 1e6
    ok_b = True
    for n in range(1, 30001):
        if formula(n) != sp_pairs(n):
            ok_b = False
            print("  T3b mismatch", n, formula(n), sp_pairs(n))
            break
    for _ in range(2000):
        n = random.randrange(1, LIM + 1)
        if formula(n) != sp_pairs(n):
            ok_b = False
            print("  T3b rand mismatch", n)
            break
    # (c) the necessity gate: >= 4 same-parity pairs => tau(n) >= 8,
    #     for EVERY n <= 10^6 (via the verified formula)
    bad = 0
    for n in range(1, LIM + 1):
        if formula(n) >= 4 and int(tau[n]) < 8:
            bad += 1
    ok_c = bad == 0
    # (d) the shapes at the boundary (tau = 8 odd: exactly 4 pairs)
    n8odd = sum(1 for n in range(1, 30001, 2) if formula(n) == 4)
    ok_d = n8odd > 0        # existence of 4-pair odd shapes (phase-D class)
    print(f"  T3 tau-sieve: {LIM} values; necessity-gate violations: {bad}; "
          f"tau=8-odd 4-pair shapes <= 3e4: {n8odd}", flush=True)
    check("T3 necessity lemma (tau>=8 gate) exhaustive n<=1e6",
          ok_a and ok_b and ok_c and ok_d)
    return ok_a and ok_b and ok_c and ok_d


# ===================================================================== T4
def t4():
    S1, CAP = 60, 10 ** 5
    ce = P.ColEngine(need_rows=6)

    def my_div(n):
        ds = []
        d = 1
        while d * d <= n:
            if n % d == 0:
                ds.append(d)
                if d != n // d:
                    ds.append(n // d)
            d += 1
        return sorted(ds)

    def my_rows(C):
        if C % 2 == 1:
            base, odd = C, True
        elif C % 4 == 0:
            base, odd = C // 4, False
        else:
            return set()
        out = set()
        for p in my_div(base):
            q = base // p
            if p < q:
                out.add((q - p) // 2 if odd else q - p)
        return out

    hits = 0
    g_agree, r_agree = True, True
    anchors = 0
    for s1 in range(2, S1 + 1):
        for s0 in range(1, s1):
            anchors += 1
            G = sorted(P.G_candidates(s0, s1, CAP))
            myG = set()
            Dlt = s1 * s1 - s0 * s0
            if Dlt % 2 == 1:
                for p in my_div(Dlt):
                    q = Dlt // p
                    if p < q:
                        m0 = (q - p) // 2
                        if m0 > s0 and m0 * m0 - s0 * s0 <= CAP:
                            myG.add(m0 * m0 - s0 * s0)
            elif Dlt % 4 == 0:
                for p in my_div(Dlt // 4):
                    q = Dlt // 4 // p
                    if p < q:
                        m0 = q - p
                        if m0 > s0 and m0 * m0 - s0 * s0 <= CAP:
                            myG.add(m0 * m0 - s0 * s0)
            if sorted(myG) != G:
                g_agree = False
            rich, rls = [], []
            for C in G:
                mr = my_rows(C)
                orc = ce.rows(C)
                if orc is not None and sorted(orc) != sorted(mr):
                    r_agree = False
                if len(mr) >= 6:
                    rich.append(C)
                    rls.append(mr)
            n = len(rich)
            if n < 4:
                continue
            for i, j, k, l in combinations(range(n), 4):
                inter = rls[i] & rls[j] & rls[k] & rls[l]
                if len(inter) >= 6:
                    Cs = [rich[i], rich[j], rich[k], rich[l]]
                    if P.verify_config(sorted(inter)[:6], Cs):
                        hits += 1
    print(f"  T4 mini-band: {anchors} anchors (s1 <= {S1}), C <= {CAP}; "
          f"K_(6,4) found: {hits}", flush=True)
    check("T4 mini-band independent brute (own engine; G/row agreement "
          "with oracle; zero K_{6,4})", g_agree and r_agree and hits == 0)
    return g_agree and r_agree and hits == 0


# ===================================================================== T5
def t5():
    ck_e = json.load(open(LANE + "/k5_ckpt_r012e.json"))
    ck_ab = json.load(open(LANE + "/k5_ckpt_r012.json"))
    ck_cd = json.load(open(LANE + "/k5_ckpt_r012c.json"))
    ck_x1 = json.load(open(LANE + "/k5ext_ckpt_r012.json"))
    ck_x2 = json.load(open(LANE + "/k5ext_ckpt_r012f.json"))
    ck_fr = json.load(open(LANE + "/k5_frontier_ckpt_r012.json"))
    st = (ck_e.get("phase") == "E_COMPLETE" and ck_e["hits"] == 0
          and ck_e["u_next"] == 2236 and ck_e["proc"] == 2382227
          and ck_ab["phase"] == "AB_COMPLETE" and ck_ab["hits"] == 0
          and ck_cd["phase"] == "CD_COMPLETE" and ck_cd["hits"] == 0
          and ck_x1["done_idx"] == 29302 and ck_x1["nthirds"] == 0
          and ck_x1["hits"] == 0
          and ck_x2["done_idx"] == 36397 and ck_x2["nthirds"] == 0
          and ck_x2["hits"] == 0
          and ck_fr["u_next"] == 2236 and ck_fr["Q6p"] == 0
          and ck_fr["Q5"] == 0 and ck_fr["T6p"] == 0
          and ck_fr["M4"] == 4 and ck_fr["M3"] == 5 and ck_fr["M2"] == 10
          and ck_fr["anchors"] == ck_e["proc"])
    empty = (open(LANE + "/k5_hits.jsonl").read().strip() == ""
             and open(LANE + "/k5ext_thirds_r012.jsonl").read().strip() == ""
             and open(LANE + "/k5ext_thirds_r012f.jsonl").read().strip() == "")
    bank = [json.loads(l) for l in open(LANE + "/k5_pairs.jsonl")]
    st = st and empty and len(bank) == 29302 + 36397
    # sampled exact re-verification vs independent lane-core divisor row sets
    # (row law: C odd -> (q-p)/2 over pairs of C; C = 4t -> q-p over
    # pairs of t; C = 2 mod 4 -> none — T1b's verified identity)
    def rows_of(C):
        if C % 2 == 1:
            base, odd = C, True
        elif C % 4 == 0:
            base, odd = C // 4, False
        else:
            return set()
        return {(q - p) // 2 if odd else q - p
                for p in sd(base) for q in [base // p] if p < q}
    deep = [b for b in bank if len(b["rows"]) >= 11]
    idxs = set(range(len(bank)))
    sample = deep + [bank[random.randrange(len(bank))] for _ in range(138)]
    ok_v = True
    for b in sample:
        A, B, rows = b["A"], b["B"], b["rows"]
        rA, rB = rows_of(A), rows_of(B)
        if sorted(rA & rB) != sorted(rows):
            ok_v = False
            print("  T5 bank mismatch", A, B)
            break
    print(f"  T5 phases COMPLETE; hits/thirds EMPTY; bank {len(bank)} = "
          f"29302+36397; deep pairs {len(deep)}; sampled re-verified "
          f"{len(sample)} EXACT", flush=True)
    check("T5 absence-state assembly + bank integrity (lane-core dual)",
          st and ok_v)
    return st and ok_v


# ===================================================================== T6
GRIDS = [
    ("K_{12,2} (k11x3 grid)",
     [318, 1146, 2281, 4110, 5960, 8760, 11208, 14073, 15160, 19290,
      20040, 83310], [282744000, 70156800]),
    ("K_{10,2} (census M2)",
     [396, 1683, 1802, 3476, 4068, 4428, 7106, 19844, 21412, 125171],
     [22538880, 32060160]),
    ("K_{4,4} (census M4, the k3x5 grid)",
     [216, 1116, 1656, 4724], [274833, 1225728, 3368448, 30159360]),
    ("K_{5,3} (the k=4 witness grid)",
     [267, 1525, 3165, 5475, 27915], [2514375, 15992775, 24135111]),
]


def t6():
    allok = True
    for tag, rows, Cs in GRIDS:
        ok = len(set(rows)) == len(rows) and len(set(Cs)) == len(Cs)
        for s in rows:                      # method 1: isqrt square test
            for C in Cs:
                t = s * s + C
                ok = ok and isqrt(t) ** 2 == t
        for C in Cs:                         # method 2: factor-pair rows
            base, odd = (C, True) if C % 2 == 1 else (C // 4, False)
            rc = {(q - p) // 2 if odd else q - p
                  for p in sd(base) for q in [base // p] if p < q}
            ok = ok and set(rows) <= rc
        print(f"  T6 {tag}: {len(rows)}x{len(Cs)} grid, "
              f"{len(rows)*len(Cs)} sums squares (both methods) "
              f"{'PASS' if ok else 'FAIL'}", flush=True)
        allok = allok and ok
    check("T6 frontier grids dual-verified (isqrt + factor-pair routes)",
          allok)
    return allok


def main():
    print("[battery885k5] Erdos #885 k=5 cell — dual-method battery "
          "(Round 012 T2)", flush=True)
    print("[battery885k5] THE CELL: no #885(5) witness with second row "
          "<= 2236 and columns <= 1e9 (three complete methods); "
          "frontier theorems k3x5 + k11x3.", flush=True)
    oks = [t1(), t2(), t3(), t4(), t5(), t6()]
    if all(oks) and not FAIL:
        print("BATTERY885K5_ALL_GREEN", flush=True)
        return 0
    print("BATTERY885K5_FAILED:", FAIL, flush=True)
    return 1


if __name__ == "__main__":
    sys.exit(main())
