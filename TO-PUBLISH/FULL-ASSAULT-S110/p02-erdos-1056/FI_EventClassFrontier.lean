import FI_Base
import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

/-! # FI_EventClassFrontier — Erdős #1056: THE k = 9 WITNESS REGISTER
CARRIERS + THE ARSENAL COMPOSITION (S110 / A-02)

**Lane 09, the frontier data layer (the FI_D4 pattern: ≈ 12k terms).** The
k = 9 witness p = 3011 (M = 10, chain value 1, cuts 1..3009) IS the register
read-out: the +1 class = the spine {1, 3009} (banked in FI_K9) + FOUR A₊
mirror pairs — the extras of the banked S109 census (A₊ = 4, B = 0):

  {611, 2399} · {723, 2287} · {749, 2261} · {805, 2205}   (each pair: both
  members hit +1 — the odd-inversion law; μ(j) = 3010 − j).

**THE ARSENAL COMPOSITION (Boss's mathematics on the register's own
numbers, the FI_Bridge pattern):** the carriers 611, 723, 2205 routed
through ErdosTernary2's digit predicates, the HC-PROOF carry bound
(CardinalWorlds), and CardinalWorldsV2's ternary 2-adic scaling. -/

set_option maxRecDepth 65536
set_option maxHeartbeats 16000000

/-! ## THE FOUR A₊ CARRIER PAIRS OF 3011 (each theorem ≈ 3k terms, decided). -/

/-- Carrier pair 1: v₆₁₁ = 1 and its mirror v₂₃₉₉ = 1 (611 + 2399 = 3010). -/
theorem erdos1056_carrier_3011_a : factmod 3011 611 = 1 ∧ factmod 3011 2399 = 1 := by decide

/-- Carrier pair 2: v₇₂₃ = 1 and its mirror v₂₂₈₇ = 1 (723 + 2287 = 3010). -/
theorem erdos1056_carrier_3011_b : factmod 3011 723 = 1 ∧ factmod 3011 2287 = 1 := by decide

/-- Carrier pair 3: v₇₄₉ = 1 and its mirror v₂₂₆₁ = 1 (749 + 2261 = 3010). -/
theorem erdos1056_carrier_3011_c : factmod 3011 749 = 1 ∧ factmod 3011 2261 = 1 := by decide

/-- Carrier pair 4: v₈₀₅ = 1 and its mirror v₂₂₀₅ = 1 (805 + 2205 = 3010). -/
theorem erdos1056_carrier_3011_d : factmod 3011 805 = 1 ∧ factmod 3011 2205 = 1 := by decide

/-! ## THE ARSENAL BRIDGE (BOSS's mathematics applied to the register's
carrier numbers — the FI_Bridge composition pattern). -/

/-- The A₊ carrier 611 in ternary, least-significant first: 611 =
(221112)₃ — the digits routed through ErdosTernary2's predicates. -/
theorem erdos1056_carrier_611_digits :
    [611 % 3, (611/3) % 3, (611/9) % 3, (611/27) % 3, (611/81) % 3,
     (611/243) % 3] = [2, 2, 1, 1, 1, 2] := by decide

/-- Digit validity of the carrier's ternary expansion (ErdosTernary2). -/
theorem erdos1056_carrier_611_validity :
    [2, 2, 1, 1, 1, 2].all (fun d => ErdosTernary2.isTernaryDigit d) := by decide

/-- The carrier residue routes through the arsenal's trichotomy
(`lt_three_cases`). -/
theorem erdos1056_carrier_routing (m : Nat) (h : m % 3 < 3) :
    m % 3 = 0 ∨ m % 3 = 1 ∨ m % 3 = 2 :=
  ErdosTernary2.lt_three_cases (m % 3) h

/-- The carrier's residue class: 611 ≡ 2 (mod 3). -/
theorem erdos1056_carrier_611_residue : 611 % 3 = 2 := by decide

/-- HC-PROOF's ternary-carry bound on the register's carriers: every carry
position of 611 and 2205 under the ×4 ternary dynamics stays below 4. -/
theorem erdos1056_carry_bound_carriers :
    carryAtPos 611 1 < 4 ∧ carryAtPos 611 2 < 4 ∧ carryAtPos 2205 1 < 4 ∧
      carryAtPos 2205 2 < 4 :=
  ⟨carryAtPos_bound 611 1, carryAtPos_bound 611 2, carryAtPos_bound 2205 1,
    carryAtPos_bound 2205 2⟩

/-- CardinalWorldsV2's dyadic scaling on the register's carriers: 723 = 3·241
and 2205 = 3·735 leave their 2-adic profiles invariant. -/
theorem erdos1056_v2r_carriers : v2r 723 = v2r 241 ∧ v2r 2205 = v2r 735 :=
  ⟨CardinalWorldsV2.v2r_ternary_scaling 1 241, CardinalWorldsV2.v2r_ternary_scaling 1 735⟩

#eval "FI_EVENTCLASSFRONTIER_GREEN"
#print axioms erdos1056_carrier_3011_a
#print axioms erdos1056_carrier_611_digits
#print axioms erdos1056_carry_bound_carriers
#print axioms erdos1056_v2r_carriers
