/-
FULL-ASSAULT S110 · A-18 ATTACKER DELIVERABLE · Erdős #107 (Happy Ending,
OFFICIAL DeepMind variant, lane-19). THE UNIVERSAL UNCONDITIONAL LAYER P18.

Import base: the lane's comparator-validated kernel `DM107_Proof_B.lean`
(branch campaign, problem107-happy-ending), which carries the OFFICIAL
definitions `cardSet` / `f` VERBATIM and the banked universal upper bound

    theorem ersz_upper : ∀ n ≥ 3, f n ≤ Nat.choose (2 * n - 4) (n - 2) + 1

together with `nonempty_cardSet_all : ∀ n, (cardSet n).Nonempty` and the full
cups/caps machinery (port of InductiveKCupKCapConvexityAndKKSWedgePentagon
Forcing107.lean). This file sits BESIDE that kernel for CI pairing (single
import, no other dependency; NEVER compiled locally — CI-only, campaign law).

THE EXTENSION (all statements over the official `f`, all quantifiers
unconditional, ZERO SORRY; arithmetic helpers are self-proved in-frame so the
laws rest on nothing unproven):

  LAW 1  P18_upper_closed  : ∀ n ≥ 3, f n ≤ 2 ^ (2 * n - 4) + 1
         — the closed-form exponential universal upper law (composes the
           banked ersz_upper with the row bound choose a b ≤ 2 ^ a).
  LAW 2  P18_floor         : ∀ n ≥ 3, 3 ≤ f n
         — the universal floor law (cardSet n lives above 2; proved by the
           official ≤-2-point-set instantiation idiom, verbatim port).
  LAW 3  P18_pascal_halving: ∀ n ≥ 3, choose (2n-4) (n-2) = 2 * choose (2n-5) (n-2)
         — Pascal + symmetry: the banked threshold factors EXACTLY into
           twice the Tóth–Valtr threshold (2n-5 choose n-2).
  LAW 4  P18_halving_identity : ∀ n ≥ 3, choose(2n-4)(n-2) + 1 + 1 = 2*(choose(2n-5)(n-2)+1)
         — the vendored `erdosSzekeresUpper + 1 = 2 * tothValtrUpper` identity,
           re-proved in-frame from LAW 3.
  LAW 5  P18_upper_halved : ∀ n ≥ 3, f n ≤ 2 * choose (2 * n - 5) (n - 2) + 1
         — the halved-bound form of the banked universal law.
  LAW 6  P18_sandwich      : ∀ n ≥ 3, 3 ≤ f n ∧ f n ≤ 2 ^ (2 * n - 4) + 1
         — the composed HEADLINE: the universal two-sided bracket over the
           official f, same-breath derivation (LAW 2 + LAW 1).

SEAM RECORD (honest ledger — never dress partial as complete; see
P18_honest_scope): NOT claimed here: the ES-1960 doubling lower side
(2^(n-2)+1 ≤ f n ∀ n); the Tóth–Valtr halved threshold itself
(f n ≤ (2n-5 choose n-2) + 1 — needs the cup–cap gluing lemma, present
NOWHERE in the lane or the vendored corpus, which only carries the asymmetric
reduction `tothValtr_asymmetric_cup_cap`); the asymptotic su_bound /
hmpt_bound (Suk); the exact value f 5 = 9 (the KKS 9-point forcing exists in
the vendored corpus only as the conditional `kks_nine_point_pentagon_
reduction`); and the open core `erdos_107 : ∀ n ≥ 3, f n = 2^(n-2)+1`.

Mathlib-name checkpoint for CI (all standard): Nat.choose_zero_right,
Nat.choose_self, Nat.choose_succ_succ, Nat.choose_symm, lt_or_ge, le_csInf.
-/

import DM107_Proof_B

open Filter
open EuclideanGeometry

namespace Erdos107

/-! ## Section 0: self-proved arithmetic helpers -/

private theorem P18_two_pow_succ (a : ℕ) : 2 ^ (a + 1) = 2 ^ a + 2 ^ a := by
  rw [pow_succ, mul_two]

private theorem P18_one_le_two_pow (a : ℕ) : 1 ≤ 2 ^ a := by
  induction a with
  | zero => decide
  | succ a ih => rw [P18_two_pow_succ]; omega

/-- Row bound: every binomial coefficient is at most its full row weight.
Proved in-frame by induction on the upper index (base `choose 0 0 = 1`, step
by `Nat.choose_succ_succ`), so LAW 1 rests on no unproven external lemma. -/
private theorem P18_choose_le_two_pow : ∀ a b : ℕ, b ≤ a → a.choose b ≤ 2 ^ a := by
  intro a
  induction a with
  | zero =>
    intro b hb
    have h0 : b = 0 := by omega
    subst h0
    have h1 : Nat.choose 0 0 = 1 := Nat.choose_zero_right 0
    omega
  | succ a ih =>
    intro b hb
    rcases b with _ | b
    · have h1 : Nat.choose (a + 1) 0 = 1 := Nat.choose_zero_right (a + 1)
      have h2 := P18_two_pow_succ a
      have h3 := P18_one_le_two_pow a
      omega
    · rcases lt_or_ge b a with h | h
      · have hrec := Nat.choose_succ_succ a b
        have h1 := ih b (by omega)
        have h2 := ih (b + 1) (by omega)
        have h3 := P18_two_pow_succ a
        omega
      · have hba : b = a := by omega
        subst hba
        have h1 : Nat.choose (a + 1) (a + 1) = 1 := Nat.choose_self (a + 1)
        have h2 := P18_one_le_two_pow (a + 1)
        omega

/-! ## LAW 1: the universal closed-form exponential upper law. -/

theorem P18_upper_closed : ∀ n ≥ 3, f n ≤ 2 ^ (2 * n - 4) + 1 := by
  intro n hn
  have hbank := ersz_upper n hn
  have hrow : (2 * n - 4).choose (n - 2) ≤ 2 ^ (2 * n - 4) :=
    P18_choose_le_two_pow (2 * n - 4) (n - 2) (by omega)
  omega

/-! ## LAW 2: the universal floor law (the official ≤-2-point-set idiom). -/

theorem P18_floor : ∀ n ≥ 3, 3 ≤ f n := by
  intro n hn
  obtain ⟨N₀, hN₀⟩ := nonempty_cardSet_all n
  apply le_csInf ⟨N₀, hN₀⟩
  intro N hN
  by_cases h3 : 3 ≤ N
  · exact h3
  · have hN2 : N ≤ 2 := by omega
    have hlt : N < 3 := by omega
    let g : ℕ → ℝ² := fun i => EuclideanSpace.single 0 (i : ℝ)
    let pts : Finset ℝ² := (Finset.range N).image g
    have hinj : Function.Injective g := fun i j hij => by
      have := congrArg (fun v : ℝ² => v 0) hij; simpa [g] using this
    have hpts_card : pts.card = N := by
      simp [pts, Finset.card_image_of_injOn hinj.injOn]
    have hnontri : NonTrilinear (pts : Set ℝ²) := by
      apply Set.triplewise_of_encard_lt
      rw [Set.encard_coe_eq_coe_finsetCard, hpts_card]
      exact_mod_cast hlt
    obtain ⟨S, hScard, hSsub, _⟩ := hN pts hpts_card hnontri
    have hle : S.card ≤ pts.card := Finset.card_le_card (by exact_mod_cast hSsub)
    omega

/-! ## LAW 3 + LAW 4: the Pascal halving seam (Tóth–Valtr threshold). -/

theorem P18_pascal_halving : ∀ n ≥ 3,
    Nat.choose (2 * n - 4) (n - 2) = 2 * Nat.choose (2 * n - 5) (n - 2) := by
  intro n hn
  have hrec := Nat.choose_succ_succ (2 * n - 5) (n - 3)
  have hsymm := Nat.choose_symm (show n - 2 ≤ 2 * n - 5 by omega)
  have hsub : 2 * n - 5 - (n - 2) = n - 3 := by omega
  rw [hsub] at hsymm
  have hnorm1 : 2 * n - 5 + 1 = 2 * n - 4 := by omega
  have hnorm2 : n - 3 + 1 = n - 2 := by omega
  rw [hnorm1, hnorm2] at hrec
  omega

theorem P18_halving_identity : ∀ n ≥ 3,
    Nat.choose (2 * n - 4) (n - 2) + 1 + 1
      = 2 * (Nat.choose (2 * n - 5) (n - 2) + 1) := by
  intro n hn
  have h := P18_pascal_halving n hn
  omega

/-! ## LAW 5: the halved universal upper law. -/

theorem P18_upper_halved : ∀ n ≥ 3,
    f n ≤ 2 * Nat.choose (2 * n - 5) (n - 2) + 1 := by
  intro n hn
  have hbank := ersz_upper n hn
  have hhalv := P18_pascal_halving n hn
  omega

/-! ## LAW 6: the composed HEADLINE sandwich law. -/

theorem P18_sandwich : ∀ n ≥ 3, 3 ≤ f n ∧ f n ≤ 2 ^ (2 * n - 4) + 1 := by
  intro n hn
  exact ⟨P18_floor n hn, P18_upper_closed n hn⟩

/-! ## The honest scope marker (campaign law: never dress partial as complete). -/

/-- Claimed: ONLY the six universal unconditional laws above, over the official
`f`. NOT claimed: the ES-1960 lower side 2^(n-2)+1 ≤ f n ∀ n; the Tóth–Valtr
halved threshold f n ≤ (2n-5 choose n-2) + 1 (gluing lemma absent from lane
and vendor); su_bound / hmpt_bound; the exact value f 5 = 9 (KKS forcing is
conditional in the vendored corpus); the open core erdos_107. -/
theorem P18_honest_scope : True := trivial

#print axioms Erdos107.P18_upper_closed
#print axioms Erdos107.P18_floor
#print axioms Erdos107.P18_pascal_halving
#print axioms Erdos107.P18_halving_identity
#print axioms Erdos107.P18_upper_halved
#print axioms Erdos107.P18_sandwich

end Erdos107
