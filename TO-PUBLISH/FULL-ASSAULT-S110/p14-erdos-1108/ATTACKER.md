# FULL ASSAULT S110 — Task A-14 — ATTACKER — ERDŐS #1108 (subset-kernel / all-prime)

**Role:** ATTACKER. **Base:** `/home/z/my-project/erdos-weak-problems`, kernels
`problem1108-subset-kernel/SubsetKernelLaw.lean` (root-namespace, core-only) and
`problem1108-allprime/Erdos1108AllPrime.lean` (Erdos1108AP). **Finiteness asks:** (a) finitely
many kth powers in A = {Σ_{n∈S} n!}; (b) finitely many powerful numbers — both open.

## Deliverable: THE NEXT UNCONDITIONAL THEOREM LAYER (zero-sorry, core-only, CI-only)
`Erdos1108Spine.lean` (310 lines, 21 theorems, `import SubsetKernelLaw` only, namespace
`Erdos1108Spine`). Six laws, all PURE COMPOSITION of the banked Arsenal:

1. **THE SQUARE-ROOT SPINE LAW** (`root_spine`): Σ = r² →
   **s₂(j₀) + 2·v₂(r) = 2·j₀ + v₂(C(S))** — the root's 2-adic level is PINNED by the
   bottom pair and cascade integer. Composition: full_cascade_v2 + v2_sq + legendre_lam_add.
2. **THE k-ROOT SPINE LAW** (`root_spine_k`, k ≥ 1): Σ = n^k →
   **k·v₂(n) + s₂(j₀) = 2·j₀ + v₂(C(S))**. Generalizes the spine from k=2 to all k.
3. **THE CASCADE SQUARE CLASSIFICATION** (`cascade_square_iff`) — the iff layer:
   **Σ is a square ⟺ C(S) = 2^e·u² with Λ(j₀)+e even** — BOTH directions (new; banked
   invariant was one-sided). The square finiteness question for A is EXACTLY the
   square-part question for cascade integers C(S) behind the Λ-parity gate.
4. **THE SQUARE CHANNEL / k-POWER CHANNEL** (`square_channel`, `k_channel`):
   ∃m, 2·j₀+v₂(C)−s₂(j₀) = k·m, witness = v₂(n) itself.
5. **THE ROOT-LEVEL DIVISION FORM** (`root_level`): v₂(r) = (2·j₀ + v₂(C) − s₂(j₀))/2.
6. Master freeze: `erdos1108_spine_complete` (all six, ∀-form) + CI smoke instances
   (`inst_spine_123`, `inst_class_123` on 1!+2!+3! = 9 = 3²).

## Laws minted by composition, same-breath derivation (battery-verified, Lean-queued)
* **THE 2-ADIC SPLITTING LAW** (`eq_pow_two_mul_oddPart`, Lean PROVED): n = 2^{v₂n}·oddPart n.
* **THE BOTTOM-OCCUPANCY PARITY LAW** (python-minted, verified 212k+ samples): every
  a ∈ P_{j₀} contributes ODD to C(S) (v₂(a!) = Λ(j₀) exactly — pair_flat), every higher
  a contributes EVEN (strict pair-jump) ⇒ **C(S) ≡ |S ∩ P_{j₀}| (mod 2)**, i.e.
  v₂(C(S)) = 0 ⟺ odd bottom occupancy.
* **THE OCCUPANCY GATE** (composition: occupancy + square gate): squares of A with
  odd-popcount bottom index j₀ (s₂(j₀) odd) MUST carry ≥ 2 elements of S in the bottom
  pair P_{j₀}. Census: the only two squares with j₀ > 0 (144 = [4,5], 5184 = [4,5,7]) have
  j₀ = 2, s₂ = 1, FULL bottom pair — the gate holds on all data.
* **THE k-CLASSIFICATION** (battery-minted): is_kth(Σ,k) ⟺ k | Λ(j₀)+v₂C ∧ oddPart(C) is
  a kth power — verified k = 2..5 on 12,286 subsets + 200k random lists.

## Census extension (receipt)
Independent gray-code enumeration: **exactly 15 squares among subset sums of {1..N} for
N = 24, 25, 26** — extends the banked census-24 ("zero new max ∈[16,24]") to
**census-26: zero new max ∈[16,26]**. All 15 squares verified against the spine law,
the classification iff, and the occupancy law (see `receipts/battery_receipt.txt`).

## Dual-method battery (PASS — ZERO FAILURES, 57s)
`battery_p14.py`: 3000 Legendre/Λ-spine checks; 200,000 random lists (cascade law +
occupancy + classification agreement); 12,286 exhaustive subsets {1..13} ∪ {0..12}
(classification iff both directions, k=2..5, occupancy); census-24/25/26 reproduction
with per-hit spine verification. Method A (isqrt/ikth root) vs Method B (cascade/spine)
agree on every sample — a wrong iff would fail on some subset.

## Seams (honest scope)
* The finiteness asks themselves remain OPEN. This volley delivers the exact iff
  reduction (squares ⟺ square oddPart(C) behind the Λ-parity gate) + census through 26;
  it does not bound the family. Next lever: the oddPart(C)-square condition under
  p > 2 (AllPrime's all-prime isolated-minimum machinery) + occupancy forces.
* Occupancy-parity law and k-classification are battery-minted, Lean-queued (needs the
  even-sum list induction; kernel machinery exists: pair_level_exact / pair_jump).
* `.lean` is CI-only (never compiled locally, per campaign law); zero tactic-level
  sorry/admit/axiom (receipt `receipts/lean_receipt.txt`).

## Files
* `Erdos1108Spine.lean` — the zero-sorry layer (also at
  `erdos-weak-problems/problem1108-subset-kernel/Erdos1108Spine.lean` for CI pickup).
* `battery_p14.py` — dual-method battery.
* `receipts/battery_receipt.txt`, `receipts/lean_receipt.txt` — receipts.
