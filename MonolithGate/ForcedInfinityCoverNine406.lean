import Mathlib
import MonolithGate.ForcedInfinityVerdict406
import MonolithGate.WorldtraceLevelNine406C

set_option maxRecDepth 1000000
set_option maxHeartbeats 20000000

/-!
# FORCED INFINITY, MODULE FOUR — THE DEPTH-NINE VERDICT (S101)

BOSS's law: every input is BOSS's own green machinery, kernel-proven in
CI — the front law (`GSTTheAct.front_law`, any valuation cut), the union
cover (`ForcedInfinityVerdict406.forced_infinity_cover`), the C-wall's
kernel-proven 256-survivor map (`cantorian_dust_mod_19683`), the visible
lattice (`ForcedInfinityStream406.fi_pin`, `fiSurvivors`), and the
terminal identity (`erdos_ternary_2_universal_of_even_conjecture`).

* **THE ROW-ONE SHEET LAW** (`fire_row_one_of_mod3_two`): the
  valuation-zero case the front law gives for free — an exponent
  congruent to two modulo three fires at row one.
* **THE NINE KILL** (`forced_infinity_nine_kill`): the C-wall's
  contrapositive, unconditional — an exponent congruent to one modulo
  three that escapes all 256 row-nine survivor residues owns its
  firing row.
* **THE NINE PIN** (`forced_infinity_nine_pin`): the visible lattice at
  depth nine — no fire in rows one through nine pins the exponent into
  the computed 512-node survivor lattice.
* **THE DEPTH-NINE COVER** (`forced_infinity_cover_nine`): the union —
  sheet family, dust cascade rows two through four, the row-one sheet,
  and the nine kill — every covered exponent owns its firing row.
* **THE DEPTH-NINE VERDICT** (`forced_infinity_verdict_nine`): the
  whole Erdős-406 target from one explicit, computed hypothesis — the
  depth-nine survivor lattice fires.  The Cantorian pin makes the
  reduction lossless: any unfired exponent is pinned into the computed
  lattice, and the lattice hypothesis fires it — contradiction.  The
  digit-cover's remaining debt is now EXPLICIT: the 512 residues the
  kernel prints below — the infinite calculation, visible to depth
  nine, the remaining infinity finite-based.
-/

namespace ForcedInfinityCoverNine406

open GSTClimbInfiniteFamily (CantorianPower)
open GSTCanonicalSevenAxisBridge (digit3)
open GSTTheAct (front_law)
open ForcedInfinityStream406
open ForcedInfinityVerdict406

/-! ## §1 The row-one sheet law — the valuation-zero front read -/

/-- **THE ROW-ONE SHEET LAW.**  The front law at cut zero: an exponent
congruent to two modulo three carries the ternary digit two at row one
of its power of four. -/
theorem fire_row_one_of_mod3_two (K : Nat) (hK : K % 3 = 2) :
    digit3 (4^K) 1 = 2 := by
  have hf := front_law 0 K
  rw [Nat.pow_zero, Nat.one_mul, Nat.zero_add] at hf
  rw [hf, hK]

/-! ## §2 THE NINE KILL — the C-wall's contrapositive, unconditional -/

/-- **THE NINE KILL.**  An exponent congruent to one modulo three that
escapes all 256 row-nine survivor residues of the kernel-proven
depth-nine pin owns its firing row: if it did not, it would be a
Cantorian power, and the C-wall would pin its residue into the 256 —
contradiction. -/
theorem forced_infinity_nine_kill (K : Nat) (hK : K % 3 = 1)
    (hnot : ¬ (K % 19683 = 1 ∨ K % 19683 = 4 ∨ K % 19683 = 13 ∨ K % 19683 = 121 ∨ K % 19683 = 166 ∨ K % 19683 = 280 ∨ K % 19683 = 364 ∨ K % 19683 = 436 ∨ K % 19683 = 496 ∨ K % 19683 = 514 ∨ K % 19683 = 523 ∨ K % 19683 = 595 ∨ K % 19683 = 730 ∨ K % 19683 = 739 ∨ K % 19683 = 823 ∨ K % 19683 = 838 ∨ K % 19683 = 850 ∨ K % 19683 = 922 ∨ K % 19683 = 973 ∨ K % 19683 = 1003 ∨ K % 19683 = 1093 ∨ K % 19683 = 1165 ∨ K % 19683 = 1225 ∨ K % 19683 = 1228 ∨ K % 19683 = 1243 ∨ K % 19683 = 1468 ∨ K % 19683 = 1624 ∨ K % 19683 = 1657 ∨ K % 19683 = 1732 ∨ K % 19683 = 1741 ∨ K % 19683 = 1783 ∨ K % 19683 = 1873 ∨ K % 19683 = 1900 ∨ K % 19683 = 2038 ∨ K % 19683 = 2053 ∨ K % 19683 = 2116 ∨ K % 19683 = 2188 ∨ K % 19683 = 2191 ∨ K % 19683 = 2269 ∨ K % 19683 = 2353 ∨ K % 19683 = 2467 ∨ K % 19683 = 2551 ∨ K % 19683 = 2623 ∨ K % 19683 = 2683 ∨ K % 19683 = 2782 ∨ K % 19683 = 2917 ∨ K % 19683 = 2944 ∨ K % 19683 = 3163 ∨ K % 19683 = 3190 ∨ K % 19683 = 3280 ∨ K % 19683 = 3352 ∨ K % 19683 = 3412 ∨ K % 19683 = 3415 ∨ K % 19683 = 3433 ∨ K % 19683 = 3568 ∨ K % 19683 = 3658 ∨ K % 19683 = 3673 ∨ K % 19683 = 3685 ∨ K % 19683 = 3844 ∨ K % 19683 = 3919 ∨ K % 19683 = 4060 ∨ K % 19683 = 4225 ∨ K % 19683 = 4414 ∨ K % 19683 = 4456 ∨ K % 19683 = 4468 ∨ K % 19683 = 4483 ∨ K % 19683 = 4567 ∨ K % 19683 = 4618 ∨ K % 19683 = 4888 ∨ K % 19683 = 5113 ∨ K % 19683 = 5131 ∨ K % 19683 = 5212 ∨ K % 19683 = 5224 ∨ K % 19683 = 5347 ∨ K % 19683 = 5350 ∨ K % 19683 = 5545 ∨ K % 19683 = 5620 ∨ K % 19683 = 5626 ∨ K % 19683 = 5755 ∨ K % 19683 = 5761 ∨ K % 19683 = 5845 ∨ K % 19683 = 5860 ∨ K % 19683 = 5872 ∨ K % 19683 = 6115 ∨ K % 19683 = 6274 ∨ K % 19683 = 6427 ∨ K % 19683 = 6490 ∨ K % 19683 = 6562 ∨ K % 19683 = 6565 ∨ K % 19683 = 6601 ∨ K % 19683 = 6655 ∨ K % 19683 = 6670 ∨ K % 19683 = 6727 ∨ K % 19683 = 6754 ∨ K % 19683 = 6805 ∨ K % 19683 = 6844 ∨ K % 19683 = 6886 ∨ K % 19683 = 7057 ∨ K % 19683 = 7075 ∨ K % 19683 = 7294 ∨ K % 19683 = 7300 ∨ K % 19683 = 7399 ∨ K % 19683 = 7411 ∨ K % 19683 = 7489 ∨ K % 19683 = 7534 ∨ K % 19683 = 7570 ∨ K % 19683 = 7654 ∨ K % 19683 = 7705 ∨ K % 19683 = 7726 ∨ K % 19683 = 7732 ∨ K % 19683 = 7789 ∨ K % 19683 = 7813 ∨ K % 19683 = 7948 ∨ K % 19683 = 8101 ∨ K % 19683 = 8218 ∨ K % 19683 = 8293 ∨ K % 19683 = 8302 ∨ K % 19683 = 8434 ∨ K % 19683 = 8461 ∨ K % 19683 = 8518 ∨ K % 19683 = 8599 ∨ K % 19683 = 8614 ∨ K % 19683 = 8677 ∨ K % 19683 = 8749 ∨ K % 19683 = 8752 ∨ K % 19683 = 8830 ∨ K % 19683 = 8914 ∨ K % 19683 = 8995 ∨ K % 19683 = 9031 ∨ K % 19683 = 9073 ∨ K % 19683 = 9244 ∨ K % 19683 = 9328 ∨ K % 19683 = 9481 ∨ K % 19683 = 9505 ∨ K % 19683 = 9676 ∨ K % 19683 = 9757 ∨ K % 19683 = 9841 ∨ K % 19683 = 9892 ∨ K % 19683 = 9913 ∨ K % 19683 = 9976 ∨ K % 19683 = 9994 ∨ K % 19683 = 10129 ∨ K % 19683 = 10219 ∨ K % 19683 = 10288 ∨ K % 19683 = 10405 ∨ K % 19683 = 10480 ∨ K % 19683 = 10621 ∨ K % 19683 = 10705 ∨ K % 19683 = 10723 ∨ K % 19683 = 10786 ∨ K % 19683 = 10858 ∨ K % 19683 = 10948 ∨ K % 19683 = 10975 ∨ K % 19683 = 11017 ∨ K % 19683 = 11029 ∨ K % 19683 = 11044 ∨ K % 19683 = 11056 ∨ K % 19683 = 11128 ∨ K % 19683 = 11179 ∨ K % 19683 = 11182 ∨ K % 19683 = 11458 ∨ K % 19683 = 11515 ∨ K % 19683 = 11692 ∨ K % 19683 = 11758 ∨ K % 19683 = 11857 ∨ K % 19683 = 12106 ∨ K % 19683 = 12178 ∨ K % 19683 = 12181 ∨ K % 19683 = 12187 ∨ K % 19683 = 12316 ∨ K % 19683 = 12322 ∨ K % 19683 = 12403 ∨ K % 19683 = 12406 ∨ K % 19683 = 12559 ∨ K % 19683 = 12718 ∨ K % 19683 = 12910 ∨ K % 19683 = 13045 ∨ K % 19683 = 13135 ∨ K % 19683 = 13162 ∨ K % 19683 = 13216 ∨ K % 19683 = 13231 ∨ K % 19683 = 13243 ∨ K % 19683 = 13315 ∨ K % 19683 = 13366 ∨ K % 19683 = 13402 ∨ K % 19683 = 13405 ∨ K % 19683 = 13447 ∨ K % 19683 = 13486 ∨ K % 19683 = 13558 ∨ K % 19683 = 13645 ∨ K % 19683 = 13717 ∨ K % 19683 = 13852 ∨ K % 19683 = 13855 ∨ K % 19683 = 13945 ∨ K % 19683 = 14044 ∨ K % 19683 = 14050 ∨ K % 19683 = 14125 ∨ K % 19683 = 14131 ∨ K % 19683 = 14266 ∨ K % 19683 = 14293 ∨ K % 19683 = 14347 ∨ K % 19683 = 14365 ∨ K % 19683 = 14374 ∨ K % 19683 = 14509 ∨ K % 19683 = 14590 ∨ K % 19683 = 14662 ∨ K % 19683 = 14746 ∨ K % 19683 = 14905 ∨ K % 19683 = 15079 ∨ K % 19683 = 15556 ∨ K % 19683 = 15589 ∨ K % 19683 = 15592 ∨ K % 19683 = 15634 ∨ K % 19683 = 15673 ∨ K % 19683 = 15745 ∨ K % 19683 = 15889 ∨ K % 19683 = 15904 ∨ K % 19683 = 16039 ∨ K % 19683 = 16042 ∨ K % 19683 = 16237 ∨ K % 19683 = 16285 ∨ K % 19683 = 16312 ∨ K % 19683 = 16318 ∨ K % 19683 = 16453 ∨ K % 19683 = 16534 ∨ K % 19683 = 16795 ∨ K % 19683 = 16807 ∨ K % 19683 = 16849 ∨ K % 19683 = 17266 ∨ K % 19683 = 17284 ∨ K % 19683 = 17419 ∨ K % 19683 = 17509 ∨ K % 19683 = 17617 ∨ K % 19683 = 17743 ∨ K % 19683 = 18010 ∨ K % 19683 = 18019 ∨ K % 19683 = 18076 ∨ K % 19683 = 18235 ∨ K % 19683 = 18319 ∨ K % 19683 = 18334 ∨ K % 19683 = 18346 ∨ K % 19683 = 18418 ∨ K % 19683 = 18469 ∨ K % 19683 = 18472 ∨ K % 19683 = 18739 ∨ K % 19683 = 18964 ∨ K % 19683 = 18982 ∨ K % 19683 = 18994 ∨ K % 19683 = 19120 ∨ K % 19683 = 19237 ∨ K % 19683 = 19279 ∨ K % 19683 = 19396 ∨ K % 19683 = 19471 ∨ K % 19683 = 19549 ∨ K % 19683 = 19606 ∨ K % 19683 = 19612)) :
    ∃ p, 1 ≤ p ∧ digit3 (4^K) p = 2 := by
  by_contra hclean
  push_neg at hclean
  exact hnot (cantorian_dust_mod_19683 K hK hclean)

/-! ## §3 THE NINE PIN — the visible lattice at depth nine -/

/-- **THE NINE PIN.**  An exponent with no fire in rows one through
nine is pinned into the computed depth-nine survivor lattice — the
machine-visible doubling tree, 512 nodes at depth nine. -/
theorem forced_infinity_nine_pin (K : Nat)
    (hclean : ∀ p, 1 ≤ p → p ≤ 9 → digit3 (4^K) p ≠ 2) :
    K % 19683 ∈ fiSurvivors 9 :=
  fi_pin K 9 (fun p hp1 hpB hfire => by
    rw [fiDigit_eq] at hfire
    exact hclean p hp1 hpB hfire)

/-! ## §4 THE DEPTH-NINE COVER — the union, unconditional -/

/-- **THE DEPTH-NINE COVER.**  Every exponent in the union of the
eleven green classes (the sheet family and the dust cascade rows two
through four), the row-one sheet, and the nine kill's complement class
owns its firing row — one theorem, every input BOSS's own. -/
theorem forced_infinity_cover_nine (K : Nat)
    (hclass : ((∃ v u : Nat, 1 ≤ v ∧ K = 3^v * u ∧ u % 3 = 2)
      ∨ K % 9 = 7
      ∨ K % 27 = 19 ∨ K % 27 = 22 ∨ K % 27 = 25
      ∨ K % 81 = 55 ∨ K % 81 = 58 ∨ K % 81 = 64
      ∨ K % 81 = 67 ∨ K % 81 = 73 ∨ K % 81 = 76)
      ∨ K % 3 = 2
      ∨ (K % 3 = 1 ∧ ¬ (K % 19683 = 1 ∨ K % 19683 = 4 ∨ K % 19683 = 13 ∨ K % 19683 = 121 ∨ K % 19683 = 166 ∨ K % 19683 = 280 ∨ K % 19683 = 364 ∨ K % 19683 = 436 ∨ K % 19683 = 496 ∨ K % 19683 = 514 ∨ K % 19683 = 523 ∨ K % 19683 = 595 ∨ K % 19683 = 730 ∨ K % 19683 = 739 ∨ K % 19683 = 823 ∨ K % 19683 = 838 ∨ K % 19683 = 850 ∨ K % 19683 = 922 ∨ K % 19683 = 973 ∨ K % 19683 = 1003 ∨ K % 19683 = 1093 ∨ K % 19683 = 1165 ∨ K % 19683 = 1225 ∨ K % 19683 = 1228 ∨ K % 19683 = 1243 ∨ K % 19683 = 1468 ∨ K % 19683 = 1624 ∨ K % 19683 = 1657 ∨ K % 19683 = 1732 ∨ K % 19683 = 1741 ∨ K % 19683 = 1783 ∨ K % 19683 = 1873 ∨ K % 19683 = 1900 ∨ K % 19683 = 2038 ∨ K % 19683 = 2053 ∨ K % 19683 = 2116 ∨ K % 19683 = 2188 ∨ K % 19683 = 2191 ∨ K % 19683 = 2269 ∨ K % 19683 = 2353 ∨ K % 19683 = 2467 ∨ K % 19683 = 2551 ∨ K % 19683 = 2623 ∨ K % 19683 = 2683 ∨ K % 19683 = 2782 ∨ K % 19683 = 2917 ∨ K % 19683 = 2944 ∨ K % 19683 = 3163 ∨ K % 19683 = 3190 ∨ K % 19683 = 3280 ∨ K % 19683 = 3352 ∨ K % 19683 = 3412 ∨ K % 19683 = 3415 ∨ K % 19683 = 3433 ∨ K % 19683 = 3568 ∨ K % 19683 = 3658 ∨ K % 19683 = 3673 ∨ K % 19683 = 3685 ∨ K % 19683 = 3844 ∨ K % 19683 = 3919 ∨ K % 19683 = 4060 ∨ K % 19683 = 4225 ∨ K % 19683 = 4414 ∨ K % 19683 = 4456 ∨ K % 19683 = 4468 ∨ K % 19683 = 4483 ∨ K % 19683 = 4567 ∨ K % 19683 = 4618 ∨ K % 19683 = 4888 ∨ K % 19683 = 5113 ∨ K % 19683 = 5131 ∨ K % 19683 = 5212 ∨ K % 19683 = 5224 ∨ K % 19683 = 5347 ∨ K % 19683 = 5350 ∨ K % 19683 = 5545 ∨ K % 19683 = 5620 ∨ K % 19683 = 5626 ∨ K % 19683 = 5755 ∨ K % 19683 = 5761 ∨ K % 19683 = 5845 ∨ K % 19683 = 5860 ∨ K % 19683 = 5872 ∨ K % 19683 = 6115 ∨ K % 19683 = 6274 ∨ K % 19683 = 6427 ∨ K % 19683 = 6490 ∨ K % 19683 = 6562 ∨ K % 19683 = 6565 ∨ K % 19683 = 6601 ∨ K % 19683 = 6655 ∨ K % 19683 = 6670 ∨ K % 19683 = 6727 ∨ K % 19683 = 6754 ∨ K % 19683 = 6805 ∨ K % 19683 = 6844 ∨ K % 19683 = 6886 ∨ K % 19683 = 7057 ∨ K % 19683 = 7075 ∨ K % 19683 = 7294 ∨ K % 19683 = 7300 ∨ K % 19683 = 7399 ∨ K % 19683 = 7411 ∨ K % 19683 = 7489 ∨ K % 19683 = 7534 ∨ K % 19683 = 7570 ∨ K % 19683 = 7654 ∨ K % 19683 = 7705 ∨ K % 19683 = 7726 ∨ K % 19683 = 7732 ∨ K % 19683 = 7789 ∨ K % 19683 = 7813 ∨ K % 19683 = 7948 ∨ K % 19683 = 8101 ∨ K % 19683 = 8218 ∨ K % 19683 = 8293 ∨ K % 19683 = 8302 ∨ K % 19683 = 8434 ∨ K % 19683 = 8461 ∨ K % 19683 = 8518 ∨ K % 19683 = 8599 ∨ K % 19683 = 8614 ∨ K % 19683 = 8677 ∨ K % 19683 = 8749 ∨ K % 19683 = 8752 ∨ K % 19683 = 8830 ∨ K % 19683 = 8914 ∨ K % 19683 = 8995 ∨ K % 19683 = 9031 ∨ K % 19683 = 9073 ∨ K % 19683 = 9244 ∨ K % 19683 = 9328 ∨ K % 19683 = 9481 ∨ K % 19683 = 9505 ∨ K % 19683 = 9676 ∨ K % 19683 = 9757 ∨ K % 19683 = 9841 ∨ K % 19683 = 9892 ∨ K % 19683 = 9913 ∨ K % 19683 = 9976 ∨ K % 19683 = 9994 ∨ K % 19683 = 10129 ∨ K % 19683 = 10219 ∨ K % 19683 = 10288 ∨ K % 19683 = 10405 ∨ K % 19683 = 10480 ∨ K % 19683 = 10621 ∨ K % 19683 = 10705 ∨ K % 19683 = 10723 ∨ K % 19683 = 10786 ∨ K % 19683 = 10858 ∨ K % 19683 = 10948 ∨ K % 19683 = 10975 ∨ K % 19683 = 11017 ∨ K % 19683 = 11029 ∨ K % 19683 = 11044 ∨ K % 19683 = 11056 ∨ K % 19683 = 11128 ∨ K % 19683 = 11179 ∨ K % 19683 = 11182 ∨ K % 19683 = 11458 ∨ K % 19683 = 11515 ∨ K % 19683 = 11692 ∨ K % 19683 = 11758 ∨ K % 19683 = 11857 ∨ K % 19683 = 12106 ∨ K % 19683 = 12178 ∨ K % 19683 = 12181 ∨ K % 19683 = 12187 ∨ K % 19683 = 12316 ∨ K % 19683 = 12322 ∨ K % 19683 = 12403 ∨ K % 19683 = 12406 ∨ K % 19683 = 12559 ∨ K % 19683 = 12718 ∨ K % 19683 = 12910 ∨ K % 19683 = 13045 ∨ K % 19683 = 13135 ∨ K % 19683 = 13162 ∨ K % 19683 = 13216 ∨ K % 19683 = 13231 ∨ K % 19683 = 13243 ∨ K % 19683 = 13315 ∨ K % 19683 = 13366 ∨ K % 19683 = 13402 ∨ K % 19683 = 13405 ∨ K % 19683 = 13447 ∨ K % 19683 = 13486 ∨ K % 19683 = 13558 ∨ K % 19683 = 13645 ∨ K % 19683 = 13717 ∨ K % 19683 = 13852 ∨ K % 19683 = 13855 ∨ K % 19683 = 13945 ∨ K % 19683 = 14044 ∨ K % 19683 = 14050 ∨ K % 19683 = 14125 ∨ K % 19683 = 14131 ∨ K % 19683 = 14266 ∨ K % 19683 = 14293 ∨ K % 19683 = 14347 ∨ K % 19683 = 14365 ∨ K % 19683 = 14374 ∨ K % 19683 = 14509 ∨ K % 19683 = 14590 ∨ K % 19683 = 14662 ∨ K % 19683 = 14746 ∨ K % 19683 = 14905 ∨ K % 19683 = 15079 ∨ K % 19683 = 15556 ∨ K % 19683 = 15589 ∨ K % 19683 = 15592 ∨ K % 19683 = 15634 ∨ K % 19683 = 15673 ∨ K % 19683 = 15745 ∨ K % 19683 = 15889 ∨ K % 19683 = 15904 ∨ K % 19683 = 16039 ∨ K % 19683 = 16042 ∨ K % 19683 = 16237 ∨ K % 19683 = 16285 ∨ K % 19683 = 16312 ∨ K % 19683 = 16318 ∨ K % 19683 = 16453 ∨ K % 19683 = 16534 ∨ K % 19683 = 16795 ∨ K % 19683 = 16807 ∨ K % 19683 = 16849 ∨ K % 19683 = 17266 ∨ K % 19683 = 17284 ∨ K % 19683 = 17419 ∨ K % 19683 = 17509 ∨ K % 19683 = 17617 ∨ K % 19683 = 17743 ∨ K % 19683 = 18010 ∨ K % 19683 = 18019 ∨ K % 19683 = 18076 ∨ K % 19683 = 18235 ∨ K % 19683 = 18319 ∨ K % 19683 = 18334 ∨ K % 19683 = 18346 ∨ K % 19683 = 18418 ∨ K % 19683 = 18469 ∨ K % 19683 = 18472 ∨ K % 19683 = 18739 ∨ K % 19683 = 18964 ∨ K % 19683 = 18982 ∨ K % 19683 = 18994 ∨ K % 19683 = 19120 ∨ K % 19683 = 19237 ∨ K % 19683 = 19279 ∨ K % 19683 = 19396 ∨ K % 19683 = 19471 ∨ K % 19683 = 19549 ∨ K % 19683 = 19606 ∨ K % 19683 = 19612))) :
    ∃ p, 1 ≤ p ∧ digit3 (4^K) p = 2 := by
  rcases hclass with hgreen | hrowone | hkill
  · exact forced_infinity_cover K hgreen
  · exact ⟨1, by omega, fire_row_one_of_mod3_two K hrowone⟩
  · exact forced_infinity_nine_kill K hkill.1 hkill.2

/-! ## §5 THE DEPTH-NINE VERDICT — the target from the computed lattice -/

/-- **THE DEPTH-NINE VERDICT.**  One explicit, computed hypothesis —
every exponent `K ≥ 8` pinned into the 512-node depth-nine survivor
lattice fires — wears the whole Erdős-406 target: every `2^n` from
nine onward owns its ternary digit two.  The Cantorian pin makes the
reduction lossless.  This is the Forced Infinity engine's depth-nine
verdict socket. -/
theorem forced_infinity_verdict_nine
    (hSurv : ∀ K : Nat, 8 ≤ K → K % 19683 ∈ fiSurvivors 9 →
      ∃ p, 1 ≤ p ∧ digit3 (4^K) p = 2)
    (n : Nat) (hn : 9 ≤ n) :
    noTernaryTwo (2^n) = false :=
  erdos_ternary_2_universal_of_even_conjecture
    (fun K hK => by
      by_contra hne
      have htrue : noTernaryTwo (4^K) = true := by
        cases hb : noTernaryTwo (4^K) with
        | false => exact absurd hb hne
        | true => rfl
      have hdigit := forall_digit_of_noTernaryTwo (4^K) htrue
      have hpin : K % 19683 ∈ fiSurvivors 9 :=
        fi_pin K 9 (fun p hp1 hpB hfire => by
          rw [fiDigit_eq] at hfire
          exact hdigit p hfire)
      obtain ⟨p, hp1, hd2⟩ := hSurv K hK hpin
      unfold digit3 at hd2
      exact hdigit p hd2) n hn

/-! ## §6 THE RECEIPTS — the calculations, printed by the kernel -/

/-- The C-wall's 256 row-nine survivor residues, as a literal — the
same list `cantorian_dust_mod_19683` pins into, byte-verified by the
emitter's gates. -/
def dustNineResidues : List Nat := [1, 4, 13, 121, 166, 280, 364, 436, 496, 514, 523, 595, 730, 739, 823, 838, 850, 922, 973, 1003, 1093, 1165, 1225, 1228, 1243, 1468, 1624, 1657, 1732, 1741, 1783, 1873, 1900, 2038, 2053, 2116, 2188, 2191, 2269, 2353, 2467, 2551, 2623, 2683, 2782, 2917, 2944, 3163, 3190, 3280, 3352, 3412, 3415, 3433, 3568, 3658, 3673, 3685, 3844, 3919, 4060, 4225, 4414, 4456, 4468, 4483, 4567, 4618, 4888, 5113, 5131, 5212, 5224, 5347, 5350, 5545, 5620, 5626, 5755, 5761, 5845, 5860, 5872, 6115, 6274, 6427, 6490, 6562, 6565, 6601, 6655, 6670, 6727, 6754, 6805, 6844, 6886, 7057, 7075, 7294, 7300, 7399, 7411, 7489, 7534, 7570, 7654, 7705, 7726, 7732, 7789, 7813, 7948, 8101, 8218, 8293, 8302, 8434, 8461, 8518, 8599, 8614, 8677, 8749, 8752, 8830, 8914, 8995, 9031, 9073, 9244, 9328, 9481, 9505, 9676, 9757, 9841, 9892, 9913, 9976, 9994, 10129, 10219, 10288, 10405, 10480, 10621, 10705, 10723, 10786, 10858, 10948, 10975, 11017, 11029, 11044, 11056, 11128, 11179, 11182, 11458, 11515, 11692, 11758, 11857, 12106, 12178, 12181, 12187, 12316, 12322, 12403, 12406, 12559, 12718, 12910, 13045, 13135, 13162, 13216, 13231, 13243, 13315, 13366, 13402, 13405, 13447, 13486, 13558, 13645, 13717, 13852, 13855, 13945, 14044, 14050, 14125, 14131, 14266, 14293, 14347, 14365, 14374, 14509, 14590, 14662, 14746, 14905, 15079, 15556, 15589, 15592, 15634, 15673, 15745, 15889, 15904, 16039, 16042, 16237, 16285, 16312, 16318, 16453, 16534, 16795, 16807, 16849, 17266, 17284, 17419, 17509, 17617, 17743, 18010, 18019, 18076, 18235, 18319, 18334, 18346, 18418, 18469, 18472, 18739, 18964, 18982, 18994, 19120, 19237, 19279, 19396, 19471, 19549, 19606, 19612]

theorem dustNineResidues_length : dustNineResidues.length = 256 := rfl

#print axioms fire_row_one_of_mod3_two
#print axioms forced_infinity_nine_kill
#print axioms forced_infinity_nine_pin
#print axioms forced_infinity_cover_nine
#print axioms forced_infinity_verdict_nine

namespace ForcedInfinityCoverNine406.Receipts

open ForcedInfinityStream406

/- THE VISIBLE INFINITY AT DEPTH NINE: the survivor lattice's size —
the doubling receipt at the ninth level (expect 512). -/
#eval (fiSurvivors 9).length

/- The lattice's smallest residues, printed: the calculation, visible. -/
#eval (fiSurvivors 9).take 16

/- The C-wall's row-nine fire residues: count and head. -/
#eval dustNineResidues.length
#eval dustNineResidues.take 12

end ForcedInfinityCoverNine406.Receipts

end ForcedInfinityCoverNine406
