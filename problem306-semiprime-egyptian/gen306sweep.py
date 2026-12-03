#!/usr/bin/env python3
"""Generator for the COMPLETED-SWEEP sections of Erdos306Juncture.lean
(round 3, T10). The sweep verdict 277 = 181 REPRESENTED + 96 IMPOSSIBLE
+ 0 OPEN is driven into the kernel as:
  - new prime certs (29, 31, 37) + every missing semiprime certificate;
  - §6b THE VALID BOARD: one `valid_nN` decide theorem per squarefree
    n <= 30 (the identity + distinctness chain of EVERY coprime m),
    + `e306j_valid_board`;
  - §4b THE INVALID BOARD: one `invalid_nN` theorem per non-squarefree
    n <= 30 (the p-adic kill instantiated on EVERY coprime m),
    + `e306j_invalid_board`;
  - `e306j_sweep_complete`.
Every emitted numeric claim is asserted with exact Fraction/factorint
arithmetic BEFORE printing. Zero sorry (asserted)."""
import json, re, sys
from fractions import Fraction
from math import gcd
from sympy import factorint

COMP = json.load(open("juncture306_complete.json"))
WIT = {tuple(map(int, k.split("/"))): sorted(v)
       for k, v in COMP["witnesses"].items()}
assert COMP["verdict"]["open"] == 0 and COMP["verdict"]["represented"] == 181

def lcm_of(dens):
    lc = 1
    for d in dens:
        lc = lc * d // gcd(lc, d)
    return lc

def is_semiprimeD(n):
    f = factorint(n)
    return len(f) == 2 and all(v == 1 for v in f.values())

# the squarefree sweep denominators n and their coprime m lists
SQF_N = [n for n in range(2, 31)
         if all(e == 1 for e in factorint(n).values())]
def coprime_ms(n):
    return [m for m in range(1, n) if gcd(m, n) == 1]
NSQF_N = [n for n in range(2, 31) if n not in SQF_N]
assert len(SQF_N) == 18 and len(NSQF_N) == 11
assert sum(len(coprime_ms(n)) for n in SQF_N) == 181
assert sum(len(coprime_ms(n)) for n in NSQF_N) == 96

# ---------------- existing kernel inventory -------------------------------
lean = open("Erdos306Juncture.lean").read()
have_certs = {int(x) for x in re.findall(r"theorem semiprimeD_cert_(\d+)", lean)}
have_primes = {int(x) for x in re.findall(r"theorem prime(\d+) ", lean)}
assert lean.count("sorry") == 1   # only the docstring's "No sorry" pledge

# denominators used by the full witness table; new primes & certs needed
all_dens = sorted({d for dens in WIT.values() for d in dens})
new_dens = [d for d in all_dens if d not in have_certs]
all_primes = sorted({p for d in all_dens for p in factorint(d)})
new_primes = [p for p in all_primes if p not in have_primes]
print(f"denominators: {len(all_dens)} total, {len(new_dens)} new certs")
print(f"primes: {all_primes}; new: {new_primes}")

OUT = []
A = OUT.append

# ---------------- header patch ---------------------------------------------
H1 = "# Erdos306Juncture — THE JUNCTURE KERNEL r2 (W100)"
H2 = "# Erdos306Juncture — THE JUNCTURE KERNEL r3 (W100 + T10 sweep-complete)"
assert H1 in lean
lean = lean.replace(H1, H2, 1)
STALE = ("The 53 engine-open cells (large-m\n"
         "fractions) and the unit beyond window ≤ 31 are honest follow-ups.")
assert STALE in lean
lean = lean.replace(STALE, "The 53 round-2 engine-open cells are CLOSED "
    "by the round-3 MITM strike (strike306juncture.py): the valid board "
    "below now carries ALL 181 squarefree-n cells; the unit beyond window "
    "≤ 31 remains the honest follow-up.", 1)

# ---------------- §0b new prime certificates ------------------------------
A("/-! ## §0b New prime certificates (the sweep's denominators reach 37). -/")
for p in new_primes:
    k = int(p ** 0.5)
    while k * k > p:
        k -= 1
    while (k + 1) * (k + 1) <= p:
        k += 1
    assert k * k <= p < (k + 1) * (k + 1) and k >= 2
    cases = " ∨ ".join(f"d = {d}" for d in range(2, k + 1))
    branches = ["  · subst h; omega" for _ in range(2, k + 1)]
    A(f"theorem prime{p} : isPrimeSmall {p} := by")
    A(f"  refine isPrimeSmall.of_bound {p} {k} (by omega) (by decide) (by decide) ?_")
    A(f"  intro d h2d h{k}d")
    A(f"  rcases (show {cases} by omega) with h" + " | h" * (k - 2))
    A("\n".join(branches))
    A("")

# ---------------- §0c new semiprime certificates --------------------------
A("/-! ## §0c New distinct-prime semiprime certificates "
  f"({len(new_dens)}). -/")
for d in new_dens:
    f = factorint(d)
    ps = sorted(f)
    assert is_semiprimeD(d) and len(ps) == 2
    p, q = ps
    assert p in have_primes or p in new_primes
    assert q in have_primes or q in new_primes
    A(f"theorem semiprimeD_cert_{d} : isSemiprimeD {d} := "
      f"⟨{p}, {q}, by omega, by omega, prime{p}, prime{q}, by decide⟩")
A("")

# ---------------- §4b the invalid board ------------------------------------
A("/-! ## §4b THE INVALID BOARD: every non-squarefree cell n <= 30 killed")
A("at ANY term count (the p-adic laws instantiated on every coprime m). -/")
for n in NSQF_N:
    if n % 4 == 0:
        law, form = "two", 4
    elif n % 9 == 0:
        law, form = "three", 9
    else:
        assert n % 25 == 0
        law, form = "five", 25
    kw = n // form
    assert kw * form == n
    ms = coprime_ms(n)
    Mmap = {"two": "M2", "three": "M3", "five": "M5"}[law]
    hm_form = {"two": "m % 2 = 1", "three": "m % 3 ≠ 0", "five": "m % 5 ≠ 0"}[law]
    conjs = [f"¬ ({m} * {Mmap} l = {n} * sumDiv l ({Mmap} l))" for m in ms]
    A(f"theorem invalid_n{n} : ∀ (l : List Nat), "
      f"l.All (fun x => isSemiprimeD x) →")
    A("    " + " ∧ ".join(conjs) + " := by")
    A(f"  intro l hl")
    apps = [f"no_rep_{law}_adic {m} {n} ⟨{kw}, rfl⟩ (by decide) l hl"
            for m in ms]
    if len(ms) == 1:
        A("  " + apps[0])
    else:
        A("  exact ⟨" + ", ".join(apps) + "⟩")
    A("")
A(f"theorem e306j_invalid_board : " +
  " ∧ ".join(f"invalid_n{n}" for n in NSQF_N) + " :=")
A("  ⟨" + ", ".join(f"invalid_n{n}" for n in NSQF_N) + "⟩")
A("")

# ---------------- §6b the valid board -------------------------------------
A("/-! ## §6b THE VALID BOARD: one decide theorem per squarefree n <= 30,")
A("carrying the identity + strict-distinctness of EVERY coprime cell's")
A("witness (the complete 181-cell witness table, decide-certified). -/")

def cell_conjunct(m, n):
    dens = WIT[(m, n)]
    D = lcm_of(dens)
    assert D % n == 0 and all(D % x == 0 for x in dens)
    assert sum(Fraction(D, x) for x in dens) == Fraction(m * D, n)
    assert all(is_semiprimeD(x) for x in dens) and dens == sorted(set(dens))
    lhs = " + ".join(f"{D} / {x}" for x in dens)
    rhs = f"{D} / {n}" if m == 1 else f"{m} * ({D} / {n})"
    ident = f"{lhs} = {rhs}"
    if len(dens) > 1:
        dist = " ∧ ".join(f"{dens[i]} < {dens[i + 1]}"
                          for i in range(len(dens) - 1))
        return f"({ident} ∧ {dist})"
    return f"({ident})"

for n in SQF_N:
    ms = coprime_ms(n)
    A(f"theorem valid_n{n} : " +
      " ∧ ".join(cell_conjunct(m, n) for m in ms) + " := by")
    A("  decide")
    A("")
A(f"theorem e306j_valid_board : " +
  " ∧ ".join(f"valid_n{n}" for n in SQF_N) + " :=")
A("  ⟨" + ", ".join(f"valid_n{n}" for n in SQF_N) + "⟩")
A("")
A("/-! ## §8 THE SWEEP-COMPLETE JUNCTURE THEOREM (kernel form): the")
A("valid board (181 witnesses, decide-certified identities + distinctness,")
A("every denominator a certified distinct-prime semiprime) AND the invalid")
A("board (96 cells killed at any term count by the p-adic laws). The")
A("277 reduced cells 0 < m/n < 1, n <= 30, are thereby fully classified:")
A("representable ⟺ n squarefree — the weak-(m,n) validity condition driven")
A("to its complete verdict at the sweep window. -/")
A("theorem e306j_sweep_complete :")
A("    e306j_valid_board ∧ e306j_invalid_board :=")
A("  ⟨e306j_valid_board, e306j_invalid_board⟩")
A("")

NEW = "\n".join(OUT)
assert "sorry" not in NEW
A2 = []
A2.append("#print axioms E306J.prime29")
for p in new_primes:
    if p != 29:
        A2.append(f"#print axioms E306J.prime{p}")
for d in new_dens:
    A2.append(f"#print axioms E306J.semiprimeD_cert_{d}")
for n in NSQF_N:
    A2.append(f"#print axioms E306J.invalid_n{n}")
A2.append("#print axioms E306J.e306j_invalid_board")
for n in SQF_N:
    A2.append(f"#print axioms E306J.valid_n{n}")
A2.append("#print axioms E306J.e306j_valid_board")
A2.append("#print axioms E306J.e306j_sweep_complete")
NEW_RECEIPTS = "\n".join(A2)

# ---------------- assemble the kernel -------------------------------------
marker = "end E306J"
assert marker in lean
kernel = lean.replace(marker, NEW + "\n" + marker, 1)
evalline = '#eval "E306J_JUNCTURE_GREEN"'
assert evalline in kernel
kernel = kernel.replace(evalline,
                         NEW_RECEIPTS + "\n\n" + evalline, 1)
assert kernel.count("sorry") == 1   # only the docstring's "No sorry" pledge
with open("Erdos306Juncture.lean", "w") as f:
    f.write(kernel)
print(f"\nkernel updated: {len(kernel.splitlines())} lines "
      f"({len(kernel)} chars); new theorems: {NEW.count('theorem ')}")
with open("gen306sweep_output.txt", "w") as f:
    f.write(f"new denominators certified: {new_dens}\n")
    f.write(f"new primes certified: {new_primes}\n")
    f.write(f"valid groups: {len(SQF_N)} (181 cells); "
            f"invalid groups: {len(NSQF_N)} (96 cells)\n")
    f.write(f"kernel: {len(kernel.splitlines())} lines, "
            f"{NEW.count('theorem ')} new theorems\n")
    f.write("GEN306SWEEP_DONE\n")
print("GEN306SWEEP_DONE")
