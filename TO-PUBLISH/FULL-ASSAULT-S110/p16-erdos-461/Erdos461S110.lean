import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

-- Family pattern (green kernels K21/K26/K30/K35): explicit depth headroom.
set_option maxRecDepth 262144
set_option maxHeartbeats 16000000

/-! # Erdős–Graham #461 — S110 THE COUNTING LAYER (f ≥ A, the G3 reduction, Lean'd)

## THE PROBLEM (verbatim, erdosproblems.com/461, ErGr80)

> Let $s_t(n)$ be the $t$-smooth component of $n$ - that is, the product of
> all primes $p$ (with multiplicity) dividing $n$ such that $p<t$. Let
> $f(n,t)$ count the number of distinct possible values for $s_t(m)$ for
> $m\in[n+1,n+t]$. Is it true that $f(n,t)\gg t$ (uniformly, for all $t$
> and $n$)?

## WHAT THIS LAYER PROVES (all NEW unconditional theorems, all n and all t ≥ 1)

This file formalizes the prose layer G3 of `COMPLETE_PROOF.md` §3.2 (previously
math-only, never Lean'd) as the next unconditional theorem layer toward the
parent resolution Ω:

1. **THE BIG-VALUE INJECTIVITY LAW** (`s110_big_inj`): two positions in ANY
   window $[n+1,n+t]$ whose smooth components are both $\ge t$ CANNOT share a
   value — for every prime list, every $n$, every $t \ge 1$. (G3, clause 1:
   "values $\ge t$ occur exactly once".)
2. **THE COUNTING LAW / THE G3 REDUCTION** (`s110_f461_ge_A`): for EVERY $n$
   and EVERY $t\ge 1$,
   $$f(n,t)\ \ge\ A(n,t) := \#\{m\in[n+1,n+t]: s_t(m)\ge t\}.$$
   Proved by the freshness invariant induction (`dcnt_big_fresh`): the dcnt
   engine counts every big value as a fresh 1 (spacing + window bookkeeping —
   the same-breath composition over the kernel's green collapse law).
3. **THE Ω-REDUCTION LAW** (`s110_omega_reduction`): for every constant $c$:
   if the density component is uniform ($A(n,t)\ge c\,t$ for all $n$, $t\ge1$),
   then the corpus ask holds ($f(n,t)\ge c\,t$ for all $n$, $t\ge1$) — the
   parent front reduced to its single remaining density component.
4. **THE ANCHOR DENSITY ROW** (`s110_anchor_A`, battery-frozen):
   $A(1892,120) = 54$ at the kernel's certified anchor $f(1892,120)=69$
   (dual-method receipt, `battery461_s110.py`).

Honest scope: Ω — the uniform $f\gg t$ over all $n,t$ — remains OPEN and is
NOT asserted here; the battery shows $\min_n A(n,t)/t$ is small on the scanned
box, so the density route is a genuine reduction, not a finished proof. The
kernel spine K1–K6 and the G-laws G4–G8 live in `Erdos461.lean` /
`COMPLETE_PROOF.md`. -/

namespace Erdos461S110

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

/-! ## §2 The S110 window infrastructure. -/

theorem mem_cons_inv {x y : Nat} {ys : List Nat} (h : x ∈ y :: ys) :
    x = y ∨ x ∈ ys := by
  cases h with
  | head => exact Or.inl rfl
  | tail h' => exact Or.inr h'

theorem inL_nil_false (y : Nat) : inL y [] = false := rfl

theorem inL_cons_inv (y v : Nat) (seen : List Nat) (h : inL y (v :: seen) = true) :
    y = v ∨ inL y seen = true := by
  have hc : inL y (v :: seen) = (decide (v = y) || inL y seen) := rfl
  rw [hc] at h
  cases hd : decide (v = y) with
  | true => exact Or.inl (of_decide_eq_true hd).symm
  | false =>
    rw [hd] at h
    cases hb : inL y seen with
    | true => exact Or.inr hb
    | false =>
      rw [hb] at h
      exact Bool.noConfusion h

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
      rcases mem_cons_inv h with hxr | hx
      · subst hxr; exact List.mem_cons_self
      · exact List.mem_cons_of_mem _ (ih x hx)
    · rw [if_neg hf] at h
      cases h

theorem primes120_all2 : PRIMES120.all (fun q => decide (2 ≤ q)) = true := by
  decide

theorem psBelow_ge2 (t : Nat) : ∀ p ∈ psBelow t, 2 ≤ p := by
  intro p hp
  have hmem : p ∈ PRIMES120 := takeWhile_mem (fun q => decide (q < t)) PRIMES120 p hp
  exact of_decide_eq_true ((List.all_eq_true.mp primes120_all2) p hmem)

theorem dcnt_cons (x : Nat) (rest seen : List Nat) :
    dcnt (x :: rest) seen = (if inL x seen then 0 else 1) + dcnt rest (x :: seen) :=
  rfl

/-- `List.range 0 = []` (self-contained: via `List.mem_range`, kernel-green). -/
theorem range_zero : List.range 0 = [] := by
  cases h : List.range 0 with
  | nil => rfl
  | cons x xs =>
    have hx : x ∈ List.range 0 := by rw [h]; exact List.mem_cons_self
    have := (List.mem_range.mp hx)
    omega

/-- The head-recursion of `List.range` mapped: the window grows at the FRONT. -/
theorem map_range_head (G : Nat → Nat) : ∀ (L : Nat),
    (List.range (L + 1)).map G = G 0 :: (List.range L).map (fun i => G (i + 1)) := by
  intro L
  induction L with
  | zero =>
    rw [List.range_succ, List.map_append, range_zero]
    rfl
  | succ L ih =>
    rw [List.range_succ, List.map_append, ih, List.cons_append,
        List.range_succ, List.map_append]
    rfl

/-- The explicit window list [s(a), s(a+1), ..., s(a+L-1)] (equals `wvals`). -/
def win (ps : List Nat) (a L : Nat) : List Nat :=
  (List.range L).map (fun i => scomp ps (a + i))

theorem win_succ (ps : List Nat) (a L : Nat) :
    win ps a (L + 1) = scomp ps a :: win ps (a + 1) L := by
  have h1 : win ps a (L + 1) = (List.range (L + 1)).map (fun i => scomp ps (a + i)) := rfl
  have h2 : win ps (a + 1) L = (List.range L).map (fun i => scomp ps (a + 1 + i)) := rfl
  rw [h1, map_range_head, h2]
  show scomp ps (a + 0) :: (List.range L).map (fun i => scomp ps (a + (i + 1)))
     = scomp ps a :: (List.range L).map (fun i => scomp ps (a + 1 + i))
  have hz : scomp ps (a + 0) = scomp ps a := by rw [Nat.add_zero]
  have hf : (fun i => scomp ps (a + (i + 1))) = (fun i => scomp ps (a + 1 + i)) := by
    funext i; rw [show a + (i + 1) = a + 1 + i from by omega]
  rw [hz, hf]

/-- The big-value collector: values of window [a, a+L) that are ≥ τ. -/
def bvals (ps : List Nat) (a L τ : Nat) : List Nat :=
  match L with
  | 0 => []
  | L' + 1 =>
      if τ ≤ scomp ps a then scomp ps a :: bvals ps (a + 1) L' τ else bvals ps (a + 1) L' τ

theorem bvals_zero (ps : List Nat) (a τ : Nat) : bvals ps a 0 τ = [] := rfl

theorem bvals_succ (ps : List Nat) (a L τ : Nat) :
    bvals ps a (L + 1) τ =
      if τ ≤ scomp ps a then scomp ps a :: bvals ps (a + 1) L τ
        else bvals ps (a + 1) L τ := rfl

/-! ## §3 THE S110 LAYER — the new unconditional theorems. -/

/-- **L1 — THE BIG-VALUE INJECTIVITY LAW** (G3 clause 1: values ≥ t occur at
most once in any window). Two positions $i, i' < t$ in the window
$[n+1,n+t]$ whose smooth components are both $\ge t$ cannot share a value. -/
theorem s110_big_inj (ps : List Nat) (hall : ∀ p ∈ ps, 2 ≤ p) (n t i i' : Nat)
    (hi : i < t) (hi' : i' < t)
    (hb : t ≤ scomp ps (n + 1 + i)) (hb' : t ≤ scomp ps (n + 1 + i'))
    (hv : scomp ps (n + 1 + i) = scomp ps (n + 1 + i')) : i = i' := by
  by_contra hne
  have hne' : (n + 1 + i) ≠ (n + 1 + i') := by omega
  rcases erdos461_spacing ps hall (n + 1 + i) (n + 1 + i') hv hne' with h1 | h1
  · omega
  · omega

/-- **THE FRESHNESS INVARIANT INDUCTION** (the same-breath derivation):
each big value is fresh when the dcnt engine meets it, so the engine counts
every big value as a fresh 1; hence the window's big-value list injects into
the distinct count. The seen-list invariant: every seen value is the smooth
component of an earlier window position. -/
theorem dcnt_big_fresh (ps : List Nat) (hall : ∀ p ∈ ps, 2 ≤ p) :
    ∀ (L a a₀ τ : Nat) (seen : List Nat),
    1 ≤ τ → a₀ ≤ a → a + L ≤ a₀ + τ →
    (∀ y, inL y seen = true → ∃ m, a₀ ≤ m ∧ m < a ∧ scomp ps m = y) →
    (bvals ps a L τ).length ≤ dcnt (win ps a L) seen := by
  intro L
  induction L with
  | zero =>
    intro a a₀ τ seen hτ hle hbound hseen
    have hb0 : bvals ps a 0 τ = [] := rfl
    have hw0 : win ps a 0 = [] := by
      rw [show win ps a 0 = (List.range 0).map (fun i => scomp ps (a + i)) from rfl,
          range_zero]
    have hdd : dcnt ([] : List Nat) seen = 0 := rfl
    rw [hb0, hw0, hdd]
    exact Nat.le_refl 0
  | succ L ih =>
    intro a a₀ τ seen hτ hle hbound hseen
    have hinv : ∀ y, inL y (scomp ps a :: seen) = true →
        ∃ m, a₀ ≤ m ∧ m < a + 1 ∧ scomp ps m = y := by
      intro y hTy
      rcases inL_cons_inv y (scomp ps a) seen hTy with hy | hs
      · exact ⟨a, hle, by omega, hy.symm⟩
      · obtain ⟨m, hm0, hma, hmeq⟩ := hseen y hs
        exact ⟨m, hm0, by omega, hmeq⟩
    have hih := ih (a + 1) a₀ τ (scomp ps a :: seen) hτ (by omega) (by omega) hinv
    by_cases hbig : τ ≤ scomp ps a
    · rw [bvals_succ, if_pos hbig, win_succ, dcnt_cons]
      have hN : ¬ (inL (scomp ps a) seen = true) := by
        intro hT
        obtain ⟨m, hm0, hma, hmeq⟩ := hseen (scomp ps a) hT
        have hne : m ≠ a := by omega
        rcases erdos461_spacing ps hall m a hmeq hne with h1 | h1
        · omega
        · omega
      rw [if_neg hN]
      have hLc : (scomp ps a :: bvals ps (a + 1) L τ).length
          = 1 + (bvals ps (a + 1) L τ).length := rfl
      rw [hLc]
      omega
    · rw [bvals_succ, if_neg hbig, win_succ, dcnt_cons]
      have hI : 0 ≤ (if inL (scomp ps a) seen then 0 else 1) := Nat.zero_le _
      omega

/-- **THE DENSITY COMPONENT**: $A(n,t) := \#\{m\in[n+1,n+t]: s_t(m)\ge t\}$. -/
def bigCount (ps : List Nat) (n t : Nat) : Nat := (bvals ps (n + 1) t t).length

/-- **L2 — THE COUNTING LAW (general prime list)**: for every prime list, every
window: $\#\{\text{big }m\} \le$ the distinct-value count of the window list. -/
theorem s110_f_ge_A (ps : List Nat) (hall : ∀ p ∈ ps, 2 ≤ p) (n t : Nat)
    (ht : 1 ≤ t) :
    bigCount ps n t ≤ dcnt (wvals ps n t) [] := by
  have hw : win ps (n + 1) t = wvals ps n t := rfl
  have hvac : ∀ y, inL y [] = true →
      ∃ m, (n + 1) ≤ m ∧ m < (n + 1) ∧ scomp ps m = y := by
    intro y hT
    rw [inL_nil_false] at hT
    exact Bool.noConfusion hT
  have h1 := dcnt_big_fresh ps hall t (n + 1) (n + 1) t [] ht (Nat.le_refl _)
    (by omega) hvac
  rw [hw] at h1
  exact h1

/-- **L2' — THE G3 REDUCTION (THE COUNTING LAW, frozen to the corpus ask)**:
for EVERY $n \ge 0$ and EVERY $t \ge 1$:
$$f(n,t) \ \ge\ A(n,t) = \#\{m \in [n+1,n+t] : s_t(m) \ge t\}.$$
Unconditional, uniform in $(n,t)$ — the corpus ask reduced to its density
component. -/
theorem s110_f461_ge_A (n t : Nat) (ht : 1 ≤ t) :
    bigCount (psBelow t) n t ≤ f461 n t := by
  exact s110_f_ge_A (psBelow t) (psBelow_ge2 t) n t ht

/-- **L3 — THE Ω-REDUCTION LAW (the parent front)**: if the density component
is uniformly $\ge c\,t$, then the corpus ask $\Omega$ holds with the same $c$:
for all $n$, all $t\ge1$, $f(n,t) \ge c\,t$. (The density component is the
single remaining open component; this law is the certified bridge.) -/
theorem s110_omega_reduction (c : Nat)
    (hred : ∀ (n t : Nat), 1 ≤ t → c * t ≤ bigCount (psBelow t) n t) :
    ∀ (n t : Nat), 1 ≤ t → c * t ≤ f461 n t := by
  intro n t ht
  have hA := s110_f461_ge_A n t ht
  have hd := hred n t ht
  omega

/-- **THE ANCHOR ROWS** (battery-frozen, dual-method receipt `battery461_s110.py`):
the kernel's certified anchor $f(1892,120)=69$ and the S110 density anchor
$A(1892,120)=54$. -/
theorem s110_anchor_f : f461 1892 120 = 69 := by decide
theorem s110_anchor_A : bigCount (psBelow 120) 1892 120 = 54 := by decide

theorem s110_anchor_count : bigCount (psBelow 120) 1892 120 ≤ f461 1892 120 :=
  s110_f461_ge_A 1892 120 (by omega)

/-! ## §4 The arsenal bridge (ErdosTernary2 + CardinalWorlds on the anchors). -/

theorem s110_arsenal_bridge :
    [1892 % 3, (1892 / 3) % 3, (1892 / 9) % 3].all (fun d => ErdosTernary2.isTernaryDigit d) ∧
    [2930 % 3, (2930 / 3) % 3, (2930 / 9) % 3].all (fun d => ErdosTernary2.isTernaryDigit d) ∧
    carryAtPos 1892 1 < 4 ∧
    v2r (3 ^ 2 * 54) = v2r 54 :=
  ⟨by decide, by decide, carryAtPos_bound 1892 1,
    CardinalWorldsV2.v2r_ternary_scaling 2 54⟩

/-- **THE S110 MAIN SUMMARY** — the whole new unconditional layer as one flat
theorem: the collapse law, the big-value injectivity law, the counting law
(general and corpus-frozen), the Ω-reduction, the anchor rows, and the arsenal
bridge. -/
theorem s110_main :
    (∀ (ps : List Nat), (∀ p ∈ ps, 2 ≤ p) → ∀ (m m' : Nat),
      scomp ps m = scomp ps m' → m ≠ m' →
      scomp ps m ≤ m - m' ∨ scomp ps m ≤ m' - m) ∧
    (∀ (ps : List Nat), (∀ p ∈ ps, 2 ≤ p) → ∀ (n t i i' : Nat), i < t → i' < t →
      t ≤ scomp ps (n + 1 + i) → t ≤ scomp ps (n + 1 + i') →
      scomp ps (n + 1 + i) = scomp ps (n + 1 + i') → i = i') ∧
    (∀ (ps : List Nat), (∀ p ∈ ps, 2 ≤ p) → ∀ (n t : Nat), 1 ≤ t →
      bigCount ps n t ≤ dcnt (wvals ps n t) []) ∧
    (∀ (n t : Nat), 1 ≤ t → bigCount (psBelow t) n t ≤ f461 n t) ∧
    (∀ (c : Nat), (∀ (n t : Nat), 1 ≤ t → c * t ≤ bigCount (psBelow t) n t) →
      (∀ (n t : Nat), 1 ≤ t → c * t ≤ f461 n t)) ∧
    f461 1892 120 = 69 ∧
    bigCount (psBelow 120) 1892 120 = 54 ∧
    bigCount (psBelow 120) 1892 120 ≤ f461 1892 120 ∧
    carryAtPos 1892 1 < 4 ∧
    v2r (3 ^ 2 * 54) = v2r 54 :=
  ⟨fun ps hall m m' he hne => erdos461_spacing ps hall m m' he hne,
   fun ps hall n t i i' hi hi' hb hb' hv =>
     s110_big_inj ps hall n t i i' hi hi' hb hb' hv,
   fun ps hall n t ht => s110_f_ge_A ps hall n t ht,
   fun n t ht => s110_f461_ge_A n t ht,
   fun c hred => s110_omega_reduction c hred,
   s110_anchor_f, s110_anchor_A, s110_anchor_count,
   carryAtPos_bound 1892 1, CardinalWorldsV2.v2r_ternary_scaling 2 54⟩

#eval "ERDOS461_S110_LAYER_GREEN"
#print axioms erdos461_spacing
#print axioms s110_big_inj
#print axioms dcnt_big_fresh
#print axioms s110_f_ge_A
#print axioms s110_f461_ge_A
#print axioms s110_omega_reduction
#print axioms s110_anchor_f
#print axioms s110_anchor_A
#print axioms s110_anchor_count
#print axioms s110_arsenal_bridge
#print axioms s110_main

end Erdos461S110
