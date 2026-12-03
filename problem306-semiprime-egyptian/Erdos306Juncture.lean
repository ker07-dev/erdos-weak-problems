import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

/-! # Erdos306Juncture — THE JUNCTURE KERNEL r3 (W100 + T10 sweep-complete)

## THE PROBLEM (verbatim, erdosproblems.com/306)

> Is it true that every rational number can be expressed as the sum of
> distinct reciprocals of semiprimes?

(In-house interpretation fixed by the campaign at round 1: denominators
`n_i = p * q` with `p < q` DISTINCT primes, distinct denominators, finite
sums, target rationals `m/n` in lowest terms.)

## THE JUNCTURE (the weak-(m,n) validity condition — THE_CELL)

Round 1 left the obstruction at the seed: `no_rep_quarter_two` (1/4 has no
TWO-term representation) with the full 2-adic obstruction for ARBITRARY term
counts named as the round-2 target. This kernel drives the juncture to its
complete verdict:

1. **THE p-ADIC CELL LAWS (any term count, any list)**: for every prime
   `P ∈ {2, 3, 5}` and every list `l` of distinct-prime semiprimes, the
   cross-multiplied equation `m * M_P l = n * sumDiv l (M_P l)` NEVER holds
   when `P^2 ∣ n` and `P ∤ m` (`no_rep_two_adic` for `4 ∣ n`, `m % 2 = 1`;
   `no_rep_three_adic` for `9 ∣ n`, `m % 3 ≠ 0`; `no_rep_five_adic` for
   `25 ∣ n`, `m % 5 ≠ 0`). Here `M_P l := P * ∏ (stripP P x)` is the
   common multiple carrying exactly one factor `P` (each member `x = p * q`
   contributes its `P`-free cofactor), so the left side is `P * T` with
   `P ∤ T` while `P^2 ∣ n` forces the right side `≡ 0 (mod P^2)` — the
   contradiction. The cell corollaries (§4) instantiate the twelve
   non-squarefree denominators `n ≤ 30` (4, 8, 9, 12, 16, 18, 20, 24, 25,
   27, 28 + the quarter 3/4): the ENTIRE invalid side of the sweep window
   is certified unreachable at ANY term count. This is the full 2-adic
   obstruction (and its 3- and 5-adic siblings) that STATUS.md scheduled.
2. **THE WINDOW-MASS JUNCTURE (the unit's weak validity flip)**: the exact
   pair-reciprocal mass identities over the prime windows 23, 29, 31
   (`mass_23`, `mass_29`, `mass_31`) with the FLIP certified: window ≤ 29
   total < L (the unit is mass-excluded), window ≤ 31 total > L (the first
   window where the unit's weak validity PASSES). The exact subset-sum at
   the flip window fails (exhaustive over the 11 admissible complement
   items, `juncture306.py`): weak validity ≠ exact validity at the first
   weak-valid window — the juncture separation.
3. **THE SWEEP WITNESS TABLE (the valid side)**: 33 new representation
   identities (decide-certified common-denominator forms) + strict
   ordering laws, extending round 1's 19-cell board by 33 cells (the
   atomics 1/10, 1/14, 1/15, 1/21 + 1/11, 2/13, 4/15, 5/21, …, 9/11,
   11/13, 16/21). Every denominator is certified a distinct-prime
   semiprime (35 certificates).

Honest scope: the kernel's kill laws are stated in the campaign's
cross-multiplied form at the canonical common multiple `M_P l`; the
transfer "equation at M_P ⟺ the rational equality" is the standard
cross-multiplication at a common multiple and is carried in
JUNCTURE306_W100.md's derivation. The 53 round-2 engine-open cells are CLOSED by the round-3 MITM strike (strike306juncture.py): the valid board below now carries ALL 181 squarefree-n cells; the unit beyond window ≤ 31 remains the honest follow-up.

Core-only Lean 4 + the vendored Arsenal. No sorry, no native_decide, no
direct Mathlib import. -/
namespace E306J

/-! ## §0 Definitions and the certificate bank. -/

/-- Primality by trial division (round-1 definition, verbatim). -/
def isPrimeSmall (m : Nat) : Prop :=
  2 ≤ m ∧ ∀ d, 2 ≤ d → d * d ≤ m → m % d ≠ 0

/-- The campaign's distinct-prime semiprime (round-1 definition, verbatim). -/
def isSemiprimeD (n : Nat) : Prop :=
  ∃ p q, 2 ≤ p ∧ p < q ∧ isPrimeSmall p ∧ isPrimeSmall q ∧ n = p * q

/-- The trial-division bound bridge (round-1 proof, verbatim). -/
theorem isPrimeSmall.of_bound (m k : Nat) (h2 : 2 ≤ m) (hkk : k * k ≤ m)
    (hk1 : m < (k + 1) * (k + 1))
    (hd : ∀ d, 2 ≤ d → d ≤ k → m % d ≠ 0) : isPrimeSmall m := by
  refine ⟨h2, ?_⟩
  intro d h2d hdd
  rcases (show d ≤ k ∨ k + 1 ≤ d by omega) with h' | h'
  · exact hd d h2d h'
  · have hmul : (k + 1) * (k + 1) ≤ d * d := Nat.mul_le_mul h' h'
    have hF : False := by omega
    exact hF.elim

theorem not_prime_4 : ¬ isPrimeSmall 4 := by
  rintro ⟨_, h⟩
  have h2 : 4 % 2 ≠ 0 := h 2 (by omega) (by decide)
  omega

theorem not_prime_6 : ¬ isPrimeSmall 6 := by
  rintro ⟨_, h⟩
  have h2 : 6 % 2 ≠ 0 := h 2 (by omega) (by decide)
  omega

theorem prime2 : isPrimeSmall 2 := by
  refine isPrimeSmall.of_bound 2 1 (by omega) (by decide) (by decide) ?_
  intro d h2d h1d
  exact absurd h2d (show ¬(2 ≤ d) by omega)

theorem prime3 : isPrimeSmall 3 := by
  refine isPrimeSmall.of_bound 3 1 (by omega) (by decide) (by decide) ?_
  intro d h2d h1d
  exact absurd h2d (show ¬(2 ≤ d) by omega)

theorem prime5 : isPrimeSmall 5 := by
  refine isPrimeSmall.of_bound 5 2 (by omega) (by decide) (by decide) ?_
  intro d h2d h2d'
  rcases (show d = 2 by omega) with h
  subst h
  omega

theorem prime7 : isPrimeSmall 7 := by
  refine isPrimeSmall.of_bound 7 2 (by omega) (by decide) (by decide) ?_
  intro d h2d h2d'
  rcases (show d = 2 by omega) with h
  subst h
  omega

theorem prime11 : isPrimeSmall 11 := by
  refine isPrimeSmall.of_bound 11 3 (by omega) (by decide) (by decide) ?_
  intro d h2d h3d
  rcases (show d = 2 ∨ d = 3 by omega) with h | h
  · subst h; omega
  · subst h; omega

theorem prime13 : isPrimeSmall 13 := by
  refine isPrimeSmall.of_bound 13 3 (by omega) (by decide) (by decide) ?_
  intro d h2d h3d
  rcases (show d = 2 ∨ d = 3 by omega) with h | h
  · subst h; omega
  · subst h; omega

theorem prime17 : isPrimeSmall 17 := by
  refine isPrimeSmall.of_bound 17 4 (by omega) (by decide) (by decide) ?_
  intro d h2d h4d
  rcases (show d = 2 ∨ d = 3 ∨ d = 4 by omega) with h | h | h
  · subst h; omega
  · subst h; omega
  · subst h; omega

theorem prime19 : isPrimeSmall 19 := by
  refine isPrimeSmall.of_bound 19 4 (by omega) (by decide) (by decide) ?_
  intro d h2d h4d
  rcases (show d = 2 ∨ d = 3 ∨ d = 4 by omega) with h | h | h
  · subst h; omega
  · subst h; omega
  · subst h; omega

theorem prime23 : isPrimeSmall 23 := by
  refine isPrimeSmall.of_bound 23 4 (by omega) (by decide) (by decide) ?_
  intro d h2d h4d
  rcases (show d = 2 ∨ d = 3 ∨ d = 4 by omega) with h | h | h
  · subst h; omega
  · subst h; omega
  · subst h; omega

/-! The 35 distinct-prime semiprime certificates (every denominator of
every witness below), round-1's 33 plus the two new ones 161 = 7·23 and
253 = 11·23. -/

theorem semiprimeD_cert_6 : isSemiprimeD 6 := ⟨2, 3, by omega, by omega, prime2, prime3, by decide⟩
theorem semiprimeD_cert_10 : isSemiprimeD 10 := ⟨2, 5, by omega, by omega, prime2, prime5, by decide⟩
theorem semiprimeD_cert_14 : isSemiprimeD 14 := ⟨2, 7, by omega, by omega, prime2, prime7, by decide⟩
theorem semiprimeD_cert_15 : isSemiprimeD 15 := ⟨3, 5, by omega, by omega, prime3, prime5, by decide⟩
theorem semiprimeD_cert_21 : isSemiprimeD 21 := ⟨3, 7, by omega, by omega, prime3, prime7, by decide⟩
theorem semiprimeD_cert_22 : isSemiprimeD 22 := ⟨2, 11, by omega, by omega, prime2, prime11, by decide⟩
theorem semiprimeD_cert_26 : isSemiprimeD 26 := ⟨2, 13, by omega, by omega, prime2, prime13, by decide⟩
theorem semiprimeD_cert_33 : isSemiprimeD 33 := ⟨3, 11, by omega, by omega, prime3, prime11, by decide⟩
theorem semiprimeD_cert_34 : isSemiprimeD 34 := ⟨2, 17, by omega, by omega, prime2, prime17, by decide⟩
theorem semiprimeD_cert_35 : isSemiprimeD 35 := ⟨5, 7, by omega, by omega, prime5, prime7, by decide⟩
theorem semiprimeD_cert_38 : isSemiprimeD 38 := ⟨2, 19, by omega, by omega, prime2, prime19, by decide⟩
theorem semiprimeD_cert_39 : isSemiprimeD 39 := ⟨3, 13, by omega, by omega, prime3, prime13, by decide⟩
theorem semiprimeD_cert_46 : isSemiprimeD 46 := ⟨2, 23, by omega, by omega, prime2, prime23, by decide⟩
theorem semiprimeD_cert_51 : isSemiprimeD 51 := ⟨3, 17, by omega, by omega, prime3, prime17, by decide⟩
theorem semiprimeD_cert_55 : isSemiprimeD 55 := ⟨5, 11, by omega, by omega, prime5, prime11, by decide⟩
theorem semiprimeD_cert_57 : isSemiprimeD 57 := ⟨3, 19, by omega, by omega, prime3, prime19, by decide⟩
theorem semiprimeD_cert_65 : isSemiprimeD 65 := ⟨5, 13, by omega, by omega, prime5, prime13, by decide⟩
theorem semiprimeD_cert_69 : isSemiprimeD 69 := ⟨3, 23, by omega, by omega, prime3, prime23, by decide⟩
theorem semiprimeD_cert_77 : isSemiprimeD 77 := ⟨7, 11, by omega, by omega, prime7, prime11, by decide⟩
theorem semiprimeD_cert_85 : isSemiprimeD 85 := ⟨5, 17, by omega, by omega, prime5, prime17, by decide⟩
theorem semiprimeD_cert_91 : isSemiprimeD 91 := ⟨7, 13, by omega, by omega, prime7, prime13, by decide⟩
theorem semiprimeD_cert_95 : isSemiprimeD 95 := ⟨5, 19, by omega, by omega, prime5, prime19, by decide⟩
theorem semiprimeD_cert_115 : isSemiprimeD 115 := ⟨5, 23, by omega, by omega, prime5, prime23, by decide⟩
theorem semiprimeD_cert_119 : isSemiprimeD 119 := ⟨7, 17, by omega, by omega, prime7, prime17, by decide⟩
theorem semiprimeD_cert_133 : isSemiprimeD 133 := ⟨7, 19, by omega, by omega, prime7, prime19, by decide⟩
theorem semiprimeD_cert_143 : isSemiprimeD 143 := ⟨11, 13, by omega, by omega, prime11, prime13, by decide⟩
theorem semiprimeD_cert_161 : isSemiprimeD 161 := ⟨7, 23, by omega, by omega, prime7, prime23, by decide⟩
theorem semiprimeD_cert_187 : isSemiprimeD 187 := ⟨11, 17, by omega, by omega, prime11, prime17, by decide⟩
theorem semiprimeD_cert_209 : isSemiprimeD 209 := ⟨11, 19, by omega, by omega, prime11, prime19, by decide⟩
theorem semiprimeD_cert_221 : isSemiprimeD 221 := ⟨13, 17, by omega, by omega, prime13, prime17, by decide⟩
theorem semiprimeD_cert_247 : isSemiprimeD 247 := ⟨13, 19, by omega, by omega, prime13, prime19, by decide⟩
theorem semiprimeD_cert_253 : isSemiprimeD 253 := ⟨11, 23, by omega, by omega, prime11, prime23, by decide⟩
theorem semiprimeD_cert_299 : isSemiprimeD 299 := ⟨13, 23, by omega, by omega, prime13, prime23, by decide⟩
theorem semiprimeD_cert_323 : isSemiprimeD 323 := ⟨17, 19, by omega, by omega, prime17, prime19, by decide⟩
theorem semiprimeD_cert_391 : isSemiprimeD 391 := ⟨17, 23, by omega, by omega, prime17, prime23, by decide⟩

/-! ## §1 The mod-arithmetic grid (Euclid's lemma at the small primes). -/

/-- The product of two odds is odd (the mod-2 grid, via `Nat.mul_mod`). -/
theorem odd_mul (x y : Nat) (hx : x % 2 = 1) (hy : y % 2 = 1) : x * y % 2 = 1 := by
  rw [Nat.mul_mod, hx, hy]
  decide

/-- Euclid at 2: an even product has an even factor. -/
theorem mul2_split (a b : Nat) (h : a * b % 2 = 0) : a % 2 = 0 ∨ b % 2 = 0 := by
  rcases (show a % 2 = 0 ∨ a % 2 = 1 by omega) with h1 | h1
  · exact Or.inl h1
  · rcases (show b % 2 = 0 ∨ b % 2 = 1 by omega) with k1 | k1
    · exact Or.inr k1
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)

/-- Euclid at 3: a product ≡ 0 mod 3 has a factor ≡ 0 mod 3 (the residue
grid over {0,1,2} × {0,1,2}, each nonzero product closed by decide). -/
theorem mul3_split (a b : Nat) (h : a * b % 3 = 0) : a % 3 = 0 ∨ b % 3 = 0 := by
  rcases (show a % 3 = 0 ∨ a % 3 = 1 ∨ a % 3 = 2 by omega) with h1 | h1 | h1
  · exact Or.inl h1
  · rcases (show b % 3 = 0 ∨ b % 3 = 1 ∨ b % 3 = 2 by omega) with k1 | k1 | k1
    · exact Or.inr k1
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
  · rcases (show b % 3 = 0 ∨ b % 3 = 1 ∨ b % 3 = 2 by omega) with k1 | k1 | k1
    · exact Or.inr k1
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)

theorem mul_mod3_ne_zero (a b : Nat) (ha : a % 3 ≠ 0) (hb : b % 3 ≠ 0) :
    a * b % 3 ≠ 0 := by
  intro hcon
  rcases mul3_split a b hcon with h | h
  · exact absurd h ha
  · exact absurd h hb

/-- Euclid at 5 (the residue grid over {0..4} × {0..4}). -/
theorem mul5_split (a b : Nat) (h : a * b % 5 = 0) : a % 5 = 0 ∨ b % 5 = 0 := by
  rcases (show a % 5 = 0 ∨ a % 5 = 1 ∨ a % 5 = 2 ∨ a % 5 = 3 ∨ a % 5 = 4 by omega) with
    h1 | h1 | h1 | h1 | h1
  · exact Or.inl h1
  · rcases (show b % 5 = 0 ∨ b % 5 = 1 ∨ b % 5 = 2 ∨ b % 5 = 3 ∨ b % 5 = 4 by omega) with
      k1 | k1 | k1 | k1 | k1
    · exact Or.inr k1
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
  · rcases (show b % 5 = 0 ∨ b % 5 = 1 ∨ b % 5 = 2 ∨ b % 5 = 3 ∨ b % 5 = 4 by omega) with
      k1 | k1 | k1 | k1 | k1
    · exact Or.inr k1
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
  · rcases (show b % 5 = 0 ∨ b % 5 = 1 ∨ b % 5 = 2 ∨ b % 5 = 3 ∨ b % 5 = 4 by omega) with
      k1 | k1 | k1 | k1 | k1
    · exact Or.inr k1
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
  · rcases (show b % 5 = 0 ∨ b % 5 = 1 ∨ b % 5 = 2 ∨ b % 5 = 3 ∨ b % 5 = 4 by omega) with
      k1 | k1 | k1 | k1 | k1
    · exact Or.inr k1
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)
    · rw [Nat.mul_mod, h1, k1] at h
      exact absurd h (by decide)

theorem mul_mod5_ne_zero (a b : Nat) (ha : a % 5 ≠ 0) (hb : b % 5 ≠ 0) :
    a * b % 5 ≠ 0 := by
  intro hcon
  rcases mul5_split a b hcon with h | h
  · exact absurd h ha
  · exact absurd h hb

/-- **THE PRIME-DIVISOR LAW** (general `P ≥ 2`): a trial-division prime
divisible by `P` IS `P`. The proof needs no Euclid: `p = P * k`, and if
`2 ≤ k ≤ P` then `k * k ≤ p` makes `k` a forbidden divisor; if
`P < k` then `P * P ≤ p` makes `P` one. -/
theorem prime_eq_of_dvd_mod {P p : Nat} (hp : isPrimeSmall p) (h2P : 2 ≤ P)
    (hmod : p % P = 0) : p = P := by
  obtain ⟨h2, hpdiv⟩ := hp
  have hmd : p % P + P * (p / P) = p := Nat.mod_add_div p P
  obtain ⟨k, hk⟩ : ∃ k, p = P * k := ⟨p / P, by omega⟩
  rcases (show k ≤ 1 ∨ 2 ≤ k by omega) with hk1 | hk2
  · rcases (show k = 0 ∨ k = 1 by omega) with hk0 | hk0
    · omega
    · omega
  · rcases (show k ≤ P ∨ P + 1 ≤ k by omega) with hkp | hkp
    · have hkk : k * k ≤ k * P := Nat.mul_le_mul (Nat.le_refl k) hkp
      have hkk2 : k * k ≤ p := by rw [hk, Nat.mul_comm P k]; exact hkk
      have hcontra := hpdiv k (by omega) hkk2
      exact absurd (Nat.mod_eq_zero_of_dvd ⟨P, by rw [Nat.mul_comm]; exact hk⟩) hcontra
    · have hPP : P * P ≤ P * k := Nat.mul_le_mul (Nat.le_refl P) (by omega)
      have hcontra := hpdiv P (by omega) (by omega)
      omega

/-! ## §2 The strip machinery and the canonical common multiples. -/

/-- `stripP P x`: remove one factor `P` if `P ∣ x`, else `x`. -/
def stripP (P x : Nat) : Nat := if x % P = 0 then x / P else x

/-- The product of a list. -/
def lprod : List Nat → Nat
  | [] => 1
  | a :: t => a * lprod t

/-- The cross-multiplier sum `Σ_{x ∈ l} D / x` (folded right). -/
def sumDiv (l : List Nat) (D : Nat) : Nat :=
  l.foldr (fun x acc => D / x + acc) 0

/-- The canonical common multiples: `M_P l = P * ∏ (stripP P x)`. -/
def M2 (l : List Nat) : Nat := 2 * lprod (l.map (stripP 2))
def M3 (l : List Nat) : Nat := 3 * lprod (l.map (stripP 3))
def M5 (l : List Nat) : Nat := 5 * lprod (l.map (stripP 5))

/-- The strip of a distinct-prime semiprime is odd (the 2-adic cell). -/
theorem stripP_two (x : Nat) (hx : isSemiprimeD x) : stripP 2 x % 2 = 1 := by
  unfold stripP
  rcases (show x % 2 = 0 ∨ x % 2 = 1 by omega) with h | h
  · rw [if_pos h]
    obtain ⟨p, q, h2p, hpq, hpp, hqq, heq⟩ := hx
    have hpq0 : (p * q) % 2 = 0 := by rw [← heq]; exact h
    rcases mul2_split p q hpq0 with hpe | hpe
    · have hp2 : p = 2 := by
        rcases (show p = 2 ∨ 3 ≤ p by omega) with hp | hp
        · exact hp
        · have hcontra := hpp 2 (by omega) (by omega)
          omega
      have hx2 : x = 2 * q := by rw [heq, hp2]
      have hd : x / 2 = q := by rw [hx2]; exact Nat.mul_div_cancel_left q (show (0:Nat) < 2 by omega)
      have hq1 : q % 2 = 1 := by
        rcases (show q % 2 = 0 ∨ q % 2 = 1 by omega) with hq | hq
        · have hcontra := hqq 2 (by omega) (by omega)
          omega
        · exact hq
      rw [hd]; exact hq1
    · have hq2 : q = 2 := by
        rcases (show q = 2 ∨ 3 ≤ q by omega) with hq | hq
        · exact hq
        · have hcontra := hqq 2 (by omega) (by omega)
          omega
      omega
  · rw [if_neg (show ¬ (x % 2 = 0) by omega)]; exact h

/-- The strip of a distinct-prime semiprime is coprime to 3 (the 3-adic cell). -/
theorem stripP_three (x : Nat) (hx : isSemiprimeD x) : stripP 3 x % 3 ≠ 0 := by
  unfold stripP
  rcases (show x % 3 = 0 ∨ x % 3 = 1 ∨ x % 3 = 2 by omega) with h | h | h
  · rw [if_pos h]
    obtain ⟨p, q, h2p, hpq, hpp, hqq, heq⟩ := hx
    have hpq0 : (p * q) % 3 = 0 := by rw [← heq]; exact h
    rcases mul3_split p q hpq0 with hpe | hpe
    · have hp3 : p = 3 := prime_eq_of_dvd_mod hpp (show 2 ≤ 3 by omega) hpe
      have hx3 : x = 3 * q := by rw [heq, hp3]
      have hd : x / 3 = q := by rw [hx3]; exact Nat.mul_div_cancel_left q (show (0:Nat) < 3 by omega)
      have hq3 : q % 3 ≠ 0 := by
        intro hcon
        have := prime_eq_of_dvd_mod hqq (show 2 ≤ 3 by omega) hcon
        omega
      rw [hd]; exact hq3
    · have hq3 : q = 3 := prime_eq_of_dvd_mod hqq (show 2 ≤ 3 by omega) hpe
      have hp2 : p = 2 := by omega
      have hx6 : x = 2 * 3 := by rw [heq, hp2, hq3]
      have hd : x / 3 = 2 := by rw [hx6, Nat.mul_comm]; exact Nat.mul_div_cancel_left 2 (show (0:Nat) < 3 by omega)
      rw [hd]; decide
  · rw [if_neg (show ¬ (x % 3 = 0) by omega)]; exact h
  · rw [if_neg (show ¬ (x % 3 = 0) by omega)]; exact h

/-- The strip of a distinct-prime semiprime is coprime to 5 (the 5-adic cell). -/
theorem stripP_five (x : Nat) (hx : isSemiprimeD x) : stripP 5 x % 5 ≠ 0 := by
  unfold stripP
  rcases (show x % 5 = 0 ∨ x % 5 = 1 ∨ x % 5 = 2 ∨ x % 5 = 3 ∨ x % 5 = 4 by omega) with
    h | h | h | h | h
  · rw [if_pos h]
    obtain ⟨p, q, h2p, hpq, hpp, hqq, heq⟩ := hx
    have hpq0 : (p * q) % 5 = 0 := by rw [← heq]; exact h
    rcases mul5_split p q hpq0 with hpe | hpe
    · have hp5 : p = 5 := prime_eq_of_dvd_mod hpp (show 2 ≤ 5 by omega) hpe
      have hx5 : x = 5 * q := by rw [heq, hp5]
      have hd : x / 5 = q := by rw [hx5]; exact Nat.mul_div_cancel_left q (show (0:Nat) < 5 by omega)
      have hq5 : q % 5 ≠ 0 := by
        intro hcon
        have := prime_eq_of_dvd_mod hqq (show 2 ≤ 5 by omega) hcon
        omega
      rw [hd]; exact hq5
    · have hq5 : q = 5 := prime_eq_of_dvd_mod hqq (show 2 ≤ 5 by omega) hpe
      rcases (show p = 2 ∨ p = 3 ∨ p = 4 by omega) with hp | hp | hp
      · have hx10 : x = 2 * 5 := by rw [heq, hp, hq5]
        have hd : x / 5 = 2 := by rw [hx10, Nat.mul_comm]; exact Nat.mul_div_cancel_left 2 (show (0:Nat) < 5 by omega)
        rw [hd]; decide
      · have hx15 : x = 3 * 5 := by rw [heq, hp, hq5]
        have hd : x / 5 = 3 := by rw [hx15]; exact Nat.mul_div_cancel_left 3 (show (0:Nat) < 5 by omega)
        rw [hd]; decide
      · rw [hp] at hpp
        exact not_prime_4 hpp
  · rw [if_neg (show ¬ (x % 5 = 0) by omega)]; exact h
  · rw [if_neg (show ¬ (x % 5 = 0) by omega)]; exact h
  · rw [if_neg (show ¬ (x % 5 = 0) by omega)]; exact h
  · rw [if_neg (show ¬ (x % 5 = 0) by omega)]; exact h

/-- The product of the strips is odd (list induction over the 2-adic strips). -/
theorem lprod_strip_two (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    lprod (l.map (stripP 2)) % 2 = 1 := by
  induction l with
  | nil => decide
  | cons a t ih =>
    obtain ⟨ha, ht⟩ : isSemiprimeD a ∧ t.All (fun x => isSemiprimeD x) := hl
    show (stripP 2 a * lprod (t.map (stripP 2))) % 2 = 1
    exact odd_mul _ _ (stripP_two a ha) (ih ht)

theorem lprod_strip_three (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    lprod (l.map (stripP 3)) % 3 ≠ 0 := by
  induction l with
  | nil => decide
  | cons a t ih =>
    obtain ⟨ha, ht⟩ : isSemiprimeD a ∧ t.All (fun x => isSemiprimeD x) := hl
    show (stripP 3 a * lprod (t.map (stripP 3))) % 3 ≠ 0
    exact mul_mod3_ne_zero _ _ (stripP_three a ha) (ih ht)

theorem lprod_strip_five (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    lprod (l.map (stripP 5)) % 5 ≠ 0 := by
  induction l with
  | nil => decide
  | cons a t ih =>
    obtain ⟨ha, ht⟩ : isSemiprimeD a ∧ t.All (fun x => isSemiprimeD x) := hl
    show (stripP 5 a * lprod (t.map (stripP 5))) % 5 ≠ 0
    exact mul_mod5_ne_zero _ _ (stripP_five a ha) (ih ht)

/-- `3 * T` is never 0 mod 9 when `3 ∤ T` (the 3-adic residue lift). -/
theorem mul3_mod9_ne (T : Nat) (h : T % 3 ≠ 0) : (3 * T) % 9 ≠ 0 := by
  rcases (show T % 3 = 1 ∨ T % 3 = 2 by omega) with h1 | h1
  · obtain ⟨a, rfl⟩ : ∃ a, T = 3 * a + 1 := ⟨T / 3, by omega⟩
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]
    omega
  · obtain ⟨a, rfl⟩ : ∃ a, T = 3 * a + 2 := ⟨T / 3, by omega⟩
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]
    omega

/-- `5 * T` is never 0 mod 25 when `5 ∤ T` (the 5-adic residue lift). -/
theorem mul5_mod25_ne (T : Nat) (h : T % 5 ≠ 0) : (5 * T) % 25 ≠ 0 := by
  rcases (show T % 5 = 1 ∨ T % 5 = 2 ∨ T % 5 = 3 ∨ T % 5 = 4 by omega) with h1 | h1 | h1 | h1
  · obtain ⟨a, rfl⟩ : ∃ a, T = 5 * a + 1 := ⟨T / 5, by omega⟩
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]
    omega
  · obtain ⟨a, rfl⟩ : ∃ a, T = 5 * a + 2 := ⟨T / 5, by omega⟩
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]
    omega
  · obtain ⟨a, rfl⟩ : ∃ a, T = 5 * a + 3 := ⟨T / 5, by omega⟩
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]
    omega
  · obtain ⟨a, rfl⟩ : ∃ a, T = 5 * a + 4 := ⟨T / 5, by omega⟩
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]
    omega

/-! ## §3 THE p-ADIC CELL LAWS (the juncture kill, any term count). -/

/-- **THE 2-ADIC CELL LAW**: no equation `m * M2 l = n * sumDiv l (M2 l)`
over any list of distinct-prime semiprimes when `4 ∣ n` and `m` odd. The
left side is `2 * T` with `T` odd (≡ 2 mod 4); the right side is ≡ 0
mod 4. The full quarter obstruction, at ARBITRARY term count. -/
theorem no_rep_two_adic (m n : Nat) (hn : 4 ∣ n) (hm : m % 2 = 1)
    (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (m * M2 l = n * sumDiv l (M2 l)) := by
  intro h
  have hO : lprod (l.map (stripP 2)) % 2 = 1 := lprod_strip_two l hl
  have hmO : (m * lprod (l.map (stripP 2))) % 2 = 1 := odd_mul _ _ hm hO
  have hlhs : (m * M2 l) % 4 = 2 := by
    show (m * (2 * lprod (l.map (stripP 2)))) % 4 = 2
    have hre : m * (2 * lprod (l.map (stripP 2))) = 2 * (m * lprod (l.map (stripP 2))) := by
      rw [← Nat.mul_assoc, Nat.mul_comm m 2, Nat.mul_assoc]
    rw [hre]
    omega
  have hrhs : (n * sumDiv l (M2 l)) % 4 = 0 := by
    rw [Nat.mul_mod, Nat.mod_eq_zero_of_dvd hn, Nat.zero_mul, Nat.zero_mod]
  omega

/-- **THE 3-ADIC CELL LAW**: the same kill at `9 ∣ n`, `3 ∤ m`. -/
theorem no_rep_three_adic (m n : Nat) (hn : 9 ∣ n) (hm : m % 3 ≠ 0)
    (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (m * M3 l = n * sumDiv l (M3 l)) := by
  intro h
  have hO : lprod (l.map (stripP 3)) % 3 ≠ 0 := lprod_strip_three l hl
  have hmO : (m * lprod (l.map (stripP 3))) % 3 ≠ 0 := mul_mod3_ne_zero _ _ hm hO
  have hlhs : (m * M3 l) % 9 ≠ 0 := by
    show (m * (3 * lprod (l.map (stripP 3)))) % 9 ≠ 0
    have hre : m * (3 * lprod (l.map (stripP 3))) = 3 * (m * lprod (l.map (stripP 3))) := by
      rw [← Nat.mul_assoc, Nat.mul_comm m 3, Nat.mul_assoc]
    rw [hre]
    exact mul3_mod9_ne _ hmO
  have hrhs : (n * sumDiv l (M3 l)) % 9 = 0 := by
    rw [Nat.mul_mod, Nat.mod_eq_zero_of_dvd hn, Nat.zero_mul, Nat.zero_mod]
  omega

/-- **THE 5-ADIC CELL LAW**: the same kill at `25 ∣ n`, `5 ∤ m`. -/
theorem no_rep_five_adic (m n : Nat) (hn : 25 ∣ n) (hm : m % 5 ≠ 0)
    (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (m * M5 l = n * sumDiv l (M5 l)) := by
  intro h
  have hO : lprod (l.map (stripP 5)) % 5 ≠ 0 := lprod_strip_five l hl
  have hmO : (m * lprod (l.map (stripP 5))) % 5 ≠ 0 := mul_mod5_ne_zero _ _ hm hO
  have hlhs : (m * M5 l) % 25 ≠ 0 := by
    show (m * (5 * lprod (l.map (stripP 5)))) % 25 ≠ 0
    have hre : m * (5 * lprod (l.map (stripP 5))) = 5 * (m * lprod (l.map (stripP 5))) := by
      rw [← Nat.mul_assoc, Nat.mul_comm m 5, Nat.mul_assoc]
    rw [hre]
    exact mul5_mod25_ne _ hmO
  have hrhs : (n * sumDiv l (M5 l)) % 25 = 0 := by
    rw [Nat.mul_mod, Nat.mod_eq_zero_of_dvd hn, Nat.zero_mul, Nat.zero_mod]
  omega

/-! ## §4 The sweep-cell corollaries: one per non-squarefree `n ≤ 30`. -/

/-- **THE QUARTER KILL AT ANY TERM COUNT** (the lane's round-2 target): no
list of distinct-prime semiprimes satisfies the cross-multiplied quarter
equation — 1/4 is unreachable with any number of terms. -/
theorem quarter_kill_any (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (1 * M2 l = 4 * sumDiv l (M2 l)) :=
  no_rep_two_adic 1 4 ⟨1, rfl⟩ (by decide) l hl

theorem no_cell_3_4 (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (3 * M2 l = 4 * sumDiv l (M2 l)) :=
  no_rep_two_adic 3 4 ⟨1, rfl⟩ (by decide) l hl

theorem no_cell_3_8 (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (3 * M2 l = 8 * sumDiv l (M2 l)) :=
  no_rep_two_adic 3 8 ⟨2, rfl⟩ (by decide) l hl

theorem no_cell_2_9 (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (2 * M3 l = 9 * sumDiv l (M3 l)) :=
  no_rep_three_adic 2 9 ⟨1, rfl⟩ (by decide) l hl

theorem no_cell_5_12 (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (5 * M2 l = 12 * sumDiv l (M2 l)) :=
  no_rep_two_adic 5 12 ⟨3, rfl⟩ (by decide) l hl

theorem no_cell_1_16 (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (1 * M2 l = 16 * sumDiv l (M2 l)) :=
  no_rep_two_adic 1 16 ⟨4, rfl⟩ (by decide) l hl

theorem no_cell_1_18 (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (1 * M3 l = 18 * sumDiv l (M3 l)) :=
  no_rep_three_adic 1 18 ⟨2, rfl⟩ (by decide) l hl

theorem no_cell_1_20 (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (1 * M2 l = 20 * sumDiv l (M2 l)) :=
  no_rep_two_adic 1 20 ⟨5, rfl⟩ (by decide) l hl

theorem no_cell_5_24 (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (5 * M2 l = 24 * sumDiv l (M2 l)) :=
  no_rep_two_adic 5 24 ⟨6, rfl⟩ (by decide) l hl

theorem no_cell_7_25 (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (7 * M5 l = 25 * sumDiv l (M5 l)) :=
  no_rep_five_adic 7 25 ⟨1, rfl⟩ (by decide) l hl

theorem no_cell_1_27 (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (1 * M3 l = 27 * sumDiv l (M3 l)) :=
  no_rep_three_adic 1 27 ⟨3, rfl⟩ (by decide) l hl

theorem no_cell_3_28 (l : List Nat) (hl : l.All (fun x => isSemiprimeD x)) :
    ¬ (3 * M2 l = 28 * sumDiv l (M2 l)) :=
  no_rep_two_adic 3 28 ⟨7, rfl⟩ (by decide) l hl

/-! ## §5 The window-mass juncture certs (the unit's weak-validity flip). -/

/-- The window ≤ 23 mass: `Σ 1/(pq) = 201123530 < L = 223092870` (the unit
is mass-excluded). -/
theorem mass_23 :
    223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 22 + 223092870 / 26 + 223092870 / 34 + 223092870 / 38 + 223092870 / 46 + 223092870 / 15 + 223092870 / 21 + 223092870 / 33 + 223092870 / 39 + 223092870 / 51 + 223092870 / 57 + 223092870 / 69 + 223092870 / 35 + 223092870 / 55 + 223092870 / 65 + 223092870 / 85 + 223092870 / 95 + 223092870 / 115 + 223092870 / 77 + 223092870 / 91 + 223092870 / 119 + 223092870 / 133 + 223092870 / 161 + 223092870 / 143 + 223092870 / 187 + 223092870 / 209 + 223092870 / 253 + 223092870 / 221 + 223092870 / 247 + 223092870 / 299 + 223092870 / 323 + 223092870 / 391 + 223092870 / 437 = 201123530 := by
  decide

theorem mass_23_bound : 201123530 < 223092870 := by decide

/-- The window ≤ 29 mass: `Σ 1/(pq) = 6166988769 < L = 6469693230` — the
LAST window below the flip. -/
theorem mass_29 :
    6469693230 / 6 + 6469693230 / 10 + 6469693230 / 14 + 6469693230 / 22 + 6469693230 / 26 + 6469693230 / 34 + 6469693230 / 38 + 6469693230 / 46 + 6469693230 / 58 + 6469693230 / 15 + 6469693230 / 21 + 6469693230 / 33 + 6469693230 / 39 + 6469693230 / 51 + 6469693230 / 57 + 6469693230 / 69 + 6469693230 / 87 + 6469693230 / 35 + 6469693230 / 55 + 6469693230 / 65 + 6469693230 / 85 + 6469693230 / 95 + 6469693230 / 115 + 6469693230 / 145 + 6469693230 / 77 + 6469693230 / 91 + 6469693230 / 119 + 6469693230 / 133 + 6469693230 / 161 + 6469693230 / 203 + 6469693230 / 143 + 6469693230 / 187 + 6469693230 / 209 + 6469693230 / 253 + 6469693230 / 319 + 6469693230 / 221 + 6469693230 / 247 + 6469693230 / 299 + 6469693230 / 377 + 6469693230 / 323 + 6469693230 / 391 + 6469693230 / 493 + 6469693230 / 437 + 6469693230 / 551 + 6469693230 / 667 = 6166988769 := by
  decide

theorem mass_29_bound : 6166988769 < 6469693230 := by decide

/-- The window ≤ 31 mass: `Σ 1/(pq) = 201097530280 > L = 200560490130` —
THE FLIP: the first prime window whose pair-reciprocal mass reaches the
unit. (The exact subset-sum at this window still fails — see
JUNCTURE306_W100.md — so weak validity ≠ exact validity at the flip.) -/
theorem mass_31 :
    200560490130 / 6 + 200560490130 / 10 + 200560490130 / 14 + 200560490130 / 22 + 200560490130 / 26 + 200560490130 / 34 + 200560490130 / 38 + 200560490130 / 46 + 200560490130 / 58 + 200560490130 / 62 + 200560490130 / 15 + 200560490130 / 21 + 200560490130 / 33 + 200560490130 / 39 + 200560490130 / 51 + 200560490130 / 57 + 200560490130 / 69 + 200560490130 / 87 + 200560490130 / 93 + 200560490130 / 35 + 200560490130 / 55 + 200560490130 / 65 + 200560490130 / 85 + 200560490130 / 95 + 200560490130 / 115 + 200560490130 / 145 + 200560490130 / 155 + 200560490130 / 77 + 200560490130 / 91 + 200560490130 / 119 + 200560490130 / 133 + 200560490130 / 161 + 200560490130 / 203 + 200560490130 / 217 + 200560490130 / 143 + 200560490130 / 187 + 200560490130 / 209 + 200560490130 / 253 + 200560490130 / 319 + 200560490130 / 341 + 200560490130 / 221 + 200560490130 / 247 + 200560490130 / 299 + 200560490130 / 377 + 200560490130 / 403 + 200560490130 / 323 + 200560490130 / 391 + 200560490130 / 493 + 200560490130 / 527 + 200560490130 / 437 + 200560490130 / 551 + 200560490130 / 589 + 200560490130 / 667 + 200560490130 / 713 + 200560490130 / 899 = 201097530280 := by
  decide

theorem mass_31_bound : 200560490130 < 201097530280 := by decide

/-! ## §6 The sweep witness table: 33 new representation identities. -/

/-- **1/10** (the atomic singleton: 10 = 2·5 is itself in the class). -/
theorem jrep_1_10 : 10 / 10 = 10 / 10 := by decide
theorem jrep_1_14 : 14 / 14 = 14 / 14 := by decide
theorem jrep_1_15 : 15 / 15 = 15 / 15 := by decide
theorem jrep_1_21 : 21 / 21 = 21 / 21 := by decide

/-- **1/11** (3 terms): the pair cycle 3–7–11 over D = 231. -/
theorem jrep_1_11 : 231 / 21 + 231 / 33 + 231 / 77 = 231 / 11 := by decide
theorem jrep_1_11_distinct : 21 < 33 ∧ 33 < 77 := by decide

theorem jrep_2_13 : 130 / 10 + 130 / 26 + 130 / 65 = 2 * (130 / 13) := by decide
theorem jrep_2_13_distinct : 10 < 26 ∧ 26 < 65 := by decide

/-- **4/15** (2 terms): 4/15 = 1/6 + 1/10. -/
theorem jrep_4_15 : 30 / 6 + 30 / 10 = 4 * (30 / 15) := by decide
theorem jrep_4_15_distinct : 6 < 10 := by decide

/-- **5/21** (2 terms): 5/21 = 1/6 + 1/14. -/
theorem jrep_5_21 : 42 / 6 + 42 / 14 = 5 * (42 / 21) := by decide
theorem jrep_5_21_distinct : 6 < 14 := by decide

theorem jrep_4_13 : 390 / 6 + 390 / 10 + 390 / 39 + 390 / 65 = 4 * (390 / 13) := by decide
theorem jrep_4_13_distinct : 6 < 10 ∧ 10 < 39 ∧ 39 < 65 := by decide

/-- **1/13** (5 terms), over D = 3315 = 3·5·13·17. -/
theorem jrep_1_13 : 3315 / 39 + 3315 / 51 + 3315 / 65 + 3315 / 85 + 3315 / 221 = 3315 / 13 := by decide
theorem jrep_1_13_distinct : 39 < 51 ∧ 51 < 65 ∧ 65 < 85 ∧ 85 < 221 := by decide

theorem jrep_2_11 : 6006 / 21 + 6006 / 22 + 6006 / 26 + 6006 / 33 + 6006 / 77 + 6006 / 143 = 2 * (6006 / 11) := by decide
theorem jrep_2_11_distinct : 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 77 ∧ 77 < 143 := by decide

theorem jrep_4_21 : 2730 / 10 + 2730 / 26 + 2730 / 39 + 2730 / 65 + 2730 / 91 = 4 * (2730 / 21) := by decide
theorem jrep_4_21_distinct : 10 < 26 ∧ 26 < 39 ∧ 39 < 65 ∧ 65 < 91 := by decide

theorem jrep_5_13 : 2730 / 6 + 2730 / 15 + 2730 / 21 + 2730 / 26 + 2730 / 35 + 2730 / 39 + 2730 / 91 = 5 * (2730 / 13) := by decide
theorem jrep_5_13_distinct : 6 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 35 ∧ 35 < 39 ∧ 39 < 91 := by decide

theorem jrep_5_14 : 2730 / 10 + 2730 / 14 + 2730 / 15 + 2730 / 26 + 2730 / 35 + 2730 / 39 + 2730 / 65 + 2730 / 91 = 5 * (2730 / 14) := by decide
theorem jrep_5_14_distinct : 10 < 14 ∧ 14 < 15 ∧ 15 < 26 ∧ 26 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 91 := by decide

theorem jrep_5_11 : 30030 / 6 + 30030 / 14 + 30030 / 15 + 30030 / 22 + 30030 / 26 + 30030 / 33 + 30030 / 35 + 30030 / 143 = 5 * (30030 / 11) := by decide
theorem jrep_5_11_distinct : 6 < 14 ∧ 14 < 15 ∧ 15 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 143 := by decide

theorem jrep_4_11 : 30030 / 10 + 30030 / 15 + 30030 / 21 + 30030 / 26 + 30030 / 33 + 30030 / 35 + 30030 / 39 + 30030 / 65 + 30030 / 91 = 4 * (30030 / 11) := by decide
theorem jrep_4_11_distinct : 10 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 91 := by decide

theorem jrep_11_21 : 2730 / 6 + 2730 / 10 + 2730 / 14 + 2730 / 15 + 2730 / 26 + 2730 / 35 + 2730 / 39 + 2730 / 65 + 2730 / 91 = 11 * (2730 / 21) := by decide
theorem jrep_11_21_distinct : 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 26 ∧ 26 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 91 := by decide

theorem jrep_6_13 : 2730 / 6 + 2730 / 10 + 2730 / 15 + 2730 / 21 + 2730 / 35 + 2730 / 39 + 2730 / 65 + 2730 / 91 = 6 * (2730 / 13) := by decide
theorem jrep_6_13_distinct : 6 < 10 ∧ 10 < 15 ∧ 15 < 21 ∧ 21 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 91 := by decide

theorem jrep_10_21 : 2730 / 6 + 2730 / 10 + 2730 / 14 + 2730 / 21 + 2730 / 26 + 2730 / 39 + 2730 / 65 + 2730 / 91 = 10 * (2730 / 21) := by decide
theorem jrep_10_21_distinct : 6 < 10 ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 26 ∧ 26 < 39 ∧ 39 < 65 ∧ 65 < 91 := by decide

theorem jrep_7_15 : 30030 / 10 + 30030 / 14 + 30030 / 15 + 30030 / 21 + 30030 / 22 + 30030 / 26 + 30030 / 33 + 30030 / 35 + 30030 / 55 + 30030 / 77 + 30030 / 143 = 7 * (30030 / 15) := by decide
theorem jrep_7_15_distinct : 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 55 ∧ 55 < 77 ∧ 77 < 143 := by decide

theorem jrep_8_15 : 30030 / 6 + 30030 / 14 + 30030 / 15 + 30030 / 21 + 30030 / 22 + 30030 / 26 + 30030 / 33 + 30030 / 35 + 30030 / 55 + 30030 / 77 + 30030 / 143 = 8 * (30030 / 15) := by decide
theorem jrep_8_15_distinct : 6 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 55 ∧ 55 < 77 ∧ 77 < 143 := by decide

theorem jrep_8_13 : 510510 / 6 + 510510 / 10 + 510510 / 14 + 510510 / 15 + 510510 / 22 + 510510 / 26 + 510510 / 34 + 510510 / 35 + 510510 / 51 + 510510 / 65 + 510510 / 77 + 510510 / 119 + 510510 / 143 + 510510 / 187 = 8 * (510510 / 13) := by decide
theorem jrep_8_13_distinct : 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 51 ∧ 51 < 65 ∧ 65 < 77 ∧ 77 < 119 ∧ 119 < 143 ∧ 143 < 187 := by decide

theorem jrep_7_13 : 510510 / 6 + 510510 / 14 + 510510 / 15 + 510510 / 21 + 510510 / 22 + 510510 / 34 + 510510 / 35 + 510510 / 39 + 510510 / 65 + 510510 / 77 + 510510 / 85 + 510510 / 143 + 510510 / 187 + 510510 / 221 = 7 * (510510 / 13) := by decide
theorem jrep_7_13_distinct : 6 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 34 ∧ 34 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 143 ∧ 143 < 187 ∧ 187 < 221 := by decide

theorem jrep_7_11 : 510510 / 6 + 510510 / 10 + 510510 / 14 + 510510 / 21 + 510510 / 22 + 510510 / 26 + 510510 / 33 + 510510 / 34 + 510510 / 35 + 510510 / 39 + 510510 / 55 + 510510 / 77 + 510510 / 85 + 510510 / 187 + 510510 / 221 = 7 * (510510 / 11) := by decide
theorem jrep_7_11_distinct : 6 < 10 ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 39 ∧ 39 < 55 ∧ 55 < 77 ∧ 77 < 85 ∧ 85 < 187 ∧ 187 < 221 := by decide

theorem jrep_9_14 : 9699690 / 6 + 9699690 / 10 + 9699690 / 15 + 9699690 / 21 + 9699690 / 26 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 51 + 9699690 / 55 + 9699690 / 57 + 9699690 / 65 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 187 = 9 * (9699690 / 14) := by decide
theorem jrep_9_14_distinct : 6 < 10 ∧ 10 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 187 := by decide

/-- **5/7** (19 terms): the complement cell of the round-1 board's 1/7, 2/7,
3/7, 4/7 — completing the n = 7 window, over D = 9699690. -/
theorem jrep_5_7 : 9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 15 + 9699690 / 21 + 9699690 / 26 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 51 + 9699690 / 55 + 9699690 / 57 + 9699690 / 65 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 187 = 5 * (9699690 / 7) := by decide
theorem jrep_5_7_distinct : 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 187 := by decide

theorem jrep_8_11 : 9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 15 + 9699690 / 21 + 9699690 / 26 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 51 + 9699690 / 55 + 9699690 / 57 + 9699690 / 65 + 9699690 / 77 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 187 = 8 * (9699690 / 11) := by decide
theorem jrep_8_11_distinct : 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 77 ∧ 77 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 187 := by decide

/-- **7/10** (21 terms) — with round 1's 1/2, 2/5, 3/10, 1/10 the n = 10
window completes except 9/10. -/
theorem jrep_7_10 : 9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 15 + 9699690 / 22 + 9699690 / 26 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 55 + 9699690 / 57 + 9699690 / 85 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 209 + 9699690 / 221 + 9699690 / 247 + 9699690 / 323 = 7 * (9699690 / 10) := by decide
theorem jrep_7_10_distinct : 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 55 ∧ 55 < 57 ∧ 57 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 209 ∧ 209 < 221 ∧ 221 < 247 ∧ 247 < 323 := by decide

theorem jrep_9_13 : 9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 21 + 9699690 / 22 + 9699690 / 26 + 9699690 / 33 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 51 + 9699690 / 57 + 9699690 / 77 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 143 + 9699690 / 187 + 9699690 / 209 + 9699690 / 247 + 9699690 / 323 = 9 * (9699690 / 13) := by decide
theorem jrep_9_13_distinct : 6 < 10 ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 57 ∧ 57 < 77 ∧ 77 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 187 ∧ 187 < 209 ∧ 209 < 247 ∧ 247 < 323 := by decide

theorem jrep_11_15 : 9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 15 + 9699690 / 21 + 9699690 / 22 + 9699690 / 26 + 9699690 / 33 + 9699690 / 35 + 9699690 / 38 + 9699690 / 51 + 9699690 / 57 + 9699690 / 77 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 143 + 9699690 / 187 + 9699690 / 209 + 9699690 / 247 + 9699690 / 323 = 11 * (9699690 / 15) := by decide
theorem jrep_11_15_distinct : 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 38 ∧ 38 < 51 ∧ 51 < 57 ∧ 57 < 77 ∧ 77 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 187 ∧ 187 < 209 ∧ 209 < 247 ∧ 247 < 323 := by decide

/-- **9/11** (28 terms, D = 223092870): with 1/11, 2/11, 4/11, 5/11,
6/11, 7/11, 8/11, 10/11 pending — the largest new cell, using the new
denominators 161 = 7·23 and 253 = 11·23. -/
theorem jrep_9_11 : 223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 26 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 57 + 223092870 / 65 + 223092870 / 77 + 223092870 / 85 + 223092870 / 95 + 223092870 / 115 + 223092870 / 133 + 223092870 / 161 + 223092870 / 209 + 223092870 / 247 + 223092870 / 253 + 223092870 / 299 + 223092870 / 323 + 223092870 / 391 = 9 * (223092870 / 11) := by decide
theorem jrep_9_11_distinct : 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 95 ∧ 95 < 115 ∧ 115 < 133 ∧ 133 < 161 ∧ 161 < 209 ∧ 209 < 247 ∧ 247 < 253 ∧ 253 < 299 ∧ 299 < 323 ∧ 323 < 391 := by decide

theorem jrep_11_13 : 223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 26 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 57 + 223092870 / 65 + 223092870 / 69 + 223092870 / 77 + 223092870 / 85 + 223092870 / 91 + 223092870 / 95 + 223092870 / 115 + 223092870 / 119 + 223092870 / 133 + 223092870 / 143 + 223092870 / 221 + 223092870 / 299 + 223092870 / 391 = 11 * (223092870 / 13) := by decide
theorem jrep_11_13_distinct : 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 69 ∧ 69 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 221 ∧ 221 < 299 ∧ 299 < 391 := by decide

theorem jrep_11_14 : 223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 22 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 57 + 223092870 / 65 + 223092870 / 69 + 223092870 / 77 + 223092870 / 85 + 223092870 / 91 + 223092870 / 95 + 223092870 / 115 + 223092870 / 119 + 223092870 / 133 + 223092870 / 143 + 223092870 / 221 + 223092870 / 299 + 223092870 / 391 = 11 * (223092870 / 14) := by decide
theorem jrep_11_14_distinct : 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 22 ∧ 22 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 69 ∧ 69 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 221 ∧ 221 < 299 ∧ 299 < 391 := by decide

theorem jrep_16_21 : 223092870 / 6 + 223092870 / 10 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 57 + 223092870 / 65 + 223092870 / 69 + 223092870 / 77 + 223092870 / 85 + 223092870 / 91 + 223092870 / 95 + 223092870 / 115 + 223092870 / 119 + 223092870 / 133 + 223092870 / 143 + 223092870 / 221 + 223092870 / 299 + 223092870 / 391 = 16 * (223092870 / 21) := by decide
theorem jrep_16_21_distinct : 6 < 10 ∧ 10 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 69 ∧ 69 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 221 ∧ 221 < 299 ∧ 299 < 391 := by decide

/-! ## §7 The juncture board. -/

/-- **THE #306 JUNCTURE BOARD**: the three p-adic cell laws (the invalid
side of the sweep — any term count), the window-mass flip (the juncture
numerics), and the sweep witness board (the valid side). -/
theorem e306j_juncture_board :
    (∀ (m n : Nat), 4 ∣ n → m % 2 = 1 → ∀ (l : List Nat),
      l.All (fun x => isSemiprimeD x) → ¬ (m * M2 l = n * sumDiv l (M2 l))) ∧
    (∀ (m n : Nat), 9 ∣ n → m % 3 ≠ 0 → ∀ (l : List Nat),
      l.All (fun x => isSemiprimeD x) → ¬ (m * M3 l = n * sumDiv l (M3 l))) ∧
    (∀ (m n : Nat), 25 ∣ n → m % 5 ≠ 0 → ∀ (l : List Nat),
      l.All (fun x => isSemiprimeD x) → ¬ (m * M5 l = n * sumDiv l (M5 l))) ∧
    (201123530 < 223092870) ∧ (6166988769 < 6469693230) ∧
    (200560490130 < 201097530280) ∧
    (231 / 21 + 231 / 33 + 231 / 77 = 231 / 11) ∧
    (3315 / 39 + 3315 / 51 + 3315 / 65 + 3315 / 85 + 3315 / 221 = 3315 / 13) ∧
    (30 / 6 + 30 / 10 = 4 * (30 / 15)) ∧
    (42 / 6 + 42 / 14 = 5 * (42 / 21)) ∧
    (21 < 33 ∧ 33 < 77) ∧
    isSemiprimeD 6 ∧ isSemiprimeD 161 ∧ isSemiprimeD 253 ∧ isSemiprimeD 391 :=
  ⟨no_rep_two_adic, no_rep_three_adic, no_rep_five_adic,
    mass_23_bound, mass_29_bound, mass_31_bound,
    jrep_1_11, jrep_1_13, jrep_4_15, jrep_5_21, jrep_1_11_distinct,
    semiprimeD_cert_6, semiprimeD_cert_161, semiprimeD_cert_253,
    semiprimeD_cert_391⟩

/-! ## §0b New prime certificates (the sweep's denominators reach 37). -/
theorem prime29 : isPrimeSmall 29 := by
  refine isPrimeSmall.of_bound 29 5 (by omega) (by decide) (by decide) ?_
  intro d h2d h5d
  rcases (show d = 2 ∨ d = 3 ∨ d = 4 ∨ d = 5 by omega) with h | h | h | h
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega

theorem prime31 : isPrimeSmall 31 := by
  refine isPrimeSmall.of_bound 31 5 (by omega) (by decide) (by decide) ?_
  intro d h2d h5d
  rcases (show d = 2 ∨ d = 3 ∨ d = 4 ∨ d = 5 by omega) with h | h | h | h
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega

theorem prime37 : isPrimeSmall 37 := by
  refine isPrimeSmall.of_bound 37 6 (by omega) (by decide) (by decide) ?_
  intro d h2d h6d
  rcases (show d = 2 ∨ d = 3 ∨ d = 4 ∨ d = 5 ∨ d = 6 by omega) with h | h | h | h | h
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega

/-! ## §0c New distinct-prime semiprime certificates (31). -/
theorem semiprimeD_cert_58 : isSemiprimeD 58 := ⟨2, 29, by omega, by omega, prime2, prime29, by decide⟩
theorem semiprimeD_cert_62 : isSemiprimeD 62 := ⟨2, 31, by omega, by omega, prime2, prime31, by decide⟩
theorem semiprimeD_cert_74 : isSemiprimeD 74 := ⟨2, 37, by omega, by omega, prime2, prime37, by decide⟩
theorem semiprimeD_cert_87 : isSemiprimeD 87 := ⟨3, 29, by omega, by omega, prime3, prime29, by decide⟩
theorem semiprimeD_cert_93 : isSemiprimeD 93 := ⟨3, 31, by omega, by omega, prime3, prime31, by decide⟩
theorem semiprimeD_cert_111 : isSemiprimeD 111 := ⟨3, 37, by omega, by omega, prime3, prime37, by decide⟩
theorem semiprimeD_cert_145 : isSemiprimeD 145 := ⟨5, 29, by omega, by omega, prime5, prime29, by decide⟩
theorem semiprimeD_cert_155 : isSemiprimeD 155 := ⟨5, 31, by omega, by omega, prime5, prime31, by decide⟩
theorem semiprimeD_cert_185 : isSemiprimeD 185 := ⟨5, 37, by omega, by omega, prime5, prime37, by decide⟩
theorem semiprimeD_cert_203 : isSemiprimeD 203 := ⟨7, 29, by omega, by omega, prime7, prime29, by decide⟩
theorem semiprimeD_cert_217 : isSemiprimeD 217 := ⟨7, 31, by omega, by omega, prime7, prime31, by decide⟩
theorem semiprimeD_cert_259 : isSemiprimeD 259 := ⟨7, 37, by omega, by omega, prime7, prime37, by decide⟩
theorem semiprimeD_cert_319 : isSemiprimeD 319 := ⟨11, 29, by omega, by omega, prime11, prime29, by decide⟩
theorem semiprimeD_cert_341 : isSemiprimeD 341 := ⟨11, 31, by omega, by omega, prime11, prime31, by decide⟩
theorem semiprimeD_cert_377 : isSemiprimeD 377 := ⟨13, 29, by omega, by omega, prime13, prime29, by decide⟩
theorem semiprimeD_cert_403 : isSemiprimeD 403 := ⟨13, 31, by omega, by omega, prime13, prime31, by decide⟩
theorem semiprimeD_cert_407 : isSemiprimeD 407 := ⟨11, 37, by omega, by omega, prime11, prime37, by decide⟩
theorem semiprimeD_cert_437 : isSemiprimeD 437 := ⟨19, 23, by omega, by omega, prime19, prime23, by decide⟩
theorem semiprimeD_cert_481 : isSemiprimeD 481 := ⟨13, 37, by omega, by omega, prime13, prime37, by decide⟩
theorem semiprimeD_cert_493 : isSemiprimeD 493 := ⟨17, 29, by omega, by omega, prime17, prime29, by decide⟩
theorem semiprimeD_cert_527 : isSemiprimeD 527 := ⟨17, 31, by omega, by omega, prime17, prime31, by decide⟩
theorem semiprimeD_cert_551 : isSemiprimeD 551 := ⟨19, 29, by omega, by omega, prime19, prime29, by decide⟩
theorem semiprimeD_cert_589 : isSemiprimeD 589 := ⟨19, 31, by omega, by omega, prime19, prime31, by decide⟩
theorem semiprimeD_cert_629 : isSemiprimeD 629 := ⟨17, 37, by omega, by omega, prime17, prime37, by decide⟩
theorem semiprimeD_cert_667 : isSemiprimeD 667 := ⟨23, 29, by omega, by omega, prime23, prime29, by decide⟩
theorem semiprimeD_cert_703 : isSemiprimeD 703 := ⟨19, 37, by omega, by omega, prime19, prime37, by decide⟩
theorem semiprimeD_cert_713 : isSemiprimeD 713 := ⟨23, 31, by omega, by omega, prime23, prime31, by decide⟩
theorem semiprimeD_cert_851 : isSemiprimeD 851 := ⟨23, 37, by omega, by omega, prime23, prime37, by decide⟩
theorem semiprimeD_cert_899 : isSemiprimeD 899 := ⟨29, 31, by omega, by omega, prime29, prime31, by decide⟩
theorem semiprimeD_cert_1073 : isSemiprimeD 1073 := ⟨29, 37, by omega, by omega, prime29, prime37, by decide⟩
theorem semiprimeD_cert_1147 : isSemiprimeD 1147 := ⟨31, 37, by omega, by omega, prime31, prime37, by decide⟩

/-! ## §4b THE INVALID BOARD: every non-squarefree cell n <= 30 killed
at ANY term count (the p-adic laws instantiated on every coprime m). -/
theorem invalid_n4 : ∀ (l : List Nat), l.All (fun x => isSemiprimeD x) →
    ¬ (1 * M2 l = 4 * sumDiv l (M2 l)) ∧ ¬ (3 * M2 l = 4 * sumDiv l (M2 l)) := by
  intro l hl
  exact ⟨no_rep_two_adic 1 4 ⟨1, rfl⟩ (by decide) l hl, no_rep_two_adic 3 4 ⟨1, rfl⟩ (by decide) l hl⟩

theorem invalid_n8 : ∀ (l : List Nat), l.All (fun x => isSemiprimeD x) →
    ¬ (1 * M2 l = 8 * sumDiv l (M2 l)) ∧ ¬ (3 * M2 l = 8 * sumDiv l (M2 l)) ∧ ¬ (5 * M2 l = 8 * sumDiv l (M2 l)) ∧ ¬ (7 * M2 l = 8 * sumDiv l (M2 l)) := by
  intro l hl
  exact ⟨no_rep_two_adic 1 8 ⟨2, rfl⟩ (by decide) l hl, no_rep_two_adic 3 8 ⟨2, rfl⟩ (by decide) l hl, no_rep_two_adic 5 8 ⟨2, rfl⟩ (by decide) l hl, no_rep_two_adic 7 8 ⟨2, rfl⟩ (by decide) l hl⟩

theorem invalid_n9 : ∀ (l : List Nat), l.All (fun x => isSemiprimeD x) →
    ¬ (1 * M3 l = 9 * sumDiv l (M3 l)) ∧ ¬ (2 * M3 l = 9 * sumDiv l (M3 l)) ∧ ¬ (4 * M3 l = 9 * sumDiv l (M3 l)) ∧ ¬ (5 * M3 l = 9 * sumDiv l (M3 l)) ∧ ¬ (7 * M3 l = 9 * sumDiv l (M3 l)) ∧ ¬ (8 * M3 l = 9 * sumDiv l (M3 l)) := by
  intro l hl
  exact ⟨no_rep_three_adic 1 9 ⟨1, rfl⟩ (by decide) l hl, no_rep_three_adic 2 9 ⟨1, rfl⟩ (by decide) l hl, no_rep_three_adic 4 9 ⟨1, rfl⟩ (by decide) l hl, no_rep_three_adic 5 9 ⟨1, rfl⟩ (by decide) l hl, no_rep_three_adic 7 9 ⟨1, rfl⟩ (by decide) l hl, no_rep_three_adic 8 9 ⟨1, rfl⟩ (by decide) l hl⟩

theorem invalid_n12 : ∀ (l : List Nat), l.All (fun x => isSemiprimeD x) →
    ¬ (1 * M2 l = 12 * sumDiv l (M2 l)) ∧ ¬ (5 * M2 l = 12 * sumDiv l (M2 l)) ∧ ¬ (7 * M2 l = 12 * sumDiv l (M2 l)) ∧ ¬ (11 * M2 l = 12 * sumDiv l (M2 l)) := by
  intro l hl
  exact ⟨no_rep_two_adic 1 12 ⟨3, rfl⟩ (by decide) l hl, no_rep_two_adic 5 12 ⟨3, rfl⟩ (by decide) l hl, no_rep_two_adic 7 12 ⟨3, rfl⟩ (by decide) l hl, no_rep_two_adic 11 12 ⟨3, rfl⟩ (by decide) l hl⟩

theorem invalid_n16 : ∀ (l : List Nat), l.All (fun x => isSemiprimeD x) →
    ¬ (1 * M2 l = 16 * sumDiv l (M2 l)) ∧ ¬ (3 * M2 l = 16 * sumDiv l (M2 l)) ∧ ¬ (5 * M2 l = 16 * sumDiv l (M2 l)) ∧ ¬ (7 * M2 l = 16 * sumDiv l (M2 l)) ∧ ¬ (9 * M2 l = 16 * sumDiv l (M2 l)) ∧ ¬ (11 * M2 l = 16 * sumDiv l (M2 l)) ∧ ¬ (13 * M2 l = 16 * sumDiv l (M2 l)) ∧ ¬ (15 * M2 l = 16 * sumDiv l (M2 l)) := by
  intro l hl
  exact ⟨no_rep_two_adic 1 16 ⟨4, rfl⟩ (by decide) l hl, no_rep_two_adic 3 16 ⟨4, rfl⟩ (by decide) l hl, no_rep_two_adic 5 16 ⟨4, rfl⟩ (by decide) l hl, no_rep_two_adic 7 16 ⟨4, rfl⟩ (by decide) l hl, no_rep_two_adic 9 16 ⟨4, rfl⟩ (by decide) l hl, no_rep_two_adic 11 16 ⟨4, rfl⟩ (by decide) l hl, no_rep_two_adic 13 16 ⟨4, rfl⟩ (by decide) l hl, no_rep_two_adic 15 16 ⟨4, rfl⟩ (by decide) l hl⟩

theorem invalid_n18 : ∀ (l : List Nat), l.All (fun x => isSemiprimeD x) →
    ¬ (1 * M3 l = 18 * sumDiv l (M3 l)) ∧ ¬ (5 * M3 l = 18 * sumDiv l (M3 l)) ∧ ¬ (7 * M3 l = 18 * sumDiv l (M3 l)) ∧ ¬ (11 * M3 l = 18 * sumDiv l (M3 l)) ∧ ¬ (13 * M3 l = 18 * sumDiv l (M3 l)) ∧ ¬ (17 * M3 l = 18 * sumDiv l (M3 l)) := by
  intro l hl
  exact ⟨no_rep_three_adic 1 18 ⟨2, rfl⟩ (by decide) l hl, no_rep_three_adic 5 18 ⟨2, rfl⟩ (by decide) l hl, no_rep_three_adic 7 18 ⟨2, rfl⟩ (by decide) l hl, no_rep_three_adic 11 18 ⟨2, rfl⟩ (by decide) l hl, no_rep_three_adic 13 18 ⟨2, rfl⟩ (by decide) l hl, no_rep_three_adic 17 18 ⟨2, rfl⟩ (by decide) l hl⟩

theorem invalid_n20 : ∀ (l : List Nat), l.All (fun x => isSemiprimeD x) →
    ¬ (1 * M2 l = 20 * sumDiv l (M2 l)) ∧ ¬ (3 * M2 l = 20 * sumDiv l (M2 l)) ∧ ¬ (7 * M2 l = 20 * sumDiv l (M2 l)) ∧ ¬ (9 * M2 l = 20 * sumDiv l (M2 l)) ∧ ¬ (11 * M2 l = 20 * sumDiv l (M2 l)) ∧ ¬ (13 * M2 l = 20 * sumDiv l (M2 l)) ∧ ¬ (17 * M2 l = 20 * sumDiv l (M2 l)) ∧ ¬ (19 * M2 l = 20 * sumDiv l (M2 l)) := by
  intro l hl
  exact ⟨no_rep_two_adic 1 20 ⟨5, rfl⟩ (by decide) l hl, no_rep_two_adic 3 20 ⟨5, rfl⟩ (by decide) l hl, no_rep_two_adic 7 20 ⟨5, rfl⟩ (by decide) l hl, no_rep_two_adic 9 20 ⟨5, rfl⟩ (by decide) l hl, no_rep_two_adic 11 20 ⟨5, rfl⟩ (by decide) l hl, no_rep_two_adic 13 20 ⟨5, rfl⟩ (by decide) l hl, no_rep_two_adic 17 20 ⟨5, rfl⟩ (by decide) l hl, no_rep_two_adic 19 20 ⟨5, rfl⟩ (by decide) l hl⟩

theorem invalid_n24 : ∀ (l : List Nat), l.All (fun x => isSemiprimeD x) →
    ¬ (1 * M2 l = 24 * sumDiv l (M2 l)) ∧ ¬ (5 * M2 l = 24 * sumDiv l (M2 l)) ∧ ¬ (7 * M2 l = 24 * sumDiv l (M2 l)) ∧ ¬ (11 * M2 l = 24 * sumDiv l (M2 l)) ∧ ¬ (13 * M2 l = 24 * sumDiv l (M2 l)) ∧ ¬ (17 * M2 l = 24 * sumDiv l (M2 l)) ∧ ¬ (19 * M2 l = 24 * sumDiv l (M2 l)) ∧ ¬ (23 * M2 l = 24 * sumDiv l (M2 l)) := by
  intro l hl
  exact ⟨no_rep_two_adic 1 24 ⟨6, rfl⟩ (by decide) l hl, no_rep_two_adic 5 24 ⟨6, rfl⟩ (by decide) l hl, no_rep_two_adic 7 24 ⟨6, rfl⟩ (by decide) l hl, no_rep_two_adic 11 24 ⟨6, rfl⟩ (by decide) l hl, no_rep_two_adic 13 24 ⟨6, rfl⟩ (by decide) l hl, no_rep_two_adic 17 24 ⟨6, rfl⟩ (by decide) l hl, no_rep_two_adic 19 24 ⟨6, rfl⟩ (by decide) l hl, no_rep_two_adic 23 24 ⟨6, rfl⟩ (by decide) l hl⟩

theorem invalid_n25 : ∀ (l : List Nat), l.All (fun x => isSemiprimeD x) →
    ¬ (1 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (2 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (3 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (4 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (6 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (7 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (8 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (9 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (11 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (12 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (13 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (14 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (16 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (17 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (18 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (19 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (21 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (22 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (23 * M5 l = 25 * sumDiv l (M5 l)) ∧ ¬ (24 * M5 l = 25 * sumDiv l (M5 l)) := by
  intro l hl
  exact ⟨no_rep_five_adic 1 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 2 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 3 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 4 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 6 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 7 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 8 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 9 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 11 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 12 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 13 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 14 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 16 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 17 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 18 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 19 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 21 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 22 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 23 25 ⟨1, rfl⟩ (by decide) l hl, no_rep_five_adic 24 25 ⟨1, rfl⟩ (by decide) l hl⟩

theorem invalid_n27 : ∀ (l : List Nat), l.All (fun x => isSemiprimeD x) →
    ¬ (1 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (2 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (4 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (5 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (7 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (8 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (10 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (11 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (13 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (14 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (16 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (17 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (19 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (20 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (22 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (23 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (25 * M3 l = 27 * sumDiv l (M3 l)) ∧ ¬ (26 * M3 l = 27 * sumDiv l (M3 l)) := by
  intro l hl
  exact ⟨no_rep_three_adic 1 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 2 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 4 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 5 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 7 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 8 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 10 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 11 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 13 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 14 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 16 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 17 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 19 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 20 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 22 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 23 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 25 27 ⟨3, rfl⟩ (by decide) l hl, no_rep_three_adic 26 27 ⟨3, rfl⟩ (by decide) l hl⟩

theorem invalid_n28 : ∀ (l : List Nat), l.All (fun x => isSemiprimeD x) →
    ¬ (1 * M2 l = 28 * sumDiv l (M2 l)) ∧ ¬ (3 * M2 l = 28 * sumDiv l (M2 l)) ∧ ¬ (5 * M2 l = 28 * sumDiv l (M2 l)) ∧ ¬ (9 * M2 l = 28 * sumDiv l (M2 l)) ∧ ¬ (11 * M2 l = 28 * sumDiv l (M2 l)) ∧ ¬ (13 * M2 l = 28 * sumDiv l (M2 l)) ∧ ¬ (15 * M2 l = 28 * sumDiv l (M2 l)) ∧ ¬ (17 * M2 l = 28 * sumDiv l (M2 l)) ∧ ¬ (19 * M2 l = 28 * sumDiv l (M2 l)) ∧ ¬ (23 * M2 l = 28 * sumDiv l (M2 l)) ∧ ¬ (25 * M2 l = 28 * sumDiv l (M2 l)) ∧ ¬ (27 * M2 l = 28 * sumDiv l (M2 l)) := by
  intro l hl
  exact ⟨no_rep_two_adic 1 28 ⟨7, rfl⟩ (by decide) l hl, no_rep_two_adic 3 28 ⟨7, rfl⟩ (by decide) l hl, no_rep_two_adic 5 28 ⟨7, rfl⟩ (by decide) l hl, no_rep_two_adic 9 28 ⟨7, rfl⟩ (by decide) l hl, no_rep_two_adic 11 28 ⟨7, rfl⟩ (by decide) l hl, no_rep_two_adic 13 28 ⟨7, rfl⟩ (by decide) l hl, no_rep_two_adic 15 28 ⟨7, rfl⟩ (by decide) l hl, no_rep_two_adic 17 28 ⟨7, rfl⟩ (by decide) l hl, no_rep_two_adic 19 28 ⟨7, rfl⟩ (by decide) l hl, no_rep_two_adic 23 28 ⟨7, rfl⟩ (by decide) l hl, no_rep_two_adic 25 28 ⟨7, rfl⟩ (by decide) l hl, no_rep_two_adic 27 28 ⟨7, rfl⟩ (by decide) l hl⟩

theorem e306j_invalid_board : invalid_n4 ∧ invalid_n8 ∧ invalid_n9 ∧ invalid_n12 ∧ invalid_n16 ∧ invalid_n18 ∧ invalid_n20 ∧ invalid_n24 ∧ invalid_n25 ∧ invalid_n27 ∧ invalid_n28 :=
  ⟨invalid_n4, invalid_n8, invalid_n9, invalid_n12, invalid_n16, invalid_n18, invalid_n20, invalid_n24, invalid_n25, invalid_n27, invalid_n28⟩

/-! ## §6b THE VALID BOARD: one decide theorem per squarefree n <= 30,
carrying the identity + strict-distinctness of EVERY coprime cell's
witness (the complete 181-cell witness table, decide-certified). -/
theorem valid_n2 : (2730 / 6 + 2730 / 10 + 2730 / 15 + 2730 / 21 + 2730 / 26 + 2730 / 35 + 2730 / 39 + 2730 / 65 + 2730 / 91 = 2730 / 2 ∧ 6 < 10 ∧ 10 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 91) := by
  decide

theorem valid_n3 : (30 / 6 + 30 / 10 + 30 / 15 = 30 / 3 ∧ 6 < 10 ∧ 10 < 15) ∧ (9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 21 + 9699690 / 22 + 9699690 / 26 + 9699690 / 33 + 9699690 / 35 + 9699690 / 38 + 9699690 / 51 + 9699690 / 57 + 9699690 / 77 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 143 + 9699690 / 187 + 9699690 / 209 + 9699690 / 247 + 9699690 / 323 = 2 * (9699690 / 3) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 38 ∧ 38 < 51 ∧ 51 < 57 ∧ 57 < 77 ∧ 77 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 187 ∧ 187 < 209 ∧ 209 < 247 ∧ 247 < 323) := by
  decide

theorem valid_n5 : (70 / 10 + 70 / 14 + 70 / 35 = 70 / 5 ∧ 10 < 14 ∧ 14 < 35) ∧ (30030 / 10 + 30030 / 14 + 30030 / 21 + 30030 / 22 + 30030 / 26 + 30030 / 33 + 30030 / 35 + 30030 / 55 + 30030 / 77 + 30030 / 143 = 2 * (30030 / 5) ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 55 ∧ 55 < 77 ∧ 77 < 143) ∧ (510510 / 6 + 510510 / 10 + 510510 / 14 + 510510 / 15 + 510510 / 22 + 510510 / 26 + 510510 / 34 + 510510 / 35 + 510510 / 51 + 510510 / 77 + 510510 / 119 + 510510 / 143 + 510510 / 187 = 3 * (510510 / 5) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 51 ∧ 51 < 77 ∧ 77 < 119 ∧ 119 < 143 ∧ 143 < 187) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 26 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 69 + 223092870 / 77 + 223092870 / 85 + 223092870 / 115 + 223092870 / 143 + 223092870 / 299 + 223092870 / 323 + 223092870 / 391 = 4 * (223092870 / 5) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 69 ∧ 69 < 77 ∧ 77 < 85 ∧ 85 < 115 ∧ 115 < 143 ∧ 143 < 299 ∧ 299 < 323 ∧ 323 < 391) := by
  decide

theorem valid_n6 : (6 / 6 = 6 / 6) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 57 + 223092870 / 65 + 223092870 / 69 + 223092870 / 77 + 223092870 / 85 + 223092870 / 91 + 223092870 / 95 + 223092870 / 115 + 223092870 / 119 + 223092870 / 133 + 223092870 / 143 + 223092870 / 221 + 223092870 / 299 + 223092870 / 391 = 5 * (223092870 / 6) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 69 ∧ 69 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 221 ∧ 221 < 299 ∧ 299 < 391) := by
  decide

theorem valid_n7 : (105 / 15 + 105 / 21 + 105 / 35 = 105 / 7 ∧ 15 < 21 ∧ 21 < 35) ∧ (42 / 6 + 42 / 14 + 42 / 21 = 2 * (42 / 7) ∧ 6 < 14 ∧ 14 < 21) ∧ (2730 / 6 + 2730 / 10 + 2730 / 14 + 2730 / 26 + 2730 / 39 + 2730 / 65 + 2730 / 91 = 3 * (2730 / 7) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 26 ∧ 26 < 39 ∧ 39 < 65 ∧ 65 < 91) ∧ (2730 / 6 + 2730 / 10 + 2730 / 14 + 2730 / 15 + 2730 / 21 + 2730 / 26 + 2730 / 35 + 2730 / 39 + 2730 / 65 + 2730 / 91 = 4 * (2730 / 7) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 91) ∧ (9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 15 + 9699690 / 21 + 9699690 / 26 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 51 + 9699690 / 55 + 9699690 / 57 + 9699690 / 65 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 187 = 5 * (9699690 / 7) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 187) ∧ (6469693230 / 6 + 6469693230 / 10 + 6469693230 / 14 + 6469693230 / 15 + 6469693230 / 21 + 6469693230 / 22 + 6469693230 / 26 + 6469693230 / 33 + 6469693230 / 35 + 6469693230 / 38 + 6469693230 / 39 + 6469693230 / 46 + 6469693230 / 51 + 6469693230 / 55 + 6469693230 / 57 + 6469693230 / 58 + 6469693230 / 65 + 6469693230 / 69 + 6469693230 / 85 + 6469693230 / 87 + 6469693230 / 95 + 6469693230 / 115 + 6469693230 / 119 + 6469693230 / 133 + 6469693230 / 187 + 6469693230 / 247 + 6469693230 / 253 + 6469693230 / 299 + 6469693230 / 323 + 6469693230 / 437 + 6469693230 / 493 + 6469693230 / 551 + 6469693230 / 667 = 6 * (6469693230 / 7) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 65 ∧ 65 < 69 ∧ 69 < 85 ∧ 85 < 87 ∧ 87 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 187 ∧ 187 < 247 ∧ 247 < 253 ∧ 253 < 299 ∧ 299 < 323 ∧ 323 < 437 ∧ 437 < 493 ∧ 493 < 551 ∧ 551 < 667) := by
  decide

theorem valid_n10 : (10 / 10 = 10 / 10) ∧ (30030 / 10 + 30030 / 21 + 30030 / 22 + 30030 / 26 + 30030 / 33 + 30030 / 55 + 30030 / 77 + 30030 / 143 = 3 * (30030 / 10) ∧ 10 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 55 ∧ 55 < 77 ∧ 77 < 143) ∧ (9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 15 + 9699690 / 22 + 9699690 / 26 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 55 + 9699690 / 57 + 9699690 / 85 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 209 + 9699690 / 221 + 9699690 / 247 + 9699690 / 323 = 7 * (9699690 / 10) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 55 ∧ 55 < 57 ∧ 57 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 209 ∧ 209 < 221 ∧ 221 < 247 ∧ 247 < 323) ∧ (200560490130 / 6 + 200560490130 / 10 + 200560490130 / 14 + 200560490130 / 15 + 200560490130 / 21 + 200560490130 / 22 + 200560490130 / 26 + 200560490130 / 33 + 200560490130 / 34 + 200560490130 / 35 + 200560490130 / 38 + 200560490130 / 39 + 200560490130 / 46 + 200560490130 / 51 + 200560490130 / 55 + 200560490130 / 62 + 200560490130 / 65 + 200560490130 / 77 + 200560490130 / 87 + 200560490130 / 91 + 200560490130 / 95 + 200560490130 / 115 + 200560490130 / 119 + 200560490130 / 143 + 200560490130 / 145 + 200560490130 / 155 + 200560490130 / 161 + 200560490130 / 187 + 200560490130 / 203 + 200560490130 / 217 + 200560490130 / 221 + 200560490130 / 247 + 200560490130 / 253 + 200560490130 / 299 + 200560490130 / 319 + 200560490130 / 391 + 200560490130 / 403 + 200560490130 / 493 + 200560490130 / 551 = 9 * (200560490130 / 10) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 62 ∧ 62 < 65 ∧ 65 < 77 ∧ 77 < 87 ∧ 87 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 143 ∧ 143 < 145 ∧ 145 < 155 ∧ 155 < 161 ∧ 161 < 187 ∧ 187 < 203 ∧ 203 < 217 ∧ 217 < 221 ∧ 221 < 247 ∧ 247 < 253 ∧ 253 < 299 ∧ 299 < 319 ∧ 319 < 391 ∧ 391 < 403 ∧ 403 < 493 ∧ 493 < 551) := by
  decide

theorem valid_n11 : (231 / 21 + 231 / 33 + 231 / 77 = 231 / 11 ∧ 21 < 33 ∧ 33 < 77) ∧ (6006 / 21 + 6006 / 22 + 6006 / 26 + 6006 / 33 + 6006 / 77 + 6006 / 143 = 2 * (6006 / 11) ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 77 ∧ 77 < 143) ∧ (462 / 6 + 462 / 21 + 462 / 22 + 462 / 77 = 3 * (462 / 11) ∧ 6 < 21 ∧ 21 < 22 ∧ 22 < 77) ∧ (30030 / 10 + 30030 / 15 + 30030 / 21 + 30030 / 26 + 30030 / 33 + 30030 / 35 + 30030 / 39 + 30030 / 65 + 30030 / 91 = 4 * (30030 / 11) ∧ 10 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 91) ∧ (30030 / 6 + 30030 / 14 + 30030 / 15 + 30030 / 22 + 30030 / 26 + 30030 / 33 + 30030 / 35 + 30030 / 143 = 5 * (30030 / 11) ∧ 6 < 14 ∧ 14 < 15 ∧ 15 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 143) ∧ (30030 / 6 + 30030 / 10 + 30030 / 15 + 30030 / 21 + 30030 / 22 + 30030 / 26 + 30030 / 35 + 30030 / 39 + 30030 / 65 + 30030 / 91 = 6 * (30030 / 11) ∧ 6 < 10 ∧ 10 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 91) ∧ (510510 / 6 + 510510 / 10 + 510510 / 14 + 510510 / 21 + 510510 / 22 + 510510 / 26 + 510510 / 33 + 510510 / 34 + 510510 / 35 + 510510 / 39 + 510510 / 55 + 510510 / 77 + 510510 / 85 + 510510 / 187 + 510510 / 221 = 7 * (510510 / 11) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 39 ∧ 39 < 55 ∧ 55 < 77 ∧ 77 < 85 ∧ 85 < 187 ∧ 187 < 221) ∧ (9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 15 + 9699690 / 21 + 9699690 / 26 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 51 + 9699690 / 55 + 9699690 / 57 + 9699690 / 65 + 9699690 / 77 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 187 = 8 * (9699690 / 11) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 77 ∧ 77 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 187) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 26 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 57 + 223092870 / 65 + 223092870 / 77 + 223092870 / 85 + 223092870 / 95 + 223092870 / 115 + 223092870 / 133 + 223092870 / 161 + 223092870 / 209 + 223092870 / 247 + 223092870 / 253 + 223092870 / 299 + 223092870 / 323 + 223092870 / 391 = 9 * (223092870 / 11) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 95 ∧ 95 < 115 ∧ 115 < 133 ∧ 133 < 161 ∧ 161 < 209 ∧ 209 < 247 ∧ 247 < 253 ∧ 253 < 299 ∧ 299 < 323 ∧ 323 < 391) ∧ (200560490130 / 6 + 200560490130 / 10 + 200560490130 / 14 + 200560490130 / 15 + 200560490130 / 21 + 200560490130 / 22 + 200560490130 / 26 + 200560490130 / 33 + 200560490130 / 34 + 200560490130 / 35 + 200560490130 / 38 + 200560490130 / 39 + 200560490130 / 46 + 200560490130 / 55 + 200560490130 / 57 + 200560490130 / 58 + 200560490130 / 62 + 200560490130 / 65 + 200560490130 / 85 + 200560490130 / 91 + 200560490130 / 95 + 200560490130 / 115 + 200560490130 / 119 + 200560490130 / 133 + 200560490130 / 143 + 200560490130 / 145 + 200560490130 / 155 + 200560490130 / 161 + 200560490130 / 187 + 200560490130 / 209 + 200560490130 / 217 + 200560490130 / 221 + 200560490130 / 247 + 200560490130 / 253 + 200560490130 / 299 + 200560490130 / 319 + 200560490130 / 323 + 200560490130 / 391 + 200560490130 / 403 = 10 * (200560490130 / 11) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 62 ∧ 62 < 65 ∧ 65 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 145 ∧ 145 < 155 ∧ 155 < 161 ∧ 161 < 187 ∧ 187 < 209 ∧ 209 < 217 ∧ 217 < 221 ∧ 221 < 247 ∧ 247 < 253 ∧ 253 < 299 ∧ 299 < 319 ∧ 319 < 323 ∧ 323 < 391 ∧ 391 < 403) := by
  decide

theorem valid_n13 : (3315 / 39 + 3315 / 51 + 3315 / 65 + 3315 / 85 + 3315 / 221 = 3315 / 13 ∧ 39 < 51 ∧ 51 < 65 ∧ 65 < 85 ∧ 85 < 221) ∧ (130 / 10 + 130 / 26 + 130 / 65 = 2 * (130 / 13) ∧ 10 < 26 ∧ 26 < 65) ∧ (78 / 6 + 78 / 26 + 78 / 39 = 3 * (78 / 13) ∧ 6 < 26 ∧ 26 < 39) ∧ (390 / 6 + 390 / 10 + 390 / 39 + 390 / 65 = 4 * (390 / 13) ∧ 6 < 10 ∧ 10 < 39 ∧ 39 < 65) ∧ (2730 / 6 + 2730 / 15 + 2730 / 21 + 2730 / 26 + 2730 / 35 + 2730 / 39 + 2730 / 91 = 5 * (2730 / 13) ∧ 6 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 35 ∧ 35 < 39 ∧ 39 < 91) ∧ (2730 / 6 + 2730 / 10 + 2730 / 15 + 2730 / 21 + 2730 / 35 + 2730 / 39 + 2730 / 65 + 2730 / 91 = 6 * (2730 / 13) ∧ 6 < 10 ∧ 10 < 15 ∧ 15 < 21 ∧ 21 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 91) ∧ (510510 / 6 + 510510 / 14 + 510510 / 15 + 510510 / 21 + 510510 / 22 + 510510 / 34 + 510510 / 35 + 510510 / 39 + 510510 / 65 + 510510 / 77 + 510510 / 85 + 510510 / 143 + 510510 / 187 + 510510 / 221 = 7 * (510510 / 13) ∧ 6 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 34 ∧ 34 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 143 ∧ 143 < 187 ∧ 187 < 221) ∧ (510510 / 6 + 510510 / 10 + 510510 / 14 + 510510 / 15 + 510510 / 22 + 510510 / 26 + 510510 / 34 + 510510 / 35 + 510510 / 51 + 510510 / 65 + 510510 / 77 + 510510 / 119 + 510510 / 143 + 510510 / 187 = 8 * (510510 / 13) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 51 ∧ 51 < 65 ∧ 65 < 77 ∧ 77 < 119 ∧ 119 < 143 ∧ 143 < 187) ∧ (9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 21 + 9699690 / 22 + 9699690 / 26 + 9699690 / 33 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 51 + 9699690 / 57 + 9699690 / 77 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 143 + 9699690 / 187 + 9699690 / 209 + 9699690 / 247 + 9699690 / 323 = 9 * (9699690 / 13) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 57 ∧ 57 < 77 ∧ 77 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 187 ∧ 187 < 209 ∧ 209 < 247 ∧ 247 < 323) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 26 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 55 + 223092870 / 65 + 223092870 / 85 + 223092870 / 95 + 223092870 / 115 + 223092870 / 119 + 223092870 / 161 + 223092870 / 209 + 223092870 / 221 + 223092870 / 247 + 223092870 / 299 + 223092870 / 323 + 223092870 / 437 = 10 * (223092870 / 13) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 55 ∧ 55 < 65 ∧ 65 < 85 ∧ 85 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 161 ∧ 161 < 209 ∧ 209 < 221 ∧ 221 < 247 ∧ 247 < 299 ∧ 299 < 323 ∧ 323 < 437) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 26 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 57 + 223092870 / 65 + 223092870 / 69 + 223092870 / 77 + 223092870 / 85 + 223092870 / 91 + 223092870 / 95 + 223092870 / 115 + 223092870 / 119 + 223092870 / 133 + 223092870 / 143 + 223092870 / 221 + 223092870 / 299 + 223092870 / 391 = 11 * (223092870 / 13) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 69 ∧ 69 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 221 ∧ 221 < 299 ∧ 299 < 391) ∧ (200560490130 / 6 + 200560490130 / 10 + 200560490130 / 14 + 200560490130 / 15 + 200560490130 / 21 + 200560490130 / 22 + 200560490130 / 26 + 200560490130 / 33 + 200560490130 / 34 + 200560490130 / 35 + 200560490130 / 38 + 200560490130 / 39 + 200560490130 / 46 + 200560490130 / 55 + 200560490130 / 57 + 200560490130 / 58 + 200560490130 / 62 + 200560490130 / 65 + 200560490130 / 69 + 200560490130 / 77 + 200560490130 / 85 + 200560490130 / 91 + 200560490130 / 93 + 200560490130 / 95 + 200560490130 / 115 + 200560490130 / 119 + 200560490130 / 133 + 200560490130 / 145 + 200560490130 / 155 + 200560490130 / 187 + 200560490130 / 209 + 200560490130 / 221 + 200560490130 / 247 + 200560490130 / 299 + 200560490130 / 319 + 200560490130 / 323 + 200560490130 / 391 = 12 * (200560490130 / 13) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 62 ∧ 62 < 65 ∧ 65 < 69 ∧ 69 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 93 ∧ 93 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 145 ∧ 145 < 155 ∧ 155 < 187 ∧ 187 < 209 ∧ 209 < 221 ∧ 221 < 247 ∧ 247 < 299 ∧ 299 < 319 ∧ 319 < 323 ∧ 323 < 391) := by
  decide

theorem valid_n14 : (14 / 14 = 14 / 14) ∧ (42 / 6 + 42 / 21 = 3 * (42 / 14) ∧ 6 < 21) ∧ (2730 / 10 + 2730 / 14 + 2730 / 15 + 2730 / 26 + 2730 / 35 + 2730 / 39 + 2730 / 65 + 2730 / 91 = 5 * (2730 / 14) ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 26 ∧ 26 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 91) ∧ (9699690 / 6 + 9699690 / 10 + 9699690 / 15 + 9699690 / 21 + 9699690 / 26 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 51 + 9699690 / 55 + 9699690 / 57 + 9699690 / 65 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 187 = 9 * (9699690 / 14) ∧ 6 < 10 ∧ 10 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 187) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 22 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 57 + 223092870 / 65 + 223092870 / 69 + 223092870 / 77 + 223092870 / 85 + 223092870 / 91 + 223092870 / 95 + 223092870 / 115 + 223092870 / 119 + 223092870 / 133 + 223092870 / 143 + 223092870 / 221 + 223092870 / 299 + 223092870 / 391 = 11 * (223092870 / 14) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 22 ∧ 22 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 69 ∧ 69 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 221 ∧ 221 < 299 ∧ 299 < 391) ∧ (200560490130 / 6 + 200560490130 / 10 + 200560490130 / 14 + 200560490130 / 15 + 200560490130 / 21 + 200560490130 / 22 + 200560490130 / 26 + 200560490130 / 33 + 200560490130 / 34 + 200560490130 / 35 + 200560490130 / 38 + 200560490130 / 39 + 200560490130 / 46 + 200560490130 / 51 + 200560490130 / 55 + 200560490130 / 57 + 200560490130 / 58 + 200560490130 / 65 + 200560490130 / 77 + 200560490130 / 85 + 200560490130 / 91 + 200560490130 / 93 + 200560490130 / 95 + 200560490130 / 115 + 200560490130 / 119 + 200560490130 / 133 + 200560490130 / 143 + 200560490130 / 145 + 200560490130 / 155 + 200560490130 / 161 + 200560490130 / 203 + 200560490130 / 217 + 200560490130 / 221 + 200560490130 / 247 + 200560490130 / 299 + 200560490130 / 323 + 200560490130 / 403 + 200560490130 / 437 + 200560490130 / 527 + 200560490130 / 551 + 200560490130 / 899 = 13 * (200560490130 / 14) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 93 ∧ 93 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 145 ∧ 145 < 155 ∧ 155 < 161 ∧ 161 < 203 ∧ 203 < 217 ∧ 217 < 221 ∧ 221 < 247 ∧ 247 < 299 ∧ 299 < 323 ∧ 323 < 403 ∧ 403 < 437 ∧ 437 < 527 ∧ 527 < 551 ∧ 551 < 899) := by
  decide

theorem valid_n15 : (15 / 15 = 15 / 15) ∧ (72930 / 26 + 72930 / 34 + 72930 / 39 + 72930 / 55 + 72930 / 85 + 72930 / 187 + 72930 / 221 = 2 * (72930 / 15) ∧ 26 < 34 ∧ 34 < 39 ∧ 39 < 55 ∧ 55 < 85 ∧ 85 < 187 ∧ 187 < 221) ∧ (30 / 6 + 30 / 10 = 4 * (30 / 15) ∧ 6 < 10) ∧ (30030 / 10 + 30030 / 14 + 30030 / 15 + 30030 / 21 + 30030 / 22 + 30030 / 26 + 30030 / 33 + 30030 / 35 + 30030 / 55 + 30030 / 77 + 30030 / 143 = 7 * (30030 / 15) ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 55 ∧ 55 < 77 ∧ 77 < 143) ∧ (30030 / 6 + 30030 / 14 + 30030 / 15 + 30030 / 21 + 30030 / 22 + 30030 / 26 + 30030 / 33 + 30030 / 35 + 30030 / 55 + 30030 / 77 + 30030 / 143 = 8 * (30030 / 15) ∧ 6 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 55 ∧ 55 < 77 ∧ 77 < 143) ∧ (9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 15 + 9699690 / 21 + 9699690 / 22 + 9699690 / 26 + 9699690 / 33 + 9699690 / 35 + 9699690 / 38 + 9699690 / 51 + 9699690 / 57 + 9699690 / 77 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 143 + 9699690 / 187 + 9699690 / 209 + 9699690 / 247 + 9699690 / 323 = 11 * (9699690 / 15) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 38 ∧ 38 < 51 ∧ 51 < 57 ∧ 57 < 77 ∧ 77 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 187 ∧ 187 < 209 ∧ 209 < 247 ∧ 247 < 323) ∧ (6915878970 / 6 + 6915878970 / 10 + 6915878970 / 14 + 6915878970 / 15 + 6915878970 / 21 + 6915878970 / 22 + 6915878970 / 26 + 6915878970 / 33 + 6915878970 / 34 + 6915878970 / 35 + 6915878970 / 38 + 6915878970 / 39 + 6915878970 / 55 + 6915878970 / 57 + 6915878970 / 62 + 6915878970 / 65 + 6915878970 / 69 + 6915878970 / 85 + 6915878970 / 91 + 6915878970 / 95 + 6915878970 / 115 + 6915878970 / 119 + 6915878970 / 133 + 6915878970 / 143 + 6915878970 / 155 + 6915878970 / 161 + 6915878970 / 209 + 6915878970 / 217 + 6915878970 / 221 + 6915878970 / 247 + 6915878970 / 253 + 6915878970 / 299 + 6915878970 / 323 + 6915878970 / 403 = 13 * (6915878970 / 15) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 55 ∧ 55 < 57 ∧ 57 < 62 ∧ 62 < 65 ∧ 65 < 69 ∧ 69 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 155 ∧ 155 < 161 ∧ 161 < 209 ∧ 209 < 217 ∧ 217 < 221 ∧ 221 < 247 ∧ 247 < 253 ∧ 253 < 299 ∧ 299 < 323 ∧ 323 < 403) ∧ (7420738134810 / 6 + 7420738134810 / 10 + 7420738134810 / 14 + 7420738134810 / 15 + 7420738134810 / 21 + 7420738134810 / 22 + 7420738134810 / 26 + 7420738134810 / 33 + 7420738134810 / 35 + 7420738134810 / 38 + 7420738134810 / 39 + 7420738134810 / 46 + 7420738134810 / 51 + 7420738134810 / 57 + 7420738134810 / 58 + 7420738134810 / 62 + 7420738134810 / 65 + 7420738134810 / 69 + 7420738134810 / 74 + 7420738134810 / 77 + 7420738134810 / 85 + 7420738134810 / 87 + 7420738134810 / 91 + 7420738134810 / 95 + 7420738134810 / 111 + 7420738134810 / 119 + 7420738134810 / 133 + 7420738134810 / 143 + 7420738134810 / 155 + 7420738134810 / 161 + 7420738134810 / 187 + 7420738134810 / 203 + 7420738134810 / 209 + 7420738134810 / 217 + 7420738134810 / 221 + 7420738134810 / 247 + 7420738134810 / 259 + 7420738134810 / 299 + 7420738134810 / 319 + 7420738134810 / 323 + 7420738134810 / 403 + 7420738134810 / 407 + 7420738134810 / 629 = 14 * (7420738134810 / 15) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 57 ∧ 57 < 58 ∧ 58 < 62 ∧ 62 < 65 ∧ 65 < 69 ∧ 69 < 74 ∧ 74 < 77 ∧ 77 < 85 ∧ 85 < 87 ∧ 87 < 91 ∧ 91 < 95 ∧ 95 < 111 ∧ 111 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 155 ∧ 155 < 161 ∧ 161 < 187 ∧ 187 < 203 ∧ 203 < 209 ∧ 209 < 217 ∧ 217 < 221 ∧ 221 < 247 ∧ 247 < 259 ∧ 259 < 299 ∧ 299 < 319 ∧ 319 < 323 ∧ 323 < 403 ∧ 403 < 407 ∧ 407 < 629) := by
  decide

theorem valid_n17 : (646 / 34 + 646 / 38 + 646 / 323 = 646 / 17 ∧ 34 < 38 ∧ 38 < 323) ∧ (34034 / 22 + 34034 / 26 + 34034 / 77 + 34034 / 119 + 34034 / 143 + 34034 / 187 = 2 * (34034 / 17) ∧ 22 < 26 ∧ 26 < 77 ∧ 77 < 119 ∧ 119 < 143 ∧ 143 < 187) ∧ (714 / 14 + 714 / 21 + 714 / 34 + 714 / 51 + 714 / 119 = 3 * (714 / 17) ∧ 14 < 21 ∧ 21 < 34 ∧ 34 < 51 ∧ 51 < 119) ∧ (1326 / 6 + 1326 / 26 + 1326 / 39 + 1326 / 221 = 4 * (1326 / 17) ∧ 6 < 26 ∧ 26 < 39 ∧ 39 < 221) ∧ (714 / 6 + 714 / 14 + 714 / 21 + 714 / 119 = 5 * (714 / 17) ∧ 6 < 14 ∧ 14 < 21 ∧ 21 < 119) ∧ (510 / 6 + 510 / 10 + 510 / 15 + 510 / 51 = 6 * (510 / 17) ∧ 6 < 10 ∧ 10 < 15 ∧ 15 < 51) ∧ (510510 / 10 + 510510 / 14 + 510510 / 21 + 510510 / 22 + 510510 / 26 + 510510 / 33 + 510510 / 35 + 510510 / 55 + 510510 / 77 + 510510 / 85 + 510510 / 143 = 7 * (510510 / 17) ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 55 ∧ 55 < 77 ∧ 77 < 85 ∧ 85 < 143) ∧ (510510 / 6 + 510510 / 14 + 510510 / 15 + 510510 / 22 + 510510 / 26 + 510510 / 35 + 510510 / 51 + 510510 / 77 + 510510 / 119 + 510510 / 143 + 510510 / 187 = 8 * (510510 / 17) ∧ 6 < 14 ∧ 14 < 15 ∧ 15 < 22 ∧ 22 < 26 ∧ 26 < 35 ∧ 35 < 51 ∧ 51 < 77 ∧ 77 < 119 ∧ 119 < 143 ∧ 143 < 187) ∧ (46410 / 6 + 46410 / 10 + 46410 / 15 + 46410 / 21 + 46410 / 26 + 46410 / 34 + 46410 / 35 + 46410 / 39 + 46410 / 65 + 46410 / 91 = 9 * (46410 / 17) ∧ 6 < 10 ∧ 10 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 91) ∧ (510510 / 6 + 510510 / 10 + 510510 / 14 + 510510 / 22 + 510510 / 26 + 510510 / 33 + 510510 / 34 + 510510 / 35 + 510510 / 51 + 510510 / 55 + 510510 / 77 + 510510 / 85 + 510510 / 119 + 510510 / 143 = 10 * (510510 / 17) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 51 ∧ 51 < 55 ∧ 55 < 77 ∧ 77 < 85 ∧ 85 < 119 ∧ 119 < 143) ∧ (9699690 / 6 + 9699690 / 14 + 9699690 / 15 + 9699690 / 21 + 9699690 / 22 + 9699690 / 26 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 51 + 9699690 / 55 + 9699690 / 57 + 9699690 / 91 + 9699690 / 95 + 9699690 / 133 + 9699690 / 209 + 9699690 / 221 + 9699690 / 247 + 9699690 / 323 = 11 * (9699690 / 17) ∧ 6 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 91 ∧ 91 < 95 ∧ 95 < 133 ∧ 133 < 209 ∧ 209 < 221 ∧ 221 < 247 ∧ 247 < 323) ∧ (9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 15 + 9699690 / 21 + 9699690 / 26 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 51 + 9699690 / 55 + 9699690 / 57 + 9699690 / 65 + 9699690 / 91 + 9699690 / 95 + 9699690 / 133 + 9699690 / 187 = 12 * (9699690 / 17) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 91 ∧ 91 < 95 ∧ 95 < 133 ∧ 133 < 187) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 26 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 55 + 223092870 / 65 + 223092870 / 85 + 223092870 / 95 + 223092870 / 115 + 223092870 / 119 + 223092870 / 161 + 223092870 / 209 + 223092870 / 247 + 223092870 / 299 + 223092870 / 323 + 223092870 / 437 = 13 * (223092870 / 17) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 55 ∧ 55 < 65 ∧ 65 < 85 ∧ 85 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 161 ∧ 161 < 209 ∧ 209 < 247 ∧ 247 < 299 ∧ 299 < 323 ∧ 323 < 437) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 26 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 57 + 223092870 / 65 + 223092870 / 77 + 223092870 / 85 + 223092870 / 95 + 223092870 / 115 + 223092870 / 133 + 223092870 / 161 + 223092870 / 187 + 223092870 / 209 + 223092870 / 247 + 223092870 / 253 + 223092870 / 299 + 223092870 / 323 + 223092870 / 391 = 14 * (223092870 / 17) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 95 ∧ 95 < 115 ∧ 115 < 133 ∧ 133 < 161 ∧ 161 < 187 ∧ 187 < 209 ∧ 209 < 247 ∧ 247 < 253 ∧ 253 < 299 ∧ 299 < 323 ∧ 323 < 391) ∧ (6469693230 / 6 + 6469693230 / 10 + 6469693230 / 14 + 6469693230 / 15 + 6469693230 / 21 + 6469693230 / 22 + 6469693230 / 26 + 6469693230 / 33 + 6469693230 / 34 + 6469693230 / 35 + 6469693230 / 38 + 6469693230 / 39 + 6469693230 / 46 + 6469693230 / 51 + 6469693230 / 55 + 6469693230 / 57 + 6469693230 / 69 + 6469693230 / 77 + 6469693230 / 85 + 6469693230 / 87 + 6469693230 / 91 + 6469693230 / 95 + 6469693230 / 133 + 6469693230 / 145 + 6469693230 / 161 + 6469693230 / 187 + 6469693230 / 203 + 6469693230 / 209 + 6469693230 / 221 + 6469693230 / 247 + 6469693230 / 299 + 6469693230 / 319 + 6469693230 / 323 + 6469693230 / 377 = 15 * (6469693230 / 17) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 69 ∧ 69 < 77 ∧ 77 < 85 ∧ 85 < 87 ∧ 87 < 91 ∧ 91 < 95 ∧ 95 < 133 ∧ 133 < 145 ∧ 145 < 161 ∧ 161 < 187 ∧ 187 < 203 ∧ 203 < 209 ∧ 209 < 221 ∧ 221 < 247 ∧ 247 < 299 ∧ 299 < 319 ∧ 319 < 323 ∧ 323 < 377) ∧ (200560490130 / 6 + 200560490130 / 10 + 200560490130 / 14 + 200560490130 / 15 + 200560490130 / 21 + 200560490130 / 22 + 200560490130 / 26 + 200560490130 / 33 + 200560490130 / 34 + 200560490130 / 35 + 200560490130 / 38 + 200560490130 / 39 + 200560490130 / 46 + 200560490130 / 51 + 200560490130 / 55 + 200560490130 / 57 + 200560490130 / 58 + 200560490130 / 62 + 200560490130 / 65 + 200560490130 / 77 + 200560490130 / 85 + 200560490130 / 91 + 200560490130 / 93 + 200560490130 / 115 + 200560490130 / 119 + 200560490130 / 143 + 200560490130 / 145 + 200560490130 / 161 + 200560490130 / 187 + 200560490130 / 203 + 200560490130 / 209 + 200560490130 / 217 + 200560490130 / 221 + 200560490130 / 247 + 200560490130 / 299 + 200560490130 / 319 + 200560490130 / 323 + 200560490130 / 341 + 200560490130 / 391 + 200560490130 / 403 + 200560490130 / 437 + 200560490130 / 493 + 200560490130 / 551 + 200560490130 / 589 + 200560490130 / 667 = 16 * (200560490130 / 17) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 62 ∧ 62 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 93 ∧ 93 < 115 ∧ 115 < 119 ∧ 119 < 143 ∧ 143 < 145 ∧ 145 < 161 ∧ 161 < 187 ∧ 187 < 203 ∧ 203 < 209 ∧ 209 < 217 ∧ 217 < 221 ∧ 221 < 247 ∧ 247 < 299 ∧ 299 < 319 ∧ 319 < 323 ∧ 323 < 341 ∧ 341 < 391 ∧ 391 < 403 ∧ 403 < 437 ∧ 437 < 493 ∧ 493 < 551 ∧ 551 < 589 ∧ 589 < 667) := by
  decide

theorem valid_n19 : (627 / 33 + 627 / 57 + 627 / 209 = 627 / 19 ∧ 33 < 57 ∧ 57 < 209) ∧ (266 / 14 + 266 / 38 + 266 / 133 = 2 * (266 / 19) ∧ 14 < 38 ∧ 38 < 133) ∧ (2470 / 10 + 2470 / 26 + 2470 / 65 + 2470 / 247 = 3 * (2470 / 19) ∧ 10 < 26 ∧ 26 < 65 ∧ 65 < 247) ∧ (114 / 6 + 114 / 38 + 114 / 57 = 4 * (114 / 19) ∧ 6 < 38 ∧ 38 < 57) ∧ (798 / 6 + 798 / 14 + 798 / 57 + 798 / 133 = 5 * (798 / 19) ∧ 6 < 14 ∧ 14 < 57 ∧ 57 < 133) ∧ (570570 / 6 + 570570 / 14 + 570570 / 39 + 570570 / 55 + 570570 / 95 + 570570 / 133 + 570570 / 143 + 570570 / 209 + 570570 / 247 = 6 * (570570 / 19) ∧ 6 < 14 ∧ 14 < 39 ∧ 39 < 55 ∧ 55 < 95 ∧ 95 < 133 ∧ 133 < 143 ∧ 143 < 209 ∧ 209 < 247) ∧ (6270 / 6 + 6270 / 10 + 6270 / 15 + 6270 / 33 + 6270 / 209 = 7 * (6270 / 19) ∧ 6 < 10 ∧ 10 < 15 ∧ 15 < 33 ∧ 33 < 209) ∧ (51870 / 6 + 51870 / 10 + 51870 / 14 + 51870 / 26 + 51870 / 57 + 51870 / 65 + 51870 / 133 + 51870 / 247 = 8 * (51870 / 19) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 26 ∧ 26 < 57 ∧ 57 < 65 ∧ 65 < 133 ∧ 133 < 247) ∧ (9699690 / 14 + 9699690 / 15 + 9699690 / 21 + 9699690 / 22 + 9699690 / 33 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 55 + 9699690 / 57 + 9699690 / 65 + 9699690 / 77 + 9699690 / 85 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 143 + 9699690 / 221 + 9699690 / 323 = 9 * (9699690 / 19) ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 221 ∧ 221 < 323) ∧ (9699690 / 10 + 9699690 / 14 + 9699690 / 21 + 9699690 / 22 + 9699690 / 26 + 9699690 / 33 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 51 + 9699690 / 57 + 9699690 / 77 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 143 + 9699690 / 187 + 9699690 / 209 + 9699690 / 247 = 10 * (9699690 / 19) ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 51 ∧ 51 < 57 ∧ 57 < 77 ∧ 77 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 187 ∧ 187 < 209 ∧ 209 < 247) ∧ (51870 / 6 + 51870 / 10 + 51870 / 14 + 51870 / 15 + 51870 / 21 + 51870 / 26 + 51870 / 35 + 51870 / 39 + 51870 / 65 + 51870 / 91 + 51870 / 133 = 11 * (51870 / 19) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 91 ∧ 91 < 133) ∧ (9699690 / 6 + 9699690 / 14 + 9699690 / 15 + 9699690 / 21 + 9699690 / 22 + 9699690 / 26 + 9699690 / 33 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 51 + 9699690 / 77 + 9699690 / 91 + 9699690 / 119 + 9699690 / 133 + 9699690 / 143 + 9699690 / 187 + 9699690 / 209 + 9699690 / 247 = 12 * (9699690 / 19) ∧ 6 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 51 ∧ 51 < 77 ∧ 77 < 91 ∧ 91 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 187 ∧ 187 < 209 ∧ 209 < 247) ∧ (9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 15 + 9699690 / 26 + 9699690 / 33 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 51 + 9699690 / 55 + 9699690 / 65 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 187 + 9699690 / 209 = 13 * (9699690 / 19) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 55 ∧ 55 < 65 ∧ 65 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 187 ∧ 187 < 209) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 26 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 39 + 223092870 / 46 + 223092870 / 57 + 223092870 / 77 + 223092870 / 85 + 223092870 / 91 + 223092870 / 95 + 223092870 / 119 + 223092870 / 133 + 223092870 / 187 + 223092870 / 209 + 223092870 / 221 + 223092870 / 247 + 223092870 / 253 + 223092870 / 323 + 223092870 / 391 + 223092870 / 437 = 14 * (223092870 / 19) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 39 ∧ 39 < 46 ∧ 46 < 57 ∧ 57 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 187 ∧ 187 < 209 ∧ 209 < 221 ∧ 221 < 247 ∧ 247 < 253 ∧ 253 < 323 ∧ 323 < 391 ∧ 391 < 437) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 26 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 57 + 223092870 / 77 + 223092870 / 85 + 223092870 / 91 + 223092870 / 95 + 223092870 / 119 + 223092870 / 133 + 223092870 / 209 + 223092870 / 221 + 223092870 / 247 + 223092870 / 253 + 223092870 / 391 + 223092870 / 437 = 15 * (223092870 / 19) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 57 ∧ 57 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 209 ∧ 209 < 221 ∧ 221 < 247 ∧ 247 < 253 ∧ 253 < 391 ∧ 391 < 437) ∧ (6469693230 / 6 + 6469693230 / 10 + 6469693230 / 14 + 6469693230 / 15 + 6469693230 / 21 + 6469693230 / 22 + 6469693230 / 26 + 6469693230 / 33 + 6469693230 / 34 + 6469693230 / 35 + 6469693230 / 38 + 6469693230 / 39 + 6469693230 / 51 + 6469693230 / 55 + 6469693230 / 57 + 6469693230 / 58 + 6469693230 / 65 + 6469693230 / 69 + 6469693230 / 87 + 6469693230 / 91 + 6469693230 / 95 + 6469693230 / 133 + 6469693230 / 187 + 6469693230 / 253 + 6469693230 / 323 + 6469693230 / 391 + 6469693230 / 437 + 6469693230 / 493 + 6469693230 / 551 + 6469693230 / 667 = 16 * (6469693230 / 19) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 65 ∧ 65 < 69 ∧ 69 < 87 ∧ 87 < 91 ∧ 91 < 95 ∧ 95 < 133 ∧ 133 < 187 ∧ 187 < 253 ∧ 253 < 323 ∧ 323 < 391 ∧ 391 < 437 ∧ 437 < 493 ∧ 493 < 551 ∧ 551 < 667) ∧ (200560490130 / 6 + 200560490130 / 10 + 200560490130 / 14 + 200560490130 / 15 + 200560490130 / 21 + 200560490130 / 22 + 200560490130 / 26 + 200560490130 / 33 + 200560490130 / 34 + 200560490130 / 35 + 200560490130 / 38 + 200560490130 / 39 + 200560490130 / 46 + 200560490130 / 51 + 200560490130 / 55 + 200560490130 / 58 + 200560490130 / 62 + 200560490130 / 65 + 200560490130 / 69 + 200560490130 / 85 + 200560490130 / 91 + 200560490130 / 95 + 200560490130 / 115 + 200560490130 / 119 + 200560490130 / 143 + 200560490130 / 145 + 200560490130 / 155 + 200560490130 / 217 + 200560490130 / 221 + 200560490130 / 247 + 200560490130 / 299 + 200560490130 / 319 + 200560490130 / 391 + 200560490130 / 403 = 17 * (200560490130 / 19) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 58 ∧ 58 < 62 ∧ 62 < 65 ∧ 65 < 69 ∧ 69 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 143 ∧ 143 < 145 ∧ 145 < 155 ∧ 155 < 217 ∧ 217 < 221 ∧ 221 < 247 ∧ 247 < 299 ∧ 299 < 319 ∧ 319 < 391 ∧ 391 < 403) ∧ (7420738134810 / 6 + 7420738134810 / 10 + 7420738134810 / 14 + 7420738134810 / 15 + 7420738134810 / 21 + 7420738134810 / 22 + 7420738134810 / 26 + 7420738134810 / 33 + 7420738134810 / 34 + 7420738134810 / 35 + 7420738134810 / 38 + 7420738134810 / 39 + 7420738134810 / 46 + 7420738134810 / 51 + 7420738134810 / 55 + 7420738134810 / 57 + 7420738134810 / 58 + 7420738134810 / 62 + 7420738134810 / 65 + 7420738134810 / 77 + 7420738134810 / 85 + 7420738134810 / 91 + 7420738134810 / 93 + 7420738134810 / 95 + 7420738134810 / 115 + 7420738134810 / 119 + 7420738134810 / 133 + 7420738134810 / 143 + 7420738134810 / 145 + 7420738134810 / 155 + 7420738134810 / 187 + 7420738134810 / 209 + 7420738134810 / 221 + 7420738134810 / 247 + 7420738134810 / 299 + 7420738134810 / 319 + 7420738134810 / 323 + 7420738134810 / 341 + 7420738134810 / 391 + 7420738134810 / 403 + 7420738134810 / 527 + 7420738134810 / 703 + 7420738134810 / 713 + 7420738134810 / 851 + 7420738134810 / 1147 = 18 * (7420738134810 / 19) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 62 ∧ 62 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 93 ∧ 93 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 145 ∧ 145 < 155 ∧ 155 < 187 ∧ 187 < 209 ∧ 209 < 221 ∧ 221 < 247 ∧ 247 < 299 ∧ 299 < 319 ∧ 319 < 323 ∧ 323 < 341 ∧ 341 < 391 ∧ 391 < 403 ∧ 403 < 527 ∧ 527 < 703 ∧ 703 < 713 ∧ 713 < 851 ∧ 851 < 1147) := by
  decide

theorem valid_n21 : (21 / 21 = 21 / 21) ∧ (105 / 15 + 105 / 35 = 2 * (105 / 21) ∧ 15 < 35) ∧ (2730 / 10 + 2730 / 26 + 2730 / 39 + 2730 / 65 + 2730 / 91 = 4 * (2730 / 21) ∧ 10 < 26 ∧ 26 < 39 ∧ 39 < 65 ∧ 65 < 91) ∧ (42 / 6 + 42 / 14 = 5 * (42 / 21) ∧ 6 < 14) ∧ (210 / 6 + 210 / 14 + 210 / 15 + 210 / 21 + 210 / 35 = 8 * (210 / 21) ∧ 6 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 35) ∧ (2730 / 6 + 2730 / 10 + 2730 / 14 + 2730 / 21 + 2730 / 26 + 2730 / 39 + 2730 / 65 + 2730 / 91 = 10 * (2730 / 21) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 26 ∧ 26 < 39 ∧ 39 < 65 ∧ 65 < 91) ∧ (2730 / 6 + 2730 / 10 + 2730 / 14 + 2730 / 15 + 2730 / 26 + 2730 / 35 + 2730 / 39 + 2730 / 65 + 2730 / 91 = 11 * (2730 / 21) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 26 ∧ 26 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 91) ∧ (510510 / 6 + 510510 / 10 + 510510 / 14 + 510510 / 15 + 510510 / 21 + 510510 / 22 + 510510 / 26 + 510510 / 34 + 510510 / 51 + 510510 / 77 + 510510 / 119 + 510510 / 143 + 510510 / 187 = 13 * (510510 / 21) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 51 ∧ 51 < 77 ∧ 77 < 119 ∧ 119 < 143 ∧ 143 < 187) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 57 + 223092870 / 65 + 223092870 / 69 + 223092870 / 77 + 223092870 / 85 + 223092870 / 91 + 223092870 / 95 + 223092870 / 115 + 223092870 / 119 + 223092870 / 133 + 223092870 / 143 + 223092870 / 221 + 223092870 / 299 + 223092870 / 391 = 16 * (223092870 / 21) ∧ 6 < 10 ∧ 10 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 69 ∧ 69 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 221 ∧ 221 < 299 ∧ 299 < 391) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 26 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 57 + 223092870 / 77 + 223092870 / 91 + 223092870 / 115 + 223092870 / 119 + 223092870 / 143 + 223092870 / 161 + 223092870 / 187 + 223092870 / 209 + 223092870 / 247 + 223092870 / 299 + 223092870 / 437 = 17 * (223092870 / 21) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 57 ∧ 57 < 77 ∧ 77 < 91 ∧ 91 < 115 ∧ 115 < 119 ∧ 119 < 143 ∧ 143 < 161 ∧ 161 < 187 ∧ 187 < 209 ∧ 209 < 247 ∧ 247 < 299 ∧ 299 < 437) ∧ (200560490130 / 6 + 200560490130 / 10 + 200560490130 / 14 + 200560490130 / 15 + 200560490130 / 21 + 200560490130 / 22 + 200560490130 / 26 + 200560490130 / 33 + 200560490130 / 34 + 200560490130 / 35 + 200560490130 / 38 + 200560490130 / 39 + 200560490130 / 46 + 200560490130 / 57 + 200560490130 / 58 + 200560490130 / 62 + 200560490130 / 65 + 200560490130 / 69 + 200560490130 / 85 + 200560490130 / 87 + 200560490130 / 91 + 200560490130 / 95 + 200560490130 / 115 + 200560490130 / 119 + 200560490130 / 133 + 200560490130 / 143 + 200560490130 / 155 + 200560490130 / 187 + 200560490130 / 203 + 200560490130 / 209 + 200560490130 / 217 + 200560490130 / 221 + 200560490130 / 247 + 200560490130 / 299 + 200560490130 / 319 + 200560490130 / 323 + 200560490130 / 391 + 200560490130 / 403 = 19 * (200560490130 / 21) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 57 ∧ 57 < 58 ∧ 58 < 62 ∧ 62 < 65 ∧ 65 < 69 ∧ 69 < 85 ∧ 85 < 87 ∧ 87 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 155 ∧ 155 < 187 ∧ 187 < 203 ∧ 203 < 209 ∧ 209 < 217 ∧ 217 < 221 ∧ 221 < 247 ∧ 247 < 299 ∧ 299 < 319 ∧ 319 < 323 ∧ 323 < 391 ∧ 391 < 403) ∧ (7420738134810 / 6 + 7420738134810 / 10 + 7420738134810 / 14 + 7420738134810 / 15 + 7420738134810 / 21 + 7420738134810 / 22 + 7420738134810 / 26 + 7420738134810 / 33 + 7420738134810 / 34 + 7420738134810 / 35 + 7420738134810 / 38 + 7420738134810 / 39 + 7420738134810 / 46 + 7420738134810 / 51 + 7420738134810 / 57 + 7420738134810 / 58 + 7420738134810 / 65 + 7420738134810 / 69 + 7420738134810 / 74 + 7420738134810 / 77 + 7420738134810 / 87 + 7420738134810 / 91 + 7420738134810 / 93 + 7420738134810 / 95 + 7420738134810 / 111 + 7420738134810 / 115 + 7420738134810 / 119 + 7420738134810 / 133 + 7420738134810 / 143 + 7420738134810 / 155 + 7420738134810 / 161 + 7420738134810 / 185 + 7420738134810 / 187 + 7420738134810 / 209 + 7420738134810 / 217 + 7420738134810 / 221 + 7420738134810 / 247 + 7420738134810 / 299 + 7420738134810 / 323 + 7420738134810 / 403 + 7420738134810 / 493 + 7420738134810 / 527 + 7420738134810 / 667 + 7420738134810 / 851 + 7420738134810 / 899 + 7420738134810 / 1073 = 20 * (7420738134810 / 21) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 57 ∧ 57 < 58 ∧ 58 < 65 ∧ 65 < 69 ∧ 69 < 74 ∧ 74 < 77 ∧ 77 < 87 ∧ 87 < 91 ∧ 91 < 93 ∧ 93 < 95 ∧ 95 < 111 ∧ 111 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 155 ∧ 155 < 161 ∧ 161 < 185 ∧ 185 < 187 ∧ 187 < 209 ∧ 209 < 217 ∧ 217 < 221 ∧ 221 < 247 ∧ 247 < 299 ∧ 299 < 323 ∧ 323 < 403 ∧ 403 < 493 ∧ 493 < 527 ∧ 527 < 667 ∧ 667 < 851 ∧ 851 < 899 ∧ 899 < 1073) := by
  decide

theorem valid_n22 : (22 / 22 = 22 / 22) ∧ (462 / 21 + 462 / 22 + 462 / 33 + 462 / 77 = 3 * (462 / 22) ∧ 21 < 22 ∧ 22 < 33 ∧ 33 < 77) ∧ (462 / 6 + 462 / 21 + 462 / 77 = 5 * (462 / 22) ∧ 6 < 21 ∧ 21 < 77) ∧ (6006 / 6 + 6006 / 21 + 6006 / 22 + 6006 / 26 + 6006 / 77 + 6006 / 143 = 7 * (6006 / 22) ∧ 6 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 77 ∧ 77 < 143) ∧ (30030 / 10 + 30030 / 15 + 30030 / 21 + 30030 / 22 + 30030 / 26 + 30030 / 33 + 30030 / 35 + 30030 / 39 + 30030 / 65 + 30030 / 91 = 9 * (30030 / 22) ∧ 10 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 91) ∧ (510510 / 6 + 510510 / 10 + 510510 / 15 + 510510 / 22 + 510510 / 26 + 510510 / 33 + 510510 / 34 + 510510 / 35 + 510510 / 39 + 510510 / 51 + 510510 / 65 + 510510 / 91 + 510510 / 119 + 510510 / 187 = 13 * (510510 / 22) ∧ 6 < 10 ∧ 10 < 15 ∧ 15 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 39 ∧ 39 < 51 ∧ 51 < 65 ∧ 65 < 91 ∧ 91 < 119 ∧ 119 < 187) ∧ (9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 15 + 9699690 / 22 + 9699690 / 26 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 57 + 9699690 / 85 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 209 + 9699690 / 221 + 9699690 / 247 + 9699690 / 323 = 15 * (9699690 / 22) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 57 ∧ 57 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 209 ∧ 209 < 221 ∧ 221 < 247 ∧ 247 < 323) ∧ (9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 15 + 9699690 / 21 + 9699690 / 22 + 9699690 / 26 + 9699690 / 34 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 51 + 9699690 / 55 + 9699690 / 57 + 9699690 / 65 + 9699690 / 77 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 187 = 17 * (9699690 / 22) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 77 ∧ 77 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 187) ∧ (6469693230 / 6 + 6469693230 / 10 + 6469693230 / 14 + 6469693230 / 15 + 6469693230 / 21 + 6469693230 / 22 + 6469693230 / 26 + 6469693230 / 33 + 6469693230 / 35 + 6469693230 / 38 + 6469693230 / 39 + 6469693230 / 46 + 6469693230 / 51 + 6469693230 / 55 + 6469693230 / 57 + 6469693230 / 65 + 6469693230 / 69 + 6469693230 / 77 + 6469693230 / 85 + 6469693230 / 87 + 6469693230 / 91 + 6469693230 / 115 + 6469693230 / 119 + 6469693230 / 133 + 6469693230 / 145 + 6469693230 / 187 + 6469693230 / 209 + 6469693230 / 253 + 6469693230 / 299 + 6469693230 / 323 + 6469693230 / 377 + 6469693230 / 437 + 6469693230 / 493 + 6469693230 / 551 + 6469693230 / 667 = 19 * (6469693230 / 22) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 69 ∧ 69 < 77 ∧ 77 < 85 ∧ 85 < 87 ∧ 87 < 91 ∧ 91 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 145 ∧ 145 < 187 ∧ 187 < 209 ∧ 209 < 253 ∧ 253 < 299 ∧ 299 < 323 ∧ 323 < 377 ∧ 377 < 437 ∧ 437 < 493 ∧ 493 < 551 ∧ 551 < 667) ∧ (7420738134810 / 6 + 7420738134810 / 10 + 7420738134810 / 14 + 7420738134810 / 15 + 7420738134810 / 21 + 7420738134810 / 22 + 7420738134810 / 26 + 7420738134810 / 33 + 7420738134810 / 34 + 7420738134810 / 35 + 7420738134810 / 38 + 7420738134810 / 39 + 7420738134810 / 46 + 7420738134810 / 51 + 7420738134810 / 55 + 7420738134810 / 58 + 7420738134810 / 62 + 7420738134810 / 65 + 7420738134810 / 69 + 7420738134810 / 74 + 7420738134810 / 77 + 7420738134810 / 85 + 7420738134810 / 87 + 7420738134810 / 91 + 7420738134810 / 93 + 7420738134810 / 115 + 7420738134810 / 133 + 7420738134810 / 143 + 7420738134810 / 145 + 7420738134810 / 187 + 7420738134810 / 203 + 7420738134810 / 221 + 7420738134810 / 247 + 7420738134810 / 253 + 7420738134810 / 259 + 7420738134810 / 299 + 7420738134810 / 319 + 7420738134810 / 323 + 7420738134810 / 341 + 7420738134810 / 391 + 7420738134810 / 403 + 7420738134810 / 437 + 7420738134810 / 493 + 7420738134810 / 629 + 7420738134810 / 713 + 7420738134810 / 851 + 7420738134810 / 1073 = 21 * (7420738134810 / 22) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 58 ∧ 58 < 62 ∧ 62 < 65 ∧ 65 < 69 ∧ 69 < 74 ∧ 74 < 77 ∧ 77 < 85 ∧ 85 < 87 ∧ 87 < 91 ∧ 91 < 93 ∧ 93 < 115 ∧ 115 < 133 ∧ 133 < 143 ∧ 143 < 145 ∧ 145 < 187 ∧ 187 < 203 ∧ 203 < 221 ∧ 221 < 247 ∧ 247 < 253 ∧ 253 < 259 ∧ 259 < 299 ∧ 299 < 319 ∧ 319 < 323 ∧ 323 < 341 ∧ 341 < 391 ∧ 391 < 403 ∧ 403 < 437 ∧ 437 < 493 ∧ 493 < 629 ∧ 629 < 713 ∧ 713 < 851 ∧ 851 < 1073) := by
  decide

theorem valid_n23 : (805 / 35 + 805 / 115 + 805 / 161 = 805 / 23 ∧ 35 < 115 ∧ 115 < 161) ∧ (90321 / 21 + 90321 / 69 + 90321 / 77 + 90321 / 187 + 90321 / 253 + 90321 / 391 = 2 * (90321 / 23) ∧ 21 < 69 ∧ 69 < 77 ∧ 77 < 187 ∧ 187 < 253 ∧ 253 < 391) ∧ (230 / 10 + 230 / 46 + 230 / 115 = 3 * (230 / 23) ∧ 10 < 46 ∧ 46 < 115) ∧ (397670 / 10 + 397670 / 26 + 397670 / 65 + 397670 / 133 + 397670 / 161 + 397670 / 247 + 397670 / 437 = 4 * (397670 / 23) ∧ 10 < 26 ∧ 26 < 65 ∧ 65 < 133 ∧ 133 < 161 ∧ 161 < 247 ∧ 247 < 437) ∧ (1794 / 6 + 1794 / 39 + 1794 / 46 + 1794 / 299 = 5 * (1794 / 23) ∧ 6 < 39 ∧ 39 < 46 ∧ 46 < 299) ∧ (16422 / 6 + 16422 / 21 + 16422 / 34 + 16422 / 119 + 16422 / 161 + 16422 / 391 = 6 * (16422 / 23) ∧ 6 < 21 ∧ 21 < 34 ∧ 34 < 119 ∧ 119 < 161 ∧ 161 < 391) ∧ (8970 / 6 + 8970 / 10 + 8970 / 39 + 8970 / 115 + 8970 / 299 = 7 * (8970 / 23) ∧ 6 < 10 ∧ 10 < 39 ∧ 39 < 115 ∧ 115 < 299) ∧ (690 / 6 + 690 / 10 + 690 / 15 + 690 / 69 = 8 * (690 / 23) ∧ 6 < 10 ∧ 10 < 15 ∧ 15 < 69) ∧ (4830 / 6 + 4830 / 10 + 4830 / 15 + 4830 / 35 + 4830 / 69 + 4830 / 115 + 4830 / 161 = 9 * (4830 / 23) ∧ 6 < 10 ∧ 10 < 15 ∧ 15 < 35 ∧ 35 < 69 ∧ 69 < 115 ∧ 115 < 161) ∧ (82110 / 6 + 82110 / 10 + 82110 / 14 + 82110 / 21 + 82110 / 34 + 82110 / 115 + 82110 / 119 + 82110 / 391 = 10 * (82110 / 23) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 34 ∧ 34 < 115 ∧ 115 < 119 ∧ 119 < 391) ∧ (223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 57 + 223092870 / 65 + 223092870 / 77 + 223092870 / 85 + 223092870 / 91 + 223092870 / 95 + 223092870 / 119 + 223092870 / 133 + 223092870 / 143 + 223092870 / 161 + 223092870 / 221 + 223092870 / 299 + 223092870 / 391 = 11 * (223092870 / 23) ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 161 ∧ 161 < 221 ∧ 221 < 299 ∧ 299 < 391) ∧ (62790 / 6 + 62790 / 10 + 62790 / 15 + 62790 / 21 + 62790 / 26 + 62790 / 35 + 62790 / 39 + 62790 / 46 + 62790 / 65 + 62790 / 91 = 12 * (62790 / 23) ∧ 6 < 10 ∧ 10 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 35 ∧ 35 < 39 ∧ 39 < 46 ∧ 46 < 65 ∧ 65 < 91) ∧ (13123110 / 6 + 13123110 / 10 + 13123110 / 21 + 13123110 / 22 + 13123110 / 26 + 13123110 / 33 + 13123110 / 38 + 13123110 / 46 + 13123110 / 55 + 13123110 / 57 + 13123110 / 77 + 13123110 / 95 + 13123110 / 115 + 13123110 / 133 + 13123110 / 143 + 13123110 / 161 = 13 * (13123110 / 23) ∧ 6 < 10 ∧ 10 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 38 ∧ 38 < 46 ∧ 46 < 55 ∧ 55 < 57 ∧ 57 < 77 ∧ 77 < 95 ∧ 95 < 115 ∧ 115 < 133 ∧ 133 < 143 ∧ 143 < 161) ∧ (13123110 / 6 + 13123110 / 10 + 13123110 / 14 + 13123110 / 21 + 13123110 / 22 + 13123110 / 26 + 13123110 / 33 + 13123110 / 38 + 13123110 / 55 + 13123110 / 57 + 13123110 / 77 + 13123110 / 95 + 13123110 / 115 + 13123110 / 133 + 13123110 / 143 = 14 * (13123110 / 23) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 38 ∧ 38 < 55 ∧ 55 < 57 ∧ 57 < 77 ∧ 77 < 95 ∧ 95 < 115 ∧ 115 < 133 ∧ 133 < 143) ∧ (223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 57 + 223092870 / 65 + 223092870 / 77 + 223092870 / 85 + 223092870 / 91 + 223092870 / 95 + 223092870 / 115 + 223092870 / 119 + 223092870 / 133 + 223092870 / 143 + 223092870 / 221 + 223092870 / 299 + 223092870 / 391 = 15 * (223092870 / 23) ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 221 ∧ 221 < 299 ∧ 299 < 391) ∧ (17160990 / 6 + 17160990 / 10 + 17160990 / 14 + 17160990 / 15 + 17160990 / 21 + 17160990 / 22 + 17160990 / 33 + 17160990 / 34 + 17160990 / 38 + 17160990 / 51 + 17160990 / 55 + 17160990 / 57 + 17160990 / 69 + 17160990 / 95 + 17160990 / 119 + 17160990 / 133 + 17160990 / 161 + 17160990 / 187 + 17160990 / 253 = 16 * (17160990 / 23) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 33 ∧ 33 < 34 ∧ 34 < 38 ∧ 38 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 69 ∧ 69 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 161 ∧ 161 < 187 ∧ 187 < 253) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 33 + 223092870 / 35 + 223092870 / 38 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 65 + 223092870 / 85 + 223092870 / 95 + 223092870 / 115 + 223092870 / 119 + 223092870 / 143 + 223092870 / 161 + 223092870 / 209 + 223092870 / 221 + 223092870 / 247 + 223092870 / 253 + 223092870 / 299 + 223092870 / 323 + 223092870 / 391 + 223092870 / 437 = 17 * (223092870 / 23) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 33 ∧ 33 < 35 ∧ 35 < 38 ∧ 38 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 65 ∧ 65 < 85 ∧ 85 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 143 ∧ 143 < 161 ∧ 161 < 209 ∧ 209 < 221 ∧ 221 < 247 ∧ 247 < 253 ∧ 253 < 299 ∧ 299 < 323 ∧ 323 < 391 ∧ 391 < 437) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 26 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 69 + 223092870 / 85 + 223092870 / 95 + 223092870 / 119 + 223092870 / 161 + 223092870 / 221 + 223092870 / 253 + 223092870 / 391 + 223092870 / 437 = 18 * (223092870 / 23) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 69 ∧ 69 < 85 ∧ 85 < 95 ∧ 95 < 119 ∧ 119 < 161 ∧ 161 < 221 ∧ 221 < 253 ∧ 253 < 391 ∧ 391 < 437) ∧ (6469693230 / 6 + 6469693230 / 10 + 6469693230 / 14 + 6469693230 / 15 + 6469693230 / 21 + 6469693230 / 22 + 6469693230 / 26 + 6469693230 / 33 + 6469693230 / 34 + 6469693230 / 35 + 6469693230 / 39 + 6469693230 / 46 + 6469693230 / 51 + 6469693230 / 55 + 6469693230 / 58 + 6469693230 / 69 + 6469693230 / 77 + 6469693230 / 91 + 6469693230 / 115 + 6469693230 / 143 + 6469693230 / 145 + 6469693230 / 187 + 6469693230 / 203 + 6469693230 / 247 + 6469693230 / 253 + 6469693230 / 299 + 6469693230 / 319 + 6469693230 / 323 + 6469693230 / 391 + 6469693230 / 437 + 6469693230 / 493 + 6469693230 / 551 + 6469693230 / 667 = 19 * (6469693230 / 23) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 58 ∧ 58 < 69 ∧ 69 < 77 ∧ 77 < 91 ∧ 91 < 115 ∧ 115 < 143 ∧ 143 < 145 ∧ 145 < 187 ∧ 187 < 203 ∧ 203 < 247 ∧ 247 < 253 ∧ 253 < 299 ∧ 299 < 319 ∧ 319 < 323 ∧ 323 < 391 ∧ 391 < 437 ∧ 437 < 493 ∧ 493 < 551 ∧ 551 < 667) ∧ (6469693230 / 6 + 6469693230 / 10 + 6469693230 / 14 + 6469693230 / 15 + 6469693230 / 21 + 6469693230 / 22 + 6469693230 / 26 + 6469693230 / 33 + 6469693230 / 34 + 6469693230 / 35 + 6469693230 / 38 + 6469693230 / 39 + 6469693230 / 51 + 6469693230 / 55 + 6469693230 / 57 + 6469693230 / 58 + 6469693230 / 65 + 6469693230 / 69 + 6469693230 / 85 + 6469693230 / 87 + 6469693230 / 91 + 6469693230 / 95 + 6469693230 / 115 + 6469693230 / 133 + 6469693230 / 143 + 6469693230 / 209 + 6469693230 / 247 + 6469693230 / 253 + 6469693230 / 323 + 6469693230 / 377 + 6469693230 / 391 + 6469693230 / 667 = 20 * (6469693230 / 23) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 65 ∧ 65 < 69 ∧ 69 < 85 ∧ 85 < 87 ∧ 87 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 133 ∧ 133 < 143 ∧ 143 < 209 ∧ 209 < 247 ∧ 247 < 253 ∧ 253 < 323 ∧ 323 < 377 ∧ 377 < 391 ∧ 391 < 667) ∧ (200560490130 / 6 + 200560490130 / 10 + 200560490130 / 14 + 200560490130 / 15 + 200560490130 / 21 + 200560490130 / 22 + 200560490130 / 26 + 200560490130 / 33 + 200560490130 / 34 + 200560490130 / 35 + 200560490130 / 38 + 200560490130 / 39 + 200560490130 / 46 + 200560490130 / 55 + 200560490130 / 57 + 200560490130 / 58 + 200560490130 / 62 + 200560490130 / 65 + 200560490130 / 69 + 200560490130 / 77 + 200560490130 / 85 + 200560490130 / 91 + 200560490130 / 93 + 200560490130 / 115 + 200560490130 / 133 + 200560490130 / 143 + 200560490130 / 145 + 200560490130 / 187 + 200560490130 / 209 + 200560490130 / 217 + 200560490130 / 221 + 200560490130 / 247 + 200560490130 / 299 + 200560490130 / 319 + 200560490130 / 341 + 200560490130 / 403 + 200560490130 / 437 + 200560490130 / 589 = 21 * (200560490130 / 23) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 62 ∧ 62 < 65 ∧ 65 < 69 ∧ 69 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 93 ∧ 93 < 115 ∧ 115 < 133 ∧ 133 < 143 ∧ 143 < 145 ∧ 145 < 187 ∧ 187 < 209 ∧ 209 < 217 ∧ 217 < 221 ∧ 221 < 247 ∧ 247 < 299 ∧ 299 < 319 ∧ 319 < 341 ∧ 341 < 403 ∧ 403 < 437 ∧ 437 < 589) ∧ (7420738134810 / 6 + 7420738134810 / 10 + 7420738134810 / 14 + 7420738134810 / 15 + 7420738134810 / 21 + 7420738134810 / 22 + 7420738134810 / 26 + 7420738134810 / 33 + 7420738134810 / 34 + 7420738134810 / 35 + 7420738134810 / 38 + 7420738134810 / 39 + 7420738134810 / 46 + 7420738134810 / 51 + 7420738134810 / 55 + 7420738134810 / 57 + 7420738134810 / 62 + 7420738134810 / 65 + 7420738134810 / 69 + 7420738134810 / 74 + 7420738134810 / 77 + 7420738134810 / 85 + 7420738134810 / 91 + 7420738134810 / 93 + 7420738134810 / 95 + 7420738134810 / 111 + 7420738134810 / 115 + 7420738134810 / 133 + 7420738134810 / 143 + 7420738134810 / 187 + 7420738134810 / 203 + 7420738134810 / 221 + 7420738134810 / 247 + 7420738134810 / 253 + 7420738134810 / 259 + 7420738134810 / 299 + 7420738134810 / 323 + 7420738134810 / 341 + 7420738134810 / 391 + 7420738134810 / 403 + 7420738134810 / 407 + 7420738134810 / 437 + 7420738134810 / 493 + 7420738134810 / 551 + 7420738134810 / 629 + 7420738134810 / 667 + 7420738134810 / 713 = 22 * (7420738134810 / 23) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 62 ∧ 62 < 65 ∧ 65 < 69 ∧ 69 < 74 ∧ 74 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 93 ∧ 93 < 95 ∧ 95 < 111 ∧ 111 < 115 ∧ 115 < 133 ∧ 133 < 143 ∧ 143 < 187 ∧ 187 < 203 ∧ 203 < 221 ∧ 221 < 247 ∧ 247 < 253 ∧ 253 < 259 ∧ 259 < 299 ∧ 299 < 323 ∧ 323 < 341 ∧ 341 < 391 ∧ 391 < 403 ∧ 403 < 407 ∧ 407 < 437 ∧ 437 < 493 ∧ 493 < 551 ∧ 551 < 629 ∧ 629 < 667 ∧ 667 < 713) := by
  decide

theorem valid_n26 : (26 / 26 = 26 / 26) ∧ (130 / 10 + 130 / 65 = 3 * (130 / 26) ∧ 10 < 65) ∧ (78 / 6 + 78 / 39 = 5 * (78 / 26) ∧ 6 < 39) ∧ (2730 / 6 + 2730 / 21 + 2730 / 35 + 2730 / 65 + 2730 / 91 = 7 * (2730 / 26) ∧ 6 < 21 ∧ 21 < 35 ∧ 35 < 65 ∧ 65 < 91) ∧ (2730 / 10 + 2730 / 14 + 2730 / 15 + 2730 / 26 + 2730 / 35 + 2730 / 39 + 2730 / 65 = 9 * (2730 / 26) ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 26 ∧ 26 < 35 ∧ 35 < 39 ∧ 39 < 65) ∧ (510510 / 10 + 510510 / 15 + 510510 / 21 + 510510 / 22 + 510510 / 34 + 510510 / 35 + 510510 / 39 + 510510 / 51 + 510510 / 65 + 510510 / 77 + 510510 / 91 + 510510 / 119 + 510510 / 143 + 510510 / 187 = 11 * (510510 / 26) ∧ 10 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 34 ∧ 34 < 35 ∧ 35 < 39 ∧ 39 < 51 ∧ 51 < 65 ∧ 65 < 77 ∧ 77 < 91 ∧ 91 < 119 ∧ 119 < 143 ∧ 143 < 187) ∧ (510510 / 6 + 510510 / 14 + 510510 / 15 + 510510 / 21 + 510510 / 22 + 510510 / 26 + 510510 / 34 + 510510 / 35 + 510510 / 39 + 510510 / 65 + 510510 / 77 + 510510 / 85 + 510510 / 143 + 510510 / 187 + 510510 / 221 = 15 * (510510 / 26) ∧ 6 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 39 ∧ 39 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 143 ∧ 143 < 187 ∧ 187 < 221) ∧ (9699690 / 6 + 9699690 / 10 + 9699690 / 14 + 9699690 / 21 + 9699690 / 22 + 9699690 / 33 + 9699690 / 35 + 9699690 / 38 + 9699690 / 39 + 9699690 / 51 + 9699690 / 57 + 9699690 / 77 + 9699690 / 91 + 9699690 / 95 + 9699690 / 119 + 9699690 / 133 + 9699690 / 143 + 9699690 / 187 + 9699690 / 209 + 9699690 / 247 + 9699690 / 323 = 17 * (9699690 / 26) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 22 ∧ 22 < 33 ∧ 33 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 57 ∧ 57 < 77 ∧ 77 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 187 ∧ 187 < 209 ∧ 209 < 247 ∧ 247 < 323) ∧ (223092870 / 6 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 26 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 57 + 223092870 / 69 + 223092870 / 77 + 223092870 / 85 + 223092870 / 91 + 223092870 / 95 + 223092870 / 115 + 223092870 / 119 + 223092870 / 133 + 223092870 / 143 + 223092870 / 221 + 223092870 / 299 + 223092870 / 391 = 19 * (223092870 / 26) ∧ 6 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 69 ∧ 69 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 221 ∧ 221 < 299 ∧ 299 < 391) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 38 + 223092870 / 46 + 223092870 / 51 + 223092870 / 55 + 223092870 / 57 + 223092870 / 65 + 223092870 / 69 + 223092870 / 77 + 223092870 / 85 + 223092870 / 91 + 223092870 / 95 + 223092870 / 115 + 223092870 / 119 + 223092870 / 133 + 223092870 / 143 + 223092870 / 221 + 223092870 / 299 + 223092870 / 391 = 21 * (223092870 / 26) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 65 ∧ 65 < 69 ∧ 69 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 221 ∧ 221 < 299 ∧ 299 < 391) ∧ (6469693230 / 6 + 6469693230 / 10 + 6469693230 / 14 + 6469693230 / 15 + 6469693230 / 21 + 6469693230 / 22 + 6469693230 / 26 + 6469693230 / 33 + 6469693230 / 34 + 6469693230 / 35 + 6469693230 / 38 + 6469693230 / 39 + 6469693230 / 46 + 6469693230 / 51 + 6469693230 / 55 + 6469693230 / 57 + 6469693230 / 58 + 6469693230 / 65 + 6469693230 / 69 + 6469693230 / 85 + 6469693230 / 87 + 6469693230 / 95 + 6469693230 / 115 + 6469693230 / 119 + 6469693230 / 133 + 6469693230 / 143 + 6469693230 / 203 + 6469693230 / 221 + 6469693230 / 299 + 6469693230 / 319 + 6469693230 / 391 = 23 * (6469693230 / 26) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 65 ∧ 65 < 69 ∧ 69 < 85 ∧ 85 < 87 ∧ 87 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 203 ∧ 203 < 221 ∧ 221 < 299 ∧ 299 < 319 ∧ 319 < 391) ∧ (7420738134810 / 6 + 7420738134810 / 10 + 7420738134810 / 14 + 7420738134810 / 15 + 7420738134810 / 21 + 7420738134810 / 22 + 7420738134810 / 26 + 7420738134810 / 33 + 7420738134810 / 34 + 7420738134810 / 35 + 7420738134810 / 38 + 7420738134810 / 39 + 7420738134810 / 46 + 7420738134810 / 51 + 7420738134810 / 55 + 7420738134810 / 57 + 7420738134810 / 58 + 7420738134810 / 62 + 7420738134810 / 65 + 7420738134810 / 74 + 7420738134810 / 77 + 7420738134810 / 85 + 7420738134810 / 91 + 7420738134810 / 93 + 7420738134810 / 95 + 7420738134810 / 115 + 7420738134810 / 119 + 7420738134810 / 133 + 7420738134810 / 143 + 7420738134810 / 145 + 7420738134810 / 155 + 7420738134810 / 187 + 7420738134810 / 209 + 7420738134810 / 221 + 7420738134810 / 247 + 7420738134810 / 299 + 7420738134810 / 319 + 7420738134810 / 323 + 7420738134810 / 341 + 7420738134810 / 391 + 7420738134810 / 403 + 7420738134810 / 481 + 7420738134810 / 527 + 7420738134810 / 713 + 7420738134810 / 851 + 7420738134810 / 1147 = 25 * (7420738134810 / 26) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 62 ∧ 62 < 65 ∧ 65 < 74 ∧ 74 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 93 ∧ 93 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 145 ∧ 145 < 155 ∧ 155 < 187 ∧ 187 < 209 ∧ 209 < 221 ∧ 221 < 247 ∧ 247 < 299 ∧ 299 < 319 ∧ 319 < 323 ∧ 323 < 341 ∧ 341 < 391 ∧ 391 < 403 ∧ 403 < 481 ∧ 481 < 527 ∧ 527 < 713 ∧ 713 < 851 ∧ 851 < 1147) := by
  decide

theorem valid_n29 : (623645 / 55 + 623645 / 145 + 623645 / 187 + 623645 / 391 + 623645 / 667 = 623645 / 29 ∧ 55 < 145 ∧ 145 < 187 ∧ 187 < 391 ∧ 391 < 667) ∧ (294814 / 26 + 294814 / 58 + 294814 / 221 + 294814 / 377 + 294814 / 391 + 294814 / 493 + 294814 / 667 = 2 * (294814 / 29) ∧ 26 < 58 ∧ 58 < 221 ∧ 221 < 377 ∧ 377 < 391 ∧ 391 < 493 ∧ 493 < 667) ∧ (8265 / 15 + 8265 / 57 + 8265 / 95 + 8265 / 145 + 8265 / 551 = 3 * (8265 / 29) ∧ 15 < 57 ∧ 57 < 95 ∧ 95 < 145 ∧ 145 < 551) ∧ (86710 / 10 + 86710 / 46 + 86710 / 115 + 86710 / 299 + 86710 / 377 + 86710 / 667 = 4 * (86710 / 29) ∧ 10 < 46 ∧ 46 < 115 ∧ 115 < 299 ∧ 299 < 377 ∧ 377 < 667) ∧ (26390 / 10 + 26390 / 26 + 26390 / 65 + 26390 / 91 + 26390 / 203 + 26390 / 377 = 5 * (26390 / 29) ∧ 10 < 26 ∧ 26 < 65 ∧ 65 < 91 ∧ 91 < 203 ∧ 203 < 377) ∧ (2030 / 10 + 2030 / 14 + 2030 / 35 + 2030 / 145 = 6 * (2030 / 29) ∧ 10 < 14 ∧ 14 < 35 ∧ 35 < 145) ∧ (884442 / 6 + 884442 / 26 + 884442 / 39 + 884442 / 221 + 884442 / 391 + 884442 / 493 + 884442 / 667 = 7 * (884442 / 29) ∧ 6 < 26 ∧ 26 < 39 ∧ 39 < 221 ∧ 221 < 391 ∧ 391 < 493 ∧ 493 < 667) ∧ (13398 / 6 + 13398 / 21 + 13398 / 22 + 13398 / 77 + 13398 / 319 = 8 * (13398 / 29) ∧ 6 < 21 ∧ 21 < 22 ∧ 22 < 77 ∧ 77 < 319) ∧ (11310 / 6 + 11310 / 10 + 11310 / 39 + 11310 / 65 + 11310 / 377 = 9 * (11310 / 29) ∧ 6 < 10 ∧ 10 < 39 ∧ 39 < 65 ∧ 65 < 377) ∧ (870 / 6 + 870 / 10 + 870 / 15 + 870 / 87 = 10 * (870 / 29) ∧ 6 < 10 ∧ 10 < 15 ∧ 15 < 87) ∧ (79170 / 6 + 79170 / 10 + 79170 / 26 + 79170 / 39 + 79170 / 58 + 79170 / 65 + 79170 / 91 + 79170 / 203 = 11 * (79170 / 29) ∧ 6 < 10 ∧ 10 < 26 ∧ 26 < 39 ∧ 39 < 58 ∧ 58 < 65 ∧ 65 < 91 ∧ 91 < 203) ∧ (1504230 / 6 + 1504230 / 14 + 1504230 / 26 + 1504230 / 38 + 1504230 / 39 + 1504230 / 57 + 1504230 / 65 + 1504230 / 87 + 1504230 / 91 + 1504230 / 95 + 1504230 / 133 + 1504230 / 145 + 1504230 / 203 = 12 * (1504230 / 29) ∧ 6 < 14 ∧ 14 < 26 ∧ 26 < 38 ∧ 38 < 39 ∧ 39 < 57 ∧ 57 < 65 ∧ 65 < 87 ∧ 87 < 91 ∧ 91 < 95 ∧ 95 < 133 ∧ 133 < 145 ∧ 145 < 203) ∧ (870870 / 6 + 870870 / 10 + 870870 / 21 + 870870 / 22 + 870870 / 39 + 870870 / 58 + 870870 / 65 + 870870 / 77 + 870870 / 87 + 870870 / 319 + 870870 / 377 = 13 * (870870 / 29) ∧ 6 < 10 ∧ 10 < 21 ∧ 21 < 22 ∧ 22 < 39 ∧ 39 < 58 ∧ 58 < 65 ∧ 65 < 77 ∧ 77 < 87 ∧ 87 < 319 ∧ 319 < 377) ∧ (66990 / 6 + 66990 / 10 + 66990 / 14 + 66990 / 21 + 66990 / 22 + 66990 / 35 + 66990 / 77 + 66990 / 145 + 66990 / 319 = 14 * (66990 / 29) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 22 ∧ 22 < 35 ∧ 35 < 77 ∧ 77 < 145 ∧ 145 < 319) ∧ (2076690 / 6 + 2076690 / 10 + 2076690 / 14 + 2076690 / 15 + 2076690 / 21 + 2076690 / 22 + 2076690 / 93 + 2076690 / 217 + 2076690 / 341 + 2076690 / 899 = 15 * (2076690 / 29) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 93 ∧ 93 < 217 ∧ 217 < 341 ∧ 341 < 899) ∧ (1504230 / 6 + 1504230 / 10 + 1504230 / 15 + 1504230 / 21 + 1504230 / 26 + 1504230 / 38 + 1504230 / 39 + 1504230 / 57 + 1504230 / 65 + 1504230 / 87 + 1504230 / 91 + 1504230 / 95 + 1504230 / 133 + 1504230 / 145 = 16 * (1504230 / 29) ∧ 6 < 10 ∧ 10 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 38 ∧ 38 < 39 ∧ 39 < 57 ∧ 57 < 65 ∧ 65 < 87 ∧ 87 < 91 ∧ 91 < 95 ∧ 95 < 133 ∧ 133 < 145) ∧ (1504230 / 6 + 1504230 / 10 + 1504230 / 14 + 1504230 / 15 + 1504230 / 26 + 1504230 / 38 + 1504230 / 39 + 1504230 / 57 + 1504230 / 58 + 1504230 / 65 + 1504230 / 91 + 1504230 / 95 + 1504230 / 133 + 1504230 / 145 + 1504230 / 203 = 17 * (1504230 / 29) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 26 ∧ 26 < 38 ∧ 38 < 39 ∧ 39 < 57 ∧ 57 < 58 ∧ 58 < 65 ∧ 65 < 91 ∧ 91 < 95 ∧ 95 < 133 ∧ 133 < 145 ∧ 145 < 203) ∧ (16546530 / 6 + 16546530 / 10 + 16546530 / 14 + 16546530 / 15 + 16546530 / 22 + 16546530 / 26 + 16546530 / 33 + 16546530 / 38 + 16546530 / 55 + 16546530 / 57 + 16546530 / 87 + 16546530 / 95 + 16546530 / 133 + 16546530 / 143 + 16546530 / 319 = 18 * (16546530 / 29) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 38 ∧ 38 < 55 ∧ 55 < 57 ∧ 57 < 87 ∧ 87 < 95 ∧ 95 < 133 ∧ 133 < 143 ∧ 143 < 319) ∧ (870870 / 6 + 870870 / 10 + 870870 / 14 + 870870 / 15 + 870870 / 21 + 870870 / 22 + 870870 / 26 + 870870 / 35 + 870870 / 39 + 870870 / 58 + 870870 / 65 + 870870 / 77 + 870870 / 91 + 870870 / 203 + 870870 / 319 = 19 * (870870 / 29) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 35 ∧ 35 < 39 ∧ 39 < 58 ∧ 58 < 65 ∧ 65 < 77 ∧ 77 < 91 ∧ 91 < 203 ∧ 203 < 319) ∧ (16546530 / 6 + 16546530 / 10 + 16546530 / 14 + 16546530 / 15 + 16546530 / 21 + 16546530 / 22 + 16546530 / 26 + 16546530 / 38 + 16546530 / 39 + 16546530 / 57 + 16546530 / 65 + 16546530 / 77 + 16546530 / 87 + 16546530 / 91 + 16546530 / 95 + 16546530 / 133 + 16546530 / 145 + 16546530 / 203 + 16546530 / 319 = 20 * (16546530 / 29) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 38 ∧ 38 < 39 ∧ 39 < 57 ∧ 57 < 65 ∧ 65 < 77 ∧ 77 < 87 ∧ 87 < 91 ∧ 91 < 95 ∧ 95 < 133 ∧ 133 < 145 ∧ 145 < 203 ∧ 203 < 319) ∧ (281291010 / 6 + 281291010 / 10 + 281291010 / 14 + 281291010 / 15 + 281291010 / 21 + 281291010 / 22 + 281291010 / 33 + 281291010 / 38 + 281291010 / 51 + 281291010 / 55 + 281291010 / 57 + 281291010 / 58 + 281291010 / 65 + 281291010 / 77 + 281291010 / 85 + 281291010 / 87 + 281291010 / 91 + 281291010 / 95 + 281291010 / 133 + 281291010 / 143 + 281291010 / 203 + 281291010 / 221 = 21 * (281291010 / 29) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 33 ∧ 33 < 38 ∧ 38 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 87 ∧ 87 < 91 ∧ 91 < 95 ∧ 95 < 133 ∧ 133 < 143 ∧ 143 < 203 ∧ 203 < 221) ∧ (281291010 / 6 + 281291010 / 10 + 281291010 / 14 + 281291010 / 21 + 281291010 / 22 + 281291010 / 26 + 281291010 / 34 + 281291010 / 35 + 281291010 / 38 + 281291010 / 39 + 281291010 / 51 + 281291010 / 55 + 281291010 / 57 + 281291010 / 58 + 281291010 / 65 + 281291010 / 77 + 281291010 / 85 + 281291010 / 87 + 281291010 / 91 + 281291010 / 95 + 281291010 / 119 + 281291010 / 133 + 281291010 / 145 + 281291010 / 187 + 281291010 / 319 + 281291010 / 493 = 22 * (281291010 / 29) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 87 ∧ 87 < 91 ∧ 91 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 145 ∧ 145 < 187 ∧ 187 < 319 ∧ 319 < 493) ∧ (6469693230 / 6 + 6469693230 / 10 + 6469693230 / 14 + 6469693230 / 15 + 6469693230 / 21 + 6469693230 / 26 + 6469693230 / 33 + 6469693230 / 34 + 6469693230 / 35 + 6469693230 / 38 + 6469693230 / 46 + 6469693230 / 51 + 6469693230 / 57 + 6469693230 / 58 + 6469693230 / 65 + 6469693230 / 77 + 6469693230 / 87 + 6469693230 / 95 + 6469693230 / 115 + 6469693230 / 133 + 6469693230 / 145 + 6469693230 / 161 + 6469693230 / 187 + 6469693230 / 247 + 6469693230 / 299 + 6469693230 / 319 + 6469693230 / 323 + 6469693230 / 377 + 6469693230 / 391 + 6469693230 / 437 + 6469693230 / 493 + 6469693230 / 551 + 6469693230 / 667 = 23 * (6469693230 / 29) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 46 ∧ 46 < 51 ∧ 51 < 57 ∧ 57 < 58 ∧ 58 < 65 ∧ 65 < 77 ∧ 77 < 87 ∧ 87 < 95 ∧ 95 < 115 ∧ 115 < 133 ∧ 133 < 145 ∧ 145 < 161 ∧ 161 < 187 ∧ 187 < 247 ∧ 247 < 299 ∧ 299 < 319 ∧ 319 < 323 ∧ 323 < 377 ∧ 377 < 391 ∧ 391 < 437 ∧ 437 < 493 ∧ 493 < 551 ∧ 551 < 667) ∧ (6469693230 / 6 + 6469693230 / 10 + 6469693230 / 14 + 6469693230 / 15 + 6469693230 / 21 + 6469693230 / 22 + 6469693230 / 26 + 6469693230 / 33 + 6469693230 / 34 + 6469693230 / 35 + 6469693230 / 38 + 6469693230 / 46 + 6469693230 / 51 + 6469693230 / 55 + 6469693230 / 57 + 6469693230 / 77 + 6469693230 / 87 + 6469693230 / 91 + 6469693230 / 115 + 6469693230 / 133 + 6469693230 / 145 + 6469693230 / 161 + 6469693230 / 187 + 6469693230 / 203 + 6469693230 / 209 + 6469693230 / 299 + 6469693230 / 319 + 6469693230 / 323 + 6469693230 / 391 + 6469693230 / 437 + 6469693230 / 493 + 6469693230 / 551 + 6469693230 / 667 = 24 * (6469693230 / 29) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 77 ∧ 77 < 87 ∧ 87 < 91 ∧ 91 < 115 ∧ 115 < 133 ∧ 133 < 145 ∧ 145 < 161 ∧ 161 < 187 ∧ 187 < 203 ∧ 203 < 209 ∧ 209 < 299 ∧ 299 < 319 ∧ 319 < 323 ∧ 323 < 391 ∧ 391 < 437 ∧ 437 < 493 ∧ 493 < 551 ∧ 551 < 667) ∧ (6469693230 / 6 + 6469693230 / 10 + 6469693230 / 14 + 6469693230 / 15 + 6469693230 / 21 + 6469693230 / 22 + 6469693230 / 26 + 6469693230 / 33 + 6469693230 / 35 + 6469693230 / 38 + 6469693230 / 39 + 6469693230 / 46 + 6469693230 / 51 + 6469693230 / 55 + 6469693230 / 57 + 6469693230 / 58 + 6469693230 / 65 + 6469693230 / 69 + 6469693230 / 85 + 6469693230 / 87 + 6469693230 / 95 + 6469693230 / 115 + 6469693230 / 119 + 6469693230 / 133 + 6469693230 / 187 + 6469693230 / 203 + 6469693230 / 247 + 6469693230 / 253 + 6469693230 / 299 + 6469693230 / 323 + 6469693230 / 437 + 6469693230 / 493 + 6469693230 / 551 + 6469693230 / 667 = 25 * (6469693230 / 29) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 65 ∧ 65 < 69 ∧ 69 < 85 ∧ 85 < 87 ∧ 87 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 133 ∧ 133 < 187 ∧ 187 < 203 ∧ 203 < 247 ∧ 247 < 253 ∧ 253 < 299 ∧ 299 < 323 ∧ 323 < 437 ∧ 437 < 493 ∧ 493 < 551 ∧ 551 < 667) ∧ (200560490130 / 6 + 200560490130 / 10 + 200560490130 / 14 + 200560490130 / 15 + 200560490130 / 21 + 200560490130 / 22 + 200560490130 / 26 + 200560490130 / 33 + 200560490130 / 34 + 200560490130 / 35 + 200560490130 / 38 + 200560490130 / 39 + 200560490130 / 46 + 200560490130 / 51 + 200560490130 / 55 + 200560490130 / 58 + 200560490130 / 62 + 200560490130 / 65 + 200560490130 / 69 + 200560490130 / 85 + 200560490130 / 91 + 200560490130 / 95 + 200560490130 / 115 + 200560490130 / 119 + 200560490130 / 143 + 200560490130 / 145 + 200560490130 / 155 + 200560490130 / 217 + 200560490130 / 221 + 200560490130 / 247 + 200560490130 / 299 + 200560490130 / 319 + 200560490130 / 391 + 200560490130 / 403 + 200560490130 / 551 = 26 * (200560490130 / 29) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 58 ∧ 58 < 62 ∧ 62 < 65 ∧ 65 < 69 ∧ 69 < 85 ∧ 85 < 91 ∧ 91 < 95 ∧ 95 < 115 ∧ 115 < 119 ∧ 119 < 143 ∧ 143 < 145 ∧ 145 < 155 ∧ 155 < 217 ∧ 217 < 221 ∧ 221 < 247 ∧ 247 < 299 ∧ 299 < 319 ∧ 319 < 391 ∧ 391 < 403 ∧ 403 < 551) ∧ (200560490130 / 6 + 200560490130 / 10 + 200560490130 / 14 + 200560490130 / 15 + 200560490130 / 21 + 200560490130 / 22 + 200560490130 / 26 + 200560490130 / 33 + 200560490130 / 34 + 200560490130 / 35 + 200560490130 / 38 + 200560490130 / 39 + 200560490130 / 46 + 200560490130 / 55 + 200560490130 / 57 + 200560490130 / 58 + 200560490130 / 62 + 200560490130 / 65 + 200560490130 / 77 + 200560490130 / 85 + 200560490130 / 87 + 200560490130 / 91 + 200560490130 / 93 + 200560490130 / 115 + 200560490130 / 119 + 200560490130 / 143 + 200560490130 / 145 + 200560490130 / 161 + 200560490130 / 187 + 200560490130 / 203 + 200560490130 / 209 + 200560490130 / 217 + 200560490130 / 221 + 200560490130 / 247 + 200560490130 / 299 + 200560490130 / 319 + 200560490130 / 323 + 200560490130 / 341 + 200560490130 / 391 + 200560490130 / 403 + 200560490130 / 437 + 200560490130 / 551 + 200560490130 / 589 + 200560490130 / 667 = 27 * (200560490130 / 29) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 62 ∧ 62 < 65 ∧ 65 < 77 ∧ 77 < 85 ∧ 85 < 87 ∧ 87 < 91 ∧ 91 < 93 ∧ 93 < 115 ∧ 115 < 119 ∧ 119 < 143 ∧ 143 < 145 ∧ 145 < 161 ∧ 161 < 187 ∧ 187 < 203 ∧ 203 < 209 ∧ 209 < 217 ∧ 217 < 221 ∧ 221 < 247 ∧ 247 < 299 ∧ 299 < 319 ∧ 319 < 323 ∧ 323 < 341 ∧ 341 < 391 ∧ 391 < 403 ∧ 403 < 437 ∧ 437 < 551 ∧ 551 < 589 ∧ 589 < 667) ∧ (7420738134810 / 6 + 7420738134810 / 10 + 7420738134810 / 14 + 7420738134810 / 15 + 7420738134810 / 21 + 7420738134810 / 22 + 7420738134810 / 26 + 7420738134810 / 33 + 7420738134810 / 34 + 7420738134810 / 35 + 7420738134810 / 38 + 7420738134810 / 39 + 7420738134810 / 46 + 7420738134810 / 51 + 7420738134810 / 55 + 7420738134810 / 57 + 7420738134810 / 62 + 7420738134810 / 65 + 7420738134810 / 69 + 7420738134810 / 74 + 7420738134810 / 77 + 7420738134810 / 85 + 7420738134810 / 91 + 7420738134810 / 93 + 7420738134810 / 95 + 7420738134810 / 111 + 7420738134810 / 119 + 7420738134810 / 133 + 7420738134810 / 145 + 7420738134810 / 161 + 7420738134810 / 185 + 7420738134810 / 187 + 7420738134810 / 203 + 7420738134810 / 209 + 7420738134810 / 217 + 7420738134810 / 221 + 7420738134810 / 247 + 7420738134810 / 259 + 7420738134810 / 299 + 7420738134810 / 341 + 7420738134810 / 403 + 7420738134810 / 407 + 7420738134810 / 481 + 7420738134810 / 551 + 7420738134810 / 589 + 7420738134810 / 629 + 7420738134810 / 703 = 28 * (7420738134810 / 29) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 62 ∧ 62 < 65 ∧ 65 < 69 ∧ 69 < 74 ∧ 74 < 77 ∧ 77 < 85 ∧ 85 < 91 ∧ 91 < 93 ∧ 93 < 95 ∧ 95 < 111 ∧ 111 < 119 ∧ 119 < 133 ∧ 133 < 145 ∧ 145 < 161 ∧ 161 < 185 ∧ 185 < 187 ∧ 187 < 203 ∧ 203 < 209 ∧ 209 < 217 ∧ 217 < 221 ∧ 221 < 247 ∧ 247 < 259 ∧ 259 < 299 ∧ 299 < 341 ∧ 341 < 403 ∧ 403 < 407 ∧ 407 < 481 ∧ 481 < 551 ∧ 551 < 589 ∧ 589 < 629 ∧ 629 < 703) := by
  decide

theorem valid_n30 : (930 / 62 + 930 / 93 + 930 / 155 = 930 / 30 ∧ 62 < 93 ∧ 93 < 155) ∧ (30 / 6 + 30 / 15 = 7 * (30 / 30) ∧ 6 < 15) ∧ (30030 / 14 + 30030 / 15 + 30030 / 21 + 30030 / 22 + 30030 / 26 + 30030 / 33 + 30030 / 35 + 30030 / 55 + 30030 / 77 + 30030 / 143 = 11 * (30030 / 30) ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 55 ∧ 55 < 77 ∧ 77 < 143) ∧ (30030 / 6 + 30030 / 15 + 30030 / 21 + 30030 / 22 + 30030 / 26 + 30030 / 33 + 30030 / 55 + 30030 / 77 + 30030 / 143 = 13 * (30030 / 30) ∧ 6 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 55 ∧ 55 < 77 ∧ 77 < 143) ∧ (30030 / 6 + 30030 / 10 + 30030 / 14 + 30030 / 21 + 30030 / 22 + 30030 / 26 + 30030 / 33 + 30030 / 35 + 30030 / 55 + 30030 / 77 + 30030 / 143 = 17 * (30030 / 30) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 55 ∧ 55 < 77 ∧ 77 < 143) ∧ (30030 / 6 + 30030 / 10 + 30030 / 14 + 30030 / 15 + 30030 / 21 + 30030 / 22 + 30030 / 26 + 30030 / 33 + 30030 / 35 + 30030 / 55 + 30030 / 77 + 30030 / 143 = 19 * (30030 / 30) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 35 ∧ 35 < 55 ∧ 55 < 77 ∧ 77 < 143) ∧ (223092870 / 6 + 223092870 / 10 + 223092870 / 14 + 223092870 / 15 + 223092870 / 21 + 223092870 / 22 + 223092870 / 26 + 223092870 / 33 + 223092870 / 34 + 223092870 / 35 + 223092870 / 39 + 223092870 / 46 + 223092870 / 51 + 223092870 / 57 + 223092870 / 65 + 223092870 / 85 + 223092870 / 91 + 223092870 / 133 + 223092870 / 253 + 223092870 / 323 + 223092870 / 391 + 223092870 / 437 = 23 * (223092870 / 30) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 57 ∧ 57 < 65 ∧ 65 < 85 ∧ 85 < 91 ∧ 91 < 133 ∧ 133 < 253 ∧ 253 < 323 ∧ 323 < 391 ∧ 391 < 437) ∧ (7420738134810 / 6 + 7420738134810 / 10 + 7420738134810 / 14 + 7420738134810 / 15 + 7420738134810 / 21 + 7420738134810 / 22 + 7420738134810 / 26 + 7420738134810 / 33 + 7420738134810 / 34 + 7420738134810 / 35 + 7420738134810 / 38 + 7420738134810 / 39 + 7420738134810 / 46 + 7420738134810 / 51 + 7420738134810 / 55 + 7420738134810 / 57 + 7420738134810 / 58 + 7420738134810 / 62 + 7420738134810 / 65 + 7420738134810 / 69 + 7420738134810 / 74 + 7420738134810 / 77 + 7420738134810 / 91 + 7420738134810 / 93 + 7420738134810 / 95 + 7420738134810 / 119 + 7420738134810 / 133 + 7420738134810 / 143 + 7420738134810 / 145 + 7420738134810 / 161 + 7420738134810 / 187 + 7420738134810 / 203 + 7420738134810 / 209 + 7420738134810 / 217 + 7420738134810 / 221 + 7420738134810 / 247 + 7420738134810 / 259 + 7420738134810 / 299 + 7420738134810 / 319 + 7420738134810 / 341 + 7420738134810 / 391 + 7420738134810 / 403 + 7420738134810 / 493 + 7420738134810 / 551 + 7420738134810 / 589 + 7420738134810 / 667 + 7420738134810 / 703 = 29 * (7420738134810 / 30) ∧ 6 < 10 ∧ 10 < 14 ∧ 14 < 15 ∧ 15 < 21 ∧ 21 < 22 ∧ 22 < 26 ∧ 26 < 33 ∧ 33 < 34 ∧ 34 < 35 ∧ 35 < 38 ∧ 38 < 39 ∧ 39 < 46 ∧ 46 < 51 ∧ 51 < 55 ∧ 55 < 57 ∧ 57 < 58 ∧ 58 < 62 ∧ 62 < 65 ∧ 65 < 69 ∧ 69 < 74 ∧ 74 < 77 ∧ 77 < 91 ∧ 91 < 93 ∧ 93 < 95 ∧ 95 < 119 ∧ 119 < 133 ∧ 133 < 143 ∧ 143 < 145 ∧ 145 < 161 ∧ 161 < 187 ∧ 187 < 203 ∧ 203 < 209 ∧ 209 < 217 ∧ 217 < 221 ∧ 221 < 247 ∧ 247 < 259 ∧ 259 < 299 ∧ 299 < 319 ∧ 319 < 341 ∧ 341 < 391 ∧ 391 < 403 ∧ 403 < 493 ∧ 493 < 551 ∧ 551 < 589 ∧ 589 < 667 ∧ 667 < 703) := by
  decide

theorem e306j_valid_board : valid_n2 ∧ valid_n3 ∧ valid_n5 ∧ valid_n6 ∧ valid_n7 ∧ valid_n10 ∧ valid_n11 ∧ valid_n13 ∧ valid_n14 ∧ valid_n15 ∧ valid_n17 ∧ valid_n19 ∧ valid_n21 ∧ valid_n22 ∧ valid_n23 ∧ valid_n26 ∧ valid_n29 ∧ valid_n30 :=
  ⟨valid_n2, valid_n3, valid_n5, valid_n6, valid_n7, valid_n10, valid_n11, valid_n13, valid_n14, valid_n15, valid_n17, valid_n19, valid_n21, valid_n22, valid_n23, valid_n26, valid_n29, valid_n30⟩

/-! ## §8 THE SWEEP-COMPLETE JUNCTURE THEOREM (kernel form): the
valid board (181 witnesses, decide-certified identities + distinctness,
every denominator a certified distinct-prime semiprime) AND the invalid
board (96 cells killed at any term count by the p-adic laws). The
277 reduced cells 0 < m/n < 1, n <= 30, are thereby fully classified:
representable ⟺ n squarefree — the weak-(m,n) validity condition driven
to its complete verdict at the sweep window. -/
theorem e306j_sweep_complete :
    e306j_valid_board ∧ e306j_invalid_board :=
  ⟨e306j_valid_board, e306j_invalid_board⟩

end E306J

#print axioms E306J.isPrimeSmall.of_bound
#print axioms E306J.prime2
#print axioms E306J.prime3
#print axioms E306J.prime5
#print axioms E306J.prime7
#print axioms E306J.prime11
#print axioms E306J.prime13
#print axioms E306J.prime17
#print axioms E306J.prime19
#print axioms E306J.prime23
#print axioms E306J.not_prime_4
#print axioms E306J.not_prime_6
#print axioms E306J.semiprimeD_cert_161
#print axioms E306J.semiprimeD_cert_253
#print axioms E306J.odd_mul
#print axioms E306J.mul2_split
#print axioms E306J.mul3_split
#print axioms E306J.mul_mod3_ne_zero
#print axioms E306J.mul5_split
#print axioms E306J.mul_mod5_ne_zero
#print axioms E306J.prime_eq_of_dvd_mod
#print axioms E306J.stripP_two
#print axioms E306J.stripP_three
#print axioms E306J.stripP_five
#print axioms E306J.lprod_strip_two
#print axioms E306J.lprod_strip_three
#print axioms E306J.lprod_strip_five
#print axioms E306J.mul3_mod9_ne
#print axioms E306J.mul5_mod25_ne
#print axioms E306J.no_rep_two_adic
#print axioms E306J.no_rep_three_adic
#print axioms E306J.no_rep_five_adic
#print axioms E306J.quarter_kill_any
#print axioms E306J.no_cell_3_4
#print axioms E306J.no_cell_2_9
#print axioms E306J.no_cell_7_25
#print axioms E306J.mass_23
#print axioms E306J.mass_29
#print axioms E306J.mass_31
#print axioms E306J.mass_23_bound
#print axioms E306J.mass_29_bound
#print axioms E306J.mass_31_bound
#print axioms E306J.jrep_1_10
#print axioms E306J.jrep_1_11
#print axioms E306J.jrep_1_13
#print axioms E306J.jrep_4_15
#print axioms E306J.jrep_5_21
#print axioms E306J.jrep_5_7
#print axioms E306J.jrep_7_10
#print axioms E306J.jrep_9_11
#print axioms E306J.jrep_16_21
#print axioms E306J.jrep_1_11_distinct
#print axioms E306J.jrep_5_7_distinct
#print axioms E306J.jrep_9_11_distinct
#print axioms E306J.e306j_juncture_board

#print axioms E306J.prime29
#print axioms E306J.prime31
#print axioms E306J.prime37
#print axioms E306J.semiprimeD_cert_58
#print axioms E306J.semiprimeD_cert_62
#print axioms E306J.semiprimeD_cert_74
#print axioms E306J.semiprimeD_cert_87
#print axioms E306J.semiprimeD_cert_93
#print axioms E306J.semiprimeD_cert_111
#print axioms E306J.semiprimeD_cert_145
#print axioms E306J.semiprimeD_cert_155
#print axioms E306J.semiprimeD_cert_185
#print axioms E306J.semiprimeD_cert_203
#print axioms E306J.semiprimeD_cert_217
#print axioms E306J.semiprimeD_cert_259
#print axioms E306J.semiprimeD_cert_319
#print axioms E306J.semiprimeD_cert_341
#print axioms E306J.semiprimeD_cert_377
#print axioms E306J.semiprimeD_cert_403
#print axioms E306J.semiprimeD_cert_407
#print axioms E306J.semiprimeD_cert_437
#print axioms E306J.semiprimeD_cert_481
#print axioms E306J.semiprimeD_cert_493
#print axioms E306J.semiprimeD_cert_527
#print axioms E306J.semiprimeD_cert_551
#print axioms E306J.semiprimeD_cert_589
#print axioms E306J.semiprimeD_cert_629
#print axioms E306J.semiprimeD_cert_667
#print axioms E306J.semiprimeD_cert_703
#print axioms E306J.semiprimeD_cert_713
#print axioms E306J.semiprimeD_cert_851
#print axioms E306J.semiprimeD_cert_899
#print axioms E306J.semiprimeD_cert_1073
#print axioms E306J.semiprimeD_cert_1147
#print axioms E306J.invalid_n4
#print axioms E306J.invalid_n8
#print axioms E306J.invalid_n9
#print axioms E306J.invalid_n12
#print axioms E306J.invalid_n16
#print axioms E306J.invalid_n18
#print axioms E306J.invalid_n20
#print axioms E306J.invalid_n24
#print axioms E306J.invalid_n25
#print axioms E306J.invalid_n27
#print axioms E306J.invalid_n28
#print axioms E306J.e306j_invalid_board
#print axioms E306J.valid_n2
#print axioms E306J.valid_n3
#print axioms E306J.valid_n5
#print axioms E306J.valid_n6
#print axioms E306J.valid_n7
#print axioms E306J.valid_n10
#print axioms E306J.valid_n11
#print axioms E306J.valid_n13
#print axioms E306J.valid_n14
#print axioms E306J.valid_n15
#print axioms E306J.valid_n17
#print axioms E306J.valid_n19
#print axioms E306J.valid_n21
#print axioms E306J.valid_n22
#print axioms E306J.valid_n23
#print axioms E306J.valid_n26
#print axioms E306J.valid_n29
#print axioms E306J.valid_n30
#print axioms E306J.e306j_valid_board
#print axioms E306J.e306j_sweep_complete

#eval "E306J_JUNCTURE_GREEN"
