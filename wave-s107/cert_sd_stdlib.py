#!/usr/bin/env python3
"""Certify p885core.divisors_sorted byte-equal to sympy.divisors.

Sweep 1: every n in [1, 20000] — full list equality.
Sweep 2: 1500 random n in [2, 1.6e9] — full list equality (the battery's
T1b/T2/T5/T6 call range; factorize_exact's exactness contract).
Writes the receipt the battery docstring cites:
problem885-factor-difference/receipt_sd_stdlib.txt
"""
import random
import sys
import os

REPO = "/home/z/my-project/erdos-weak-problems"
sys.path.insert(0, os.path.join(REPO, "problem885-factor-difference"))

import p885core as P
from sympy import divisors

def main():
    random.seed(885012)
    bad = 0
    checked = 0

    for n in range(1, 20001):
        a = P.divisors_sorted(n)
        b = divisors(n)
        checked += 1
        if a != b:
            bad += 1
            print("MISMATCH sweep1", n, a[:8], b[:8])

    for _ in range(1500):
        n = random.randrange(2, 1_600_000_001)
        a = P.divisors_sorted(n)
        b = divisors(n)
        checked += 1
        if a != b:
            bad += 1
            print("MISMATCH sweep2", n, a[:8], b[:8])

    verdict = "CERT_GREEN" if bad == 0 else "CERT_FAILED"
    line = (f"p885core.divisors_sorted vs sympy.divisors: checked={checked} "
            f"mismatches={bad} verdict={verdict}\n")
    print(line, end="")
    receipt = os.path.join(REPO, "problem885-factor-difference",
                           "receipt_sd_stdlib.txt")
    with open(receipt, "w") as fh:
        fh.write(line)
        fh.write("sweep1: all n in [1, 20000]; sweep2: 1500 random n in "
                 "[2, 1.6e9]; seed 885012; list equality (ascending, "
                 "1 and n included).\n")
    return 0 if bad == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
