import Mathlib
import MonolithGate.MahlerRider406

/-!
# THE RIDER PIN LADDER, DEEP (S103)

The six-family rider pin, seven levels deeper.  The kernel-green socket
`MahlerRider406.mahler_sharp_iff_no_six_family_rider` reduces `MahlerSharp`
to the non-existence of a `RiderGE` at the six heads `{1, 2, 4, 5, 7, 8}`;
`MahlerRider406.rider_six_family_pin` pins every admissible rider into six
explicit classes modulo 27.  This module extends that pin through every
level from mod 81 (depth 4) to mod 2187 (depth 7): at each depth, a rider
lives in ONE explicit residue class per head — the pinned streams are the
Lean-kernel face of the transcendence wall the council measured (every
Padé lane dead, the stream equidistributed, no rider below 3^2001 by the
two-method Python receipts).

Every proof mirrors a green corpus pattern: the coefficient pin mirrors
`MahlerRider406.rider_c_mod81_pin` (the tower stabilization plus the
witness arithmetic), the u-pin mirrors `MahlerRider406.rider_depth_one`
(the inverse certificate), and the six-family reduction mirrors
`MahlerRider406.rider_six_family_pin` (the per-head norm_num rewrite plus
dvd arithmetic).

The tower coefficient values are kernel-decided (`decide` on the exact
division definition, the exponentiation law held at threshold 1000 —
every kernel exponent 4^(3^s) with s ≤ 6 stays under 1000), and the
division values were cross-verified against
the cube recurrence `GSTTowerFire.c_succ_eq` offline (G1).  The residues
were cross-verified by the inverse-residue and witness+coherence methods
(M1/M2), and the depth-4 classes `{58, 53, 43, 38, 28, 23}` reduce mod 27
to the green classes `{4, 26, 16, 11, 1, 23}` (G5).
-/

namespace MahlerRiderPins406

open MahlerRider406 (RiderGE six_head_iff rider_c_mod81_pin)
open MahlerDiagonal406 (D)

set_option maxHeartbeats 20000000
set_option maxRecDepth 1000000
set_option exponentiation.threshold 1000

/-! ### Depth 4 — mod 81 -/

theorem rider_u_pin_depth_4 (a u : Nat) (h : RiderGE a u) :
    (81:ℤ) ∣ ((u:ℤ) - 38 * (2 * (a:ℤ) - 9)) := by
  have hp0 := rider_c_mod81_pin a u 4 (by omega) h
  rw [show (3:ℤ)^(3+1) = 81 from by norm_num] at hp0
  obtain ⟨k, hk⟩ := hp0
  refine ⟨38 * k - 15 * (u:ℤ), ?_⟩
  rw [show ((u:ℤ) - 38 * (2 * (a:ℤ) - 9))
      = 38 * (32 * (u:ℤ) - (2 * (a:ℤ) - 9)) - 81 * 15 * (u:ℤ) from by
      have hmul : (1:ℤ) + 81 * 15 = 2 * 16 * 38 := by norm_num
      linear_combination (u:ℤ) * hmul]
  rw [hk]
  ring

theorem rider_six_family_pin_depth_4 (a u : Nat) (ha : a < 9)
    (hA : ¬ 3 ∣ a) (h : RiderGE a u) :
    (a = 1 ∧ (81:ℤ) ∣ ((u:ℤ) - 58)) ∨ (a = 2 ∧ (81:ℤ) ∣ ((u:ℤ) - 53)) ∨ (a = 4 ∧ (81:ℤ) ∣ ((u:ℤ) - 43)) ∨ (a = 5 ∧ (81:ℤ) ∣ ((u:ℤ) - 38)) ∨ (a = 7 ∧ (81:ℤ) ∣ ((u:ℤ) - 28)) ∨ (a = 8 ∧ (81:ℤ) ∣ ((u:ℤ) - 23)) := by
  have hp := rider_u_pin_depth_4 a u h
  have hsix : a = 1 ∨ a = 2 ∨ a = 4 ∨ a = 5 ∨ a = 7 ∨ a = 8 :=
    (six_head_iff a).mp ⟨ha, hA⟩
  rcases hsix with rfl | rfl | rfl | rfl | rfl | rfl
  · refine Or.inl ⟨rfl, ?_⟩
    have heq : ((u:ℤ) - 38 * (2 * ((1:Nat):ℤ) - 9))
        = ((u:ℤ) + 7 * 38) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 58) = ((u:ℤ) + 7 * 38)
        + (81:ℤ) * -4 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inl ⟨rfl, ?_⟩)
    have heq : ((u:ℤ) - 38 * (2 * ((2:Nat):ℤ) - 9))
        = ((u:ℤ) + 5 * 38) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 53) = ((u:ℤ) + 5 * 38)
        + (81:ℤ) * -3 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))
    have heq : ((u:ℤ) - 38 * (2 * ((4:Nat):ℤ) - 9))
        = ((u:ℤ) + 1 * 38) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 43) = ((u:ℤ) + 1 * 38)
        + (81:ℤ) * -1 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩)))
    have heq : ((u:ℤ) - 38 * (2 * ((5:Nat):ℤ) - 9))
        = ((u:ℤ) - 1 * 38) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 38) = ((u:ℤ) - 1 * 38)
        + (81:ℤ) * 0 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))))
    have heq : ((u:ℤ) - 38 * (2 * ((7:Nat):ℤ) - 9))
        = ((u:ℤ) - 5 * 38) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 28) = ((u:ℤ) - 5 * 38)
        + (81:ℤ) * 2 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, ?_⟩))))
    have heq : ((u:ℤ) - 38 * (2 * ((8:Nat):ℤ) - 9))
        = ((u:ℤ) - 7 * 38) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 23) = ((u:ℤ) - 7 * 38)
        + (81:ℤ) * 3 from by ring]
    exact hp.add (dvd_mul_right _ _)

/-! ### Depth 5 — mod 243 -/

theorem rider_c_mod_pin_depth_5 (a u : Nat) (h : RiderGE a u) :
    (243:ℤ) ∣ (2 * 178 * (u:ℤ) - (2 * (a:ℤ) - 9)) := by
  have hD : (3:ℤ)^(4+1) ∣ D a u 4 := h 4
  rw [show (3:ℤ)^(4+1) = 243 from by norm_num] at hD
  obtain ⟨k, hk⟩ := hD
  have hcs : (243:ℤ) ∣ ((GSTTowerFire.c 4 : ℤ) - 178) := by
    have hc : GSTTowerFire.c 4 % 243 = 178 := by decide
    have hdm := Nat.div_add_mod (GSTTowerFire.c 4) 243
    rw [hc] at hdm
    refine ⟨((GSTTowerFire.c 4 / 243 : ℕ) : ℤ), ?_⟩
    have hcast : ((243 : ℕ) : ℤ) = 243 := by norm_num
    have hdm' : ((GSTTowerFire.c 4 : ℤ)) =
        ((243 : ℕ) : ℤ) * ((GSTTowerFire.c 4 / 243 : ℕ) : ℤ) + 178 := by
      exact_mod_cast hdm.symm
    rw [hcast] at hdm'
    linear_combination hdm'
  obtain ⟨w, hw⟩ := hcs
  refine ⟨k - 2 * (u:ℤ) * w, ?_⟩
  have hId : 2 * 178 * (u:ℤ) - (2 * (a:ℤ) - 9)
      = D a u 4 - 2 * (u:ℤ) * ((GSTTowerFire.c 4 : ℤ) - 178) := by
    unfold D
    ring
  rw [hId, hk, hw]
  ring

theorem rider_u_pin_depth_5 (a u : Nat) (h : RiderGE a u) :
    (243:ℤ) ∣ ((u:ℤ) - 200 * (2 * (a:ℤ) - 9)) := by
  have hp := rider_c_mod_pin_depth_5 a u h
  obtain ⟨k, hk⟩ := hp
  refine ⟨200 * k - 293 * (u:ℤ), ?_⟩
  rw [show ((u:ℤ) - 200 * (2 * (a:ℤ) - 9))
      = 200 * (2 * 178 * (u:ℤ) - (2 * (a:ℤ) - 9))
        - 243 * 293 * (u:ℤ) from by
      have hmul : (1:ℤ) + 243 * 293 = 2 * 178 * 200 := by norm_num
      linear_combination (u:ℤ) * hmul]
  rw [hk]
  ring

theorem rider_six_family_pin_depth_5 (a u : Nat) (ha : a < 9)
    (hA : ¬ 3 ∣ a) (h : RiderGE a u) :
    (a = 1 ∧ (243:ℤ) ∣ ((u:ℤ) - 58)) ∨ (a = 2 ∧ (243:ℤ) ∣ ((u:ℤ) - 215)) ∨ (a = 4 ∧ (243:ℤ) ∣ ((u:ℤ) - 43)) ∨ (a = 5 ∧ (243:ℤ) ∣ ((u:ℤ) - 200)) ∨ (a = 7 ∧ (243:ℤ) ∣ ((u:ℤ) - 28)) ∨ (a = 8 ∧ (243:ℤ) ∣ ((u:ℤ) - 185)) := by
  have hp := rider_u_pin_depth_5 a u h
  have hsix : a = 1 ∨ a = 2 ∨ a = 4 ∨ a = 5 ∨ a = 7 ∨ a = 8 :=
    (six_head_iff a).mp ⟨ha, hA⟩
  rcases hsix with rfl | rfl | rfl | rfl | rfl | rfl
  · refine Or.inl ⟨rfl, ?_⟩
    have heq : ((u:ℤ) - 200 * (2 * ((1:Nat):ℤ) - 9))
        = ((u:ℤ) + 7 * 200) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 58) = ((u:ℤ) + 7 * 200)
        + (243:ℤ) * -6 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inl ⟨rfl, ?_⟩)
    have heq : ((u:ℤ) - 200 * (2 * ((2:Nat):ℤ) - 9))
        = ((u:ℤ) + 5 * 200) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 215) = ((u:ℤ) + 5 * 200)
        + (243:ℤ) * -5 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))
    have heq : ((u:ℤ) - 200 * (2 * ((4:Nat):ℤ) - 9))
        = ((u:ℤ) + 1 * 200) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 43) = ((u:ℤ) + 1 * 200)
        + (243:ℤ) * -1 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩)))
    have heq : ((u:ℤ) - 200 * (2 * ((5:Nat):ℤ) - 9))
        = ((u:ℤ) - 1 * 200) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 200) = ((u:ℤ) - 1 * 200)
        + (243:ℤ) * 0 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))))
    have heq : ((u:ℤ) - 200 * (2 * ((7:Nat):ℤ) - 9))
        = ((u:ℤ) - 5 * 200) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 28) = ((u:ℤ) - 5 * 200)
        + (243:ℤ) * 4 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, ?_⟩))))
    have heq : ((u:ℤ) - 200 * (2 * ((8:Nat):ℤ) - 9))
        = ((u:ℤ) - 7 * 200) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 185) = ((u:ℤ) - 7 * 200)
        + (243:ℤ) * 5 from by ring]
    exact hp.add (dvd_mul_right _ _)

/-! ### Depth 6 — mod 729 -/

theorem rider_c_mod_pin_depth_6 (a u : Nat) (h : RiderGE a u) :
    (729:ℤ) ∣ (2 * 664 * (u:ℤ) - (2 * (a:ℤ) - 9)) := by
  have hD : (3:ℤ)^(5+1) ∣ D a u 5 := h 5
  rw [show (3:ℤ)^(5+1) = 729 from by norm_num] at hD
  obtain ⟨k, hk⟩ := hD
  have hcs : (729:ℤ) ∣ ((GSTTowerFire.c 5 : ℤ) - 664) := by
    have hc : GSTTowerFire.c 5 % 729 = 664 := by decide
    have hdm := Nat.div_add_mod (GSTTowerFire.c 5) 729
    rw [hc] at hdm
    refine ⟨((GSTTowerFire.c 5 / 729 : ℕ) : ℤ), ?_⟩
    have hcast : ((729 : ℕ) : ℤ) = 729 := by norm_num
    have hdm' : ((GSTTowerFire.c 5 : ℤ)) =
        ((729 : ℕ) : ℤ) * ((GSTTowerFire.c 5 / 729 : ℕ) : ℤ) + 664 := by
      exact_mod_cast hdm.symm
    rw [hcast] at hdm'
    linear_combination hdm'
  obtain ⟨w, hw⟩ := hcs
  refine ⟨k - 2 * (u:ℤ) * w, ?_⟩
  have hId : 2 * 664 * (u:ℤ) - (2 * (a:ℤ) - 9)
      = D a u 5 - 2 * (u:ℤ) * ((GSTTowerFire.c 5 : ℤ) - 664) := by
    unfold D
    ring
  rw [hId, hk, hw]
  ring

theorem rider_u_pin_depth_6 (a u : Nat) (h : RiderGE a u) :
    (729:ℤ) ∣ ((u:ℤ) - 443 * (2 * (a:ℤ) - 9)) := by
  have hp := rider_c_mod_pin_depth_6 a u h
  obtain ⟨k, hk⟩ := hp
  refine ⟨443 * k - 807 * (u:ℤ), ?_⟩
  rw [show ((u:ℤ) - 443 * (2 * (a:ℤ) - 9))
      = 443 * (2 * 664 * (u:ℤ) - (2 * (a:ℤ) - 9))
        - 729 * 807 * (u:ℤ) from by
      have hmul : (1:ℤ) + 729 * 807 = 2 * 664 * 443 := by norm_num
      linear_combination (u:ℤ) * hmul]
  rw [hk]
  ring

theorem rider_six_family_pin_depth_6 (a u : Nat) (ha : a < 9)
    (hA : ¬ 3 ∣ a) (h : RiderGE a u) :
    (a = 1 ∧ (729:ℤ) ∣ ((u:ℤ) - 544)) ∨ (a = 2 ∧ (729:ℤ) ∣ ((u:ℤ) - 701)) ∨ (a = 4 ∧ (729:ℤ) ∣ ((u:ℤ) - 286)) ∨ (a = 5 ∧ (729:ℤ) ∣ ((u:ℤ) - 443)) ∨ (a = 7 ∧ (729:ℤ) ∣ ((u:ℤ) - 28)) ∨ (a = 8 ∧ (729:ℤ) ∣ ((u:ℤ) - 185)) := by
  have hp := rider_u_pin_depth_6 a u h
  have hsix : a = 1 ∨ a = 2 ∨ a = 4 ∨ a = 5 ∨ a = 7 ∨ a = 8 :=
    (six_head_iff a).mp ⟨ha, hA⟩
  rcases hsix with rfl | rfl | rfl | rfl | rfl | rfl
  · refine Or.inl ⟨rfl, ?_⟩
    have heq : ((u:ℤ) - 443 * (2 * ((1:Nat):ℤ) - 9))
        = ((u:ℤ) + 7 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 544) = ((u:ℤ) + 7 * 443)
        + (729:ℤ) * -5 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inl ⟨rfl, ?_⟩)
    have heq : ((u:ℤ) - 443 * (2 * ((2:Nat):ℤ) - 9))
        = ((u:ℤ) + 5 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 701) = ((u:ℤ) + 5 * 443)
        + (729:ℤ) * -4 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))
    have heq : ((u:ℤ) - 443 * (2 * ((4:Nat):ℤ) - 9))
        = ((u:ℤ) + 1 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 286) = ((u:ℤ) + 1 * 443)
        + (729:ℤ) * -1 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩)))
    have heq : ((u:ℤ) - 443 * (2 * ((5:Nat):ℤ) - 9))
        = ((u:ℤ) - 1 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 443) = ((u:ℤ) - 1 * 443)
        + (729:ℤ) * 0 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))))
    have heq : ((u:ℤ) - 443 * (2 * ((7:Nat):ℤ) - 9))
        = ((u:ℤ) - 5 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 28) = ((u:ℤ) - 5 * 443)
        + (729:ℤ) * 3 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, ?_⟩))))
    have heq : ((u:ℤ) - 443 * (2 * ((8:Nat):ℤ) - 9))
        = ((u:ℤ) - 7 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 185) = ((u:ℤ) - 7 * 443)
        + (729:ℤ) * 4 from by ring]
    exact hp.add (dvd_mul_right _ _)

/-! ### Depth 7 — mod 2187 -/

theorem rider_c_mod_pin_depth_7 (a u : Nat) (h : RiderGE a u) :
    (2187:ℤ) ∣ (2 * 664 * (u:ℤ) - (2 * (a:ℤ) - 9)) := by
  have hD : (3:ℤ)^(6+1) ∣ D a u 6 := h 6
  rw [show (3:ℤ)^(6+1) = 2187 from by norm_num] at hD
  obtain ⟨k, hk⟩ := hD
  have hcs : (2187:ℤ) ∣ ((GSTTowerFire.c 6 : ℤ) - 664) := by
    have hc : GSTTowerFire.c 6 % 2187 = 664 := by decide
    have hdm := Nat.div_add_mod (GSTTowerFire.c 6) 2187
    rw [hc] at hdm
    refine ⟨((GSTTowerFire.c 6 / 2187 : ℕ) : ℤ), ?_⟩
    have hcast : ((2187 : ℕ) : ℤ) = 2187 := by norm_num
    have hdm' : ((GSTTowerFire.c 6 : ℤ)) =
        ((2187 : ℕ) : ℤ) * ((GSTTowerFire.c 6 / 2187 : ℕ) : ℤ) + 664 := by
      exact_mod_cast hdm.symm
    rw [hcast] at hdm'
    linear_combination hdm'
  obtain ⟨w, hw⟩ := hcs
  refine ⟨k - 2 * (u:ℤ) * w, ?_⟩
  have hId : 2 * 664 * (u:ℤ) - (2 * (a:ℤ) - 9)
      = D a u 6 - 2 * (u:ℤ) * ((GSTTowerFire.c 6 : ℤ) - 664) := by
    unfold D
    ring
  rw [hId, hk, hw]
  ring

theorem rider_u_pin_depth_7 (a u : Nat) (h : RiderGE a u) :
    (2187:ℤ) ∣ ((u:ℤ) - 443 * (2 * (a:ℤ) - 9)) := by
  have hp := rider_c_mod_pin_depth_7 a u h
  obtain ⟨k, hk⟩ := hp
  refine ⟨443 * k - 269 * (u:ℤ), ?_⟩
  rw [show ((u:ℤ) - 443 * (2 * (a:ℤ) - 9))
      = 443 * (2 * 664 * (u:ℤ) - (2 * (a:ℤ) - 9))
        - 2187 * 269 * (u:ℤ) from by
      have hmul : (1:ℤ) + 2187 * 269 = 2 * 664 * 443 := by norm_num
      linear_combination (u:ℤ) * hmul]
  rw [hk]
  ring

theorem rider_six_family_pin_depth_7 (a u : Nat) (ha : a < 9)
    (hA : ¬ 3 ∣ a) (h : RiderGE a u) :
    (a = 1 ∧ (2187:ℤ) ∣ ((u:ℤ) - 1273)) ∨ (a = 2 ∧ (2187:ℤ) ∣ ((u:ℤ) - 2159)) ∨ (a = 4 ∧ (2187:ℤ) ∣ ((u:ℤ) - 1744)) ∨ (a = 5 ∧ (2187:ℤ) ∣ ((u:ℤ) - 443)) ∨ (a = 7 ∧ (2187:ℤ) ∣ ((u:ℤ) - 28)) ∨ (a = 8 ∧ (2187:ℤ) ∣ ((u:ℤ) - 914)) := by
  have hp := rider_u_pin_depth_7 a u h
  have hsix : a = 1 ∨ a = 2 ∨ a = 4 ∨ a = 5 ∨ a = 7 ∨ a = 8 :=
    (six_head_iff a).mp ⟨ha, hA⟩
  rcases hsix with rfl | rfl | rfl | rfl | rfl | rfl
  · refine Or.inl ⟨rfl, ?_⟩
    have heq : ((u:ℤ) - 443 * (2 * ((1:Nat):ℤ) - 9))
        = ((u:ℤ) + 7 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 1273) = ((u:ℤ) + 7 * 443)
        + (2187:ℤ) * -2 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inl ⟨rfl, ?_⟩)
    have heq : ((u:ℤ) - 443 * (2 * ((2:Nat):ℤ) - 9))
        = ((u:ℤ) + 5 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 2159) = ((u:ℤ) + 5 * 443)
        + (2187:ℤ) * -2 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))
    have heq : ((u:ℤ) - 443 * (2 * ((4:Nat):ℤ) - 9))
        = ((u:ℤ) + 1 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 1744) = ((u:ℤ) + 1 * 443)
        + (2187:ℤ) * -1 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩)))
    have heq : ((u:ℤ) - 443 * (2 * ((5:Nat):ℤ) - 9))
        = ((u:ℤ) - 1 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 443) = ((u:ℤ) - 1 * 443)
        + (2187:ℤ) * 0 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))))
    have heq : ((u:ℤ) - 443 * (2 * ((7:Nat):ℤ) - 9))
        = ((u:ℤ) - 5 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 28) = ((u:ℤ) - 5 * 443)
        + (2187:ℤ) * 1 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, ?_⟩))))
    have heq : ((u:ℤ) - 443 * (2 * ((8:Nat):ℤ) - 9))
        = ((u:ℤ) - 7 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 914) = ((u:ℤ) - 7 * 443)
        + (2187:ℤ) * 1 from by ring]
    exact hp.add (dvd_mul_right _ _)

/-! ## The receipts -/

#print axioms rider_u_pin_depth_4
#print axioms rider_six_family_pin_depth_4
#print axioms rider_c_mod_pin_depth_5
#print axioms rider_u_pin_depth_5
#print axioms rider_six_family_pin_depth_5
#print axioms rider_c_mod_pin_depth_6
#print axioms rider_u_pin_depth_6
#print axioms rider_six_family_pin_depth_6
#print axioms rider_c_mod_pin_depth_7
#print axioms rider_u_pin_depth_7
#print axioms rider_six_family_pin_depth_7

end MahlerRiderPins406
