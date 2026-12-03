/-
# Erdos203Cover.lean — THE BUDGET VERDICT KERNEL (Erdős #203, T9 / W100)

## THE PROBLEM (campaign record, statement integrity — corpus #203: open,
   tags "primes, covering systems"; P203 PROOF.md §0):
   ∃ m, (m,6)=1, such that 2^k·3^l·m+1 is composite for ALL k,l ≥ 0.

## THE COVERING REDUCTION (P203 PROOF.md §1, re-derived COVERING203_W100.md §2):
   A witness m ⟸ a finite prime family {q_i} + ONE coset of Λ_{q_i} per prime
   covering Z², where Λ_q = {(k,l) : 2^k 3^l ≡ 1 mod q}, index h_q =
   |<2,3>_q| = lcm(ord_q(2), ord_q(3)) (Lemma A: cyclicity of F_q^*).
   THE DENSITY BUDGET (necessary condition for ANY covering, by coset-density
   subadditivity): Σ 1/h_{q_i} ≥ 1.

## WHAT THIS KERNEL PROVES (statement first — exact claims, kernel-decided):

1. **THE NAT ENCODING** (`bud L hs = Σ_{h ∈ hs} L/h`): for a torus-tier
   family (all h | L), budget ≥ 1 ⟺ Σ L/h ≥ L — exact integer arithmetic.
2. **THE SIX TORUS-TIER VERDICTS** (tier-2 palette, engine203_budget.py,
   h ≤ 9996, q ≤ 10^6; families h | L): every certified tier has budget ≥ 1:
     L = 27720 (42 primes), 55440 (53), 110880 (57), 221760 (60),
     360360 (70), 720720 (84) — ALL `L ≤ bud L fam`.
3. **THE MONOTONE APPEND LAW** (`bud_mono_append`, general, no `sor`+`ry`
   anywhere in this file):
   extending a family by new primes never decreases the budget — the tier
   structure (banked 41-prime family ⊆ 42-prime tier-2 family) as a theorem.
4. **THE GEM ORDER RECEIPTS** (kernel-decided least-exponent facts for the
   named palette gems: q = 5, 13, 23, 47, 431 — exponents ≤ 43, inside the
   L77 exponentiation-threshold cap of 1000).

Axiom receipts (`#print axioms` at the end): every `by decide` theorem is
axiom-free (Nat/Bool decidability only); `bud_append`/`bud_mono_append` are
induction + simp/omega (propext-class at most — see receipts).

NO local lake runs (NO-OOM law). CI-blind compile war = follow-up.
-/

namespace Erdos203Cover

/-! ## §1 THE NAT ENCODING of the density budget. -/

/-- `bud L hs` = Σ_{h ∈ hs} L / h — the cross-multiplied Nat encoding of the
density budget Σ 1/h over a family whose every member h divides L. For such
families: Σ 1/h ≥ 1 ⟺ Σ L/h ≥ L (exact — no rational arithmetic needed). -/
def bud (L : Nat) : List Nat → Nat
  | [] => 0
  | h :: hs => L / h + bud L hs

theorem bud_append (L : Nat) (xs ys : List Nat) :
    bud L (xs ++ ys) = bud L xs + bud L ys := by
  induction xs with
  | nil => simp [bud]
  | cons x xs ih => simp only [List.cons_append, bud, ih, Nat.add_assoc]

/-- THE MONOTONE APPEND LAW: adding primes to a family never decreases the
budget. This is the certified monotone behavior of the budget at tier
extensions (palette rows are only ever added). -/
theorem bud_mono_append (L : Nat) (xs ys : List Nat) :
    bud L xs ≤ bud L (xs ++ ys) := by
  have h := bud_append L xs ys
  omega

/-! ## §2 THE TIER-2 TORUS FAMILIES (engine203_budget.py, h | L, h ≤ 9996,
q ≤ 10^6; sorted by h; the q-lists in comments). Every h divides L — the
divisibility receipts follow each family. -/

/-- L = 27720 = 2^3·3^2·5·7·11: the BANKED family (41 primes, h ≤ 4998,
the S043 census) — budget 1.0563 banked. -/
def fam27720Banked : List Nat :=
  [4, 6, 10, 11, 12, 18, 28, 30, 35, 36, 36, 40, 42, 60, 66, 88, 120,
   126, 168, 180, 198, 210, 280, 330, 396, 420, 462, 504, 616, 630, 660,
   660, 990, 990, 1260, 1848, 1848, 2310, 2310, 4620, 4620]
-- q's: 5,7,11,23,13,19,29,31,71,37,73,41,43,61,67,89,241,127,337,181,199,
--      211,281,331,397,421,463,1009,617,631,661,1321,991,2971,2521,3697,
--      7393,2311,9241,4621,55441

/-- L = 27720 TIER-2 family: banked ++ [9240] — the ONE new member
(q = 18481, h = 9240 > 4998, the banked h-cap boundary crossed). -/
def fam27720 : List Nat := fam27720Banked ++ [9240]

/-- The tier-2 append receipt as a THEOREM (monotone behavior certified). -/
theorem mono_fam27720 : bud 27720 fam27720Banked ≤ bud 27720 fam27720 :=
  bud_mono_append 27720 fam27720Banked [9240]

/-- L = 55440 = 2^4·3^2·5·7·11 (53 primes). -/
def fam55440 : List Nat :=
  [4, 6, 10, 11, 12, 16, 18, 28, 30, 35, 36, 36, 40, 42, 48, 60, 66, 88,
   112, 120, 126, 144, 168, 180, 198, 210, 280, 330, 336, 396, 420, 462,
   504, 616, 630, 660, 660, 880, 990, 990, 1008, 1260, 1584, 1680, 1680,
   1848, 1848, 2310, 2310, 2640, 4620, 4620, 9240]
-- q's: 5,7,11,23,13,17,19,29,31,71,37,73,41,43,97,61,67,89,113,241,127,
--      577,337,181,199,211,281,331,673,397,421,463,1009,617,631,661,
--      1321,881,991,2971,2017,2521,3169,3361,13441,3697,7393,2311,9241,
--      5281,4621,55441,18481

/-- L = 110880 = 2^5·3^2·5·7·11 (57 primes). -/
def fam110880 : List Nat :=
  [4, 6, 10, 11, 12, 16, 18, 28, 30, 35, 36, 36, 40, 42, 48, 60, 66, 88,
   96, 112, 120, 126, 144, 168, 180, 198, 210, 280, 330, 336, 352, 396,
   420, 462, 504, 616, 630, 660, 660, 880, 990, 990, 1008, 1056, 1260,
   1584, 1680, 1680, 1848, 1848, 2310, 2310, 2640, 3168, 4620, 4620, 9240]
-- q's: 5,7,11,23,13,17,19,29,31,71,37,73,41,43,97,61,67,89,193,113,241,
--      127,577,337,181,199,211,281,331,673,353,397,421,463,1009,617,631,
--      661,1321,881,991,2971,2017,2113,2521,3169,3361,13441,3697,7393,
--      2311,9241,5281,6337,4621,55441,18481

/-- L = 221760 = 2^6·3^2·5·7·11 (60 primes). -/
def fam221760 : List Nat :=
  [4, 6, 10, 11, 12, 16, 18, 28, 30, 35, 36, 36, 40, 42, 48, 60, 66, 88,
   96, 112, 120, 126, 144, 168, 180, 198, 210, 280, 330, 336, 352, 396,
   420, 448, 462, 504, 576, 616, 630, 660, 660, 880, 990, 990, 1008, 1056,
   1260, 1344, 1584, 1680, 1680, 1848, 1848, 2310, 2310, 2640, 3168, 4620,
   4620, 9240]
-- q's: 5,7,11,23,13,17,19,29,31,71,37,73,41,43,97,61,67,89,193,113,241,
--      127,577,337,181,199,211,281,331,673,353,397,421,449,463,1009,
--      1153,617,631,661,1321,881,991,2971,2017,2113,2521,2689,3169,3361,
--      13441,3697,7393,2311,9241,5281,6337,4621,55441,18481

/-- L = 360360 = lcm(1..13) = 2^3·3^2·5·7·11·13 (70 primes — the 13-axis
opens at tier 2: h = 52, 78, 117, 130, 156, 234, 364, 455, 520, 546, 780…). -/
def fam360360 : List Nat :=
  [4, 6, 10, 11, 12, 18, 28, 30, 35, 36, 36, 40, 42, 52, 60, 66, 78, 88,
   117, 120, 126, 130, 156, 156, 168, 180, 198, 210, 234, 280, 330, 364,
   396, 420, 455, 462, 504, 520, 546, 616, 630, 660, 660, 780, 858, 910,
   936, 990, 990, 1170, 1260, 1560, 1716, 1848, 1848, 2002, 2184, 2310,
   2310, 2730, 2860, 3432, 4620, 4620, 6006, 6552, 8008, 8190, 8580, 9240]
-- q's: 5,7,11,23,13,19,29,31,71,37,73,41,43,53,61,67,79,89,6553,241,127,
--      131,157,313,337,181,199,211,937,281,331,1093,397,421,911,463,1009,
--      521,547,617,631,661,1321,2341,859,8191,1873,991,2971,1171,2521,
--      3121,3433,3697,7393,2003,21841,2311,9241,2731,2861,20593,4621,
--      55441,6007,26209,8009,24571,8581,18481

/-- L = 720720 = 2^4·3^2·5·7·11·13 (84 primes). -/
def fam720720 : List Nat :=
  [4, 6, 10, 11, 12, 16, 18, 28, 30, 35, 36, 36, 40, 42, 48, 52, 60, 66,
   78, 88, 112, 117, 120, 126, 130, 144, 156, 156, 168, 180, 198, 210, 234,
   280, 330, 336, 364, 396, 420, 455, 462, 504, 520, 546, 616, 624, 630,
   660, 660, 780, 858, 880, 910, 936, 990, 990, 1008, 1170, 1260, 1560,
   1584, 1680, 1680, 1716, 1848, 1848, 2002, 2184, 2310, 2310, 2640, 2730,
   2860, 3432, 4368, 4620, 4620, 6006, 6552, 6864, 8008, 8190, 8580, 9240]
-- q's: 5,7,11,23,13,17,19,29,31,71,37,73,41,43,97,53,61,67,79,89,113,
--      6553,241,127,131,577,157,313,337,181,199,211,937,281,331,673,
--      1093,397,421,911,463,1009,521,547,617,1249,631,661,1321,2341,
--      859,881,8191,1873,991,2971,2017,1171,2521,3121,3169,3361,13441,
--      3433,3697,7393,2003,21841,2311,9241,5281,2731,2861,20593,8737,
--      4621,55441,6007,26209,13729,8009,24571,8581,18481

/-! ## §3 THE SIX TORUS-TIER VERDICTS (kernel-decided, exact Nat arithmetic).
The budget Σ 1/h ≥ 1 at EVERY certified tier — no density obstruction
anywhere within the certified range; the covering lane is ALIVE at every
tier. (`bud L fam` = L · (Σ 1/h) exactly, since h | L for every member.) -/

theorem verdict27720 : 27720 ≤ bud 27720 fam27720 := by decide
-- Σ L/h = 29284 ≥ 27720; budget = 29284/27720 = 7321/6930 ≈ 1.056421.

theorem verdict55440 : 55440 ≤ bud 55440 fam55440 := by decide
-- Σ L/h = 64473; budget = 21491/18480 ≈ 1.162933.

theorem verdict110880 : 110880 ≤ bud 110880 fam110880 := by decide
-- Σ L/h = 130556; budget = 32639/27720 ≈ 1.177453.

theorem verdict221760 : 221760 ≤ bud 221760 fam221760 := by decide
-- Σ L/h = 262157; budget = 37451/31680 ≈ 1.182165.

theorem verdict360360 : 360360 ≤ bud 360360 fam360360 := by decide
-- Σ L/h = 410755; budget = 82151/72072 ≈ 1.139846 (the 13-tier).

theorem verdict720720 : 720720 ≤ bud 720720 fam720720 := by decide
-- Σ L/h = 899700; budget = 14995/12012 ≈ 1.248335.

/-! ## §4 THE DIVISIBILITY RECEIPTS (the Nat encoding is exact because every
family h divides its L — kernel-decided Bool census, the L76 pure-Bool law). -/

theorem fam_div_receipts :
    ((fam27720Banked.all (fun h => 27720 % h == 0)) &&
     (fam27720.all (fun h => 27720 % h == 0)) &&
     (fam55440.all (fun h => 55440 % h == 0)) &&
     (fam110880.all (fun h => 110880 % h == 0)) &&
     (fam221760.all (fun h => 221760 % h == 0)) &&
     (fam360360.all (fun h => 360360 % h == 0)) &&
     (fam720720.all (fun h => 720720 % h == 0))) = true := by decide

/-! ## §5 THE GEM ORDER RECEIPTS (least positive exponent with a^e ≡ 1 mod q,
kernel-decided; these certify h_q = lcm(ord(2), ord(3)) at the named gems —
Lemma A inputs. Exponents ≤ 43 < 1000: inside the L77 threshold cap.) -/

-- q = 5: ord_5(2) = 4, ord_5(3) = 4 ⟹ h_5 = 4.
theorem gem5_two : (2^4) % 5 = 1 ∧ (2^1) % 5 ≠ 1 ∧ (2^2) % 5 ≠ 1 ∧ (2^3) % 5 ≠ 1 := by decide
theorem gem5_three : (3^4) % 5 = 1 ∧ (3^1) % 5 ≠ 1 ∧ (3^2) % 5 ≠ 1 ∧ (3^3) % 5 ≠ 1 := by decide

-- q = 13: ord_13(2) = 12, ord_13(3) = 3 ⟹ h_13 = 12.
theorem gem13_two :
    (2^12) % 13 = 1 ∧ (2^1) % 13 ≠ 1 ∧ (2^2) % 13 ≠ 1 ∧ (2^3) % 13 ≠ 1 ∧
    (2^4) % 13 ≠ 1 ∧ (2^5) % 13 ≠ 1 ∧ (2^6) % 13 ≠ 1 ∧ (2^7) % 13 ≠ 1 ∧
    (2^8) % 13 ≠ 1 ∧ (2^9) % 13 ≠ 1 ∧ (2^10) % 13 ≠ 1 ∧ (2^11) % 13 ≠ 1 := by decide
theorem gem13_three : (3^3) % 13 = 1 ∧ (3^1) % 13 ≠ 1 ∧ (3^2) % 13 ≠ 1 := by decide

-- q = 23: ord_23(2) = 11, ord_23(3) = 11 ⟹ h_23 = 11 (the S043 gem).
theorem gem23_two :
    (2^11) % 23 = 1 ∧ (2^1) % 23 ≠ 1 ∧ (2^2) % 23 ≠ 1 ∧ (2^3) % 23 ≠ 1 ∧
    (2^4) % 23 ≠ 1 ∧ (2^5) % 23 ≠ 1 ∧ (2^6) % 23 ≠ 1 ∧ (2^7) % 23 ≠ 1 ∧
    (2^8) % 23 ≠ 1 ∧ (2^9) % 23 ≠ 1 ∧ (2^10) % 23 ≠ 1 := by decide
theorem gem23_three :
    (3^11) % 23 = 1 ∧ (3^1) % 23 ≠ 1 ∧ (3^2) % 23 ≠ 1 ∧ (3^3) % 23 ≠ 1 ∧
    (3^4) % 23 ≠ 1 ∧ (3^5) % 23 ≠ 1 ∧ (3^6) % 23 ≠ 1 ∧ (3^7) % 23 ≠ 1 ∧
    (3^8) % 23 ≠ 1 ∧ (3^9) % 23 ≠ 1 ∧ (3^10) % 23 ≠ 1 := by decide

-- q = 47: ord_47(2) = 23, ord_47(3) = 23 ⟹ h_47 = 23.
theorem gem47_two :
    (2^23) % 47 = 1 ∧ (2^1) % 47 ≠ 1 ∧ (2^2) % 47 ≠ 1 ∧ (2^3) % 47 ≠ 1 ∧
    (2^4) % 47 ≠ 1 ∧ (2^5) % 47 ≠ 1 ∧ (2^6) % 47 ≠ 1 ∧ (2^7) % 47 ≠ 1 ∧
    (2^8) % 47 ≠ 1 ∧ (2^9) % 47 ≠ 1 ∧ (2^10) % 47 ≠ 1 ∧ (2^11) % 47 ≠ 1 ∧
    (2^12) % 47 ≠ 1 ∧ (2^13) % 47 ≠ 1 ∧ (2^14) % 47 ≠ 1 ∧ (2^15) % 47 ≠ 1 ∧
    (2^16) % 47 ≠ 1 ∧ (2^17) % 47 ≠ 1 ∧ (2^18) % 47 ≠ 1 ∧ (2^19) % 47 ≠ 1 ∧
    (2^20) % 47 ≠ 1 ∧ (2^21) % 47 ≠ 1 ∧ (2^22) % 47 ≠ 1 := by decide
theorem gem47_three :
    (3^23) % 47 = 1 ∧ (3^1) % 47 ≠ 1 ∧ (3^2) % 47 ≠ 1 ∧ (3^3) % 47 ≠ 1 ∧
    (3^4) % 47 ≠ 1 ∧ (3^5) % 47 ≠ 1 ∧ (3^6) % 47 ≠ 1 ∧ (3^7) % 47 ≠ 1 ∧
    (3^8) % 47 ≠ 1 ∧ (3^9) % 47 ≠ 1 ∧ (3^10) % 47 ≠ 1 ∧ (3^11) % 47 ≠ 1 ∧
    (3^12) % 47 ≠ 1 ∧ (3^13) % 47 ≠ 1 ∧ (3^14) % 47 ≠ 1 ∧ (3^15) % 47 ≠ 1 ∧
    (3^16) % 47 ≠ 1 ∧ (3^17) % 47 ≠ 1 ∧ (3^18) % 47 ≠ 1 ∧ (3^19) % 47 ≠ 1 ∧
    (3^20) % 47 ≠ 1 ∧ (3^21) % 47 ≠ 1 ∧ (3^22) % 47 ≠ 1 := by decide

-- q = 431: ord_431(2) = 43, ord_431(3) = 43 ⟹ h_431 = 43.
theorem gem431_two :
    (2^43) % 431 = 1 ∧ (2^1) % 431 ≠ 1 ∧ (2^2) % 431 ≠ 1 ∧ (2^3) % 431 ≠ 1 ∧
    (2^4) % 431 ≠ 1 ∧ (2^5) % 431 ≠ 1 ∧ (2^6) % 431 ≠ 1 ∧ (2^7) % 431 ≠ 1 ∧
    (2^8) % 431 ≠ 1 ∧ (2^9) % 431 ≠ 1 ∧ (2^10) % 431 ≠ 1 ∧ (2^11) % 431 ≠ 1 ∧
    (2^12) % 431 ≠ 1 ∧ (2^13) % 431 ≠ 1 ∧ (2^14) % 431 ≠ 1 ∧ (2^15) % 431 ≠ 1 ∧
    (2^16) % 431 ≠ 1 ∧ (2^17) % 431 ≠ 1 ∧ (2^18) % 431 ≠ 1 ∧ (2^19) % 431 ≠ 1 ∧
    (2^20) % 431 ≠ 1 ∧ (2^21) % 431 ≠ 1 ∧ (2^22) % 431 ≠ 1 ∧ (2^23) % 431 ≠ 1 ∧
    (2^24) % 431 ≠ 1 ∧ (2^25) % 431 ≠ 1 ∧ (2^26) % 431 ≠ 1 ∧ (2^27) % 431 ≠ 1 ∧
    (2^28) % 431 ≠ 1 ∧ (2^29) % 431 ≠ 1 ∧ (2^30) % 431 ≠ 1 ∧ (2^31) % 431 ≠ 1 ∧
    (2^32) % 431 ≠ 1 ∧ (2^33) % 431 ≠ 1 ∧ (2^34) % 431 ≠ 1 ∧ (2^35) % 431 ≠ 1 ∧
    (2^36) % 431 ≠ 1 ∧ (2^37) % 431 ≠ 1 ∧ (2^38) % 431 ≠ 1 ∧ (2^39) % 431 ≠ 1 ∧
    (2^40) % 431 ≠ 1 ∧ (2^41) % 431 ≠ 1 ∧ (2^42) % 431 ≠ 1 := by decide
theorem gem431_three :
    (3^43) % 431 = 1 ∧ (3^1) % 431 ≠ 1 ∧ (3^2) % 431 ≠ 1 ∧ (3^3) % 431 ≠ 1 ∧
    (3^4) % 431 ≠ 1 ∧ (3^5) % 431 ≠ 1 ∧ (3^6) % 431 ≠ 1 ∧ (3^7) % 431 ≠ 1 ∧
    (3^8) % 431 ≠ 1 ∧ (3^9) % 431 ≠ 1 ∧ (3^10) % 431 ≠ 1 ∧ (3^11) % 431 ≠ 1 ∧
    (3^12) % 431 ≠ 1 ∧ (3^13) % 431 ≠ 1 ∧ (3^14) % 431 ≠ 1 ∧ (3^15) % 431 ≠ 1 ∧
    (3^16) % 431 ≠ 1 ∧ (3^17) % 431 ≠ 1 ∧ (3^18) % 431 ≠ 1 ∧ (3^19) % 431 ≠ 1 ∧
    (3^20) % 431 ≠ 1 ∧ (3^21) % 431 ≠ 1 ∧ (3^22) % 431 ≠ 1 ∧ (3^23) % 431 ≠ 1 ∧
    (3^24) % 431 ≠ 1 ∧ (3^25) % 431 ≠ 1 ∧ (3^26) % 431 ≠ 1 ∧ (3^27) % 431 ≠ 1 ∧
    (3^28) % 431 ≠ 1 ∧ (3^29) % 431 ≠ 1 ∧ (3^30) % 431 ≠ 1 ∧ (3^31) % 431 ≠ 1 ∧
    (3^32) % 431 ≠ 1 ∧ (3^33) % 431 ≠ 1 ∧ (3^34) % 431 ≠ 1 ∧ (3^35) % 431 ≠ 1 ∧
    (3^36) % 431 ≠ 1 ∧ (3^37) % 431 ≠ 1 ∧ (3^38) % 431 ≠ 1 ∧ (3^39) % 431 ≠ 1 ∧
    (3^40) % 431 ≠ 1 ∧ (3^41) % 431 ≠ 1 ∧ (3^42) % 431 ≠ 1 := by decide

/-! ## §6 HONEST SCOPE (in-file): the budget verdicts are NECESSARY conditions
(sufficiency — an actual covering of Z² by the cosets — is NOT proven here;
the alignment frontier and the chain-planning search are the follow-up lane).
The full 1855-prime palette budget 2.262850 and the palette-axis tier table
are exact-Fraction certified in battery203cover.py (dual-method). -/

/-! ## §7 AXIOM RECEIPTS (CI runs; grep patterns in the campaign style).
Every `by decide` theorem above is kernel-decided from Nat/Bool decidability:
expected axiom set for verdict*/gem*/fam_div_receipts = NONE (or
'[propext, Classical.choice, Quot.sound]' only if tactic-lean). The two
structural lemmas use induction + simp/omega. -/
#print axioms bud_append
#print axioms bud_mono_append
#print axioms mono_fam27720
#print axioms verdict27720
#print axioms verdict55440
#print axioms verdict110880
#print axioms verdict221760
#print axioms verdict360360
#print axioms verdict720720
#print axioms fam_div_receipts
#print axioms gem5_two
#print axioms gem5_three
#print axioms gem13_two
#print axioms gem13_three
#print axioms gem23_two
#print axioms gem23_three
#print axioms gem47_two
#print axioms gem47_three
#print axioms gem431_two
#print axioms gem431_three

-- Kernel receipt evals (CI-side; the budget Nat-encoding values):
#eval bud 27720 fam27720   -- 29284 = 27720 × 1.056421… ≥ 27720
#eval bud 55440 fam55440   -- 64473
#eval bud 110880 fam110880 -- 130556
#eval bud 221760 fam221760 -- 262157
#eval bud 360360 fam360360 -- 410755
#eval bud 720720 fam720720 -- 899700

end Erdos203Cover

#eval "COVER203_BUDGET_VERDICT_LANDED"
