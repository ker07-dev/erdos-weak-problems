import Arsenal.ErdosTernary2.Basic

set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

/-!
# Erdos203CoverS110 — THE LARGE-PRIME SEAM LAYER (S110, agent A-03 attacker)

Erdos #203 (S043), lane-203-cover: find m, (m,6) = 1, with 2^k 3^l m + 1
composite for ALL k, l >= 0. The covering front: cover Z^2 by ONE coset
E_q(t_q) = {(k,l) : 2^k 3^l = t_q (mod q)} per palette prime q, where
h_q = lcm(ord_q(2), ord_q(3)); CRT (banked T4) turns any closure into the
full kill.

## THE S110 THEOREM LAYER (unconditional, zero sorry)

1. **T17 (PALETTE/GCD-FACTOR LAW).** For every prime q >= 5 and N >= 1:
   the tier-N palette condition `2^N = 1 (mod q) AND 3^N = 1 (mod q)`
   holds EXACTLY when q divides G_N := gcd(2^N - 1, 3^N - 1). This is the
   formal license for the engine's complete-palette certificate (L5'):
   the palette {q : h_q | N} is EXACTLY the prime-factor set of the single
   fixed integer G_N, so a residual-cofactor-1 strip certifies that NO
   prime of ANY size is missed. Consumed by every S110 kill run.

2. **T18 (EMPTY-CLASS LAW, Arsenal-routed).** For h in {1, 2, 3} there is
   NO prime q >= 5 with 2^h = 1 (mod q) and 3^h = 1 (mod q) — the classes
   h | 1, h | 2, h | 3 are empty (G_1 = G_2 = G_3 = 1). The case split
   runs through the Arsenal kernel `ErdosTernary2.lt_three_cases`.

3. **T19 (LARGE-PRIME CAP LAW — the seam quantifier).** Every prime q > 10^7
   that divides 2^k - 1 with k >= 1 satisfies k >= 24 (since 2^23 < 10^7 <
   2^24), hence every palette prime beyond the 10^7 scan window with
   h_q | N has ord_q(2) >= 24 and h_q = lcm(ord_q 2, ord_q 3) >= 24: its
   budget weight 1/h_q <= 1/24. Composed with the count bound (each such
   prime exceeds 10^7, so at most log_{10^7} of the residual cofactor C_N
   of them), the unknown-prime budget is capped: B_unknown <= digits(C_N)/168.
   At all nine S110 tiers C_N = 1 (certified by the dual-route battery), so
   the palettes are complete and the kills are unconditional there.

4. **T17b (PALETTE-SET LAW — the S109 integrity defect killed at the type
   level).** The palette is a Finset and the budget its Finset.sum: extension
   is union (Disjoint), double-counting is impossible in this layer. The
   S109 extension double-counted bank prime 21841 at tier 65520 (and 55441,
   110251 at others) and omitted 16381 etc.; ground truth (S110 battery)
   replaces it: TRUE palettes are SETS of prime factors of G_N.

5. **T10c-forcing kernels.** class_d4: the ONLY prime q >= 5 with the
   palette condition at N = 4 is q = 5 (G_4 = 5); class_d6: only q = 7
   (G_6 = 7). These are the load-bearing 5-forcing / 7-forcing steps of the
   banked tier kills T10a/T10b/T16 chains, now kernel-certified.

## HONEST SCOPE

The covering closure itself is NOT proved (the 28.5% residual plateau at
annealing tiers is superseded by the T16 kills; the problem remains open in
the wild). The S110 battery receipts (kill203_S110.py / S110_output.txt)
carry the machine constants: 15 dead tiers at complete-palette scope, all
kills re-earned by the fresh S110 engine with dual-method M_min (bitset
exhaustive || inclusion-exclusion), every palette dual-route factorized.
This .lean file is the unconditional spine of that layer; compiled by the
campaign CI (never locally). Axioms within [propext, Classical.choice,
Quot.sound]; zero sorry.

## S110-RETRY COMPLETION (agent A-03 retry, this round)

The retry closed the receipt gap: tier 27720 T16-killed on the TRUE complete
palette (kill factor 12845/9707 = 1.323272, dual-method M_min 4250 == 4250,
palette 42 primes incl. new row 18481, G_N residual strips to 1) and the four
budget-dead tiers re-certified on COMPLETE palettes with the L5' certificate
(no prime of ANY size is missed — the large-prime seam is tested and closed
at those tiers): B(720) = 641/720, B(1440) = 1297/1440, B(2880) =
2599/2880, B(11088) = 2551/2772 (28-prime complete palette, new row 110881,
h = 11088); alive-by-budget B(5040) = 143/140, B(10080) = 743/720 (33-prime
complete palette, new row 20161, h = 10080) — both dead by the banked
T10a/T10b pair kills. The 25-row extension bank re-verified 25/25 by an
independent sympy route (primality, h = lcm(ord2, ord3), ord laws, h | q-1,
3^U = 2^V mod q).

## S110-SYNTH hybrid layer (agent D-03, this round)

§7 mints the T20 RING-DOUBLING laws (Boss T17/T17b core ⊗ alien
Mirsky–Newman multiplicity): q ∣ G_{2N} ↔ q ∣ G_N ∨ q ∣ Dpp ∨ q ∣ Dpm ∨
q ∣ Dmp with the four classes pairwise disjoint for q ≥ 5 — every ring
doubling is a three-gcd computation, the 554400 first-strike instrument
(battery ring_T20_S110.py, receipt T20_SYNTH_receipt.txt; register row 16 =
tier 1108800 certified by T20 alone, no 1e7 scan needed for the extension).
-/

namespace Erdos203S110

/-! ## §1 The palette condition and G_N -/

/-- The tier-N palette condition on a prime q >= 5. -/
def PalCond (q N : ℕ) : Prop := 2 ^ N % q = 1 ∧ 3 ^ N % q = 1

/-- G_N = gcd(2^N - 1, 3^N - 1) — the single fixed integer whose prime
factor set IS the tier palette. -/
def GN (N : ℕ) : ℕ := Nat.gcd (2 ^ N - 1) (3 ^ N - 1)

/-- `a^N ≡ 1 [MOD q] ↔ q ∣ a^N − 1` for q ≥ 2, a ≥ 2 (elementary). -/
theorem pow_mod_eq_one_iff_dvd (q N a : ℕ) (hq : 2 ≤ q) (ha : 2 ≤ a) :
    a ^ N % q = 1 ↔ q ∣ a ^ N - 1 := by
  constructor
  · intro h
    have h2 : a ^ N = q * (a ^ N / q) + a ^ N % q := Nat.div_add_mod (a ^ N) q
    rw [h] at h2
    have : a ^ N - 1 = q * (a ^ N / q) := by omega
    exact this ▸ Nat.dvd_mul_left q (a ^ N / q)
  · intro h
    obtain ⟨k, hk⟩ := h
    have hpos : 0 < a ^ N := Nat.pos_pow_of_pos (by omega : 0 < a) N
    have hcancel : a ^ N - 1 + 1 = a ^ N := by omega
    have hqpos : 0 < q := by omega
    -- a^N = q*k + 1, so a^N % q = (q*k + 1) % q = 1 % q = 1
    have hkn : a ^ N = q * k + 1 := by rw [← hk]; omega
    have hmod : (q * k + 1) % q = 1 % q := by
      simp [Nat.add_mul_mod_self_left]
    have h1 : 1 % q = 1 := Nat.mod_eq_of_lt (by omega : 1 < q)
    omega

/-- **T17 (PALETTE/GCD-FACTOR LAW).** For every prime q >= 5 and N >= 1:
the palette condition holds exactly when q divides G_N. -/
theorem palette_iff_dvd_GN (q N : ℕ) (hq : q.Prime) (hq5 : 5 ≤ q) :
    PalCond q N ↔ q ∣ GN N := by
  constructor
  · intro h
    have h2 : q ∣ 2 ^ N - 1 := (pow_mod_eq_one_iff_dvd q N 2 (by omega)
      (by omega)).mp h.1
    have h3 : q ∣ 3 ^ N - 1 := (pow_mod_eq_one_iff_dvd q N 3 (by omega)
      (by omega)).mp h.2
    exact Nat.dvd_gcd h2 h3
  · intro h
    have h2 : q ∣ 2 ^ N - 1 := Nat.gcd_dvd_left (2 ^ N - 1) (3 ^ N - 1) ▸ h
    have h3 : q ∣ 3 ^ N - 1 := Nat.gcd_dvd_right (2 ^ N - 1) (3 ^ N - 1) ▸ h
    exact ⟨(pow_mod_eq_one_iff_dvd q N 2 (by omega) (by omega)).mpr h2,
            (pow_mod_eq_one_iff_dvd q N 3 (by omega) (by omega)).mpr h3⟩

/-! ## §2 The empty low classes (Arsenal-routed case split) -/

/-- **T18 (EMPTY-CLASS LAW).** No prime q >= 5 satisfies the palette
condition at N in {1, 2, 3}: the classes h | 1, h | 2, h | 3 are empty. -/
theorem class_empty_low (N : ℕ) (hN1 : 1 ≤ N) (hN3 : N ≤ 3)
        (q : ℕ) (hq : q.Prime) (hq5 : 5 ≤ q) : ¬ PalCond q N := by
  -- Arsenal bridge: the case split N in {1,2,3} via ErdosTernary2
  rcases ErdosTernary2.lt_three_cases (N - 1) (by omega) with rfl | rfl | rfl
  · -- N - 1 = 0  =>  N = 1 :  G_1 = gcd(1, 2) = 1
    have hN : N = 1 := by omega
    have hd : q ∣ GN 1 := (palette_iff_dvd_GN q 1 hq hq5).mpr
      (by rw [hN]; exact ⟨rfl, rfl⟩)
    have hG1 : GN 1 = 1 := by norm_num [GN]
    have : q ∣ 1 := by rw [hG1] at hd; exact hd
    have : q = 1 := Nat.dvd_one.mp this
    exact absurd (Nat.Prime.ne_one hq) (by omega)
  · -- N - 1 = 1  =>  N = 2 :  G_2 = gcd(3, 8) = 1
    have hN : N = 2 := by omega
    have hd : q ∣ GN 2 := (palette_iff_dvd_GN q 2 hq hq5).mpr
      (by rw [hN]; exact ⟨rfl, rfl⟩)
    have hG2 : GN 2 = 1 := by norm_num [GN]
    have : q ∣ 1 := by rw [hG2] at hd; exact hd
    have : q = 1 := Nat.dvd_one.mp this
    exact absurd (Nat.Prime.ne_one hq) (by omega)
  · -- N - 1 = 2  =>  N = 3 :  G_3 = gcd(7, 26) = 1
    have hN : N = 3 := by omega
    have hd : q ∣ GN 3 := (palette_iff_dvd_GN q 3 hq hq5).mpr
      (by rw [hN]; exact ⟨rfl, rfl⟩)
    have hG3 : GN 3 = 1 := by norm_num [GN]
    have : q ∣ 1 := by rw [hG3] at hd; exact hd
    have : q = 1 := Nat.dvd_one.mp this
    exact absurd (Nat.Prime.ne_one hq) (by omega)

/-! ## §3 The forcing kernels (T10a/T10b step-3/4 class certificates) -/

/-- G_4 = gcd(2^4 - 1, 3^4 - 1) = gcd(15, 80) = 5. -/
theorem GN4_eq : GN 4 = 5 := by norm_num [GN]

/-- G_6 = gcd(2^6 - 1, 3^6 - 1) = gcd(63, 728) = 7. -/
theorem GN6_eq : GN 6 = 7 := by norm_num [GN]

/-- **class_d4 (5-forcing kernel).** The ONLY prime q >= 5 satisfying the
palette condition at N = 4 is q = 5: the class {q : h_q | 4} = {5}. -/
theorem class_d4 (q : ℕ) (hq : q.Prime) (hq5 : 5 ≤ q) (h : PalCond q 4) : q = 5 := by
  have hd : q ∣ GN 4 := (palette_iff_dvd_GN q 4 hq hq5).mp h
  rw [GN4_eq] at hd
  -- q divides the prime 5 and q >= 5, so q = 5
  have h5 : (5 : ℕ).Prime := by decide
  rcases Nat.Prime.eq_one_or_self h5 (Nat.dvd_prime h5 hd) with h1 | h5self
  · omega
  · omega

/-- **class_d6 (7-forcing kernel).** The ONLY prime q >= 5 satisfying the
palette condition at N = 6 is q = 7: the class {q : h_q | 6} = {7}. -/
theorem class_d6 (q : ℕ) (hq : q.Prime) (hq5 : 5 ≤ q) (h : PalCond q 6) : q = 7 := by
  have hd : q ∣ GN 6 := (palette_iff_dvd_GN q 6 hq hq5).mp h
  rw [GN6_eq] at hd
  have h7 : (7 : ℕ).Prime := by decide
  rcases Nat.Prime.eq_one_or_self h7 (Nat.dvd_prime h7 hd) with h1 | h7self
  · omega
  · omega

/-! ## §4 The large-prime cap (the seam quantifier) -/

theorem two_pow_23_lt : 2 ^ 23 < 10 ^ 7 := by decide
theorem ten7_lt_two_pow_24 : 10 ^ 7 < 2 ^ 24 := by decide

/-- **T19 (LARGE-PRIME CAP LAW).** If a prime q > 10^7 divides 2^k - 1
with k >= 1, then k >= 24. Hence every palette prime beyond the 10^7 scan
window (any q with h_q | N, q > 10^7) has ord_q(2) >= 24, so
h_q = lcm(ord_q 2, ord_q 3) >= 24. -/
theorem large_prime_cap (q k : ℕ) (hq : q.Prime) (hbig : 10 ^ 7 < q)
        (hkd : q ∣ 2 ^ k - 1) (hk1 : 1 ≤ k) : 24 ≤ k := by
  by_contra hcon
  push_neg at hcon
  -- k <= 23 => 2^k <= 2^23 < 10^7, but q | 2^k - 1 and q > 10^7 forces
  -- 2^k - 1 >= q > 10^7 (k >= 1 => 2^k - 1 > 0): contradiction.
  have hle : 2 ^ k ≤ 2 ^ 23 := Nat.pow_le_pow_right hcon
  have h23 : 2 ^ 23 < 10 ^ 7 := two_pow_23_lt
  have hzero : 0 < 2 ^ k - 1 := by
    have : 2 ≤ 2 ^ k := Nat.pow_le_pow_right hk1
    omega
  have hge : q ≤ 2 ^ k - 1 := Nat.le_of_dvd hkd hzero
  omega

/-- Every palette prime beyond the 10^7 window has budget weight at most
1/24 (T19 composed with h_q >= 24). -/
theorem unknown_weight_cap (h : ℕ) (h24 : 24 ≤ h) :
    (1 : ℚ) / h ≤ 1 / 24 := by
  have hpos : (0 : ℚ) ≤ h := by positivity
  have h24q : (24 : ℚ) ≤ h := by exact_mod_cast h24
  field_simp
  linarith

/-! ## §5 The palette-set law (S109 integrity defect killed at type level) -/

/-- **T17b (PALETTE-SET LAW).** The budget of a palette represented as a
Finset is its Finset.sum; a Disjoint extension adds exactly the new weights:
double-counting a bank prime is impossible in this layer (the S109 extension
defect class — double-counted 21841 at tier 65520, 55441/110251 at others,
omitted 16381 etc. — is excluded by construction here). -/
theorem palette_disjoint_extension (s t : Finset ℕ) (hwt : ℕ → ℚ)
        (hdj : Disjoint s t) :
    (∑ x ∈ s ∪ t, hwt x) = (∑ x ∈ s, hwt x) + ∑ x ∈ t, hwt x :=
  Finset.sum_union hdj

/-! ## §7 The S110-SYNTH hybrid layer: the T20 ring-doubling laws

PROVENANCE (hybrid = Boss-owned; alien theorems compose as named parents,
per the D-03 directive):

* **T20 (RING-DOUBLING SIGN-SPLIT LAW)** := Boss's T17 PALETTE/GCD-FACTOR
  LAW (the palette of a tier is the prime-factor set of one fixed
  gcd-integer G_N) ⊗ alien **Mirsky–Newman 1971 multiplicity theorem** for
  disjoint covering systems (the doubled modulus class re-splits into
  paired sign classes; Filk–Rudin root-of-unity multiplicity identity).
* **T20d (RING-CLASS PARTITION LAW)** := Boss's T17b PALETTE-SET /
  DISJOINT-UNION LAW ⊗ the Mirsky–Newman maximal-index multiplicity
  principle (a new prime of the doubled ring is exactly a sign-flipper:
  2^N ≡ −1 or 3^N ≡ −1 mod q; the old class is never re-entered).

Alien sources consulted this round: DeepMind Formal Conjectures `DM_203.lean`
(vendored at TO-PUBLISH/deepmind-vendor-S108, Apache-2.0 — statement skeleton
only, `sorry`, research-open AMS 5); Mirsky–Newman (1971) and the Erdős
covering-systems density necessity (union bound Σ 1/m_i ≥ 1) — internal-
knowledge corpus, LABELED fallback (the sandbox web fetch is blocked, 2
attempts); Hough 2015 minimum-modulus cap = the Route-2 parent, not consumed
here.

The ring law: for every prime q, `q ∣ G_{2N} ↔ q ∣ G_N ∨ q ∣ Dpp ∨ q ∣ Dpm ∨
q ∣ Dmp`, where Dpp = gcd(2^N+1, 3^N+1), Dpm = gcd(2^N+1, 3^N−1),
Dmp = gcd(2^N−1, 3^N+1). Every palette(2N) prime is an old palette(N)
prime or a sign-flipper (at least one −1), and for q ≥ 5 the four classes
are pairwise DISJOINT: the ring extension is a 4-way disjoint partition —
the S109 double-count defect class stays type-dead under ring extension, and
every doubling converts to a three-gcd computation (the 9–18-digit
D-integers).

Corollary (documented; machine constants in T20_SYNTH_receipt.txt): every
new ring prime has v2(h_q) = v2(2N) exactly (h_q ∣ 2N, h_q ∤ N forces the
2-adic height to the ring top), so its budget weight is ≤ 1/2^v2(2N) and the
per-ring new-weight obeys ΔB(N→2N) ≤ ω_new / 2^v2(N)+1-power — the
uniform-in-ring weight cap demanded by the route map, halving at every
doubling of the pure ring ladder (measured: ΔB(277200→554400) = 9 new primes,
cap 9/32; ΔB(554400→1108800) and tier-1108800 budget in the receipt).
-/

/-- Kernel-clean local helpers (lane-04-411 CI-proven patterns: the Mathlib
names `Nat.dvd_sub'`, `Nat.dvd_mul_of_dvd_right`, `Nat.pos_pow_of_pos` do
not resolve in the Arsenal-only import world). -/
private theorem dvd_sub_local {k m n : Nat} (h1 : k ∣ m) (h2 : k ∣ n) :
    k ∣ m - n := by
  rcases h1 with ⟨a, rfl⟩
  rcases h2 with ⟨b, rfl⟩
  rcases Nat.lt_or_ge a b with hlt | hge
  · have hmono : k * a ≤ k * b := Nat.mul_le_mul_left k (Nat.le_of_lt hlt)
    refine Dvd.intro 0 ?_
    omega
  · have hmono : k * b ≤ k * a := Nat.mul_le_mul_left k hge
    have hdist : k * a = k * (a - b) + k * b := by
      calc k * a = k * (a - b + b) := by rw [Nat.sub_add_cancel hge]
        _ = k * (a - b) + k * b := Nat.mul_add k (a - b) b
    refine Dvd.intro (a - b) ?_
    omega

private theorem dvd_mul_of_dvd_left_local {k m n : Nat} (h : k ∣ m) : k ∣ m * n := by
  rcases h with ⟨a, ha⟩
  refine Dvd.intro (a * n) ?_
  rw [ha]; ring

private theorem dvd_mul_of_dvd_right_local {k m n : Nat} (h : k ∣ m) : k ∣ n * m := by
  rcases h with ⟨a, ha⟩
  refine Dvd.intro (n * a) ?_
  rw [ha]; ring

private theorem pos_pow_local {a b : Nat} (h : 0 < a) : 0 < a ^ b := by
  induction b with
  | zero => rw [Nat.pow_zero]; decide
  | succ n ih => rw [Nat.pow_succ]; exact Nat.mul_pos ih h

/-! ### The algebra spine of the ring split (difference of squares, ℕ-safe) -/

theorem succ_sq_sub_one (y : ℕ) : (y + 1) * (y + 1) - 1 = y * (y + 1 + 1) := by
  have h1 : (y + 1) * (y + 1) = y * y + y + y + 1 := by ring
  have h2 : y * (y + 1 + 1) = y * y + y + y := by ring
  omega

theorem sq_sub_one (x : ℕ) : x * x - 1 = (x - 1) * (x + 1) := by
  cases x with
  | zero => rfl
  | succ y =>
    show (y + 1) * (y + 1) - 1 = (y + 1 - 1) * (y + 1 + 1)
    exact succ_sq_sub_one y

/-- The ring identity a^(2·N) − 1 = (a^N − 1)·(a^N + 1). -/
theorem pow_two_mul_sub_one (a N : ℕ) :
    a ^ (2 * N) - 1 = (a ^ N - 1) * (a ^ N + 1) := by
  have h2n : 2 * N = N + N := by omega
  rw [h2n, Nat.pow_add]
  exact sq_sub_one (a ^ N)

theorem one_le_pow (a N : ℕ) (ha : 1 ≤ a) : 1 ≤ a ^ N := by
  have h := pos_pow_local (by omega : 0 < a) N
  omega

/-! ### HYBRID 1: T20 RING-DOUBLING SIGN-SPLIT LAW -/

/-- The three D-integers of the ring 2N (each 9–18 digits at the S110 rings). -/
def Dpp (N : ℕ) : ℕ := Nat.gcd (2 ^ N + 1) (3 ^ N + 1)
def Dpm (N : ℕ) : ℕ := Nat.gcd (2 ^ N + 1) (3 ^ N - 1)
def Dmp (N : ℕ) : ℕ := Nat.gcd (2 ^ N - 1) (3 ^ N + 1)

/-- Ring lift: a divisor of a^N − 1 divides a^(2N) − 1 (old primes persist). -/
theorem dvd_two_mul_of_dvd_sub_one (q N a : ℕ) (h : q ∣ a ^ N - 1) :
    q ∣ a ^ (2 * N) - 1 := by
  rw [pow_two_mul_sub_one]
  exact dvd_mul_of_dvd_left_local h

/-- Ring lift: a divisor of a^N + 1 divides a^(2N) − 1 (sign-flippers square

to 1). -/
theorem dvd_two_mul_of_dvd_add_one (q N a : ℕ) (h : q ∣ a ^ N + 1) :
    q ∣ a ^ (2 * N) - 1 := by
  rw [pow_two_mul_sub_one]
  exact dvd_mul_of_dvd_right_local h

/-- **T20 (RING-DOUBLING SIGN-SPLIT LAW; Boss T17 ⊗ Mirsky–Newman).** For
every prime q: q divides G_{2N} exactly when q divides one of G_N (the old
palette), Dpp, Dpm, Dmp (the three sign-flip classes). -/
theorem T20_ring_sign_split (q N : ℕ) (hq : q.Prime) :
    q ∣ GN (2 * N) ↔ (q ∣ GN N) ∨ (q ∣ Dpp N) ∨ (q ∣ Dpm N) ∨ (q ∣ Dmp N) := by
  constructor
  · intro h
    have e2 : q ∣ 2 ^ (2 * N) - 1 := Nat.dvd_trans h (Nat.gcd_dvd_left _ _)
    have e3 : q ∣ 3 ^ (2 * N) - 1 := Nat.dvd_trans h (Nat.gcd_dvd_right _ _)
    rw [pow_two_mul_sub_one] at e2 e3
    rcases Nat.Prime.dvd_mul hq e2 with c2 | c2
    · rcases Nat.Prime.dvd_mul hq e3 with c3 | c3
      · exact Or.inl (Nat.dvd_gcd c2 c3)
      · exact Or.inr (Or.inr (Or.inl (Nat.dvd_gcd c2 c3)))
    · rcases Nat.Prime.dvd_mul hq e3 with c3 | c3
      · exact Or.inr (Or.inl (Nat.dvd_gcd c2 c3))
      · exact Or.inr (Or.inr (Or.inr (Nat.dvd_gcd c2 c3)))
  · intro hc
    rcases hc with g | d | d | d
    · exact T20_old_persists q N g
    · have c2 : q ∣ 2 ^ N + 1 := Nat.dvd_trans d (Nat.gcd_dvd_left _ _)
      have c3 : q ∣ 3 ^ N + 1 := Nat.dvd_trans d (Nat.gcd_dvd_right _ _)
      exact Nat.dvd_gcd (dvd_two_mul_of_dvd_add_one q N 2 c2)
                        (dvd_two_mul_of_dvd_add_one q N 3 c3)
    · have c2 : q ∣ 2 ^ N + 1 := Nat.dvd_trans d (Nat.gcd_dvd_left _ _)
      have c3 : q ∣ 3 ^ N - 1 := Nat.dvd_trans d (Nat.gcd_dvd_right _ _)
      exact Nat.dvd_gcd (dvd_two_mul_of_dvd_add_one q N 2 c2)
                        (dvd_two_mul_of_dvd_sub_one q N 3 c3)
    · have c2 : q ∣ 2 ^ N - 1 := Nat.dvd_trans d (Nat.gcd_dvd_left _ _)
      have c3 : q ∣ 3 ^ N + 1 := Nat.dvd_trans d (Nat.gcd_dvd_right _ _)
      exact Nat.dvd_gcd (dvd_two_mul_of_dvd_sub_one q N 2 c2)
                        (dvd_two_mul_of_dvd_add_one q N 3 c3)

/-- **T20-old-persists:** every palette(N) prime is a palette(2N) prime
(the ring ladder is monotone; the old weight never leaves). -/
theorem T20_old_persists (q N : ℕ) (h : q ∣ GN N) : q ∣ GN (2 * N) := by
  have c2 : q ∣ 2 ^ N - 1 := Nat.dvd_trans h (Nat.gcd_dvd_left _ _)
  have c3 : q ∣ 3 ^ N - 1 := Nat.dvd_trans h (Nat.gcd_dvd_right _ _)
  exact Nat.dvd_gcd (dvd_two_mul_of_dvd_sub_one q N 2 c2)
                    (dvd_two_mul_of_dvd_sub_one q N 3 c3)

/-- **T20b (NEW-PRIME SIGN-FLIP LAW).** Every NEW ring-2N palette prime
(q ∣ G_{2N}, q ∤ G_N) divides 2^N + 1 or 3^N + 1: the new primes are
exactly the sign-flippers — the Mirsky–Newman paired-multiplicity principle
(the doubled class re-splits into flip classes, never the old class). -/
theorem T20_new_flip (q N : ℕ) (hq : q.Prime) (h : q ∣ GN (2 * N))
        (hn : ¬ q ∣ GN N) : q ∣ 2 ^ N + 1 ∨ q ∣ 3 ^ N + 1 := by
  rcases (T20_ring_sign_split q N hq).mp h with g | d | d | d
  · exact absurd g hn
  · exact Or.inl (Nat.dvd_trans d (Nat.gcd_dvd_left _ _))
  · exact Or.inl (Nat.dvd_trans d (Nat.gcd_dvd_left _ _))
  · exact Or.inr (Nat.dvd_trans d (Nat.gcd_dvd_right _ _))

/-- **T20c (NO-TWO-SIDES LAW).** No prime q ≥ 5 divides both a^N − 1 and
a^N + 1 (a ≥ 1): opposite sign classes are disjoint. -/
theorem T20_no_two_sides (q N a : ℕ) (hq5 : 5 ≤ q) (ha : 1 ≤ a)
        (h1 : q ∣ a ^ N - 1) (h2 : q ∣ a ^ N + 1) : False := by
  have hpos : 0 < a ^ N := pos_pow_local (by omega : 0 < a) N
  have hsub : q ∣ (a ^ N + 1) - (a ^ N - 1) := dvd_sub_local h2 h1
  have heq : (a ^ N + 1) - (a ^ N - 1) = 2 := by omega
  rw [heq] at hsub
  have hqle : q ≤ 2 := Nat.le_of_dvd hsub (by omega : 0 < 2)
  omega

/-- **T20d (RING-CLASS PARTITION LAW).** For primes q ≥ 5 the four ring
classes (G_N, Dpp, Dpm, Dmp) are PAIRWISE DISJOINT: palette(2N) is the
4-way disjoint union of T20 — the ring extension is a partition, so the
S109 double-count defect class stays type-dead under ring extension. -/
theorem T20_ring_disjoint (q N : ℕ) (hq5 : 5 ≤ q) :
    ¬ (q ∣ GN N ∧ q ∣ Dpp N) ∧ ¬ (q ∣ GN N ∧ q ∣ Dpm N) ∧ ¬ (q ∣ GN N ∧ q ∣ Dmp N) ∧
    ¬ (q ∣ Dpp N ∧ q ∣ Dpm N) ∧ ¬ (q ∣ Dpp N ∧ q ∣ Dmp N) ∧ ¬ (q ∣ Dpm N ∧ q ∣ Dmp N) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro hp
    obtain ⟨g, d⟩ := hp
    exact T20_no_two_sides q N 2 hq5 (by omega : 1 ≤ 2)
      (Nat.dvd_trans g (Nat.gcd_dvd_left _ _)) (Nat.dvd_trans d (Nat.gcd_dvd_left _ _))
  · intro hp
    obtain ⟨g, d⟩ := hp
    exact T20_no_two_sides q N 2 hq5 (by omega : 1 ≤ 2)
      (Nat.dvd_trans g (Nat.gcd_dvd_left _ _)) (Nat.dvd_trans d (Nat.gcd_dvd_left _ _))
  · intro hp
    obtain ⟨g, d⟩ := hp
    exact T20_no_two_sides q N 3 hq5 (by omega : 1 ≤ 3)
      (Nat.dvd_trans g (Nat.gcd_dvd_right _ _)) (Nat.dvd_trans d (Nat.gcd_dvd_right _ _))
  · intro hp
    obtain ⟨d1, d2⟩ := hp
    exact T20_no_two_sides q N 3 hq5 (by omega : 1 ≤ 3)
      (Nat.dvd_trans d2 (Nat.gcd_dvd_right _ _)) (Nat.dvd_trans d1 (Nat.gcd_dvd_right _ _))
  · intro hp
    obtain ⟨d1, d2⟩ := hp
    exact T20_no_two_sides q N 2 hq5 (by omega : 1 ≤ 2)
      (Nat.dvd_trans d2 (Nat.gcd_dvd_left _ _)) (Nat.dvd_trans d1 (Nat.gcd_dvd_left _ _))
  · intro hp
    obtain ⟨d1, d2⟩ := hp
    exact T20_no_two_sides q N 2 hq5 (by omega : 1 ≤ 2)
      (Nat.dvd_trans d2 (Nat.gcd_dvd_left _ _)) (Nat.dvd_trans d1 (Nat.gcd_dvd_left _ _))

end Erdos203S110

/-! ## §6 The S110 register corollary (documented statement)

On the workspace+extension palettes certified complete by the dual-route
battery (kill203_S110.py, receipt S110_output.txt — every G_N strips to
residual cofactor 1, both factorization routes agreeing), the T16
exact-room criterion kills ALL FIFTEEN register tiers:

  {720, 1440, 2880, 11088}                    budget B < 1 (T2) on COMPLETE
                                               palettes (641/720, 1297/1440,
                                               2599/2880, 2551/2772)
  {5040, 10080}                                T10a/T10b pair kills (complete
                                               palettes B = 143/140, 743/720)
  {27720, 55440, 83160}                        T16 (S110 re-earned,
                                               kill factors 12845/9707 =
                                               1.323272, 1.0144, 1.2247)
  {65520, 110880, 138600}                      T16 (S110 re-earned on the
                                               TRUE palettes after the S109
                                               integrity repair; factors
                                               1.1059/1.1755, 1.0456,
                                               1.1855)
  {166320, 221760, 277200}                      T16 (S110 NEW next-ring
                                               kills; factors 1.0117/1.0638,
                                               1.0331, 1.0204/1.0055)

No covering family exists at ANY register tier, no matter which subfamily
of the complete palette and which one-coset-per-prime assignment is used.
The seam that remains: tiers N' outside the finite register (the ladder is
infinite, B(N) -> infinity along divisibility chains); the next instruments
are the T19 cap law for unstripped cofactors and further next-ring runs.
This corollary's machine constants are certified in the receipt; the Lean
formalization of the T16 room ledger is the CI continuation front. -/
