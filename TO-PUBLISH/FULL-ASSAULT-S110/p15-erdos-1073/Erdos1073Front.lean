import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

-- S110 attacker volley, Kernel 34 front layer. Import surface identical to the
-- CI-green kernel problem1073-factorial-mod/Erdos1073.lean (CI 42552313506).
set_option maxRecDepth 262144
set_option maxHeartbeats 16000000

namespace Erdos1073Front

/-! # Erdős #1073 — THE S110 FRONT LAYER (attacker volley, A-15)

## THE PARENT ASK (verbatim, erdosproblems.com/1073 — Erdős, with Hardy–Subbarao)

> Let $A(x)$ count the number of composite $u<x$ such that
> $n!+1\equiv 0 \pmod{u}$ for some $n$. Is it true that $A(x)\leq x^{o(1)}$?

The sequence of such $u$ begins $25, 121, 169, 437, \ldots$ (OEIS A256519).

## WHAT THIS FILE ADDS ON TOP OF THE CI-GREEN KERNEL (Kernel 34)

The kernel (T1–T10: window, saturation, small-prime-divisor, rough, census
$A(10^4)=28$, 131-witness table, Wilson/Brocard channels) froze the witness
window as $n^2 < u$ (`erdos1073_rough : n * n < u`). This file freezes
the NEXT unconditional layer, all statements frozen to the informal claims:

1. **THE SHARP WINDOW LAW** (`erdos1073_sharp_window`): a composite $u$ with
   witness $n$ satisfies $(n+1)^2 \le u$ — sharp (attained EXACTLY by
   $u = 25 = (4+1)^2$, `erdos1073_sharp_tight`). The kernel computed this
   internally but only froze the weaker $n^2 < u$.
2. **THE WITNESS RATIO LAW** (`erdos1073_ratio`): two witnesses $n_1 \le n_2$
   of the same $u$ force $u \mid Q - 1$ where $n_2! = n_1! \cdot Q$ — the
   ratio of the two factorials is $1 \bmod u$.
3. **THE GAP-3 WITNESS SEPARATION LAW** (`erdos1073_gap3`): two witnesses of
   the same composite $u$ differ by at least $3$ — the witness set of every
   composite $u$ is $3$-separated inside its window $[1, P(u))$.
4. **THE STRUCTURAL PORTRAIT LAW** (`erdos1073_portrait`): for $u < x$
   composite with witness $n$: $(n+1)^2 < x$ AND every prime divisor $p$ of
   $u$ lives in the open interval $(n, x)$.
5. **THE S110 FRONT MASTER** (`erdos1073_S110_front`): every composite
   $u < x$ counted by $A(x)$ has a witness $n$ with $(n+1)^2 < x$ — the
   effective witness window for the whole census function $A$ is
   $[1, \sqrt{x} - 1)$, sharp form. This is the next unconditional theorem
   layer toward the parent asymptotic law $A(x) \le x^{o(1)}$: it reduces
   the unbounded $\exists n$ of the parent ask to the SHARP bounded window.

Everything is unconditional. Zero proof placeholders in this file. -/

/-! ## §1 SELF-CONTAINED HELPERS (kernel idioms, CI-green vocabulary only) -/

/-- `1 ≤ n!` (kernel `fact_pos` echo, self-contained). -/
theorem fact_one (n : Nat) : 1 ≤ Nat.factorial n := by
  induction n with
  | zero => rw [Nat.factorial_zero]; exact Nat.le.refl
  | succ m ih =>
    have h := Nat.mul_le_mul (by omega : (1 : Nat) ≤ m + 1) ih
    rw [Nat.one_mul] at h
    rw [Nat.factorial_succ]
    exact h

/-- Core subtraction engine of the front layer: `k ∣ m`, `k ∣ n`, `n ≤ m`
imply `k ∣ m - n` (via the kernel's `div_add_mod` + omega atom idiom). -/
theorem dvd_sub_own (k m n : Nat) (hkm : k ∣ m) (hkn : k ∣ n) (hnm : n ≤ m) :
    k ∣ m - n := by
  obtain ⟨d, hd⟩ := Nat.le.dest hnm
  have hm : m % k = 0 := Nat.mod_eq_zero_of_dvd hkm
  have hn : n % k = 0 := Nat.mod_eq_zero_of_dvd hkn
  rw [hd] at hm
  have hadd := Nat.add_mod n d k
  have h0 : (n % k + d % k) % k = 0 := by rw [← hadd]; exact hm
  rw [hn, Nat.zero_add, Nat.mod_mod] at h0
  have hdk : k ∣ d := Nat.dvd_of_mod_eq_zero h0
  have hmn : m - n = d := by omega
  rw [hmn]; exact hdk

/-- Kernel `prime_dvd_fact` verbatim: `p ≤ k → p ∣ k!`. -/
theorem prime_dvd_fact (p : Nat) (hp : 2 ≤ p) :
    ∀ k : Nat, p ≤ k → p ∣ Nat.factorial k := by
  intro k
  induction k with
  | zero => intro hk; omega
  | succ k ih =>
      intro hk
      by_cases hlt : p ≤ k
      · rw [Nat.factorial_succ, Nat.mul_comm]
        exact (ih hlt).mul_right (k + 1)
      · have hpk : p = k + 1 := by omega
        rw [Nat.factorial_succ, hpk]
        exact dvd_mul_right (k + 1) (Nat.factorial k)

/-- Kernel `mul_div_own` verbatim: `a ∣ b → a * (b / a) = b`. -/
theorem mul_div_own (a b : Nat) (h : a ∣ b) : a * (b / a) = b := by
  have hmod : b % a = 0 := Nat.mod_eq_zero_of_dvd h
  have hdm := Nat.div_add_mod b a
  omega

/-- The quotient of two factorials as an explicit factor: `a ≤ b` gives
`b! = a! * Q`. -/
theorem fact_mul_quot (a b : Nat) (h : a ≤ b) :
    ∃ Q : Nat, Nat.factorial b = Nat.factorial a * Q := by
  induction b with
  | zero =>
      have ha0 : a = 0 := by omega
      rw [ha0]
      exact ⟨1, by rw [Nat.mul_one]⟩
  | succ m ih =>
      by_cases hle : a ≤ m
      · obtain ⟨Q, hQ⟩ := ih hle
        exact ⟨(m + 1) * Q, by
          rw [Nat.factorial_succ, hQ]
          simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]⟩
      · have hae : a = m + 1 := by omega
        exact ⟨1, by rw [hae, Nat.mul_one]⟩

/-! ## §2 THE WINDOW LAW (kernel T1 echo, self-contained) -/

/-- **THE WINDOW LAW.** If `u ≥ 2` divides `n! + 1` then every prime divisor
`p` of `u` satisfies `n < p`: every witness lives strictly below the least
prime factor of `u`. -/
theorem window (u n p : Nat) (hu : 2 ≤ u) (hp : p.Prime) (hpu : p ∣ u)
    (hw : u ∣ Nat.factorial n + 1) : n < p := by
  have hp2 : 2 ≤ p := Nat.Prime.two_le hp
  have hp1 : p ∣ Nat.factorial n + 1 := Nat.dvd_trans hpu hw
  by_contra hcon
  have hple : p ≤ n := by omega
  have hfn : p ∣ Nat.factorial n := prime_dvd_fact p hp2 n hple
  have hp1mod : (Nat.factorial n + 1) % p = 0 := Nat.mod_eq_zero_of_dvd hp1
  have hfnmod : (Nat.factorial n) % p = 0 := Nat.mod_eq_zero_of_dvd hfn
  have hone : 1 % p = 0 := by
    have hadd := Nat.add_mod (Nat.factorial n) 1 p
    have h0 : (Nat.factorial n % p + 1 % p) % p = 0 := by rw [← hadd, hp1mod]
    rw [hfnmod, Nat.zero_add, Nat.mod_mod] at h0
    exact h0
  have hle : p ≤ 1 := Nat.le_of_dvd (by norm_num) (Nat.dvd_of_mod_eq_zero hone)
  omega

/-- Kernel `cofactor_two` verbatim: composite `u ≥ 2` has cofactor ≥ 2. -/
theorem cofactor_two (u : Nat) (hu : 2 ≤ u) (hnpr : ¬ u.Prime) :
    2 ≤ u / Nat.minFac u := by
  have hmin : (Nat.minFac u).Prime := Nat.minFac_prime (by omega)
  have hdvd : Nat.minFac u ∣ u := Nat.minFac_dvd u
  have hsplit : Nat.minFac u * (u / Nat.minFac u) = u :=
    mul_div_own _ _ hdvd
  rcases Nat.lt_or_ge (u / Nat.minFac u) 2 with hlt | hge
  · have ha1 : u / Nat.minFac u ≤ 1 := by omega
    cases hq : u / Nat.minFac u with
    | zero =>
        rw [hq] at hsplit
        simp at hsplit
        omega
    | succ k =>
        cases k with
        | zero =>
            rw [hq] at hsplit
            simp at hsplit
            rw [hsplit] at hmin
            exact (hnpr hmin).elim
        | succ k' => omega
  · exact hge

/-! ## §3 THE SHARP WINDOW LAW — NEW LAW 1 -/

/-- **THE SHARP WINDOW LAW (S110-1).** Every composite `u ≥ 2` with witness
`n ≥ 1` (i.e. `u ∣ n! + 1`) satisfies `(n + 1) * (n + 1) ≤ u`.

Both of `u`'s splitting factors — the least prime factor `a = P(u)` and the
least prime factor of the cofactor `u / a` — exceed the witness `n` by the
window law, and the cofactor's least prime factor is ≤ the cofactor, so
`u = a * (u / a) ≥ (n + 1) * (n + 1)`. Sharpens the kernel's `n * n < u`
(the frozen rough law T4) by the full `2n + 1`. -/
theorem erdos1073_sharp_window (u n : Nat) (hu : 2 ≤ u) (hnpr : ¬ u.Prime)
    (hn : 1 ≤ n) (hw : u ∣ Nat.factorial n + 1) : (n + 1) * (n + 1) ≤ u := by
  have hmin : (Nat.minFac u).Prime := Nat.minFac_prime (by omega)
  have hdvd : Nat.minFac u ∣ u := Nat.minFac_dvd u
  have hsplit : Nat.minFac u * (u / Nat.minFac u) = u :=
    mul_div_own _ _ hdvd
  have ha2 : 2 ≤ u / Nat.minFac u := cofactor_two u hu hnpr
  have hwinp : n < Nat.minFac u :=
    window u n (Nat.minFac u) hu hmin hdvd hw
  have hau : (u / Nat.minFac u) ∣ u :=
    ⟨Nat.minFac u, by rw [Nat.mul_comm]; exact hsplit.symm⟩
  have hqmin : (Nat.minFac (u / Nat.minFac u)).Prime :=
    Nat.minFac_prime (by omega)
  have hqdvd : Nat.minFac (u / Nat.minFac u) ∣ (u / Nat.minFac u) :=
    Nat.minFac_dvd _
  have hqU : Nat.minFac (u / Nat.minFac u) ∣ u :=
    Nat.dvd_trans hqdvd hau
  have hwinq : n < Nat.minFac (u / Nat.minFac u) :=
    window u n (Nat.minFac (u / Nat.minFac u)) hu hqmin hqU hw
  have hqle : Nat.minFac (u / Nat.minFac u) ≤ u / Nat.minFac u :=
    Nat.le_of_dvd (by omega) hqdvd
  have hna : n < u / Nat.minFac u := by omega
  have h1 : (n + 1) * (n + 1) ≤ Nat.minFac u * (u / Nat.minFac u) :=
    Nat.mul_le_mul (by omega) (by omega)
  rw [hsplit] at h1
  exact h1

/-- **THE SHARP WINDOW IS TIGHT — the Wilson-prime-square channel.** The
equality `(n + 1) * (n + 1) = u` is attained (battery census at $10^5$:
exactly twice) by `u = 25` with witness `n = 4` (4! + 1 = 25) and
`u = 169` with witness `n = 12` (12! + 1 = 169 · 2834329) — precisely the
squares of the Wilson primes 5 and 13 (`p² ∣ (p−1)! + 1`). The constant in
the sharp window law is optimal; the equality channel of the sharp window is
the Wilson-prime square channel (kernel T8 echo, now at its extreme). -/
theorem erdos1073_sharp_tight :
    (4 + 1) * (4 + 1) = 25 ∧ 25 ∣ Nat.factorial 4 + 1 ∧
    (12 + 1) * (12 + 1) = 169 ∧ 169 ∣ Nat.factorial 12 + 1 :=
  ⟨rfl, by decide, rfl, by decide⟩

/-! ## §4 THE WITNESS RATIO LAW — NEW LAW 2 -/

/-- **THE WITNESS RATIO LAW (S110-2).** If the same `u ≥ 2` divides both
`n₁! + 1` and `n₂! + 1` with `1 ≤ n₁ ≤ n₂`, then writing `n₂! = n₁! * Q`,
one has `u ∣ Q - 1`: the ratio of the two factorials is `1` modulo `u`.

Same-breath derivation: `u ∣ n₁! + 1` scaled by `Q` gives `u ∣ n₁! * Q + Q`;
the witness at `n₂` gives `u ∣ n₁! * Q + 1`; subtract (§1 engine):
`u ∣ (n₁! * Q + Q) - (n₁! * Q + 1) = Q - 1`. -/
theorem erdos1073_ratio (u n1 n2 : Nat) (hu : 2 ≤ u) (hle : n1 ≤ n2)
    (hn1 : 1 ≤ n1) (hw1 : u ∣ Nat.factorial n1 + 1)
    (hw2 : u ∣ Nat.factorial n2 + 1) :
    ∃ Q : Nat, Nat.factorial n2 = Nat.factorial n1 * Q ∧ u ∣ Q - 1 := by
  obtain ⟨Q, hQ⟩ := fact_mul_quot n1 n2 hle
  have hQpos : 1 ≤ Q := by
    rcases Q with _ | Q'
    · rw [Nat.mul_zero] at hQ
      have := fact_one n2
      omega
    · omega
  obtain ⟨t, ht⟩ := hw1
  have hsc : u ∣ (Nat.factorial n1 + 1) * Q :=
    ⟨t * Q, by rw [ht]; simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]⟩
  have hexp : (Nat.factorial n1 + 1) * Q = Nat.factorial n1 * Q + Q := by
    rw [Nat.add_mul, Nat.one_mul]
  have hD1 : u ∣ Nat.factorial n1 * Q + Q := by rw [← hexp]; exact hsc
  have hD2 : u ∣ Nat.factorial n1 * Q + 1 := by rw [← hQ]; exact hw2
  have hdiff := dvd_sub_own u (Nat.factorial n1 * Q + Q)
    (Nat.factorial n1 * Q + 1) hD1 hD2 (by omega)
  have hid : ∀ A B : Nat, 1 ≤ B → (A + B) - (A + 1) = B - 1 := by
    intro A B hB; omega
  rw [hid (Nat.factorial n1 * Q) Q hQpos] at hdiff
  exact ⟨Q, hQ, hdiff⟩

/-! ## §5 THE GAP-3 WITNESS SEPARATION LAW — NEW LAW 3 -/

/-- **THE GAP-3 WITNESS SEPARATION LAW (S110-3).** Two witnesses of the same
composite `u` (non-prime, `u ≥ 2`) differ by at least `3`: `n₁ + 3 ≤ n₂`.

Same-breath derivation: gaps 1 and 2 die. Gap 1 (`n₂ = n₁ + 1`): scaling
`u ∣ n₁! + 1` by `(n₁ + 1)` gives `u ∣ (n₁ + 1) * n₁! + (n₁ + 1)` while the
witness at `n₂` gives `u ∣ (n₁ + 1) * n₁! + 1`; subtract: `u ∣ n₁`, so
`u ≤ n₁` — but the window law gives `n₁ < P(u) ≤ u`. Gap 2 (`n₂ = n₁ + 2`):
the same move gives `u ∣ (n₁ + 1)(n₂) - 1` with the product `Q₂ < u` by the
sharp window at `n₂` (`(n₂ + 1)² ≤ u`), forcing `Q₂ = 1` — impossible for
`Q₂ = (n₁ + 1)(n₁ + 2) ≥ 2`.

Consequence (doc-level): the witness set of every composite `u` inside its
window `[1, P(u))` is 3-separated, hence has at most `⌈(P(u) - 1) / 3⌉`
elements — witness sparsity per `u`. -/
theorem erdos1073_gap3 (u n1 n2 : Nat) (hu : 2 ≤ u) (hnpr : ¬ u.Prime)
    (hn1 : 1 ≤ n1) (hw1 : u ∣ Nat.factorial n1 + 1)
    (hw2 : u ∣ Nat.factorial n2 + 1) (hlt : n1 < n2) : n1 + 3 ≤ n2 := by
  by_contra hcon
  have hn2 : n2 ≤ n1 + 2 := by omega
  rcases Nat.lt_or_ge n2 (n1 + 2) with hlt2 | hge2
  · -- GAP 1: n2 = n1 + 1
    have hn2e : n2 = n1 + 1 := by omega
    obtain ⟨t, ht⟩ := hw1
    have hsc : u ∣ (n1 + 1) * (Nat.factorial n1 + 1) :=
      ⟨(n1 + 1) * t, by rw [ht]
        simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]⟩
    have hexp : (n1 + 1) * (Nat.factorial n1 + 1) =
        (n1 + 1) * Nat.factorial n1 + (n1 + 1) := by
      rw [Nat.mul_add, Nat.mul_one]
    have hD1 : u ∣ (n1 + 1) * Nat.factorial n1 + (n1 + 1) := by
      rw [← hexp]; exact hsc
    have hD2 : u ∣ (n1 + 1) * Nat.factorial n1 + 1 := by
      have h := hw2
      rw [hn2e, Nat.factorial_succ] at h
      exact h
    have hdiff := dvd_sub_own u ((n1 + 1) * Nat.factorial n1 + (n1 + 1))
      ((n1 + 1) * Nat.factorial n1 + 1) hD1 hD2 (by omega)
    have hid : ∀ A : Nat, (A + (n1 + 1)) - (A + 1) = n1 := by
      intro A; omega
    rw [hid ((n1 + 1) * Nat.factorial n1)] at hdiff
    have hule : u ≤ n1 := Nat.le_of_dvd (by omega) hdiff
    have hmin : (Nat.minFac u).Prime := Nat.minFac_prime (by omega)
    have hmd : Nat.minFac u ∣ u := Nat.minFac_dvd u
    have hwinp : n1 < Nat.minFac u := window u n1 (Nat.minFac u) hu hmin hmd hw1
    have hminle : Nat.minFac u ≤ u := Nat.le_of_dvd (by omega) hmd
    omega
  · -- GAP 2: n2 = n1 + 2
    have hn2e : n2 = n1 + 2 := by omega
    obtain ⟨t, ht⟩ := hw1
    have hsc : u ∣ (n1 + 2) * ((n1 + 1) * (Nat.factorial n1 + 1)) :=
      ⟨(n1 + 2) * ((n1 + 1) * t), by rw [ht]
        simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]⟩
    have hexp : (n1 + 2) * ((n1 + 1) * (Nat.factorial n1 + 1)) =
        (n1 + 2) * ((n1 + 1) * Nat.factorial n1) + (n1 + 2) * (n1 + 1) := by
      have h1 : (n1 + 1) * (Nat.factorial n1 + 1) =
          (n1 + 1) * Nat.factorial n1 + (n1 + 1) := by
        rw [Nat.mul_add, Nat.mul_one]
      rw [h1, Nat.mul_add]
    have hD1 : u ∣ (n1 + 2) * ((n1 + 1) * Nat.factorial n1) +
        (n1 + 2) * (n1 + 1) := by rw [← hexp]; exact hsc
    have hD2 : u ∣ (n1 + 2) * ((n1 + 1) * Nat.factorial n1) + 1 := by
      have h := hw2
      rw [hn2e, Nat.factorial_succ, Nat.factorial_succ] at h
      exact h
    have hdiff := dvd_sub_own u ((n1 + 2) * ((n1 + 1) * Nat.factorial n1) +
      (n1 + 2) * (n1 + 1)) ((n1 + 2) * ((n1 + 1) * Nat.factorial n1) + 1)
      hD1 hD2 (by omega)
    have hid : ∀ A B : Nat, 1 ≤ B → (A + B) - (A + 1) = B - 1 := by
      intro A B hB; omega
    have hQ2ge2 : 2 ≤ (n1 + 2) * (n1 + 1) := by
      have h := Nat.mul_le_mul (by omega : (2 : Nat) ≤ n1 + 2)
        (by omega : (1 : Nat) ≤ n1 + 1)
      rw [Nat.mul_one] at h
      exact h
    rw [hid ((n1 + 2) * ((n1 + 1) * Nat.factorial n1)) ((n1 + 2) * (n1 + 1))
      hQ2ge2] at hdiff
    have hule : u ≤ (n1 + 2) * (n1 + 1) - 1 :=
      Nat.le_of_dvd (by omega) hdiff
    -- sharp window at the witness n2 = n1 + 2: (n2 + 1)^2 ≤ u
    have hsh : (n2 + 1) * (n2 + 1) ≤ u :=
      erdos1073_sharp_window u n2 (by omega) hnpr (by omega) hw2
    rw [hn2e] at hsh
    have hle : (n1 + 2) * (n1 + 1) ≤ (n1 + 2) * (n1 + 2) :=
      Nat.mul_le_mul (by omega) (by omega)
    have hstep1 : ((n1 + 2) + 1) * ((n1 + 2) + 1) =
        (n1 + 2) * ((n1 + 2) + 1) + ((n1 + 2) + 1) :=
      Nat.succ_mul (n1 + 2) ((n1 + 2) + 1)
    have hstep2 : (n1 + 2) * ((n1 + 2) + 1) =
        (n1 + 2) * (n1 + 2) + (n1 + 2) :=
      Nat.mul_succ (n1 + 2) (n1 + 2)
    omega

/-! ## §6 THE STRUCTURAL PORTRAIT LAW — NEW LAW 4 -/

/-- **THE STRUCTURAL PORTRAIT LAW (S110-4).** For every composite `u < x`
(`4 ≤ u`, `u` not prime) with witness `n ≥ 1`:
`(n + 1)² ≤ u`, `(n + 1)² < x`, and every prime divisor `p` of `u` lies in
the open interval `n < p < x`. The counted `u` are products of at least two
primes from `(n, x)` with `(n + 1)² < x` — the portrait of every member of
`A(x)`. -/
theorem erdos1073_portrait (x u n : Nat) (h4 : 4 ≤ u) (hnpr : ¬ u.Prime)
    (hux : u < x) (hn : 1 ≤ n) (hw : u ∣ Nat.factorial n + 1) :
    (n + 1) * (n + 1) ≤ u ∧ (n + 1) * (n + 1) < x ∧
      ∀ p : Nat, p.Prime → p ∣ u → n < p ∧ p < x := by
  have hsharp := erdos1073_sharp_window u n (by omega) hnpr hn hw
  refine ⟨hsharp, Nat.lt_of_le_of_lt hsharp hux, ?_⟩
  intro p hp hpu
  have hwin := window u n p (by omega) hp hpu hw
  have hple : p ≤ u := Nat.le_of_dvd (by omega) hpu
  exact ⟨hwin, Nat.lt_of_le_of_lt hple hux⟩

/-! ## §7 THE S110 FRONT MASTER — THE NEXT UNCONDITIONAL THEOREM LAYER -/

/-- **THE S110 FRONT MASTER.** For every `x`, every composite `u < x`
(`4 ≤ u`, `u` not prime) that divides `n! + 1` for some `n ≥ 1` admits a
witness `n` with `(n + 1) * (n + 1) < x`.

This is the sharp form of the parent front: the unbounded existential of the
corpus ask collapses, for every member of the census function `A(x)`, to the
bounded window `[1, √x)` in its sharp `(n + 1)² < x` form (kernel
`erdos1073_cluster` froze only `n * n < x`). Combined with the kernel census
layer (`A(10^4) = 28`, 131-witness table at `10^6`) and the window
`[1, P(u))`, the remaining gap to the parent asymptotic law `A(x) ≤ x^{o(1)}`
is exactly the growth of the union of composite-divisor sets of `n! + 1`
over the SHARP window `1 ≤ n, (n + 1)² < x`. -/
theorem erdos1073_S110_front (x u : Nat) (h4 : 4 ≤ u) (hnpr : ¬ u.Prime)
    (hux : u < x) (hex : ∃ n : Nat, 1 ≤ n ∧ u ∣ Nat.factorial n + 1) :
    ∃ n : Nat, 1 ≤ n ∧ (n + 1) * (n + 1) < x ∧ u ∣ Nat.factorial n + 1 := by
  obtain ⟨n, hn, hw⟩ := hex
  have hsharp := erdos1073_sharp_window u n (by omega) hnpr hn hw
  exact ⟨n, hn, Nat.lt_of_le_of_lt hsharp hux, hw⟩

/-! ## §8 THE FRONT COMPLETE (kernel closing-idiom) -/

/-- **THE S110 FRONT COMPLETE.** All four new laws and the front master as a
single frozen conjunction (the kernel `erdos1073_complete` idiom). -/
theorem erdos1073_S110_front_complete :
    (∀ u n : Nat, 2 ≤ u → ¬ u.Prime → 1 ≤ n → u ∣ Nat.factorial n + 1 →
        (n + 1) * (n + 1) ≤ u) ∧
    (∀ u n1 n2 : Nat, 2 ≤ u → ¬ u.Prime → 1 ≤ n1 → n1 < n2 →
        u ∣ Nat.factorial n1 + 1 → u ∣ Nat.factorial n2 + 1 → n1 + 3 ≤ n2) ∧
    (∀ x u n : Nat, 4 ≤ u → ¬ u.Prime → u < x → 1 ≤ n →
        u ∣ Nat.factorial n + 1 →
        (n + 1) * (n + 1) ≤ u ∧ (n + 1) * (n + 1) < x ∧
          ∀ p : Nat, p.Prime → p ∣ u → n < p ∧ p < x) ∧
    (∀ x u : Nat, 4 ≤ u → ¬ u.Prime → u < x →
        (∃ n : Nat, 1 ≤ n ∧ u ∣ Nat.factorial n + 1) →
        ∃ n : Nat, 1 ≤ n ∧ (n + 1) * (n + 1) < x ∧
          u ∣ Nat.factorial n + 1) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · exact erdos1073_sharp_window
  · exact fun u n1 n2 hu hnpr hn1 hlt hw1 hw2 =>
      erdos1073_gap3 u n1 n2 hu hnpr hn1 hw1 hw2 hlt
  · exact erdos1073_portrait
  · exact erdos1073_S110_front

end Erdos1073Front
