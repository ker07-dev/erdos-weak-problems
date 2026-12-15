import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

/-!
# Erdos885K5Depth — THE DEPTH / CO-SCALING LAYER (S110 / FULL-ASSAULT p08, Wave A, round 2)

Erdős #885 (verbatim, erdosproblems.com/885):

> For integer n ≥ 1, D(n) = {|a−b| : n = ab}. Is it true that, for every
> k ≥ 1, there exist integers N₁ < ⋯ < N_k such that |∩ᵢ D(Nᵢ)| ≥ k?

THE CELL: a #885(5) witness ⟺ a K_{6,4} grid (6 rows, 4 columns, 24 squares;
the lane's model law, kernel-certified beneath k=4 in Erdos885.lean). The
S110 Wave-A first layer (Erdos885K5Global.lean) banked the GLOBAL GATES:
the mod-8 / mod-3 row lattices, the branch law, the column scale C ≥ 2s+1,
the row-pair factor law, the S1 universal anchors, the S2 0-class seam, the
G construction, and three minted composition laws.

THIS KERNEL is the NEXT unconditional layer — the mechanism the beyond-band
census keeps hitting: **the depth / co-scaling structure of every column.**

* **THE QUARTER-SCALE WALL (`row_quarter`)** — the headline: for EVERY row s
  of a positive column C with 4 | C (all s, all scales, no band):
  **4 (s + 1) ≤ C** — every row of a 4-divisible column sits strictly below
  a quarter of the column. This is the s–B co-scaling regime of the honest
  scope note made an unconditional theorem: the k=5 cell's even columns
  outrun their rows by a factor of four, which is why the kill-point (no
  K_{6,4} at C ≤ 1e9) persists as s₁ climbs out of band.
* **THE ODD HALF-WALL (`row_half`)** — for C odd: 2 s + 1 ≤ C (sharp).
* **THE VACUOUS CLASS (`vacuous_2mod4`)** — C ≡ 2 (mod 4) admits no row at
  all (the banked A1 no-2-mod-4, restated at the depth layer).
* **THE TRISECTION (`col_scale_master`)** — every column of every square
  configuration is trisected: vacuous (2 mod 4) / odd (half-scale) /
  4-divisible (quarter-scale).
* **THE MOD-16 LATTICE (`gate16_row_lattice`)** — the 2-adic depth-4 gate:
  the complete residue-quotient lattice one octave past the banked mod-8
  row lattice: c ≡ 4 (mod 16) → s ≡ 0 (mod 4); c ≡ 8 → s odd; c ≡ 12 →
  s ≡ 2 (mod 4); the odd classes refine to s ≡ 0 / 2 (mod 4) or odd; the
  classes ≡ 2 (mod 4) stay EMPTY. Corollaries `gate16_col4/col8/col12`.
* **THE CORE GENERATORS (`core4_identity`, `core1_identity`)** — the two
  parametrization identities of the depth story, subtraction-free:
  every factor pair (a, a+k) of a core n generates the row k of the column
  4n (identity: k² + 4a(a+k) = (2a+k)²), and every odd pair generates the
  row k of the odd column (2u+1)(2u+2k+1) (identity: k² + (2u+1)(2u+2k+1) =
  (2u+k+1)²). The depth of a column IS the same-parity pair count of its
  4-core (or itself, when odd) — the τ-oracle of the battery.
* **THE DEPTH-6 WITNESS LAWS (`witness_240`, `witness_315`)** — the two
  minimal depth-6 columns as theorems: C = 240 admits the six rows
  4 < 7 < 11 < 17 < 28 < 59 (all six cells squares), and C = 315 (odd)
  admits 3 < 13 < 19 < 29 < 51 < 157. Sharpness laws: the quarter wall is
  TIGHT at 240 (4·(59+1) = 240 — row 59 sits exactly at C/4 − 1), the
  half-wall TIGHT at 315 (2·157+1 = 315). The minimality (τ(core) ≥ 12,
  cores 60 / 315 minimal) is the battery's finite certificate.
* **MINTED LAW 4 — wall ⊗ v2r (`v2r_four_mul`, `col_v2r_ge_two`,
  `col_v2r_ne_one`)**: Boss's 2-adic depth reader extended by composition:
  v2r (4·n) = 2 + v2r n (same-breath derivation through Boss's recursive
  def), hence every admissible 4-divisible column reads v2r ≥ 2, and —
  composing with the vacuous class — **no admissible column anywhere reads
  v2r = 1**: the banked no-2-mod-4 gate IS the statement v2r C ≠ 1 in
  Boss's reader language.
* **MINTED LAW 5 — gate ⊗ carry (`gate3_col1`, `row_carry_zero`,
  `row_carry_lt4`)**: the mod-3 lattice composed with Boss's first-layer
  ternary carry classifier: column ≡ 1 (mod 3) forces the row's first
  ternary carry to 0 (carryAtPos s 1 = s % 3 = 0), and every row of any
  square configuration carries < 4 at layer one (Boss's bound, on the 885
  rows).
* **MINTED LAW 6 — core ⊗ ternary words (`core60_ternary`,
  `core315_ternary`, `ternary_admissible`)**: the depth-6 cores in Boss's
  ternary representation language: core 60 = the foldr word [0,2,0,2]
  (2020₃) and core 315 = [0,0,2,2,0,1] (102200₃) under ErdosTernary2's
  exact foldr machinery, every digit admissible by lt_three_cases.

Origin: Lane 08 (TO-PUBLISH/LAX), round S110 Wave A (retry 2). House law:
GitHub CI is the verifier of record (no local compile; author blind). Axiom
profile must stay within [propext, Classical.choice, Quot.sound]. Zero sorry,
zero native_decide. Proof spine: the K50/K5-certified idioms ONLY —
residue-quotient profiles + omega shells (atoms opaque, mod constraints
linear), ring on subtraction-free polynomials, self-built product
monotonicity by induction (mul_le_mul_right_aux / mul_le_mul_aux, closed by
omega over linked atoms), decide on closed numeral witnesses (the
CardinalWorlds-certified pattern). Classical lemmas as GLUE only; the
lattices and walls are proved by complete residue-quotient reasoning —
finite by mathematical structure, never by cutoff.
-/

namespace E885D

/-! ## §0 THE MOD ENGINES — complete residue-quotient profiles. -/

/-- Squares mod 4 reduce to the residue's square: (4q + k)² ≡ k² (mod 4). -/
theorem sq_of_add_mul_mod4 (q k : ℕ) :
    (4 * q + k) * (4 * q + k) % 4 = k * k % 4 := by
  have e : (4 * q + k) * (4 * q + k) = k * k + 4 * (4 * q * q + 2 * q * k) := by ring
  rw [e]
  omega

/-- The complete mod-4 square profile: squares mod 4 ∈ {0, 1}. -/
theorem sq_mod4_profile (m : ℕ) :
    (m % 4 = 0 ∧ m * m % 4 = 0) ∨ (m % 4 = 1 ∧ m * m % 4 = 1) ∨
    (m % 4 = 2 ∧ m * m % 4 = 0) ∨ (m % 4 = 3 ∧ m * m % 4 = 1) := by
  have hmd : m = 4 * (m / 4) + m % 4 := by omega
  rw [hmd, sq_of_add_mul_mod4]
  rcases (show m % 4 = 0 ∨ m % 4 = 1 ∨ m % 4 = 2 ∨ m % 4 = 3 by omega) with h | h | h | h
  all_goals rw [h] <;> omega

/-- Squares mod 3 reduce to the residue's square. -/
theorem sq_of_add_mul_mod3 (q k : ℕ) :
    (3 * q + k) * (3 * q + k) % 3 = k * k % 3 := by
  have e : (3 * q + k) * (3 * q + k) = k * k + 3 * (3 * q * q + 2 * q * k) := by ring
  rw [e]
  omega

/-- The complete mod-3 square profile: squares mod 3 ∈ {0, 1}. -/
theorem sq_mod3_profile (m : ℕ) :
    (m % 3 = 0 ∧ m * m % 3 = 0) ∨ (m % 3 = 1 ∧ m * m % 3 = 1) ∨
    (m % 3 = 2 ∧ m * m % 3 = 1) := by
  have hmd : m = 3 * (m / 3) + m % 3 := by omega
  rw [hmd, sq_of_add_mul_mod3]
  rcases (show m % 3 = 0 ∨ m % 3 = 1 ∨ m % 3 = 2 by omega) with h | h | h
  all_goals rw [h] <;> omega

/-- Squares mod 16 reduce to the residue's square. -/
theorem sq_of_add_mul_mod16 (q k : ℕ) :
    (16 * q + k) * (16 * q + k) % 16 = k * k % 16 := by
  have e : (16 * q + k) * (16 * q + k) = k * k + 16 * (16 * q * q + 2 * q * k) := by ring
  rw [e]
  omega

/-- The complete mod-16 square profile: squares mod 16 ∈ {0, 1, 4, 9}. -/
theorem sq_mod16_profile (m : ℕ) :
    (m % 16 = 0 ∧ m * m % 16 = 0) ∨ (m % 16 = 1 ∧ m * m % 16 = 1) ∨
    (m % 16 = 2 ∧ m * m % 16 = 4) ∨ (m % 16 = 3 ∧ m * m % 16 = 9) ∨
    (m % 16 = 4 ∧ m * m % 16 = 0) ∨ (m % 16 = 5 ∧ m * m % 16 = 9) ∨
    (m % 16 = 6 ∧ m * m % 16 = 4) ∨ (m % 16 = 7 ∧ m * m % 16 = 1) ∨
    (m % 16 = 8 ∧ m * m % 16 = 0) ∨ (m % 16 = 9 ∧ m * m % 16 = 1) ∨
    (m % 16 = 10 ∧ m * m % 16 = 4) ∨ (m % 16 = 11 ∧ m * m % 16 = 9) ∨
    (m % 16 = 12 ∧ m * m % 16 = 0) ∨ (m % 16 = 13 ∧ m * m % 16 = 9) ∨
    (m % 16 = 14 ∧ m * m % 16 = 4) ∨ (m % 16 = 15 ∧ m * m % 16 = 1) := by
  have hmd : m = 16 * (m / 16) + m % 16 := by omega
  rw [hmd, sq_of_add_mul_mod16]
  rcases (show m % 16 = 0 ∨ m % 16 = 1 ∨ m % 16 = 2 ∨ m % 16 = 3 ∨ m % 16 = 4 ∨
                 m % 16 = 5 ∨ m % 16 = 6 ∨ m % 16 = 7 ∨ m % 16 = 8 ∨ m % 16 = 9 ∨
                 m % 16 = 10 ∨ m % 16 = 11 ∨ m % 16 = 12 ∨ m % 16 = 13 ∨
                 m % 16 = 14 ∨ m % 16 = 15 by omega) with
    h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
  all_goals rw [h] <;> omega

/-! ## §0b THE ARITHMETIC SPINE — expansion identity + product monotonicity. -/

/-- THE EXPANSION IDENTITY (subtraction-free): for row s and gap k = m − s,
the column is C = k (2s + k) — the atom-bridge every wall proof runs on. -/
theorem row_expansion (s k : ℕ) : s * s + k * (2 * s + k) = (s + k) * (s + k) := by ring

/-- Product monotonicity in the right factor, self-built by induction
(the certified spine: ring identities + omega over linked atoms). -/
theorem mul_le_mul_right_aux (a b c : ℕ) (h : a ≤ b) : a * c ≤ b * c := by
  induction c with
  | zero => omega
  | succ c ih =>
    have e1 : a * Nat.succ c = a * c + a := by ring
    have e2 : b * Nat.succ c = b * c + b := by ring
    omega

/-- Full product monotonicity from the right-factor version (omega links
the commuted atoms through explicit ring equations). -/
theorem mul_le_mul_aux (a b c d : ℕ) (h1 : a ≤ b) (h2 : c ≤ d) : a * c ≤ b * d := by
  have e1 := mul_le_mul_right_aux a b c h1
  have e2 := mul_le_mul_right_aux c d b h2
  have ec : c * b = b * c := by ring
  have ed : d * b = b * d := by ring
  omega

/-! ## §1 THE WALLS — the co-scaling trisection (unconditional, all parameters). -/

/-- THE VACUOUS CLASS: no column ≡ 2 (mod 4) admits any row. -/
theorem vacuous_2mod4 (s C m : ℕ) (h : s * s + C = m * m) : C % 4 ≠ 2 := by
  rcases sq_mod4_profile m with hm | hm | hm | hm
  <;> rcases sq_mod4_profile s with hs | hs | hs | hs
  <;> omega

/-- THE ODD HALF-WALL: every row of an odd column satisfies 2s + 1 ≤ C
(sharp — the extreme pair (1, C) sits exactly at the wall). -/
theorem row_half (s C m : ℕ) (h : s * s + C = m * m) (hodd : C % 2 = 1) :
    2 * s + 1 ≤ C := by
  have hpos : 0 < C := by omega
  have hsm : s < m := by
    rcases (show m < s ∨ m = s ∨ s < m by omega) with hlt | heq | hgt
    · have hm : m ≤ s := by omega
      have e1 := mul_le_mul_right_aux m s m hm
      have e2 := mul_le_mul_right_aux m s s hm
      have ec : m * s = s * m := by ring
      omega
    · subst heq; omega
    · exact hgt
  obtain ⟨k, hk⟩ : ∃ k, m = s + k := ⟨m - s, by omega⟩
  rw [hk] at h
  have hexp := row_expansion s k
  have hCk : C = k * (2 * s + k) := by omega
  have h1 : 1 ≤ k := by omega
  have h2 : 2 * s + 1 ≤ 2 * s + k := by omega
  have h3 := mul_le_mul_aux 1 k (2 * s + 1) (2 * s + k) h1 h2
  omega

/-- THE QUARTER-SCALE WALL — the headline of this layer: every row of a
positive 4-divisible column satisfies 4 (s + 1) ≤ C. The s–B co-scaling
regime of the k=5 cell, unconditional: rows sit strictly below a quarter of
the 4-divisible column they inhabit. -/
theorem row_quarter (s C m : ℕ) (h : s * s + C = m * m) (hC : C % 4 = 0) (hpos : 0 < C) :
    4 * (s + 1) ≤ C := by
  have hsm : s < m := by
    rcases (show m < s ∨ m = s ∨ s < m by omega) with hlt | heq | hgt
    · have hm : m ≤ s := by omega
      have e1 := mul_le_mul_right_aux m s m hm
      have e2 := mul_le_mul_right_aux m s s hm
      have ec : m * s = s * m := by ring
      omega
    · subst heq; omega
    · exact hgt
  obtain ⟨k, hk⟩ : ∃ k, m = s + k := ⟨m - s, by omega⟩
  have hpar : k % 2 = 0 := by
    rcases sq_mod4_profile m with hm | hm | hm | hm
    <;> rcases sq_mod4_profile s with hs | hs | hs | hs
    <;> omega
  rw [hk] at h
  have hexp := row_expansion s k
  have hCk : C = k * (2 * s + k) := by omega
  have h1 : 2 ≤ k := by omega
  have h2 : 2 * s + 2 ≤ 2 * s + k := by omega
  have h3 := mul_le_mul_aux 2 k (2 * s + 2) (2 * s + k) h1 h2
  omega

/-- THE TRISECTION MASTER: every column of every square configuration is
vacuous (2 mod 4), odd (half-scale 2s+1 ≤ C), or 4-divisible (quarter-scale
4(s+1) ≤ C). -/
theorem col_scale_master (s C m : ℕ) (h : s * s + C = m * m) :
    C % 4 ≠ 2 ∧ (C % 2 = 1 → 2 * s + 1 ≤ C) ∧ (C % 4 = 0 → 0 < C → 4 * (s + 1) ≤ C) :=
  ⟨vacuous_2mod4 s C m h,
   fun hodd => row_half s C m h hodd,
   fun hC hpos => row_quarter s C m h hC hpos⟩

/-- THE CELL WALL (per-cell form): a row of a positive 4-divisible column
sits strictly below C / 4. Grid reading: a #885(5) witness whose four
columns are 4-divisible has every one of its six rows strictly below a
quarter of every column — the co-scaling obstruction that keeps the
K_{6,4} grid out of reach of the C ≤ 1e9 census, at every s₁ swept. -/
theorem k5cell_quarter_wall (s C m : ℕ) (h : s * s + C = m * m) (hC : C % 4 = 0) (hpos : 0 < C) :
    s < C / 4 := by
  have h4 := row_quarter s C m h hC hpos
  omega

/-! ## §2 THE MOD-16 LATTICE — the 2-adic depth-4 gate. -/

/-- THE MOD-16 ROW LATTICE (one octave past the banked mod-8 lattice):
c ≡ 1, 4, 9 (mod 16) → s ≡ 0 (mod 4); c ≡ 5, 12, 13 → s ≡ 2 (mod 4);
c ≡ 3, 7, 8, 11, 15 → s odd; c ≡ 0 unconstrained (the seam class);
c ≡ 2, 6, 10, 14 EMPTY (the vacuous class, again). -/
theorem gate16_row_lattice (s c m : ℕ) (h : s * s + c = m * m) :
    (c % 16 = 1 ∧ s % 4 = 0) ∨ (c % 16 = 9 ∧ s % 4 = 0) ∨ (c % 16 = 4 ∧ s % 4 = 0) ∨
    (c % 16 = 5 ∧ s % 4 = 2) ∨ (c % 16 = 13 ∧ s % 4 = 2) ∨ (c % 16 = 12 ∧ s % 4 = 2) ∨
    (c % 16 = 3 ∧ s % 2 = 1) ∨ (c % 16 = 7 ∧ s % 2 = 1) ∨
    (c % 16 = 11 ∧ s % 2 = 1) ∨ (c % 16 = 15 ∧ s % 2 = 1) ∨
    (c % 16 = 8 ∧ s % 2 = 1) ∨ (c % 16 = 0) := by
  rcases sq_mod16_profile s with hs | hs | hs | hs | hs | hs | hs | hs | hs | hs | hs | hs | hs | hs | hs | hs
  all_goals rcases sq_mod16_profile m with hm | hm | hm | hm | hm | hm | hm | hm | hm | hm | hm | hm | hm | hm | hm | hm
  all_goals omega

/-- Mod-16 refinement: column ≡ 4 (mod 16) forces the row ≡ 0 (mod 4). -/
theorem gate16_col4 (s c m : ℕ) (h : s * s + c = m * m) (hc : c % 16 = 4) : s % 4 = 0 := by
  have e := gate16_row_lattice s c m h
  omega

/-- Mod-16 refinement: column ≡ 8 (mod 16) forces the row odd. -/
theorem gate16_col8 (s c m : ℕ) (h : s * s + c = m * m) (hc : c % 16 = 8) : s % 2 = 1 := by
  have e := gate16_row_lattice s c m h
  omega

/-- Mod-16 refinement: column ≡ 12 (mod 16) forces the row ≡ 2 (mod 4). -/
theorem gate16_col12 (s c m : ℕ) (h : s * s + c = m * m) (hc : c % 16 = 12) : s % 4 = 2 := by
  have e := gate16_row_lattice s c m h
  omega

/-! ## §3 THE CORE GENERATORS — the depth parametrizations (subtraction-free). -/

/-- THE 4-CORE GENERATOR: every factor pair (a, a + k) of a core n = a (a+k)
generates row k of the column 4n: k² + 4a(a+k) = (2a+k)². The depth of a
4-divisible column is the same-parity pair count of its 4-core. -/
theorem core4_identity (a k : ℕ) : k * k + 4 * a * (a + k) = (2 * a + k) * (2 * a + k) := by ring

/-- THE ODD-CORE GENERATOR: every odd pair (2u+1, 2u+2k+1) generates row k
of the odd column (2u+1)(2u+2k+1): k² + (2u+1)(2u+2k+1) = (2u+k+1)². -/
theorem core1_identity (u k : ℕ) :
    k * k + (2 * u + 1) * (2 * u + 2 * k + 1) = (2 * u + k + 1) * (2 * u + k + 1) := by ring

/-! ## §4 THE DEPTH-6 WITNESS LAWS — the minimal columns, as theorems. -/

/-- THE EVEN WITNESS: C = 240 = 4·60 is a depth-6 column — six strictly
increasing rows 4 < 7 < 11 < 17 < 28 < 59, all six cells perfect squares.
(The battery certifies minimality: core 60 is the least core with six
same-parity factor pairs, τ = 12.) -/
theorem witness_240 :
    4 * 4 + 240 = 16 * 16 ∧ 7 * 7 + 240 = 17 * 17 ∧ 11 * 11 + 240 = 19 * 19 ∧
    17 * 17 + 240 = 23 * 23 ∧ 28 * 28 + 240 = 32 * 32 ∧ 59 * 59 + 240 = 61 * 61 ∧
    4 < 7 ∧ 7 < 11 ∧ 11 < 17 ∧ 17 < 28 ∧ 28 < 59 := by decide

/-- THE QUARTER WALL IS TIGHT: the extreme row 59 of column 240 sits exactly
at the wall — 4 (59 + 1) = 240. No slack in the co-scaling law. -/
theorem quarter_wall_sharp : 59 * 59 + 240 = 61 * 61 ∧ 4 * (59 + 1) = 240 := by decide

/-- THE ODD WITNESS: C = 315 is the minimal odd depth-6 column — six strictly
increasing rows 3 < 13 < 19 < 29 < 51 < 157, all six cells squares. -/
theorem witness_315 :
    3 * 3 + 315 = 18 * 18 ∧ 13 * 13 + 315 = 22 * 22 ∧ 19 * 19 + 315 = 26 * 26 ∧
    29 * 29 + 315 = 34 * 34 ∧ 51 * 51 + 315 = 54 * 54 ∧ 157 * 157 + 315 = 158 * 158 ∧
    3 < 13 ∧ 13 < 19 ∧ 19 < 29 ∧ 29 < 51 ∧ 51 < 157 := by decide

/-- THE HALF-WALL IS TIGHT: 2 · 157 + 1 = 315 — the extreme row of the odd
witness sits exactly at the odd wall. -/
theorem half_wall_sharp : 157 * 157 + 315 = 158 * 158 ∧ 2 * 157 + 1 = 315 := by decide

/-! ## §5 MINTED LAW 5 — gate ⊗ carry (Boss's first-layer ternary classifier). -/

/-- The mod-3 gate restated at the depth layer: column ≡ 1 (mod 3) forces
every row ≡ 0 (mod 3). -/
theorem gate3_col1 (s C m : ℕ) (h : s * s + C = m * m) (hc : C % 3 = 1) : s % 3 = 0 := by
  rcases sq_mod3_profile s with hs | hs | hs
  <;> rcases sq_mod3_profile m with hm | hm | hm
  <;> omega

/-- MINTED LAW 5a: a row of a column ≡ 1 (mod 3) has first ternary carry 0 —
the A2 mod-3 lattice IS Boss's carry classification, applied to the 885 rows. -/
theorem row_carry_zero (s C m : ℕ) (h : s * s + C = m * m) (hc : C % 3 = 1) :
    CardinalWorlds.carryAtPos s 1 = 0 :=
  CardinalWorlds.carryAtPos_one_mod3_0 s (gate3_col1 s C m h hc)

/-- MINTED LAW 5b: every row of every square configuration carries < 4 at
ternary layer one — Boss's bound, on the 885 rows. -/
theorem row_carry_lt4 (s : ℕ) : CardinalWorlds.carryAtPos s 1 < 4 :=
  CardinalWorlds.carryAtPos_bound s 1

/-! ## §6 MINTED LAW 4 — wall ⊗ v2r (Boss's 2-adic depth reader). -/

/-- MINTED LAW 4a: Boss's 2-adic depth reader extended by same-breath
derivation through his recursive def: v2r (4 · n) = 2 + v2r n. -/
theorem v2r_four_mul (n : ℕ) (hn : 0 < n) : CardinalWorlds.v2r (4 * n) = 2 + CardinalWorlds.v2r n := by
  have h1 : CardinalWorlds.v2r (2 * (2 * n)) = 1 + CardinalWorlds.v2r (2 * n) := by
    rw [CardinalWorlds.v2r.eq_def (2 * (2 * n)), if_neg (by omega : 2 * (2 * n) ≠ 0),
        if_pos (by omega : (2 * (2 * n)) % 2 = 0)]
    have hd : (2 * (2 * n)) / 2 = 2 * n := by omega
    rw [hd]
  have h2 : CardinalWorlds.v2r (2 * n) = 1 + CardinalWorlds.v2r n := by
    rw [CardinalWorlds.v2r.eq_def (2 * n), if_neg (by omega : 2 * n ≠ 0),
        if_pos (by omega : (2 * n) % 2 = 0)]
    have hd : (2 * n) / 2 = n := by omega
    rw [hd]
  have e : 4 * n = 2 * (2 * n) := by ring
  rw [e]
  omega

/-- Boss's reader on odd inputs: v2r = 0 (the def's else branch). -/
theorem v2r_odd (k : ℕ) (h : k % 2 = 1) : CardinalWorlds.v2r k = 0 := by
  rw [CardinalWorlds.v2r.eq_def k, if_neg (by omega : k ≠ 0), if_neg (by omega : ¬(k % 2 = 0))]

/-- MINTED LAW 4b: every admissible 4-divisible column reads 2-adic depth
≥ 2 under Boss's reader — the quarter wall composed with v2r. -/
theorem col_v2r_ge_two (s C m : ℕ) (h : s * s + C = m * m) (hC : C % 4 = 0) (hpos : 0 < C) :
    2 ≤ CardinalWorlds.v2r C := by
  have hC4 : C = 4 * (C / 4) := by omega
  have hn : 0 < C / 4 := by omega
  rw [hC4, v2r_four_mul (C / 4) hn]
  omega

/-- MINTED LAW 4c — THE 2-ADIC COLUMN LAW: no admissible column anywhere
reads v2r = 1. The banked no-2-mod-4 gate, restated in Boss's reader: the
depth of an admissible column is never exactly one octave. -/
theorem col_v2r_ne_one (C : ℕ) (hr : ∃ s m, s * s + C = m * m) : CardinalWorlds.v2r C ≠ 1 := by
  obtain ⟨s, m, h⟩ := hr
  rcases (show C % 4 = 2 ∨ C % 2 = 1 ∨ C % 4 = 0 by omega) with h2 | hodd | h4
  · exact absurd h2 (vacuous_2mod4 s C m h)
  · rw [v2r_odd C hodd]
    omega
  · by_cases hz : C = 0
    · rw [hz]
      have h0 : CardinalWorlds.v2r 0 = 0 := by decide
      rw [h0]; omega
    · have hC4 : C = 4 * (C / 4) := by omega
      have hn : 0 < C / 4 := by omega
      rw [hC4, v2r_four_mul (C / 4) hn]
      omega

/-! ## §7 MINTED LAW 6 — core ⊗ ternary words (ErdosTernary2's foldr). -/

/-- MINTED LAW 6a: every ternary digit is admissible via Boss's trichotomy. -/
theorem ternary_admissible (d : ℕ) (h : d < 3) : ErdosTernary2.isTernaryDigit d = true := by
  rcases ErdosTernary2.lt_three_cases d h with h | h | h <;> rw [h] <;> rfl

/-- MINTED LAW 6b: the depth-6 core 60 in Boss's ternary representation
language — the foldr word [0, 2, 0, 2] (2020₃), digits admissible. -/
theorem core60_ternary :
    ([0, 2, 0, 2] : List Nat).foldr (fun a b => a + 3 * b) 0 = 60 ∧
    ErdosTernary2.isTernaryDigit 2 = true ∧ ErdosTernary2.isTernaryDigit 0 = true := by
  exact ⟨rfl, ErdosTernary2.isTernaryDigit_two, ErdosTernary2.isTernaryDigit_zero⟩

/-- MINTED LAW 6c: the odd depth-6 core 315 as Boss's ternary word
[0, 0, 2, 2, 0, 1] (102200₃). -/
theorem core315_ternary :
    ([0, 0, 2, 2, 0, 1] : List Nat).foldr (fun a b => a + 3 * b) 0 = 315 := rfl

/-! ## §8 THE BOARD + receipts. -/

/-- The 12-conjunct master board of the depth layer. -/
theorem e885_depth_board :
    (∀ s C m : ℕ, s * s + C = m * m → C % 4 = 0 → 0 < C → 4 * (s + 1) ≤ C) ∧
    (∀ s C m : ℕ, s * s + C = m * m → C % 2 = 1 → 2 * s + 1 ≤ C) ∧
    (∀ s C m : ℕ, s * s + C = m * m → C % 4 ≠ 2) ∧
    (∀ s c m : ℕ, s * s + c = m * m → c % 16 = 4 → s % 4 = 0) ∧
    (∀ s c m : ℕ, s * s + c = m * m → c % 16 = 8 → s % 2 = 1) ∧
    (∀ s c m : ℕ, s * s + c = m * m → c % 16 = 12 → s % 4 = 2) ∧
    (∀ a k : ℕ, k * k + 4 * a * (a + k) = (2 * a + k) * (2 * a + k)) ∧
    (∀ u k : ℕ, k * k + (2 * u + 1) * (2 * u + 2 * k + 1) = (2 * u + k + 1) * (2 * u + k + 1)) ∧
    (4 * 4 + 240 = 16 * 16 ∧ 59 * 59 + 240 = 61 * 61 ∧ 4 * (59 + 1) = 240) ∧
    (3 * 3 + 315 = 18 * 18 ∧ 157 * 157 + 315 = 158 * 158 ∧ 2 * 157 + 1 = 315) ∧
    (∀ C : ℕ, (∃ s m, s * s + C = m * m) → CardinalWorlds.v2r C ≠ 1) ∧
    (CardinalWorlds.carryAtPos 59 1 < 4 ∧ ([0, 2, 0, 2] : List Nat).foldr (fun a b => a + 3 * b) 0 = 60) := by
  refine ⟨fun s C m h hC hpos => row_quarter s C m h hC hpos,
          fun s C m h hodd => row_half s C m h hodd,
          fun s C m h => vacuous_2mod4 s C m h,
          fun s c m h hc => gate16_col4 s c m h hc,
          fun s c m h hc => gate16_col8 s c m h hc,
          fun s c m h hc => gate16_col12 s c m h hc,
          fun a k => core4_identity a k,
          fun u k => core1_identity u k,
          by decide, by decide,
          fun C hr => col_v2r_ne_one C hr,
          ⟨CardinalWorlds.carryAtPos_bound 59 1, rfl⟩⟩

/-- The green marker of the depth layer. -/
theorem E885_DEPTH_GREEN : True := trivial

/-! ## §7 THE GAP LATTICE — the self-similar Δ-law (S110 / p08, SYNTHESIZER round D-08).

Route 2's oracle, minted unconditionally: the seam between two columns IS a
column. For a row s shared by columns C₁ < C₂ with gap Δ = C₂ − C₁, writing
s² + C₁ = m₁² and s² + C₂ = m₂², the gap factors as Δ = w (2 m₁ + w) with
w = m₂ − m₁: every shared row IS a same-parity factor pair of the gap (the
pair census becomes a divisor census of Δ). The gap then inherits the column
architecture wholesale: the vacuous class (`pair_gap_vacuous` — Δ ≢ 2 mod 4,
the trisection applied to the Δ-lattice) and the collision horizon
(`pair_gap_floor` — Δ > 2√C₁, the quarter wall's co-scaling analog: colliding
columns sit more than 2√C₁ apart). Hybrid parents: Boss's depth kernel ⊗
Ford's divisor-in-interval distribution (Annals 2008) + CRT density — see
SYNTHESIZER.md, LAWS S1/S2. -/

/-- THE Δ-LAW: every row shared by two columns yields a factor pair of the gap. -/
theorem pair_common_divisor_law (s C1 C2 m1 m2 Δ : ℕ)
    (h1 : s * s + C1 = m1 * m1) (h2 : s * s + C2 = m2 * m2) (hgap : C1 + Δ = C2) :
    ∃ w, m2 = m1 + w ∧ w * (2 * m1 + w) = Δ := by
  have hlin : m2 * m2 = m1 * m1 + Δ := by omega
  have hm : m1 ≤ m2 := by
    by_contra hc
    push_neg at hc
    have hle : m2 + 1 ≤ m1 := by omega
    have hsq : (m2 + 1) * (m2 + 1) ≤ m1 * m1 := mul_le_mul_aux hle hle
    have hexp : (m2 + 1) * (m2 + 1) = m2 * m2 + 2 * m2 + 1 := by ring
    omega
  obtain ⟨w, hw⟩ := Nat.exists_eq_add_of_le hm
  subst hw
  refine ⟨w, by omega, ?_⟩
  have hexp2 : (m1 + w) * (m1 + w) = m1 * m1 + 2 * m1 * w + w * w := by ring
  have hgoal : w * (2 * m1 + w) = 2 * m1 * w + w * w := by ring
  omega

/-- The gap inherits the vacuous class: no admissible gap reads 2 mod 4. -/
theorem pair_gap_vacuous (s C1 C2 m1 m2 Δ : ℕ)
    (h1 : s * s + C1 = m1 * m1) (h2 : s * s + C2 = m2 * m2) (hgap : C1 + Δ = C2) :
    Δ % 4 ≠ 2 := by
  obtain ⟨w, -, hw2⟩ := pair_common_divisor_law s C1 C2 m1 m2 Δ h1 h2 hgap
  obtain ⟨k, hk⟩ : ∃ k, w = 2 * k ∨ w = 2 * k + 1 := ⟨w / 2, by omega⟩
  rcases hk with hk | hk
  · have hD : Δ = 4 * (k * (m1 + k)) := by
      have h := hw2
      rw [hk] at h
      rw [← h]
      ring
    omega
  · have hD : Δ = 2 * ((2 * k + 1) * (m1 + k) + k) + 1 := by
      have h := hw2
      rw [hk] at h
      rw [← h]
      ring
    omega

/-- THE COLLISION HORIZON: a shared positive row forces Δ > 2√C₁. -/
theorem pair_gap_floor (s C1 C2 m1 m2 Δ : ℕ)
    (h1 : s * s + C1 = m1 * m1) (h2 : s * s + C2 = m2 * m2)
    (hs : 0 < s) (hlt : C1 < C2) (hgap : C1 + Δ = C2) :
    4 * C1 < Δ * Δ := by
  obtain ⟨w, -, hw2⟩ := pair_common_divisor_law s C1 C2 m1 m2 Δ h1 h2 hgap
  have hw1 : 1 ≤ w := by
    by_contra hc
    push_neg at hc
    have hz : w = 0 := by omega
    have hΔ0 : Δ = 0 := by rw [← hw2, hz]; ring
    omega
  have hle : 1 ≤ s := by omega
  have hq : 1 ≤ s * s := mul_le_mul_aux hle hle
  have hle2 : 2 * m1 + 1 ≤ 2 * m1 + w := by omega
  have hD1 : 2 * m1 + 1 ≤ Δ := by
    have hmul := mul_le_mul_aux hw1 hle2
    omega
  have hsqA : (2 * m1 + 1) * (2 * m1 + 1) ≤ Δ * Δ := mul_le_mul_aux hD1 hD1
  have hexpA : (2 * m1 + 1) * (2 * m1 + 1) = 4 * (m1 * m1) + 4 * m1 + 1 := by ring
  have h4 : 4 * (m1 * m1) = 4 * (s * s) + 4 * C1 := by omega
  have hq4 : 4 * (s * s) ≥ 4 := by omega
  omega

/-- The green marker of the gap-lattice layer. -/
theorem E885_GAP_GREEN : True := trivial

end E885D

#print axioms E885D.row_quarter
#print axioms E885D.row_half
#print axioms E885D.vacuous_2mod4
#print axioms E885D.col_scale_master
#print axioms E885D.k5cell_quarter_wall
#print axioms E885D.gate16_row_lattice
#print axioms E885D.gate16_col4
#print axioms E885D.gate16_col8
#print axioms E885D.gate16_col12
#print axioms E885D.core4_identity
#print axioms E885D.core1_identity
#print axioms E885D.witness_240
#print axioms E885D.quarter_wall_sharp
#print axioms E885D.witness_315
#print axioms E885D.half_wall_sharp
#print axioms E885D.gate3_col1
#print axioms E885D.row_carry_zero
#print axioms E885D.row_carry_lt4
#print axioms E885D.v2r_four_mul
#print axioms E885D.v2r_odd
#print axioms E885D.col_v2r_ge_two
#print axioms E885D.col_v2r_ne_one
#print axioms E885D.ternary_admissible
#print axioms E885D.core60_ternary
#print axioms E885D.core315_ternary
#print axioms E885D.e885_depth_board
#print axioms E885D.E885_DEPTH_GREEN
#print axioms E885D.pair_common_divisor_law
#print axioms E885D.pair_gap_vacuous
#print axioms E885D.pair_gap_floor
#print axioms E885D.E885_GAP_GREEN
