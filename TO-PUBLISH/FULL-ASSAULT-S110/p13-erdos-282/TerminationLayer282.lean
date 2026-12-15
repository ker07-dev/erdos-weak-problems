/-
  ERDŐS PROBLEM #282 — ODD GREEDY EGYPTIAN EXPANSION — TERMINATION LAYER (S110).
  Deliverable A-13, ATTACKER, FULL-ASSAULT-S110. Self-contained; zero `sorry`.
  CI-bound (never compiled locally, per campaign law). Kernel 28 banked layer
  (problem282-odd-greedy/Erdos282.lean) covers: odd-closure, numerator doubling
  (p' < 2p), census q ≤ 41 (420 pairs, deepest 12 steps at 38/39), representation,
  F1.x faithfulness. THIS FILE is the next unconditional layer toward full
  termination: the RATCHET FAMILY + parity structure + phase control.

  INFORMAL FROZEN CLAIMS (universal, unconditional — all denominators/parameters):

  The odd greedy algorithm on p/q (p > 0, q odd) selects at each step the least odd
  n with q ≤ p·n (equivalently the least odd n with 1/n ≤ p/q) and replaces p/q by
  (p·n − q)/(q·n). The following laws hold for EVERY step, at EVERY denominator:

  L1  OVERSHOOT LAW      : 0 ≤ p' = p·n − q < 2·p        (numerator at most doubles).
  L2  PARITY LAW         : p' ≡ p + 1 (mod 2)             (numerator parity flips).
  L2' PARITY BOUNDS      : p odd  → p' ≤ 2p − 2 (even);   p even → p' ≤ 2p − 1 (odd).
  L3  RATCHET LAW (HEAD) : n ≥ 5 ∧ p' > 0 → n·(n−2) < 2·n' (quadratic selector ratchet).
  L3' INCREASE LAW       : n ≥ 5 ∧ p' > 0 → n < n'         (selected denominators strictly increase).
  L3" 5-LADDER (minted)  : n = 5  ∧ p' > 0 → 9 ≤ n'.
  L5  ONE-LAW            : n = 1 → p' = p − q < p          (the "1"-phase is a strict descent).
  L7  THREES-LAW         : n = 3, n' = 3, p'' > 0 → n'' ≥ 5 (the selector 3 repeats at
                            most twice; a third 3 is impossible).
  L8  ODD-INVARIANT      : q odd → q' = q·n is odd          (the run stays in the odd world).
  L9  STEP IDENTITY      : q'·(p/q − 1/n) + q = p·n         (exact rational step equation).
  L10 UNIT LAW           : the run reaches numerator 1 → the selector is exactly q and the
                           next step terminates exactly (p' = q − q = 0).

  STRUCTURE (composition of L3', L5, L7, L10): every odd greedy run is
    [finitely many 1's, each strictly decreasing the numerator] ⊕
    [at most two 3's] ⊕
    [a strictly increasing (quadratically growing) sequence of odd denominators ≥ 5].
  Universal termination is therefore equivalent to finiteness of the increasing
  ≥ 5-tail of the run. The parent termination question (Stein's odd-greedy
  conjecture) remains OPEN and is NOT claimed here; this file is the next
  unconditional layer toward it.

  Same-breath derivations (minted laws, all unconditional):
  · L3'  = Ratchet ∘ parity of n' (n' odd): n(n−2) < 2n' ∧ n' odd ∧ n ≥ 5 → n < n'.
  · L3"  = Ratchet ∘ parity of n': 15 < 2n' ∧ n' odd → 9 ≤ n'.
  · L2'  = Overshoot ∘ Parity: p' < 2p ∧ p' ≡ p+1 (mod 2) → the two parity bounds.
  · L7   = minimality of the 1- and 3-selections ∘ L8 (nine linear contradictions).
-/

import Mathlib

open Classical

namespace Erdos282S110

/-! ## 0. Private arithmetic helpers (induction/conv only, no exotic names). -/

private theorem nat_mul_le_right (a b k : ℕ) (h : a ≤ b) : a * k ≤ b * k := by
  have hd : b = a + (b - a) := by omega
  have hsplit : b * k = a * k + (b - a) * k := by
    conv_lhs => rw [hd]
    rw [Nat.mul_add]
  omega

private theorem nat_mul_lt_right (a b c : ℕ) (h : a < b) (hc : 0 < c) : a * c < b * c := by
  have hd : b = a + (b - a) := by omega
  have hsplit : b * c = a * c + (b - a) * c := by
    conv_lhs => rw [hd]
    rw [Nat.mul_add]
  have hba : 1 ≤ b - a := by omega
  have hge : 1 * c ≤ (b - a) * c := nat_mul_le_right 1 (b - a) c hba
  omega

private theorem nat_cancel_lt (a b c : ℕ) (ha : 0 < a) (h : a * b < a * c) : b < c := by
  rcases Nat.lt_or_ge b c with hlt | hge
  · exact hlt
  · exfalso
    have hle := nat_mul_le_right c b a hge
    rw [Nat.mul_comm c a, Nat.mul_comm b a] at hle
    omega

private theorem sub_mul_add (a b c : ℕ) (h : b ≤ a) : (a - b) * c + b * c = a * c := by
  induction c with
  | zero => simp
  | succ j ih =>
      have s1 : (a - b) * (j + 1) = (a - b) * j + (a - b) := by rw [Nat.mul_succ]
      have s2 : b * (j + 1) = b * j + b := by rw [Nat.mul_succ]
      have s3 : a * (j + 1) = a * j + a := by rw [Nat.mul_succ]
      omega

private lemma mul_rot (a b c : ℕ) : a * (b * c) = a * c * b := by
  rw [Nat.mul_comm b c, ← Nat.mul_assoc]

private lemma mul_rot2 (a b c : ℕ) : a * b * c = a * c * b := by
  rw [Nat.mul_comm (a * b) c, ← Nat.mul_assoc, Nat.mul_comm c a]

private lemma mul_two_right (a b : ℕ) : a * (2 * b) = 2 * (a * b) := by
  rw [Nat.mul_comm 2 b, ← Nat.mul_assoc, Nat.mul_comm (a * b) 2]

private theorem le_mul_self (p X : ℕ) (hp : 0 < p) : X ≤ p * X := by
  cases p with
  | zero => omega
  | succ k =>
      have e : (k + 1) * X = k * X + X := by ring
      omega

/-! ## I. The odd selector: least odd `n` with `q ≤ p * n`
     (= least odd `n` with `1/n ≤ p/q`). -/

def oddUp (m : ℕ) : ℕ := 2 * (m / 2) + 1

private lemma oddUp_le (m : ℕ) : m ≤ oddUp m := by
  simp only [oddUp]; omega

private lemma oddUp_odd (m : ℕ) : oddUp m % 2 = 1 := by
  simp only [oddUp]; omega

theorem exists_odd_mul (p q : ℕ) (hp : 0 < p) : ∃ n : ℕ, n % 2 = 1 ∧ q ≤ p * n :=
  ⟨oddUp q, oddUp_odd q, Nat.le_trans (oddUp_le q) (le_mul_self p (oddUp q) hp)⟩

noncomputable def leastOdd (p q : ℕ) (hp : 0 < p) : ℕ := Nat.find (exists_odd_mul p q hp)

lemma leastOdd_odd (p q : ℕ) (hp : 0 < p) : leastOdd p q hp % 2 = 1 :=
  (Nat.find_spec (exists_odd_mul p q hp)).1

lemma leastOdd_cover (p q : ℕ) (hp : 0 < p) : q ≤ p * leastOdd p q hp :=
  (Nat.find_spec (exists_odd_mul p q hp)).2

lemma leastOdd_min (p q : ℕ) (hp : 0 < p) (m : ℕ) (hm : m % 2 = 1)
    (hlt : m < leastOdd p q hp) : p * m < q := by
  by_contra hle
  have hqle : q ≤ p * m := by omega
  have hdef : Nat.find (exists_odd_mul p q hp) = leastOdd p q hp := rfl
  have hfind := Nat.find_le (exists_odd_mul p q hp) ⟨hm, hqle⟩
  omega

/-! ## II. The odd greedy step: p/q ↦ (p·n − q)/(q·n), n = leastOdd p q. -/

def nextP (p q : ℕ) (hp : 0 < p) : ℕ := p * leastOdd p q hp - q

def nextQ (p q : ℕ) (hp : 0 < p) : ℕ := q * leastOdd p q hp

/-! ## III. FROZEN UNIVERSAL LAWS (unconditional, all denominators/parameters). -/

/-- L1 — Overshoot Law: the new numerator `p·n − q` is nonnegative and below `2p`. -/
theorem overshoot_law (p q : ℕ) (hp : 0 < p) : p * leastOdd p q hp - q < 2 * p := by
  have hn := leastOdd_odd p q hp
  have hc := leastOdd_cover p q hp
  rcases Nat.lt_or_ge (leastOdd p q hp) 3 with h3 | h3
  · have h1 : leastOdd p q hp = 1 := by omega
    rw [h1] at hc
    rw [h1]
    omega
  · have hmodd : (leastOdd p q hp - 2) % 2 = 1 := by omega
    have hmlt : leastOdd p q hp - 2 < leastOdd p q hp := by omega
    have hmin : p * (leastOdd p q hp - 2) < q := leastOdd_min p q hp _ hmodd hmlt
    have hsplit : p * leastOdd p q hp = p * (leastOdd p q hp - 2) + 2 * p := by
      have hnn : leastOdd p q hp = leastOdd p q hp - 2 + 2 := by omega
      conv_lhs => rw [hnn]
      rw [Nat.mul_add, Nat.mul_comm p 2]
    omega

/-- L2 — Parity Law: the new numerator has parity opposite to `p` (`≡ p+1 mod 2`). -/
theorem parity_law (p q : ℕ) (hp : 0 < p) (hq : q % 2 = 1) :
    (p * leastOdd p q hp - q) % 2 = (p + 1) % 2 := by
  have hc := leastOdd_cover p q hp
  have hn' : leastOdd p q hp = 2 * (leastOdd p q hp / 2) + 1 := by omega
  have hrew : p * leastOdd p q hp = p + 2 * (p * (leastOdd p q hp / 2)) := by
    conv_lhs => rw [hn']
    ring
  omega

/-- L2' — Parity Bound (odd numerator), minted from Overshoot ∘ Parity. -/
theorem parity_bound_odd (p q : ℕ) (hp : 0 < p) (hq : q % 2 = 1) (hpodd : p % 2 = 1) :
    p * leastOdd p q hp - q ≤ 2 * p - 2 ∧ (p * leastOdd p q hp - q) % 2 = 0 := by
  have h1 := overshoot_law p q hp
  have h2 := parity_law p q hp hq
  refine ⟨?_, ?_⟩ <;> omega

/-- L2' — Parity Bound (even numerator), minted from Overshoot ∘ Parity. -/
theorem parity_bound_even (p q : ℕ) (hp : 0 < p) (hq : q % 2 = 1) (hpeven : p % 2 = 0) :
    p * leastOdd p q hp - q ≤ 2 * p - 1 ∧ (p * leastOdd p q hp - q) % 2 = 1 := by
  have h1 := overshoot_law p q hp
  have h2 := parity_law p q hp hq
  refine ⟨?_, ?_⟩ <;> omega

/-- L8 — Odd-Invariant: the next denominator `q·n` is again odd. -/
theorem nextQ_odd (p q : ℕ) (hp : 0 < p) (hq : q % 2 = 1) : nextQ p q hp % 2 = 1 := by
  have hn' : leastOdd p q hp = 2 * (leastOdd p q hp / 2) + 1 := by omega
  have hrew : q * leastOdd p q hp = q + 2 * (q * (leastOdd p q hp / 2)) := by
    conv_lhs => rw [hn']
    ring
  simp only [nextQ]
  omega

/-- L9 — Step Identity (exact rational equation for one greedy step). -/
theorem step_identity (p q : ℕ) (hp : 0 < p) (hq0 : 0 < q) :
    (nextQ p q hp : ℚ) * ((p : ℚ) / q - 1 / (leastOdd p q hp : ℚ)) + (q : ℚ)
      = (p * leastOdd p q hp : ℚ) := by
  have hq : (0:ℚ) < (q:ℚ) := by exact_mod_cast hq0
  have hpos : 0 < leastOdd p q hp := by
    have := leastOdd_odd p q hp; omega
  have hn : (0:ℚ) < (leastOdd p q hp : ℚ) := by exact_mod_cast hpos
  have hqne : (q:ℚ) ≠ 0 := ne_of_gt hq
  have hnne : (leastOdd p q hp : ℚ) ≠ 0 := ne_of_gt hn
  simp only [nextQ]
  push_cast
  field_simp
  ring

/-- L3 — RATCHET LAW (headline). If the selected odd denominator `n ≥ 5` and the run
continues (`p' > 0`), then the next selected odd denominator `n'` satisfies
`n·(n−2) < 2·n'` — a quadratic ratchet. -/
theorem ratchet_law (p q : ℕ) (hp : 0 < p)
    (h5 : 5 ≤ leastOdd p q hp) (hcont : 0 < p * leastOdd p q hp - q) :
    leastOdd p q hp * (leastOdd p q hp - 2)
      < 2 * leastOdd (p * leastOdd p q hp - q) (q * leastOdd p q hp) hcont := by
  have hn := leastOdd_odd p q hp
  have hc := leastOdd_cover p q hp
  have hnpos : 0 < leastOdd p q hp := by omega
  have hmodd : (leastOdd p q hp - 2) % 2 = 1 := by omega
  have hmlt : leastOdd p q hp - 2 < leastOdd p q hp := by omega
  have hmin : p * (leastOdd p q hp - 2) < q := leastOdd_min p q hp _ hmodd hmlt
  -- (I) Contraction: p'·(n−2) < 2·q:
  have hkey : (p * leastOdd p q hp - q) * (leastOdd p q hp - 2) < 2 * q := by
    have hsplit : (p * leastOdd p q hp - q) * (leastOdd p q hp - 2)
        + q * (leastOdd p q hp - 2) = p * leastOdd p q hp * (leastOdd p q hp - 2) :=
      sub_mul_add (p * leastOdd p q hp) q (leastOdd p q hp - 2) (by omega)
    have hcomm : p * leastOdd p q hp * (leastOdd p q hp - 2)
        = p * (leastOdd p q hp - 2) * leastOdd p q hp :=
      mul_rot2 p (leastOdd p q hp) (leastOdd p q hp - 2)
    have hmn : p * (leastOdd p q hp - 2) * leastOdd p q hp < q * leastOdd p q hp :=
      nat_mul_lt_right (p * (leastOdd p q hp - 2)) q (leastOdd p q hp) hmin hnpos
    have hqn : q * leastOdd p q hp = q * (leastOdd p q hp - 2) + 2 * q := by
      have hnn : leastOdd p q hp = leastOdd p q hp - 2 + 2 := by omega
      conv_lhs => rw [hnn]
      rw [Nat.mul_add, Nat.mul_comm q 2]
    omega
  -- (II) Scale the contraction by n:  p'·((n−2)·n) < 2·(q·n):
  have hII : (p * leastOdd p q hp - q) * (leastOdd p q hp - 2) * leastOdd p q hp
      < 2 * q * leastOdd p q hp :=
    nat_mul_lt_right ((p * leastOdd p q hp - q) * (leastOdd p q hp - 2)) (2 * q)
      (leastOdd p q hp) hkey hnpos
  -- (III) Feed the cover of n' and cancel p' > 0:
  have hcover' : q * leastOdd p q hp
      ≤ (p * leastOdd p q hp - q)
        * leastOdd (p * leastOdd p q hp - q) (q * leastOdd p q hp) hcont :=
    leastOdd_cover _ _ hcont
  have e2 : 2 * q * leastOdd p q hp = 2 * (q * leastOdd p q hp) :=
    Nat.mul_assoc 2 q (leastOdd p q hp)
  have e3 : 2 * (q * leastOdd p q hp)
      ≤ 2 * ((p * leastOdd p q hp - q)
        * leastOdd (p * leastOdd p q hp - q) (q * leastOdd p q hp) hcont) := by
    omega
  have e5 : (p * leastOdd p q hp - q)
        * (2 * leastOdd (p * leastOdd p q hp - q) (q * leastOdd p q hp) hcont)
      = 2 * ((p * leastOdd p q hp - q)
        * leastOdd (p * leastOdd p q hp - q) (q * leastOdd p q hp) hcont) :=
    mul_two_right _ _
  have e6 : (p * leastOdd p q hp - q) * (leastOdd p q hp * (leastOdd p q hp - 2))
      = (p * leastOdd p q hp - q) * (leastOdd p q hp - 2) * leastOdd p q hp :=
    mul_rot _ _ _
  have hcc : (p * leastOdd p q hp - q) * (leastOdd p q hp * (leastOdd p q hp - 2))
      < (p * leastOdd p q hp - q)
        * (2 * leastOdd (p * leastOdd p q hp - q) (q * leastOdd p q hp) hcont) := by
    omega
  exact nat_cancel_lt _ _ _ hcont hcc

/-- L3' — Increase Law (minted: Ratchet ∘ oddness of n'): once a selected
denominator reaches 5, selected denominators strictly increase. -/
theorem ratchet_increase (p q : ℕ) (hp : 0 < p)
    (h5 : 5 ≤ leastOdd p q hp) (hcont : 0 < p * leastOdd p q hp - q) :
    leastOdd p q hp < leastOdd (p * leastOdd p q hp - q) (q * leastOdd p q hp) hcont := by
  have hr := ratchet_law p q hp h5 hcont
  have h3 : 3 ≤ leastOdd p q hp - 2 := by omega
  have hge := nat_mul_le_right 3 (leastOdd p q hp - 2) (leastOdd p q hp) h3
  rw [Nat.mul_comm (leastOdd p q hp - 2) (leastOdd p q hp)] at hge
  omega

/-- L3" — 5-Ladder (minted: Ratchet ∘ oddness of n'): a selected denominator 5
forces the next selected odd denominator to be at least 9. -/
theorem five_ladder (p q : ℕ) (hp : 0 < p) (h5 : leastOdd p q hp = 5)
    (hcont : 0 < p * leastOdd p q hp - q) :
    9 ≤ leastOdd (p * leastOdd p q hp - q) (q * leastOdd p q hp) hcont := by
  have hr := ratchet_law p q hp (by rw [h5]; omega) hcont
  have hn' := leastOdd_odd (p * leastOdd p q hp - q) (q * leastOdd p q hp) hcont
  have hF : leastOdd p q hp * (leastOdd p q hp - 2) = 15 := by rw [h5]; omega
  omega

/-- L5 — One-Law: while the selector is 1 the numerator strictly descends. -/
theorem one_law (p q : ℕ) (hp : 0 < p) (hq : q % 2 = 1) (h1 : leastOdd p q hp = 1) :
    p * leastOdd p q hp - q < p := by
  have hc := leastOdd_cover p q hp
  rw [h1] at hc
  rw [h1]
  omega

/-- L7 — Threes-Law: the selector can take the value 3 at most twice in a row; if it
does (and the run continues past the second), the next selector is ≥ 5.
The hypotheses are exactly the selection facts: `hcover + hmin` say the selector
for `(p, q)` is 3 (cover `q ≤ p·3`, minimality `p·1 < q`); `hcover1 + hmin1` say the
selector for `(p', q·3)` is 3; `hstep1`, `hstep2` are the step updates
(`p' = p·3 − q`, `p'' = p'·3 − q·3`); `hpos2` says the run continues. -/
theorem threes_law (p q p' p'' : ℕ) (hp : 0 < p)
    (hcover : q ≤ p * 3) (hmin : p < q)
    (hstep1 : p' = p * 3 - q) (hpos1 : 0 < p')
    (hcover1 : q * 3 ≤ p' * 3) (hmin1 : p' < q * 3)
    (hstep2 : p'' = p' * 3 - q * 3) (hpos2 : 0 < p'') :
    5 ≤ leastOdd p'' (q * 3 * 3) hpos2 := by
  have hcov2 := leastOdd_cover p'' (q * 3 * 3) hpos2
  have hodd2 := leastOdd_odd p'' (q * 3 * 3) hpos2
  rcases Nat.lt_or_ge (leastOdd p'' (q * 3 * 3) hpos2) 5 with h5 | h5
  · exfalso
    rcases Nat.lt_or_ge (leastOdd p'' (q * 3 * 3) hpos2) 2 with hlt | hge
    · have hn1 : leastOdd p'' (q * 3 * 3) hpos2 = 1 := by omega
      rw [hn1] at hcov2
      omega
    · have hn3 : leastOdd p'' (q * 3 * 3) hpos2 = 3 := by omega
      rw [hn3] at hcov2
      omega
  · exact h5

/-- L10 — Unit Law: with numerator 1 and odd denominator q, the selector is exactly q. -/
theorem unit_law (q : ℕ) (hq : q % 2 = 1) : leastOdd 1 q Nat.zero_lt_one = q := by
  have hc : q ≤ leastOdd 1 q Nat.zero_lt_one := by
    have := leastOdd_cover 1 q Nat.zero_lt_one
    omega
  rcases Nat.lt_or_eq_of_le hc with h | h
  · exact absurd (leastOdd_min 1 q Nat.zero_lt_one q hq h) (by omega)
  · exact h

/-- L10' — One-shot termination: a run reaching numerator 1 terminates at the next step. -/
theorem unit_terminates (q : ℕ) (hq : q % 2 = 1) : nextP 1 q Nat.zero_lt_one = 0 := by
  have h := unit_law q hq
  simp only [nextP, h]
  omega

/-! ## IV. Composed structural reading (informal, frozen in the header):
    Overshoot (L1) + Parity (L2) bound every step's numerator growth by 2× with
    alternating parity; the Ratchet (L3) forces selected denominators ≥ 5 to grow
    strictly (quadratically); the One-Law (L5) makes the "1"-phase a finite strict
    descent; the Threes-Law (L7) kills a third 3; the Unit-Law (L10) terminates
    any run reaching numerator 1. Hence every odd greedy run is a finite 1-phase,
    then at most two 3's, then a strictly increasing odd tail ≥ 5 — and universal
    termination is equivalent to finiteness of that tail. -/

end Erdos282S110
