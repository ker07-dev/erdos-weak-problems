import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

/-! # Erdős #243 — THE TAKENOUCHI WINDOW LAYER (round 2, FULL ASSAULT S110 / A-19)

Round-1 (lane-20, kernel51 CI-green) closed the Sylvester prefix kernel:
exact table, recursion equivalence, division-free telescope, greedy
window, terminal-forcing for every k. Round-2 attacks the PARENT front:
the round-1 STATUS.md residue, closed here unconditionally.

1. **THE PRODUCT-SURPASS LAW** (`window_surpass`): for EVERY growth-window
   family (d 0 ≥ 2 and d_{i+1} ≥ d_i² − d_i + 1, the Takenouchi window),
   each term is at least one past the FULL product of its predecessors:
   `dProd d n + 1 ≤ d n` — the Takenouchi product bound.
2. **THE TAKENOUCHI STRICT-DEFICIT / NON-REACHABILITY** (`window_deficit`,
   `window_unit_unreachable`): for EVERY growth-window family,
   Σ_{i<n} 1/d_i + 1/Π_{i<n} d_i ≤ 1 — division-free as
   `dNum d n + 1 ≤ dProd d n` — so the unit is NEVER reached by a finite
   window sum: `dNum d n < dProd d n`. THE growth-window non-reachability
   law named as round-1 residue, now closed for every n.
3. **THE SATURATION FORCING** (`window_sat_forces`): if a window family
   ever SATURATES the deficit bound (dNum d (n+1) + 1 = dProd d (n+1)),
   then both the sub-prefix saturates AND the new term is Sylvester-tight
   (`d n = dProd d n + 1`) — the two slacks of the step must both vanish.
4. **THE SATURATION RIGIDITY** (`window_saturation_rigid`): a saturating
   family has EVERY term Sylvester-tight: `∀ i < n, d i = dProd d i + 1`
   — the family IS the product recursion a_{i+1} = a_1⋯a_i + 1.
5. **THE SYLVESTER COINCIDENCE** (`sylv_coincidence`): a saturating
   family coincides with the canonical Sylvester sequence itself,
   `∀ i < n, d i = sv i` — the canonical sequence is the UNIQUE saturator:
   the parent-front rigidity layer (the distinct-prefix rigidity at the
   window class).
6. **THE SHARPNESS** (`sv_telescope`): the canonical family saturates for
   EVERY n — round-1's telescope re-derived inside the generic window
   machinery: the deficit law is tight exactly at Sylvester.
7. **THE ARSENAL BRIDGE**: ternary digit window on every window term +
   the anchor sv 3 = 43 = 1121₃ (`ErdosTernary2`).
8. **THE BOARD** (`e243r2_board`): the one-statement assembly.

Honest scope: rigidity here is at the growth-window class (Takenouchi
families with the product structure); representations with arbitrary
distinct denominators OUTSIDE the window class, and the classification
of ALL Egyptian representations of 1, remain open. Everything below is
complete and unconditional; zero sorry; tactic discipline = the banked
core laws (rw / simp only / omega / decide / exact / rcases / refine /
induction), the Arsenal the only import. -/

namespace E243R2

/-! ## §0 The generic window-family machinery. -/

/-- The running product of a family: `dProd d n = Π_{i<n} d i`
(dProd d 0 = 1; dProd d (n+1) = dProd d n * d n). -/
def dProd (d : Nat → Nat) : Nat → Nat
  | 0 => 1
  | (n + 1) => dProd d n * d n

/-- The complementary numerator: `dNum d n = Σ_{i<n} (Π_{j<n} d j)/(d i)`
— the numerator of Σ_{i<n} 1/d_i over the common denominator `dProd d n`
(division-free recursion: dNum d (n+1) = dNum d n * d n + dProd d n). -/
def dNum (d : Nat → Nat) : Nat → Nat
  | 0 => 0
  | (n + 1) => dNum d n * d n + dProd d n

/-- The canonical Sylvester sequence (round-1 `sylv`, pairwise recursion
form; the product form a_{n+1} = a_1⋯a_n + 1 is `sv_prod` below — the
two recursions coincide). -/
def sv : Nat → Nat
  | 0 => 2
  | (n + 1) => sv n * sv n - sv n + 1

/-- The exact six-term table (kernel-decided). -/
theorem sv_exact_6 :
    sv 0 = 2 ∧ sv 1 = 3 ∧ sv 2 = 7 ∧ sv 3 = 43 ∧
      sv 4 = 1807 ∧ sv 5 = 3263443 := by
  decide

/-- The window certificates of the canonical family (kernel-decided):
the deficit law is an EQUALITY at the canonical family at depths 3 and 4. -/
theorem sv_window_certificates :
    dNum sv 3 = 41 ∧ dProd sv 3 = 42 ∧ dNum sv 3 + 1 = dProd sv 3 ∧
      dNum sv 4 = 1805 ∧ dProd sv 4 = 1806 ∧ dNum sv 4 + 1 = dProd sv 4 := by
  decide

/-! ## §1 THE PRODUCT-SURPASS LAW (Takenouchi product bound). -/

/-- **THE PRODUCT-SURPASS LAW**: for every growth-window family
(d 0 ≥ 2 and d_{i+1} ≥ d_i² − d_i + 1), each term is at least one past
the FULL product of its predecessors: `dProd d n + 1 ≤ d n`. Same-breath
composition: the growth hypothesis feeds the induction hypothesis
(each term surpasses the product of all earlier terms) through
`Nat.mul_le_mul_right`; (P(n)+1)·d n ≤ d n·d n with d n ≥ P(n)+1. -/
theorem window_surpass (d : Nat → Nat) (hd : 2 ≤ d 0)
    (hg : ∀ i, d i * d i - d i + 1 ≤ d (i + 1)) (n : Nat) :
    dProd d n + 1 ≤ d n := by
  induction n with
  | zero =>
      have h : dProd d 0 = 1 := by decide
      omega
  | succ n ih =>
      have hmul : (dProd d n + 1) * d n ≤ d n * d n :=
        Nat.mul_le_mul_right (d n) ih
      rw [Nat.add_mul, Nat.one_mul] at hmul
      have hgrow := hg n
      simp only [dProd]
      omega

/-! ## §2 THE TAKENOUCHI STRICT-DEFICIT / NON-REACHABILITY LAW. -/

/-- **THE TAKENOUCHI STRICT-DEFICIT LAW** (the round-1 residue, closed):
for every growth-window family, `dNum d n + 1 ≤ dProd d n` — division-free
this is Σ_{i<n} 1/d_i + 1/Π_{i<n} d_i ≤ 1: the partial sums of ANY
Takenouchi-window family stay at most one-full-product shy of the unit.
Same-breath composition: the step feeds `window_surpass` (d n ≥ P(n)+1)
into the running numerator bound (dNum n + 1)·d n ≤ dProd n·d n. -/
theorem window_deficit (d : Nat → Nat) (hd : 2 ≤ d 0)
    (hg : ∀ i, d i * d i - d i + 1 ≤ d (i + 1)) (n : Nat) :
    dNum d n + 1 ≤ dProd d n := by
  induction n with
  | zero =>
      have h1 : dNum d 0 = 0 := by decide
      have h2 : dProd d 0 = 1 := by decide
      omega
  | succ n ih =>
      have hC : dProd d n + 1 ≤ d n := window_surpass d hd hg n
      have hmul : (dNum d n + 1) * d n ≤ dProd d n * d n :=
        Nat.mul_le_mul_right (d n) ih
      rw [Nat.add_mul, Nat.one_mul] at hmul
      simp only [dNum, dProd]
      omega

/-- The running product of a window family is positive. -/
theorem window_pos (d : Nat → Nat) (hd : 2 ≤ d 0)
    (hg : ∀ i, d i * d i - d i + 1 ≤ d (i + 1)) (n : Nat) :
    1 ≤ dProd d n := by
  induction n with
  | zero =>
      have h : dProd d 0 = 1 := by decide
      omega
  | succ n ih =>
      have hC : dProd d n + 1 ≤ d n := window_surpass d hd hg n
      have h1le : 1 ≤ d n := by omega
      have hmul : 1 * d n ≤ dProd d n * d n :=
        Nat.mul_le_mul_right (d n) ih
      simp only [dProd]
      omega

/-- **THE NON-REACHABILITY COROLLARY**: the unit is NEVER reached — for
every growth-window family and every n, `dNum d n < dProd d n` and
`dNum d n ≠ dProd d n` (cross-multiplied: Σ_{i<n} 1/d_i < 1 strictly). -/
theorem window_unit_unreachable (d : Nat → Nat) (hd : 2 ≤ d 0)
    (hg : ∀ i, d i * d i - d i + 1 ≤ d (i + 1)) (n : Nat) :
    dNum d n < dProd d n ∧ dNum d n ≠ dProd d n := by
  have h2 := window_deficit d hd hg n
  exact ⟨by omega, by omega⟩

/-! ## §3 THE SATURATION FORCING (the rigidity engine). -/

/-- **THE SATURATION FORCING**: if a window family saturates the deficit
bound at stage n+1 — `dNum d (n+1) + 1 = dProd d (n+1)`, i.e.
Σ_{i<n+1} 1/d_i = 1 − 1/P(n+1) — then BOTH step-slacks vanish: the
sub-prefix saturates (`dNum d n + 1 = dProd d n`) AND the new term is
Sylvester-tight (`d n = dProd d n + 1`, the window right edge). The two
inequalities of the deficit step are both equalities. -/
theorem window_sat_forces (d : Nat → Nat) (hd : 2 ≤ d 0)
    (hg : ∀ i, d i * d i - d i + 1 ≤ d (i + 1)) (n : Nat)
    (hsat : dNum d (n + 1) + 1 = dProd d (n + 1)) :
    dNum d n + 1 = dProd d n ∧ d n = dProd d n + 1 := by
  have hD : dNum d n + 1 ≤ dProd d n := window_deficit d hd hg n
  have hC : dProd d n + 1 ≤ d n := window_surpass d hd hg n
  have hsat2 : dNum d n * d n + dProd d n + 1 = dProd d n * d n := by
    simp only [dNum, dProd] at hsat
    exact hsat
  have hmul : (dNum d n + 1) * d n ≤ dProd d n * d n :=
    Nat.mul_le_mul_right (d n) hD
  rw [Nat.add_mul, Nat.one_mul] at hmul
  have hmg : d n = dProd d n + 1 := by omega
  rw [hmg] at hsat2
  simp only [Nat.mul_add, Nat.mul_one] at hsat2
  have hmulP : (dNum d n + 1) * dProd d n ≤ dProd d n * dProd d n :=
    Nat.mul_le_mul_right (dProd d n) hD
  rw [Nat.add_mul, Nat.one_mul] at hmulP
  refine ⟨by omega, hmg⟩

/-! ## §4 THE SATURATION RIGIDITY + THE SYLVESTER COINCIDENCE. -/

/-- **THE SATURATION RIGIDITY**: if a window family saturates the deficit
bound at ANY stage n, then EVERY term is Sylvester-tight:
`∀ i < n, d i = dProd d i + 1` — the family IS the product recursion
a_{i+1} = a_1⋯a_i + 1, term by term, with no freedom anywhere. -/
theorem window_saturation_rigid (d : Nat → Nat) (hd : 2 ≤ d 0)
    (hg : ∀ i, d i * d i - d i + 1 ≤ d (i + 1)) (n : Nat) :
    dNum d n + 1 = dProd d n → ∀ i, i < n → d i = dProd d i + 1 := by
  induction n with
  | zero => intro _ i hi; omega
  | succ n ih =>
      intro hsat i hi
      have hsplit := window_sat_forces d hd hg n hsat
      have hip := ih hsplit.1
      have hcase : i < n ∨ i = n := by omega
      rcases hcase with h | h
      · exact hip i h
      · rw [h]
        exact hsplit.2

/-- Product agreement: families agreeing below n have equal products. -/
theorem dProd_congr (d e : Nat → Nat) (n : Nat)
    (h : ∀ i, i < n → d i = e i) : dProd d n = dProd e n := by
  induction n with
  | zero =>
      have h1 : dProd d 0 = 1 := by decide
      have h2 : dProd e 0 = 1 := by decide
      omega
  | succ n ih =>
      have hn : d n = e n := h n (by omega)
      simp only [dProd]
      rw [ih, hn]

/-- The canonical family satisfies the product-form recursion
(round-1 `sylv_prod_succ`, re-derived in the generic machinery):
`sv n = dProd sv n + 1`. -/
theorem sv_prod (n : Nat) : sv n = dProd sv n + 1 := by
  induction n with
  | zero =>
      have h1 : sv 0 = 2 := by decide
      have h2 : dProd sv 0 = 1 := by decide
      omega
  | succ n ih =>
      simp only [sv, dProd]
      rw [ih]
      simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
      omega

/-- **THE SYLVESTER COINCIDENCE**: a saturating window family coincides
with the canonical Sylvester sequence itself — `∀ i < n, d i = sv i`.
The canonical sequence is the UNIQUE saturator of the Takenouchi
window: the parent-front rigidity (full prefix rigidity at the window
class — the saturation forces the whole family onto Sylvester term by
term). -/
theorem sylv_coincidence (d : Nat → Nat) (hd : 2 ≤ d 0)
    (hg : ∀ i, d i * d i - d i + 1 ≤ d (i + 1)) (n : Nat) :
    dNum d n + 1 = dProd d n → ∀ i, i < n → d i = sv i := by
  induction n with
  | zero => intro _ i hi; omega
  | succ n ih =>
      intro hsat i hi
      have hsplit := window_sat_forces d hd hg n hsat
      have hip := ih hsplit.1
      have hcongr : dProd d n = dProd sv n := dProd_congr d sv n hip
      have hcase : i < n ∨ i = n := by omega
      rcases hcase with h | h
      · exact hip i h
      · rw [h]
        rw [hsplit.2, hcongr]
        exact (sv_prod n).symm

/-! ## §5 THE SHARPNESS: the canonical family saturates. -/

/-- **THE TELESCOPE AT THE CANONICAL FAMILY** (round-1 `sylv_telescope`,
re-derived in the generic machinery): `dNum sv n + 1 = dProd sv n` —
the canonical family SATURATES the deficit bound for every n, so the
Takenouchi non-reachability law is TIGHT, with equality exactly at the
unique saturator (the Sylvester sequence). -/
theorem sv_telescope (n : Nat) : dNum sv n + 1 = dProd sv n := by
  induction n with
  | zero =>
      have h1 : dNum sv 0 = 0 := by decide
      have h2 : dProd sv 0 = 1 := by decide
      omega
  | succ n ih =>
      have hA : sv n = dProd sv n + 1 := sv_prod n
      have hf : dNum sv n * sv n + sv n = dProd sv n * sv n := by
        rw [← ih, Nat.add_mul]
        omega
      simp only [dNum, dProd]
      omega

/-- The canonical family is itself a growth-window family: the seed
2 ≤ sv 0 and the growth law hold with EQUALITY (the pairwise recursion
IS the window edge). -/
theorem sv_window_family :
    2 ≤ sv 0 ∧ ∀ i, sv i * sv i - sv i + 1 ≤ sv (i + 1) := by
  refine ⟨by decide, ?_⟩
  intro i
  simp only [sv]
  omega

/-! ## §6 The Arsenal bridge (ternary digit structure). -/

/-- **THE WINDOW DIGIT LAW (Arsenal bridge)**: every base-3 digit of
every term of EVERY family is a ternary digit — `ErdosTernary2.
lt_three_cases` applied at every term and every digit position. -/
theorem window_ternary_digit (d : Nat → Nat) (n j : Nat) :
    (d n / 3 ^ j) % 3 = 0 ∨ (d n / 3 ^ j) % 3 = 1 ∨ (d n / 3 ^ j) % 3 = 2 := by
  have hmod : (d n / 3 ^ j) % 3 < 3 := Nat.mod_lt _ (by omega)
  exact ErdosTernary2.lt_three_cases _ hmod

/-- **THE ANCHOR BRIDGE**: the canonical anchor sv 3 = 43 is 1121₃ —
all four base-3 digits Arsenal-certified (`ErdosTernary2.isTernaryDigit`),
and 1·27 + 1·9 + 2·3 + 1 = 43 certifies the expansion. -/
theorem e243r2_arsenal_anchor :
    ErdosTernary2.isTernaryDigit (43 % 3) = true ∧
      ErdosTernary2.isTernaryDigit ((43 / 3) % 3) = true ∧
      ErdosTernary2.isTernaryDigit ((43 / 9) % 3) = true ∧
      ErdosTernary2.isTernaryDigit ((43 / 27) % 3) = true ∧
      1 * 27 + 1 * 9 + 2 * 3 + 1 = 43 ∧ sv 3 = 43 := by
  decide

/-! ## §7 THE BOARD. -/

/-- **THE #243 ROUND-2 BOARD**: the one-statement assembly — the
product-surpass law, the Takenouchi strict-deficit non-reachability,
the strict unit form, positivity, the saturation forcing, the
saturation rigidity, the Sylvester coincidence (unique saturator), the
canonical sharpness (telescope + product recursion + window family
membership + certificates), the exact table, and the Arsenal ternary
bridges. Full statements, complete, unconditional. -/
theorem e243r2_board :
    (∀ d, 2 ≤ d 0 → (∀ i, d i * d i - d i + 1 ≤ d (i + 1)) →
        ∀ n, dProd d n + 1 ≤ d n) ∧
    (∀ d, 2 ≤ d 0 → (∀ i, d i * d i - d i + 1 ≤ d (i + 1)) →
        ∀ n, dNum d n + 1 ≤ dProd d n) ∧
    (∀ d, 2 ≤ d 0 → (∀ i, d i * d i - d i + 1 ≤ d (i + 1)) →
        ∀ n, dNum d n < dProd d n ∧ dNum d n ≠ dProd d n) ∧
    (∀ d, 2 ≤ d 0 → (∀ i, d i * d i - d i + 1 ≤ d (i + 1)) →
        ∀ n, 1 ≤ dProd d n) ∧
    (∀ d, 2 ≤ d 0 → (∀ i, d i * d i - d i + 1 ≤ d (i + 1)) →
        ∀ n, dNum d (n + 1) + 1 = dProd d (n + 1) →
          dNum d n + 1 = dProd d n ∧ d n = dProd d n + 1) ∧
    (∀ d, 2 ≤ d 0 → (∀ i, d i * d i - d i + 1 ≤ d (i + 1)) →
        ∀ n, dNum d n + 1 = dProd d n → ∀ i, i < n → d i = dProd d i + 1) ∧
    (∀ d, 2 ≤ d 0 → (∀ i, d i * d i - d i + 1 ≤ d (i + 1)) →
        ∀ n, dNum d n + 1 = dProd d n → ∀ i, i < n → d i = sv i) ∧
    (∀ n, dNum sv n + 1 = dProd sv n) ∧
    (∀ n, sv n = dProd sv n + 1) ∧
    2 ≤ sv 0 ∧
    (∀ i, sv i * sv i - sv i + 1 ≤ sv (i + 1)) ∧
    dNum sv 3 = 41 ∧ dProd sv 3 = 42 ∧ dNum sv 3 + 1 = dProd sv 3 ∧
    dNum sv 4 = 1805 ∧ dProd sv 4 = 1806 ∧ dNum sv 4 + 1 = dProd sv 4 ∧
    sv 0 = 2 ∧ sv 1 = 3 ∧ sv 2 = 7 ∧ sv 3 = 43 ∧ sv 4 = 1807 ∧
      sv 5 = 3263443 ∧
    (∀ d n j, (d n / 3 ^ j) % 3 = 0 ∨ (d n / 3 ^ j) % 3 = 1 ∨
        (d n / 3 ^ j) % 3 = 2) ∧
    ErdosTernary2.isTernaryDigit (43 % 3) = true ∧
    1 * 27 + 1 * 9 + 2 * 3 + 1 = 43 :=
  ⟨window_surpass, window_deficit, window_unit_unreachable, window_pos,
    window_sat_forces, window_saturation_rigid, sylv_coincidence,
    sv_telescope, sv_prod, sv_window_family.1, sv_window_family.2,
    sv_window_certificates.1, sv_window_certificates.2.1,
    sv_window_certificates.2.2.1, sv_window_certificates.2.2.2.1,
    sv_window_certificates.2.2.2.2.1, sv_window_certificates.2.2.2.2.2,
    sv_exact_6.1, sv_exact_6.2.1, sv_exact_6.2.2.1, sv_exact_6.2.2.2.1,
    sv_exact_6.2.2.2.2.1, sv_exact_6.2.2.2.2.2,
    window_ternary_digit, e243r2_arsenal_anchor.1,
    e243r2_arsenal_anchor.2.2.2.2.1⟩

/-! ## Receipt block. -/

#print axioms sv_exact_6
#print axioms sv_window_certificates
#print axioms window_surpass
#print axioms window_deficit
#print axioms window_pos
#print axioms window_unit_unreachable
#print axioms window_sat_forces
#print axioms window_saturation_rigid
#print axioms dProd_congr
#print axioms sv_prod
#print axioms sylv_coincidence
#print axioms sv_telescope
#print axioms sv_window_family
#print axioms window_ternary_digit
#print axioms e243r2_arsenal_anchor
#print axioms e243r2_board

#eval "E243R2_TAKENOUCHI_GREEN"

end E243R2
