# FULL ASSAULT S110 — Task B-14 — DOUBTER — ERDŐS #1108 (square-root spine layer)

**Role:** DOUBTER (adversarial auditor), WAVE-1 audit of A-14 (`ATTACKER.md`,
`Erdos1108Spine.lean`, `battery_p14.py`, `receipts/`). Arsenal base:
`/home/z/my-project/erdos-weak-problems` (campaign branch).

## VERDICT: [GREEN] — zero cracks. Battery reproduced exactly; census
confirmed by a fully independent algorithm; all six spine laws hold on and
beyond the attacker's tested domain. No repair required.

## 1. Independent re-run (battery_p14.py)
* `python3 battery_p14.py` → EXIT 0, `VERDICT: PASS — ZERO FAILURES`,
  elapsed 56.1s (receipt 57.1s — same machine class).
* `diff receipts/battery_receipt.txt` vs re-run: **only line 54 (elapsed)
  differs.** Census-24/25/26 hit lists identical (15/15/15 squares, same
  subsets, same j₀/v₂(C)/s₂(j₀) readings). Counts reproduce exactly:
  legendre=3000, random lists=200,000, exhaustive families=12,286
  ({1..13} ∪ {0..12}), squares seen=41, random squares=1910. Sample total
  215,286 ≥ the claimed 212k+. Seed 1108 ⇒ deterministic; no flakiness.

## 2. Crack hunt — independent method (doubter_p14.py)
Method: **meet-in-the-middle** census — bottom {1..13} × top {14..N},
isqrt-stepping + value→mask dicts with collision asserts. Zero algorithmic
overlap with the attacker's gray-code XOR streaming.
* **CENSUS-20..26:** exactly **15 squares at every N**; the banked 15
  (values AND subsets) reproduced **exactly**; max-element set
  [1,3,4,5,6,7,8,9,10,15]; zero new max ∈ [16,26]. Claim CONFIRMED.
* **HARDENING BONUS:** N=27 and N=28 also give exactly the same 15 —
  census-28 ("zero new max ∈ [16,28]") holds; free extension for the next
  volley (1.7 s of compute).
* **SQUARE-ROOT SPINE LAW** s₂(j₀)+2·v₂(r)=2j₀+v₂(C): exact on all 15
  squares × 9 N-values and on all 72 squares arising in 30,000 adversarial
  lists (elements 0..80, repeats) — zero failures.
* **k-ROOT SPINE LAW:** verified on every kth-power hit (k=2..5).
* **CASCADE SQUARE CLASSIFICATION (iff, both directions):** lhs = rhs on
  every census hit, 20,000 random subsets of {1..26}, and 30,000
  adversarial lists over 0..80 with repeats (beyond the battery's 0..33
  domain) — zero disagreements. Hand proof of the iff: valid e satisfy
  e ≡ v₂(C) (mod 2), so Λ+e even ⟺ Λ+v₂(C) even; ⟸ via Σ = 2^{Λ+e}·u² =
  (2^m·u)². The Lean statement is a true iff, not a smuggled one-sider.
* **OCCUPANCY LAW** C(S) ≡ |S ∩ P_{j₀}| (mod 2): holds everywhere; the only
  two j₀>0 squares (144=[4,5], 5184=[4,5,7]) confirmed j₀=2, s₂(j₀)=1,
  FULL bottom pair; the other 13 all have j₀=0.
* **Full cascade law** v₂(Σ)=Λ(j₀)+v₂(C(S)): re-verified on every sample.
* Subset-sum uniqueness (factorial 0/1-digit argument) empirically holds —
  no collisions in any half-dict; census counts are subset counts.
* Fresh Legendre/Λ identities (400/200 values): zero failures.

## 3. Lean audit (Erdos1108Spine.lean)
* 310 lines, 21 theorems, `import SubsetKernelLaw` only (core-only),
  namespace `Erdos1108Spine` — matches ATTACKER.md exactly.
* Smuggle scan (sorry|admit|native_decide|axiom|Classical|unsafe|elab):
  **zero tactic-level hits**; the only matches are prose ("zero sorry",
  header line 14). Receipt `lean_receipt.txt` claim confirmed.
* The two `decide` uses (inst_spine_123, `[1,2,3] ≠ []`) are decidable Nat
  facts — no `native_decide`, no proof smuggling.
* Statement fidelity: root_spine / root_spine_k / square_channel /
  k_channel / root_level / cascade_square_iff (iff, both directions) /
  erdos1108_spine_complete (six-fold ∀ conjunction) match the ATTACKER.md
  claims verbatim; every one of the 21 statements is mathematically true.
* Kernel dependency is real: full_cascade_v2, legendre_lam_add, v2_mul,
  v2_succ, v2_odd, v2_one, skl_one_le_mul, sumFacts_pos, pow_dvd_sumFacts,
  pair_level_ge, pow_two_dvd_of_v2_ge, eq_mul_div, one_le_two_pow and defs
  v2/s2/Lam/botPair/cascadeC/sumFacts all exist in SubsetKernelLaw.lean with
  semantics identical to the battery's python (v2 0=0; botPair = min a/2;
  cascadeC = Σ/2^Λ(j₀); Λ j = v₂((2j)!)). No phantom lemmas.
* CI copy at `erdos-weak-problems/problem1108-subset-kernel/Erdos1108Spine.lean`
  is byte-IDENTICAL to the published copy (diff clean).

## 4. Hardening notes for the next volley
1. Bank census-28: the identical 15 squares persist through N=28 (doubter
   MITM, receipts/doubter_receipt.txt).
2. The iff classification survives elements up to 80 with repeats — safe
   to lean on beyond the battery's 0..33 domain.
3. Disclosed seams stand as declared: occupancy-parity and k-classification
   remain battery-minted/Lean-queued (kernel has pair_flat/pair_jump ready
   for the even-sum list induction); the finiteness asks themselves stay
   open. No overclaim detected in ATTACKER.md.
4. Auditor's own tooling note: first doubter run crashed on an auditor-side
   IndexError (factorial table too short); fixed; target artifacts were
   never at fault.

## Files
* `doubter_p14.py` — independent MITM auditor (this audit).
* `receipts/doubter_receipt.txt` — its receipt (PASS — ZERO FAILURES, 1.7s).
* `DOUBTER.md` — this verdict.
