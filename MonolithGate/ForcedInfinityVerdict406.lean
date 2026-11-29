import Mathlib
import MonolithGate.GSTClimbInfiniteFamily
import MonolithGate.ForcedInfinityStream406
import MonolithGate.ForcedInfinityLattice406
import MonolithGate.GSTTailFProof

set_option maxRecDepth 1000000
set_option maxHeartbeats 20000000

/-!
# FORCED INFINITY, MODULE THREE — THE VERDICT SOCKET (S099)

The composition layer of the Forced Infinity method.

* **THE noTernaryTwo BRIDGE** (`noTernaryTwo_eq_false_of_fire`,
  `fire_of_noTernaryTwo_false`): a single ternary digit two in `4^K` and
  the failure of `noTernaryTwo (4^K)` are the same event, both
  directions.
* **THE UNION COVER** (`forced_infinity_cover`): the largest
  unconditional digit-two cover in the campaign, ONE theorem — every
  exponent `K ≥ 8` in the union of the green classes (the sheet family
  `K = 3^v * u` with `u ≡ 2 mod 3`, the dust cascade levels 1-3) owns
  its firing row.  Pure composition: `pair_law`, `dust_fire_row_two`,
  `dust_fire_row_three`, `dust_fire_row_four` — every input BOSS's own.
* **THE VERDICT SOCKET** (`forced_infinity_verdict`): the single
  digit-cover hypothesis, through the terminal identity chain, wears the
  whole Erdős-406 target: every `2^n` from nine onward fails
  `noTernaryTwo`.  One hypothesis in, the campaign's target out — the
  exact seam the Forced Infinity engine (Modules One and Two) computes.
-/

namespace ForcedInfinityVerdict406

open GSTClimbInfiniteFamily
open GSTCanonicalSevenAxisBridge (digit3)
open ForcedInfinityStream406
open ForcedInfinityLattice406

/-! ## §1 The noTernaryTwo bridge — one digit two is the whole event -/

/-- Converse of the green `noTernaryTwo_of_forall_digit`: a clean
verdict means every ternary digit is clean. -/
theorem forall_digit_of_noTernaryTwo (n : Nat)
    (h : noTernaryTwo n = true) :
    ∀ p : Nat, n / 3^p % 3 ≠ 2 := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
      intro p
      rw [noTernaryTwo.eq_def n] at h
      by_cases hn : n = 0
      · subst hn
        rw [Nat.zero_div]
        decide
      · rw [if_neg hn] at h
        by_cases h2 : n % 3 = 2
        · rw [if_pos h2] at h
          simp at h
        · rw [if_neg h2] at h
          rcases p with _ | p'
          · simpa using h2
          · have hrec := ih (n / 3)
              (Nat.div_lt_self (by omega) (by decide : 1 < 3)) h p'
            have hkey : n / 3 / 3^p' = n / 3^(p'+1) := by
              rw [Nat.div_div_eq_div_mul]
              rw [Nat.mul_comm 3 (3^p'), ← Nat.pow_succ]
            rwa [← hkey]

/-- A single ternary digit two forces the failure. -/
theorem noTernaryTwo_eq_false_of_fire (K p : Nat) (hp1 : 1 ≤ p)
    (hfire : digit3 (4^K) p = 2) : noTernaryTwo (4^K) = false := by
  by_contra hne
  have h : noTernaryTwo (4^K) = true := by
    cases hb : noTernaryTwo (4^K) with
    | false => exact absurd hb hne
    | true => exact hb
  have hall := forall_digit_of_noTernaryTwo (4^K) h
  have hraw : (4:Nat)^K / 3^p % 3 = 2 := hfire
  have := hall p
  rw [hraw] at this
  exact this rfl

/-- The failure forces a single ternary digit two (for powers of four:
row zero is clean, so the firing row is at least one). -/
theorem fire_of_noTernaryTwo_false (K : Nat)
    (h : noTernaryTwo (4^K) = false) :
    ∃ p, 1 ≤ p ∧ digit3 (4^K) p = 2 := by
  by_contra hclean
  push_neg at hclean
  have hall : ∀ p : Nat, (4:Nat)^K / 3^p % 3 ≠ 2 := by
    intro p
    rcases p with _ | p'
    · rw [Nat.pow_zero, Nat.div_one]
      have := pow4_mod3 K
      omega
    · exact hclean (p'+1) (by omega)
  have htrue := noTernaryTwo_of_forall_digit (4^K) hall
  rw [htrue] at h
  simp at h

/-! ## §2 THE UNION COVER — every green class, one theorem -/

/-- **THE FORCED INFINITY COVER.**  Every exponent `K ≥ 8` in the union
of the green classes owns its firing row — the sheet family (`K = 3^v·u`
with `v ≥ 1` and `u ≡ 2 mod 3`: rows `v+1`, by the pair law) and the
dust cascade (levels one through three: rows 2, 3, 4).  Unconditional;
every input theorem is BOSS's own, CI-green in the MonolithGate library. -/
theorem forced_infinity_cover (K : Nat)
    (hclass : (∃ v u : Nat, 1 ≤ v ∧ K = 3^v * u ∧ u % 3 = 2)
      ∨ K % 9 = 7
      ∨ K % 27 = 19 ∨ K % 27 = 22 ∨ K % 27 = 25
      ∨ K % 81 = 55 ∨ K % 81 = 58 ∨ K % 81 = 64
      ∨ K % 81 = 67 ∨ K % 81 = 73 ∨ K % 81 = 76) :
    ∃ p, 1 ≤ p ∧ digit3 (4^K) p = 2 := by
  rcases hclass with ⟨v, u, hv, hKu, hu⟩ | h9 | h27 | h27 | h27
    | h81 | h81 | h81 | h81 | h81 | h81
  · have hp := (pair_law K v u hv hKu).1
    rw [hu] at hp
    exact ⟨v + 1, by omega, hp⟩
  · exact ⟨2, by omega, dust_fire_row_two K h9⟩
  · exact ⟨3, by omega, dust_fire_row_three K (Or.inl h27)⟩
  · exact ⟨3, by omega, dust_fire_row_three K (Or.inr (Or.inl h27))⟩
  · exact ⟨3, by omega, dust_fire_row_three K (Or.inr (Or.inr (Or.inl h27)))⟩
  · exact ⟨4, by omega, dust_fire_row_four K (Or.inl h81)⟩
  · exact ⟨4, by omega, dust_fire_row_four K (Or.inr (Or.inl h81))⟩
  · exact ⟨4, by omega, dust_fire_row_four K (Or.inr (Or.inr (Or.inl h81)))⟩
  · exact ⟨4, by omega, dust_fire_row_four K (Or.inr (Or.inr (Or.inr (Or.inl h81))))⟩
  · exact ⟨4, by omega, dust_fire_row_four K (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl h81)))))⟩
  · exact ⟨4, by omega, dust_fire_row_four K (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl h81))))))⟩

/-- The covered-class verdict, unconditional: every covered exponent
`K ≥ 8` fails `noTernaryTwo` — the act holds on the whole union. -/
theorem forced_infinity_cover_verdict (K : Nat) (hK : 8 ≤ K)
    (hclass : (∃ v u : Nat, 1 ≤ v ∧ K = 3^v * u ∧ u % 3 = 2)
      ∨ K % 9 = 7
      ∨ K % 27 = 19 ∨ K % 27 = 22 ∨ K % 27 = 25
      ∨ K % 81 = 55 ∨ K % 81 = 58 ∨ K % 81 = 64
      ∨ K % 81 = 67 ∨ K % 81 = 73 ∨ K % 81 = 76) :
    noTernaryTwo (4^K) = false := by
  obtain ⟨p, hp1, hd2⟩ := forced_infinity_cover K hclass
  exact noTernaryTwo_eq_false_of_fire K p hp1 hd2

/-! ## §3 THE VERDICT SOCKET — one hypothesis, the whole target -/

/-- The digit-cover IS the even-exponent Erdős statement. -/
theorem forced_infinity_even_conjecture
    (hCover : ∀ K : Nat, 8 ≤ K → ∃ p, 1 ≤ p ∧ digit3 (4^K) p = 2) :
    ∀ K : Nat, 8 ≤ K → noTernaryTwo (4^K) = false := by
  intro K hK
  obtain ⟨p, hp1, hd2⟩ := hCover K hK
  exact noTernaryTwo_eq_false_of_fire K p hp1 hd2

/-- **THE FORCED INFINITY VERDICT.**  The single digit-cover hypothesis,
through BOSS's terminal identity and crown, wears the whole Erdős-406
target: every `2^n` from nine onward owns its ternary digit two.  This
is the socket the Forced Infinity engine computes — the campaign's
target reduced to one verifiable statement. -/
theorem forced_infinity_verdict
    (hCover : ∀ K : Nat, 8 ≤ K → ∃ p, 1 ≤ p ∧ digit3 (4^K) p = 2)
    (n : Nat) (hn : 9 ≤ n) :
    noTernaryTwo (2^n) = false :=
  erdos_ternary_2_universal_of_even_conjecture
    (forced_infinity_even_conjecture hCover) n hn

/-- The digit-cover delivers the second observer's input outright —
the mirror of `GSTTailFProof.hTailF`, zero additional content. -/
theorem forced_infinity_hTailF
    (hCover : ∀ K : Nat, 8 ≤ K → ∃ p, 1 ≤ p ∧ digit3 (4^K) p = 2) :
    GSTGraphV2OmegaWaveLaw.four_power_omega_shadow_wave_tailF := by
  intro K hK _hshadow
  obtain ⟨p, _hp1, hd2⟩ := hCover K (by omega)
  exact ⟨p, hd2⟩

/-! ## §4 The act, the Cantorian residual, the equivalence -/

/-- The digit-cover and the act are one object. -/
theorem forced_infinity_act_iff :
    (∀ K : Nat, 8 ≤ K → ∃ p, 1 ≤ p ∧ digit3 (4^K) p = 2)
      ↔ GSTTheAct.the_act := by
  constructor
  · intro hCover
    intro K hK
    exact forced_infinity_even_conjecture hCover K hK
  · intro hact K hK
    exact fire_of_noTernaryTwo_false K (hact K hK)

/-- The digit-cover and the absence of Cantorian exponents from eight
on are one object (through the green collapse). -/
theorem forced_infinity_no_cantorian_iff :
    (∀ K : Nat, 8 ≤ K → ∃ p, 1 ≤ p ∧ digit3 (4^K) p = 2)
      ↔ ¬ ∃ K : Nat, 8 ≤ K ∧ CantorianPower K :=
  forced_infinity_act_iff.trans the_act_iff_no_cantorian

end ForcedInfinityVerdict406

/-! ## §5 THE RECEIPTS — the axiom profile of the whole method -/

namespace ForcedInfinityVerdict406

#print axioms forall_digit_of_noTernaryTwo
#print axioms noTernaryTwo_eq_false_of_fire
#print axioms fire_of_noTernaryTwo_false
#print axioms forced_infinity_cover
#print axioms forced_infinity_cover_verdict
#print axioms forced_infinity_even_conjecture
#print axioms forced_infinity_verdict
#print axioms forced_infinity_hTailF
#print axioms forced_infinity_act_iff
#print axioms forced_infinity_no_cantorian_iff
#print axioms ForcedInfinityStream406.fi_period
#print axioms ForcedInfinityStream406.fi_cantorian_pin
#print axioms ForcedInfinityLattice406.fi_lift_digit
#print axioms ForcedInfinityLattice406.fi_two_lifts_of_survivor
#print axioms ForcedInfinityLattice406.fi_lift_filter_length

end ForcedInfinityVerdict406
