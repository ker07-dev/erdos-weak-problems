import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

-- Family pattern (green kernels, K30/K36/K37 chains): explicit depth headroom.
set_option maxRecDepth 262144
set_option maxHeartbeats 4000000
set_option exponentiation.threshold 1000

/-!
# ERDŐS #406 — THE DEFICIT-WINDOW CAP KERNEL (FULL-ASSAULT-S110 / p04, ATTACKER retry)

## THE FRONT (lane-406-sustain / MANIFEST row 62)

The universal cap/growth question: **CAP(C)** — for every primitive-Cantor
number (0/1-ternary, `n % 3 = 1`), `v2r n ≤ ternaryLog3 n + C`. Kernel 68
(`CapLaw406.lean`) proved: any explicit **C ≤ 185** closes Erdős #406 outright
through the census composition; the composition boundary is `K₀ = 251`.
The prior assault (`CapTower406.lean`) banked the multiplicative block: the
dissociation-tower caps (C = 2 / C = 0) and the pair-product rider kill.
This kernel attacks the SAME front from the magnitude side and lands the
**DEFICIT WINDOW**: every Cantorian rider's cap deficit is pinned —
unconditionally, all parameters, zero hypotheses, zero sorries.

## WHAT THIS KERNEL PROVES (new mathematics, all parameters, zero hypotheses)

* **LAW D1 — THE 53/42 DEFICIT FLOOR** (`deficit_lower`): every rider
  (a 0/1-ternary value `∑_{i∈S} 3^i = 2^(2K)` with top position `M`) obeys
  `42·M ≤ 53·K`. Chain: certificate `2^84 < 3^53` (kernel-decided), the
  top-lower magnitude face `3^M ≤ 2^(2K)`, pow-lifts, exponent
  normalization — all `≤`-machinery, no strict-mul lemmas.

* **LAW D2 — THE 34/27 DEFICIT CEILING** (`deficit_upper`): every rider obeys
  `34·K ≤ 27·M + 9`. Chain: certificate `3^17 < 2^27` (kernel-decided) +
  the top-upper window `2^(2K+1) + 1 ≤ 3^(M+1)` + the same pow-lift spine.

* **LAW D3 — THE DEFICIT WINDOW** (`deficit_window`): with `D := 2K − M`:
  `31·K ≤ 42·D` and `27·D < 20·K + 10`. Composed: the deficit of every
  Cantorian rider lives in a window of width `< K/378 + 1` — the top digit
  is pinned to within `0.26%` of `53K/42`.

* **LAW D4 — THE K₀ COLLISION** (`cantorian_needs_cap_186`): every rider
  with `K ≥ 251` has `D ≥ 186` — it **VIOLATES CAP(185)**. The banked
  composition boundary `K₀ = 251` is now the unconditional collision
  boundary between the cap law and the survivor lattice.

* **LAW D5 — THE COMPOSITION, MACHINE-FORMAL** (`cap185_census_imply_act`):
  `CAP(185)` + the census below `2^520` (both as EXPLICIT, clearly-labeled
  open hypotheses) ⟹ no Cantorian exponent `K ≥ 8` — Theorem 16 of the lane
  in Lean, every arithmetic link unconditional.

* **LAW P1 — THE PERIOD LAW** (`three_pow_two_pow_j_mod`): `3^(2^j) ≡ 1
  (mod 2^(j+2))` for every `j ≥ 1` (the banked period law with exactness).

* **LAW P2 — THE PERIODICITY LIFT** (`three_pow_mul_period`):
  `3^(p + q·2^j) ≡ 3^p (mod 2^(j+2))` for every `j ≥ 1`.

* **LAW P3 — THE OCCUPANCY RUNG** (`occ_termwise`): for every depth `t ≥ 3`
  and every position-set: the digit-sum mod `2^t` equals the class-lifted
  sum `∑ 3^(i mod 2^(t−2))` mod `2^t` — the whole rung system of the
  moment-occupancy ladder in ONE theorem; `occ_rung_mod8` is the `t = 3`
  face (the mod-8 budget law's machine shape).

* **LAW D6 — THE WINDOW KILL SET** (`window_kill`): every exponent `K`
  whose i_max-window is EMPTY — no integer `M` with `34·K ≤ 27·M + 9` and
  `42·M ≤ 53·K` — is DEAD (`4^K` owns a trit 2): a rider's max position
  MUST live in the window (`rider_window_membership`). Battery §T4b
  cross-checks the kill set `{2, 3, 6, 7, 10, 11, 13, 14, 15, 17, 18, 19,
  21, 22, 25, 26, 29, ...}` — 56 of the first 120 exponents — against the
  direct ternary digit scan of `4^K`: every window-killed `K` owns a trit 2.
  Instance: `two_not_cantorian` — `4^2 = 16 = 121₃` is dead in three lines.

## THE HONEST SCOPE

The act is NOT claimed. CAP(185) itself (the anti-concentration wall) is NOT
claimed — it enters only as the explicitly-labeled open hypothesis of Law D5.
The window does not close the act either: 64 of the first 120 exponents keep a
nonempty window (the window KILLS 56 of 120 — Law D6 — but the survivors of
the window kill, e.g. `K ∈ {5, 8, 9, 12, ...}`, stay boxed, not dead). The
count-form `E + 3O` of the mod-8 budget law and the `noTernaryTwo ↔
Finset-sum` rider bridge are the lane's banked battery content; the theorems
carry the rider in explicit Finset-sum form, which is the same semantic
content (a 0/1-ternary value IS its support sum).
-/

namespace DeficitWindow406

/-! ## §0 The engine (Kernel-68 idioms, self-contained) -/

/-- `v2r (2^j) = j` (Kernel-68 idiom). -/
theorem v2r_two_pow (j : Nat) : v2r (2^j) = j := by
  induction j with
  | zero =>
    have h1 : (2:Nat)^0 = 1 := by rw [Nat.pow_zero]
    rw [h1, v2r.eq_def 1]
    simp
  | succ j ih =>
    have hval : (2:Nat)^(j+1) = 2 * 2^j := by rw [Nat.pow_succ 2 j]; ring
    have hne : 2 * 2^j ≠ 0 := by omega
    have hmod : (2 * 2^j) % 2 = 0 := by omega
    have hdiv : (2 * 2^j) / 2 = 2^j := by omega
    rw [hval, v2r.eq_def (2 * 2^j), if_neg hne, if_pos hmod, hdiv, ih]
    omega

/-- Exponent monotonicity for base three (Kernel-68 idiom). -/
theorem three_pow_mono (x y : Nat) (h : x ≤ y) : 3^x ≤ 3^y := by
  obtain ⟨d, hd⟩ : ∃ d, y = x + d := ⟨y - x, by omega⟩
  rw [hd, Nat.pow_add]
  have hpd : 0 < (3:Nat)^d := Nat.pow_pos (by decide)
  calc 3^x = 3^x * 1 := (Nat.mul_one _).symm
    _ ≤ 3^x * 3^d := Nat.mul_le_mul_left _ hpd

/-- Exponent monotonicity for base two. -/
theorem two_pow_le_two_pow (x y : Nat) (h : x ≤ y) : 2^x ≤ 2^y := by
  obtain ⟨d, hd⟩ : ∃ d, y = x + d := ⟨y - x, by omega⟩
  rw [hd, Nat.pow_add]
  have hpd : 0 < (2:Nat)^d := Nat.pow_pos (by decide)
  calc 2^x = 2^x * 1 := (Nat.mul_one _).symm
    _ ≤ 2^x * 2^d := Nat.mul_le_mul_left _ hpd

/-- The pow-lift (weak): `a ≤ b → a^n ≤ b^n` — `Nat.mul_le_mul` induction. -/
theorem pow_le_pow_left' {a b : Nat} (h : a ≤ b) (n : Nat) : a^n ≤ b^n := by
  induction n with
  | zero => simp
  | succ n ih => exact Nat.mul_le_mul h ih

/-- **THE STRICT-LIFT SPINE**: `x^K + 1 ≤ (x+1)^K` for every `K ≥ 1` — the
only strict-power fact needed, built from `≤`-machinery alone. -/
theorem pow_succ_ge_add_one (x : Nat) : ∀ K : Nat, 0 < K → x^K + 1 ≤ (x+1)^K := by
  intro K
  induction K with
  | zero => omega
  | succ K ih =>
    by_cases hK : 0 < K
    · have hexp : (x^K + 1) * (x+1) = x^(K+1) + x^K + x + 1 := by
        rw [Nat.pow_succ x K]; ring
      have hmul : (x^K + 1) * (x+1) ≤ (x+1)^K * (x+1) :=
        Nat.mul_le_mul ih (Nat.le_refl _)
      have hfin : x^(K+1) + 1 ≤ (x^K + 1) * (x+1) := by
        rw [hexp]; omega
      exact Nat.le_trans hfin hmul
    · have hK0 : K = 0 := by omega
      subst hK0
      have hq1 : x^(0+1) = x := by rw [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
      have hp1 : (x+1)^(0+1) = x+1 := by rw [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
      rw [hq1, hp1]
      omega

/-- `3^M ≤ 1 → M = 0` (the rider-collapse face for `K = 0`). -/
theorem three_pow_le_one (M : Nat) (h : 3^M ≤ 1) : M = 0 := by
  cases M with
  | zero => rfl
  | succ M =>
    have h3 : (3:Nat)^1 ≤ 3^(M+1) := three_pow_mono 1 (M+1) (by omega)
    rw [Nat.pow_one] at h3
    omega

/-- `2^n < 3^n` for every `n ≥ 1` (the two-worlds separation). -/
theorem two_pow_lt_three_pow : ∀ n : Nat, 0 < n → 2^n < 3^n := by
  intro n
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases hn : 0 < n
    · have h1 : 2^(n+1) = 2^n + 2^n := by rw [Nat.pow_succ 2 n]; ring
      have h2 : 3^(n+1) = 3^n + 3^n + 3^n := by rw [Nat.pow_succ 3 n]; ring
      have h := ih hn
      omega
    · have hn0 : n = 0 := by omega
      subst hn0
      decide

/-- The floor law: `3^(ternaryLog3 n) ≤ n` for positive `n` (Kernel-68 idiom). -/
theorem three_pow_ternaryLog3_le (n : Nat) : 0 < n → 3^(ternaryLog3 n) ≤ n := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro hn
    by_cases h3 : n < 3
    · rw [ternaryLog3, if_pos h3, Nat.pow_zero]
      omega
    · have hdiv : 0 < n / 3 := by omega
      have hlt : n / 3 < n := Nat.div_lt_self (by omega) (by decide)
      have hrec := ih (n / 3) hlt hdiv
      rw [ternaryLog3, if_neg h3]
      have hexp : (3:Nat)^(1 + ternaryLog3 (n/3)) = 3 * 3^(ternaryLog3 (n/3)) := by
        rw [Nat.pow_add, Nat.pow_one]
      rw [hexp]
      have h3div : 3 * (n / 3) ≤ n := by omega
      calc 3 * 3^(ternaryLog3 (n/3)) ≤ 3 * (n / 3) := Nat.mul_le_mul_left _ hrec
        _ ≤ n := h3div

/-- The floor maximality law: `3^M ≤ n → M ≤ ternaryLog3 n`. -/
theorem ternaryLog3_ge_of_three_pow_le : ∀ M n : Nat, 3^M ≤ n → M ≤ ternaryLog3 n := by
  intro M
  induction M with
  | zero => intro n h; exact Nat.zero_le _
  | succ M ih =>
    intro n h
    have h3M : 0 < 3^M := Nat.pow_pos (by decide)
    have hsplit : 3^(M+1) = 3^M * 3 := Nat.pow_succ 3 M
    have hge3 : 3 ≤ n := by omega
    have hlog : ternaryLog3 n = 1 + ternaryLog3 (n / 3) := by
      rw [ternaryLog3, if_neg (by omega : ¬ n < 3)]
    have hdiv : 3^M ≤ n / 3 := by omega
    have hrec := ih (n / 3) hdiv
    omega

/-- The single-member sum bound: `g a ≤ t.sum g` whenever `a ∈ t`. -/
theorem le_sum_of_mem {α : Type*} [DecidableEq α] (t : Finset α) (g : α → Nat)
    (a : α) : a ∈ t → g a ≤ t.sum g := by
  induction t using Finset.induction_on with
  | empty => intro ha; exact absurd ha (Finset.not_mem_empty a)
  | insert b t hb ih =>
    intro ha
    rcases Finset.mem_insert.mp ha with rfl | hne
    · rw [Finset.sum_insert hb]
      exact Nat.le_add_right _ _
    · have h1 := ih hne
      rw [Finset.sum_insert hb]
      exact Nat.le_trans h1 (Nat.le_add_left _ _)

/-- The subset-sum bound: `s ⊆ t → s.sum g ≤ t.sum g`. -/
theorem sum_le_of_subset' {α : Type*} [DecidableEq α] (s t : Finset α) (g : α → Nat) :
    s ⊆ t → s.sum g ≤ t.sum g := by
  induction s using Finset.induction_on with
  | empty => intro _; exact Nat.zero_le _
  | insert a s ha ih =>
    intro h
    have ha' : a ∈ t := h (Finset.mem_insert_self a s)
    have h1 : g a ≤ t.sum g := le_sum_of_mem t g a ha'
    have hs : s ⊆ t := fun x hx => h (Finset.mem_insert_of_mem hx)
    have h2 := ih hs
    rw [Finset.sum_insert ha]
    omega

/-- **THE GEOMETRIC SPINE**: `2 * (∑ i ∈ range n, 3^i) + 1 = 3^n`. -/
theorem geom_three (n : Nat) : 2 * (∑ i ∈ Finset.range n, 3^i) + 1 = 3^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    have hp : 3^(n+1) = 3^n + 3^n + 3^n := by rw [Nat.pow_succ 3 n]; ring
    rw [hp]
    omega

/-- Every nonempty Finset of naturals owns a maximum (element + bound). -/
theorem finset_exists_max : ∀ S : Finset Nat, S.Nonempty →
    ∃ M, M ∈ S ∧ ∀ i ∈ S, i ≤ M := by
  intro S
  induction S using Finset.induction_on with
  | empty => intro h; exact absurd h (by simp)
  | insert b t hb ih =>
    intro h
    by_cases ht : t.Nonempty
    · obtain ⟨M, hMmem, hMbound⟩ := ih ht
      by_cases hle : b ≤ M
      · refine ⟨M, Finset.mem_insert_of_mem hMmem, ?_⟩
        intro i hi
        rcases Finset.mem_insert.mp hi with rfl | his
        · exact hle
        · exact hMbound i his
      · refine ⟨b, Finset.mem_insert_self b t, ?_⟩
        intro i hi
        rcases Finset.mem_insert.mp hi with rfl | his
        · exact Nat.le_refl b
        · have hbM := hMbound i his
          omega
    · refine ⟨b, Finset.mem_insert_self b t, ?_⟩
      intro i hi
      rcases Finset.mem_insert.mp hi with rfl | his
      · exact Nat.le_refl b
      · have hne : t.Nonempty := ⟨i, his⟩
        exact absurd hne ht

/-! ## §1 THE TOP-DIGIT WINDOW (universal) -/

/-- **THE LOWER MAGNITUDE FACE**: the top term `3^M` alone does not exceed the
rider sum. -/
theorem top_lower (S : Finset Nat) (K M : Nat) (hMem : M ∈ S)
    (hEq : ∑ i ∈ S, 3^i = 2^(2*K)) : 3^M ≤ 2^(2*K) := by
  have h1 := le_sum_of_mem S (fun i => 3^i) M hMem
  omega

/-- **THE UPPER MAGNITUDE FACE**: the whole rider sum is bounded by the
geometric sum through `M` — `2^(2*K+1) + 1 ≤ 3^(M+1)`. -/
theorem top_upper (S : Finset Nat) (K M : Nat) (hBound : ∀ i ∈ S, i ≤ M)
    (hEq : ∑ i ∈ S, 3^i = 2^(2*K)) : 2^(2*K + 1) + 1 ≤ 3^(M+1) := by
  have hsub : S ⊆ Finset.range (M+1) := by
    intro x hx
    rw [Finset.mem_range]
    exact Nat.lt_succ_of_le (hBound x hx)
  have hle : ∑ i ∈ S, 3^i ≤ ∑ i ∈ Finset.range (M+1), 3^i :=
    sum_le_of_subset' S (Finset.range (M+1)) (fun i => 3^i) hsub
  have hgeom := geom_three (M+1)
  have hp : (2:Nat)^(2*K+1) = 2^(2*K) * 2 := Nat.pow_succ 2 (2*K)
  rw [hp]
  omega

/-! ## §2 The rational certificates (kernel-decided) -/

/-- **THE 53/84 CERTIFICATE**: `2^84 + 1 ≤ 3^53` (`log₃ 2 < 53/84`). -/
theorem cert_two84 : (2:Nat)^84 + 1 ≤ (3:Nat)^53 := by decide

/-- **THE 17/27 CERTIFICATE**: `3^17 + 1 ≤ 2^27` (`log₃ 2 > 17/27`). -/
theorem cert_three17 : (3:Nat)^17 + 1 ≤ (2:Nat)^27 := by decide

/-! ## §3 THE DEFICIT LAWS -/

/-- **LAW D1 — THE 53/42 DEFICIT FLOOR.** Every rider with top position `M`
satisfies `42·M ≤ 53·K`. All `≤`-machinery: the certificate lift
`2^{84K}+1 ≤ 3^{53K}`, the top-lower face `3^{42M} = (3^M)^42 ≤
(2^{2K})^42 = 2^{84K}`, and `3^{53K+1} ≤ 3^{42M}` under the by-contrapositive
hypothesis `53K+1 ≤ 42M`. -/
theorem deficit_lower (S : Finset Nat) (K M : Nat) (hMem : M ∈ S)
    (hEq : ∑ i ∈ S, 3^i = 2^(2*K)) : 42 * M ≤ 53 * K := by
  by_cases hK : 0 < K
  · by_contra h
    have hbad : 53 * K + 1 ≤ 42 * M := by omega
    have hsplit : 3^(53*K + 1) = 3^(53*K) * 3 := Nat.pow_succ 3 (53*K)
    have h1 : 3^(53*K + 1) ≤ 3^(M*42) := three_pow_mono _ _ (by omega)
    have hC : (3:Nat)^(M*42) = (3^M)^42 := Nat.pow_mul 3 M 42
    have htop := top_lower S K M hMem hEq
    have hlift2 : (3^M)^42 ≤ (2^(2*K))^42 := pow_le_pow_left' htop 42
    have he : (2:Nat)^((2*K)*42) = (2^(2*K))^42 := Nat.pow_mul 2 (2*K) 42
    have hn : (2*K)*42 = 84*K := by ring
    rw [hn] at he
    have hb2 : (2:Nat)^(84*K) = (2^84)^K := Nat.pow_mul 2 84 K
    have hcert : (2:Nat)^84 + 1 ≤ (3:Nat)^53 := cert_two84
    have ha := pow_succ_ge_add_one (2^84) K hK
    have hc' : (2^84 + 1)^K ≤ (3^53)^K := pow_le_pow_left' hcert K
    have hK1 : (3:Nat)^(53*K) = (3^53)^K := Nat.pow_mul 3 53 K
    omega
  · have hK0 : K = 0 := by omega
    subst hK0
    have hEq1 : ∑ i ∈ S, 3^i = 1 := by rw [hEq, Nat.mul_zero, Nat.pow_zero]
    have h3M : 3^M ≤ ∑ i ∈ S, 3^i := le_sum_of_mem S (fun i => 3^i) M hMem
    have hM0 : M = 0 := three_pow_le_one M (by omega)
    omega

/-- **LAW D2 — THE 34/27 DEFICIT CEILING.** Every rider with top position `M`
satisfies `34·K ≤ 27·M + 9`. Chain: under the by-contrapositive hypothesis
`27(M+1) ≤ 17(2K+1)` the periodicity spine gives `2^{54K+27}+1 ≤
(2^{2K+1}+1)^{27} ≤ 3^{27(M+1)} ≤ 3^{17(2K+1)} = (3^{17})^{2K+1} ≤
(2^{27}−1)^{2K+1} < 2^{54K+27}` — contradiction. -/
theorem deficit_upper (S : Finset Nat) (K M : Nat) (hBound : ∀ i ∈ S, i ≤ M)
    (hEq : ∑ i ∈ S, 3^i = 2^(2*K)) : 34 * K ≤ 27 * M + 9 := by
  by_contra h
  have hbad : 27 * (M + 1) ≤ 17 * (2*K + 1) := by omega
  have htop := top_upper S K M hBound hEq
  have hA : (2^(2*K+1) + 1)^27 ≤ (3^(M+1))^27 := pow_le_pow_left' htop 27
  have hB := pow_succ_ge_add_one (2^(2*K+1)) 27 (by decide)
  have hC : (3:Nat)^((M+1)*27) = (3^(M+1))^27 := Nat.pow_mul 3 (M+1) 27
  have hD : (3:Nat)^((M+1)*27) ≤ 3^(17*(2*K+1)) := three_pow_mono _ _ (by omega)
  have hE : (3:Nat)^(17*(2*K+1)) = (3^17)^(2*K+1) := Nat.pow_mul 3 17 (2*K+1)
  have hcert : (3:Nat)^17 + 1 ≤ (2:Nat)^27 := cert_three17
  have hF : (3^17)^(2*K+1) ≤ (2^27 - 1)^(2*K+1) :=
    pow_le_pow_left' (show (3:Nat)^17 ≤ (2:Nat)^27 - 1 from by omega) (2*K+1)
  have hG := pow_succ_ge_add_one (2^27 - 1) (2*K+1) (by omega)
  have hp27 : 0 < (2:Nat)^27 := Nat.pow_pos (by decide)
  have hGn : ((2:Nat)^27 - 1 + 1)^(2*K+1) = (2^27)^(2*K+1) := by
    rw [show (2:Nat)^27 - 1 + 1 = (2:Nat)^27 from by omega]
  have hW : (2^27)^(2*K+1) = 2^(54*K+27) := by
    rw [← Nat.pow_mul 2 27 (2*K+1), show 27*(2*K+1) = 54*K+27 from by ring]
  have hK' : (2^(2*K+1))^27 = 2^(54*K+27) := by
    have hp := (Nat.pow_mul 2 (2*K+1) 27).symm
    rw [show (2*K+1)*27 = 54*K+27 from by ring] at hp
    exact hp
  omega

/-- **LAW D3 — THE DEFICIT WINDOW.** For every rider with `1 ≤ K`: the top
position obeys `M < 2K`, and the DEFICIT `D := 2K − M` is boxed:
`31·K ≤ 42·D` and `27·D < 20·K + 10` — a window of width `< K/378 + 1`. -/
theorem deficit_window (S : Finset Nat) (K M : Nat) (hMem : M ∈ S)
    (hBound : ∀ i ∈ S, i ≤ M) (hEq : ∑ i ∈ S, 3^i = 2^(2*K)) (hK : 1 ≤ K) :
    M < 2 * K ∧ 31 * K ≤ 42 * (2*K - M) ∧ 27 * (2*K - M) < 20 * K + 10 := by
  have h1 : 42 * M ≤ 53 * K := deficit_lower S K M hMem hEq
  have h2 : 34 * K ≤ 27 * M + 9 := deficit_upper S K M hBound hEq
  have h3 := top_lower S K M hMem hEq
  have h4 : 2^(2*K) < 3^(2*K) := two_pow_lt_three_pow (2*K) (by omega)
  by_cases hM : 2 * K ≤ M
  · have hmono : 3^(2*K) ≤ 3^M := three_pow_mono _ _ (by omega)
    omega
  · omega

/-- **LAW D4 — THE K₀ COLLISION.** Every rider with `K ≥ 251` has deficit
`2K − M ≥ 186`: it VIOLATES `CAP(185)` outright. The banked composition
boundary `K₀ = 251` is the unconditional collision boundary between the cap
law and the survivor lattice (battery §T5 verifies the exactness: at `K =
250` the minimum deficit is exactly 185 — `CAP(185)` is EXACTLY borderline). -/
theorem cantorian_needs_cap_186 (S : Finset Nat) (K M : Nat) (hMem : M ∈ S)
    (hEq : ∑ i ∈ S, 3^i = 2^(2*K)) (hK : 251 ≤ K) : 186 ≤ 2*K - M := by
  have h1 : 42 * M ≤ 53 * K := deficit_lower S K M hMem hEq
  have h3 := top_lower S K M hMem hEq
  have h4 : 2^(2*K) < 3^(2*K) := two_pow_lt_three_pow (2*K) (by omega)
  have hM : M < 2*K := by
    by_contra hc
    have hmono : 3^(2*K) ≤ 3^M := three_pow_mono _ _ (by omega)
    omega
  omega

/-! ## §4 THE FULL COMPOSITION (conditional — the named open inputs explicit,
all arithmetic unconditional) -/

/-- The mod-3 face of every rider: `2^(2*K) % 3 = 1` (the `d₀ = 1` trit). -/
theorem two_pow_even_mod_three (K : Nat) : (2:Nat)^(2*K) % 3 = 1 := by
  induction K with
  | zero => decide
  | succ K ih =>
    have h22 : (2:Nat)^2 = 4 := by decide
    have hp : (2:Nat)^(2*(K+1)) = 2^(2*K) * 4 := by
      rw [show 2*(K+1) = 2*K + 2 from by ring, Nat.pow_add, h22]
    rw [hp, Nat.mul_mod, ih]
    decide

/-- **LAW D5 — THE COMPOSITION (Theorem 16 machine-formal).** With the two
named inputs — the cap law `CAP(185)` and the census below `2^520` — as
EXPLICIT hypotheses (both open statements, clearly labeled; every other
input is this kernel's unconditional content): no Cantorian exponent
`K ≥ 8` exists. Chain: `v2r(4^K) = 2K`; `ternaryLog3(4^K) = M` (the two
floor laws + the top window); `CAP` gives `2K ≤ M + 185`; Law D1 gives
`42M ≤ 53K`; together `31K ≤ 7770`, `K ≤ 250`, `2K ≤ 520`; the census
forces `2K ∈ {0, 2, 8}` — contradiction with `K ≥ 8`. -/
theorem cap185_census_imply_act
    (hCAP : ∀ S : Finset Nat, S.Nonempty → (∑ i ∈ S, 3^i) % 3 = 1 →
        v2r (∑ i ∈ S, 3^i) ≤ ternaryLog3 (∑ i ∈ S, 3^i) + 185)
    (hCensus : ∀ j : Nat, j ≤ 520 → ∀ S : Finset Nat, S.Nonempty →
        (∑ i ∈ S, 3^i = 2^j) → j = 0 ∨ j = 2 ∨ j = 8)
    (K : Nat) (S : Finset Nat) (hNE : S.Nonempty)
    (hEq : ∑ i ∈ S, 3^i = 2^(2*K)) (hK : 8 ≤ K) : False := by
  obtain ⟨M, hMmem, hMbound⟩ := finset_exists_max S hNE
  have hMod : (∑ i ∈ S, 3^i) % 3 = 1 := by rw [hEq]; exact two_pow_even_mod_three K
  have hcap := hCAP S hNE hMod
  rw [hEq] at hcap
  have hv2 : v2r (2^(2*K)) = 2*K := v2r_two_pow (2*K)
  have hpos : 0 < 2^(2*K) := Nat.pow_pos (by decide)
  have hfloor := three_pow_ternaryLog3_le (2^(2*K)) hpos
  have hTle : ternaryLog3 (2^(2*K)) ≤ M := by
    by_contra hcon
    have hgt : M + 1 ≤ ternaryLog3 (2^(2*K)) := by omega
    have hmono : 3^(M+1) ≤ 3^(ternaryLog3 (2^(2*K))) := three_pow_mono _ _ (by omega)
    have hwin := top_upper S K M hMbound hEq
    have hps : (2:Nat)^(2*K+1) = 2^(2*K) * 2 := Nat.pow_succ 2 (2*K)
    omega
  have hTge : M ≤ ternaryLog3 (2^(2*K)) :=
    ternaryLog3_ge_of_three_pow_le M (2^(2*K)) (top_lower S K M hMmem hEq)
  have h1 : 42 * M ≤ 53 * K := deficit_lower S K M hMmem hEq
  have hK250 : K ≤ 250 := by omega
  have hC := hCensus (2*K) (by omega) S hNE hEq
  rcases hC with h0 | h2 | h8 <;> omega

/-! ## §5 THE PERIOD LAW AND THE OCCUPANCY RUNG -/

/-- **LAW P1 — THE PERIOD LAW.** For every `j ≥ 1`: `3^(2^j) ≡ 1
(mod 2^(j+2))` — the exact periodicity of the trit ladder at depth `j+2`
(the banked period law, Lean-carried). -/
theorem three_pow_two_pow_j_mod (j : Nat) (hj : 1 ≤ j) :
    3^(2^j) % 2^(j+2) = 1 := by
  induction j with
  | zero => omega
  | succ j ih =>
    by_cases hj1 : 1 ≤ j
    · obtain ⟨c, hc⟩ : ∃ c, 3^(2^j) = 1 + 2^(j+2) * c := by
        have hdm : 2^(j+2) * (3^(2^j) / 2^(j+2)) + 3^(2^j) % 2^(j+2) = 3^(2^j) :=
          Nat.div_add_mod (2^(j+2)) (3^(2^j))
        have hmod := ih hj1
        rw [hmod] at hdm
        refine ⟨3^(2^j) / 2^(j+2), ?_⟩
        rw [Nat.add_comm]
        exact hdm.symm
      have hA : 2 * 2^(j+2) = 2^(j+3) := by
        rw [Nat.mul_comm, show (j:Nat)+3 = (j+2)+1 from by ring]
        exact (Nat.pow_succ 2 (j+2)).symm
      have hB : 2^(j+2) * 2^(j+2) = 2^(j+3) * 2^(j+1) := by
        have e1 : 2^(j+2) * 2^(j+2) = 2^((j+2)+(j+2)) := (Nat.pow_add 2 (j+2) (j+2)).symm
        have e2 : 2^(j+3) * 2^(j+1) = 2^((j+3)+(j+1)) := (Nat.pow_add 2 (j+3) (j+1)).symm
        rw [e1, e2, show (j:Nat)+2+(j+2) = (j+3)+(j+1) from by ring]
      have hsq : 3^(2^(j+1)) = (3^(2^j))^2 := by
        rw [Nat.pow_succ 2 j, Nat.pow_mul]
      have hexp : (3^(2^j))^2 = 1 + 2^(j+3) * (c + 2^(j+1)*c*c) := by
        have hp : (3^(2^j))^2 = 3^(2^j) * 3^(2^j) := by ring
        rw [hp, hc]
        have h1 : 2^(j+2)*c + 2^(j+2)*c = 2^(j+3)*c := by
          have hpre : 2^(j+2)*c + 2^(j+2)*c = 2 * (2^(j+2)*c) := Nat.two_mul (2^(j+2)*c)
          rw [hpre, ← Nat.mul_assoc, hA]
        have h2 : 2^(j+2)*c*(2^(j+2)*c) = 2^(j+3)*(2^(j+1)*c*c) := by
          rw [show 2^(j+2)*c*(2^(j+2)*c) = 2^(j+2)*2^(j+2)*c*c from by ring, hB]
          ring
        rw [show (1 + 2^(j+2)*c) * (1 + 2^(j+2)*c)
             = 1 + 2^(j+2)*c + 2^(j+2)*c + 2^(j+2)*c*(2^(j+2)*c) from by ring, h1, h2]
        ring
      have hmodnorm : (j:Nat)+1+2 = j+3 := by ring
      rw [hmodnorm, hsq, hexp]
      have hfin : (1 + 2^(j+3) * (c + 2^(j+1)*c*c)) % 2^(j+3) = 1 % 2^(j+3) :=
        Nat.add_mul_mod_self_left 1 (2^(j+3)) (c + 2^(j+1)*c*c)
      rw [hfin]
      have hp27 : 0 < (2:Nat)^(j+3) := Nat.pow_pos (by decide)
      have h16 : (2:Nat)^4 ≤ 2^(j+3) := two_pow_le_two_pow 4 (j+3) (by omega)
      have h4 : (2:Nat)^4 = 16 := by decide
      exact Nat.mod_eq_of_lt (by omega)
    · have hj0 : j = 0 := by omega
      subst hj0
      decide

/-- **LAW P2 — THE PERIODICITY LIFT.** `3^(p + q·2^j) ≡ 3^p (mod 2^(j+2))`
for every `j ≥ 1` and all `p, q` — every depth-`(j+2)` rung sees only the
position mod `2^j`. -/
theorem three_pow_mul_period (q p j : Nat) (hj : 1 ≤ j) :
    3^(p + q * 2^j) % 2^(j+2) = 3^p % 2^(j+2) := by
  induction q with
  | zero => rw [Nat.mul_zero, Nat.add_zero]
  | succ q ih =>
    have hexp : 3^(p + (q+1)*2^j) = 3^(p + q*2^j) * 3^(2^j) := by
      rw [show p + (q+1)*2^j = (p + q*2^j) + 2^j from by ring, Nat.pow_add]
    have hM : 0 < 2^(j+2) := Nat.pow_pos (by decide)
    rw [hexp, Nat.mul_mod, three_pow_two_pow_j_mod j hj, Nat.mul_one, ih]
    exact Nat.mod_eq_of_lt (Nat.mod_lt (3^p) hM)

/-- **LAW P3 — THE OCCUPANCY RUNG (the ladder's machine shape).** For every
depth `t ≥ 3` and every position-set `S`: the digit-sum mod `2^t` equals the
class-lifted sum `∑ 3^(i mod 2^(t−2))` mod `2^t` — the whole rung system of
the moment-occupancy ladder in ONE theorem. -/
theorem occ_termwise (S : Finset Nat) (t : Nat) (ht : 3 ≤ t) :
    (∑ i ∈ S, 3^i) % 2^t = (∑ i ∈ S, 3^(i % 2^(t-2))) % 2^t := by
  have hj : 1 ≤ t - 2 := by omega
  induction S using Finset.induction_on with
  | empty => rw [Finset.sum_empty, Finset.sum_empty]
  | insert a S ha ih =>
    have hterm : 3^a % 2^t = 3^(a % 2^(t-2)) % 2^t := by
      have hper := three_pow_mul_period (a / 2^(t-2)) (a % 2^(t-2)) (t-2) hj
      have hnorm : (t:Nat)-2+2 = t := by omega
      rw [hnorm] at hper
      have hkey : 3^a = 3^(a % 2^(t-2) + (a / 2^(t-2)) * 2^(t-2)) := by
        have hdm : (a / 2^(t-2)) * 2^(t-2) + a % 2^(t-2) = a :=
          Nat.div_add_mod (2^(t-2)) a
        calc 3^a = 3^((a / 2^(t-2)) * 2^(t-2) + a % 2^(t-2)) := by rw [hdm]
          _ = 3^(a % 2^(t-2) + (a / 2^(t-2)) * 2^(t-2)) := by rw [Nat.add_comm]
      rw [hkey]
      exact hper
    rw [Finset.sum_insert ha, Finset.sum_insert ha, Nat.add_mod, Nat.add_mod,
      hterm, ih]

/-- **THE MOD-8 BUDGET RING (the `t = 3` rung).** For every position-set
whose digit-sum is a multiple of 8 (every rider `K ≥ 2`): the rung
congruence `∑ 3^(i mod 2) ≡ 0 (mod 8)` — the Lean face of the banked
budget law `E + 3O ≡ 0 (mod 8)` (the count form `E`, `O` is the
class-collection of this sum — battery-verified in the lane). -/
theorem occ_rung_mod8 (S : Finset Nat) (h : (∑ i ∈ S, 3^i) % 8 = 0) :
    (∑ i ∈ S, 3^(i % 2)) % 8 = 0 := by
  have hrung := occ_termwise S 3 (by omega)
  have h81 : (2:Nat)^(3-2) = 2 := by decide
  rw [h81] at hrung
  have h82 : (2:Nat)^3 = 8 := by decide
  rw [h82] at hrung
  omega

/-! ## §5b THE WINDOW KILL SET (new unconditional exponent kills) -/

/-- Every Cantorian rider's max position lives in the deficit window: the
machine shape of the kill. -/
theorem rider_window_membership (S : Finset Nat) (K M : Nat) (hMem : M ∈ S)
    (hBound : ∀ i ∈ S, i ≤ M) (hEq : ∑ i ∈ S, 3^i = 2^(2*K)) :
    34 * K ≤ 27 * M + 9 ∧ 42 * M ≤ 53 * K :=
  ⟨deficit_upper S K M hBound hEq, deficit_lower S K M hMem hEq⟩

/-- **LAW D6 — THE WINDOW KILL.** If no integer `M` fits the window
(`34·K ≤ 27·M + 9` AND `42·M ≤ 53·K`), the exponent `K` is dead: no
Cantorian rider at that exponent exists. (Battery §T4b: 56 of the first 120
exponents die this way — all cross-checked against the digit scan.) -/
theorem window_kill (K : Nat)
    (hNo : ∀ M : Nat, (34 * K ≤ 27 * M + 9 ∧ 42 * M ≤ 53 * K) → False)
    (S : Finset Nat) (hNE : S.Nonempty)
    (hEq : ∑ i ∈ S, 3^i = 2^(2*K)) : False := by
  obtain ⟨M, hMmem, hMbound⟩ := finset_exists_max S hNE
  exact hNo M ⟨deficit_upper S K M hMbound hEq, deficit_lower S K M hMmem hEq⟩

/-- **THE FIRST WINDOW KILL INSTANCE**: `4^2 = 16 = 121₃` is dead — the
window at `K = 2` is empty (`M ≥ 3` from the ceiling face, `M ≤ 2` from
the floor face). -/
theorem two_not_cantorian (S : Finset Nat) (hNE : S.Nonempty)
    (hEq : ∑ i ∈ S, 3^i = 2^(2*2)) : False :=
  window_kill 2 (by intro M hM; omega) S hNE hEq

/-! ## §6 The receipts -/

#check v2r_two_pow
#check three_pow_mono
#check two_pow_le_two_pow
#check pow_le_pow_left'
#check pow_succ_ge_add_one
#check three_pow_le_one
#check two_pow_lt_three_pow
#check three_pow_ternaryLog3_le
#check ternaryLog3_ge_of_three_pow_le
#check le_sum_of_mem
#check sum_le_of_subset'
#check geom_three
#check finset_exists_max
#check top_lower
#check top_upper
#check cert_two84
#check cert_three17
#check deficit_lower
#check deficit_upper
#check deficit_window
#check cantorian_needs_cap_186
#check two_pow_even_mod_three
#check cap185_census_imply_act
#check three_pow_two_pow_j_mod
#check three_pow_mul_period
#check occ_termwise
#check occ_rung_mod8
#check rider_window_membership
#check window_kill
#check two_not_cantorian

#print axioms deficit_lower
#print axioms deficit_upper
#print axioms deficit_window
#print axioms cantorian_needs_cap_186
#print axioms cap185_census_imply_act
#print axioms three_pow_two_pow_j_mod
#print axioms three_pow_mul_period
#print axioms occ_termwise
#print axioms occ_rung_mod8
#print axioms window_kill
#print axioms two_not_cantorian

#eval "ERDOS406_DEFICITWINDOW_GREEN"

end DeficitWindow406
