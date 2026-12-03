import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds

-- Family pattern (green kernels CascadeLaw406/CapLaw406): explicit headroom.
set_option maxRecDepth 262144
set_option maxHeartbeats 4000000
set_option exponentiation.threshold 1000

/-!
# ERDŐS #406 — THE SUSTAINABILITY WITNESS LAWS (S098, the gap-extremal
frontier opened: the cap floor raised to TEN by certified witness)

## THE DISCOVERY (this round, the sustainability battery's verdict)

The S097 cascade theory left the frontier as: "the CAP question now lives
entirely inside the minted lattice."  This round the battery MEASURED the
sustainability landscape — the survivor tables `N(M,t)`, the halving law,
the deep-witness hunts — and the frontier MOVED:

* The known extremal gap (v2r − ternaryLog3 on primitive Cantor numbers)
  was **3**, held by the classical witness `256 = 3⁰+3¹+3²+3⁵` since the
  beginning, confirmed by the exhaustive census below `3²¹`.
* **THE GAP-4 STAR (new):** `711830699769856 = 2³⁵·20717`, positions
  {0,1,4,5,9,12,14,16,17,20,21,23,26,28,29,31}, pure 0/1-ternary digits,
  `v2r = 35`, `ternaryLog3 = 31`, gap **4** — first of its class, alive in
  the uncensused window `3²¹ < n < 3³²`.
* **THE GAP-10 MONSTER (new):** `667799382246031360 = 2⁴⁷·4745`,
  positions {0,4,5,7,10,11,13,15,17,19,20,21,23,24,26,28,29,31,34,35,36,37},
  pure 0/1-ternary digits, `v2r = 47`, `ternaryLog3 = 37`, gap **10** —
  dominating every window `M ≤ 43` probed, with nothing beyond it at
  `M = 44` (probes `t = 48…56` all dead: the monster is alone).

The extremal sequence of the 2-adic/3-adic tension on 0/1-ternary
numbers: gap **3 → 4 → 10**.  All witnesses are multiples `odd·2^t`,
never exact powers of four — **HFTail is untouched** (no rider:
`V ≠ 4^K` for every witness).  What died instead: **every cap-law
constant below 10** — the cap floor law below is refuted-by-witness in
Lean.

## WHAT THIS KERNEL PROVES (unconditional, decide-certified, Boss's
readers only — `v2r`, `ternaryLog3` from the compiled Arsenal)

* **§1–§3 THE WITNESS LAWS:** the three extremal witnesses, fully
  certified: the position lists, the sums, the reader values, the gap
  values, the primitivity (`n ≡ 1 mod 3`), Nodup — every digit 0/1
  (the witness values ARE the digits' parent sums by construction).
* **§4 THE CAP-FLOOR LAW** (`cap_floor_ten`): any universal cap constant
  `C ≤ 9` is FALSE — the monster's `47 > 37 + 9` is the machine-checked
  counterexample.  **The honest cap floor is now 10.**
* **§5 THE HUNT LAW** (`deep_witness_gap_four`): any witness deeper than
  `M + 3` inside `3^M` carries gap ≥ 4 — the exact bridge the battery's
  hunts ride: `count(M, M+3) = 0` ⟺ no gap-4 witness below `3^M`.
  Built on the Arsenal's own `ternaryLog3_lt_of_lt_pow`.
* **§6 THE RUNG NESTING** (`rung_nesting`): the congruence tower's
  nesting law — `2^(t+1) ∣ V → 2^t ∣ V` — the survivor sets are nested
  decreasing, the halving law's skeleton.

## THE HONEST SCOPE (the law that never dresses a partial)

Proven here: the three witnesses, the cap floor ≥ 10, the hunt-law
bridge, the nesting.  NOT proven: whether the extremal gap is bounded at
all — the growth question (does gap exceed 185 at some astronomical M?)
is the SAME anti-concentration wall S097 named, now with the empirical
frontier shifted: the wall is not where the census thought it was.
The battery receipts (`battery406k.py`) carry the full survivor tables,
the halving law, the two-method cross-checks, and the beyond-monster
probes — the CI carrier is job `kernel-406sustain` in kills.yml.
-/

namespace SustainLaw406

/-! ## §0 The witness position lists (the battery's extractions, exact) -/

/-- The classical extremal: `256 = 3⁰+3¹+3²+3⁵` (the K=4 rider). -/
def pos256 : List Nat := [0, 1, 2, 5]

/-- **THE GAP-4 STAR**: `711830699769856 = Σ 3^i` over these 16 positions. -/
def posStar4 : List Nat :=
  [0, 1, 4, 5, 9, 12, 14, 16, 17, 20, 21, 23, 26, 28, 29, 31]

/-- **THE GAP-10 MONSTER**: `667799382246031360 = Σ 3^i` over these 22 positions. -/
def posMonster : List Nat :=
  [0, 4, 5, 7, 10, 11, 13, 15, 17, 19, 20, 21, 23, 24, 26, 28, 29, 31, 34, 35, 36, 37]

/-- The 0/1-ternary value reader over a position list. -/
def powSum (l : List Nat) : Nat := (l.map (fun i => 3 ^ i)).sum

/-! ## §1 The classical extremal (gap 3) -/

theorem witness256 :
    powSum pos256 = 256
      ∧ v2r 256 = 8 ∧ ternaryLog3 256 = 5
      ∧ 256 % 3 = 1
      ∧ 0 ∈ pos256 ∧ pos256.Nodup :=
  ⟨by decide, by simp [v2r], by simp [ternaryLog3], by decide, by decide, by decide⟩

/-- The classical extremal gap: `v2r 256 − ternaryLog3 256 = 3`. -/
theorem gap256 : v2r (powSum pos256) - ternaryLog3 (powSum pos256) = 3 := by
  have hS : powSum pos256 = 256 := by decide
  have h1 : v2r 256 = 8 := by simp [v2r]
  have h2 : ternaryLog3 256 = 5 := by simp [ternaryLog3]
  rw [hS, h1, h2]

/-! ## §2 The gap-4 star (the first of its class) -/

theorem witness_star4 :
    powSum posStar4 = 711830699769856
      ∧ v2r 711830699769856 = 35 ∧ ternaryLog3 711830699769856 = 31
      ∧ 711830699769856 % 3 = 1
      ∧ 0 ∈ posStar4 ∧ posStar4.Nodup :=
  ⟨by decide, by simp [v2r], by simp [ternaryLog3], by decide, by decide, by decide⟩

/-- **THE GAP-4 LAW**: `v2r − ternaryLog3 = 4` at the star. -/
theorem gap_star4 : v2r (powSum posStar4) - ternaryLog3 (powSum posStar4) = 4 := by
  have hS : powSum posStar4 = 711830699769856 := by decide
  have h1 : v2r 711830699769856 = 35 := by simp [v2r]
  have h2 : ternaryLog3 711830699769856 = 31 := by simp [ternaryLog3]
  rw [hS, h1, h2]

/-- The two-power valuation law (the Arsenal's three-side companion,
forged here for the two side): `v2r (2^j) = j`, by induction on the
definition's own recursion.  Campaign idiom (`rw [v2r, if_pos]`, the
CardinalWorlds pattern). -/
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
depth — the campaign's rider pins' engine, now grounded on
`v2r_two_pow`). -/
theorem v2r_four_pow (K : Nat) : v2r (4 ^ K) = 2 * K := by
  have h : (4:Nat) ^ K = 2 ^ (2 * K) := by
    rw [show (4:Nat) = 2 ^ 2 from rfl, Nat.pow_mul]
  rw [h, v2r_two_pow]

/-- The star is a deep multiple, never a power of four — no rider here:
`v2r` of the star is the ODD-depth 35; `v2r (4^K) = 2K` is always even. -/
theorem star4_not_rider : ¬ (∃ K : Nat, powSum posStar4 = 4 ^ K) := by
  intro ⟨K, hK⟩
  have hS : powSum posStar4 = 711830699769856 := by decide
  have h1 : v2r 711830699769856 = 35 := by simp [v2r]
  rw [hK] at hS
  rw [← hS] at h1
  rw [v2r_four_pow] at h1
  omega

/-! ## §3 The gap-10 monster (the cap-floor breaker) -/

theorem witness_monster :
    powSum posMonster = 667799382246031360
      ∧ v2r 667799382246031360 = 47 ∧ ternaryLog3 667799382246031360 = 37
      ∧ 667799382246031360 % 3 = 1
      ∧ 0 ∈ posMonster ∧ posMonster.Nodup :=
  ⟨by decide, by simp [v2r], by simp [ternaryLog3], by decide, by decide, by decide⟩

/-- **THE GAP-10 LAW**: `v2r − ternaryLog3 = 10` at the monster. -/
theorem gap_monster : v2r (powSum posMonster) - ternaryLog3 (powSum posMonster) = 10 := by
  have hS : powSum posMonster = 667799382246031360 := by decide
  have h1 : v2r 667799382246031360 = 47 := by simp [v2r]
  have h2 : ternaryLog3 667799382246031360 = 37 := by simp [ternaryLog3]
  rw [hS, h1, h2]

/-- The monster is a deep multiple (odd part 4745), never a power of
four: `v2r` is the ODD-depth 47; `2K = 47` has no natural solution. -/
theorem monster_not_rider : ¬ (∃ K : Nat, powSum posMonster = 4 ^ K) := by
  intro ⟨K, hK⟩
  have hS : powSum posMonster = 667799382246031360 := by decide
  have h1 : v2r 667799382246031360 = 47 := by simp [v2r]
  rw [hK] at hS
  rw [← hS] at h1
  rw [v2r_four_pow] at h1
  omega

/-! ## §4 The cap-floor law (the round's headline: the floor is TEN) -/

/-- **THE CAP-FLOOR LAW.**  Any universal cap constant at or below 9 is
REFUTED by the certified monster: `47 > 37 + 9`.  The honest cap floor
is now 10 — this round raised it from 3. -/
theorem cap_floor_ten :
    ¬ (∀ n : Nat, v2r n ≤ ternaryLog3 n + 9) := by
  intro h
  have h1 := h 667799382246031360
  have h2 : v2r 667799382246031360 = 47 := by simp [v2r]
  have h3 : ternaryLog3 667799382246031360 = 37 := by simp [ternaryLog3]
  rw [h2, h3] at h1
  omega

/-- The classical claim `C = 3` (the census's empirical constant below
`3²¹`) as a UNIVERSAL law is dead by the same witness. -/
theorem cap_three_refuted :
    ¬ (∀ n : Nat, v2r n ≤ ternaryLog3 n + 3) := by
  intro h
  have h1 := h 667799382246031360
  have h2 : v2r 667799382246031360 = 47 := by simp [v2r]
  have h3 : ternaryLog3 667799382246031360 = 37 := by simp [ternaryLog3]
  rw [h2, h3] at h1
  omega

/-! ## §5 The hunt law (the census-bridge, on the Arsenal's own bound) -/

/-- **THE HUNT LAW.**  Any positive `V < 3^M` with `v2r V ≥ M + 3` carries
gap at least 4: by the Arsenal's `ternaryLog3_lt_of_lt_pow`, `V < 3^M`
gives `ternaryLog3 V < M`, so the gap is at least `(M+3) − (M−1) = 4`.
This is the exact bridge the battery's gap-hunts ride: proving
`count(M, M+3) = 0` (no subset of `[0,M)` with `V ≡ 0 mod 2^{M+3}`)
certifies no gap-4 witness below `3^M`. -/
theorem deep_witness_gap_four (V M : Nat) (hV0 : 0 < V) (hVM : V < 3 ^ M)
    (hv : M + 3 ≤ v2r V) : 4 ≤ v2r V - ternaryLog3 V := by
  have h1 : ternaryLog3 V < M := ternaryLog3_lt_of_lt_pow V M hV0 hVM
  omega

/-! ## §6 The rung nesting (the halving law's skeleton) -/

/-- **THE RUNG NESTING.**  The congruence tower's levels nest:
`2^(t+1) ∣ V → 2^t ∣ V`.  The survivor sets `N(M,t)` decrease in `t` —
the empirical halving law of the battery's tables is this nesting's
measure. -/
theorem rung_nesting (V t : Nat) (h : 2 ^ (t + 1) ∣ V) : 2 ^ t ∣ V := by
  obtain ⟨k, hk⟩ := h
  rw [pow_succ] at hk
  exact ⟨2 * k, by rw [hk]; ring⟩

end SustainLaw406

/-! ## §7 THE RECEIPTS (the S098 CI gate's own cure — W100, T6 / ROUND-012).

The `kernel-406sustain` job greps the compile log for
`'SustainLaw406.${SYM}' depends on axioms` over the 14 symbols below
(runs 46957078976 @ abea1db and 46970230299 @ 3155617 both died on
`SUSTAIN_RECEIPT_MISSING: witness256` with an otherwise CLEAN compile and
an ALL-GREEN battery — see `CI_RECEIPTS_W100.md`).  The file as pushed
emitted zero `#print axioms` lines; this block emits exactly the 14
receipts the gate requires.  Pure `#print` commands — zero sorry, zero
new theorems, the compile surface is unchanged. -/

#check SustainLaw406.witness256
#check SustainLaw406.gap256
#check SustainLaw406.witness_star4
#check SustainLaw406.gap_star4
#check SustainLaw406.v2r_two_pow
#check SustainLaw406.v2r_four_pow
#check SustainLaw406.star4_not_rider
#check SustainLaw406.witness_monster
#check SustainLaw406.gap_monster
#check SustainLaw406.monster_not_rider
#check SustainLaw406.cap_floor_ten
#check SustainLaw406.cap_three_refuted
#check SustainLaw406.deep_witness_gap_four
#check SustainLaw406.rung_nesting

#print axioms SustainLaw406.witness256
#print axioms SustainLaw406.gap256
#print axioms SustainLaw406.witness_star4
#print axioms SustainLaw406.gap_star4
#print axioms SustainLaw406.v2r_two_pow
#print axioms SustainLaw406.v2r_four_pow
#print axioms SustainLaw406.star4_not_rider
#print axioms SustainLaw406.witness_monster
#print axioms SustainLaw406.gap_monster
#print axioms SustainLaw406.monster_not_rider
#print axioms SustainLaw406.cap_floor_ten
#print axioms SustainLaw406.cap_three_refuted
#print axioms SustainLaw406.deep_witness_gap_four
#print axioms SustainLaw406.rung_nesting
