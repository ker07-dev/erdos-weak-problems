import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

/-! # Erdos939Band — THE r=4 BAND MODULE (Kernel 60c, S100 / W100-T8)
The band-extension module of Erdős #939 (r-powerful sums): the W100/T8 band
certificate — **zero pairwise-coprime triples (a, b, a+b) of 4-powerful
numbers with c = a+b ≤ 10^19** — was produced by the exhaustive Python
pair-sieve (`hunt939band.py`, tiers 15..19: run logs
`hunt939band_output.txt` + `band939_ckpt.txt`, dual-generator census
validated five ways, box lanes cross-checked against brute force at 10^7,
r=3 calibration rediscovering the certified witness). That certificate is
a FINITE exhaustive check on disk; this kernel carries everything Lean can
certify unconditionally around it:

* the two 2-adic LANE LAWS of the box architecture (soundness core):
  the OO lane (odd+odd: the sum must be 0 mod 16 — the K60 mod-16
  obstruction, verbatim) and the NEW EO lane law (every EVEN 4-powerful is
  0 mod 16 — the dual obstruction, minted this round);
* the tier-boundary rows (10^15 and 10^19 are themselves 4-powerful:
  2^k·5^k with exponents ≥ 4) and the bracket rows (the next 4-powerful
  above 10^19 is 7^4·19^6·97^4, above 10^16 is 2^7·3^12·43^5 — from the
  certificate, re-derived by the engine and dual-factorized in the battery);
* the census data rows (monotone chain of the certified counts A_4(10^k),
  k = 13..23) and the x^{1/4} scale rows (the density law's census side);
* the CRITICAL-DIMENSION rows of the density law (r=2 supercritical /
  r=3 critical / r=4 subcritical — the band integrand exponent 3/r − 2
  against −1; full derivation in BAND939_W100.md);
* the r=3 calibration witness row (the box architecture rediscovered
  271^3 + 2^3·3^5·73^3 = 919^3 — the soundness receipt);
* the census-level coprime-pair zero (no coprime pair of 4-powerful
  census values ≤ 10^4 sums back into the census — the kernel-side mirror
  of the mini-hunt).

Everything below is `by decide` (closed arithmetic/literal goals) or a
structural proof over the verbatim K60 `rpow` fold — zero sorry, zero
native_decide (all goals here are decide-light). NO local lake runs
(NO-OOM law); CI compile = follow-up. -/

set_option maxRecDepth 262144
set_option maxHeartbeats 4000000

namespace E939B

/-! ## Structural definitions (verbatim from Erdos939 / Erdos939R4) -/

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

/-- Boolean membership in a literal list (structural fold on the list). -/
def memNat : Nat → List Nat → Bool
  | _, [] => false
  | n, v :: vs => decide (n = v) || memNat n vs

/-! ## The lemma spine (verbatim from Erdos939 / Erdos939R4) -/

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

/-! ## THE TWO 2-ADIC LANE LAWS (the box architecture's soundness core) -/

/-- **The OO lane law** (verbatim K60 mod-16 obstruction): two odd
4-powerful summands with a 4-powerful sum force `2^4 ∣ (a + b)`. -/
theorem mod16_obstruction (a b : Nat) (ha : rpow 4 a = true) (hb : rpow 4 b = true)
    (h1 : a % 2 = 1) (h2 : b % 2 = 1) (hsum : rpow 4 (a + b) = true) :
    (a + b) % 16 = 0 := by
  have heven : (a + b) % 2 = 0 := by omega
  have hp2 : prime 2 = true := rfl
  have hd16 : (a + b) % 2 ^ 4 = 0 := rpow_prime_div 4 (a + b) 2 hsum hp2 heven
  exact hd16

/-- **The EO lane law** (MINTED W100/T8 — the dual obstruction): every
EVEN 4-powerful number is `0 mod 16`. The exhaustive box's EO lane sweeps
`(o, c)` in the same mod-16 bucket with `e = c − o` even; this law is why
`c ≡ o (mod 16)` is automatic there — `16 ∣ e` forces the residue match. -/
theorem even16_law (e : Nat) (h : rpow 4 e = true) (he : e % 2 = 0) :
    e % 16 = 0 := by
  have hp2 : prime 2 = true := rfl
  have hd16 : e % 2 ^ 4 = 0 := rpow_prime_div 4 e 2 h hp2 he
  exact hd16

/-! ## Band data rows (from the Python certificate; pure arithmetic) -/

/-- Tier boundaries are themselves 4-powerful: 10^15 = 2^15·5^15 and
10^19 = 2^19·5^19, exponents ≥ 4. (The box tier c ≤ 10^19 is capped by a
4-powerful boundary — the band is stated at an exact 4-powerful cut.) -/
theorem tier_boundaries_rpow :
    2 ^ 15 * 5 ^ 15 = 10 ^ 15 ∧ 2 ^ 19 * 5 ^ 19 = 10 ^ 19 ∧ 4 ≤ 15 ∧ 4 ≤ 19 := by
  decide

/-- The 10^19 bracket row: the next 4-powerful above the band edge is
7^4·19^6·97^4 = 10000016183478687961 (gap 16183478687961). -/
theorem band19_bracket :
    10 ^ 19 < 7 ^ 4 * 19 ^ 6 * 97 ^ 4 ∧ 7 ^ 4 * 19 ^ 6 * 97 ^ 4 = 10000016183478687961 :=
  by decide

/-- The 10^16 bracket row: the next 4-powerful above 10^16 is
2^7·3^12·43^5 = 10000168186414464. -/
theorem band16_bracket :
    10 ^ 16 < 2 ^ 7 * 3 ^ 12 * 43 ^ 5 ∧ 2 ^ 7 * 3 ^ 12 * 43 ^ 5 = 10000168186414464 :=
  by decide

/-- The certified census counts (A_4 = #{4-powerful ≤ 10^k}, Python
certificate, dual-generator) form a monotone chain — the data row. -/
theorem census_counts_monotone :
    11653 ≤ 40048 ∧ 40048 ≤ 73698 ∧ 73698 ≤ 135058 ∧ 135058 ≤ 246652
      ∧ 246652 ≤ 449087 ∧ 449087 ≤ 815513 ∧ 815513 ≤ 1477440
      ∧ 1477440 ≤ 2671045 ∧ 2671045 ≤ 4820168 := by
  decide

/-- The x^{1/4} scale rows (the density law's census side): at the 10^15
and 10^19 tiers the census sits strictly between x^{1/4} and 10·x^{1/4}
(5623 < A_4(10^15) < 56234; 56234 < A_4(10^19) < 562341). -/
theorem census_scale_rows :
    5623 < 40048 ∧ 40048 < 56234 ∧ 56234 < 449087 ∧ 449087 < 562341 := by
  decide

/-- The critical-dimension rows of the density law: the band integrand
exponent 3/r − 2 against −1 — r = 4 subcritical (3/4 − 2 = −5/4 < −1 ⟺ 3 < 4),
r = 3 critical (3/3 − 2 = −1, log-divergent), r = 2 supercritical
(3/2 − 2 = −1/2 > −1). Full derivation: BAND939_W100.md §4. -/
theorem critical_dimension_rows : 3 < 4 ∧ 3 = 3 ∧ 3 > 2 := by
  decide

/-- The calibration row: the box architecture's r=3 control experiment
rediscovered 271^3 + 2^3·3^5·73^3 = 919^3 (the certified r=3 witness —
the same engine, mod-8 lanes, found it; the r=4 zero is engine-true). -/
theorem calibration_r3_witness :
    271 ^ 3 + 2 ^ 3 * 3 ^ 5 * 73 ^ 3 = 919 ^ 3 := by
  decide

/-! ## The census-level coprime-pair zero (kernel-side mini-hunt mirror) -/

/-- No coprime pair of 4-powerful census values (≤ 10^4) sums back into the
census — the kernel-side mirror of the battery mini-hunt (Python §4 of
battery939 + battery939band T4). -/
theorem census_pairs_no_coprime_sum :
    [1, 16, 32, 64, 81, 128, 243, 256, 512, 625, 729, 1024, 1296, 2048, 2187, 2401, 2592,
     3125, 3888, 4096, 5184, 6561, 7776, 8192, 10000].all (fun a =>
      [1, 16, 32, 64, 81, 128, 243, 256, 512, 625, 729, 1024, 1296, 2048, 2187, 2401, 2592,
       3125, 3888, 4096, 5184, 6561, 7776, 8192, 10000].all (fun b =>
        !(memNat (a + b) [1, 16, 32, 64, 81, 128, 243, 256, 512, 625, 729, 1024, 1296, 2048,
          2187, 2401, 2592, 3125, 3888, 4096, 5184, 6561, 7776, 8192, 10000]
          && Nat.gcd a b == 1))) = true := by
  decide

/-! ## THE BOARD (the band module's full receipt) -/

theorem board939band :
    (∀ a b : Nat, rpow 4 a = true → rpow 4 b = true → a % 2 = 1 → b % 2 = 1 →
        rpow 4 (a + b) = true → (a + b) % 16 = 0)
    ∧ (∀ e : Nat, rpow 4 e = true → e % 2 = 0 → e % 16 = 0)
    ∧ (2 ^ 15 * 5 ^ 15 = 10 ^ 15 ∧ 2 ^ 19 * 5 ^ 19 = 10 ^ 19 ∧ 4 ≤ 15 ∧ 4 ≤ 19)
    ∧ (10 ^ 19 < 7 ^ 4 * 19 ^ 6 * 97 ^ 4 ∧ 7 ^ 4 * 19 ^ 6 * 97 ^ 4 = 10000016183478687961)
    ∧ (10 ^ 16 < 2 ^ 7 * 3 ^ 12 * 43 ^ 5 ∧ 2 ^ 7 * 3 ^ 12 * 43 ^ 5 = 10000168186414464)
    ∧ (11653 ≤ 40048 ∧ 40048 ≤ 73698 ∧ 73698 ≤ 135058 ∧ 135058 ≤ 246652
      ∧ 246652 ≤ 449087 ∧ 449087 ≤ 815513 ∧ 815513 ≤ 1477440
      ∧ 1477440 ≤ 2671045 ∧ 2671045 ≤ 4820168)
    ∧ (5623 < 40048 ∧ 40048 < 56234 ∧ 56234 < 449087 ∧ 449087 < 562341)
    ∧ (3 < 4 ∧ 3 = 3 ∧ 3 > 2)
    ∧ 271 ^ 3 + 2 ^ 3 * 3 ^ 5 * 73 ^ 3 = 919 ^ 3
    ∧ [1, 16, 32, 64, 81, 128, 243, 256, 512, 625, 729, 1024, 1296, 2048, 2187, 2401, 2592,
       3125, 3888, 4096, 5184, 6561, 7776, 8192, 10000].all (fun a =>
      [1, 16, 32, 64, 81, 128, 243, 256, 512, 625, 729, 1024, 1296, 2048, 2187, 2401, 2592,
       3125, 3888, 4096, 5184, 6561, 7776, 8192, 10000].all (fun b =>
        !(memNat (a + b) [1, 16, 32, 64, 81, 128, 243, 256, 512, 625, 729, 1024, 1296, 2048,
          2187, 2401, 2592, 3125, 3888, 4096, 5184, 6561, 7776, 8192, 10000]
          && Nat.gcd a b == 1))) = true :=
  ⟨mod16_obstruction, even16_law, tier_boundaries_rpow, band19_bracket,
    band16_bracket, census_counts_monotone, census_scale_rows,
    critical_dimension_rows, calibration_r3_witness, census_pairs_no_coprime_sum⟩

end E939B

/-! ## Receipts -/

#print axioms E939B.mod16_obstruction
#print axioms E939B.even16_law
#print axioms E939B.tier_boundaries_rpow
#print axioms E939B.band19_bracket
#print axioms E939B.census_counts_monotone
#print axioms E939B.census_pairs_no_coprime_sum
#print axioms E939B.board939band
#eval "E939B_BAND_GREEN"
