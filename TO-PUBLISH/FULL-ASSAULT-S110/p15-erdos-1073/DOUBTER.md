# DOUBTER.md — B-15 adversarial audit of the S110 front layer (Erdős #1073)

**Auditor:** DOUBTER (independent, adversarial). **Target:** `p15-erdos-1073/` (ATTACKER.md,
`Erdos1073Front.lean`, `battery1073front.py`, `receipts1073front.txt`). **Verdict: GREEN**
(one cosmetic docstring crack, found and repaired on the spot).

## §1 INDEPENDENT RE-RUN (battery vs receipt)

Re-executed `battery1073front.py`: exit 0, receipt regenerated **byte-identical**
(`diff` clean), verdict ALL GREEN, elapsed 0.286 s (receipt claims 0.3 s ✓).
A(10⁴) = 28 ✓, A(10⁵) = 60 ✓, equality cases (25,4),(169,12) ✓, zero multi-witness
composites ✓, all 131 W131 pairs pass ✓.

## §2 INDEPENDENT RE-DERIVATION (`doubter1073.py`, zero battery code reuse)

Three mutually independent enumerations, all agreeing **exactly** (full witness lists):

- **Method I (n-driven, exact big-int):** for each n ≤ 360, test `(n!+1) % u == 0`
  over eligible composites via exact `math.factorial` — 60 u.
- **Method II (prime-power residue tables + CRT intersection):** batch residues
  `n! mod q` for every prime power q ≤ 10⁵, all n ≤ 360 **unpruned**, intersect per u —
  60 u. Method I == Method II witness-for-witness: **True**.
- **BRUTE (assumption-free):** every composite u < 3000, scan **all** n ≤ u+40 —
  agrees with Method II on that range; 0 window-law violations.

**Doubter census data:** A(10³) = **7** (new datum: 25, 121, 169, 437, 551, 667, 721),
A(10⁴) = 28, A(10⁵) = 60; new members [10⁴,10⁵) = 32, first 12 identical to receipt;
max witness 225 (u = 81469), (n+1)² < 10⁵ for all witnesses; witness histogram matches
receipt (n=9:3, n=16:6, n=18:19, n=23:2).

**Law hunt (independent methods):**
- **Sharp window:** 0 violations over all counted u < 10⁵; equality cases **exactly**
  (25,4) and (169,12). Tightness verified: 4!+1 = 25 = (4+1)²; 12!+1 = 479001601 =
  169 × **2834329** (docstring said 2834321 — see §4). Wilson-channel confirmed:
  4! ≡ −1 mod 25, 12! ≡ −1 mod 169, and 563² | 562!+1 with (316969, 562) ∈ W131
  (the next equality case, beyond 10⁵, present in the kernel table ✓).
- **Ratio law:** frozen statement is `u ≥ 2` (no primality hypothesis) — tested on
  **734 genuine two-witness pairs** across 224 multi-witness u ∈ [2,2500) (e.g. 7=[3,6],
  11=[5,10], 19=[9,18], 23=[14,18,22], 59=[15,40,43,58]): **0 violations** of u ∣ Q−1.
- **Gap-3:** 0 violations on composites; **every composite u < 10⁵ has at most one
  in-window witness** (0 multi-witness composites). Note: gap < 3 DOES occur for
  primes — 61 = [8,16,**18**,60] and 71 = [7,**9**,...,**63**,70] — so the
  composite-only hypothesis of `erdos1073_gap3` is **mathematically necessary**, and the
  frozen statement scopes it correctly (over-claiming ∀u would be FALSE).
- **Portrait / front master:** 0 violations; every prime divisor p of every counted u
  lies in (n, 10⁵); (n+1)² < 10⁵ for all witnesses. Saturation: 0 witnesses at
  n ≥ P(u) in the unpruned n ≤ 360 scan.

## §3 LEAN AUDIT

- **Smuggles:** `rg` for `sorry|admit|native_decide|axiom|unsafe|partial` over the front
  file: **zero** (`by decide` in `erdos1073_sharp_tight` is kernel-evaluation on closed
  numerals — legitimate; the two equalities are `rfl`, the two divisibilities `decide`).
- **Imports:** `Arsenal.ErdosTernary2.Basic`, `Arsenal.CardinalWorlds`,
  `Arsenal.CardinalWorldsV2` all exist in the repo Arsenal ✓ (import surface identical
  to the CI-green kernel).
- **Vocabulary:** every non-kernel-trivial move is verbatim kernel idiom — kernel line
  215 `Nat.le_of_dvd (by norm_num) (…)` == front line 135; kernel lines 227/280/335/611
  `Nat.le_of_dvd (by omega) …` == front lines 191/287/323/355; `Nat.minFac_prime
  (by omega)` / `Nat.minFac_dvd` / `Nat.mul_le_mul (by omega) (by omega)` (kernel
  593–614) == the front's sharp-window proof body. The kernel computed (n+1)² ≤ u
  internally and froze only n² < u — the front's sharpening claim is accurate.
- **Statement fidelity:** `erdos1073_S110_front` freezes the parent ask's unbounded
  ∃n into the sharp window `(n+1)² < x` for every composite u < x with 4 ≤ u, ¬Prime,
  witness n ≥ 1 (n = 0 is vacuous for composites since 0!+1 = 2) — faithful.
  `erdos1073_sharp_window` / `erdos1073_gap3` correctly require ¬ u.Prime (necessity
  established empirically in §2: Wilson witnesses n = p−1 violate the sharp window,
  and 61/71 violate gap-3 — both laws would be FALSE stated for all u). Ratio law
  correctly has no primality hypothesis. Proofs re-derived by hand line-by-line:
  `dvd_sub_own`, `fact_mul_quot`, `prime_dvd_fact`, `window`, `cofactor_two`, sharp
  window, ratio, gap-1/gap-2 dichotomy, portrait, front master, complete conjunction —
  all sound; gap-2 case closes via sharp window at n₂: (n₁+3)² ≤ u ≤ (n₁+2)(n₁+1)−1,
  contradiction since (n₁+3)² − (n₁+2)(n₁+1) = 3n₁+7 > 0.

## §4 CRACKS FOUND

1. **[CRACK-1, cosmetic, REPAIRED]** `Erdos1073Front.lean` docstring of
   `erdos1073_sharp_tight` claimed 12! + 1 = 169 · **2834321** — arithmetic typo.
   Correct cofactor: **2834329** (169 × 2834329 = 479001601 = 12! + 1, verified).
   Comment-only: the frozen statement is `by decide`/`rfl` and unaffected. Repaired
   in place this volley.

No mathematical cracks. No rigged battery checks (battery code audited: verdict flag
covers all claimed checks; C2's guard clause is redundant but harmless — every fake
pair still dies at the `okB`/uniqueness test).

## §5 HARDENING NOTES (attacker → next volley)

- Keep the composite-only scoping prominent in prose: sharp-window and gap-3 are
  FALSE for primes (61/71 counterexamples above) — a sloppy generalization would RED.
- The equality channel extends beyond 10⁵: (316969, 562) = (563², 562) is in W131;
  the "equality = Wilson-prime squares" law (p² | (p−1)!+1) is now machine-checkable
  for p ∈ {5, 13, 563} and is the natural next tightness theorem to freeze.
- A(10³) = 7 now banked (doubter datum); A(10⁵) = 60 independently confirmed by
  two non-battery enumerations.
- The asymptotic law A(x) ≤ x^{o(1)} remains OPEN — correctly declared as the
  remaining component; nothing here over-claims it.

## §6 FILES

- `doubter1073.py` — the doubter's independent dual-method + brute audit script.
- `doubter1073receipt.txt` — its GREEN receipt (ALL GREEN, 2.1 s).
- `Erdos1073Front.lean` — docstring cofactor repaired (2834321 → 2834329).
