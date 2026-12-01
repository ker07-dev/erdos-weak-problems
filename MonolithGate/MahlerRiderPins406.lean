import Mathlib
import MonolithGate.MahlerRider406

/-!
# THE RIDER PIN LADDER, THROUGH DEPTH TEN (S105)

The six-family rider pin, seven levels deeper and the last three levels
through the recurrence-mod lane.  The kernel-green socket
`MahlerRider406.mahler_sharp_iff_no_six_family_rider` reduces `MahlerSharp`
to the non-existence of a `RiderGE` at the six heads `{1, 2, 4, 5, 7, 8}`;
`MahlerRider406.rider_six_family_pin` pins every admissible rider into six
explicit classes modulo 27.  This module extends that pin through every
level from mod 81 (depth 4) to mod 59049 (depth 10): at each depth, a rider
lives in ONE explicit residue class per head — the pinned streams are the
Lean-kernel face of the transcendence wall the council measured (every
Padé lane dead, the stream equidistributed, no rider below 3^2001 by the
two-method Python receipts).

THE RECURRENCE-MOD LANE (depths 8-10): the kernel exponentiation law
(threshold 1000, the NO-OOM law) forbids `decide` on `c s` for `s ≥ 7`
(kernel exponent `4^(3^s) ≥ 4^2187`), so the depths 8-10 coefficient
certificates ride the cube recurrence lane: the base `c 6` residue is
kernel-decided (exponent `4^729 < 4^1000`), and each lane step applies
the green cube recurrence `GSTTowerFire.c_succ_eq`
`c (s+1) = c s + 3^(s+1) * (c s ^ 2 + 3^s * c s ^ 3)`
modulo the lane modulus, in small verified steps (`tower_lane_step`: the
tower difference splits into the depth difference, its square, its cube,
and the numeral certificate — `dvd_sq_sub` and `dvd_cube_sub` carry the
powers).  Every lane value equals the direct big-int division value
modulo the modulus (the emitter's lane two-method gate).

Every proof mirrors a green corpus pattern: the coefficient pin mirrors
`MahlerRider406.rider_c_mod81_pin` (the tower stabilization plus the
witness arithmetic), the u-pin mirrors `MahlerRider406.rider_depth_one`
(the inverse certificate), and the six-family reduction mirrors
`MahlerRider406.rider_six_family_pin` (the per-head norm_num rewrite plus
dvd arithmetic).

The depth-4 class list `{58, 53, 43, 38, 28, 23}` reduces mod 27 to the
green classes `{4, 26, 16, 11, 1, 23}`, and the depth-10 class list
`{10021, 24029, 52045, 7004, 35020, 49028}` equals the S103-recorded
Python receipt (the two-method law, four times over).
-/

namespace MahlerRiderPins406

open MahlerRider406 (RiderGE six_head_iff rider_c_mod81_pin)
open MahlerDiagonal406 (D)

set_option maxHeartbeats 20000000
set_option maxRecDepth 1000000
set_option exponentiation.threshold 1000

/-! ## §0 The recurrence-mod lane helpers -/

/-- Congruence squares: a divisor of `x - V` divides `x^2 - V^2`. -/
theorem dvd_sq_sub {n x V : ℤ} (h : n ∣ x - V) : n ∣ x^2 - V^2 := by
  obtain ⟨k, hk⟩ := h
  refine ⟨k * (x + V), ?_⟩
  linear_combination (x + V) * hk

/-- Congruence cubes: a divisor of `x - V` divides `x^3 - V^3`. -/
theorem dvd_cube_sub {n x V : ℤ} (h : n ∣ x - V) : n ∣ x^3 - V^3 := by
  obtain ⟨k, hk⟩ := h
  refine ⟨k * (x^2 + x * V + V^2), ?_⟩
  linear_combination (x^2 + x * V + V^2) * hk

/-- The tower step law over the integers: the cube recurrence, cast from
the green `GSTTowerFire.c_succ_eq`. -/
theorem c_succ_eq_int (s : Nat) :
    (GSTTowerFire.c (s+1) : ℤ) = (GSTTowerFire.c s : ℤ)
      + (3:ℤ)^(s+1) * ((GSTTowerFire.c s : ℤ) * (GSTTowerFire.c s : ℤ)
        + (3:ℤ)^s * ((GSTTowerFire.c s : ℤ) * (GSTTowerFire.c s : ℤ)
          * (GSTTowerFire.c s : ℤ))) := by
  exact_mod_cast GSTTowerFire.c_succ_eq s

/-- **THE LANE STEP.**  One recurrence-mod step of the tower coefficient:
if the depth-`s` coefficient sits at `V` modulo the lane modulus, and the
cube recurrence carries `V` to `W` modulo the lane modulus (the numeral
certificate `hnum`), then the depth-`s+1` coefficient sits at `W`.  The
step is pure congruence arithmetic: the difference of the tower's step law
splits into the depth-`s` difference, its square, its cube, and the numeral
certificate. -/
theorem tower_lane_step (s : Nat) (MOD V W J0 : ℤ)
    (hV : MOD ∣ ((GSTTowerFire.c s : ℤ) - V))
    (hnum : V + (3:ℤ)^(s+1) * (V * V + (3:ℤ)^s * (V * V * V)) - W
      = MOD * J0) :
    MOD ∣ ((GSTTowerFire.c (s+1) : ℤ) - W) := by
  have h2 := dvd_sq_sub hV
  have h3 := dvd_cube_sub hV
  have hstep := c_succ_eq_int s
  have hkey : (GSTTowerFire.c (s+1) : ℤ) - W
      = (((GSTTowerFire.c s : ℤ) - V)
        + (3:ℤ)^(s+1) * ((GSTTowerFire.c s : ℤ)^2 - V^2)
        + ((3:ℤ)^(s+1) * (3:ℤ)^s) * ((GSTTowerFire.c s : ℤ)^3 - V^3))
        + MOD * J0 := by
    rw [hstep]
    linear_combination hnum
  rw [hkey]
  obtain ⟨k1, hk1⟩ := hV
  obtain ⟨k2, hk2⟩ := h2
  obtain ⟨k3, hk3⟩ := h3
  refine ⟨k1 + (3:ℤ)^(s+1) * k2 + ((3:ℤ)^(s+1) * (3:ℤ)^s) * k3 + J0, ?_⟩
  linear_combination hk1 + (3:ℤ)^(s+1) * hk2
    + ((3:ℤ)^(s+1) * (3:ℤ)^s) * hk3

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

/-! ### Depth 8 — mod 6561 — the recurrence-mod lane -/

theorem tower_res_mod_6561 : (6561:ℤ) ∣ ((GSTTowerFire.c 7 : ℤ) - 2851) := by
  have hV6 : (6561:ℤ) ∣ ((GSTTowerFire.c 6 : ℤ) - 664) := by
    have hc : GSTTowerFire.c 6 % 6561 = 664 := by decide
    have hdm := Nat.div_add_mod (GSTTowerFire.c 6) 6561
    rw [hc] at hdm
    refine ⟨((GSTTowerFire.c 6 / 6561 : ℕ) : ℤ), ?_⟩
    have hcast : ((6561 : ℕ) : ℤ) = 6561 := by norm_num
    have hdm' : ((GSTTowerFire.c 6 : ℤ)) =
        ((6561 : ℕ) : ℤ) * ((GSTTowerFire.c 6 / 6561 : ℕ) : ℤ) + 664 := by
      exact_mod_cast hdm.symm
    rw [hcast] at hdm'
    linear_combination hdm'
  have hW7 : (6561:ℤ) ∣ ((GSTTowerFire.c 7 : ℤ) - 2851) :=
    tower_lane_step 6 6561 664 2851 71139598357 hV6 (by norm_num)
  exact hW7

theorem rider_c_mod_pin_depth_8 (a u : Nat) (h : RiderGE a u) :
    (6561:ℤ) ∣ (2 * 2851 * (u:ℤ) - (2 * (a:ℤ) - 9)) := by
  have hD : (3:ℤ)^(7+1) ∣ D a u 7 := h 7
  rw [show (3:ℤ)^(7+1) = 6561 from by norm_num] at hD
  obtain ⟨k, hk⟩ := hD
  have hcs : (6561:ℤ) ∣ ((GSTTowerFire.c 7 : ℤ) - 2851) :=
    tower_res_mod_6561
  obtain ⟨w, hw⟩ := hcs
  refine ⟨k - 2 * (u:ℤ) * w, ?_⟩
  have hId : 2 * 2851 * (u:ℤ) - (2 * (a:ℤ) - 9)
      = D a u 7 - 2 * (u:ℤ) * ((GSTTowerFire.c 7 : ℤ) - 2851) := by
    unfold D
    ring
  rw [hId, hk, hw]
  ring

theorem rider_u_pin_depth_8 (a u : Nat) (h : RiderGE a u) :
    (6561:ℤ) ∣ ((u:ℤ) - 443 * (2 * (a:ℤ) - 9)) := by
  have hp := rider_c_mod_pin_depth_8 a u h
  obtain ⟨k, hk⟩ := hp
  refine ⟨443 * k - 385 * (u:ℤ), ?_⟩
  rw [show ((u:ℤ) - 443 * (2 * (a:ℤ) - 9))
      = 443 * (2 * 2851 * (u:ℤ) - (2 * (a:ℤ) - 9))
        - 6561 * 385 * (u:ℤ) from by
      have hmul : (1:ℤ) + 6561 * 385 = 2 * 2851 * 443 := by norm_num
      linear_combination (u:ℤ) * hmul]
  rw [hk]
  ring

theorem rider_six_family_pin_depth_8 (a u : Nat) (ha : a < 9)
    (hA : ¬ 3 ∣ a) (h : RiderGE a u) :
    (a = 1 ∧ (6561:ℤ) ∣ ((u:ℤ) - 3460)) ∨ (a = 2 ∧ (6561:ℤ) ∣ ((u:ℤ) - 4346)) ∨ (a = 4 ∧ (6561:ℤ) ∣ ((u:ℤ) - 6118)) ∨ (a = 5 ∧ (6561:ℤ) ∣ ((u:ℤ) - 443)) ∨ (a = 7 ∧ (6561:ℤ) ∣ ((u:ℤ) - 2215)) ∨ (a = 8 ∧ (6561:ℤ) ∣ ((u:ℤ) - 3101)) := by
  have hp := rider_u_pin_depth_8 a u h
  have hsix : a = 1 ∨ a = 2 ∨ a = 4 ∨ a = 5 ∨ a = 7 ∨ a = 8 :=
    (six_head_iff a).mp ⟨ha, hA⟩
  rcases hsix with rfl | rfl | rfl | rfl | rfl | rfl
  · refine Or.inl ⟨rfl, ?_⟩
    have heq : ((u:ℤ) - 443 * (2 * ((1:Nat):ℤ) - 9))
        = ((u:ℤ) + 7 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 3460) = ((u:ℤ) + 7 * 443)
        + (6561:ℤ) * -1 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inl ⟨rfl, ?_⟩)
    have heq : ((u:ℤ) - 443 * (2 * ((2:Nat):ℤ) - 9))
        = ((u:ℤ) + 5 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 4346) = ((u:ℤ) + 5 * 443)
        + (6561:ℤ) * -1 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))
    have heq : ((u:ℤ) - 443 * (2 * ((4:Nat):ℤ) - 9))
        = ((u:ℤ) + 1 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 6118) = ((u:ℤ) + 1 * 443)
        + (6561:ℤ) * -1 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩)))
    have heq : ((u:ℤ) - 443 * (2 * ((5:Nat):ℤ) - 9))
        = ((u:ℤ) - 1 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 443) = ((u:ℤ) - 1 * 443)
        + (6561:ℤ) * 0 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))))
    have heq : ((u:ℤ) - 443 * (2 * ((7:Nat):ℤ) - 9))
        = ((u:ℤ) - 5 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 2215) = ((u:ℤ) - 5 * 443)
        + (6561:ℤ) * 0 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, ?_⟩))))
    have heq : ((u:ℤ) - 443 * (2 * ((8:Nat):ℤ) - 9))
        = ((u:ℤ) - 7 * 443) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 3101) = ((u:ℤ) - 7 * 443)
        + (6561:ℤ) * 0 from by ring]
    exact hp.add (dvd_mul_right _ _)

/-! ### Depth 9 — mod 19683 — the recurrence-mod lane -/

theorem tower_res_mod_19683 : (19683:ℤ) ∣ ((GSTTowerFire.c 8 : ℤ) - 2851) := by
  have hV6 : (19683:ℤ) ∣ ((GSTTowerFire.c 6 : ℤ) - 7225) := by
    have hc : GSTTowerFire.c 6 % 19683 = 7225 := by decide
    have hdm := Nat.div_add_mod (GSTTowerFire.c 6) 19683
    rw [hc] at hdm
    refine ⟨((GSTTowerFire.c 6 / 19683 : ℕ) : ℤ), ?_⟩
    have hcast : ((19683 : ℕ) : ℤ) = 19683 := by norm_num
    have hdm' : ((GSTTowerFire.c 6 : ℤ)) =
        ((19683 : ℕ) : ℤ) * ((GSTTowerFire.c 6 / 19683 : ℕ) : ℤ) + 7225 := by
      exact_mod_cast hdm.symm
    rw [hcast] at hdm'
    linear_combination hdm'
  have hW7 : (19683:ℤ) ∣ ((GSTTowerFire.c 7 : ℤ) - 15973) :=
    tower_lane_step 6 19683 7225 15973 30549116565694 hV6 (by norm_num)
  have hW8 : (19683:ℤ) ∣ ((GSTTowerFire.c 8 : ℤ) - 2851) :=
    tower_lane_step 7 19683 15973 2851 2970893035864670 hW7 (by norm_num)
  exact hW8

theorem rider_c_mod_pin_depth_9 (a u : Nat) (h : RiderGE a u) :
    (19683:ℤ) ∣ (2 * 2851 * (u:ℤ) - (2 * (a:ℤ) - 9)) := by
  have hD : (3:ℤ)^(8+1) ∣ D a u 8 := h 8
  rw [show (3:ℤ)^(8+1) = 19683 from by norm_num] at hD
  obtain ⟨k, hk⟩ := hD
  have hcs : (19683:ℤ) ∣ ((GSTTowerFire.c 8 : ℤ) - 2851) :=
    tower_res_mod_19683
  obtain ⟨w, hw⟩ := hcs
  refine ⟨k - 2 * (u:ℤ) * w, ?_⟩
  have hId : 2 * 2851 * (u:ℤ) - (2 * (a:ℤ) - 9)
      = D a u 8 - 2 * (u:ℤ) * ((GSTTowerFire.c 8 : ℤ) - 2851) := by
    unfold D
    ring
  rw [hId, hk, hw]
  ring

theorem rider_u_pin_depth_9 (a u : Nat) (h : RiderGE a u) :
    (19683:ℤ) ∣ ((u:ℤ) - 7004 * (2 * (a:ℤ) - 9)) := by
  have hp := rider_c_mod_pin_depth_9 a u h
  obtain ⟨k, hk⟩ := hp
  refine ⟨7004 * k - 2029 * (u:ℤ), ?_⟩
  rw [show ((u:ℤ) - 7004 * (2 * (a:ℤ) - 9))
      = 7004 * (2 * 2851 * (u:ℤ) - (2 * (a:ℤ) - 9))
        - 19683 * 2029 * (u:ℤ) from by
      have hmul : (1:ℤ) + 19683 * 2029 = 2 * 2851 * 7004 := by norm_num
      linear_combination (u:ℤ) * hmul]
  rw [hk]
  ring

theorem rider_six_family_pin_depth_9 (a u : Nat) (ha : a < 9)
    (hA : ¬ 3 ∣ a) (h : RiderGE a u) :
    (a = 1 ∧ (19683:ℤ) ∣ ((u:ℤ) - 10021)) ∨ (a = 2 ∧ (19683:ℤ) ∣ ((u:ℤ) - 4346)) ∨ (a = 4 ∧ (19683:ℤ) ∣ ((u:ℤ) - 12679)) ∨ (a = 5 ∧ (19683:ℤ) ∣ ((u:ℤ) - 7004)) ∨ (a = 7 ∧ (19683:ℤ) ∣ ((u:ℤ) - 15337)) ∨ (a = 8 ∧ (19683:ℤ) ∣ ((u:ℤ) - 9662)) := by
  have hp := rider_u_pin_depth_9 a u h
  have hsix : a = 1 ∨ a = 2 ∨ a = 4 ∨ a = 5 ∨ a = 7 ∨ a = 8 :=
    (six_head_iff a).mp ⟨ha, hA⟩
  rcases hsix with rfl | rfl | rfl | rfl | rfl | rfl
  · refine Or.inl ⟨rfl, ?_⟩
    have heq : ((u:ℤ) - 7004 * (2 * ((1:Nat):ℤ) - 9))
        = ((u:ℤ) + 7 * 7004) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 10021) = ((u:ℤ) + 7 * 7004)
        + (19683:ℤ) * -3 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inl ⟨rfl, ?_⟩)
    have heq : ((u:ℤ) - 7004 * (2 * ((2:Nat):ℤ) - 9))
        = ((u:ℤ) + 5 * 7004) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 4346) = ((u:ℤ) + 5 * 7004)
        + (19683:ℤ) * -2 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))
    have heq : ((u:ℤ) - 7004 * (2 * ((4:Nat):ℤ) - 9))
        = ((u:ℤ) + 1 * 7004) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 12679) = ((u:ℤ) + 1 * 7004)
        + (19683:ℤ) * -1 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩)))
    have heq : ((u:ℤ) - 7004 * (2 * ((5:Nat):ℤ) - 9))
        = ((u:ℤ) - 1 * 7004) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 7004) = ((u:ℤ) - 1 * 7004)
        + (19683:ℤ) * 0 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))))
    have heq : ((u:ℤ) - 7004 * (2 * ((7:Nat):ℤ) - 9))
        = ((u:ℤ) - 5 * 7004) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 15337) = ((u:ℤ) - 5 * 7004)
        + (19683:ℤ) * 1 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, ?_⟩))))
    have heq : ((u:ℤ) - 7004 * (2 * ((8:Nat):ℤ) - 9))
        = ((u:ℤ) - 7 * 7004) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 9662) = ((u:ℤ) - 7 * 7004)
        + (19683:ℤ) * 2 from by ring]
    exact hp.add (dvd_mul_right _ _)

/-! ### Depth 10 — mod 59049 — the recurrence-mod lane -/

theorem tower_res_mod_59049 : (59049:ℤ) ∣ ((GSTTowerFire.c 9 : ℤ) - 42217) := by
  have hV6 : (59049:ℤ) ∣ ((GSTTowerFire.c 6 : ℤ) - 26908) := by
    have hc : GSTTowerFire.c 6 % 59049 = 26908 := by decide
    have hdm := Nat.div_add_mod (GSTTowerFire.c 6) 59049
    rw [hc] at hdm
    refine ⟨((GSTTowerFire.c 6 / 59049 : ℕ) : ℤ), ?_⟩
    have hcast : ((59049 : ℕ) : ℤ) = 59049 := by norm_num
    have hdm' : ((GSTTowerFire.c 6 : ℤ)) =
        ((59049 : ℕ) : ℤ) * ((GSTTowerFire.c 6 / 59049 : ℕ) : ℤ) + 26908 := by
      exact_mod_cast hdm.symm
    rw [hcast] at hdm'
    linear_combination hdm'
  have hW7 : (59049:ℤ) ∣ ((GSTTowerFire.c 7 : ℤ) - 55339) :=
    tower_lane_step 6 59049 26908 55339 526027008559737 hV6 (by norm_num)
  have hW8 : (59049:ℤ) ∣ ((GSTTowerFire.c 8 : ℤ) - 22534) :=
    tower_lane_step 7 59049 55339 22534 41181313839609431 hW7 (by norm_num)
  have hW9 : (59049:ℤ) ∣ ((GSTTowerFire.c 9 : ℤ) - 42217) :=
    tower_lane_step 8 59049 22534 42217 25024398994328233 hW8 (by norm_num)
  exact hW9

theorem rider_c_mod_pin_depth_10 (a u : Nat) (h : RiderGE a u) :
    (59049:ℤ) ∣ (2 * 42217 * (u:ℤ) - (2 * (a:ℤ) - 9)) := by
  have hD : (3:ℤ)^(9+1) ∣ D a u 9 := h 9
  rw [show (3:ℤ)^(9+1) = 59049 from by norm_num] at hD
  obtain ⟨k, hk⟩ := hD
  have hcs : (59049:ℤ) ∣ ((GSTTowerFire.c 9 : ℤ) - 42217) :=
    tower_res_mod_59049
  obtain ⟨w, hw⟩ := hcs
  refine ⟨k - 2 * (u:ℤ) * w, ?_⟩
  have hId : 2 * 42217 * (u:ℤ) - (2 * (a:ℤ) - 9)
      = D a u 9 - 2 * (u:ℤ) * ((GSTTowerFire.c 9 : ℤ) - 42217) := by
    unfold D
    ring
  rw [hId, hk, hw]
  ring

theorem rider_u_pin_depth_10 (a u : Nat) (h : RiderGE a u) :
    (59049:ℤ) ∣ ((u:ℤ) - 7004 * (2 * (a:ℤ) - 9)) := by
  have hp := rider_c_mod_pin_depth_10 a u h
  obtain ⟨k, hk⟩ := hp
  refine ⟨7004 * k - 10015 * (u:ℤ), ?_⟩
  rw [show ((u:ℤ) - 7004 * (2 * (a:ℤ) - 9))
      = 7004 * (2 * 42217 * (u:ℤ) - (2 * (a:ℤ) - 9))
        - 59049 * 10015 * (u:ℤ) from by
      have hmul : (1:ℤ) + 59049 * 10015 = 2 * 42217 * 7004 := by norm_num
      linear_combination (u:ℤ) * hmul]
  rw [hk]
  ring

theorem rider_six_family_pin_depth_10 (a u : Nat) (ha : a < 9)
    (hA : ¬ 3 ∣ a) (h : RiderGE a u) :
    (a = 1 ∧ (59049:ℤ) ∣ ((u:ℤ) - 10021)) ∨ (a = 2 ∧ (59049:ℤ) ∣ ((u:ℤ) - 24029)) ∨ (a = 4 ∧ (59049:ℤ) ∣ ((u:ℤ) - 52045)) ∨ (a = 5 ∧ (59049:ℤ) ∣ ((u:ℤ) - 7004)) ∨ (a = 7 ∧ (59049:ℤ) ∣ ((u:ℤ) - 35020)) ∨ (a = 8 ∧ (59049:ℤ) ∣ ((u:ℤ) - 49028)) := by
  have hp := rider_u_pin_depth_10 a u h
  have hsix : a = 1 ∨ a = 2 ∨ a = 4 ∨ a = 5 ∨ a = 7 ∨ a = 8 :=
    (six_head_iff a).mp ⟨ha, hA⟩
  rcases hsix with rfl | rfl | rfl | rfl | rfl | rfl
  · refine Or.inl ⟨rfl, ?_⟩
    have heq : ((u:ℤ) - 7004 * (2 * ((1:Nat):ℤ) - 9))
        = ((u:ℤ) + 7 * 7004) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 10021) = ((u:ℤ) + 7 * 7004)
        + (59049:ℤ) * -1 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inl ⟨rfl, ?_⟩)
    have heq : ((u:ℤ) - 7004 * (2 * ((2:Nat):ℤ) - 9))
        = ((u:ℤ) + 5 * 7004) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 24029) = ((u:ℤ) + 5 * 7004)
        + (59049:ℤ) * -1 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))
    have heq : ((u:ℤ) - 7004 * (2 * ((4:Nat):ℤ) - 9))
        = ((u:ℤ) + 1 * 7004) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 52045) = ((u:ℤ) + 1 * 7004)
        + (59049:ℤ) * -1 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩)))
    have heq : ((u:ℤ) - 7004 * (2 * ((5:Nat):ℤ) - 9))
        = ((u:ℤ) - 1 * 7004) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 7004) = ((u:ℤ) - 1 * 7004)
        + (59049:ℤ) * 0 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))))
    have heq : ((u:ℤ) - 7004 * (2 * ((7:Nat):ℤ) - 9))
        = ((u:ℤ) - 5 * 7004) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 35020) = ((u:ℤ) - 5 * 7004)
        + (59049:ℤ) * 0 from by ring]
    exact hp.add (dvd_mul_right _ _)

  · refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, ?_⟩))))
    have heq : ((u:ℤ) - 7004 * (2 * ((8:Nat):ℤ) - 9))
        = ((u:ℤ) - 7 * 7004) := by norm_num
    rw [heq] at hp
    rw [show ((u:ℤ) - 49028) = ((u:ℤ) - 7 * 7004)
        + (59049:ℤ) * 0 from by ring]
    exact hp.add (dvd_mul_right _ _)

/-! ## The receipts -/

#print axioms dvd_sq_sub
#print axioms dvd_cube_sub
#print axioms c_succ_eq_int
#print axioms tower_lane_step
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
#print axioms tower_res_mod_6561
#print axioms rider_c_mod_pin_depth_8
#print axioms rider_u_pin_depth_8
#print axioms rider_six_family_pin_depth_8
#print axioms tower_res_mod_19683
#print axioms rider_c_mod_pin_depth_9
#print axioms rider_u_pin_depth_9
#print axioms rider_six_family_pin_depth_9
#print axioms tower_res_mod_59049
#print axioms rider_c_mod_pin_depth_10
#print axioms rider_u_pin_depth_10
#print axioms rider_six_family_pin_depth_10

end MahlerRiderPins406
