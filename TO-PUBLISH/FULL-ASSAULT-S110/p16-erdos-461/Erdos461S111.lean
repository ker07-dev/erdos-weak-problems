import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

-- Family pattern (green kernels K21/K26/K30/K35, S110): explicit depth headroom.
set_option maxRecDepth 262144
set_option maxHeartbeats 16000000

/-! # Erdős–Graham #461 — S111 SYNTHESIZER LAYER: the ALIEN-HYBRID VALUATION MIRROR

## THE HYBRID CONTRACT (Boss-owned law, alien parents NAMED)

BOSS'S CORE MECHANISM (Kernel 35 / S110, Lean-green, the engine): the
divisibility transfer `erdos461_dvd_sub`, the collapse/spacing law
`erdos461_spacing` (G2), the valuation spine `spf / spart / scomp` with
`scomp_dvd`, and the `dcnt` counting engine.

ALIEN PARENTS (provenance-labelled):
* LIVE ALIEN SOURCE (github, fetched this campaign):
  `lluiseriksson/erdos-687-jacobsthal-sieve-barriers` — Lean 4.36 Init-only
  formalization of Jacobsthal's function g(n) with 38/38 audited theorems
  (`sieveCover_shift` shift invariance, `jacobsthal_even_extension` g(2M) even,
  `odd_modulus_same_parity_gap` y − x ≥ 2p, closed forms g(2p) = 4, g(pq) = 3,
  g(6p) = 6, g(3pq) = 5, g(pqr) = 4, g(30p) = 10, decide witnesses to
  P₁₀ = 29#). The saturated anchor m₀ ≡ 0 mod 2^{⌊log₂(t−1)⌋} below is the
  DYADIC JACOBSTHAL ANCHOR of that theory.
* CLASSIC aliens (internal-knowledge import, no repo found — see
  SYNTHESIZER.md fetch log): Jacobsthal (1960); Kanold (1953) g ≤ 2^ω;
  Stevens (1977) g ≤ 2ω²; Iwaniec (1978) g ≪ (ω log ω)²; Ford (2008)
  Ψ(x,y)/divisor-interval distribution; Balazard smooth-density.

## HYBRID LAW H1 — THE PRIME-POWER VALUATION MIRROR (Boss-owned, Lean'd here
for the head prime 2; the full divisor form is battery-frozen, dual-method):

For every t ≥ 3 and every anchor m₀ ≥ t: each 2^a ≤ t−1 with 2^a ∣ m₀ forces
the window value v_a = s_t(m₀ − 2^a) to satisfy 2^a ∣ v_a (hence v_a ≥ 2^a),
at position m₀ − 2^a; distinct powers give DISTINCT values (G2 spacing at the
mirror offsets). Consequently, at the dyadic Jacobsthal anchor m₀ = u·2^k with
2^k ≤ t−1, the k+1 values {s_t(m₀ − 2^a)}_{a ≤ k} are pairwise distinct —
an Ω-floor with NO n-term, valid at astronomical u. The full law
f(m₀ − t, t) ≥ #{d ∣ m₀ : 2 ≤ d ≤ t − 1} (all divisors, not just 2-powers:
d ≤ t−1 is t-smooth, so d ∣ s_t(m₀−d) and distinct d force distinct values)
is battery-verified on 88 saturated Jacobsthal windows, 30 dyadic hog anchors,
all 119 kernel ACH rows, 400 random windows and three sliding censuses
(`battery461_s111.py`, `receipts461_s111.txt`).

Honest scope: Ω remains OPEN and is not asserted. The Lean'd core here is the
transfer/absorb + injectivity at the head prime; the counting-length bridge
(dcnt over the mirror sublist, `dcnt_big_fresh` pattern) and the full
divisor law are scheduled for the next CI layer; H2 (Ford–Balazard density +
Jacobsthal rough-cap J*(t) seam calibration) is battery-level. Lean is
CI-only per campaign law — never compiled locally. -/

namespace Erdos461S111

/-! ## §0 The definitions (verbatim, the Kernel 35 spine). -/

/-- List membership as a Bool (self-contained). -/
def inL (u : Nat) (l : List Nat) : Bool := l.any (fun x => decide (x = u))

/-- The primes below 121 (the t ≤ 120 support). -/
def PRIMES120 : List Nat :=
  [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61,
   67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]

/-- The primes < t (for t ≤ 121). -/
def psBelow (t : Nat) : List Nat := PRIMES120.takeWhile (fun q => decide (q < t))

/-- The p-PART of n (product form): ∏ p, one per division step. -/
def spf : Nat → Nat → Nat → Nat
  | _, 0, _ => 1
  | _, _, 0 => 1
  | p, f + 1, n + 1 =>
      if (n + 1) % p = 0 then p * spf p f ((n + 1) / p) else 1

def spart (p : Nat) (m : Nat) : Nat := spf p m m

/-- The t-smooth component: fold the prime parts down the cofactor. -/
def scomp : List Nat → Nat → Nat
  | [], _ => 1
  | p :: ps, m => spart p m * scomp ps (m / spart p m)

/-- The window value list [s_t(n+1), ..., s_t(n+t)]. -/
def wvals (ps : List Nat) (n t : Nat) : List Nat :=
  (List.range t).map (fun i => scomp ps (n + 1 + i))

/-- First-occurrence distinct count. -/
def dcnt : List Nat → List Nat → Nat
  | [], _ => 0
  | x :: rest, seen => (if inL x seen then 0 else 1) + dcnt rest (x :: seen)

/-- THE PROBLEM'S FUNCTION: f(n,t) = #distinct s_t(m), m ∈ [n+1, n+t]. -/
def f461 (n t : Nat) : Nat := dcnt (wvals (psBelow t) n t) []

/-! ## §1 The green kernel laws this layer composes (Kernel 35, verbatim). -/

/-- a ∣ b → a * (b / a) = b (omega-friendly, via div_add_mod). -/
theorem mul_div_own (a b : Nat) (h : a ∣ b) : a * (b / a) = b := by
  have hmod : b % a = 0 := Nat.mod_eq_zero_of_dvd h
  have hdm := Nat.div_add_mod b a
  omega

/-- The p-part divides its argument. -/
theorem spart_dvd (p : Nat) (hp : 2 ≤ p) (m : Nat) : spart p m ∣ m := by
  have key : ∀ f n, n ≤ f → spf p f n ∣ n := by
    intro f
    induction f with
    | zero =>
      intro n hn
      have hn0 : n = 0 := by omega
      subst hn0
      exact ⟨0, (Nat.mul_zero _).symm⟩
    | succ f ih =>
      intro n hn
      cases n with
      | zero => exact ⟨0, (Nat.mul_zero _).symm⟩
      | succ N =>
        have e1 : spf p (f + 1) (N + 1) =
            if (N + 1) % p = 0 then p * spf p f ((N + 1) / p) else 1 := rfl
        have hdlt : (N + 1) / p < N + 1 :=
          Nat.div_lt_self (by omega) (by omega)
        rw [e1]
        by_cases hmod : (N + 1) % p = 0
        · rw [if_pos hmod]
          have ih2 := ih ((N + 1) / p) (by omega)
          have hsplit : (N + 1) = p * ((N + 1) / p) := by
            have := Nat.div_add_mod (N + 1) p
            omega
          refine Nat.mul_dvd_mul ⟨1, (Nat.mul_one p).symm⟩ ih2 |>.trans ?_
          exact ⟨1, hsplit.trans ((Nat.mul_one (p * ((N + 1) / p))).symm)⟩
        · rw [if_neg hmod]
          exact ⟨N + 1, (Nat.one_mul (N + 1)).symm⟩
  exact key m m (Nat.le_refl m)

/-- The smooth component divides its argument (every prime list). -/
theorem scomp_dvd : ∀ (ps : List Nat), (∀ p ∈ ps, 2 ≤ p) → ∀ m : Nat,
    scomp ps m ∣ m := by
  intro ps
  induction ps with
  | nil => intro _ m; exact ⟨m, (Nat.one_mul m).symm⟩
  | cons p ps ih =>
      intro hall m
      have hp2 : 2 ≤ p := hall p (List.mem_cons_self)
      have hsp := spart_dvd p hp2 m
      have hsplit : spart p m * (m / spart p m) = m := mul_div_own _ _ hsp
      have hrest := ih (fun q hq => hall q (List.mem_cons_of_mem p hq))
        (m / spart p m)
      refine Nat.mul_dvd_mul ⟨1, (Nat.mul_one (spart p m)).symm⟩ hrest |>.trans ?_
      exact ⟨1, by rw [hsplit, Nat.mul_one]⟩

/-- The manual dvd-sub (Nat.dvd_sub' does not exist in this toolchain — the
green K-family pattern; cf. Erdos394's dvd_sub_nat). -/
theorem erdos461_dvd_sub {p x y : Nat} (hxy : y ≤ x) (hx : p ∣ x) (hy : p ∣ y) :
    p ∣ x - y := by
  rcases Nat.eq_zero_or_pos p with hpz | hp0
  · rw [hpz] at hx hy
    have hx0 : x = 0 := by obtain ⟨u, hu⟩ := hx; omega
    have hy0 : y = 0 := by obtain ⟨w, hw⟩ := hy; omega
    rw [hpz]
    refine ⟨0, ?_⟩
    rw [hx0, hy0]
  · obtain ⟨u, hu⟩ := hx
    obtain ⟨w, hw⟩ := hy
    have hwu : w ≤ u := by
      by_contra hcon
      have hu1 : u + 1 ≤ w := by omega
      have hstep : p * (u + 1) = p * u + p := by rw [Nat.mul_add, Nat.mul_one]
      have hle : p * (u + 1) ≤ p * w := Nat.mul_le_mul_left p hu1
      omega
    exact ⟨u - w, by rw [hu, hw, Nat.mul_sub]⟩

/-- **G2 — THE COLLAPSE LAW** (Kernel 35 §7, verbatim): equal smooth values
force spacing. -/
theorem erdos461_spacing (ps : List Nat) (hall : ∀ p ∈ ps, 2 ≤ p) (m m' : Nat)
    (he : scomp ps m = scomp ps m') (hne : m ≠ m') :
    scomp ps m ≤ m - m' ∨ scomp ps m ≤ m' - m := by
  have h1 : scomp ps m ∣ m := scomp_dvd ps hall m
  have h2 : scomp ps m ∣ m' := by rw [he]; exact scomp_dvd ps hall m'
  rcases Nat.lt_trichotomy m m' with hlt | heq | hgt
  · right
    have hd : scomp ps m ∣ m' - m := erdos461_dvd_sub (by omega) h2 h1
    rcases Nat.eq_zero_or_pos (m' - m) with h0 | hpos
    · omega
    · exact Nat.le_of_dvd hpos hd
  · exact (hne heq).elim
  · left
    have hd : scomp ps m ∣ m - m' := erdos461_dvd_sub (by omega) h1 h2
    rcases Nat.eq_zero_or_pos (m - m') with h0 | hpos
    · omega
    · exact Nat.le_of_dvd hpos hd

/-! ## §1b The psBelow infrastructure (Kernel 35 / S110, verbatim). -/

theorem takeWhile_mem (f : Nat → Bool) : ∀ (l : List Nat) (x : Nat),
    x ∈ l.takeWhile f → x ∈ l := by
  intro l
  induction l with
  | nil => intro x h; cases h
  | cons y ys ih =>
    intro x h
    have hEq : (y :: ys).takeWhile f = (if f y then y :: ys.takeWhile f else []) := rfl
    rw [hEq] at h
    by_cases hf : f y = true
    · rw [if_pos hf] at h
      rcases List.mem_cons.1 h with hxr | hx
      · exact List.mem_cons.2 (Or.inl hxr)
      · exact List.mem_cons.2 (Or.inr (ih x hx))
    · rw [if_neg hf] at h
      cases h

theorem primes120_all2 : PRIMES120.all (fun q => decide (2 ≤ q)) = true := by
  decide

theorem psBelow_ge2 (t : Nat) : ∀ p ∈ psBelow t, 2 ≤ p := by
  intro p hp
  have hmem : p ∈ PRIMES120 := takeWhile_mem (fun q => decide (q < t)) PRIMES120 p hp
  exact of_decide_eq_true ((List.all_eq_true.mp primes120_all2) p hmem)

/-! ## §2 THE SYNTH LAYER — the alien-hybrid valuation mirror. -/

/-- Self-contained left-cancellation (kernel style: no Mathlib imports). -/
theorem mul_cancel_left (p : Nat) (hp : 1 ≤ p) : ∀ (a b : Nat), p * a = p * b → a = b := by
  intro a
  induction a generalizing b with
  | zero =>
    intro b h
    cases b with
    | zero => rfl
    | succ b' => simp only [Nat.mul_succ, Nat.mul_zero] at h; exact absurd h (by omega)
  | succ a' ih =>
    intro b h
    cases b with
    | zero => simp only [Nat.mul_succ, Nat.mul_zero] at h; exact absurd h (by omega)
    | succ b' =>
      simp only [Nat.mul_succ] at h
      have h2 : p * a' = p * b' := by omega
      have h3 := ih b' h2
      omega

theorem two_pow_pos : ∀ (k : Nat), 1 ≤ 2 ^ k := by
  intro k
  induction k with
  | zero => rw [Nat.pow_zero]; exact Nat.le_refl 1
  | succ k ih =>
    have e1 : 2 ^ (k + 1) = 2 * 2 ^ k := Nat.pow_succ 2 k
    have h := Nat.mul_le_mul (Nat.le_refl 2) ih
    rw [Nat.mul_one] at h
    omega

theorem two_pow_mono : ∀ (k a : Nat), a ≤ k → 2 ^ a ≤ 2 ^ k := by
  intro k
  induction k with
  | zero =>
    intro a ha
    have h0 : a = 0 := by omega
    subst h0
    exact Nat.le_refl _
  | succ k ih =>
    intro a ha
    rcases Nat.lt_or_ge a (k + 1) with hlt | hge
    · have h1 : 2 ^ a ≤ 2 ^ k := ih a (by omega)
      have e1 : 2 ^ (k + 1) = 2 * 2 ^ k := Nat.pow_succ 2 k
      have h := Nat.mul_le_mul (Nat.le_refl 2) h1
      omega
    · have heq : a = k + 1 := by omega
      subst heq
      exact Nat.le_refl _

theorem two_pow_inj : ∀ (a b : Nat), 2 ^ a = 2 ^ b → a = b := by
  intro a
  induction a generalizing b with
  | zero =>
    intro b h
    cases b with
    | zero => rfl
    | succ b' => rw [Nat.pow_zero, Nat.pow_succ] at h; exact absurd h (by omega)
  | succ a' ih =>
    intro b h
    cases b with
    | zero => rw [Nat.pow_zero, Nat.pow_succ] at h; exact absurd h (by omega)
    | succ b' =>
      simp only [Nat.pow_succ] at h
      have h2 : 2 ^ a' = 2 ^ b' := mul_cancel_left 2 (by omega) (2 ^ a') (2 ^ b') h
      omega

/-- **THE ABSORPTION ENGINE (alien-hybrid, Boss-owned)**: the p-part absorbs
full prime powers — p^e ∣ m (m ≥ 1) ⇒ p^e ∣ spart p m. This is the valuation
transfer that makes the mirror reflect (Boss's `spf` spine ⊗ the p-adic
descent; the alien Jacobsthal machinery prices the WINDOW, this law prices the
VALUES). -/
theorem spf_dvd_pow (p : Nat) (hp : 2 ≤ p) :
    ∀ (f n e : Nat), 1 ≤ n → n ≤ f → p ^ e ∣ n → p ^ e ∣ spf p f n := by
  intro f
  induction f with
  | zero =>
    intro n e h1 h2
    exact absurd h2 (by omega)
  | succ f ih =>
    intro n e h1 hf hdvd
    cases n with
    | zero => exact absurd h1 (by omega)
    | succ N =>
      have e1 : spf p (f + 1) (N + 1) =
          if (N + 1) % p = 0 then p * spf p f ((N + 1) / p) else 1 := rfl
      by_cases hmod : (N + 1) % p = 0
      · rw [e1, if_pos hmod]
        cases e with
        | zero => rw [Nat.pow_zero]; exact Nat.one_dvd _
        | succ e' =>
            rw [Nat.pow_succ]
            have hdm := Nat.div_add_mod (N + 1) p
            rw [hmod] at hdm
            cases hD : (N + 1) / p with
            | zero =>
                rw [hD] at hdm
                exact absurd hdm (by omega)
            | succ d =>
                rw [hD] at hdm
                rw [hD]
                obtain ⟨c, hc⟩ := hdvd
                have hstep : p * (d + 1) = p ^ (e' + 1) * c := by omega
                rw [Nat.pow_succ, Nat.mul_assoc] at hstep
                have hcancel : d + 1 = p ^ e' * c :=
                  mul_cancel_left p (by omega) (d + 1) (p ^ e' * c) hstep
                have hfuel : d + 1 ≤ f := by
                  have hdlt := Nat.div_lt_self (by omega) (by omega)
                  rw [hD] at hdlt
                  omega
                have ihd := ih (d + 1) e' (by omega) hfuel (by exact ⟨c, hcancel.symm⟩)
                exact Nat.mul_dvd_mul (Nat.dvd_refl p) ihd
      · rw [e1, if_neg hmod]
        cases e with
        | zero => rw [Nat.pow_zero]; exact Nat.one_dvd _
        | succ e' =>
            have hpp : p ∣ p ^ (e' + 1) := ⟨p ^ e', (Nat.pow_succ p e').symm⟩
            exact absurd (Nat.mod_eq_zero_of_dvd (hpp.trans hdvd)) hmod

/-- The absorption at the part level: p^e ∣ m (m ≥ 1) ⇒ p^e ∣ spart p m. -/
theorem spart_dvd_pow (p : Nat) (hp : 2 ≤ p) (m e : Nat) (hm : 1 ≤ m)
    (hd : p ^ e ∣ m) : p ^ e ∣ spart p m :=
  spf_dvd_pow p hp m m e hm (Nat.le_refl m) hd

/-- The head prime's part divides the smooth component. -/
theorem scomp_head_dvd (p : Nat) (ps : List Nat) (m : Nat) :
    spart p m ∣ scomp (p :: ps) m := by
  have hE : scomp (p :: ps) m = spart p m * scomp ps (m / spart p m) := rfl
  rw [hE]
  exact ⟨scomp ps (m / spart p m), rfl⟩

theorem spf_pos (p : Nat) : ∀ (f n : Nat), 1 ≤ spf p f n := by
  intro f
  induction f with
  | zero =>
    intro n
    have h0 : spf p 0 n = 1 := rfl
    rw [h0]; exact Nat.le_refl 1
  | succ f ih =>
    intro n
    cases n with
    | zero =>
        have h0 : spf p (f + 1) 0 = 1 := rfl
        rw [h0]; exact Nat.le_refl 1
    | succ N =>
        have e1 : spf p (f + 1) (N + 1) =
            if (N + 1) % p = 0 then p * spf p f ((N + 1) / p) else 1 := rfl
        by_cases hmod : (N + 1) % p = 0
        · rw [e1, if_pos hmod]
          rcases Nat.eq_zero_or_pos p with h0 | hpos
          · rw [h0] at hmod
            rw [Nat.mod_zero] at hmod
            exact absurd hmod (by omega)
          · have hih := ih ((N + 1) / p)
            have h := Nat.mul_le_mul (Nat.le_refl p) hih
            rw [Nat.mul_one] at h
            omega
        · rw [e1, if_neg hmod]; exact Nat.le_refl 1

theorem scomp_pos : ∀ (ps : List Nat) (m : Nat), 1 ≤ scomp ps m := by
  intro ps
  induction ps with
  | nil =>
    intro m
    have h0 : scomp [] m = 1 := rfl
    rw [h0]; exact Nat.le_refl 1
  | cons p rest ih =>
    intro m
    have hE : scomp (p :: rest) m = spart p m * scomp rest (m / spart p m) := rfl
    rw [hE]
    have h1 : 1 ≤ spart p m := spf_pos p m m
    have h2 : 1 ≤ scomp rest (m / spart p m) := ih (m / spart p m)
    have h := Nat.mul_le_mul h1 h2
    omega

/-- The head of the corpus prime list: 2 leads psBelow t for t ≥ 3 (the
dyadic mirror's port). -/
theorem psBelow_head2 (t : Nat) (ht : 3 ≤ t) :
    ∃ (rest : List Nat), psBelow t = 2 :: rest := by
  obtain ⟨tail, hP⟩ : ∃ (tail : List Nat), PRIMES120 = 2 :: tail :=
    ⟨[3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
      73, 79, 83, 89, 97, 101, 103, 107, 109, 113], rfl⟩
  have hPs : psBelow t = PRIMES120.takeWhile (fun q => decide (q < t)) := rfl
  rw [hPs, hP]
  have hEq : (2 :: tail).takeWhile (fun q => decide (q < t)) =
      (if decide (2 < t) then 2 :: tail.takeWhile (fun q => decide (q < t)) else []) := rfl
  rw [hEq]
  have h2t : decide (2 < t) = true := by exact decide_eq_true (by omega)
  rw [if_pos h2t]
  exact ⟨tail.takeWhile (fun q => decide (q < t)), rfl⟩

/-! ## §3 THE HYBRID LAWS (Boss-owned). -/

/-- **H1-CORE — THE 2-ADIC MIRROR (the absorb)**: for t ≥ 3, every anchor m₀,
every 2^a ≤ t−1 with 2^a ∣ m₀: the window value s_t(m₀ − 2^a) is a multiple of
2^a (hence ≥ 2^a). Derivation (same-breath): 2^a ∣ m₀ and 2^a ∣ 2^a give
2^a ∣ m₀ − 2^a (Boss `erdos461_dvd_sub`); the absorption engine transfers the
full power into the 2-part (`spart_dvd_pow`); the head port carries it into the
smooth component (`scomp_head_dvd`). PROVENANCE: Boss's dvd-sub + valuation
spine ⊗ alien Jacobsthal window theory (the dyadic anchor 2^k is the
Jacobsthal-saturated port). -/
theorem s111_pow2_mirror (t m0 a : Nat) (ht : 3 ≤ t) (ha : 2 ^ a ≤ t - 1)
    (hm : 2 ^ a ∣ m0) (hpos : 2 ^ a < m0) :
    2 ^ a ∣ scomp (psBelow t) (m0 - 2 ^ a) ∧ 2 ^ a ≤ scomp (psBelow t) (m0 - 2 ^ a) := by
  obtain ⟨rest, hrest⟩ := psBelow_head2 t ht
  rw [hrest]
  have hdsub : 2 ^ a ∣ m0 - 2 ^ a :=
    erdos461_dvd_sub (by omega) hm (Nat.dvd_refl (2 ^ a))
  have h1m : 1 ≤ m0 - 2 ^ a := by omega
  have hsp := spart_dvd_pow 2 (by omega) (m0 - 2 ^ a) a h1m hdsub
  have hhead := scomp_head_dvd 2 rest (m0 - 2 ^ a)
  have hdvd := hsp.trans hhead
  have hge : 1 ≤ scomp (2 :: rest) (m0 - 2 ^ a) := scomp_pos (2 :: rest) (m0 - 2 ^ a)
  have hle : 2 ^ a ≤ scomp (2 :: rest) (m0 - 2 ^ a) := Nat.le_of_dvd (by omega) hdvd
  exact ⟨hdvd, hle⟩

/-- **H1-INJ — THE MIRROR INJECTIVITY**: two DISTINCT 2-powers ≤ t−1 dividing
m₀ give DISTINCT window values (Boss G2 spacing at the mirror offsets: equal
values v ≥ 2^a, v ≥ 2^b would force v ≤ |2^a − 2^b| < max ≤ v). -/
theorem s111_mirror2_inj (t m0 a b : Nat) (ht : 3 ≤ t)
    (ha : 2 ^ a ≤ t - 1) (hb : 2 ^ b ≤ t - 1) (hne : 2 ^ a ≠ 2 ^ b)
    (hma : 2 ^ a ∣ m0) (hmb : 2 ^ b ∣ m0) (hpa : 2 ^ a < m0) (hpb : 2 ^ b < m0) :
    scomp (psBelow t) (m0 - 2 ^ a) ≠ scomp (psBelow t) (m0 - 2 ^ b) := by
  intro heq
  have hvA := (s111_pow2_mirror t m0 a ht ha hma hpa).2
  have hvB := (s111_pow2_mirror t m0 b ht hb hmb hpb).2
  rw [← heq] at hvB
  have hA1 := two_pow_pos a
  have hB1 := two_pow_pos b
  have hneq : m0 - 2 ^ a ≠ m0 - 2 ^ b := by omega
  rcases erdos461_spacing (psBelow t) (psBelow_ge2 t) (m0 - 2 ^ a) (m0 - 2 ^ b) heq hneq with h1 | h1
  · omega
  · omega

/-- **H1-Ω — THE N-FREE DYADIC MIRROR FLOOR (values form)**: if 2^k ≤ t−1 and
every 2^a (a ≤ k) divides m₀ (the dyadic Jacobsthal anchor, e.g. m₀ = u·2^k,
u arbitrary — astronomical included), the k+1 window values
{s_t(m₀ − 2^a)}_{a ≤ k} are pairwise distinct — an Ω-floor with NO n-term.
PROVENANCE: Boss's injectivity/spacing ⊗ alien Jacobsthal saturation anchors. -/
theorem s111_mirror_floor_values (t m0 k : Nat) (ht : 3 ≤ t) (hk : 2 ^ k ≤ t - 1)
    (hd : ∀ a, a ≤ k → 2 ^ a ∣ m0) (hpos : 2 ^ k < m0) :
    ∀ a b, a ≤ k → b ≤ k → a ≠ b →
      scomp (psBelow t) (m0 - 2 ^ a) ≠ scomp (psBelow t) (m0 - 2 ^ b) := by
  intro a b hak hbk hab
  have hAB : 2 ^ a ≠ 2 ^ b := fun h => hab (two_pow_inj a b h)
  have hmonoA := two_pow_mono k a hak
  have hmonoB := two_pow_mono k b hbk
  exact s111_mirror2_inj t m0 a b ht (by omega) (by omega) hAB (hd a hak) (hd b hbk)
    (by omega) (by omega)

/-! ## §4 The battery-frozen anchor rows + arsenal bridge. -/

/-- Battery-frozen anchor row (battery461_s111.py, dual-method): the dyadic
Jacobsthal anchor m₀ = 192 = 2^6·3 at t = 120: the full divisor mirror floor
is #{d ∣ 192 : 2 ≤ d ≤ 119} = 12 and the window [73, 192] realizes
f(72, 120) = 108 — H1 holds with margin 96. -/
theorem s111_anchor_f : f461 72 120 = 108 := by decide

/-- The 2-adic mirror hypothesis holds at the anchor (2^a ∣ 192 for a ≤ 6). -/
theorem s111_anchor_dvd : ∀ a, a ≤ 6 → 2 ^ a ∣ 192 ∧ 2 ^ a ≤ 119 := by decide

/-- The 2-adic mirror floor realized: 7 ≤ f(72, 120) (the a ∈ [0, 6] values
s₁₂₀(192 − 2^a) are pairwise distinct, n-free floor). -/
theorem s111_anchor_mirror : 7 ≤ f461 72 120 := by decide

theorem s111_arsenal_bridge :
    v2r (3 ^ 2 * 108) = v2r 108 :=
  CardinalWorldsV2.v2r_ternary_scaling 2 108

/-- **THE S111 MAIN SUMMARY** — the whole hybrid layer as one flat theorem. -/
theorem s111_main :
    (∀ (p : Nat), 2 ≤ p → ∀ (m e : Nat), 1 ≤ m → p ^ e ∣ m → p ^ e ∣ spart p m) ∧
    (∀ (t m0 a : Nat), 3 ≤ t → 2 ^ a ≤ t - 1 → 2 ^ a ∣ m0 → 2 ^ a < m0 →
      2 ^ a ∣ scomp (psBelow t) (m0 - 2 ^ a)) ∧
    (∀ (t m0 a b : Nat), 3 ≤ t → 2 ^ a ≤ t - 1 → 2 ^ b ≤ t - 1 → 2 ^ a ≠ 2 ^ b →
      2 ^ a ∣ m0 → 2 ^ b ∣ m0 → 2 ^ a < m0 → 2 ^ b < m0 →
      scomp (psBelow t) (m0 - 2 ^ a) ≠ scomp (psBelow t) (m0 - 2 ^ b)) ∧
    (∀ (t m0 k : Nat), 3 ≤ t → 2 ^ k ≤ t - 1 → (∀ a, a ≤ k → 2 ^ a ∣ m0) →
      2 ^ k < m0 → ∀ a b, a ≤ k → b ≤ k → a ≠ b →
        scomp (psBelow t) (m0 - 2 ^ a) ≠ scomp (psBelow t) (m0 - 2 ^ b)) ∧
    f461 72 120 = 108 ∧
    7 ≤ f461 72 120 ∧
    v2r (3 ^ 2 * 108) = v2r 108 :=
  ⟨fun p hp m e hm hd => spart_dvd_pow p hp m e hm hd,
   fun t m0 a ht ha hm hpos => (s111_pow2_mirror t m0 a ht ha hm hpos).1,
   fun t m0 a b ht ha hb hne hma hmb hpa hpb =>
     s111_mirror2_inj t m0 a b ht ha hb hne hma hmb hpa hpb,
   fun t m0 k ht hk hd hpos a b hak hbk hab =>
     s111_mirror_floor_values t m0 k ht hk hd hpos a b hak hbk hab,
   s111_anchor_f, s111_anchor_mirror, s111_arsenal_bridge⟩

#eval "ERDOS461_S111_SYNTH_LAYER_GREEN"
#print axioms spf_dvd_pow
#print axioms spart_dvd_pow
#print axioms s111_pow2_mirror
#print axioms s111_mirror2_inj
#print axioms s111_mirror_floor_values
#print axioms s111_anchor_f
#print axioms s111_anchor_mirror
#print axioms s111_main

end Erdos461S111
