#!/usr/bin/env python3
"""D12 battery — Erdos348 HYBRID SEAM LAWS (FULL ASSAULT S110).

Dual-method battery (Method A: engine-mirror subset-sum DP with membership
upgrades; Method B: independent forward subset-sum set DP — same core for
both, cross-checked against the strict-prefix-deletion ground truth):

  T1  H1 kernel  — the prefix-deletion counting kill: for every strictly
                  increasing list l and n >= 1: m = #{x in l : x <= n} <= n
                  (the a_i >= i counting cap), and the survivor of deleting
                  the whole <= n prefix (c = m <= n) NEVER represents n
                  (the floor law). Exhaustive small universes + random.
  T2  H2 entropy — a strictly increasing list with all terms <= n that
                  covers ALL of [1, n] has n + 1 <= 2^len(l). Exhaustive +
                  random.
  T3  cap        — c random deletions from a strict <= n-window; if the
                  survivor covers [1, n] then n + 1 <= 2^len(survivor) and
                  len(survivor) + c = len(l) (SubN_len mirror).
  T4  gap-hole   — (alien Brown-Szekeres engine) if all v-terms exceed
                  lsum(u)+1 then lsum(u)+1 is NOT a subset sum of u ++ v.

Fixed seed; JSON verdict -> receipts348hybrid.txt
"""
import json
import random
import itertools

random.seed(34812)


def subset_sums_method_a(xs):
    """Method A: membership-upgrading DP (the engine's reachable mirror)."""
    sums = {0}
    for x in xs:
        sums |= {s + x for s in sums}
    return sums


def subset_sums_method_b(xs):
    """Method B: independent forward set DP."""
    reach = {0}
    order = []
    for x in xs:
        order.append(x)
    cur = {0}
    for x in order:
        nxt = set(cur)
        for s in cur:
            nxt.add(s + x)
        cur = nxt
    reach = cur
    return reach


def subset_sums(xs):
    a = subset_sums_method_a(xs)
    b = subset_sums_method_b(xs)
    assert a == b, ("method mismatch", xs)
    return a


def covers_all(xs, n):
    ss = subset_sums(xs)
    return all(k in ss for k in range(1, n + 1))


def main():
    t1 = t1cap = 0
    # T1 — H1 kernel: exhaustive small universes
    for n in range(1, 10):
        for r in range(0, 10):
            for comb in itertools.combinations(range(1, 11), r):
                l = list(comb)  # strictly increasing
                m = sum(1 for x in l if x <= n)
                assert m <= n, ("counting-cap", l, n)
                t1cap += 1
                survivor = [x for x in l if x > n]  # c = m <= n prefix deletion
                if n in subset_sums(survivor):
                    raise AssertionError(("floor-law", l, n))
                t1 += 1
    # T1 — random stress (large values)
    for _ in range(4000):
        n = random.randint(1, 60)
        k = random.randint(0, 40)
        vals = sorted(random.sample(range(1, 400), k))
        m = sum(1 for x in vals if x <= n)
        assert m <= n, ("counting-cap-rand", vals, n)
        survivor = [x for x in vals if x > n]
        assert n not in subset_sums(survivor), ("floor-rand", vals, n)
        t1 += 1

    t2 = 0
    # T2 — H2 entropy floor: exhaustive
    for n in range(1, 9):
        for r in range(0, n + 2):
            for comb in itertools.combinations(range(1, n + 1), r):
                l = list(comb)
                if covers_all(l, n):
                    assert n + 1 <= 2 ** len(l), ("entropy", l, n)
                t2 += 1
    # T2 — random
    for _ in range(20000):
        n = random.randint(1, 40)
        k = random.randint(0, 12)
        l = sorted(random.sample(range(1, n + 1), min(k, n)))
        if covers_all(l, n):
            assert n + 1 <= 2 ** len(l), ("entropy-rand", l, n)
        t2 += 1

    t3 = 0
    # T3 — deletion-budget entropy cap
    for _ in range(12000):
        n = random.randint(1, 30)
        k = random.randint(0, min(n, 12))
        l = sorted(random.sample(range(1, n + 1), k))
        c = random.randint(0, len(l))
        idx = set(random.sample(range(len(l)), c)) if c else set()
        l2 = [x for i, x in enumerate(l) if i not in idx]
        assert len(l2) + c == len(l), ("sublen", l, c)
        if covers_all(l2, n):
            assert n + 1 <= 2 ** len(l2), ("budget", l, c, n)
        t3 += 1

    t4 = 0
    # T4 — gap-hole (alien criterion engine)
    for _ in range(8000):
        r = random.randint(1, 12)
        l = sorted(random.sample(range(1, 50), r))
        j = random.randint(0, r - 1)
        u, v = l[:j], l[j:]
        if v and all(x > sum(u) + 1 for x in v):
            assert (sum(u) + 1) not in subset_sums(l), ("gap-hole", l, j)
        t4 += 1

    verdict = {
        "verdict": "PASS",
        "laws": [
            "H1_strict_uniform_impossible",
            "H2_strict_cover_entropy_floor",
            "strict_redundancy_entropy_cap",
            "strict_redundancy_budget",
            "gap_hole",
        ],
        "T1_prefix_kill": t1,
        "T1_counting_cap_checks": t1cap,
        "T2_entropy_floor": t2,
        "T3_deletion_budget_cap": t3,
        "T4_gap_hole": t4,
        "total_trials": t1 + t1cap + t2 + t3 + t4,
        "seed": 34812,
    }
    out = json.dumps(verdict, indent=1)
    print(out)
    with open("receipts348hybrid.txt", "w") as f:
        f.write(out + "\n")


if __name__ == "__main__":
    main()
