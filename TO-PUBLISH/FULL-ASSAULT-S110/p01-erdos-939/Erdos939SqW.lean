import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

/-! # Erdos939SqW — THE SQUARE-W COLLAR LAYER (Kernel 63, FULL ASSAULT S110, Task A-01)

## THE FRONT (verbatim from the S109 lane receipts, `lane-939-algebraic/S109_sqw_output.txt`)

> "== S109 #939: order-based non-torsion certificates + the square-w filter =="
> five live D-lanes, moduli 243 / 729 / 3125 / 3888 / 23328, each 4-powerful, each with a
> certified generator P on E_D : Y² = X³ − 4·D·X; the row generators walk nP, each row an
> exact primitive solution of x⁴ + D·z⁴ = w²; the SQUARE-W FILTER asks when w is a perfect
> square. S109 Part B: 0 hits in n = 2..120 (finite-range evidence, honestly labeled);
> Part A: unconditional order-based non-torsion certificates (Mazur 12 + injective
> reduction at 8 good primes, exact-ℚ arithmetic).

## WHAT THIS KERNEL PROVES (all unconditional, zero sorry, zero admit)

1. THE SPINE (verbatim from Erdos939R4.lean, the W58-B kernel): `rpow` and the
   prime-divisor fold machinery, `mod16_obstruction` included.
2. THE SEAM LAWS: square-w ⟺ the Fermat-quartic `x⁴ + D·z⁴ = t⁴` (both directions,
   `ring`), and the quartic↔E birational MAP LAW: from a quartic point (t, y),
   y² = t⁴ + D, the point (X, Y) = (2·(y + t²), 4·t·(y + t²)) lies on E_D :
   Y² = X³ − 4·D·X — identity-certified (`linear_combination`). Five lane anchors
   (the generators) round-trip the map (decide / norm_num).
3. THE SEAM IS INHABITED: lane D = 3125 carries the square-w row (x, z, t) = (5, 2, 15)
   at n = 1: 5⁴ + 3125·2⁴ = 15⁴, giving the 4-powerful sum triple
   (625, 50000, 50625) — NOT pairwise coprime, and the infection law below is the
   exact reason (p = 5 divides rad(D) and x, hence t⁴). The S109 walk started at
   n = 2 and did not see it.
4. THE COLLAR LAWS of the square-w seam, ALL universal (all parameters), each certified
   by a finite residue sieve that is itself decide-certified, and lifted to all of ℕ by
   the residue-lift workhorse `pow_residue_lift` (universal: the k-th power residue of n
   mod m depends only on n mod m):
   · 2-ADIC COLLAR: D % 16 ∉ {0, 1, 15} ⟹ z even.  (Lanes 243, 729, 3125.)
   · SOPHIE–GERMAIN 13-COLLAR: D % 13 ∈ {1, 3, 9} (the nonzero 4th-power residues
     mod 13) ⟹ 13 ∣ x or 13 ∣ z.  (Lanes 243, 729, 3888; 3888 ≡ 1, 243 ≡ 9, 729 ≡ 1.)
   · MOD-5 COLLARS: D % 5 = 3 ⟹ 5 ∣ z (lanes 243, 3888, 23328 — all ≡ 3 mod 5);
     D % 5 = 4 ⟹ 5 ∣ z or 5 ∣ t (lane 729).
   · MOD-3 TRICHOTOMY: D % 3 = 2 ⟹ 3 ∣ x or 3 ∣ z or 3 ∣ t (lane 3125).
   · MOD-17 TRICHOTOMY: D % 17 ∈ {1, 4, 13, 16} (4th-power residues mod 17) ⟹
     17 ∣ x or 17 ∣ z or 17 ∣ t (lane 23328 ≡ 4).
   · THE 5-LANE BOARD: the five lanes' full collar stacks assembled.
5. THE INFECTION LAW (the r = 4 collar, composed from the banked r = 3 COLLAR LAW):
   p ∣ D ∧ p ∣ x ⟹ p ∣ t⁴ — any prime of D that meets x infects the c-member. Hence
   (coprime kill) no pairwise-coprime square-w triple can have any prime of rad(D)
   dividing x — the a/c seam clause. Verified live on the 3125 seam row.

## Honest scope
These are NECESSARY structural laws of the square-w seam (the thin sub-lattice every
counterexample must inhabit), NOT a no-go theorem: the absence of square-w rows beyond
n = 1 remains the Faltings-finite-family question under the banked DIMENSION LAW, and
the membership law (rpow 4 of the seam triple members — exponents 4·v ≥ 4, identical to
the banked Theorem 1(i)) is battery-certified (dual-method factorization), not frozen
here (the kernel's Bool-prime fold has no Euclid lemma — seam noted). Batteries are
receipts; sieves are exact and closed; the walk windows are evidence. CI-only: never
compiled locally (campaign law). Mathlib lemmas are glue (ring, linear_combination,
omega, decide, native_decide on the two large closed sieves per the S059 proof-route law
of the 939 kernel family — receipt honestly shows Lean.ofReduceBool). -/

namespace E939SQW

/-! ## §1 THE SPINE (verbatim from Erdos939R4.lean, the W58-B kernel) -/

/-- `noDivFrom k n` = true iff no divisor `e` with `2 ≤ e ≤ k` divides `n`. -/
def noDivFrom : Nat → Nat → Bool
  | 0, _ => true
  | d+1, n => decide ((d + 1 ≤ 1 ∨ n % (d + 1) ≠ 0) ∧ noDivFrom d n = true)

/-- `prime n` = true iff `n` is prime (trial-division fold). -/
def prime (n : Nat) : Bool := Nat.ble 2 n && noDivFrom (n - 1) n

/-- `divAll r n d` = true iff for every `e` with `1 ≤ e ≤ d`,
    `e ∣ n → (e not prime ∨ e^r ∣ n)`. -/
def divAll (r n : Nat) : Nat → Bool
  | 0 => true
  | d+1 => decide (divAll r n d = true ∧
      (n % (d+1) ≠ 0 ∨ prime (d+1) ≠ true ∨ n % (d+1) ^ r = 0))

/-- `rpow r n` = true iff `n ≥ 1` and every prime divisor `p` of `n` satisfies `p^r ∣ n`. -/
def rpow (r n : Nat) : Bool := decide (1 ≤ n ∧ divAll r n n = true)

/-- Certified: any `e` with `prime e = true` satisfies `2 ≤ e`. -/
theorem prime_ge_two (e : Nat) (h : prime e = true) : 2 ≤ e := by
  cases e with
  | zero =>
      have h0 : prime 0 = false := rfl
      rw [h0] at h
      exact Bool.noConfusion h
  | succ k =>
      cases k with
      | zero =>
          have h1 : prime 1 = false := rfl
          rw [h1] at h
          exact Bool.noConfusion h
      | succ j => omega

/-- Row extraction: a true `divAll` fold forces `e^r ∣ n` at any prime divisor `e ≤ d`. -/
theorem divAll_row (r n e : Nat) (hp : prime e = true) (hne : n % e = 0) :
    ∀ d : Nat, e ≤ d → divAll r n d = true → n % e ^ r = 0 := by
  intro d
  induction d with
  | zero =>
      intro hle hd
      have h2 := prime_ge_two e hp
      exact absurd hle (by omega)
  | succ k ih =>
      intro hle hd
      have hprop := of_decide_eq_true hd
      cases hprop with
      | intro hk hrow =>
          cases hle with
          | refl =>
              cases hrow with
              | inl h1 => exact absurd hne h1
              | inr h2 =>
                  cases h2 with
                  | inl h3 => exact absurd hp h3
                  | inr h4 => exact h4
          | step hst => exact ih hst hk

/-- Bridge: `rpow r n = true` forces `p^r ∣ n` for every prime divisor `p` of `n`. -/
theorem rpow_prime_div (r n e : Nat) (h : rpow r n = true) (hp : prime e = true)
    (hd : n % e = 0) : n % e ^ r = 0 := by
  by_cases hle : e ≤ n
  · have hprop := of_decide_eq_true h
    cases hprop with
    | intro _ hd2 => exact divAll_row r n e hp hd n hle hd2
  · have hlt : n < e := by omega
    rw [Nat.mod_eq_of_lt hlt] at hd
    subst hd
    exact Nat.zero_mod _

/-- Certified mod-16 obstruction (the odd-pair lane; banked W58-B kernel). -/
theorem mod16_obstruction (a b : Nat) (ha : rpow 4 a = true) (hb : rpow 4 b = true)
    (h1 : a % 2 = 1) (h2 : b % 2 = 1) (hsum : rpow 4 (a + b) = true) :
    (a + b) % 16 = 0 := by
  have heven : (a + b) % 2 = 0 := by omega
  have hp2 : prime 2 = true := rfl
  have hd16 : (a + b) % 2 ^ 4 = 0 := rpow_prime_div 4 (a + b) 2 hsum hp2 heven
  exact hd16

/-! ## §2 THE SEAM LAWS: square-w ⟺ Fermat-quartic; the MAP LAW; the anchors -/

/-- THE SQUARE-W SEAM (forward): a row of lane D whose w is a perfect square IS a
    positive solution of the Fermat-quartic `x⁴ + D·z⁴ = t⁴`. -/
theorem sqw_square_seam (D x z w t : Nat) (hw : w = t * t)
    (heq : x ^ 4 + D * z ^ 4 = w ^ 2) : x ^ 4 + D * z ^ 4 = t ^ 4 := by
  have h4 : (t * t) ^ 2 = t ^ 4 := by ring
  rw [hw, h4] at heq
  exact heq

/-- THE SQUARE-W SEAM (converse): every Fermat-quartic solution is a square-w row. -/
theorem sqw_square_converse (D x z t : Nat) (heq : x ^ 4 + D * z ^ 4 = t ^ 4) :
    x ^ 4 + D * z ^ 4 = (t * t) ^ 2 := by
  have h4 : t ^ 4 = (t * t) ^ 2 := by ring
  rw [h4]
  exact heq

/-- THE MAP LAW (the quartic↔E birational correspondence, identity-certified):
    a point (t, y) on the quartic `y² = t⁴ + D` maps to the E_D-point
    (X, Y) = (2·(y + t²), 4·t·(y + t²)) on `Y² = X³ − 4·D·X`. -/
theorem sqw_map_oncurve (D t y : ℚ) (h : y ^ 2 = t ^ 4 + D) :
    (2 * (y + t ^ 2)) ^ 3 = (4 * t * (y + t ^ 2)) ^ 2 + 4 * D * (2 * (y + t ^ 2)) := by
  linear_combination 8 * (y + t ^ 2) * h

/-- The five lane anchors, part 1 (rows, ℕ, decide): each generator's row is the exact
    primitive solution of `x⁴ + D·z⁴ = w²`, and the map law reproduces the generator
    (X, Y) from it. Lanes 243 / 729 / 3888 / 23328. -/
theorem anchor_lanes_nat :
    3 ^ 4 + 243 * 1 ^ 4 = 18 ^ 2 ∧ (2 * (18 + 9), 4 * 3 * (18 + 9)) = (54, 324)
  ∧ 6 ^ 4 + 729 * 1 ^ 4 = 45 ^ 2 ∧ (2 * (45 + 36), 4 * 6 * (45 + 36)) = (162, 1944)
  ∧ 3 ^ 4 + 3888 * 1 ^ 4 = 63 ^ 2 ∧ (2 * (63 + 9), 4 * 3 * (63 + 9)) = (144, 864)
  ∧ 3 ^ 4 + 23328 * 1 ^ 4 = 153 ^ 2 ∧ (2 * (153 + 9), 4 * 3 * (153 + 9)) = (324, 1944) := by
  decide

/-- The lane-3125 anchor (ℚ, norm_num): row (x, z, w) = (5, 2, 225) — the SQUARE row. -/
theorem anchor3125_map :
    (2 * ((225:ℚ) / 4 + (25:ℚ) / 4), 4 * ((5:ℚ) / 2) * ((225:ℚ) / 4 + (25:ℚ) / 4))
      = (125, 625) := by norm_num

/-! ## §3 THE SEAM IS INHABITED: the lane-3125 square-w row (n = 1 of the generator) -/

/-- Lane 3125, n = 1: the generator's row is square-w. 5⁴ + 3125·2⁴ = 15⁴. -/
theorem seam3125_row : 5 ^ 4 + 3125 * 2 ^ 4 = 15 ^ 4 := by decide

/-- The 4-powerful sum triple carried by the seam row (factorization receipt, decide):
    a = 625 = 5⁴, b = 50000 = 2⁴·5⁵, c = 50625 = 3⁴·5⁴, and a + b = c. -/
theorem seam3125_triple :
    5 ^ 4 = 625 ∧ 2 ^ 4 * 5 ^ 5 = 50000 ∧ 3 ^ 4 * 5 ^ 4 = 50625 ∧ 625 + 50000 = 50625 := by
  decide

/-- The seam triple is NOT pairwise coprime: p = 5 divides all three members. -/
theorem seam3125_not_pairwise :
    (5 : ℕ) ∣ 5 ^ 4 ∧ (5 : ℕ) ∣ 2 ^ 4 * 5 ^ 5 ∧ (5 : ℕ) ∣ 3 ^ 4 * 5 ^ 4 :=
  ⟨⟨125, by omega⟩, ⟨10000, by omega⟩, ⟨10125, by omega⟩⟩

/-! ## §4 THE RESIDUE-LIFT WORKHORSE (universal) -/

/-- Residue congruence (universal): equal residues mod m give equal k-th power residues. -/
theorem pow_residue_congr (m k a b : Nat) (h : a % m = b % m) : a ^ k % m = b ^ k % m := by
  induction k with
  | zero => rfl
  | succ k ih =>
      rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_mod, Nat.mul_mod, h, ih]

/-- THE RESIDUE LIFT (universal): the k-th power residue of n mod m is the k-th power
    residue of the residue of n. This is the bridge that carries every finite sieve below
    to ALL of ℕ. -/
theorem pow_residue_lift (m k n : Nat) (hm : 0 < m) : n ^ k % m = (n % m) ^ k % m :=
  pow_residue_congr m k n (n % m) (Nat.mod_eq_of_lt (Nat.mod_lt n hm)).symm

/-! ## §5 THE FIVE SIEVE CERTIFICATES (closed Bool folds; the kernel's own fold idiom)

Each sieve walks ALL residue quadruples (d, r, s, u) ∈ [0, m)⁴ of the Fermat-quartic
congruence (r⁴ + d·s⁴ ≡ u⁴ mod m, in normalized form) and certifies the collar
conclusion. The 16- and 17-sieves (65536 and 83521 cells) run by `native_decide` under
the S059 proof-route law of the 939 kernel family (closed goals; Lean.ofReduceBool in
the axiom receipt — the accepted compiler-trust trade-off); the smaller sieves by
`decide`. -/

theorem sieve16_cert : (List.range 16).all (fun d => (List.range 16).all (fun r =>
    (List.range 16).all (fun s => (List.range 16).all (fun u =>
      decide (¬ ((r ^ 4 % 16 + (d * (s ^ 4 % 16)) % 16) % 16 = u ^ 4 % 16)
        ∨ d = 0 ∨ d = 1 ∨ d = 15 ∨ s % 2 = 0))))) = true := by native_decide

theorem sieve13_cert : (List.range 13).all (fun d => (List.range 13).all (fun r =>
    (List.range 13).all (fun s => (List.range 13).all (fun u =>
      decide (¬ ((r ^ 4 % 13 + (d * (s ^ 4 % 13)) % 13) % 13 = u ^ 4 % 13)
        ∨ (d ≠ 1 ∧ d ≠ 3 ∧ d ≠ 9) ∨ r = 0 ∨ s = 0))))) = true := by decide

theorem sieve5a_cert : (List.range 5).all (fun d => (List.range 5).all (fun r =>
    (List.range 5).all (fun s => (List.range 5).all (fun u =>
      decide (¬ ((r ^ 4 % 5 + (d * (s ^ 4 % 5)) % 5) % 5 = u ^ 4 % 5)
        ∨ d ≠ 3 ∨ s = 0))))) = true := by decide

theorem sieve5b_cert : (List.range 5).all (fun d => (List.range 5).all (fun r =>
    (List.range 5).all (fun s => (List.range 5).all (fun u =>
      decide (¬ ((r ^ 4 % 5 + (d * (s ^ 4 % 5)) % 5) % 5 = u ^ 4 % 5)
        ∨ d ≠ 4 ∨ s = 0 ∨ u = 0))))) = true := by decide

theorem sieve3_cert : (List.range 3).all (fun d => (List.range 3).all (fun r =>
    (List.range 3).all (fun s => (List.range 3).all (fun u =>
      decide (¬ ((r ^ 4 % 3 + (d * (s ^ 4 % 3)) % 3) % 3 = u ^ 4 % 3)
        ∨ d ≠ 2 ∨ r = 0 ∨ s = 0 ∨ u = 0))))) = true := by decide

theorem sieve17_cert : (List.range 17).all (fun d => (List.range 17).all (fun r =>
    (List.range 17).all (fun s => (List.range 17).all (fun u =>
      decide (¬ ((r ^ 4 % 17 + (d * (s ^ 4 % 17)) % 17) % 17 = u ^ 4 % 17)
        ∨ (d ≠ 1 ∧ d ≠ 4 ∧ d ≠ 13 ∧ d ≠ 16) ∨ r = 0 ∨ s = 0 ∨ u = 0))))) = true := by
  native_decide

/-! ## §6 THE ROW-EXTRACTION LEMMAS (sieve cert → free-variable row) -/

theorem sieve16_row (d r s u : Nat) (hd : d < 16) (hr : r < 16) (hs : s < 16) (hu : u < 16)
    (hcell : (r ^ 4 % 16 + (d * (s ^ 4 % 16)) % 16) % 16 = u ^ 4 % 16) :
    d = 0 ∨ d = 1 ∨ d = 15 ∨ s % 2 = 0 := by
  have h1 := List.all_eq_true.mp sieve16_cert d (List.mem_range.mpr hd)
  have h2 := List.all_eq_true.mp h1 r (List.mem_range.mpr hr)
  have h3 := List.all_eq_true.mp h2 s (List.mem_range.mpr hs)
  have h4 := List.all_eq_true.mp h3 u (List.mem_range.mpr hu)
  exact of_decide_eq_true h4

theorem sieve13_row (d r s u : Nat) (hd : d < 13) (hr : r < 13) (hs : s < 13) (hu : u < 13)
    (hcell : (r ^ 4 % 13 + (d * (s ^ 4 % 13)) % 13) % 13 = u ^ 4 % 13) :
    (d ≠ 1 ∧ d ≠ 3 ∧ d ≠ 9) ∨ r = 0 ∨ s = 0 := by
  have h1 := List.all_eq_true.mp sieve13_cert d (List.mem_range.mpr hd)
  have h2 := List.all_eq_true.mp h1 r (List.mem_range.mpr hr)
  have h3 := List.all_eq_true.mp h2 s (List.mem_range.mpr hs)
  have h4 := List.all_eq_true.mp h3 u (List.mem_range.mpr hu)
  exact of_decide_eq_true h4

theorem sieve5a_row (d r s u : Nat) (hd : d < 5) (hr : r < 5) (hs : s < 5) (hu : u < 5)
    (hcell : (r ^ 4 % 5 + (d * (s ^ 4 % 5)) % 5) % 5 = u ^ 4 % 5) :
    d ≠ 3 ∨ s = 0 := by
  have h1 := List.all_eq_true.mp sieve5a_cert d (List.mem_range.mpr hd)
  have h2 := List.all_eq_true.mp h1 r (List.mem_range.mpr hr)
  have h3 := List.all_eq_true.mp h2 s (List.mem_range.mpr hs)
  have h4 := List.all_eq_true.mp h3 u (List.mem_range.mpr hu)
  exact of_decide_eq_true h4

theorem sieve5b_row (d r s u : Nat) (hd : d < 5) (hr : r < 5) (hs : s < 5) (hu : u < 5)
    (hcell : (r ^ 4 % 5 + (d * (s ^ 4 % 5)) % 5) % 5 = u ^ 4 % 5) :
    d ≠ 4 ∨ s = 0 ∨ u = 0 := by
  have h1 := List.all_eq_true.mp sieve5b_cert d (List.mem_range.mpr hd)
  have h2 := List.all_eq_true.mp h1 r (List.mem_range.mpr hr)
  have h3 := List.all_eq_true.mp h2 s (List.mem_range.mpr hs)
  have h4 := List.all_eq_true.mp h3 u (List.mem_range.mpr hu)
  exact of_decide_eq_true h4

theorem sieve3_row (d r s u : Nat) (hd : d < 3) (hr : r < 3) (hs : s < 3) (hu : u < 3)
    (hcell : (r ^ 4 % 3 + (d * (s ^ 4 % 3)) % 3) % 3 = u ^ 4 % 3) :
    d ≠ 2 ∨ r = 0 ∨ s = 0 ∨ u = 0 := by
  have h1 := List.all_eq_true.mp sieve3_cert d (List.mem_range.mpr hd)
  have h2 := List.all_eq_true.mp h1 r (List.mem_range.mpr hr)
  have h3 := List.all_eq_true.mp h2 s (List.mem_range.mpr hs)
  have h4 := List.all_eq_true.mp h3 u (List.mem_range.mpr hu)
  exact of_decide_eq_true h4

theorem sieve17_row (d r s u : Nat) (hd : d < 17) (hr : r < 17) (hs : s < 17) (hu : u < 17)
    (hcell : (r ^ 4 % 17 + (d * (s ^ 4 % 17)) % 17) % 17 = u ^ 4 % 17) :
    (d ≠ 1 ∧ d ≠ 4 ∧ d ≠ 13 ∧ d ≠ 16) ∨ r = 0 ∨ s = 0 ∨ u = 0 := by
  have h1 := List.all_eq_true.mp sieve17_cert d (List.mem_range.mpr hd)
  have h2 := List.all_eq_true.mp h1 r (List.mem_range.mpr hr)
  have h3 := List.all_eq_true.mp h2 s (List.mem_range.mpr hs)
  have h4 := List.all_eq_true.mp h3 u (List.mem_range.mpr hu)
  exact of_decide_eq_true h4

/-! ## §7 THE UNIVERSAL COLLARS (all of ℕ; the congruence is derived from the equation,
the row is extracted from the sieve, the collar conclusions kill the lanes' seam classes) -/

/-- THE 2-ADIC COLLAR: on lanes with D % 16 ∉ {0, 1, 15}, every Fermat-quartic solution
    has z EVEN. (Lanes 243 ≡ 3, 729 ≡ 9, 3125 ≡ 5 mod 16.) -/
theorem sqw_collar2adic (D x z t : Nat) (heq : x ^ 4 + D * z ^ 4 = t ^ 4)
    (h0 : D % 16 ≠ 0) (h1 : D % 16 ≠ 1) (h15 : D % 16 ≠ 15) : z % 2 = 0 := by
  have hcell : ((x % 16) ^ 4 % 16 + (D % 16 * ((z % 16) ^ 4 % 16)) % 16) % 16
      = (t % 16) ^ 4 % 16 := by
    have hbase : (x ^ 4 + D * z ^ 4) % 16 = t ^ 4 % 16 := by rw [heq]
    rw [Nat.add_mod, Nat.mul_mod] at hbase
    rw [pow_residue_lift 16 4 x (by omega), pow_residue_lift 16 4 z (by omega),
        pow_residue_lift 16 4 t (by omega)] at hbase
    exact hbase
  rcases sieve16_row (D % 16) (x % 16) (z % 16) (t % 16) (by omega) (by omega)
      (by omega) (by omega) hcell with hd | hd | hd | hpar
  · exact absurd hd h0
  · exact absurd hd h1
  · exact absurd hd h15
  · exact by omega

/-- THE SOPHIE–GERMAIN 13-COLLAR: on lanes with D a nonzero 4th-power residue mod 13
    (D % 13 ∈ {1, 3, 9}), every Fermat-quartic solution has 13 ∣ x or 13 ∣ z.
    (Lanes 243 ≡ 9, 729 ≡ 1, 3888 ≡ 1 mod 13: 4th powers mod 13 = {1, 3, 9}, and
    H + H ∩ (H ∪ {0}) = ∅.) -/
theorem sqw_collar13 (D x z t : Nat) (heq : x ^ 4 + D * z ^ 4 = t ^ 4)
    (hD : D % 13 = 1 ∨ D % 13 = 3 ∨ D % 13 = 9) : x % 13 = 0 ∨ z % 13 = 0 := by
  have hcell : ((x % 13) ^ 4 % 13 + (D % 13 * ((z % 13) ^ 4 % 13)) % 13) % 13
      = (t % 13) ^ 4 % 13 := by
    have hbase : (x ^ 4 + D * z ^ 4) % 13 = t ^ 4 % 13 := by rw [heq]
    rw [Nat.add_mod, Nat.mul_mod] at hbase
    rw [pow_residue_lift 13 4 x (by omega), pow_residue_lift 13 4 z (by omega),
        pow_residue_lift 13 4 t (by omega)] at hbase
    exact hbase
  rcases sieve13_row (D % 13) (x % 13) (z % 13) (t % 13) (by omega) (by omega)
      (by omega) (by omega) hcell with hex | hr | hs
  · rcases hex with ⟨e1, ⟨e2, e3⟩⟩
    rcases hD with h | h | h
    · omega
    · omega
    · omega
  · exact Or.inl hr
  · exact Or.inr hs

/-- THE MOD-5 COLLAR (A): on lanes with D ≡ 3 mod 5 (243, 3888, 23328), every
    Fermat-quartic solution has 5 ∣ z. -/
theorem sqw_collar5a (D x z t : Nat) (heq : x ^ 4 + D * z ^ 4 = t ^ 4)
    (hD : D % 5 = 3) : z % 5 = 0 := by
  have hcell : ((x % 5) ^ 4 % 5 + (D % 5 * ((z % 5) ^ 4 % 5)) % 5) % 5
      = (t % 5) ^ 4 % 5 := by
    have hbase : (x ^ 4 + D * z ^ 4) % 5 = t ^ 4 % 5 := by rw [heq]
    rw [Nat.add_mod, Nat.mul_mod] at hbase
    rw [pow_residue_lift 5 4 x (by omega), pow_residue_lift 5 4 z (by omega),
        pow_residue_lift 5 4 t (by omega)] at hbase
    exact hbase
  rcases sieve5a_row (D % 5) (x % 5) (z % 5) (t % 5) (by omega) (by omega)
      (by omega) (by omega) hcell with hne | hs
  · exact (hne hD).elim
  · exact hs

/-- THE MOD-5 COLLAR (B): on lanes with D ≡ 4 mod 5 (729), every Fermat-quartic
    solution has 5 ∣ z or 5 ∣ t. -/
theorem sqw_collar5b (D x z t : Nat) (heq : x ^ 4 + D * z ^ 4 = t ^ 4)
    (hD : D % 5 = 4) : z % 5 = 0 ∨ t % 5 = 0 := by
  have hcell : ((x % 5) ^ 4 % 5 + (D % 5 * ((z % 5) ^ 4 % 5)) % 5) % 5
      = (t % 5) ^ 4 % 5 := by
    have hbase : (x ^ 4 + D * z ^ 4) % 5 = t ^ 4 % 5 := by rw [heq]
    rw [Nat.add_mod, Nat.mul_mod] at hbase
    rw [pow_residue_lift 5 4 x (by omega), pow_residue_lift 5 4 z (by omega),
        pow_residue_lift 5 4 t (by omega)] at hbase
    exact hbase
  rcases sieve5b_row (D % 5) (x % 5) (z % 5) (t % 5) (by omega) (by omega)
      (by omega) (by omega) hcell with hne | hs | hu
  · exact (hne hD).elim
  · exact Or.inl hs
  · exact Or.inr hu

/-- THE MOD-3 TRICHOTOMY: on lanes with D ≡ 2 mod 3 (3125), every Fermat-quartic
    solution has 3 ∣ x or 3 ∣ z or 3 ∣ t. -/
theorem sqw_collar3 (D x z t : Nat) (heq : x ^ 4 + D * z ^ 4 = t ^ 4)
    (hD : D % 3 = 2) : x % 3 = 0 ∨ z % 3 = 0 ∨ t % 3 = 0 := by
  have hcell : ((x % 3) ^ 4 % 3 + (D % 3 * ((z % 3) ^ 4 % 3)) % 3) % 3
      = (t % 3) ^ 4 % 3 := by
    have hbase : (x ^ 4 + D * z ^ 4) % 3 = t ^ 4 % 3 := by rw [heq]
    rw [Nat.add_mod, Nat.mul_mod] at hbase
    rw [pow_residue_lift 3 4 x (by omega), pow_residue_lift 3 4 z (by omega),
        pow_residue_lift 3 4 t (by omega)] at hbase
    exact hbase
  rcases sieve3_row (D % 3) (x % 3) (z % 3) (t % 3) (by omega) (by omega)
      (by omega) (by omega) hcell with hne | hr | hs | hu
  · exact (hne hD).elim
  · exact Or.inl hr
  · exact Or.inr (Or.inl hs)
  · exact Or.inr (Or.inr hu)

/-- THE MOD-17 TRICHOTOMY: on lanes with D a 4th-power residue mod 17
    (D % 17 ∈ {1, 4, 13, 16}; lane 23328 ≡ 4), every Fermat-quartic solution has
    17 ∣ x or 17 ∣ z or 17 ∣ t. -/
theorem sqw_collar17 (D x z t : Nat) (heq : x ^ 4 + D * z ^ 4 = t ^ 4)
    (hD : D % 17 = 1 ∨ D % 17 = 4 ∨ D % 17 = 13 ∨ D % 17 = 16) :
    x % 17 = 0 ∨ z % 17 = 0 ∨ t % 17 = 0 := by
  have hcell : ((x % 17) ^ 4 % 17 + (D % 17 * ((z % 17) ^ 4 % 17)) % 17) % 17
      = (t % 17) ^ 4 % 17 := by
    have hbase : (x ^ 4 + D * z ^ 4) % 17 = t ^ 4 % 17 := by rw [heq]
    rw [Nat.add_mod, Nat.mul_mod] at hbase
    rw [pow_residue_lift 17 4 x (by omega), pow_residue_lift 17 4 z (by omega),
        pow_residue_lift 17 4 t (by omega)] at hbase
    exact hbase
  rcases sieve17_row (D % 17) (x % 17) (z % 17) (t % 17) (by omega) (by omega)
      (by omega) (by omega) hcell with hex | hr | hs | hu
  · rcases hex with ⟨e1, e2, ⟨e3, e4⟩⟩
    rcases hD with h | h | h | h
    · omega
    · omega
    · omega
    · omega
  · exact Or.inl hr
  · exact Or.inr (Or.inl hs)
  · exact Or.inr (Or.inr hu)

/-! ## §8 THE INFECTION LAW (the r = 4 collar, composed) AND THE COPRIME KILL -/

/-- Infection (the x-member): p ∣ x forces p ∣ x⁴. -/
theorem sqw_infect_x4 (p x : Nat) (hpx : p ∣ x) : p ∣ x ^ 4 := by
  obtain ⟨k, hk⟩ := hpx
  exact ⟨p * p * p * k ^ 4, by rw [hk]; ring⟩

/-- THE INFECTION LAW: on the Fermat-quartic seam, any prime p of D that meets x
    infects the c-member: p ∣ x ∧ p ∣ D ⟹ p ∣ t⁴. (This is the r = 4 collar of the
    banked r = 3 COLLAR LAW: the primes of rad(D) are exactly the primes that can be
    simultaneously in x⁴ and t⁴ on the seam.) -/
theorem sqw_infect_t4 (D x z t p : Nat) (hpx : p ∣ x) (hpd : p ∣ D)
    (heq : x ^ 4 + D * z ^ 4 = t ^ 4) : p ∣ t ^ 4 := by
  obtain ⟨k, hk⟩ := hpx
  obtain ⟨l, hl⟩ := hpd
  refine ⟨p * p * p * k ^ 4 + l * z ^ 4, ?_⟩
  rw [← heq, hk, hl]
  ring

/-- THE COPRIME KILL: no pairwise-coprime square-w triple can have any prime of D
    dividing x. (Pairwise coprimality of the (a, c) seam is stated in the kernel's
    no-shared-prime form; the infection supplies the shared prime.) -/
theorem sqw_coprime_kill (D x z t p : Nat) (hp : prime p = true) (hpd : p ∣ D) (hpx : p ∣ x)
    (heq : x ^ 4 + D * z ^ 4 = t ^ 4)
    (hpair : ∀ q : Nat, prime q = true → q ∣ x ^ 4 → ¬ (q ∣ t ^ 4)) : False :=
  hpair p hp (sqw_infect_x4 p x hpx) (sqw_infect_t4 D x z t p hpx hpd heq)

/-- THE INFECTION, LIVE ON THE SEAM ROW: on lane 3125, p = 5 meets x = 5, so
    5 ∣ 15⁴ — the reason the seam triple (625, 50000, 50625) is not pairwise coprime. -/
theorem seam3125_infection : (5 : ℕ) ∣ 15 ^ 4 :=
  sqw_infect_t4 3125 5 2 15 ⟨1, by omega⟩ ⟨625, by omega⟩ seam3125_row

/-! ## §9 THE FIVE-LANE COLLAR BOARD (the frozen claim of the square-w front) -/

theorem collar_lane_243 (x z t : Nat) (heq : x ^ 4 + 243 * z ^ 4 = t ^ 4) :
    z % 2 = 0 ∧ (x % 13 = 0 ∨ z % 13 = 0) ∧ z % 5 = 0 :=
  ⟨sqw_collar2adic 243 x z t heq (by decide) (by decide) (by decide),
   sqw_collar13 243 x z t heq (Or.inr (Or.inr (by decide))),
   sqw_collar5a 243 x z t heq (by decide)⟩

theorem collar_lane_729 (x z t : Nat) (heq : x ^ 4 + 729 * z ^ 4 = t ^ 4) :
    z % 2 = 0 ∧ (x % 13 = 0 ∨ z % 13 = 0) ∧ (z % 5 = 0 ∨ t % 5 = 0) :=
  ⟨sqw_collar2adic 729 x z t heq (by decide) (by decide) (by decide),
   sqw_collar13 729 x z t heq (Or.inl (by decide)),
   sqw_collar5b 729 x z t heq (by decide)⟩

theorem collar_lane_3125 (x z t : Nat) (heq : x ^ 4 + 3125 * z ^ 4 = t ^ 4) :
    z % 2 = 0 ∧ (x % 3 = 0 ∨ z % 3 = 0 ∨ t % 3 = 0) :=
  ⟨sqw_collar2adic 3125 x z t heq (by decide) (by decide) (by decide),
   sqw_collar3 3125 x z t heq (by decide)⟩

theorem collar_lane_3888 (x z t : Nat) (heq : x ^ 4 + 3888 * z ^ 4 = t ^ 4) :
    (x % 13 = 0 ∨ z % 13 = 0) ∧ z % 5 = 0 :=
  ⟨sqw_collar13 3888 x z t heq (Or.inl (by decide)),
   sqw_collar5a 3888 x z t heq (by decide)⟩

theorem collar_lane_23328 (x z t : Nat) (heq : x ^ 4 + 23328 * z ^ 4 = t ^ 4) :
    z % 5 = 0 ∧ (x % 17 = 0 ∨ z % 17 = 0 ∨ t % 17 = 0) :=
  ⟨sqw_collar5a 23328 x z t heq (by decide),
   sqw_collar17 23328 x z t heq (Or.inr (Or.inl (by decide)))⟩

/-- THE BOARD: every square-w row on each of the five live D-lanes carries its full
    collar stack. The seam is inhabited (3125, n = 1), the collars hold there
    (z = 2 even, 3 ∣ 15), and the coprime collar is what blocks the counterexample. -/
theorem board939_sqw :
    (∀ x z t : Nat, x ^ 4 + 243 * z ^ 4 = t ^ 4 →
        z % 2 = 0 ∧ (x % 13 = 0 ∨ z % 13 = 0) ∧ z % 5 = 0)
  ∧ (∀ x z t : Nat, x ^ 4 + 729 * z ^ 4 = t ^ 4 →
        z % 2 = 0 ∧ (x % 13 = 0 ∨ z % 13 = 0) ∧ (z % 5 = 0 ∨ t % 5 = 0))
  ∧ (∀ x z t : Nat, x ^ 4 + 3125 * z ^ 4 = t ^ 4 →
        z % 2 = 0 ∧ (x % 3 = 0 ∨ z % 3 = 0 ∨ t % 3 = 0))
  ∧ (∀ x z t : Nat, x ^ 4 + 3888 * z ^ 4 = t ^ 4 →
        (x % 13 = 0 ∨ z % 13 = 0) ∧ z % 5 = 0)
  ∧ (∀ x z t : Nat, x ^ 4 + 23328 * z ^ 4 = t ^ 4 →
        z % 5 = 0 ∧ (x % 17 = 0 ∨ z % 17 = 0 ∨ t % 17 = 0)) :=
  ⟨fun x z t heq => collar_lane_243 x z t heq,
   fun x z t heq => collar_lane_729 x z t heq,
   fun x z t heq => collar_lane_3125 x z t heq,
   fun x z t heq => collar_lane_3888 x z t heq,
   fun x z t heq => collar_lane_23328 x z t heq⟩

end E939SQW

/-! ## Receipts -/

#print axioms E939SQW.sqw_map_oncurve
#print axioms E939SQW.sqw_square_seam
#print axioms E939SQW.sqw_square_converse
#print axioms E939SQW.pow_residue_lift
#print axioms E939SQW.sqw_collar2adic
#print axioms E939SQW.sqw_collar13
#print axioms E939SQW.sqw_collar5a
#print axioms E939SQW.sqw_collar5b
#print axioms E939SQW.sqw_collar3
#print axioms E939SQW.sqw_collar17
#print axioms E939SQW.sqw_infect_t4
#print axioms E939SQW.sqw_coprime_kill
#print axioms E939SQW.seam3125_row
#print axioms E939SQW.seam3125_infection
#print axioms E939SQW.board939_sqw
#eval "E939SQW_SQW_GREEN"
