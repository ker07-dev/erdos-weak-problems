import FI_Base
import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

/-! # FI_EventClassData — Erdős #1056: THE k = 6 WITNESS REGISTER + THE
FAMILY OCCUPATION CERTIFICATES (S110 / A-02)

**Lane 09, the event-class data layer (the FI_D architecture: one witness
per module, term-budgeted ≈ 13k terms).** The k = 6 witness p = 71
(M(71) = 7, chain value −1, cuts 7..70) IS the register read-out:

  the −1 class {7, 9, 19, 51, 61, 63, 70} = the anchor {70}
                                       + THREE A₋ pairs {7,63},{9,61},{19,51}
  the +1 class {1, 35, 69} = the spine {1, 69} + the midpoint event c = 1 (v₃₅ = 1).

THE FAMILY OCCUPATIONS (LAW E4): F8 (even n, p | n!−1) = the B class; F9
(odd n) = the A₊ class; F10 (odd n, p | n!+1) = the A₋ class; F10e (NEW,
S110: even n, p | n!+1, p ≥ n+3) = the B class via the mirror (+1 at
p−1−n). All ground instances decided here on the FI_Base oracle. -/

set_option maxRecDepth 65536
set_option maxHeartbeats 16000000

-- The register defs (FI_EventClass core): re-declared byte-identically here so
-- this module stands alone under FI_Base (the banked FI_D pattern: each data
-- module carries its own copy of the oracle-adjacent defs).

/-- The mirror involution j ↦ p−1−j. -/
def mirD (p j : Nat) : Nat := p - 1 - j

/-- The value-class hit list on [1, p−1]. -/
def hitListD (p v : Nat) : List Nat :=
  (List.range p).filter (fun j => 1 ≤ j ∧ factmod p j = v)

/-- The multiplicity of v on the chain [1, p−1]. -/
def multvD (p v : Nat) : Nat := (hitListD p v).length

/-- A₊: odd +1 pairs beyond the spine. -/
def evAplusD (p : Nat) : Nat :=
  ((List.range p).filter (fun j => j % 2 = 1 ∧ 3 ≤ j ∧ j < mirD p j ∧ factmod p j = 1)).length

/-- A₋: odd −1 pairs. -/
def evAminusD (p : Nat) : Nat :=
  ((List.range p).filter (fun j => j % 2 = 1 ∧ 3 ≤ j ∧ j < mirD p j ∧ factmod p j = p - 1)).length

/-- B: even ±1 pairs. -/
def evBD (p : Nat) : Nat :=
  ((List.range p).filter (fun j => j % 2 = 0 ∧ 2 ≤ j ∧ j < mirD p j ∧
    (factmod p j = 1 ∨ factmod p j = p - 1))).length

/-- The midpoint events. -/
def evCD (p : Nat) : Nat :=
  if p % 4 = 3 ∧ factmod p ((p-1)/2) = 1 then 1 else 0
def evC'D (p : Nat) : Nat :=
  if p % 4 = 3 ∧ factmod p ((p-1)/2) = p - 1 then 1 else 0

/-- LAW E1 right-hand sides. -/
def reg1D (p : Nat) : Nat := 2 + evCD p + 2 * evAplusD p + evBD p
def regm1D (p : Nat) : Nat := 1 + evC'D p + 2 * evAminusD p + evBD p

/-! ## THE k = 6 WITNESS REGISTER (p = 71) — Law E1 decided on the full chain. -/

/-- The +1 class of 71: multv = 3 = 2 + c(=1) + 0 + 0 — the spine plus the
midpoint event. -/
theorem erdos1056_evclass_register_71 : multvD 71 1 = reg1D 71 := by decide

/-- The −1 class of 71 = the banked k = 6 witness chain (cuts 7, 9, 19, 51,
61, 63, 70 — the value −1 class IS the max class M(71) = 7). -/
theorem erdos1056_evclass_hitlist_71 : hitListD 71 70 = [7, 9, 19, 51, 61, 63, 70] := by decide

/-- The +1 hit list of 71: spine {1, 69} + the midpoint 35. -/
theorem erdos1056_evclass_hitlist_71_1 : hitListD 71 1 = [1, 35, 69] := by decide

/-- The forced spine of 71 on the oracle. -/
theorem erdos1056_evclass_spine_71 : factmod 71 1 = 1 ∧ factmod 71 69 = 1 := by decide

/-- The midpoint event of 71: v₃₅ = 1 (c = 1). -/
theorem erdos1056_evclass_midpoint_71 : factmod 71 35 = 1 := by decide

/-- Worth law (E2) ground instance — the three A₋ pairs of 71: {7, 63},
{9, 61}, {19, 51}: both members of each pair hit −1 (the odd-inversion law). -/
theorem erdos1056_evclass_pairsAminus_71 : factmod 71 7 = 70 ∧ factmod 71 63 = 70 ∧
    factmod 71 9 = 70 ∧ factmod 71 61 = 70 ∧ factmod 71 19 = 70 ∧ factmod 71 51 = 70 := by decide

/-! ## THE FAMILY OCCUPATION CERTIFICATES (LAW E4) — F10e instances (NEW). -/

/-- **F10e ground instance** (n = 6, p = 103): 6! + 1 = 721 = 7·103; 103 ≥
n+3 = 9; v₆ = 720 ≡ −1, mirror v₉₆ = +1 — ONE B-event {6, 96}. -/
theorem erdos1056_f10e_6_103 : Nat.Prime 103 ∧ factmod 103 6 = 102 ∧
    factmod 103 96 = 1 := by decide

/-- **F10e instance** (n = 8, p = 61): 8! + 1 = 40321 = 61·661; v₈ = −1,
mirror v₅₂ = +1 — the B-event {8, 52}. -/
theorem erdos1056_f10e_8_61 : Nat.Prime 61 ∧ factmod 61 8 = 60 ∧
    factmod 61 52 = 1 := by decide

/-- **F10e instance** (n = 8, p = 661): v₈ = −1, mirror v₆₅₂ = +1 — the
B-event {8, 652}. -/
theorem erdos1056_f10e_8_661 : Nat.Prime 661 ∧ factmod 661 8 = 660 ∧
    factmod 661 652 = 1 := by decide

/-- **F10e instance** (n = 14, p = 23): 14! + 1 = 23·3790360487; v₁₄ = −1,
mirror v₈ = +1 — the B-event {14, 8} IS one of the two B pairs of the k = 4
witness register (the families and the register join here). -/
theorem erdos1056_f10e_14_23 : Nat.Prime 23 ∧ factmod 23 14 = 22 ∧
    factmod 23 8 = 1 := by decide

/-- **F8 ground instance** (n = 4, p = 23): 4! − 1 = 23; v₄ = 1 (even),
mirror v₁₈ = −1 — the B-event {4, 18}: the B-class occupation, the family
that proves B ≥ 1 INFINITELY OFTEN (banked F8 + LAW E4). -/
theorem erdos1056_f8_4_23 : Nat.Prime 23 ∧ factmod 23 4 = 1 ∧
    factmod 23 18 = 22 := by decide

/-- **F10 ground instance** (n = 7, p = 71): 7! + 1 = 5041 = 71²; v₇ = −1,
mirror v₆₃ = −1 — the A₋ pair {7, 63} (the family event inside the k = 6
witness register). -/
theorem erdos1056_f10_7_71 : Nat.Prime 71 ∧ factmod 71 7 = 70 ∧
    factmod 71 63 = 70 := by decide

/-- **F9 ground instance** (n = 5, p = 17): 5! − 1 = 119 = 7·17; v₅ = 1,
mirror v₁₁ = 1 — the A₊ pair {5, 11} (the family event inside the k = 3
witness register). -/
theorem erdos1056_f9_5_17 : Nat.Prime 17 ∧ factmod 17 5 = 1 ∧
    factmod 17 11 = 1 := by decide

#eval "FI_EVENTCLASSDATA_GREEN"
#print axioms erdos1056_evclass_register_71
#print axioms erdos1056_evclass_hitlist_71
#print axioms erdos1056_f10e_6_103
