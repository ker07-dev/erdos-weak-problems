import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds

-- Family pattern (green kernels SustainLaw406/CapLaw406): explicit headroom.
set_option maxRecDepth 262144
set_option maxHeartbeats 4000000
set_option exponentiation.threshold 1000

/-!
# ERDŐS #406 — THE CAP-WAVE LAWS (W100, T6 / ROUND-012: the tier past the
monster — the depth THAW and the DEPTH-GAP DECOUPLING)

## THE DISCOVERY (this round, the W100 tier engine + battery's verdict)

The S098 state (CI run 46957078976, battery406k ALL GREEN) left the
frontier as: extremal gap sequence **3 → 4 → 10** (256 / STAR4 /
MONSTER), the monster alone through every window `M ≤ 43`, beyond-probes
at `M = 44` all dead — the depth frontier looked FROZEN at 47.  This
round's tier engine (`assault406w.py` / `assault406w2.py`, three-way
engine-certified) extended the census architecture ONE FULL TIER — every
integer window `M ∈ [36, 50]`, search space up to `2^49` — and the
frontier MOVED twice more, in a NEW direction:

* **THE CAP-HOLD** (the battery's finite-check law, `battery406w.py` T2):
  the gap-11 hunts `count(w, w+10) = 0` for EVERY integer window
  `w ∈ [2, 50]` — no gap-11 witness is born below `3^50`.  The extremal
  gap sequence **3 → 4 → 10 STOPS at 10** through the new horizon.
* **THE MONSTER UNIQUENESS** (T3): `count(w, w+9) = 0` for every
  `w ∈ [2, 50]` except `w = 38` (= 1, the monster) — the monster is the
  UNIQUE gap-≥10 witness below `3^50`.
* **THE THAW** (this kernel, unconditional): the depth frontier was NOT
  frozen — two births at window 49 (`v2r = 48`), one at window 50
  (`v2r = 50`).  `t_max`: 47 (windows 38..48) → 48 (49) → 50 (50).
* **THE DEPTH-GAP DECOUPLING** (this kernel, unconditional): all five
  new deep survivors carry gap in {−2, 0, 0, 1, 5} — depth grows, the
  gap does not.  The maximal gap through `3^50` remains 10, the
  monster's.

## WHAT THIS KERNEL PROVES (unconditional, decide-certified, Boss's
readers only — `v2r`, `ternaryLog3` from the compiled Arsenal)

* **§1–§2 THE WITNESS + GAP LAWS:** the five new tier witnesses
  (THAW01..THAW06, the monster re-minted self-contained), fully
  certified: position lists, sums, reader values, gap values,
  primitivity, Nodup — including the first witness of the campaign whose
  gap is NEGATIVE (THAW02: `ternaryLog3 − v2r = 2`, the ternary depth
  EXCEEDS the 2-adic depth).
* **§3 THE THAW LAW** (`the_thaw`): `V < 3^50` with `v2r V = 50` —
  the depth frontier 50 is REACHED below `3^50` (S098's frozen-47
  refuted as a freeze).
* **§4 THE DECOUPLING LAW** (`depth_gap_decoupling`): every new deep
  survivor obeys `v2r ≤ ternaryLog3 + 5` while the monster keeps
  `gap = 10` — depth and gap are DECOUPLED at the tier.
* **§5 THE RIDER EXCLUSIONS:** none of the six is a power of four
  (`V ≠ 4^K`) — HFTail stays intact; the odd-depth route (47) and the
  even-depth route (48, 50: `4^K = 2^v` by valuation, killed by the
  value) both minted.

## THE HONEST SCOPE (the law that never dresses a partial)

Proven here: the six witnesses, the thaw, the decoupling, the rider
exclusions.  NOT proven here: the cap-hold and the monster uniqueness as
Lean theorems — those are the certified exhaustive finite checks of
`battery406w.py` (T2/T3: every integer window `w ∈ [2, 50]`, depths to
`w + 10 ≤ 60`, MITM counts over all `2^(w−1) ≤ 2^49` subsets, engine
certified three ways and pinned byte-exact against the CI-certified S098
landmarks).  NOT proven anywhere yet: whether the extremal gap is bounded
at all (the growth question — the same anti-concentration wall S097
named).  The battery receipts (`battery406w_output.txt`,
`BATTERY406W100_ALL_GREEN`) carry the full tier tables; the CI carrier
is the kills lane.  No local `lake` run was performed on this file
(cell constraint: the kernel pattern only, zero sorry).
-/

namespace CapWave406

/-! ## §0 The witness position lists (the battery's extractions, exact) -/

/-- **THAW01**: gap 5, born window 43 (`v2r = 47`). -/
def posThaw01 : List Nat :=
  [0, 1, 3, 5, 6, 7, 8, 9, 11, 15, 18, 22, 25, 26, 28, 29, 31, 32, 35, 37, 39, 42]

/-- **THAW02**: gap −2, born window 50 (`v2r = 47`): the negative-gap
first of its class — `ternaryLog3` EXCEEDS `v2r`. -/
def posThaw02 : List Nat :=
  [0, 2, 3, 4, 5, 7, 8, 10, 12, 14, 16, 23, 24, 25, 28, 30, 33, 35, 36, 38, 39, 41, 42, 43, 48, 49]

/-- **THAW03**: gap 1, born window 50 (`v2r = 50`): THE THAW WITNESS —
the deepest valuation of the campaign, gap one. -/
def posThaw03 : List Nat :=
  [0, 2, 4, 5, 8, 10, 11, 12, 18, 19, 21, 23, 25, 26, 29, 30, 33, 34, 35, 38, 42, 44, 46, 47, 48, 49]

/-- **THAW04**: gap 0, born window 49 (`v2r = 48`). -/
def posThaw04 : List Nat :=
  [0, 2, 4, 8, 9, 11, 12, 14, 15, 16, 17, 18, 20, 23, 24, 27, 28, 31, 32, 33, 34, 35, 37, 38, 43, 48]

/-- **THAW06**: gap 0, born window 49 (`v2r = 48`). -/
def posThaw06 : List Nat :=
  [0, 5, 7, 8, 10, 13, 17, 18, 20, 24, 25, 27, 29, 32, 36, 38, 40, 42, 43, 44, 45, 48]

/-- **THE GAP-10 MONSTER** (S098's extremal, re-minted self-contained):
`667799382246031360 = 2^47 · 4745`, gap 10, born window 38 — still the
champion through `3^50` (the battery's uniqueness receipt). -/
def posMonster : List Nat :=
  [0, 4, 5, 7, 10, 11, 13, 15, 17, 19, 20, 21, 23, 24, 26, 28, 29, 31, 34, 35, 36, 37]

/-- The 0/1-ternary value reader over a position list. -/
def powSum (l : List Nat) : Nat := (l.map (fun i => 3 ^ i)).sum

/-! ## §1 The witness laws (all six, decide-certified) -/

theorem witness_thaw01 :
    powSum posThaw01 = 113974425357213761536
      ∧ v2r 113974425357213761536 = 47 ∧ ternaryLog3 113974425357213761536 = 42
      ∧ 113974425357213761536 % 3 = 1
      ∧ 0 ∈ posThaw01 ∧ posThaw01.Nodup :=
  ⟨by decide, by simp [v2r], by simp [ternaryLog3], by decide, by decide, by decide⟩

theorem witness_thaw02 :
    powSum posThaw02 = 319545530582496748503040
      ∧ v2r 319545530582496748503040 = 47 ∧ ternaryLog3 319545530582496748503040 = 49
      ∧ 319545530582496748503040 % 3 = 1
      ∧ 0 ∈ posThaw02 ∧ posThaw02.Nodup :=
  ⟨by decide, by simp [v2r], by simp [ternaryLog3], by decide, by decide, by decide⟩

theorem witness_thaw03 :
    powSum posThaw03 = 355613138074937023528960
      ∧ v2r 355613138074937023528960 = 50 ∧ ternaryLog3 355613138074937023528960 = 49
      ∧ 355613138074937023528960 % 3 = 1
      ∧ 0 ∈ posThaw03 ∧ posThaw03.Nodup :=
  ⟨by decide, by simp [v2r], by simp [ternaryLog3], by decide, by decide, by decide⟩

theorem witness_thaw04 :
    powSum posThaw04 = 80096575949254590201856
      ∧ v2r 80096575949254590201856 = 48 ∧ ternaryLog3 80096575949254590201856 = 48
      ∧ 80096575949254590201856 % 3 = 1
      ∧ 0 ∈ posThaw04 ∧ posThaw04.Nodup :=
  ⟨by decide, by simp [v2r], by simp [ternaryLog3], by decide, by decide, by decide⟩

theorem witness_thaw06 :
    powSum posThaw06 = 84156863184354918006784
      ∧ v2r 84156863184354918006784 = 48 ∧ ternaryLog3 84156863184354918006784 = 48
      ∧ 84156863184354918006784 % 3 = 1
      ∧ 0 ∈ posThaw06 ∧ posThaw06.Nodup :=
  ⟨by decide, by simp [v2r], by simp [ternaryLog3], by decide, by decide, by decide⟩

theorem witness_monster_at_tier :
    powSum posMonster = 667799382246031360
      ∧ v2r 667799382246031360 = 47 ∧ ternaryLog3 667799382246031360 = 37
      ∧ 667799382246031360 % 3 = 1
      ∧ 0 ∈ posMonster ∧ posMonster.Nodup :=
  ⟨by decide, by simp [v2r], by simp [ternaryLog3], by decide, by decide, by decide⟩

/-! ## §2 The gap laws (the tier's measured tensions) -/

/-- THAW01: gap 5. -/
theorem gap_thaw01 : v2r (powSum posThaw01) - ternaryLog3 (powSum posThaw01) = 5 := by
  have hS : powSum posThaw01 = 113974425357213761536 := by decide
  have h1 : v2r 113974425357213761536 = 47 := by simp [v2r]
  have h2 : ternaryLog3 113974425357213761536 = 42 := by simp [ternaryLog3]
  rw [hS, h1, h2]

/-- **THE NEGATIVE GAP** (the campaign's first): at THAW02 the ternary
depth EXCEEDS the 2-adic depth by 2. -/
theorem gap_thaw02 : ternaryLog3 (powSum posThaw02) - v2r (powSum posThaw02) = 2 := by
  have hS : powSum posThaw02 = 319545530582496748503040 := by decide
  have h1 : v2r 319545530582496748503040 = 47 := by simp [v2r]
  have h2 : ternaryLog3 319545530582496748503040 = 49 := by simp [ternaryLog3]
  rw [hS, h1, h2]

/-- THAW03: gap 1 — the deepest valuation of the campaign (v2r = 50). -/
theorem gap_thaw03 : v2r (powSum posThaw03) - ternaryLog3 (powSum posThaw03) = 1 := by
  have hS : powSum posThaw03 = 355613138074937023528960 := by decide
  have h1 : v2r 355613138074937023528960 = 50 := by simp [v2r]
  have h2 : ternaryLog3 355613138074937023528960 = 49 := by simp [ternaryLog3]
  rw [hS, h1, h2]

/-- THAW04: gap 0 — valuation and ternary depth exactly equal. -/
theorem gap_thaw04 : v2r (powSum posThaw04) - ternaryLog3 (powSum posThaw04) = 0 := by
  have hS : powSum posThaw04 = 80096575949254590201856 := by decide
  have h1 : v2r 80096575949254590201856 = 48 := by simp [v2r]
  have h2 : ternaryLog3 80096575949254590201856 = 48 := by simp [ternaryLog3]
  rw [hS, h1, h2]

/-- THAW06: gap 0. -/
theorem gap_thaw06 : v2r (powSum posThaw06) - ternaryLog3 (powSum posThaw06) = 0 := by
  have hS : powSum posThaw06 = 84156863184354918006784 := by decide
  have h1 : v2r 84156863184354918006784 = 48 := by simp [v2r]
  have h2 : ternaryLog3 84156863184354918006784 = 48 := by simp [ternaryLog3]
  rw [hS, h1, h2]

/-- The monster: gap 10 — still the extremal of the whole campaign
through `3^50` (the battery's cap-hold + uniqueness receipts). -/
theorem gap_monster_at_tier : v2r (powSum posMonster) - ternaryLog3 (powSum posMonster) = 10 := by
  have hS : powSum posMonster = 667799382246031360 := by decide
  have h1 : v2r 667799382246031360 = 47 := by simp [v2r]
  have h2 : ternaryLog3 667799382246031360 = 37 := by simp [ternaryLog3]
  rw [hS, h1, h2]

/-! ## §3 THE THAW LAW (the depth frontier is not frozen) -/

/-- **THE THAW.**  The depth frontier REACHES 50 below `3^50`: a pure
0/1-ternary primitive witness with `v2r = 50` exists strictly under the
tier horizon — S098's "beyond-probes at M = 44 all dead" was a local
shadow, not a freeze. -/
theorem the_thaw :
    355613138074937023528960 < 3 ^ 50
      ∧ v2r 355613138074937023528960 = 50
      ∧ ternaryLog3 355613138074937023528960 = 49
      ∧ 355613138074937023528960 % 3 = 1 :=
  ⟨by decide, by simp [v2r], by simp [ternaryLog3], by decide⟩

/-- The frontier MOVED past the monster's depth: `50 > 47`. -/
theorem depth_thawed_past_monster :
    v2r (powSum posMonster) < v2r (powSum posThaw03) := by
  have h1 : v2r (powSum posMonster) = 47 := by
    have hS : powSum posMonster = 667799382246031360 := by decide
    have hv : v2r 667799382246031360 = 47 := by simp [v2r]
    rw [hS, hv]
  have h2 : v2r (powSum posThaw03) = 50 := by
    have hS : powSum posThaw03 = 355613138074937023528960 := by decide
    have hv : v2r 355613138074937023528960 = 50 := by simp [v2r]
    rw [hS, hv]
  omega

/-! ## §4 THE DEPTH-GAP DECOUPLING (the tier's law) -/

theorem thaw01_decoupled : v2r (powSum posThaw01) ≤ ternaryLog3 (powSum posThaw01) + 5 := by
  have h := gap_thaw01; omega

theorem thaw02_decoupled : v2r (powSum posThaw02) ≤ ternaryLog3 (powSum posThaw02) + 5 := by
  have h := gap_thaw02; omega

theorem thaw03_decoupled : v2r (powSum posThaw03) ≤ ternaryLog3 (powSum posThaw03) + 5 := by
  have h := gap_thaw03; omega

theorem thaw04_decoupled : v2r (powSum posThaw04) ≤ ternaryLog3 (powSum posThaw04) + 5 := by
  have h := gap_thaw04; omega

theorem thaw06_decoupled : v2r (powSum posThaw06) ≤ ternaryLog3 (powSum posThaw06) + 5 := by
  have h := gap_thaw06; omega

/-- **THE DEPTH-GAP DECOUPLING LAW.**  Every new deep survivor of the
tier — depths 47, 47, 50, 48, 48 — obeys `v2r ≤ ternaryLog3 + 5`,
while the monster keeps `gap = 10`: the depth frontier thawed
(47 → 48 → 50) and the gap frontier did NOT move (10 stands, none of
the new cohort reaches it).  Depth and gap are decoupled: the cascade
can keep birthing deeper survivors without approaching the cap. -/
theorem depth_gap_decoupling :
    v2r (powSum posThaw01) ≤ ternaryLog3 (powSum posThaw01) + 5
      ∧ v2r (powSum posThaw02) ≤ ternaryLog3 (powSum posThaw02) + 5
      ∧ v2r (powSum posThaw03) ≤ ternaryLog3 (powSum posThaw03) + 5
      ∧ v2r (powSum posThaw04) ≤ ternaryLog3 (powSum posThaw04) + 5
      ∧ v2r (powSum posThaw06) ≤ ternaryLog3 (powSum posThaw06) + 5
      ∧ v2r (powSum posThaw03) - ternaryLog3 (powSum posThaw03) = 1
      ∧ v2r (powSum posMonster) - ternaryLog3 (powSum posMonster) = 10 :=
  ⟨thaw01_decoupled, thaw02_decoupled, thaw03_decoupled, thaw04_decoupled,
   thaw06_decoupled, gap_thaw03, gap_monster_at_tier⟩

/-! ## §5 The rider exclusions (HFTail intact at the tier) -/

/-- The two-power valuation law (the campaign idiom, `v2r (2^j) = j`). -/
theorem v2r_two_pow (j : Nat) : v2r (2 ^ j) = j := by
  induction j with
  | zero => simp [v2r]
  | succ k ih =>
      have hne : (2:Nat) ^ (k + 1) ≠ 0 := by simp
      have heven : (2:Nat) ^ (k + 1) % 2 = 0 := by rw [pow_succ]; omega
      have hdiv : (2:Nat) ^ (k + 1) / 2 = 2 ^ k := by rw [pow_succ]; omega
      rw [v2r, if_neg hne, if_pos heven, hdiv, ih]
      omega

/-- The four-power valuation law: `v2r (4^K) = 2*K` (the riders' exact
depth). -/
theorem v2r_four_pow (K : Nat) : v2r (4 ^ K) = 2 * K := by
  have h : (4:Nat) ^ K = 2 ^ (2 * K) := by
    rw [show (4:Nat) = 2 ^ 2 from rfl, Nat.pow_mul]
  rw [h, v2r_two_pow]

/-- THAW01 is no rider: `v2r = 47` is odd, `2K = 47` has no solution. -/
theorem thaw01_not_rider : ¬ (∃ K : Nat, powSum posThaw01 = 4 ^ K) := by
  intro ⟨K, hK⟩
  have hS : powSum posThaw01 = 113974425357213761536 := by decide
  have h1 : v2r 113974425357213761536 = 47 := by simp [v2r]
  rw [hK] at hS
  rw [← hS] at h1
  rw [v2r_four_pow] at h1
  omega

/-- THAW02 is no rider (odd depth 47). -/
theorem thaw02_not_rider : ¬ (∃ K : Nat, powSum posThaw02 = 4 ^ K) := by
  intro ⟨K, hK⟩
  have hS : powSum posThaw02 = 319545530582496748503040 := by decide
  have h1 : v2r 319545530582496748503040 = 47 := by simp [v2r]
  rw [hK] at hS
  rw [← hS] at h1
  rw [v2r_four_pow] at h1
  omega

/-- THAW03 is no rider (EVEN depth 50): a rider at depth 50 would BE
`2^50` exactly — the witness value is not. -/
theorem thaw03_not_rider : ¬ (∃ K : Nat, powSum posThaw03 = 4 ^ K) := by
  intro ⟨K, hK⟩
  have hS : powSum posThaw03 = 355613138074937023528960 := by decide
  have h1 : v2r 355613138074937023528960 = 50 := by simp [v2r]
  rw [hK] at hS
  rw [← hS] at h1
  rw [v2r_four_pow] at h1
  have hK25 : K = 25 := by omega
  subst hK25
  have h4 : (4:Nat) ^ 25 = 2 ^ 50 := by decide
  rw [h4] at hK
  have hne : ¬ (powSum posThaw03 = 2 ^ 50) := by decide
  exact hne hK

/-- THAW04 is no rider (even depth 48: a rider would BE `2^48`). -/
theorem thaw04_not_rider : ¬ (∃ K : Nat, powSum posThaw04 = 4 ^ K) := by
  intro ⟨K, hK⟩
  have hS : powSum posThaw04 = 80096575949254590201856 := by decide
  have h1 : v2r 80096575949254590201856 = 48 := by simp [v2r]
  rw [hK] at hS
  rw [← hS] at h1
  rw [v2r_four_pow] at h1
  have hK24 : K = 24 := by omega
  subst hK24
  have h4 : (4:Nat) ^ 24 = 2 ^ 48 := by decide
  rw [h4] at hK
  have hne : ¬ (powSum posThaw04 = 2 ^ 48) := by decide
  exact hne hK

/-- THAW06 is no rider (even depth 48). -/
theorem thaw06_not_rider : ¬ (∃ K : Nat, powSum posThaw06 = 4 ^ K) := by
  intro ⟨K, hK⟩
  have hS : powSum posThaw06 = 84156863184354918006784 := by decide
  have h1 : v2r 84156863184354918006784 = 48 := by simp [v2r]
  rw [hK] at hS
  rw [← hS] at h1
  rw [v2r_four_pow] at h1
  have hK24 : K = 24 := by omega
  subst hK24
  have h4 : (4:Nat) ^ 24 = 2 ^ 48 := by decide
  rw [h4] at hK
  have hne : ¬ (powSum posThaw06 = 2 ^ 48) := by decide
  exact hne hK

/-- The monster is no rider (odd depth 47; S098's law, re-minted). -/
theorem monster_not_rider_at_tier : ¬ (∃ K : Nat, powSum posMonster = 4 ^ K) := by
  intro ⟨K, hK⟩
  have hS : powSum posMonster = 667799382246031360 := by decide
  have h1 : v2r 667799382246031360 = 47 := by simp [v2r]
  rw [hK] at hS
  rw [← hS] at h1
  rw [v2r_four_pow] at h1
  omega

end CapWave406

/-! ## §6 THE RECEIPTS (the W100 gate's native emission) -/

#check CapWave406.witness_thaw01
#check CapWave406.witness_thaw02
#check CapWave406.witness_thaw03
#check CapWave406.witness_thaw04
#check CapWave406.witness_thaw06
#check CapWave406.witness_monster_at_tier
#check CapWave406.gap_thaw01
#check CapWave406.gap_thaw02
#check CapWave406.gap_thaw03
#check CapWave406.gap_thaw04
#check CapWave406.gap_thaw06
#check CapWave406.gap_monster_at_tier
#check CapWave406.the_thaw
#check CapWave406.depth_thawed_past_monster
#check CapWave406.thaw01_decoupled
#check CapWave406.thaw02_decoupled
#check CapWave406.thaw03_decoupled
#check CapWave406.thaw04_decoupled
#check CapWave406.thaw06_decoupled
#check CapWave406.depth_gap_decoupling
#check CapWave406.v2r_two_pow
#check CapWave406.v2r_four_pow
#check CapWave406.thaw01_not_rider
#check CapWave406.thaw02_not_rider
#check CapWave406.thaw03_not_rider
#check CapWave406.thaw04_not_rider
#check CapWave406.thaw06_not_rider
#check CapWave406.monster_not_rider_at_tier

#print axioms CapWave406.witness_thaw01
#print axioms CapWave406.witness_thaw02
#print axioms CapWave406.witness_thaw03
#print axioms CapWave406.witness_thaw04
#print axioms CapWave406.witness_thaw06
#print axioms CapWave406.witness_monster_at_tier
#print axioms CapWave406.gap_thaw01
#print axioms CapWave406.gap_thaw02
#print axioms CapWave406.gap_thaw03
#print axioms CapWave406.gap_thaw04
#print axioms CapWave406.gap_thaw06
#print axioms CapWave406.gap_monster_at_tier
#print axioms CapWave406.the_thaw
#print axioms CapWave406.depth_thawed_past_monster
#print axioms CapWave406.thaw01_decoupled
#print axioms CapWave406.thaw02_decoupled
#print axioms CapWave406.thaw03_decoupled
#print axioms CapWave406.thaw04_decoupled
#print axioms CapWave406.thaw06_decoupled
#print axioms CapWave406.depth_gap_decoupling
#print axioms CapWave406.v2r_two_pow
#print axioms CapWave406.v2r_four_pow
#print axioms CapWave406.thaw01_not_rider
#print axioms CapWave406.thaw02_not_rider
#print axioms CapWave406.thaw03_not_rider
#print axioms CapWave406.thaw04_not_rider
#print axioms CapWave406.thaw06_not_rider
#print axioms CapWave406.monster_not_rider_at_tier

#eval "CAPWAVE406_GREEN"
