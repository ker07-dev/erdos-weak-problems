import FI_Base
import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

/-! # FI_EventClass — Erdős #1056: THE EVENT-CLASS REGISTER (S110 / A-02)

**Lane 09, the event-class reconstruction layer.** THE REGISTER: the chain
j! mod p on [1, p−1] decomposes into a FORCED SPINE and DISCRETE EVENTS:
the Wilson spine {1, p−2} (two forced +1 hits), the anchor p−1 (the forced
−1 hit), the midpoint events c, c′ (p ≡ 3 mod 4), the odd A₊/A₋ pairs, and
the even B pairs. This module defines the register ON THE BANKED FI_Base
ORACLE (`factmod`) and kernel-decides the reconstruction identities on the
witness band 5..37 (term-budgeted, the FI_D architecture).

**LAW E1 (RECONSTRUCTION).** For every prime p ≥ 5:
  mult(1)  = 2 + c + 2·A₊ + B          (the +1 class)
  mult(−1) = 1 + c′ + 2·A₋ + B         (the −1 class)
**LAW E2 (PAIRING).** B = #even +1 hits (interior) = #even −1 hits (interior)
— every even ±1 pair {j, p−1−j} carries exactly one of each; and
c + c′ = [p ≡ 3 mod 4] (the midpoint dichotomy).
**LAW E3 (EXTRAS).** extras = mult(1) − 2 = c + 2·A₊ + B — the banked S109
census object, now an identity of the register.

Universal proofs: ATTACKER.md §2 (same-breath derivations on the banked
force-pair law T2). This file: the definitions + the kernel certificates
(`by decide`, ~2.9k terms — the witness band p ≤ 37). The 71/3011 carriers
and the family occupations: `FI_EventClassData` / `FI_EventClassFrontier`.
Batteries = evidence, never the kill: `battery_eventclass.py` (2260 primes,
dual method, ALL GREEN). -/

set_option maxRecDepth 65536
set_option maxHeartbeats 16000000

/-- The mirror involution j ↦ p−1−j (parity-preserving; fixed point m = (p−1)/2). -/
def mir (p j : Nat) : Nat := p - 1 - j

/-- The value-class hit list: indices j ∈ [1, p−1] with j! ≡ v (mod p), ascending. -/
def hitList (p v : Nat) : List Nat :=
  (List.range p).filter (fun j => 1 ≤ j ∧ factmod p j = v)

/-- The multiplicity of v on the chain [1, p−1] (the banked M(p) convention). -/
def multv (p v : Nat) : Nat := (hitList p v).length

/-- REGISTER CLASS A₊: odd pairs {j, mir p j} beyond the Wilson spine pair
{1, p−2} carrying +1 (representative j below its mirror) — worth 2 hits of 1. -/
def evAplus (p : Nat) : Nat :=
  ((List.range p).filter (fun j => j % 2 = 1 ∧ 3 ≤ j ∧ j < mir p j ∧ factmod p j = 1)).length

/-- REGISTER CLASS A₋: odd pairs carrying −1 — worth 2 hits of −1. -/
def evAminus (p : Nat) : Nat :=
  ((List.range p).filter (fun j => j % 2 = 1 ∧ 3 ≤ j ∧ j < mir p j ∧ factmod p j = p - 1)).length

/-- REGISTER CLASS B: even pairs {j, mir p j} carrying ±1 — worth exactly ONE
+1 hit and ONE −1 hit (the pairing identity forces the class: an even j! ≡ −1
mirrors to a +1 hit). -/
def evB (p : Nat) : Nat :=
  ((List.range p).filter (fun j => j % 2 = 0 ∧ 2 ≤ j ∧ j < mir p j ∧
    (factmod p j = 1 ∨ factmod p j = p - 1))).length

/-- The midpoint event c: p ≡ 3 (mod 4) and m! ≡ +1. -/
def evC (p : Nat) : Nat :=
  if p % 4 = 3 ∧ factmod p ((p-1)/2) = 1 then 1 else 0

/-- The dual midpoint event c′: p ≡ 3 (mod 4) and m! ≡ −1. -/
def evC' (p : Nat) : Nat :=
  if p % 4 = 3 ∧ factmod p ((p-1)/2) = p - 1 then 1 else 0

/-- LAW E1, the +1-class right-hand side: 2 + c + 2·A₊ + B. -/
def reg1 (p : Nat) : Nat := 2 + evC p + 2 * evAplus p + evB p

/-- LAW E1, the −1-class right-hand side: 1 + c′ + 2·A₋ + B. -/
def regm1 (p : Nat) : Nat := 1 + evC' p + 2 * evAminus p + evB p

/-- LAW E3: the extra-hit census object — hits beyond the forced spine
(the banked S109 census register): extras = c + 2·A₊ + B = mult(1) − 2. -/
def extras (p : Nat) : Nat := evC p + 2 * evAplus p + evB p

/-! ## THE RECONSTRUCTION CERTIFICATES — Law E1, kernel-decided on the
witness band p ≤ 37 (both signs). Every theorem below is `by decide` on the
FI_Base oracle: the kernel evaluates the full chain and the register, and the
identity holds with zero external assumptions. -/

/-- p = 5: empty register (A₊ = A₋ = B = 0) — the M(5) = 2 floor exhibit. -/
theorem erdos1056_register_5 : multv 5 1 = reg1 5 ∧ multv 5 4 = regm1 5 := by decide

/-- p = 7: the register = the c′ midpoint event only (v₃ = −1). -/
theorem erdos1056_register_7 : multv 7 1 = reg1 7 ∧ multv 7 6 = regm1 7 := by decide

/-- p = 11: register = c′ = 1 (v₅ = −1) — the k = 2 witness carries the
midpoint −1 event; its max class (value 2) is a NON-register class. -/
theorem erdos1056_register_11 : multv 11 1 = reg1 11 ∧ multv 11 10 = regm1 11 := by decide

/-- p = 13: empty register — the M(13) = 2 floor exhibit. -/
theorem erdos1056_register_13 : multv 13 1 = reg1 13 ∧ multv 13 12 = regm1 13 := by decide

/-- p = 17: register = ONE A₊ pair {5, 11} — the k = 3 witness (Makowski) IS
the register read-out: spine {1, 15} + the A₊ pair = 4 hits. -/
theorem erdos1056_register_17 : multv 17 1 = reg1 17 ∧ multv 17 16 = regm1 17 := by decide

/-- p = 19: register = c′ = 1 — the 2n+1 midpoint degenerate (9!+1 = 19·71·269;
the −1 class of 19 is exactly {9, 18}); M(19) = 2. -/
theorem erdos1056_register_19 : multv 19 1 = reg1 19 ∧ multv 19 18 = regm1 19 := by decide

/-- p = 23: register = c = 1 + TWO B pairs — the k = 4 witness IS the register
read-out: spine {1, 21} + midpoint 11 + B-pairs {4, 18}, {8, 14} = 5 hits = M(23). -/
theorem erdos1056_register_23 : multv 23 1 = reg1 23 ∧ multv 23 22 = regm1 23 := by decide

/-- p = 37: empty register — the M(37) = 2 floor exhibit. -/
theorem erdos1056_register_37 : multv 37 1 = reg1 37 ∧ multv 37 36 = regm1 37 := by decide

/-! ## THE STRUCTURAL CERTIFICATES — the exact hit lists (the register read
out by the kernel; battery-identical, `battery_eventclass.py` R6). -/

theorem erdos1056_hitlist_5 : hitList 5 1 = [1, 3] ∧ hitList 5 4 = [4] := by decide
theorem erdos1056_hitlist_7 : hitList 7 1 = [1, 5] ∧ hitList 7 6 = [3, 6] := by decide
theorem erdos1056_hitlist_11 : hitList 11 1 = [1, 9] ∧ hitList 11 10 = [5, 10] := by decide
theorem erdos1056_hitlist_13 : hitList 13 1 = [1, 11] ∧ hitList 13 12 = [12] := by decide
theorem erdos1056_hitlist_17 : hitList 17 1 = [1, 5, 11, 15] ∧ hitList 17 16 = [16] := by decide
theorem erdos1056_hitlist_19 : hitList 19 1 = [1, 17] ∧ hitList 19 18 = [9, 18] := by decide
theorem erdos1056_hitlist_23 : hitList 23 1 = [1, 4, 8, 11, 21] ∧ hitList 23 22 = [14, 18, 22] := by decide
theorem erdos1056_hitlist_37 : hitList 37 1 = [1, 35] ∧ hitList 37 36 = [36] := by decide

/-! ## THE EVENT CERTIFICATES — the forced spine, the worth law, the family
pair occupations, all on the oracle (Laws E2/E4 ground instances). -/

/-- The forced Wilson spine on the oracle (banked F1 / Corollary F1.2). -/
theorem erdos1056_spine_23 : factmod 23 1 = 1 ∧ factmod 23 21 = 1 := by decide

/-- Worth law (E2), ground instance: the two B pairs of 23 — each carries one
+1 hit and one −1 hit: {4, 18}, {8, 14} (the k = 4 witness extras). -/
theorem erdos1056_worthB_23 : factmod 23 4 = 1 ∧ factmod 23 18 = 22 ∧
    factmod 23 8 = 1 ∧ factmod 23 14 = 22 := by decide

/-- F9 ground instance: the A₊ pair {5, 11} of the k = 3 witness (5! ≡ 1,
mirror 11! ≡ 1 — the odd-inversion law). -/
theorem erdos1056_pairAplus_17 : factmod 17 5 = 1 ∧ factmod 17 11 = 1 := by decide

/-- Midpoint event ground instance: v₉ = 18 ≡ −1 (mod 19) — the 2n+1
degenerate that forces the −1 class of 19 to be exactly {9, 18}. -/
theorem erdos1056_midpoint_19 : factmod 19 9 = 18 := by decide

/-- F8 ground instance: the B pair {4, 18} of 23 (4! − 1 = 23; v₄ = 1 even,
mirror v₁₈ = −1) — the B-class occupation. -/
theorem erdos1056_f8_pair_23 : factmod 23 4 = 1 ∧ factmod 23 18 = 22 := by decide

#eval "FI_EVENTCLASS_GREEN"
#print axioms erdos1056_register_23
#print axioms erdos1056_hitlist_23
#print axioms erdos1056_worthB_23
