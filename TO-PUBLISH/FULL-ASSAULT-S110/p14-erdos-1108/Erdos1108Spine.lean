/-
# ERDŐS #1108 — THE SQUARE-ROOT SPINE + THE CASCADE SQUARE CLASSIFICATION
(Kernel 31, S110 volley, A-14 ATTACKER layer)

Composition layer over `SubsetKernelLaw` (the banked Arsenal kernel of the
1108 cascade).  Banked inputs, used here verbatim:

* THE FULL PAIR-CASCADE LAW (full_cascade_v2):
    v₂ (Σ_{a∈S} a!) = Λ(j₀) + v₂ (C(S))   for every nonempty S,
    where j₀ = botPair S, Λ(j) = v₂((2j)!), C(S) = (Σ a!) / 2^{Λ(j₀)}.
* THE LEGENDRE PARITY SPINE (legendre_lam_add):  Λ(j) + s₂(j) = 2j.
* THE SQUARE PARITY INVARIANT (square_parity_s2 / square_cascade_even).

This file mints, by PURE COMPOSITION (no new list induction, zero sorry,
core-only — no imports beyond the kernel itself):

1. THE SQUARE-ROOT SPINE LAW (root_spine).  For every square of A:
       s₂(j₀) + 2·v₂(r) = 2·j₀ + v₂(C(S))   EXACTLY.
   The root's 2-adic level is pinned by the bottom pair and the cascade
   integer:  v₂(r) = (2·j₀ + v₂(C(S)) − s₂(j₀)) / 2   (root_level).
2. THE k-ROOT SPINE LAW (root_spine_k).  For every kth power of A (k ≥ 1):
       k·v₂(n) + s₂(j₀) = 2·j₀ + v₂(C(S))   EXACTLY.
3. THE CHANNEL COROLLARIES (square_channel, k_channel): the witness
   encoding  ∃ m, 2·j₀ + v₂(C(S)) − s₂(j₀) = k·m  of every kth power.
4. THE CASCADE SQUARE CLASSIFICATION (cascade_square_iff), BOTH DIRECTIONS:
       Σ_{a∈S} a! is a square  ⟺
         C(S) = 2^e · u²  for some e, u, with Λ(j₀) + e even.
   The kth-power finiteness question for squares in A is EXACTLY the
   question of square cascade-integer parts C(S) behind the Λ-parity
   gate — an iff reduction, not a one-sided obstruction.
5. THE ROOT-LEVEL DIVISION FORM (root_level).

Conventions identical to the kernel: lists may contain 0 and repeats;
`S ≠ []`; every law is for ARBITRARY nonempty lists.
-/

import SubsetKernelLaw

set_option maxHeartbeats 2000000

namespace Erdos1108Spine

/-! ## §0 Toolchain (cancellation, rearrangement, power valuation) -/

/-- Cancellation of a factor 2 (linear). -/
theorem mul_cancel_two (U V : Nat) (h : 2 * U = 2 * V) : U = V := by omega

/-- Powers of two cancel multiplicatively (structural on the exponent). -/
theorem pow_two_cancel : ∀ (a x y : Nat), 2 ^ a * x = 2 ^ a * y → x = y
  | 0, x, y, h => by
    rw [Nat.pow_zero, Nat.one_mul, Nat.one_mul] at h
    exact h
  | a + 1, x, y, h => by
    rw [Nat.pow_succ, Nat.mul_comm (2 ^ a) 2, Nat.mul_assoc, Nat.mul_assoc] at h
    exact pow_two_cancel a x y (mul_cancel_two (2 ^ a * x) (2 ^ a * y) h)

/-- The square rearrangement `(A·w)² = A²·w²`. -/
theorem mul_sq_rearr (A w : Nat) : (A * w) * (A * w) = (A * A) * (w * w) := by
  calc (A * w) * (A * w) = A * (w * (A * w)) := Nat.mul_assoc _ _ _
    _ = A * ((A * w) * w) := by rw [Nat.mul_comm w (A * w)]
    _ = A * (A * (w * w)) := by rw [Nat.mul_assoc]
    _ = (A * A) * (w * w) := by rw [← Nat.mul_assoc]

theorem one_le_pow (k n : Nat) (hn : 1 ≤ n) : 1 ≤ n ^ k := by
  induction k with
  | zero => rw [Nat.pow_zero]; exact Nat.le_refl 1
  | succ k ih => exact skl_one_le_mul (n ^ k) n ih hn

theorem zero_pow_pos (k : Nat) (hk : 1 ≤ k) : 0 ^ k = 0 := by
  cases k with
  | zero => exact absurd hk (by omega)
  | succ m => rw [Nat.pow_succ, Nat.mul_zero]

theorem v2_sq (r : Nat) : v2 (r * r) = 2 * v2 r := by
  cases r with
  | zero => simp [v2, Nat.mul_zero, Nat.zero_mul]
  | succ m =>
    show v2 ((m + 1) * (m + 1)) = 2 * v2 (m + 1)
    have h1 : 1 ≤ m + 1 := Nat.le_succ m
    have h2 : v2 ((m + 1) * (m + 1)) = v2 (m + 1) + v2 (m + 1) :=
      v2_mul ((m + 1) + (m + 1)) (m + 1) (m + 1) (Nat.le_refl _) h1 h1
    omega

theorem v2_pow (k n : Nat) (hn : 1 ≤ n) : v2 (n ^ k) = k * v2 n := by
  induction k with
  | zero => rw [Nat.pow_zero, Nat.zero_mul, v2_one]
  | succ k ih =>
    have hp : 1 ≤ n ^ k := one_le_pow k n hn
    have h2 : v2 (n ^ k * n) = v2 (n ^ k) + v2 n :=
      v2_mul (n ^ k + n) (n ^ k) n (Nat.le_refl _) hp hn
    rw [Nat.pow_succ, h2, ih]
    omega

/-! ## §1 The odd part and the 2-adic splitting of every natural number -/

/-- The odd (2-free) part; `oddPart 0 = 0`. -/
def oddPart : Nat → Nat
  | 0 => 0
  | n + 1 => if (n + 1) % 2 = 0 then oddPart ((n + 1) / 2) else n + 1
termination_by n => n
decreasing_by all_goals omega

theorem oddPart_succ (n : Nat) :
    oddPart (n + 1) = if (n + 1) % 2 = 0 then oddPart ((n + 1) / 2) else n + 1 := by
  simp [oddPart]

/-- **THE 2-ADIC SPLITTING LAW** (fuel-induction, house style):
every n factors as n = 2^{v₂ n} · oddPart n. -/
theorem eq_pow_two_mul_oddPart_fuel : ∀ (f n : Nat), n ≤ f → n = 2 ^ (v2 n) * oddPart n
  | 0, 0, _ => by simp [v2, oddPart]
  | 0, n + 1, hn => exact absurd hn (by omega)
  | f + 1, 0, _ => by simp [v2, oddPart]
  | f + 1, n + 1, hn => by
    by_cases h : (n + 1) % 2 = 0
    · -- EVEN: recurse on the half
      have hd2 : (n + 1) / 2 ≤ f := by omega
      have ih := eq_pow_two_mul_oddPart_fuel f ((n + 1) / 2) hd2
      have hv := v2_succ n
      rw [if_pos h] at hv
      have ho : oddPart (n + 1) = oddPart ((n + 1) / 2) := by
        have he := oddPart_succ n
        rw [if_pos h] at he
        exact he
      have hexp : 2 ^ (1 + v2 ((n + 1) / 2)) = 2 * 2 ^ (v2 ((n + 1) / 2)) := by
        rw [Nat.pow_add, Nat.pow_one, Nat.one_mul]
      rw [hv, ho, hexp, Nat.mul_assoc, ← ih]
      omega
    · -- ODD: v₂ = 0, oddPart = self
      have h1 : (n + 1) % 2 = 1 := by omega
      have hv : v2 (n + 1) = 0 := v2_odd (n + 1) h1
      have ho : oddPart (n + 1) = n + 1 := by
        have he := oddPart_succ n
        rw [if_neg h] at he
        exact he
      rw [hv, ho, Nat.pow_zero, Nat.one_mul]

theorem eq_pow_two_mul_oddPart (n : Nat) : n = 2 ^ (v2 n) * oddPart n :=
  eq_pow_two_mul_oddPart_fuel n n (Nat.le_refl n)

/-! ## §2 The cascade integer factorization (kernel composition) -/

/-- The defining factorization of the cascade integer: Σ = 2^{Λ(j₀)} · C(S). -/
theorem sumFacts_eq_pow_lam_cascadeC (S : List Nat) :
    sumFacts S = 2 ^ (Lam (botPair S)) * cascadeC S := by
  have hdvd : 2 ^ (Lam (botPair S)) ∣ sumFacts S :=
    pow_dvd_sumFacts S (Lam (botPair S)) (fun a ha =>
      pow_two_dvd_of_v2_ge (Lam (botPair S)) (fact a) (pair_level_ge S a ha))
  exact eq_mul_div (2 ^ (Lam (botPair S))) (sumFacts S) (one_le_two_pow _) hdvd

theorem cascadeC_pos (S : List Nat) (hS : S ≠ []) : 1 ≤ cascadeC S := by
  have hpos : 1 ≤ sumFacts S := sumFacts_pos S hS
  have hsum := sumFacts_eq_pow_lam_cascadeC S
  cases hc : cascadeC S with
  | zero =>
    rw [hc, Nat.mul_zero] at hsum
    omega
  | succ c => omega

/-! ## §3 THE SQUARE-ROOT SPINE LAW and THE k-ROOT SPINE LAW -/

/-- **THE SQUARE-ROOT SPINE LAW** (composition: cascade + Legendre spine +
square valuation).  For every square Σ_{a∈S} a! = r² of A, with j₀ the
bottom pair index and C(S) the cascade integer:
    s₂(j₀) + 2·v₂(r) = 2·j₀ + v₂(C(S))   EXACTLY. -/
theorem root_spine (S : List Nat) (r : Nat) (hS : S ≠ []) (h : sumFacts S = r * r) :
    s2 (botPair S) + 2 * v2 r = 2 * botPair S + v2 (cascadeC S) := by
  have hfc := full_cascade_v2 S hS
  rw [h, v2_sq] at hfc
  have hl := legendre_lam_add (botPair S)
  omega

/-- **THE k-ROOT SPINE LAW** (k ≥ 1): for every kth power Σ = n^k of A,
    k·v₂(n) + s₂(j₀) = 2·j₀ + v₂(C(S))   EXACTLY. -/
theorem root_spine_k (S : List Nat) (n k : Nat) (hS : S ≠ []) (hk : 1 ≤ k)
    (h : sumFacts S = n ^ k) :
    k * v2 n + s2 (botPair S) = 2 * botPair S + v2 (cascadeC S) := by
  have hpos : 1 ≤ sumFacts S := sumFacts_pos S hS
  have hn : 1 ≤ n := by
    cases n with
    | zero =>
      have hz : 0 ^ k = 0 := zero_pow_pos k hk
      rw [h, hz] at hpos
      omega
    | succ m => omega
  have hfc := full_cascade_v2 S hS
  rw [h, v2_pow k n hn] at hfc
  have hl := legendre_lam_add (botPair S)
  omega

/-- **THE SQUARE CHANNEL**: the invariant 2·j₀ + v₂(C) − s₂(j₀) is even,
witnessed by v₂(r) itself. -/
theorem square_channel (S : List Nat) (r : Nat) (hS : S ≠ []) (h : sumFacts S = r * r) :
    ∃ m, 2 * botPair S + v2 (cascadeC S) - s2 (botPair S) = 2 * m := by
  refine ⟨v2 r, ?_⟩
  have := root_spine S r hS h
  omega

/-- **THE k-POWER CHANNEL**: for every kth power of A the invariant
2·j₀ + v₂(C) − s₂(j₀) is a multiple of k, witnessed by v₂(n). -/
theorem k_channel (S : List Nat) (n k : Nat) (hS : S ≠ []) (hk : 1 ≤ k)
    (h : sumFacts S = n ^ k) :
    ∃ m, 2 * botPair S + v2 (cascadeC S) - s2 (botPair S) = k * m := by
  refine ⟨v2 n, ?_⟩
  have := root_spine_k S n k hS hk h
  omega

/-- **THE ROOT-LEVEL DIVISION FORM**: the 2-adic level of the root of any
square of A, read off the bottom pair and the cascade integer. -/
theorem root_level (S : List Nat) (r : Nat) (hS : S ≠ []) (h : sumFacts S = r * r) :
    v2 r = (2 * botPair S + v2 (cascadeC S) - s2 (botPair S)) / 2 := by
  have := root_spine S r hS h
  omega

/-! ## §4 THE CASCADE SQUARE CLASSIFICATION (the iff layer) -/

/-- **THE CASCADE SQUARE CLASSIFICATION LAW** (both directions).  For every
nonempty S:
    Σ_{a∈S} a! is a square  ⟺  C(S) = 2^e · u²  for some e, u
                              with Λ(j₀) + e even.
The kth-power question for squares in A reduces EXACTLY to the square
structure of the cascade integers C(S) behind the Λ-parity gate —
an iff, not a one-sided obstruction. -/
theorem cascade_square_iff (S : List Nat) (hS : S ≠ []) :
    (∃ r, sumFacts S = r * r) ↔
      (∃ e u, cascadeC S = 2 ^ e * (u * u) ∧ (Lam (botPair S) + e) % 2 = 0) := by
  constructor
  · intro hr
    obtain ⟨r, h⟩ := hr
    have hfc := full_cascade_v2 S hS
    rw [h, v2_sq] at hfc
    have hsumC : sumFacts S = 2 ^ (Lam (botPair S)) * cascadeC S :=
      sumFacts_eq_pow_lam_cascadeC S
    have hrodd : r = 2 ^ (v2 r) * oddPart r := eq_pow_two_mul_oddPart r
    have hsplit : r * r = (2 ^ v2 r * oddPart r) * (2 ^ v2 r * oddPart r) := by
      conv_lhs => rw [hrodd]
    have hrear := mul_sq_rearr (2 ^ v2 r) (oddPart r)
    have hpp : 2 ^ v2 r * 2 ^ v2 r = 2 ^ (v2 r + v2 r) := (Nat.pow_add 2 (v2 r) (v2 r)).symm
    have hrr : r * r = 2 ^ (v2 r + v2 r) * (oddPart r * oddPart r) := by
      rw [hsplit, hrear, hpp]
    have hex : v2 r + v2 r = Lam (botPair S) + v2 (cascadeC S) := by omega
    rw [hex] at hrr
    -- hrr : r * r = 2^{Λ+V} · (oddPart r)²
    have hleft : 2 ^ (Lam (botPair S)) * cascadeC S
               = 2 ^ (Lam (botPair S) + v2 (cascadeC S)) * oddPart (cascadeC S) := by
      conv_lhs => rw [eq_pow_two_mul_oddPart (cascadeC S), ← Nat.mul_assoc, ← Nat.pow_add]
    have heq : 2 ^ (Lam (botPair S) + v2 (cascadeC S)) * oddPart (cascadeC S)
             = 2 ^ (Lam (botPair S) + v2 (cascadeC S)) * (oddPart r * oddPart r) := by
      rw [← hleft, ← hsumC, h, hrr]
    have hodd : oddPart (cascadeC S) = oddPart r * oddPart r := pow_two_cancel _ _ _ heq
    refine ⟨v2 (cascadeC S), oddPart r, ?_, ?_⟩
    · have hcomp1 : cascadeC S = 2 ^ (v2 (cascadeC S)) * (oddPart r * oddPart r) := by
        conv_lhs => rw [eq_pow_two_mul_oddPart (cascadeC S), hodd]
      exact hcomp1
    · have hcomp2 : (Lam (botPair S) + v2 (cascadeC S)) % 2 = 0 := by omega
      exact hcomp2
  · intro hyp
    obtain ⟨e, u, hC, hpar⟩ := hyp
    obtain ⟨m, hm⟩ : ∃ m, Lam (botPair S) + e = 2 * m :=
      ⟨(Lam (botPair S) + e) / 2, by omega⟩
    refine ⟨2 ^ m * u, ?_⟩
    have hmm2 : 2 * m = m + m := by omega
    calc sumFacts S = 2 ^ (Lam (botPair S)) * cascadeC S := sumFacts_eq_pow_lam_cascadeC S
      _ = 2 ^ (Lam (botPair S)) * (2 ^ e * (u * u)) := by rw [hC]
      _ = (2 ^ (Lam (botPair S)) * 2 ^ e) * (u * u) := by rw [Nat.mul_assoc]
      _ = 2 ^ (Lam (botPair S) + e) * (u * u) := by rw [Nat.pow_add]
      _ = 2 ^ (2 * m) * (u * u) := by rw [hm]
      _ = (2 ^ m * u) * (2 ^ m * u) := by
          rw [hmm2, Nat.pow_add, mul_sq_rearr]

/-! ## §5 THE MASTER PACKAGE (frozen statements) -/

/-- **THE S110 SPINE LAYER — master statement.**  All six unconditional laws
of this volley, frozen for CI: the square-root spine, the k-root spine, the
cascade square classification (iff), the square channel, the k-power
channel, and the root-level division form. -/
theorem erdos1108_spine_complete :
    (∀ (S : List Nat) (r : Nat), S ≠ [] → sumFacts S = r * r →
        s2 (botPair S) + 2 * v2 r = 2 * botPair S + v2 (cascadeC S)) ∧
    (∀ (S : List Nat) (n k : Nat), S ≠ [] → 1 ≤ k → sumFacts S = n ^ k →
        k * v2 n + s2 (botPair S) = 2 * botPair S + v2 (cascadeC S)) ∧
    (∀ S : List Nat, S ≠ [] →
        ((∃ r, sumFacts S = r * r) ↔
          (∃ e u, cascadeC S = 2 ^ e * (u * u) ∧ (Lam (botPair S) + e) % 2 = 0))) ∧
    (∀ (S : List Nat) (r : Nat), S ≠ [] → sumFacts S = r * r →
        ∃ m, 2 * botPair S + v2 (cascadeC S) - s2 (botPair S) = 2 * m) ∧
    (∀ (S : List Nat) (n k : Nat), S ≠ [] → 1 ≤ k → sumFacts S = n ^ k →
        ∃ m, 2 * botPair S + v2 (cascadeC S) - s2 (botPair S) = k * m) ∧
    (∀ (S : List Nat) (r : Nat), S ≠ [] → sumFacts S = r * r →
        v2 r = (2 * botPair S + v2 (cascadeC S) - s2 (botPair S)) / 2) :=
  ⟨fun S r hS h => root_spine S r hS h,
   fun S n k hS hk h => root_spine_k S n k hS hk h,
   fun S hS => cascade_square_iff S hS,
   fun S r hS h => square_channel S r hS h,
   fun S n k hS hk h => k_channel S n k hS hk h,
   fun S r hS h => root_level S r hS h⟩

/-! ## §6 CI smoke instances (decidable witnesses) -/

/-- 1! + 2! + 3! = 9 = 3²: the spine equation holds verbatim. -/
theorem inst_spine_123 :
    s2 (botPair [1, 2, 3]) + 2 * v2 3 = 2 * botPair [1, 2, 3] + v2 (cascadeC [1, 2, 3]) := by
  decide

/-- 1! + 2! + 3! = 9 = 3²: the classification iff holds verbatim. -/
theorem inst_class_123 :
    (∃ r, sumFacts [1, 2, 3] = r * r) ↔
      (∃ e u, cascadeC [1, 2, 3] = 2 ^ e * (u * u) ∧ (Lam (botPair [1, 2, 3]) + e) % 2 = 0) :=
  cascade_square_iff [1, 2, 3] (by decide)

end Erdos1108Spine
