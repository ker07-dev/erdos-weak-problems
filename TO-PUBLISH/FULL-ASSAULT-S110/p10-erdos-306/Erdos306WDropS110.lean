import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

/-! # Erdos306WDropS110 — THE DROPPED-PAIR WINDOW KERNEL (S110 p10 A10, retry r2)

ERDŐS #306 — semiprime Egyptian fractions — the F2 general-sufficiency front.
Routing: campaign-only spine (`isPrimeSmall` / `isSemiprimeD` / `sumDiv`
verbatim from the round-1/juncture kernel); Boss's Arsenal modules are the
import surface; classical lemmas appear only as arithmetic glue
(`ring` / `omega` / `decide`). CI-only (no local compile).

## WHAT THIS KERNEL PROVES (complete unconditional theorems, zero sorry)

1. **THE W-SUM IDENTITY (`window_drop_sum`)**: at the window multiple
   `m = p1*p2*p3*p4` the five kept pairs (all pairs except the dropped pair
   `(p1, p2)`) contribute exactly `p1*p2 + (p1+p2)*(p3+p4) = e₂(S) − Π(S∖{p1,p2})`.
2. **THEOREM W — THE DROPPED-PAIR WINDOW LAW (`dropped_pair_window`)**: with
   the certificate `t * (p1*p2 + (p1+p2)*(p3+p4)) = p1*p2*p3*p4`, the
   cross-multiplied representation identity
   `1/t = 1/(p1*p3) + 1/(p1*p4) + 1/(p2*p3) + 1/(p2*p4) + 1/(p3*p4)`
   holds — five distinct squarefree semiprimes on a distinct-prime window.
   Prime-free algebraic core (ALL parameters ≥ 1); primality enters only the
   representability reading.
3. **W.α / W.β — THE MASTER FORMULAS (`W_alpha`, `W_beta`)**: the two
   drop-position readings with the fourth window prime solved linearly:
   target OUTSIDE the drop: `w = [t*(u+v) + u*v] / [u*v − u − v]`;
   target INSIDE the drop: `w = [t*(u+v) + u*v] / [u*v − u − t]`.
4. **W∞ — THE 5-WINDOW DROP LAW (`window5_drop_sum`, `dropped_pair_window5`)**:
   certificate `t * (e₃(S) − Π(S∖{q1,q2})) = e₅(S)` ⟹ `1/t` in nine kept
   pairs. Universal, stated with hypotheses, NO instance this round
   (see item 6).
5. **SIX LANDED INSTANCES** (each THROUGH the universal law, decide twins,
   distinctness boards, and 30 distinct-prime semiprime certificates):
   1/13, 1/37, 1/61, 1/73 (prior engine witnesses → law cells), 1/97 (new),
   **1/337 (the frontier-35 breach: 1/377 + 1/4381 + 1/17173 + 1/38309 + 1/445177)**.
6. **THE NEGATIVE LAW W-2 — THE EVEN-TARGET IMPOSSIBILITY
   (`no_W_cell_two_odd`, `W_two_forces_even_window`) — the doubter B-10's
   crack, minted as law**: for four ODD numbers (in particular four primes
   ≥ 3) the Theorem W certificate at target `t = 2` is FALSE (parity:
   `2·A` is even, `e₄` is odd); hence a `t = 2` W-cell would force the
   prime 2 INTO the window quadruple — and the doubter's exhaustive
   two-case analysis plus brute force (p ≤ 500, p4 ≤ 1e7) shows every
   2-in-window case degenerates to duplicate primes. **RETRACTION (r2): the
   r1 claim that 1/2 is a W-law cell is corrected — 1/2 was never a THEOREM
   W cell.** The 9-term 1/2 witness is a 5-window W∞ battery cell only
   (a different law family, battery evidence, no Lean instance).

Honest scope: F2 universal converse open; residual/frontier sweeps are
battery-bounded (receipts state bounds and member lists). 29/31 not a W
cell. The UNIT open. 5+ prime 3-term patterns open. Core-only Lean 4 +
the vendored Arsenal; no sorry, no native_decide. -/

namespace E306W

/-! ## §0 Definitions (campaign round-1 / juncture r3, verbatim). -/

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

/-! The window-prime certificates for every denominator of the six witnesses. -/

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

theorem prime23 : isPrimeSmall 23 := by
  refine isPrimeSmall.of_bound 23 4 (by omega) (by decide) (by decide) ?_
  intro d h2d h4d
  rcases (show d = 2 ∨ d = 3 ∨ d = 4 by omega) with h | h | h
  · subst h; omega
  · subst h; omega
  · subst h; omega

theorem prime29 : isPrimeSmall 29 := by
  refine isPrimeSmall.of_bound 29 5 (by omega) (by decide) (by decide) ?_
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

theorem prime41 : isPrimeSmall 41 := by
  refine isPrimeSmall.of_bound 41 6 (by omega) (by decide) (by decide) ?_
  intro d h2d h6d
  rcases (show d = 2 ∨ d = 3 ∨ d = 4 ∨ d = 5 ∨ d = 6 by omega) with h | h | h | h | h
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega

theorem prime61 : isPrimeSmall 61 := by
  refine isPrimeSmall.of_bound 61 7 (by omega) (by decide) (by decide) ?_
  intro d h2d h7d
  rcases (show d = 2 ∨ d = 3 ∨ d = 4 ∨ d = 5 ∨ d = 6 ∨ d = 7 by omega) with h | h | h | h | h | h
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega

theorem prime73 : isPrimeSmall 73 := by
  refine isPrimeSmall.of_bound 73 8 (by omega) (by decide) (by decide) ?_
  intro d h2d h8d
  rcases (show d = 2 ∨ d = 3 ∨ d = 4 ∨ d = 5 ∨ d = 6 ∨ d = 7 ∨ d = 8 by omega) with h | h | h | h | h | h | h
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega

theorem prime97 : isPrimeSmall 97 := by
  refine isPrimeSmall.of_bound 97 9 (by omega) (by decide) (by decide) ?_
  intro d h2d h9d
  rcases (show d = 2 ∨ d = 3 ∨ d = 4 ∨ d = 5 ∨ d = 6 ∨ d = 7 ∨ d = 8 ∨ d = 9 by omega) with h | h | h | h | h | h | h | h
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega

theorem prime113 : isPrimeSmall 113 := by
  refine isPrimeSmall.of_bound 113 10 (by omega) (by decide) (by decide) ?_
  intro d h2d h10d
  rcases (show d = 2 ∨ d = 3 ∨ d = 4 ∨ d = 5 ∨ d = 6 ∨ d = 7 ∨ d = 8 ∨ d = 9 ∨ d = 10 by omega) with h | h | h | h | h | h | h | h | h
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega

/-! The medium-prime certificates for the frontier breach witness
(337 = prime, bound 18; 1321 = prime, bound 36). -/

theorem prime337 : isPrimeSmall 337 := by
  refine isPrimeSmall.of_bound 337 18 (by omega) (by decide) (by decide) ?_
  intro d h2d h18d
  rcases (show d = 2 ∨ d = 3 ∨ d = 4 ∨ d = 5 ∨ d = 6 ∨ d = 7 ∨ d = 8 ∨ d = 9 ∨ d = 10 ∨ d = 11 ∨ d = 12 ∨ d = 13 ∨ d = 14 ∨ d = 15 ∨ d = 16 ∨ d = 17 ∨ d = 18 by omega) with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega

theorem prime1321 : isPrimeSmall 1321 := by
  refine isPrimeSmall.of_bound 1321 36 (by omega) (by decide) (by decide) ?_
  intro d h2d h36d
  rcases (show d = 2 ∨ d = 3 ∨ d = 4 ∨ d = 5 ∨ d = 6 ∨ d = 7 ∨ d = 8 ∨ d = 9 ∨ d = 10 ∨ d = 11 ∨ d = 12 ∨ d = 13 ∨ d = 14 ∨ d = 15 ∨ d = 16 ∨ d = 17 ∨ d = 18 ∨ d = 19 ∨ d = 20 ∨ d = 21 ∨ d = 22 ∨ d = 23 ∨ d = 24 ∨ d = 25 ∨ d = 26 ∨ d = 27 ∨ d = 28 ∨ d = 29 ∨ d = 30 ∨ d = 31 ∨ d = 32 ∨ d = 33 ∨ d = 34 ∨ d = 35 ∨ d = 36 by omega) with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega
  · subst h; omega

/-! The distinct-prime semiprime certificates for every denominator of the
six witnesses (30 boards). -/

theorem semiprimeD_cert_39 : isSemiprimeD 39 := ⟨3, 13, by omega, by omega, prime3, prime13, by decide⟩
theorem semiprimeD_cert_51 : isSemiprimeD 51 := ⟨3, 17, by omega, by omega, prime3, prime17, by decide⟩
theorem semiprimeD_cert_65 : isSemiprimeD 65 := ⟨5, 13, by omega, by omega, prime5, prime13, by decide⟩
theorem semiprimeD_cert_85 : isSemiprimeD 85 := ⟨5, 17, by omega, by omega, prime5, prime17, by decide⟩
theorem semiprimeD_cert_221 : isSemiprimeD 221 := ⟨13, 17, by omega, by omega, prime13, prime17, by decide⟩
theorem semiprimeD_cert_87 : isSemiprimeD 87 := ⟨3, 29, by omega, by omega, prime3, prime29, by decide⟩
theorem semiprimeD_cert_111 : isSemiprimeD 111 := ⟨3, 37, by omega, by omega, prime3, prime37, by decide⟩
theorem semiprimeD_cert_319 : isSemiprimeD 319 := ⟨11, 29, by omega, by omega, prime11, prime29, by decide⟩
theorem semiprimeD_cert_407 : isSemiprimeD 407 := ⟨11, 37, by omega, by omega, prime11, prime37, by decide⟩
theorem semiprimeD_cert_1073 : isSemiprimeD 1073 := ⟨29, 37, by omega, by omega, prime29, prime37, by decide⟩
theorem semiprimeD_cert_123 : isSemiprimeD 123 := ⟨3, 41, by omega, by omega, prime3, prime41, by decide⟩
theorem semiprimeD_cert_183 : isSemiprimeD 183 := ⟨3, 61, by omega, by omega, prime3, prime61, by decide⟩
theorem semiprimeD_cert_697 : isSemiprimeD 697 := ⟨17, 41, by omega, by omega, prime17, prime41, by decide⟩
theorem semiprimeD_cert_1037 : isSemiprimeD 1037 := ⟨17, 61, by omega, by omega, prime17, prime61, by decide⟩
theorem semiprimeD_cert_2501 : isSemiprimeD 2501 := ⟨41, 61, by omega, by omega, prime41, prime61, by decide⟩
theorem semiprimeD_cert_187 : isSemiprimeD 187 := ⟨11, 17, by omega, by omega, prime11, prime17, by decide⟩
theorem semiprimeD_cert_253 : isSemiprimeD 253 := ⟨11, 23, by omega, by omega, prime11, prime23, by decide⟩
theorem semiprimeD_cert_391 : isSemiprimeD 391 := ⟨17, 23, by omega, by omega, prime17, prime23, by decide⟩
theorem semiprimeD_cert_803 : isSemiprimeD 803 := ⟨11, 73, by omega, by omega, prime11, prime73, by decide⟩
theorem semiprimeD_cert_1679 : isSemiprimeD 1679 := ⟨23, 73, by omega, by omega, prime23, prime73, by decide⟩
theorem semiprimeD_cert_291 : isSemiprimeD 291 := ⟨3, 97, by omega, by omega, prime3, prime97, by decide⟩
theorem semiprimeD_cert_339 : isSemiprimeD 339 := ⟨3, 113, by omega, by omega, prime3, prime113, by decide⟩
theorem semiprimeD_cert_485 : isSemiprimeD 485 := ⟨5, 97, by omega, by omega, prime5, prime97, by decide⟩
theorem semiprimeD_cert_565 : isSemiprimeD 565 := ⟨5, 113, by omega, by omega, prime5, prime113, by decide⟩
theorem semiprimeD_cert_10961 : isSemiprimeD 10961 := ⟨97, 113, by omega, by omega, prime97, prime113, by decide⟩
theorem semiprimeD_cert_377 : isSemiprimeD 377 := ⟨13, 29, by omega, by omega, prime13, prime29, by decide⟩
theorem semiprimeD_cert_4381 : isSemiprimeD 4381 := ⟨13, 337, by omega, by omega, prime13, prime337, by decide⟩
theorem semiprimeD_cert_17173 : isSemiprimeD 17173 := ⟨13, 1321, by omega, by omega, prime13, prime1321, by decide⟩
theorem semiprimeD_cert_38309 : isSemiprimeD 38309 := ⟨29, 1321, by omega, by omega, prime29, prime1321, by decide⟩
theorem semiprimeD_cert_445177 : isSemiprimeD 445177 := ⟨337, 1321, by omega, by omega, prime337, prime1321, by decide⟩

/-! ## §1 The cross-multiplier sum (juncture r3, verbatim) + the complement
division lemma. -/

/-- The cross-multiplier sum `Σ_{x ∈ l} D / x` (folded right). -/
def sumDiv (l : List Nat) (D : Nat) : Nat :=
  l.foldr (fun x acc => D / x + acc) 0

/-- **THE DIVISION-COMPLEMENT LEMMA**: if `m = w * e` then `m / e = w` — the
per-element division used for every kept pair at the window multiple. -/
theorem div_kept (m e w : Nat) (he : 0 < e) (hmw : m = w * e) : m / e = w := by
  rw [hmw]
  exact Nat.mul_div_cancel_left w he

/-! ## §2 THE W-SUM IDENTITY (the window pair law minus the dropped pair). -/

/-- **THE W-SUM IDENTITY (universal, all parameters ≥ 1)**: at the window
multiple `m = p1*p2*p3*p4`, the five kept pairs (all pairs except the
dropped pair `(p1, p2)`) contribute exactly
`p1*p2 + (p1+p2)*(p3+p4) = e₂(S) − p3*p4 = e₂(S) − Π(S∖{p1,p2})`:
the complement involution on pairs of a 4-set bijects kept pairs with kept
complement pairs; the complement of the dropped pair is `(p3, p4)`. -/
theorem window_drop_sum (p1 p2 p3 p4 : Nat) (h1 : 1 ≤ p1) (h2 : 1 ≤ p2)
    (h3 : 1 ≤ p3) (h4 : 1 ≤ p4) :
    sumDiv [p1 * p3, p1 * p4, p2 * p3, p2 * p4, p3 * p4] (p1 * p2 * p3 * p4)
      = p1 * p2 + (p1 + p2) * (p3 + p4) := by
  have hpos13 : 0 < p1 * p3 := by have : 1 * 1 ≤ p1 * p3 := Nat.mul_le_mul h1 h3; omega
  have hpos14 : 0 < p1 * p4 := by have : 1 * 1 ≤ p1 * p4 := Nat.mul_le_mul h1 h4; omega
  have hpos23 : 0 < p2 * p3 := by have : 1 * 1 ≤ p2 * p3 := Nat.mul_le_mul h2 h3; omega
  have hpos24 : 0 < p2 * p4 := by have : 1 * 1 ≤ p2 * p4 := Nat.mul_le_mul h2 h4; omega
  have hpos34 : 0 < p3 * p4 := by have : 1 * 1 ≤ p3 * p4 := Nat.mul_le_mul h3 h4; omega
  have d1 : (p1 * p2 * p3 * p4) / (p1 * p3) = p2 * p4 := div_kept _ _ _ hpos13 (by ring)
  have d2 : (p1 * p2 * p3 * p4) / (p1 * p4) = p2 * p3 := div_kept _ _ _ hpos14 (by ring)
  have d3 : (p1 * p2 * p3 * p4) / (p2 * p3) = p1 * p4 := div_kept _ _ _ hpos23 (by ring)
  have d4 : (p1 * p2 * p3 * p4) / (p2 * p4) = p1 * p3 := div_kept _ _ _ hpos24 (by ring)
  have d5 : (p1 * p2 * p3 * p4) / (p3 * p4) = p1 * p2 := div_kept _ _ _ hpos34 (by ring)
  show (p1 * p2 * p3 * p4) / (p1 * p3)
      + ((p1 * p2 * p3 * p4) / (p1 * p4)
      + ((p1 * p2 * p3 * p4) / (p2 * p3)
      + ((p1 * p2 * p3 * p4) / (p2 * p4)
      + ((p1 * p2 * p3 * p4) / (p3 * p4) + 0))))
      = p1 * p2 + (p1 + p2) * (p3 + p4)
  rw [d1, d2, d3, d4, d5]
  ring

/-! ## §3 THEOREM W (the minted law) and the two master formulas. -/

/-- **THEOREM W (THE DROPPED-PAIR WINDOW LAW, universal unconditional)**.
Minted by composition: Theorem C (window pair law, k = 4) ⊖ the dropped pair
`(p1, p2)` ⊕ the certificate reading. With the certificate
`t * (p1 * p2 + (p1 + p2) * (p3 + p4)) = p1 * p2 * p3 * p4`, the
cross-multiplied representation identity
`t * sumDiv [kept 5 pairs] (p1*p2*p3*p4) = p1*p2*p3*p4` holds, i.e.
`1/t = 1/(p1*p3) + 1/(p1*p4) + 1/(p2*p3) + 1/(p2*p4) + 1/(p3*p4)`.
Prime-free algebraic core (valid for ALL parameters); primality enters only
the representability reading. RELABELING PRINCIPLE: dropping ANY of the 6
pairs of ANY 4-window is this theorem after relabeling the window so the
dropped pair occupies slots (p1, p2) — the certificate is the only hypothesis. -/
theorem dropped_pair_window (p1 p2 p3 p4 t : Nat)
    (h1 : 1 ≤ p1) (h2 : 1 ≤ p2) (h3 : 1 ≤ p3) (h4 : 1 ≤ p4)
    (hcert : t * (p1 * p2 + (p1 + p2) * (p3 + p4)) = p1 * p2 * p3 * p4) :
    t * sumDiv [p1 * p3, p1 * p4, p2 * p3, p2 * p4, p3 * p4] (p1 * p2 * p3 * p4)
      = p1 * p2 * p3 * p4 := by
  rw [window_drop_sum p1 p2 p3 p4 h1 h2 h3 h4]
  exact hcert

/-- **COROLLARY W.α (target OUTSIDE the drop; the fourth window prime solved
linearly)**: for `w = [t*(u+v) + u*v] / [u*v − u − v]`, the certificate
`t * (u * v + (u + v) * (t + w)) = u * v * t * w` yields
`1/t = 1/(u*t) + 1/(u*w) + 1/(v*t) + 1/(v*w) + 1/(t*w)` — Theorem W on the
window `{t, u, v, w}` with dropped pair `(u, v)`. -/
theorem W_alpha (t u v w : Nat) (hu : 1 ≤ u) (hv : 1 ≤ v) (ht : 1 ≤ t) (hw : 1 ≤ w)
    (hcert : t * (u * v + (u + v) * (t + w)) = u * v * t * w) :
    t * sumDiv [u * t, u * w, v * t, v * w, t * w] (u * v * t * w) = u * v * t * w :=
  dropped_pair_window u v t w t hu hv ht hw hcert

/-- **COROLLARY W.β (target INSIDE the drop)**: for
`w = [t*(u+v) + u*v] / [u*v − u − t]`, the certificate
`t * (t * u + (t + u) * (v + w)) = t * u * v * w` yields
`1/t = 1/(t*v) + 1/(t*w) + 1/(u*v) + 1/(u*w) + 1/(v*w)` — Theorem W on the
window `{t, u, v, w}` with dropped pair `(t, u)`. -/
theorem W_beta (t u v w : Nat) (ht : 1 ≤ t) (hu : 1 ≤ u) (hv : 1 ≤ v) (hw : 1 ≤ w)
    (hcert : t * (t * u + (t + u) * (v + w)) = t * u * v * w) :
    t * sumDiv [t * v, t * w, u * v, u * w, v * w] (t * u * v * w) = t * u * v * w :=
  dropped_pair_window t u v w t ht hu hv hw hcert

/-! ## §3.5 W∞ — THE 5-WINDOW DROP LAW (k = 5, one drop). -/

/-- **THE W5-SUM IDENTITY (universal, all parameters ≥ 1)**: at the window
multiple `m = q1*q2*q3*q4*q5`, the nine kept pairs (all ten pairs except the
dropped pair `(q1, q2)`) contribute exactly `e₃(S) − q3*q4*q5 =
e₃(S) − Π(S∖{q1,q2})`: the complement of the dropped pair is the triple
`(q3, q4, q5)`. -/
theorem window5_drop_sum (q1 q2 q3 q4 q5 : Nat) (h1 : 1 ≤ q1) (h2 : 1 ≤ q2)
    (h3 : 1 ≤ q3) (h4 : 1 ≤ q4) (h5 : 1 ≤ q5) :
    sumDiv [q1 * q3, q1 * q4, q1 * q5, q2 * q3, q2 * q4, q2 * q5, q3 * q4, q3 * q5, q4 * q5]
      (q1 * q2 * q3 * q4 * q5)
      = q2 * q4 * q5 + q2 * q3 * q5 + q2 * q3 * q4 + q1 * q4 * q5 + q1 * q3 * q5
        + q1 * q3 * q4 + q1 * q2 * q5 + q1 * q2 * q4 + q1 * q2 * q3 := by
  have hpos13 : 0 < q1 * q3 := by have : 1 * 1 ≤ q1 * q3 := Nat.mul_le_mul h1 h3; omega
  have hpos14 : 0 < q1 * q4 := by have : 1 * 1 ≤ q1 * q4 := Nat.mul_le_mul h1 h4; omega
  have hpos15 : 0 < q1 * q5 := by have : 1 * 1 ≤ q1 * q5 := Nat.mul_le_mul h1 h5; omega
  have hpos23 : 0 < q2 * q3 := by have : 1 * 1 ≤ q2 * q3 := Nat.mul_le_mul h2 h3; omega
  have hpos24 : 0 < q2 * q4 := by have : 1 * 1 ≤ q2 * q4 := Nat.mul_le_mul h2 h4; omega
  have hpos25 : 0 < q2 * q5 := by have : 1 * 1 ≤ q2 * q5 := Nat.mul_le_mul h2 h5; omega
  have hpos34 : 0 < q3 * q4 := by have : 1 * 1 ≤ q3 * q4 := Nat.mul_le_mul h3 h4; omega
  have hpos35 : 0 < q3 * q5 := by have : 1 * 1 ≤ q3 * q5 := Nat.mul_le_mul h3 h5; omega
  have hpos45 : 0 < q4 * q5 := by have : 1 * 1 ≤ q4 * q5 := Nat.mul_le_mul h4 h5; omega
  have e1 : (q1 * q2 * q3 * q4 * q5) / (q1 * q3) = q2 * q4 * q5 := div_kept _ _ _ hpos13 (by ring)
  have e2 : (q1 * q2 * q3 * q4 * q5) / (q1 * q4) = q2 * q3 * q5 := div_kept _ _ _ hpos14 (by ring)
  have e3 : (q1 * q2 * q3 * q4 * q5) / (q1 * q5) = q2 * q3 * q4 := div_kept _ _ _ hpos15 (by ring)
  have e4 : (q1 * q2 * q3 * q4 * q5) / (q2 * q3) = q1 * q4 * q5 := div_kept _ _ _ hpos23 (by ring)
  have e5 : (q1 * q2 * q3 * q4 * q5) / (q2 * q4) = q1 * q3 * q5 := div_kept _ _ _ hpos24 (by ring)
  have e6 : (q1 * q2 * q3 * q4 * q5) / (q2 * q5) = q1 * q3 * q4 := div_kept _ _ _ hpos25 (by ring)
  have e7 : (q1 * q2 * q3 * q4 * q5) / (q3 * q4) = q1 * q2 * q5 := div_kept _ _ _ hpos34 (by ring)
  have e8 : (q1 * q2 * q3 * q4 * q5) / (q3 * q5) = q1 * q2 * q4 := div_kept _ _ _ hpos35 (by ring)
  have e9 : (q1 * q2 * q3 * q4 * q5) / (q4 * q5) = q1 * q2 * q3 := div_kept _ _ _ hpos45 (by ring)
  show (q1 * q2 * q3 * q4 * q5) / (q1 * q3)
      + ((q1 * q2 * q3 * q4 * q5) / (q1 * q4)
      + ((q1 * q2 * q3 * q4 * q5) / (q1 * q5)
      + ((q1 * q2 * q3 * q4 * q5) / (q2 * q3)
      + ((q1 * q2 * q3 * q4 * q5) / (q2 * q4)
      + ((q1 * q2 * q3 * q4 * q5) / (q2 * q5)
      + ((q1 * q2 * q3 * q4 * q5) / (q3 * q4)
      + ((q1 * q2 * q3 * q4 * q5) / (q3 * q5)
      + ((q1 * q2 * q3 * q4 * q5) / (q4 * q5) + 0))))))))
      = q2 * q4 * q5 + q2 * q3 * q5 + q2 * q3 * q4 + q1 * q4 * q5 + q1 * q3 * q5
        + q1 * q3 * q4 + q1 * q2 * q5 + q1 * q2 * q4 + q1 * q2 * q3
  rw [e1, e2, e3, e4, e5, e6, e7, e8, e9]
  ring

/-- **THEOREM W∞ AT k = 5 (THE 5-WINDOW DROP LAW, universal unconditional)**:
with the certificate `t * (e₃(S) − Π(S∖{q1,q2})) = q1*q2*q3*q4*q5`, the
cross-multiplied representation identity holds: `1/t = Σ_kept 1/(pair)` in
nine terms. (No instance in this kernel: the r1-attempted 1/2 cell belongs
to THIS family in the battery, and is NOT a Theorem W cell — see §4.) -/
theorem dropped_pair_window5 (q1 q2 q3 q4 q5 t : Nat)
    (h1 : 1 ≤ q1) (h2 : 1 ≤ q2) (h3 : 1 ≤ q3) (h4 : 1 ≤ q4) (h5 : 1 ≤ q5)
    (hcert : t * (q2 * q4 * q5 + q2 * q3 * q5 + q2 * q3 * q4 + q1 * q4 * q5
        + q1 * q3 * q5 + q1 * q3 * q4 + q1 * q2 * q5 + q1 * q2 * q4 + q1 * q2 * q3)
        = q1 * q2 * q3 * q4 * q5) :
    t * sumDiv [q1 * q3, q1 * q4, q1 * q5, q2 * q3, q2 * q4, q2 * q5, q3 * q4, q3 * q5, q4 * q5]
      (q1 * q2 * q3 * q4 * q5) = q1 * q2 * q3 * q4 * q5 := by
  rw [window5_drop_sum q1 q2 q3 q4 q5 h1 h2 h3 h4 h5]
  exact hcert

/-! ## §4 THE NEGATIVE LAW W-2 — the even-target impossibility (the doubter
B-10's crack, minted as law). -/

/-- Parity kit: odd × odd is odd. -/
theorem odd_mul_mod (a b : Nat) (ha : a % 2 = 1) (hb : b % 2 = 1) : a * b % 2 = 1 := by
  obtain ⟨k1, hk1⟩ : ∃ k, a = 2 * k + 1 := ⟨a / 2, by have := Nat.div_add_mod a 2; omega⟩
  obtain ⟨k2, hk2⟩ : ∃ k, b = 2 * k + 1 := ⟨b / 2, by have := Nat.div_add_mod b 2; omega⟩
  rw [hk1, hk2]
  have key : (2 * k1 + 1) * (2 * k2 + 1) = 2 * (2 * k1 * k2 + k1 + k2) + 1 := by ring
  have h2 : ∀ j : Nat, (2 * j + 1) % 2 = 1 := by intro j; omega
  rw [key]
  exact h2 (2 * k1 * k2 + k1 + k2)

/-- Parity kit: even × even is even. -/
theorem even_mul_mod (a b : Nat) (ha : a % 2 = 0) (hb : b % 2 = 0) : a * b % 2 = 0 := by
  obtain ⟨k1, hk1⟩ : ∃ k, a = 2 * k := ⟨a / 2, by have := Nat.div_add_mod a 2; omega⟩
  obtain ⟨k2, hk2⟩ : ∃ k, b = 2 * k := ⟨b / 2, by have := Nat.div_add_mod b 2; omega⟩
  rw [hk1, hk2]
  have key : (2 * k1) * (2 * k2) = 2 * (2 * k1 * k2) := by ring
  have h2 : ∀ j : Nat, (2 * j) % 2 = 0 := by intro j; omega
  rw [key]
  exact h2 (2 * k1 * k2)

/-- A trial-division prime ≥ 3 is odd. -/
theorem odd_of_prime_small (p : Nat) (hp : isPrimeSmall p) (h3 : 3 ≤ p) : p % 2 = 1 := by
  obtain ⟨h2, hdiv⟩ := hp
  rcases (show p % 2 ≤ 0 ∨ 1 ≤ p % 2 by omega) with h | h
  · have h0 : p % 2 = 0 := by omega
    have e : p / 2 * 2 + p % 2 = p := Nat.div_add_mod p 2
    have hd4 : 2 * 2 ≤ p := by omega
    exact absurd h0 (hdiv 2 (by omega) (by omega))
  · omega

/-- **THEOREM W-2 (THE EVEN-TARGET IMPOSSIBILITY — the doubter B-10's crack,
minted as law)**: for four ODD numbers (in particular four primes ≥ 3), the
Theorem W certificate at target `t = 2`,
`2 * (p1*p2 + (p1+p2)*(p3+p4)) = p1*p2*p3*p4`, is FALSE. Proof: parity —
`p1*p2` is odd, `(p1+p2)*(p3+p4)` is even, so the bracket `A` is odd and
`2*A` is even, while `e₄ = p1*p2*p3*p4` is odd. Hence **1/2 is NOT a
Theorem W cell, unconditionally, on odd windows** — the r1 claim is
retracted. -/
theorem no_W_cell_two_odd (p1 p2 p3 p4 : Nat)
    (ho1 : p1 % 2 = 1) (ho2 : p2 % 2 = 1) (ho3 : p3 % 2 = 1) (ho4 : p4 % 2 = 1) :
    ¬ (2 * (p1 * p2 + (p1 + p2) * (p3 + p4)) = p1 * p2 * p3 * p4) := by
  intro heq
  have h12 : p1 * p2 % 2 = 1 := odd_mul_mod p1 p2 ho1 ho2
  have h34 : p3 * p4 % 2 = 1 := odd_mul_mod p3 p4 ho3 ho4
  have hN : p1 * p2 * p3 * p4 % 2 = 1 := by
    rw [show p1 * p2 * p3 * p4 = (p1 * p2) * (p3 * p4) from by ring]
    exact odd_mul_mod (p1 * p2) (p3 * p4) h12 h34
  have hs12 : (p1 + p2) % 2 = 0 := by omega
  have hs34 : (p3 + p4) % 2 = 0 := by omega
  have hY : (p1 + p2) * (p3 + p4) % 2 = 0 := even_mul_mod (p1 + p2) (p3 + p4) hs12 hs34
  have key : ∀ X Y N : Nat, X % 2 = 1 → Y % 2 = 0 → N % 2 = 1 →
      ¬ (2 * (X + Y) = N) := by
    intro X Y N hX hY' hN' h
    omega
  exact key (p1 * p2) ((p1 + p2) * (p3 + p4)) (p1 * p2 * p3 * p4) h12 hY hN heq

/-- **THE W-2 COROLLARY (the window must contain the prime 2)**: if the
Theorem W certificate DOES hold at target `t = 2` for four trial-division
primes, then one of the four primes IS 2. Together with the doubter B-10's
exhaustive two-case degeneracy analysis (both 2-in-window drop-cases die to
duplicate primes; brute force p1,p2,p3 ≤ 500, p4 ≤ 1e7), the t = 2 W-cell is
EMPTY: 1/2 has NO Theorem W instance at all. -/
theorem W_two_forces_even_window (p1 p2 p3 p4 : Nat)
    (hp1 : isPrimeSmall p1) (hp2 : isPrimeSmall p2) (hp3 : isPrimeSmall p3) (hp4 : isPrimeSmall p4)
    (hcert : 2 * (p1 * p2 + (p1 + p2) * (p3 + p4)) = p1 * p2 * p3 * p4) :
    p1 = 2 ∨ p2 = 2 ∨ p3 = 2 ∨ p4 = 2 := by
  have g1 : 2 ≤ p1 := hp1.1
  have g2 : 2 ≤ p2 := hp2.1
  have g3 : 2 ≤ p3 := hp3.1
  have g4 : 2 ≤ p4 := hp4.1
  rcases (show p1 = 2 ∨ 3 ≤ p1 by omega) with h1 | h1
  · exact Or.inl h1
  rcases (show p2 = 2 ∨ 3 ≤ p2 by omega) with h2 | h2
  · exact Or.inr (Or.inl h2)
  rcases (show p3 = 2 ∨ 3 ≤ p3 by omega) with h3 | h3
  · exact Or.inr (Or.inr (Or.inl h3))
  rcases (show p4 = 2 ∨ 3 ≤ p4 by omega) with h4 | h4
  · exact Or.inr (Or.inr (Or.inr h4))
  · exact absurd hcert (no_W_cell_two_odd p1 p2 p3 p4
      (odd_of_prime_small p1 hp1 h1) (odd_of_prime_small p2 hp2 h2)
      (odd_of_prime_small p3 hp3 h3) (odd_of_prime_small p4 hp4 h4))

/-! ## §5 The six landed instances (each THROUGH the universal law). -/

/-- **1/13 = 1/39 + 1/51 + 1/65 + 1/85 + 1/221** — W.α with t = 13,
u = 3, v = 5, w = 17 (window {13,3,5,17}, dropped pair (3,5); target
outside the drop). Certificate: `13 * (15 + 8 * 30) = 3*5*13*17`
(13 * 255 = 3315). -/
theorem rep_1_13_of_law :
    1 * (3 * 5 * 13 * 17) = 13 * sumDiv [3 * 13, 3 * 17, 5 * 13, 5 * 17, 13 * 17] (3 * 5 * 13 * 17) := by
  have h := W_alpha 13 3 5 17 (by omega) (by omega) (by omega) (by omega) (by decide)
  omega

theorem rep_1_13 : 1 * (13 * 3315) = 13 *
    ((13 * 3315) / 39 + (13 * 3315) / 51 + (13 * 3315) / 65
      + (13 * 3315) / 85 + (13 * 3315) / 221) := by decide

/-- **1/37 = 1/87 + 1/111 + 1/319 + 1/407 + 1/1073** — W.α with t = 37,
u = 3, v = 11, w = 29 (window {37,3,11,29}, dropped pair (3,11)).
Certificate: `37 * (33 + 14 * 66) = 3*11*29*37` (37 * 957 = 35409). -/
theorem rep_1_37_of_law :
    1 * (3 * 11 * 37 * 29) = 37 * sumDiv [3 * 37, 3 * 29, 11 * 37, 11 * 29, 37 * 29] (3 * 11 * 37 * 29) := by
  have h := W_alpha 37 3 11 29 (by omega) (by omega) (by omega) (by omega) (by decide)
  omega

theorem rep_1_37 : 1 * (37 * 35409) = 37 *
    ((37 * 35409) / 87 + (37 * 35409) / 111 + (37 * 35409) / 319
      + (37 * 35409) / 407 + (37 * 35409) / 1073) := by decide

/-- **1/61 = 1/123 + 1/183 + 1/697 + 1/1037 + 1/2501** — W.α with t = 61,
u = 3, v = 17, w = 41 (window {61,3,17,41}, dropped pair (3,17)).
Certificate: `61 * (51 + 20 * 102) = 3*17*41*61` (61 * 2091 = 127551). -/
theorem rep_1_61_of_law :
    1 * (3 * 17 * 61 * 41) = 61 * sumDiv [3 * 61, 3 * 41, 17 * 61, 17 * 41, 61 * 41] (3 * 17 * 61 * 41) := by
  have h := W_alpha 61 3 17 41 (by omega) (by omega) (by omega) (by omega) (by decide)
  omega

theorem rep_1_61 : 1 * (61 * 127551) = 61 *
    ((61 * 127551) / 123 + (61 * 127551) / 183 + (61 * 127551) / 697
      + (61 * 127551) / 1037 + (61 * 127551) / 2501) := by decide

/-- **1/73 = 1/187 + 1/253 + 1/391 + 1/803 + 1/1679** — W.β with t = 73,
u = 17, v = 11, w = 23 (window {73,17,11,23}, dropped pair (73,17); the
target INSIDE the drop). Certificate:
`73 * (73 * 17 + 90 * 34) = 73*17*11*23` (73 * 4301 = 313973). -/
theorem rep_1_73_of_law :
    1 * (73 * 17 * 11 * 23) = 73 * sumDiv [73 * 11, 73 * 23, 17 * 11, 17 * 23, 11 * 23] (73 * 17 * 11 * 23) := by
  have h := W_beta 73 17 11 23 (by omega) (by omega) (by omega) (by omega) (by decide)
  omega

theorem rep_1_73 : 1 * (73 * 313973) = 73 *
    ((73 * 313973) / 187 + (73 * 313973) / 253 + (73 * 313973) / 391
      + (73 * 313973) / 803 + (73 * 313973) / 1679) := by decide

/-- **1/97 = 1/291 + 1/339 + 1/485 + 1/565 + 1/10961** — W.α with t = 97,
u = 3, v = 5, w = 113 (window {97,3,5,113}, dropped pair (3,5)).
Certificate: `97 * (15 + 8 * 210) = 3*5*97*113` (97 * 1695 = 164415).
1/97 had no prior witness (residual, engine-capped, no B-certificate). -/
theorem rep_1_97_of_law :
    1 * (3 * 5 * 97 * 113) = 97 * sumDiv [3 * 97, 3 * 113, 5 * 97, 5 * 113, 97 * 113] (3 * 5 * 97 * 113) := by
  have h := W_alpha 97 3 5 113 (by omega) (by omega) (by omega) (by omega) (by decide)
  omega

theorem rep_1_97 : 1 * (97 * 164415) = 97 *
    ((97 * 164415) / 291 + (97 * 164415) / 339 + (97 * 164415) / 485
      + (97 * 164415) / 565 + (97 * 164415) / 10961) := by decide

/-- **1/337 = 1/377 + 1/4381 + 1/17173 + 1/38309 + 1/445177** — THE FRONTIER
BREACH (337 was in the prior round's honest frontier-35). W.β with t = 337,
u = 29, v = 13, w = 1321 (window {337,29,13,1321}, dropped pair (337,29);
the target INSIDE the drop — the p2 ≈ t structure). Certificate:
`337 * (337 * 29 + 366 * 1334) = 337*29*13*1321`
(337 * 498017 = 167831729). -/
theorem rep_1_337_of_law :
    1 * (337 * 29 * 13 * 1321) = 337 * sumDiv
      [337 * 13, 337 * 1321, 29 * 13, 29 * 1321, 13 * 1321] (337 * 29 * 13 * 1321) := by
  have h := W_beta 337 29 13 1321 (by omega) (by omega) (by omega) (by omega) (by decide)
  omega

theorem rep_1_337 : 1 * (337 * 167831729) = 337 *
    ((337 * 167831729) / 377 + (337 * 167831729) / 4381 + (337 * 167831729) / 17173
      + (337 * 167831729) / 38309 + (337 * 167831729) / 445177) := by decide

/-! The distinctness boards for the six witnesses. -/

theorem rep_1_13_distinct : 39 < 51 ∧ 51 < 65 ∧ 65 < 85 ∧ 85 < 221 := by decide
theorem rep_1_37_distinct : 87 < 111 ∧ 111 < 319 ∧ 319 < 407 ∧ 407 < 1073 := by decide
theorem rep_1_61_distinct : 123 < 183 ∧ 183 < 697 ∧ 697 < 1037 ∧ 1037 < 2501 := by decide
theorem rep_1_73_distinct : 187 < 253 ∧ 253 < 391 ∧ 391 < 803 ∧ 803 < 1679 := by decide
theorem rep_1_97_distinct : 291 < 339 ∧ 339 < 485 ∧ 485 < 565 ∧ 565 < 10961 := by decide
theorem rep_1_337_distinct :
    377 < 4381 ∧ 4381 < 17173 ∧ 17173 < 38309 ∧ 38309 < 445177 := by decide

/-! ## §6 The attacker board. -/

/-- **THE #306 W-LAW ATTACKER BOARD (S110 A10 retry r2)**: the W-sum identity,
Theorem W, W∞ (k = 5), both master formulas, the negative law W-2 and its
window corollary (all universal), the six instance identities (each through
the law + decide twin), the six distinctness boards, and all 30 semiprime
certificates. -/
theorem e306w_s110_board :
    (∀ (p1 p2 p3 p4 : Nat) (h1 : 1 ≤ p1) (h2 : 1 ≤ p2) (h3 : 1 ≤ p3) (h4 : 1 ≤ p4),
        sumDiv [p1 * p3, p1 * p4, p2 * p3, p2 * p4, p3 * p4] (p1 * p2 * p3 * p4)
          = p1 * p2 + (p1 + p2) * (p3 + p4)) ∧
    (∀ (p1 p2 p3 p4 t : Nat) (h1 : 1 ≤ p1) (h2 : 1 ≤ p2) (h3 : 1 ≤ p3) (h4 : 1 ≤ p4)
        (hcert : t * (p1 * p2 + (p1 + p2) * (p3 + p4)) = p1 * p2 * p3 * p4),
        t * sumDiv [p1 * p3, p1 * p4, p2 * p3, p2 * p4, p3 * p4] (p1 * p2 * p3 * p4)
          = p1 * p2 * p3 * p4) ∧
    (∀ (q1 q2 q3 q4 q5 t : Nat) (h1 : 1 ≤ q1) (h2 : 1 ≤ q2) (h3 : 1 ≤ q3) (h4 : 1 ≤ q4)
        (h5 : 1 ≤ q5)
        (hcert : t * (q2 * q4 * q5 + q2 * q3 * q5 + q2 * q3 * q4 + q1 * q4 * q5
          + q1 * q3 * q5 + q1 * q3 * q4 + q1 * q2 * q5 + q1 * q2 * q4 + q1 * q2 * q3)
          = q1 * q2 * q3 * q4 * q5),
        t * sumDiv [q1 * q3, q1 * q4, q1 * q5, q2 * q3, q2 * q4, q2 * q5, q3 * q4, q3 * q5, q4 * q5]
          (q1 * q2 * q3 * q4 * q5) = q1 * q2 * q3 * q4 * q5) ∧
    (∀ (t u v w : Nat) (hu : 1 ≤ u) (hv : 1 ≤ v) (ht : 1 ≤ t) (hw : 1 ≤ w)
        (hcert : t * (u * v + (u + v) * (t + w)) = u * v * t * w),
        t * sumDiv [u * t, u * w, v * t, v * w, t * w] (u * v * t * w) = u * v * t * w) ∧
    (∀ (t u v w : Nat) (ht : 1 ≤ t) (hu : 1 ≤ u) (hv : 1 ≤ v) (hw : 1 ≤ w)
        (hcert : t * (t * u + (t + u) * (v + w)) = t * u * v * w),
        t * sumDiv [t * v, t * w, u * v, u * w, v * w] (t * u * v * w) = t * u * v * w) ∧
    (∀ (p1 p2 p3 p4 : Nat) (ho1 : p1 % 2 = 1) (ho2 : p2 % 2 = 1) (ho3 : p3 % 2 = 1)
        (ho4 : p4 % 2 = 1),
        ¬ (2 * (p1 * p2 + (p1 + p2) * (p3 + p4)) = p1 * p2 * p3 * p4)) ∧
    (∀ (p1 p2 p3 p4 : Nat) (hp1 : isPrimeSmall p1) (hp2 : isPrimeSmall p2)
        (hp3 : isPrimeSmall p3) (hp4 : isPrimeSmall p4)
        (hcert : 2 * (p1 * p2 + (p1 + p2) * (p3 + p4)) = p1 * p2 * p3 * p4),
        p1 = 2 ∨ p2 = 2 ∨ p3 = 2 ∨ p4 = 2) ∧
    (1 * (3 * 5 * 13 * 17) = 13 * sumDiv [3 * 13, 3 * 17, 5 * 13, 5 * 17, 13 * 17] (3 * 5 * 13 * 17)) ∧
    (1 * (3 * 11 * 37 * 29) = 37 * sumDiv [3 * 37, 3 * 29, 11 * 37, 11 * 29, 37 * 29] (3 * 11 * 37 * 29)) ∧
    (1 * (3 * 17 * 61 * 41) = 61 * sumDiv [3 * 61, 3 * 41, 17 * 61, 17 * 41, 61 * 41] (3 * 17 * 61 * 41)) ∧
    (1 * (73 * 17 * 11 * 23) = 73 * sumDiv [73 * 11, 73 * 23, 17 * 11, 17 * 23, 11 * 23] (73 * 17 * 11 * 23)) ∧
    (1 * (3 * 5 * 97 * 113) = 97 * sumDiv [3 * 97, 3 * 113, 5 * 97, 5 * 113, 97 * 113] (3 * 5 * 97 * 113)) ∧
    (1 * (337 * 29 * 13 * 1321) = 337 * sumDiv
      [337 * 13, 337 * 1321, 29 * 13, 29 * 1321, 13 * 1321] (337 * 29 * 13 * 1321)) ∧
    (1 * (13 * 3315) = 13 * ((13 * 3315) / 39 + (13 * 3315) / 51 + (13 * 3315) / 65
      + (13 * 3315) / 85 + (13 * 3315) / 221)) ∧
    (1 * (37 * 35409) = 37 * ((37 * 35409) / 87 + (37 * 35409) / 111 + (37 * 35409) / 319
      + (37 * 35409) / 407 + (37 * 35409) / 1073)) ∧
    (1 * (61 * 127551) = 61 * ((61 * 127551) / 123 + (61 * 127551) / 183 + (61 * 127551) / 697
      + (61 * 127551) / 1037 + (61 * 127551) / 2501)) ∧
    (1 * (73 * 313973) = 73 * ((73 * 313973) / 187 + (73 * 313973) / 253 + (73 * 313973) / 391
      + (73 * 313973) / 803 + (73 * 313973) / 1679)) ∧
    (1 * (97 * 164415) = 97 * ((97 * 164415) / 291 + (97 * 164415) / 339 + (97 * 164415) / 485
      + (97 * 164415) / 565 + (97 * 164415) / 10961)) ∧
    (1 * (337 * 167831729) = 337 * ((337 * 167831729) / 377 + (337 * 167831729) / 4381
      + (337 * 167831729) / 17173 + (337 * 167831729) / 38309
      + (337 * 167831729) / 445177)) ∧
    (39 < 51 ∧ 51 < 65 ∧ 65 < 85 ∧ 85 < 221) ∧
    (87 < 111 ∧ 111 < 319 ∧ 319 < 407 ∧ 407 < 1073) ∧
    (123 < 183 ∧ 183 < 697 ∧ 697 < 1037 ∧ 1037 < 2501) ∧
    (187 < 253 ∧ 253 < 391 ∧ 391 < 803 ∧ 803 < 1679) ∧
    (291 < 339 ∧ 339 < 485 ∧ 485 < 565 ∧ 565 < 10961) ∧
    (377 < 4381 ∧ 4381 < 17173 ∧ 17173 < 38309 ∧ 38309 < 445177) ∧
    isSemiprimeD 39 ∧ isSemiprimeD 51 ∧ isSemiprimeD 65 ∧ isSemiprimeD 85 ∧
    isSemiprimeD 221 ∧ isSemiprimeD 87 ∧ isSemiprimeD 111 ∧ isSemiprimeD 319 ∧
    isSemiprimeD 407 ∧ isSemiprimeD 1073 ∧ isSemiprimeD 123 ∧ isSemiprimeD 183 ∧
    isSemiprimeD 697 ∧ isSemiprimeD 1037 ∧ isSemiprimeD 2501 ∧ isSemiprimeD 187 ∧
    isSemiprimeD 253 ∧ isSemiprimeD 391 ∧ isSemiprimeD 803 ∧ isSemiprimeD 1679 ∧
    isSemiprimeD 291 ∧ isSemiprimeD 339 ∧ isSemiprimeD 485 ∧ isSemiprimeD 565 ∧
    isSemiprimeD 10961 ∧ isSemiprimeD 377 ∧ isSemiprimeD 4381 ∧ isSemiprimeD 17173 ∧
    isSemiprimeD 38309 ∧ isSemiprimeD 445177 :=
  ⟨window_drop_sum, dropped_pair_window, dropped_pair_window5, W_alpha, W_beta,
    no_W_cell_two_odd, W_two_forces_even_window,
    rep_1_13_of_law, rep_1_37_of_law, rep_1_61_of_law, rep_1_73_of_law,
    rep_1_97_of_law, rep_1_337_of_law,
    rep_1_13, rep_1_37, rep_1_61, rep_1_73, rep_1_97, rep_1_337,
    rep_1_13_distinct, rep_1_37_distinct, rep_1_61_distinct, rep_1_73_distinct,
    rep_1_97_distinct, rep_1_337_distinct,
    semiprimeD_cert_39, semiprimeD_cert_51, semiprimeD_cert_65, semiprimeD_cert_85,
    semiprimeD_cert_221, semiprimeD_cert_87, semiprimeD_cert_111, semiprimeD_cert_319,
    semiprimeD_cert_407, semiprimeD_cert_1073, semiprimeD_cert_123, semiprimeD_cert_183,
    semiprimeD_cert_697, semiprimeD_cert_1037, semiprimeD_cert_2501, semiprimeD_cert_187,
    semiprimeD_cert_253, semiprimeD_cert_391, semiprimeD_cert_803, semiprimeD_cert_1679,
    semiprimeD_cert_291, semiprimeD_cert_339, semiprimeD_cert_485, semiprimeD_cert_565,
    semiprimeD_cert_10961, semiprimeD_cert_377, semiprimeD_cert_4381, semiprimeD_cert_17173,
    semiprimeD_cert_38309, semiprimeD_cert_445177⟩

/-! ## §7 Axiom receipts (CI-printed). -/

#print axioms dropped_pair_window
#print axioms W_alpha
#print axioms W_beta
#print axioms dropped_pair_window5
#print axioms no_W_cell_two_odd
#print axioms W_two_forces_even_window
#print axioms e306w_s110_board
#print axioms rep_1_13
#print axioms rep_1_337

end E306W
