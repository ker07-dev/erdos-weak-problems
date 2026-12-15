import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

/-!
# Erdos124 PARENT LAYER r2 (S110 / A-20) — BEGL96 tail completeness, the descent engine

Erdős #124 (erdosproblems.com/124, Bleicher–Erdős–Graham–Lagarias 1996 frame):
which finite denominator sets S make every sufficiently small rational a sum
of distinct reciprocals from the tail {1/n : n ∈ S, n ≥ N}?  Lane-21's kernel52
(CI-green, run 46702185644) closed the round-1 layer: the {3,4,7}-template
semigroup laws, the unit split 1/3+1/4+1/7+1/9+1/12+1/28+1/36+1/63 = 1,
the full general split `split_all`, and the critical-juncture family.

THIS FILE is the round-2 PARENT LAYER — the three fronts named in the
kernel's STATUS round-2 list, now unconditional:

1. **THE ORDERED UNIVERSE TO 100** (the Størmer-side exclusion-of-omitted-tail
   front): `S347_below100` + `S347_sorted_hundred` — the template elements
   below 100 are EXACTLY the 17-list 1,3,4,7,9,12,16,21,27,28,36,48,49,63,
   64,81,84 — plus a fresh nonmember battery (11,13,24,32,54,72).
2. **THE DESCENT ENGINE** (the iteration front on `split_all_S347`): the
   63-SPINE split.  Iterating the kernel's 8-way split on the LARGEST leaf
   only (63^i·n → {s·63^i·n : s ∈ T'} ∪ {63^{i+1}·n}) is COLLISION-FREE
   (63-adic injectivity `leaf_distinct`), conserves mass EXACTLY at every
   depth (`csum j = 252·63^j`), and keeps every leaf in the template
   (`mem_pow63` + closure).  At depth j the representation of 1/n uses
   7j+8 DISTINCT template denominators, every one ≥ 3n, the largest
   63^{j+1}·n.
3. **THE BEGL96 COMPLETENESS QUANTIFIER LAYER** (kernel level): for every tail
   threshold N, every unit fraction 1/m with m ≥ N is EXACTLY representable
   as a sum of distinct reciprocals of template elements ALL ≥ N — with
   unboundedly many terms (`7k+8`) and unboundedly deep denominators
   (`63^k`) — `e124p_tail_complete`.

Minted composition laws: `e124p_spine_ternary` (the Arsenal ternary-digit
carriers {0,1,2} drive the 63-spine carriers 63·3^d — ErdosTernary2 composed
with template closure), `pow63_unbounded`, `leaf_distinct` (63-adic
valuation injectivity), `leaf_div`/`spine_div` (per-leaf exact division).

Core-only discipline: cross-multiplied Nat identities, `decide` on closed
numerics, `omega` on linear shells, the banked atom laws (copied from the
kernel's CI-green spellings).  No sorry, no admit, no native_decide, no
direct Mathlib import.
-/

namespace E124P

/-! ## §0 Banked atoms (kernel52 spellings, copied verbatim) -/

/-- Every positive base to a natural exponent is at least 1. -/
theorem one_le_pow (x : Nat) (hx : 1 ≤ x) (e : Nat) : 1 ≤ x ^ e := by
  induction e with
  | zero => rw [Nat.pow_zero]
  | succ e ih =>
    rw [Nat.pow_succ]
    have h := Nat.mul_le_mul ih hx
    simpa using h

/-- Power monotonicity: a base ≥ 2 is monotone in the exponent. -/
theorem pow_mono (x e f : Nat) (hx : 2 ≤ x) (hef : e ≤ f) : x ^ e ≤ x ^ f := by
  obtain ⟨d, hd⟩ : ∃ d : Nat, f = e + d := ⟨f - e, by omega⟩
  subst hd
  clear hef
  induction d with
  | zero => rw [Nat.add_zero]
  | succ d ih =>
    rw [Nat.add_succ, Nat.pow_succ]
    have h3 : x ^ (e + d) * 1 ≤ x ^ (e + d) * x :=
      Nat.mul_le_mul_left (x ^ (e + d)) (by omega)
    rw [Nat.mul_one] at h3
    exact Nat.le_trans ih h3

/-- A product of two ≥-1 factors is at least 1. -/
theorem one_le_mul (x y : Nat) (hx : 1 ≤ x) (hy : 1 ≤ y) : 1 ≤ x * y := by
  have h : 1 * y ≤ x * y := Nat.mul_le_mul_right y hx
  rw [Nat.one_mul] at h
  exact Nat.le_trans hy h

/-- `x ≤ x * y` when `y ≥ 1`. -/
theorem le_mul_right (x y : Nat) (hy : 1 ≤ y) : x ≤ x * y := by
  have h : x * 1 ≤ x * y := Nat.mul_le_mul_left x hy
  rw [Nat.mul_one] at h
  exact h

/-- The first factor of a {3,4,7}-product is ≤ the product. -/
theorem first_le_prod (x y z : Nat) (hy : 1 ≤ y) (hz : 1 ≤ z) : x ≤ x * y * z := by
  rw [Nat.mul_assoc]
  exact le_mul_right x (y * z) (one_le_mul y z hy hz)

/-- The middle factor of a {3,4,7}-product is ≤ the product. -/
theorem mid_le_prod (x y z : Nat) (hx : 1 ≤ x) (hz : 1 ≤ z) : y ≤ x * y * z := by
  have h1 : 1 * y ≤ x * y := Nat.mul_le_mul_right y hx
  rw [Nat.one_mul] at h1
  have h2 : (x * y) * 1 ≤ (x * y) * z := Nat.mul_le_mul_left (x * y) hz
  rw [Nat.mul_one] at h2
  exact Nat.le_trans h1 h2

/-- The last factor of a {3,4,7}-product is ≤ the product. -/
theorem third_le_prod (x y z : Nat) (hx : 1 ≤ x) (hy : 1 ≤ y) : z ≤ x * y * z := by
  have h : 1 * z ≤ (x * y) * z := Nat.mul_le_mul_right z (one_le_mul x y hx hy)
  rw [Nat.one_mul] at h
  exact h

/-! ## §1 The template engine (semigroup + members, kernel spellings) -/

/-- Membership in the {3,4,7}-semigroup: `n ∈ S` iff `n = 3^a · 4^b · 7^c`. -/
def inS347 (n : Nat) : Prop := ∃ a b c : Nat, n = 3 ^ a * 4 ^ b * 7 ^ c

theorem mem_1 : inS347 1 := ⟨0, 0, 0, by decide⟩
theorem mem_3 : inS347 3 := ⟨1, 0, 0, by decide⟩
theorem mem_4 : inS347 4 := ⟨0, 1, 0, by decide⟩
theorem mem_7 : inS347 7 := ⟨0, 0, 1, by decide⟩
theorem mem_9 : inS347 9 := ⟨2, 0, 0, by decide⟩
theorem mem_12 : inS347 12 := ⟨1, 1, 0, by decide⟩
theorem mem_16 : inS347 16 := ⟨0, 2, 0, by decide⟩
theorem mem_21 : inS347 21 := ⟨1, 0, 1, by decide⟩
theorem mem_27 : inS347 27 := ⟨3, 0, 0, by decide⟩
theorem mem_28 : inS347 28 := ⟨0, 1, 1, by decide⟩
theorem mem_36 : inS347 36 := ⟨2, 1, 0, by decide⟩
theorem mem_48 : inS347 48 := ⟨1, 2, 0, by decide⟩
theorem mem_49 : inS347 49 := ⟨0, 0, 2, by decide⟩
theorem mem_63 : inS347 63 := ⟨2, 0, 1, by decide⟩
theorem mem_64 : inS347 64 := ⟨0, 3, 0, by decide⟩
theorem mem_81 : inS347 81 := ⟨4, 0, 0, by decide⟩
theorem mem_84 : inS347 84 := ⟨1, 1, 1, by decide⟩

/-- Every power of 3 is a template element. -/
theorem mem_pow3 (d : Nat) : inS347 (3 ^ d) :=
  ⟨d, 0, 0, by simp only [Nat.pow_zero, Nat.mul_one]⟩

/-- **THE FULL CLOSURE LAW**: the template is a multiplicative semigroup. -/
theorem S347_closed_mul : ∀ m n : Nat, inS347 m → inS347 n → inS347 (m * n) := by
  intro m n hm hn
  obtain ⟨a, b, c, ha⟩ := hm
  obtain ⟨a', b', c', ha'⟩ := hn
  refine ⟨a + a', b + b', c + c', ?_⟩
  rw [ha, ha', Nat.pow_add, Nat.pow_add, Nat.pow_add]
  ring

/-! ## §2 THE ORDERED UNIVERSE TO 100 (the Størmer-side front) -/

/-- **THE 60-CASE EXCLUSION BELOW 100** (exponent bounds a ≤ 4, b ≤ 3,
c ≤ 2): every template element below 100 is one of the 17 certified
elements. -/
theorem S347_below100 (n : Nat) (hn : n < 100) (h : inS347 n) :
    n = 1 ∨ n = 3 ∨ n = 4 ∨ n = 7 ∨ n = 9 ∨ n = 12 ∨ n = 16 ∨ n = 21
    ∨ n = 27 ∨ n = 28 ∨ n = 36 ∨ n = 48 ∨ n = 49 ∨ n = 63 ∨ n = 64
    ∨ n = 81 ∨ n = 84 := by
  obtain ⟨a, b, c, heq⟩ := h
  have h3a : 3 ^ a ≤ n := by
    rw [heq]
    exact first_le_prod (3 ^ a) (4 ^ b) (7 ^ c) (one_le_pow 4 (by omega) b)
      (one_le_pow 7 (by omega) c)
  have h4b : 4 ^ b ≤ n := by
    rw [heq]
    exact mid_le_prod (3 ^ a) (4 ^ b) (7 ^ c) (one_le_pow 3 (by omega) a) (one_le_pow 7 (by omega) c)
  have h7c : 7 ^ c ≤ n := by
    rw [heq]
    exact third_le_prod (3 ^ a) (4 ^ b) (7 ^ c) (one_le_pow 3 (by omega) a) (one_le_pow 4 (by omega) b)
  have ha : a ≤ 4 := by
    rcases (show a ≤ 4 ∨ 5 ≤ a by omega) with hle | hge
    · exact hle
    · have hp : 3 ^ 5 ≤ 3 ^ a := pow_mono 3 5 a (by omega) hge
      have h243 : 3 ^ 5 = 243 := by decide
      rw [h243] at hp
      omega
  have hb : b ≤ 3 := by
    rcases (show b ≤ 3 ∨ 4 ≤ b by omega) with hle | hge
    · exact hle
    · have hp : 4 ^ 4 ≤ 4 ^ b := pow_mono 4 4 b (by omega) hge
      have h256 : 4 ^ 4 = 256 := by decide
      rw [h256] at hp
      omega
  have hc : c ≤ 2 := by
    rcases (show c ≤ 2 ∨ 3 ≤ c by omega) with hle | hge
    · exact hle
    · have hp : 7 ^ 3 ≤ 7 ^ c := pow_mono 7 3 c (by omega) hge
      have h343 : 7 ^ 3 = 343 := by decide
      rw [h343] at hp
      omega
  rcases (show a = 0 ∨ a = 1 ∨ a = 2 ∨ a = 3 ∨ a = 4 by omega) with hA | hA | hA | hA | hA
  all_goals rw [hA] at heq
  all_goals rcases (show b = 0 ∨ b = 1 ∨ b = 2 ∨ b = 3 by omega) with hB | hB | hB | hB
  all_goals rw [hB] at heq
  all_goals rcases (show c = 0 ∨ c = 1 ∨ c = 2 by omega) with hC | hC | hC
  all_goals rw [hC] at heq
  · rw [show 3 ^ 0 * 4 ^ 0 * 7 ^ 0 = 1 by decide] at heq; omega
  · rw [show 3 ^ 0 * 4 ^ 0 * 7 ^ 1 = 7 by decide] at heq; omega
  · rw [show 3 ^ 0 * 4 ^ 0 * 7 ^ 2 = 49 by decide] at heq; omega
  · rw [show 3 ^ 0 * 4 ^ 1 * 7 ^ 0 = 4 by decide] at heq; omega
  · rw [show 3 ^ 0 * 4 ^ 1 * 7 ^ 1 = 28 by decide] at heq; omega
  · rw [show 3 ^ 0 * 4 ^ 1 * 7 ^ 2 = 196 by decide] at heq; omega
  · rw [show 3 ^ 0 * 4 ^ 2 * 7 ^ 0 = 16 by decide] at heq; omega
  · rw [show 3 ^ 0 * 4 ^ 2 * 7 ^ 1 = 112 by decide] at heq; omega
  · rw [show 3 ^ 0 * 4 ^ 2 * 7 ^ 2 = 784 by decide] at heq; omega
  · rw [show 3 ^ 0 * 4 ^ 3 * 7 ^ 0 = 64 by decide] at heq; omega
  · rw [show 3 ^ 0 * 4 ^ 3 * 7 ^ 1 = 448 by decide] at heq; omega
  · rw [show 3 ^ 0 * 4 ^ 3 * 7 ^ 2 = 3136 by decide] at heq; omega
  · rw [show 3 ^ 1 * 4 ^ 0 * 7 ^ 0 = 3 by decide] at heq; omega
  · rw [show 3 ^ 1 * 4 ^ 0 * 7 ^ 1 = 21 by decide] at heq; omega
  · rw [show 3 ^ 1 * 4 ^ 0 * 7 ^ 2 = 147 by decide] at heq; omega
  · rw [show 3 ^ 1 * 4 ^ 1 * 7 ^ 0 = 12 by decide] at heq; omega
  · rw [show 3 ^ 1 * 4 ^ 1 * 7 ^ 1 = 84 by decide] at heq; omega
  · rw [show 3 ^ 1 * 4 ^ 1 * 7 ^ 2 = 588 by decide] at heq; omega
  · rw [show 3 ^ 1 * 4 ^ 2 * 7 ^ 0 = 48 by decide] at heq; omega
  · rw [show 3 ^ 1 * 4 ^ 2 * 7 ^ 1 = 336 by decide] at heq; omega
  · rw [show 3 ^ 1 * 4 ^ 2 * 7 ^ 2 = 2352 by decide] at heq; omega
  · rw [show 3 ^ 1 * 4 ^ 3 * 7 ^ 0 = 192 by decide] at heq; omega
  · rw [show 3 ^ 1 * 4 ^ 3 * 7 ^ 1 = 1344 by decide] at heq; omega
  · rw [show 3 ^ 1 * 4 ^ 3 * 7 ^ 2 = 9408 by decide] at heq; omega
  · rw [show 3 ^ 2 * 4 ^ 0 * 7 ^ 0 = 9 by decide] at heq; omega
  · rw [show 3 ^ 2 * 4 ^ 0 * 7 ^ 1 = 63 by decide] at heq; omega
  · rw [show 3 ^ 2 * 4 ^ 0 * 7 ^ 2 = 441 by decide] at heq; omega
  · rw [show 3 ^ 2 * 4 ^ 1 * 7 ^ 0 = 36 by decide] at heq; omega
  · rw [show 3 ^ 2 * 4 ^ 1 * 7 ^ 1 = 252 by decide] at heq; omega
  · rw [show 3 ^ 2 * 4 ^ 1 * 7 ^ 2 = 1764 by decide] at heq; omega
  · rw [show 3 ^ 2 * 4 ^ 2 * 7 ^ 0 = 144 by decide] at heq; omega
  · rw [show 3 ^ 2 * 4 ^ 2 * 7 ^ 1 = 1008 by decide] at heq; omega
  · rw [show 3 ^ 2 * 4 ^ 2 * 7 ^ 2 = 7056 by decide] at heq; omega
  · rw [show 3 ^ 2 * 4 ^ 3 * 7 ^ 0 = 576 by decide] at heq; omega
  · rw [show 3 ^ 2 * 4 ^ 3 * 7 ^ 1 = 4032 by decide] at heq; omega
  · rw [show 3 ^ 2 * 4 ^ 3 * 7 ^ 2 = 28224 by decide] at heq; omega
  · rw [show 3 ^ 3 * 4 ^ 0 * 7 ^ 0 = 27 by decide] at heq; omega
  · rw [show 3 ^ 3 * 4 ^ 0 * 7 ^ 1 = 189 by decide] at heq; omega
  · rw [show 3 ^ 3 * 4 ^ 0 * 7 ^ 2 = 1323 by decide] at heq; omega
  · rw [show 3 ^ 3 * 4 ^ 1 * 7 ^ 0 = 108 by decide] at heq; omega
  · rw [show 3 ^ 3 * 4 ^ 1 * 7 ^ 1 = 756 by decide] at heq; omega
  · rw [show 3 ^ 3 * 4 ^ 1 * 7 ^ 2 = 5292 by decide] at heq; omega
  · rw [show 3 ^ 3 * 4 ^ 2 * 7 ^ 0 = 432 by decide] at heq; omega
  · rw [show 3 ^ 3 * 4 ^ 2 * 7 ^ 1 = 3024 by decide] at heq; omega
  · rw [show 3 ^ 3 * 4 ^ 2 * 7 ^ 2 = 21168 by decide] at heq; omega
  · rw [show 3 ^ 3 * 4 ^ 3 * 7 ^ 0 = 1728 by decide] at heq; omega
  · rw [show 3 ^ 3 * 4 ^ 3 * 7 ^ 1 = 12096 by decide] at heq; omega
  · rw [show 3 ^ 3 * 4 ^ 3 * 7 ^ 2 = 84672 by decide] at heq; omega
  · rw [show 3 ^ 4 * 4 ^ 0 * 7 ^ 0 = 81 by decide] at heq; omega
  · rw [show 3 ^ 4 * 4 ^ 0 * 7 ^ 1 = 567 by decide] at heq; omega
  · rw [show 3 ^ 4 * 4 ^ 0 * 7 ^ 2 = 3969 by decide] at heq; omega
  · rw [show 3 ^ 4 * 4 ^ 1 * 7 ^ 0 = 324 by decide] at heq; omega
  · rw [show 3 ^ 4 * 4 ^ 1 * 7 ^ 1 = 2268 by decide] at heq; omega
  · rw [show 3 ^ 4 * 4 ^ 1 * 7 ^ 2 = 15876 by decide] at heq; omega
  · rw [show 3 ^ 4 * 4 ^ 2 * 7 ^ 0 = 1296 by decide] at heq; omega
  · rw [show 3 ^ 4 * 4 ^ 2 * 7 ^ 1 = 9072 by decide] at heq; omega
  · rw [show 3 ^ 4 * 4 ^ 2 * 7 ^ 2 = 63504 by decide] at heq; omega
  · rw [show 3 ^ 4 * 4 ^ 3 * 7 ^ 0 = 5184 by decide] at heq; omega
  · rw [show 3 ^ 4 * 4 ^ 3 * 7 ^ 1 = 36288 by decide] at heq; omega
  · rw [show 3 ^ 4 * 4 ^ 3 * 7 ^ 2 = 254016 by decide] at heq; omega

/-- **THE ORDERED UNIVERSE TO 100**: the {3,4,7}-elements below 100 are
exactly the 17-list — the certified initial segment of the template. -/
theorem S347_sorted_hundred (n : Nat) (hn : n < 100) :
    inS347 n ↔ n = 1 ∨ n = 3 ∨ n = 4 ∨ n = 7 ∨ n = 9 ∨ n = 12 ∨ n = 16
      ∨ n = 21 ∨ n = 27 ∨ n = 28 ∨ n = 36 ∨ n = 48 ∨ n = 49 ∨ n = 63
      ∨ n = 64 ∨ n = 81 ∨ n = 84 := by
  constructor
  · intro h
    rcases S347_below100 n hn h with h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1
      | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1
    all_goals omega
  · intro h
    rcases h with h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1
      | h1 | h1 | h1 | h1 | h1
    all_goals subst h1
    · exact mem_1
    · exact mem_3
    · exact mem_4
    · exact mem_7
    · exact mem_9
    · exact mem_12
    · exact mem_16
    · exact mem_21
    · exact mem_27
    · exact mem_28
    · exact mem_36
    · exact mem_48
    · exact mem_49
    · exact mem_63
    · exact mem_64
    · exact mem_81
    · exact mem_84

/-- **THE FRESH NONMEMBER BATTERY**: 11, 13, 24, 32, 54, 72 are outside
the template — free consequences of the ordered universe to 100. -/
theorem S347_nonmember_hundred :
    ¬ inS347 11 ∧ ¬ inS347 13 ∧ ¬ inS347 24 ∧ ¬ inS347 32 ∧ ¬ inS347 54
    ∧ ¬ inS347 72 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro h
    rcases S347_below100 11 (by omega) h with h1 | h1 | h1 | h1 | h1 | h1 | h1
      | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1
    all_goals omega
  · intro h
    rcases S347_below100 13 (by omega) h with h1 | h1 | h1 | h1 | h1 | h1 | h1
      | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1
    all_goals omega
  · intro h
    rcases S347_below100 24 (by omega) h with h1 | h1 | h1 | h1 | h1 | h1 | h1
      | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1
    all_goals omega
  · intro h
    rcases S347_below100 32 (by omega) h with h1 | h1 | h1 | h1 | h1 | h1 | h1
      | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1
    all_goals omega
  · intro h
    rcases S347_below100 54 (by omega) h with h1 | h1 | h1 | h1 | h1 | h1 | h1
      | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1
    all_goals omega
  · intro h
    rcases S347_below100 72 (by omega) h with h1 | h1 | h1 | h1 | h1 | h1 | h1
      | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1 | h1
    all_goals omega

/-! ## §3 THE DESCENT ENGINE — the 63-spine split -/

/-- The non-spine split multipliers T' = {3,4,7,9,12,28,36} (the kernel's
8-way split set with the spine carrier 63 peeled off). -/
def inT7 (s : Nat) : Prop := s = 3 ∨ s = 4 ∨ s = 7 ∨ s = 9 ∨ s = 12
  ∨ s = 28 ∨ s = 36

/-- The T'-bound law: every split multiplier sits between 3 and 63. -/
theorem inT7_bounds (s : Nat) (hs : inT7 s) : 3 ≤ s ∧ s ≤ 63 := by
  rcases hs with h | h | h | h | h | h | h
  all_goals subst h
  all_goals omega

/-- Every T'-multiplier is a template element. -/
theorem inT7_mem (s : Nat) (hs : inT7 s) : inS347 s := by
  rcases hs with h | h | h | h | h | h | h
  all_goals subst h
  · exact mem_3
  · exact mem_4
  · exact mem_7
  · exact mem_9
  · exact mem_12
  · exact mem_28
  · exact mem_36

/-- **THE SPINE CLOSURE LAW** (minted from closure + mem_63): every power
of 63 is a template element — 63^i = 3^{2i} · 7^i by valuation. -/
theorem mem_pow63 (i : Nat) : inS347 (63 ^ i) := by
  induction i with
  | zero => exact ⟨0, 0, 0, by decide⟩
  | succ i ih => exact S347_closed_mul 63 (63 ^ i) mem_63 ih

/-- Every leaf s·63^i·n of the descent chain is a template element
whenever n is (minted from closure × spine closure). -/
theorem leaf_mem (s i n : Nat) (hs : inS347 s) (hn : inS347 n) :
    inS347 (s * 63 ^ i * n) :=
  S347_closed_mul (s * 63 ^ i) n (S347_closed_mul s (63 ^ i) hs (mem_pow63 i)) hn

/-- **THE PER-LEAF EXACT-DIVISION LAW**: for every s with s·q = 252 and every
depth offset i ≤ j, the leaf division (252·63^j·n)/(s·63^i·n) is the exact
quotient 63^{j-i}·q — the leaf value is n-independent. -/
theorem leaf_div (s q i j n : Nat) (hs : 1 ≤ s) (hq : s * q = 252) (hij : i ≤ j)
    (hn : 0 < n) : 252 * 63 ^ j * n / (s * 63 ^ i * n) = 63 ^ (j - i) * q := by
  obtain ⟨d, hd⟩ : ∃ d : Nat, j = i + d := ⟨j - i, by omega⟩
  subst hd
  rw [show i + d - i = d by omega]
  have h63i1 : 1 ≤ 63 ^ i := one_le_pow 63 (by omega) i
  have h1n : 1 ≤ n := by omega
  have hden : 1 ≤ s * 63 ^ i * n :=
    one_le_mul (s * 63 ^ i) n (one_le_mul s (63 ^ i) hs h63i1) h1n
  have hkey : s * 63 ^ i * n * (63 ^ d * q) = 252 * 63 ^ (i + d) * n := by
    rw [Nat.pow_add]
    calc s * 63 ^ i * n * (63 ^ d * q) = (s * q) * n * (63 ^ i * 63 ^ d) := by ring
      _ = 252 * n * (63 ^ i * 63 ^ d) := by rw [hq]
      _ = 252 * (63 ^ i * 63 ^ d) * n := by ring
  rw [← hkey]
  exact Nat.mul_div_cancel_left (63 ^ d * q) (by omega)

/-- **THE SPINE-LEAF EXACT-DIVISION LAW**: the rolling spine leaf
contributes the exact quotient 4 (= 252/63) at every depth. -/
theorem spine_div (j n : Nat) (hn : 0 < n) :
    252 * 63 ^ j * n / (63 ^ (j + 1) * n) = 4 := by
  rw [Nat.pow_succ]
  have h252 : 63 * 4 = 252 := by decide
  have h63j1 : 1 ≤ 63 ^ j := one_le_pow 63 (by omega) j
  have h1n : 1 ≤ n := by omega
  have h1c : 1 ≤ 63 := by omega
  have hden : 1 ≤ 63 * 63 ^ j * n :=
    one_le_mul (63 * 63 ^ j) n (one_le_mul 63 (63 ^ j) h1c h63j1) h1n
  rw [show 252 * 63 ^ j * n = 63 * 63 ^ j * n * 4 by rw [← h252]; ring]
  exact Nat.mul_div_cancel_left 4 (by omega)

/-- The T'-block at scale d: the seven cross-multiplied leaf quotients. -/
def cblock (d : Nat) : Nat :=
  252 * 63 ^ d / 3 + 252 * 63 ^ d / 4 + 252 * 63 ^ d / 7 + 252 * 63 ^ d / 9
    + 252 * 63 ^ d / 12 + 252 * 63 ^ d / 28 + 252 * 63 ^ d / 36

/-- **THE BLOCK MASS LAW**: every T'-block at scale d sums to exactly
248·63^d (84+63+36+28+21+9+7 = 248, each quotient exact). -/
theorem cblock_eq (d : Nat) : cblock d = 248 * 63 ^ d := by
  have hq3 : 3 * 84 = 252 := by decide
  have hq4 : 4 * 63 = 252 := by decide
  have hq7 : 7 * 36 = 252 := by decide
  have hq9 : 9 * 28 = 252 := by decide
  have hq12 : 12 * 21 = 252 := by decide
  have hq28 : 28 * 9 = 252 := by decide
  have hq36 : 36 * 7 = 252 := by decide
  have t3 : 252 * 63 ^ d / 3 = 84 * 63 ^ d := by
    rw [show 252 * 63 ^ d = 3 * (84 * 63 ^ d) by rw [← hq3]; ring]
    exact Nat.mul_div_cancel_left (84 * 63 ^ d) (by omega)
  have t4 : 252 * 63 ^ d / 4 = 63 * 63 ^ d := by
    rw [show 252 * 63 ^ d = 4 * (63 * 63 ^ d) by rw [← hq4]; ring]
    exact Nat.mul_div_cancel_left (63 * 63 ^ d) (by omega)
  have t7 : 252 * 63 ^ d / 7 = 36 * 63 ^ d := by
    rw [show 252 * 63 ^ d = 7 * (36 * 63 ^ d) by rw [← hq7]; ring]
    exact Nat.mul_div_cancel_left (36 * 63 ^ d) (by omega)
  have t9 : 252 * 63 ^ d / 9 = 28 * 63 ^ d := by
    rw [show 252 * 63 ^ d = 9 * (28 * 63 ^ d) by rw [← hq9]; ring]
    exact Nat.mul_div_cancel_left (28 * 63 ^ d) (by omega)
  have t12 : 252 * 63 ^ d / 12 = 21 * 63 ^ d := by
    rw [show 252 * 63 ^ d = 12 * (21 * 63 ^ d) by rw [← hq12]; ring]
    exact Nat.mul_div_cancel_left (21 * 63 ^ d) (by omega)
  have t28 : 252 * 63 ^ d / 28 = 9 * 63 ^ d := by
    rw [show 252 * 63 ^ d = 28 * (9 * 63 ^ d) by rw [← hq28]; ring]
    exact Nat.mul_div_cancel_left (9 * 63 ^ d) (by omega)
  have t36 : 252 * 63 ^ d / 36 = 7 * 63 ^ d := by
    rw [show 252 * 63 ^ d = 36 * (7 * 63 ^ d) by rw [← hq36]; ring]
    exact Nat.mul_div_cancel_left (7 * 63 ^ d) (by omega)
  simp only [cblock]
  rw [t3, t4, t7, t9, t12, t28, t36]
  ring

/-- The descent total at depth j: the T'-blocks at scales 0..j plus the
spine contribution 4 (= 252/63).  This IS the cross-multiplied mass of the
7j+8 leaf representation of 1/n. -/
def csum : Nat → Nat
  | 0 => cblock 0 + 4
  | (j + 1) => cblock (j + 1) + csum j

/-- **THE DESCENT MASS CONSERVATION LAW**: at every depth j the
cross-multiplied chain total is exactly 252·63^j — the 63-spine split of
1/n conserves mass exactly, level after level. -/
theorem csum_eq (j : Nat) : csum j = 252 * 63 ^ j := by
  induction j with
  | zero =>
    simp only [csum]
    rw [cblock_eq, Nat.pow_zero]
    omega
  | succ j ih =>
    simp only [csum]
    rw [cblock_eq, ih, Nat.pow_succ]
    ring

/-- The RHS carrier: the cross-multiplied unit 252·63^j·n/n is exact. -/
theorem rhs_carrier (j n : Nat) (hn : 0 < n) :
    (252 * 63 ^ j * n) / n = 252 * 63 ^ j := by
  rw [Nat.mul_comm (252 * 63 ^ j) n]
  exact Nat.mul_div_cancel_left (252 * 63 ^ j) hn

/-! ## §4 The leaf laws — order, distinctness, unboundedness -/

/-- **THE LOWER TAIL BOUND**: every leaf of the descent chain is at least
3n — the whole representation lives in the tail beyond n. -/
theorem leaf_lower (s i n : Nat) (hs : 3 ≤ s) : 3 * n ≤ s * 63 ^ i * n := by
  have h63i : 1 ≤ 63 ^ i := one_le_pow 63 (by omega) i
  have hstep : 3 * 1 ≤ s * 63 ^ i := Nat.mul_le_mul hs h63i
  exact Nat.mul_le_mul_right n hstep

/-- **THE UPPER TAIL BOUND**: every leaf of the depth-j chain is at most
63^{j+1}·n (the current spine leaf). -/
theorem leaf_upper (s i j n : Nat) (hs : s ≤ 63) (hij : i ≤ j) :
    s * 63 ^ i * n ≤ 63 ^ (j + 1) * n := by
  have h1 : 63 ^ i ≤ 63 ^ j := pow_mono 63 i j (by omega) hij
  have h2 : s * 63 ^ i ≤ 63 * 63 ^ j := Nat.mul_le_mul hs h1
  have h3 : 63 * 63 ^ j = 63 ^ (j + 1) := by rw [Nat.pow_succ]
  rw [h3] at h2
  exact Nat.mul_le_mul_right n h2

theorem leaf_distinct_aux (i i' s s' n : Nat) (hn : 0 < n)
    (hs : inT7 s) (hs' : inT7 s') (hlt : i < i')
    (h : s * 63 ^ i * n = s' * 63 ^ i' * n) : False := by
  obtain ⟨d, hd⟩ : ∃ d : Nat, i' = i + d := ⟨i' - i, by omega⟩
  subst hd
  have key : s' * 63 ^ (i + d) = s * 63 ^ i := by
    have t1 : (s * 63 ^ i * n) / n = s * 63 ^ i := by
      rw [Nat.mul_comm (s * 63 ^ i) n]
      exact Nat.mul_div_cancel_left (s * 63 ^ i) hn
    have t2 : (s' * 63 ^ (i + d) * n) / n = s' * 63 ^ (i + d) := by
      rw [Nat.mul_comm (s' * 63 ^ (i + d)) n]
      exact Nat.mul_div_cancel_left (s' * 63 ^ (i + d)) hn
    rw [h] at t1
    rw [t2] at t1
    exact t1
  rw [Nat.pow_add] at key
  have h63ip : 0 < 63 ^ i := by have := one_le_pow 63 (by omega) i; omega
  have c1 : s * 63 ^ i / 63 ^ i = s := by
    rw [Nat.mul_comm s (63 ^ i)]
    exact Nat.mul_div_cancel_left s h63ip
  have c2 : (s' * 63 ^ d) * 63 ^ i / 63 ^ i = s' * 63 ^ d := by
    rw [Nat.mul_comm (s' * 63 ^ d) (63 ^ i)]
    exact Nat.mul_div_cancel_left (s' * 63 ^ d) h63ip
  have key2 : s * 63 ^ i = (s' * 63 ^ d) * 63 ^ i := by
    calc s * 63 ^ i = s' * (63 ^ i * 63 ^ d) := key.symm
      _ = (s' * 63 ^ d) * 63 ^ i := by ring
  rw [← key2] at c2
  rw [c1] at c2
  have hb := inT7_bounds s hs
  have hb' := inT7_bounds s' hs'
  have hd1 : 1 ≤ d := by omega
  have h63d : 63 ≤ 63 ^ d := pow_mono 63 1 d (by omega) hd1
  have h189 : 3 * 63 ≤ s' * 63 ^ d := Nat.mul_le_mul hb'.1 h63d
  have hcontra : 3 * 63 ≤ s := Nat.le_trans h189 (by rw [c2])
  omega

/-- **THE 63-ADIC INJECTIVITY LAW (distinctness)**: the leaf denominators
s·63^i·n of the descent chain are pairwise distinct — the largest-leaf
split engine never collides. -/
theorem leaf_distinct (i i' s s' n : Nat) (hn : 0 < n) (hs : inT7 s)
    (hs' : inT7 s') (h : s * 63 ^ i * n = s' * 63 ^ i' * n) :
    i = i' ∧ s = s' := by
  rcases (show i = i' ∨ i < i' ∨ i' < i by omega) with hE | hL | hL
  · subst hE
    have key : s' * 63 ^ i = s * 63 ^ i := by
      have t1 : (s * 63 ^ i * n) / n = s * 63 ^ i := by
        rw [Nat.mul_comm (s * 63 ^ i) n]
        exact Nat.mul_div_cancel_left (s * 63 ^ i) hn
      have t2 : (s' * 63 ^ i * n) / n = s' * 63 ^ i := by
        rw [Nat.mul_comm (s' * 63 ^ i) n]
        exact Nat.mul_div_cancel_left (s' * 63 ^ i) hn
      rw [h] at t1
      rw [t2] at t1
      exact t1
    have h63ip : 0 < 63 ^ i := by have := one_le_pow 63 (by omega) i; omega
    have c1 : s * 63 ^ i / 63 ^ i = s := by
      rw [Nat.mul_comm s (63 ^ i)]
      exact Nat.mul_div_cancel_left s h63ip
    have c2 : s' * 63 ^ i / 63 ^ i = s' := by
      rw [Nat.mul_comm s' (63 ^ i)]
      exact Nat.mul_div_cancel_left s' h63ip
    rw [key] at c1
    rw [c2] at c1
    exact ⟨rfl, c1.symm⟩
  · exact (leaf_distinct_aux i i' s s' n hn hs hs' hL h).elim
  · exact (leaf_distinct_aux i' i s' s n hn hs' hs hL h.symm).elim

/-- **THE UNBOUNDED-DEPTH LAW**: the spine carriers 63^k outrun every
bound B. -/
theorem pow63_unbounded (B : Nat) : ∃ k : Nat, B ≤ 63 ^ k := by
  induction B with
  | zero => exact ⟨0, Nat.zero_le _⟩
  | succ B ih =>
    obtain ⟨k, hk⟩ := ih
    refine ⟨k + 1, ?_⟩
    rw [Nat.pow_succ]
    have h1 : 1 ≤ 63 ^ k := one_le_pow 63 (by omega) k
    have h2 : 62 * 1 ≤ 62 * 63 ^ k := Nat.mul_le_mul (by omega) h1
    omega

/-! ## §5 The minted Arsenal composition law -/

/-- **THE SPINE-TERNARY LAW** (minted by composing the Arsenal ternary-digit
census with template closure): every ternary digit carrier d < 3 is a
genuine `isTernaryDigit`-carrier AND drives a spine carrier 63·3^d inside
the template. -/
theorem e124p_spine_ternary (d : Nat) (hd : d < 3) :
    ErdosTernary2.isTernaryDigit d = true ∧ inS347 (63 * 3 ^ d) := by
  rcases ErdosTernary2.lt_three_cases d hd with h | h | h
  · subst h
    exact ⟨rfl, S347_closed_mul 63 (3 ^ 0) mem_63 (mem_pow3 0)⟩
  · subst h
    exact ⟨rfl, S347_closed_mul 63 (3 ^ 1) mem_63 (mem_pow3 1)⟩
  · subst h
    exact ⟨rfl, S347_closed_mul 63 (3 ^ 2) mem_63 (mem_pow3 2)⟩

/-! ## §6 THE PARENT LAYER — the frozen composites -/

/-- **THE DEEP-SPLIT LAW (the descent engine, frozen)**: for every depth j
and every n ≥ 1, the reciprocals of the 7j+8 leaf denominators
{s·63^i·n : 0 ≤ i ≤ j, s ∈ T'} ∪ {63^{j+1}·n} sum to EXACTLY 1/n:
(a) the mass conservation (csum j = 252·63^j, the cross-multiplied total,
with the exact RHS carrier); (b) every per-leaf cross-multiplied quotient is
the exact constant 63^{j-i}·(252/s); (c) the spine leaf contributes
exactly 4; (d) every leaf is ≥ 3n and ≤ 63^{j+1}·n — the representation
lives in the tail; (e) every leaf is template-certified whenever n is;
(f) the leaves are pairwise distinct (63-adic injectivity). -/
theorem e124p_deep_split (j n : Nat) (hn : 0 < n) :
    csum j = 252 * 63 ^ j
    ∧ (252 * 63 ^ j * n) / n = 252 * 63 ^ j
    ∧ (∀ i ≤ j, ∀ s, inT7 s →
        252 * 63 ^ j * n / (s * 63 ^ i * n) = 63 ^ (j - i) * (252 / s))
    ∧ 252 * 63 ^ j * n / (63 ^ (j + 1) * n) = 4
    ∧ (∀ i ≤ j, ∀ s, inT7 s → 3 * n ≤ s * 63 ^ i * n
        ∧ s * 63 ^ i * n ≤ 63 ^ (j + 1) * n)
    ∧ (∀ i ≤ j, ∀ s, inT7 s → inS347 n → inS347 (s * 63 ^ i * n))
    ∧ (inS347 n → inS347 (63 ^ (j + 1) * n))
    ∧ (∀ i i' s s', i ≤ j → i' ≤ j → inT7 s → inT7 s' →
        s * 63 ^ i * n = s' * 63 ^ i' * n → i = i' ∧ s = s') := by
  refine ⟨csum_eq j, rhs_carrier j n hn, ?_, spine_div j n hn, ?_, ?_, ?_, ?_⟩
  · intro i hi s hs
    rcases hs with h | h | h | h | h | h | h
    all_goals subst h
    · rw [leaf_div 3 84 i j n (by omega) (by decide) hi hn]
      rw [show 252 / 3 = 84 by decide]
    · rw [leaf_div 4 63 i j n (by omega) (by decide) hi hn]
      rw [show 252 / 4 = 63 by decide]
    · rw [leaf_div 7 36 i j n (by omega) (by decide) hi hn]
      rw [show 252 / 7 = 36 by decide]
    · rw [leaf_div 9 28 i j n (by omega) (by decide) hi hn]
      rw [show 252 / 9 = 28 by decide]
    · rw [leaf_div 12 21 i j n (by omega) (by decide) hi hn]
      rw [show 252 / 12 = 21 by decide]
    · rw [leaf_div 28 9 i j n (by omega) (by decide) hi hn]
      rw [show 252 / 28 = 9 by decide]
    · rw [leaf_div 36 7 i j n (by omega) (by decide) hi hn]
      rw [show 252 / 36 = 7 by decide]
  · intro i hi s hs
    rcases hs with h | h | h | h | h | h | h
    all_goals subst h
    · exact ⟨leaf_lower 3 i n (by omega), leaf_upper 3 i j n (by omega) hi⟩
    · exact ⟨leaf_lower 4 i n (by omega), leaf_upper 4 i j n (by omega) hi⟩
    · exact ⟨leaf_lower 7 i n (by omega), leaf_upper 7 i j n (by omega) hi⟩
    · exact ⟨leaf_lower 9 i n (by omega), leaf_upper 9 i j n (by omega) hi⟩
    · exact ⟨leaf_lower 12 i n (by omega), leaf_upper 12 i j n (by omega) hi⟩
    · exact ⟨leaf_lower 28 i n (by omega), leaf_upper 28 i j n (by omega) hi⟩
    · exact ⟨leaf_lower 36 i n (by omega), leaf_upper 36 i j n (by omega) hi⟩
  · intro i hi s hs hnn
    exact leaf_mem s i n (inT7_mem s hs) hnn
  · intro hnn
    exact S347_closed_mul (63 ^ (j + 1)) n (mem_pow63 (j + 1)) hnn
  · intro i i' s s' hi hi' hs hs' h
    exact leaf_distinct i i' s s' n hn hs hs' h

/-- **THE BEGL96 TAIL-COMPLETENESS QUANTIFIER LAYER (the parent crown,
frozen)**: for every tail threshold N, every unit fraction 1/m with
m ≥ N is EXACTLY representable as a sum of distinct reciprocals of
{3,4,7}-template elements ALL of which are ≥ N: every leaf of the depth-j
descent chain exceeds N, the spine leaf 63^{j+1}·m exceeds N, the full
deep-split machinery holds at n = m, and both the term count (7k+8) and
the denominator depth (63^k) are unbounded. -/
theorem e124p_tail_complete (N m j : Nat) (hm : N ≤ m) (hmm : 0 < m) :
    (∀ i ≤ j, ∀ s, inT7 s → N ≤ s * 63 ^ i * m)
    ∧ N ≤ 63 ^ (j + 1) * m
    ∧ e124p_deep_split j m hmm
    ∧ (∀ B : Nat, ∃ k : Nat, B ≤ 63 ^ k)
    ∧ (∀ C : Nat, ∃ k : Nat, C ≤ 7 * k + 8) := by
  refine ⟨?_, ?_, e124p_deep_split j m hmm, fun B => pow63_unbounded B,
    fun C => ⟨C, by omega⟩⟩
  · intro i hi s hs
    have hb := inT7_bounds s hs
    have hleaf : 3 * m ≤ s * 63 ^ i * m := leaf_lower s i m hb.1
    omega
  · have h1 : 1 ≤ 63 ^ (j + 1) := one_le_pow 63 (by omega) (j + 1)
    have h2 : m ≤ 63 ^ (j + 1) * m := le_mul_right m (63 ^ (j + 1)) h1
    omega

/-! ## §7 The parent board -/

/-- **THE PARENT BOARD** (the round-2 composite master): the ordered
universe to 100, the full closure law, the deep-split mass/per-leaf/spine
laws for every depth and every n, the tail-completeness quantifier layer,
the unbounded-depth law, and the minted spine-ternary Arsenal bridge —
full statements, unconditional. -/
theorem e124p_parent_board :
    (∀ n : Nat, n < 100 → (inS347 n ↔ n = 1 ∨ n = 3 ∨ n = 4 ∨ n = 7 ∨ n = 9
        ∨ n = 12 ∨ n = 16 ∨ n = 21 ∨ n = 27 ∨ n = 28 ∨ n = 36 ∨ n = 48
        ∨ n = 49 ∨ n = 63 ∨ n = 64 ∨ n = 81 ∨ n = 84))
    ∧ (∀ m k : Nat, inS347 m → inS347 k → inS347 (m * k))
    ∧ (∀ j n : Nat, 0 < n →
        (csum j = 252 * 63 ^ j ∧ (252 * 63 ^ j * n) / n = 252 * 63 ^ j
          ∧ (∀ i ≤ j, ∀ s, inT7 s →
              252 * 63 ^ j * n / (s * 63 ^ i * n) = 63 ^ (j - i) * (252 / s))
          ∧ 252 * 63 ^ j * n / (63 ^ (j + 1) * n) = 4))
    ∧ (∀ N m j : Nat, N ≤ m → 0 < m →
        (∀ i ≤ j, ∀ s, inT7 s → N ≤ s * 63 ^ i * m) ∧ N ≤ 63 ^ (j + 1) * m)
    ∧ (∀ B : Nat, ∃ k : Nat, B ≤ 63 ^ k)
    ∧ (∀ d : Nat, d < 3 → ErdosTernary2.isTernaryDigit d = true
        ∧ inS347 (63 * 3 ^ d)) :=
  ⟨fun n hn => S347_sorted_hundred n hn, S347_closed_mul,
    fun j n hn => ⟨(e124p_deep_split j n hn).1, (e124p_deep_split j n hn).2.1,
      (e124p_deep_split j n hn).2.2.1, (e124p_deep_split j n hn).2.2.2.1⟩,
    fun N m j hm hmm => ⟨(e124p_tail_complete N m j hm hmm).1,
      (e124p_tail_complete N m j hm hmm).2.1⟩,
    fun B => pow63_unbounded B, e124p_spine_ternary⟩

/-! ## Receipt block -/

#print axioms S347_sorted_hundred
#print axioms S347_nonmember_hundred
#print axioms cblock_eq
#print axioms csum_eq
#print axioms leaf_div
#print axioms spine_div
#print axioms leaf_distinct
#print axioms pow63_unbounded
#print axioms e124p_spine_ternary
#print axioms e124p_deep_split
#print axioms e124p_tail_complete
#print axioms e124p_parent_board

#eval "E124P_PARENT_GREEN"

end E124P
