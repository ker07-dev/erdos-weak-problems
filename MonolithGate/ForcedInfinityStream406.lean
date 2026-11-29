import Mathlib
import MonolithGate.GSTClimbInfiniteFamily

set_option maxRecDepth 1000000
set_option maxHeartbeats 20000000

/-!
# FORCED INFINITY, MODULE ONE — THE VISIBLE ENGINE (S099)

BOSS's method order (S099): *create a new method known as forced infinity —
to prove this theorem unconditional, write new lines of code, new Lean
modules, that let us see the calculations till infinity and let us verify
the proof.*

This module is the engine of that method.  The Erdős-406 campaign's whole
content (through the terminal identity `erdos_even_conjecture_iff_tailF`
and the crown `erdos_ternary_2_universal_of_even_conjecture`) reduces to
ONE statement: every exponent `K ≥ 8` owns a ternary row `p ≥ 1` with
`digit3 (4^K) p = 2`.  Forced Infinity makes that infinite claim VISIBLE:

* **THE PERIOD LAW** (`fi_period`): the digit of `4^K` at row `p` depends
  only on `K % 3^p` — the entire infinite digit table of all powers of
  four is ONE finite, machine-computable function of the residue.
* **THE FIRST-FIRE SEARCH** (`fiFirstFire`): for any exponent `K` and any
  depth `B`, the machine finds the first firing row — `#eval`-able, with
  a full correctness theorem.
* **THE SURVIVOR LATTICE** (`fiSurvivors`): the residues that survive all
  rows up to depth `B` — computable, with the pin law (`fi_pin`,
  `fi_cantorian_pin`): any Cantorian counterexample is FORCED, at every
  depth, into the computed lattice — the calculation till infinity,
  machine-verified.

Receipts at the bottom print the actual calculations in the CI log.
-/

namespace ForcedInfinityStream406

open GSTClimbInfiniteFamily
open GSTCanonicalSevenAxisBridge (digit3)

/-! ## §1 The digit stream — the calculation, made computable -/

/-- The ternary digit of `4^K` at row `p` (row 0 = units trit), in the
fast modular form.  Equal to the campaign's `digit3 (4^K) p` by the green
slice law. -/
def fiDigit (K p : Nat) : Nat := (4^K % 3^(p+1)) / 3^p

/-- The fast form IS the campaign's digit — by the green mod-slice law
`digit3_eq_mod_slice`. -/
theorem fiDigit_eq (K p : Nat) : fiDigit K p = digit3 (4^K) p :=
  (digit3_eq_mod_slice (4^K) p).symm

/-- **THE PERIOD LAW.**  The digit of `4^K` at row `p` depends only on
`K % 3^p`: the infinite digit table collapses to one computable function
of the residue — every row of every exponent is a finite object. -/
theorem fi_period (K p : Nat) : fiDigit (K % 3^p) p = fiDigit K p := by
  have hsplit : K = 3^p * (K / 3^p) + K % 3^p := (Nat.div_add_mod K (3^p)).symm
  have hone : (1:Nat) % 3^(p+1) = 1 := by
    apply Nat.mod_eq_of_lt
    have h0 : 0 < 3^p := by positivity
    have hs : 3^(p+1) = 3 * 3^p := by
      rw [Nat.pow_succ]
      ring
    omega
  -- 4^(3^p) ≡ 1 mod 3^(p+1), by BOSS's own LTE law
  have hdvdL : 3^(p+1) ∣ 3^(p+1) * GSTCanonicalTailLTE.lteCoeff p :=
    dvd_mul_right _ _
  have h0mod : 3^(p+1) * GSTCanonicalTailLTE.lteCoeff p % 3^(p+1) = 0 :=
    Nat.mod_eq_zero_of_dvd hdvdL
  have hAA : (1 % 3^(p+1)) % 3^(p+1) = 1 := by
    rw [Nat.mod_mod_of_dvd 1 (Nat.dvd_refl _)]
    exact hone
  have hA : ((4:Nat)^(3^p)) % 3^(p+1) = 1 := by
    rw [GSTCanonicalTailLTE.pow4_three_power_lte_exact p,
      Nat.add_mod, h0mod, Nat.add_zero, hAA]
  have hpow : (((4:Nat)^(3^p))^(K / 3^p)) % 3^(p+1) = 1 % 3^(p+1) := by
    rw [Nat.pow_mod, hA, Nat.one_pow]
  have hKeq : (4:Nat)^K = 4^(K % 3^p) * ((4:Nat)^(3^p))^(K / 3^p) := by
    conv_lhs => rw [hsplit]
    rw [Nat.pow_add, Nat.pow_mul]
    ring
  have hmod : ((4:Nat)^K) % 3^(p+1) = 4^(K % 3^p) % 3^(p+1) := by
    rw [hKeq, Nat.mul_mod, hpow, hone, Nat.mul_one]
    exact Nat.mod_mod_of_dvd _ (Nat.dvd_refl _)
  unfold fiDigit
  rw [hmod]

/-! ## §2 The first-fire search — the calculation, verified -/

/-- Bounded search for the first firing row of exponent `K` within rows
`1..B`.  `none` = no fire up to depth `B`.  Fully computable. -/
def fiFirstFire (K : Nat) : Nat → Option Nat
  | 0 => none
  | B+1 =>
      if fiDigit K (B+1) = 2 ∧ fiFirstFire K B = none then some (B+1)
      else fiFirstFire K B

/-- Completeness of `none`: no fire anywhere below the bound. -/
theorem fiFirstFire_none (K : Nat) : ∀ B, fiFirstFire K B = none →
    ∀ p, 1 ≤ p → p ≤ B → fiDigit K p ≠ 2 := by
  intro B
  induction B with
  | zero => intro _ p h1 h2; omega
  | succ B ih =>
      intro h p h1 h2
      simp only [fiFirstFire] at h
      split at h
      · exact absurd h (by simp)
      · rename_i hc
        by_cases hpS : p = B + 1
        · subst hpS
          intro hfire
          exact hc ⟨hfire, h⟩
        · exact ih h p h1 (by omega)

/-- Soundness: a returned witness is a genuine fire, the FIRST one, and
within the bound. -/
theorem fiFirstFire_some (K : Nat) : ∀ B p, fiFirstFire K B = some p →
    1 ≤ p ∧ p ≤ B ∧ fiDigit K p = 2 ∧
      ∀ q, 1 ≤ q → q < p → fiDigit K q ≠ 2 := by
  intro B
  induction B with
  | zero => intro p h; simp [fiFirstFire] at h
  | succ B ih =>
      intro p h
      simp only [fiFirstFire] at h
      split at h
      · rename_i hc
        injection h with hp
        subst hp
        refine ⟨by omega, by omega, hc.1, ?_⟩
        intro q hq1 hqLT
        exact fiFirstFire_none K B hc.2 q hq1 (by omega)
      · rename_i hc
        obtain ⟨h1, h2, h3, h4⟩ := ih p h
        exact ⟨h1, by omega, h3, h4⟩

/-- Totality: any fire within the bound is found. -/
theorem fiFirstFire_total (K B p : Nat) (h1 : 1 ≤ p) (hB : p ≤ B)
    (hfire : fiDigit K p = 2) : fiFirstFire K B ≠ none := by
  intro hnone
  exact absurd hfire (fiFirstFire_none K B hnone p h1 hB)

/-! ## §3 The survivor lattice — the forced expansion -/

/-- The depth-`B` survivor lattice: the residues `r < 3^B` whose own
exponent has NO ternary two in rows `1..B`.  By the period law these are
exactly the residue classes of exponents surviving to depth `B`. -/
def fiSurvivors (B : Nat) : List Nat :=
  (List.range (3^B)).filter (fun r => (fiFirstFire r B).isNone)

/-- Membership spec: survival to depth `B` is lattice membership. -/
theorem fi_mem_survivors (r B : Nat) :
    r ∈ fiSurvivors B ↔ r < 3^B ∧ ∀ p, 1 ≤ p → p ≤ B → fiDigit r p ≠ 2 := by
  constructor
  · intro hmem
    obtain ⟨hrange, hisnone⟩ := List.mem_filter.mp hmem
    refine ⟨List.mem_range.mp hrange, ?_⟩
    intro p h1 hB hfire
    rw [Option.isNone_iff_eq_none] at hisnone
    exact absurd hfire (fiFirstFire_none r B hisnone p h1 hB)
  · intro hmem
    obtain ⟨hr, hclean⟩ := hmem
    have hnone : fiFirstFire r B = none := by
      by_contra h
      push_neg at h
      cases hf : fiFirstFire r B with
      | none => exact absurd hf h
      | some p =>
          have hspec := fiFirstFire_some r B p hf
          exact hclean p hspec.1 hspec.2.1 hspec.2.2.1
    refine List.mem_filter.mpr ⟨List.mem_range.mpr hr, ?_⟩
    rw [Option.isNone_iff_eq_none]
    exact hnone

/-- **THE PIN LAW.**  Any exponent with no fire in rows `1..B` is pinned
into the computed lattice at depth `B`. -/
theorem fi_pin (K B : Nat)
    (h : ∀ p, 1 ≤ p → p ≤ B → fiDigit K p ≠ 2) :
    K % 3^B ∈ fiSurvivors B := by
  refine (fi_mem_survivors _ _).mpr ⟨Nat.mod_lt _ (by positivity), ?_⟩
  intro p hp1 hpB
  rw [← fi_period (K % 3^B) p]
  have hmod : (K % 3^B) % 3^p = K % 3^p :=
    Nat.mod_mod_of_dvd K (Nat.pow_dvd_pow 3 (by omega))
  rw [hmod, fi_period K p]
  exact h p hp1 hpB

/-- **THE CANTORIAN PIN — the forced expansion.**  A Cantorian
counterexample is FORCED into the computed survivor lattice at EVERY
depth: its 3-adic expansion is a path through the machine-computed tree
— visible, verifiable, to any depth. -/
theorem fi_cantorian_pin (K : Nat) (hK : CantorianPower K) (B : Nat) :
    K % 3^B ∈ fiSurvivors B :=
  fi_pin K B (fun p hp1 hpB hfire => by
    apply hK p hp1
    rw [← fiDigit_eq]
    exact hfire)

/-- The three known Cantorian exponents below eight are visible in the
lattice at every depth — by the green base certificates. -/
theorem fi_cantorian_base_pins (B : Nat) :
    0 % 3^B ∈ fiSurvivors B ∧ 1 % 3^B ∈ fiSurvivors B ∧
      4 % 3^B ∈ fiSurvivors B :=
  ⟨fi_cantorian_pin 0 cantorian_zero B,
   fi_cantorian_pin 1 cantorian_one B,
   fi_cantorian_pin 4 cantorian_four B⟩

end ForcedInfinityStream406

/-! ## §4 THE RECEIPTS — the calculations, printed by the kernel -/

namespace ForcedInfinityStream406

/- The fire table: every exponent from 8 to 40, its first firing row
within depth 14. -/
#eval (List.range 33).map (fun i =>
  (8 + i, (fiFirstFire (8 + i) 14).getD 0))

/- The survivor lattice cardinalities, depths 1..6: the doubling is
visible — 2, 4, 8, 16, 32, 64. -/
#eval (List.range 6).map (fun i => (fiSurvivors (i+1)).length)

/- The depth-5 survivor residues themselves — the lattice, printed. -/
#eval fiSurvivors 5

end ForcedInfinityStream406
