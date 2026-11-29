import Mathlib
import MonolithGate.GSTClimbInfiniteFamily
import MonolithGate.ForcedInfinityStream406

set_option maxRecDepth 1000000
set_option maxHeartbeats 20000000

/-!
# FORCED INFINITY, MODULE TWO — THE LATTICE LAW (S099)

The heart of the Forced Infinity method.  Module One made the infinite
calculation visible; this module proves its LAW.

* **THE LIFT-AFFINE LAW** (`fi_lift_digit`): for every base `B`, every
  residue `r` and every lift step `s`,
  `fiDigit (r + 3^B * s) (B+1) = (4^r / 3^(B+1) + s) % 3`.
  The next row's digit is AFFINE in the lift step with unit slope —
  composed from BOSS's own green machinery: the LTE law
  `pow4_three_power_lte_exact`, the binomial two-term law, the
  coefficient law `lteCoeff_mod3_one`, and `pow4_mod3`.
* **THE PERFECT-BINARY LAW** (`fi_two_lifts_of_survivor`): every
  surviving node has exactly two surviving lifts and one firing lift.
* **THE DOUBLING LATTICE** (`fi_survivor_count`): the survivor lattice
  has EXACTLY `2^B` nodes at depth `B` — the infinite calculation is a
  perfect binary tree, self-similar at every depth, forever.  This is
  the structure of "the calculation till infinity": it never thins, it
  never stops, and every Cantorian counterexample must ride one full
  path through it.
-/

namespace ForcedInfinityLattice406

open GSTClimbInfiniteFamily
open ForcedInfinityStream406

/-! ## §1 Stability of the lower rows under a lift -/

/-- Lifting `r` by `3^B * s` does not move any row at or below `B`: the
lower calculation is frozen under the lift (period law at each row). -/
theorem fi_lift_stable (B r s p : Nat) (hpB : p ≤ B) :
    fiDigit (r + 3^B * s) p = fiDigit r p := by
  rw [← fi_period (r + 3^B * s) p, ← fi_period r p]
  have hdvd : 3^p ∣ 3^B * s := by
    refine ⟨3^(B - p) * s, ?_⟩
    rw [Nat.mul_assoc, ← Nat.pow_add]
    congr 1
    omega
  have hmod : (r + 3^B * s) % 3^p = r % 3^p := by
    rw [Nat.add_mod, Nat.mod_eq_zero_of_dvd _ hdvd, Nat.zero_add]
  rw [hmod]

/-! ## §2 THE LIFT-AFFINE LAW — the law of the next row -/

/-- **THE LIFT-AFFINE LAW.**  The digit of the lifted exponent
`r + 3^B * s` at row `B+1` is `(4^r / 3^(B+1) + s) % 3` — affine in the
lift step `s` with unit slope.  Among the three lifts `s = 0, 1, 2`
exactly one fires its digit two: the engine of the doubling lattice. -/
theorem fi_lift_digit (B r s : Nat) :
    fiDigit (r + 3^B * s) (B + 1) = (4^r / 3^(B+1) + s) % 3 := by
  have hL3 : GSTCanonicalTailLTE.lteCoeff B % 3 = 1 :=
    GSTCanonicalTailLTE.lteCoeff_mod3_one B
  have h41 : (4:Nat)^r % 3 = 1 := pow4_mod3 r
  have hMpos : 0 < 3^(B+1) := by positivity
  have hp2 : 3^(B+1) * 3^(B+1) = 3^(B+2) * 3^B := by
    rw [← Nat.pow_add, ← Nat.pow_add]
    congr 1
    omega
  have hM2 : 3^(B+2) = 3 * 3^(B+1) := by rw [Nat.pow_succ]; ring
  -- the exponent splits through the LTE carrier
  have hX : (4:Nat)^(r + 3^B * s)
      = 4^r * (1 + 3^(B+1) * GSTCanonicalTailLTE.lteCoeff B)^s := by
    rw [Nat.pow_add, Nat.pow_mul,
      GSTCanonicalTailLTE.pow4_three_power_lte_exact B]
  -- the binomial two-term expansion
  obtain ⟨t, ht⟩ := GSTDiagonalRead.binom_two_term
    (3^(B+1) * GSTCanonicalTailLTE.lteCoeff B) s
  have hlast : 3^(B+2) * (3^B * 4^r * GSTCanonicalTailLTE.lteCoeff B
        * GSTCanonicalTailLTE.lteCoeff B * t)
      = 4^r * (3^(B+1) * GSTCanonicalTailLTE.lteCoeff B)
        * (3^(B+1) * GSTCanonicalTailLTE.lteCoeff B) * t := by
    calc 3^(B+2) * (3^B * 4^r * GSTCanonicalTailLTE.lteCoeff B
            * GSTCanonicalTailLTE.lteCoeff B * t)
        = (3^(B+2) * 3^B) * (4^r * GSTCanonicalTailLTE.lteCoeff B
            * GSTCanonicalTailLTE.lteCoeff B * t) := by ring
      _ = (3^(B+1) * 3^(B+1)) * (4^r * GSTCanonicalTailLTE.lteCoeff B
            * GSTCanonicalTailLTE.lteCoeff B * t) := by rw [hp2]
      _ = 4^r * (3^(B+1) * GSTCanonicalTailLTE.lteCoeff B)
            * (3^(B+1) * GSTCanonicalTailLTE.lteCoeff B) * t := by ring
  have hq : 4^r = 3^(B+1) * (4^r / 3^(B+1)) + 4^r % 3^(B+1) :=
    Nat.div_add_mod _ _
  have hltM : 4^r % 3^(B+1) < 3^(B+1) := Nat.mod_lt _ (by positivity)
  -- the full expansion: X = a + M*u + M2*w
  have hXexp : (4:Nat)^(r + 3^B * s)
      = (4^r % 3^(B+1))
        + 3^(B+1) * ((4^r / 3^(B+1))
            + s * GSTCanonicalTailLTE.lteCoeff B * 4^r)
        + 3^(B+2) * (3^B * 4^r * GSTCanonicalTailLTE.lteCoeff B
            * GSTCanonicalTailLTE.lteCoeff B * t) := by
    rw [hX, ht, hlast]
    linear_combination hq
  -- the mod-3^(B+2) reduction
  have hdvd2 : 3^(B+2) ∣ 3^(B+2) * (3^B * 4^r * GSTCanonicalTailLTE.lteCoeff B
      * GSTCanonicalTailLTE.lteCoeff B * t) := dvd_mul_right _ _
  have hmod : (4:Nat)^(r + 3^B * s) % 3^(B+2)
      = (4^r % 3^(B+1))
        + 3^(B+1) * (((4^r / 3^(B+1))
            + s * GSTCanonicalTailLTE.lteCoeff B * 4^r) % 3) := by
    rw [hXexp, GSTDiagonalRead.add_mod_of_dvd _ _ _ hdvd2, hM2,
      Nat.add_mod, Nat.mul_mod_mul_left]
    have hlt3M : 4^r % 3^(B+1) < 3 * 3^(B+1) := by omega
    rw [Nat.mod_eq_of_lt hlt3M]
    have hu3 : (((4^r / 3^(B+1))
        + s * GSTCanonicalTailLTE.lteCoeff B * 4^r) % 3) < 3 :=
      Nat.mod_lt _ (by norm_num)
    have hmbound : 3^(B+1) * (((4^r / 3^(B+1))
        + s * GSTCanonicalTailLTE.lteCoeff B * 4^r) % 3)
        ≤ 3^(B+1) * 2 := Nat.mul_le_mul_left _ (by omega)
    exact Nat.mod_eq_of_lt (by omega)
  -- the digit extraction
  have hpB2 : (B+1)+1 = B+2 := by omega
  unfold fiDigit
  rw [hpB2, hmod]
  have hdiv0 : (4^r % 3^(B+1)) / 3^(B+1) = 0 := Nat.div_eq_of_lt hltM
  rw [Nat.add_mul_div_left _ _ hMpos, hdiv0, Nat.zero_add]
  -- the final affine reduction
  have hsL : (s * GSTCanonicalTailLTE.lteCoeff B * 4^r) % 3 = s % 3 := by
    rw [Nat.mul_mod, h41, Nat.mul_one, Nat.mul_mod, hL3, Nat.mul_one]
  rw [Nat.add_mod, hsL, ← Nat.add_mod]

/-! ## §3 THE PERFECT-BINARY LAW — the structure of the infinity -/

/-- **THE PERFECT-BINARY LIFT LAW.**  Every survivor node at depth `B`
has exactly one firing lift and two surviving lifts at depth `B+1`. -/
theorem fi_two_lifts_of_survivor (B r : Nat)
    (hr : ∀ p, 1 ≤ p → p ≤ B → fiDigit r p ≠ 2) :
    ∃ s₀ : Nat, s₀ < 3 ∧
      fiDigit (r + 3^B * s₀) (B+1) = 2 ∧
      ∀ s, s < 3 → s ≠ s₀ →
        ∀ p, 1 ≤ p → p ≤ B + 1 → fiDigit (r + 3^B * s) p ≠ 2 := by
  have hrw : ∀ s : Nat, fiDigit (r + 3^B * s) (B+1)
      = (4^r / 3^(B+1) + s) % 3 := fun s => fi_lift_digit B r s
  have hq3 : (4^r / 3^(B+1)) % 3 < 3 := Nat.mod_lt _ (by norm_num)
  rcases Nat.lt_trichotomy ((4^r / 3^(B+1)) % 3) 1 with hA | hB | hC
  · refine ⟨2, by omega, by rw [hrw 2]; omega, ?_⟩
    intro s hs hsne p hp1 hpB
    by_cases hpB1 : p = B + 1
    · subst hpB1
      intro hfire
      rw [hrw s] at hfire
      omega
    · rw [fi_lift_stable B r s p (by omega)]
      exact hr p hp1 (by omega)
  · refine ⟨1, by omega, by rw [hrw 1]; omega, ?_⟩
    intro s hs hsne p hp1 hpB
    by_cases hpB1 : p = B + 1
    · subst hpB1
      intro hfire
      rw [hrw s] at hfire
      omega
    · rw [fi_lift_stable B r s p (by omega)]
      exact hr p hp1 (by omega)
  · refine ⟨0, by omega, by rw [hrw 0]; omega, ?_⟩
    intro s hs hsne p hp1 hpB
    by_cases hpB1 : p = B + 1
    · subst hpB1
      intro hfire
      rw [hrw s] at hfire
      omega
    · rw [fi_lift_stable B r s p (by omega)]
      exact hr p hp1 (by omega)

/-- The lift filter of ANY residue has exactly two members: among the
three lifts exactly one fires, unconditionally. -/
theorem fi_lift_filter_length (B r : Nat) :
    ((List.range 3).filter (fun s =>
      decide (fiDigit (r + 3^B * s) (B+1) ≠ 2))).length = 2 := by
  have hrw : ∀ s : Nat, fiDigit (r + 3^B * s) (B+1)
      = (4^r / 3^(B+1) + s) % 3 := fun s => fi_lift_digit B r s
  have hq3 : (4^r / 3^(B+1)) % 3 < 3 := Nat.mod_lt _ (by norm_num)
  rcases Nat.lt_trichotomy ((4^r / 3^(B+1)) % 3) 1 with hA | hB | hC
  · have h0 : fiDigit (r + 3^B * 0) (B+1) ≠ 2 := by rw [hrw 0]; omega
    have h1 : fiDigit (r + 3^B * 1) (B+1) ≠ 2 := by rw [hrw 1]; omega
    have h2 : fiDigit (r + 3^B * 2) (B+1) = 2 := by rw [hrw 2]; omega
    have hd0 : decide (fiDigit (r + 3^B * 0) (B+1) ≠ 2) = true :=
      decide_eq_true h0
    have hd1 : decide (fiDigit (r + 3^B * 1) (B+1) ≠ 2) = true :=
      decide_eq_true h1
    have hd2 : decide (fiDigit (r + 3^B * 2) (B+1) ≠ 2) = false := by
      rw [h2]; simp
    simp [List.range_succ, List.range_zero, List.filter, hd0, hd1, hd2]
  · have h0 : fiDigit (r + 3^B * 0) (B+1) ≠ 2 := by rw [hrw 0]; omega
    have h1 : fiDigit (r + 3^B * 1) (B+1) = 2 := by rw [hrw 1]; omega
    have h2 : fiDigit (r + 3^B * 2) (B+1) ≠ 2 := by rw [hrw 2]; omega
    have hd0 : decide (fiDigit (r + 3^B * 0) (B+1) ≠ 2) = true :=
      decide_eq_true h0
    have hd1 : decide (fiDigit (r + 3^B * 1) (B+1) ≠ 2) = false := by
      rw [h1]; simp
    have hd2 : decide (fiDigit (r + 3^B * 2) (B+1) ≠ 2) = true :=
      decide_eq_true h2
    simp [List.range_succ, List.range_zero, List.filter, hd0, hd1, hd2]
  · have h0 : fiDigit (r + 3^B * 0) (B+1) = 2 := by rw [hrw 0]; omega
    have h1 : fiDigit (r + 3^B * 1) (B+1) ≠ 2 := by rw [hrw 1]; omega
    have h2 : fiDigit (r + 3^B * 2) (B+1) ≠ 2 := by rw [hrw 2]; omega
    have hd0 : decide (fiDigit (r + 3^B * 0) (B+1) ≠ 2) = false := by
      rw [h0]; simp
    have hd1 : decide (fiDigit (r + 3^B * 1) (B+1) ≠ 2) = true :=
      decide_eq_true h1
    have hd2 : decide (fiDigit (r + 3^B * 2) (B+1) ≠ 2) = true :=
      decide_eq_true h2
    simp [List.range_succ, List.range_zero, List.filter, hd0, hd1, hd2]

/-! ## §4 THE DOUBLING LATTICE — the count, exact -/

/-- Length of a flatMap as a sum of lengths. -/
theorem fi_length_flatMap_sum (l : List Nat) (f : Nat → List Nat) :
    (l.flatMap f).length = (l.map (fun r => (f r).length)).sum := by
  induction l with
  | nil => rfl
  | cons a l ih =>
      rw [List.flatMap_cons, List.length_append, List.map_cons,
        List.sum_cons, ih]

/-- The survivor lattice at depth `B+1` is the flatMap of the two
surviving lifts of every depth-`B` survivor. -/
theorem fiSurvivors_succ_structure (B : Nat) :
    fiSurvivors (B+1) = (fiSurvivors B).flatMap (fun r =>
      ((List.range 3).filter (fun s =>
        decide (fiDigit (r + 3^B * s) (B+1) ≠ 2))).map
        (fun s => r + 3^B * s)) := by
  apply List.ext
  intro r'
  constructor
  · intro hmem
    obtain ⟨hr'lt, hclean⟩ := (fi_mem_survivors r' (B+1)).mp hmem
    have h31 : 3^(B+1) = 3 * 3^B := by rw [Nat.pow_succ]
    have h3Bpos : 0 < 3^B := by positivity
    have hs : r' / 3^B < 3 := by
      apply (Nat.div_lt_iff_lt_mul h3Bpos).mpr
      omega
    have hrm : r' % 3^B + 3^B * (r' / 3^B) = r' := by
      have := Nat.div_add_mod r' (3^B)
      omega
    refine List.mem_flatMap.mpr ⟨r' % 3^B, (fi_mem_survivors _ _).mpr
      ⟨Nat.mod_lt _ (by positivity), ?_⟩,
        List.mem_map.mpr ⟨r' / 3^B,
          List.mem_filter.mpr ⟨List.mem_range.mpr hs, ?_⟩, ?_⟩⟩
    · intro p hp1 hpB
      rw [← fi_lift_stable B (r' % 3^B) (r' / 3^B) p hpB, hrm]
      exact hclean p hp1 (by omega)
    · show decide (fiDigit (r' % 3^B + 3^B * (r' / 3^B)) (B+1) ≠ 2) = true
      rw [hrm]
      exact decide_eq_true (hclean (B+1) (by omega) (by omega))
    · exact hrm
  · intro hmem
    obtain ⟨r, hrsurv, hfilt⟩ := List.mem_flatMap.mp hmem
    obtain ⟨s, hsmem, hseq⟩ := List.mem_map.mp hfilt
    have hseq' : r + 3^B * s = r' := hseq
    obtain ⟨hrange, hdec⟩ := List.mem_filter.mp hsmem
    obtain ⟨hr, hclean⟩ := (fi_mem_survivors r B).mp hrsurv
    have hs3 : s < 3 := List.mem_range.mp hrange
    have hne : fiDigit (r + 3^B * s) (B+1) ≠ 2 :=
      decide_eq_true_iff.mp hdec
    have hsb : 3^B * s ≤ 3^B * 2 := Nat.mul_le_mul_left _ (by omega)
    have h31 : 3^(B+1) = 3 * 3^B := by rw [Nat.pow_succ]
    refine (fi_mem_survivors _ _).mpr ⟨by omega, ?_⟩
    intro p hp1 hpB
    by_cases hpB1 : p = B + 1
    · subst hpB1
      rw [← hseq']
      exact hne
    · rw [← hseq', fi_lift_stable B r s p (by omega)]
      exact hclean p hp1 (by omega)

/-- The sum of a constant over a list. -/
theorem fi_sum_two (l : List Nat) :
    (l.map (fun _ => 2)).sum = 2 * l.length := by
  induction l with
  | nil => rfl
  | cons a l ih =>
      simp only [List.map_cons, List.sum_cons, List.length_cons]
      omega

/-- **THE DOUBLING LATTICE.**  The survivor lattice has EXACTLY `2^B`
nodes at depth `B`.  The infinite calculation is a perfect binary tree:
it doubles at every level, forever — the structure of the calculation
till infinity, proven. -/
theorem fi_survivor_count : ∀ B, (fiSurvivors B).length = 2^B := by
  intro B
  induction B with
  | zero =>
      simp [fiSurvivors, fiFirstFire, List.range_succ, List.range_zero]
  | succ B ih =>
      rw [fiSurvivors_succ_structure, fi_length_flatMap_sum]
      have hmap : (fiSurvivors B).map (fun r =>
          (((List.range 3).filter (fun s =>
            decide (fiDigit (r + 3^B * s) (B+1) ≠ 2))).map
            (fun s => r + 3^B * s)).length)
          = (fiSurvivors B).map (fun _ => 2) := by
        apply List.map_congr_left
        intro r _
        rw [List.length_map]
        exact fi_lift_filter_length B r
      rw [hmap, fi_sum_two, ih, Nat.pow_succ]
      ring

end ForcedInfinityLattice406

/-! ## §5 THE RECEIPT — the doubling, printed by the kernel -/

namespace ForcedInfinityLattice406

/-- The survivor lattice cardinalities, depths 1..7: the perfect binary
tree, visible — 2, 4, 8, 16, 32, 64, 128. -/
#eval (List.range 7).map (fun i => (fiSurvivors (i+1)).length)

end ForcedInfinityLattice406
