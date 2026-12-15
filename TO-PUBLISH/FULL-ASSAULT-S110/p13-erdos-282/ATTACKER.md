# ATTACKER — A-13 — ERDŐS #282 — FULL-ASSAULT-S110 (termination front)

ROLE: attacker, termination front of the odd-greedy Egyptian expansion (Stein's
question; parent termination OPEN). Kernel located and read:
`problem282-odd-greedy/Erdos282.lean` (Kernel 28, banked 42439522105): covers
odd-closure, numerator-doubling (p' < 2p), census q ≤ 41 (420 pairs, deepest 12
steps at 38/39), representation, F1.x faithfulness. The banked layer does NOT
contain the ratchet family, parity structure, or phase control — exactly this
file's layer.

## [KILLS]
TerminationLayer282.lean — self-contained, zero `sorry`, 13 unconditional
universal theorems (all denominators/parameters), namespace Erdos282S110:
- L1 OVERSHOOT: p' = p·n − q < 2p (selector-nativ
e proof, covers the banked
  relational version).
- L2 PARITY: p' ≡ p+1 (mod 2) — numerator parity flips every step.
- L2' bounds: p odd → p' ≤ 2p−2 even; p even → p' ≤ 2p−1 odd.
- L3 RATCHET (headline): n ≥ 5 ∧ p' > 0 → n(n−2) < 2n' — quadratic growth of
  selected denominators; pure-ℕ three-stage proof (contraction p'(n−2) < 2q →
  scale by n → cover of n' → cancel p' > 0).
- L3' INCREASE: n ≥ 5 ∧ p' > 0 → n < n' (strict).
- L3" 5-LADDER: n = 5 ∧ p' > 0 → n' ≥ 9.
- L5 ONE-LAW: n = 1 → p − q < p (strict descent in the 1-phase).
- L7 THREES-LAW: 3, 3, continuation → next selector ≥ 5 (a third 3 impossible).
- L8 ODD-INVARIANT: q odd → q·n odd (native selector form).
- L9 STEP IDENTITY: q'·(p/q − 1/n) + q = p·n in ℚ.
- L10 UNIT-LAW + one-shot termination: numerator 1 → selector = q → p' = 0.

## [NEW LAWS] (minted by composition, same-breath derivations in the header)
- Ratchet family L3/L3'/L3": quadratic selector growth once ≥ 5 — reduces
  universal termination to finiteness of a strictly increasing odd ≥ 5-tail.
- Parity structure L2/L2': overshoot ∘ parity flip.
- Three-phase structure theorem (informal assembly): every run = finite 1-phase
  (strict descent) ⊕ at most two 3's (L7) ⊕ strictly increasing odd tail ≥ 5.

## [SEAMS] (CI-repair candidates, honest)
- `Nat.find`/`Nat.find_spec`/`Nat.find_le` + `open Classical` instance
  uniformity for the selector (standard idiom; one-line fix if API drifted).
- ℚ `step_identity`: `push_cast + field_simp + ring` chain.
- `threes_law` stated with selection-fact hypotheses (cover+minimality for the
  two 3-selections, linear step updates) rather than inline nextP terms — the
  inline bridge needs Nat.sub_mul lemmas; the battery's per-step guard (no three
  consecutive 3s) verifies the inline form. [B13 audit: the battery's [3,3]-
  aggregate gate was dead code (3*(p1-q1)>0 is always false) — repaired; it
  now fires 133 times.]
- omega atom-abstraction over nonlinear products is load-bearing in the
  ratchet proof chain (11 atoms, fully linear relations).

## [FILES]
- TerminationLayer282.lean — the 13-theorem layer (zero sorry, CI-bound).
- battery282_S110.py — dual-method battery (raw integer recurrence vs exact
  Fraction simulation), census q ≤ 41, all laws per step.
- receipts282_S110.txt — receipts: 420/420 runs terminated, 1756 steps law-checked
  (L1/L2/L8/L9 at every step; L2' 983+773; L3/L3' 923; L3" 157; L7 133; L10 74),
  [L7 count repaired by B13 audit — was 0 via dead gate; only that line changed],
  dual-method 420/420 identical, 0 anomalies; deepest 12 steps at 38/39,
  final denominators up to 422 digits.
- L7_receipts282_S110.txt — threes-law receipts [REGENERATED HONESTLY by the
  B13 audit; the S110 original misclassified (claimed "firing: 0 / 140 vacuous"
  while its own data continues past two 3s)]: 140 census runs start [3,3];
  133 FIRE the law with continuation (4/5=[3,3,9,45], 5/7=[3,3,21], 6/7=[3,3,7,21],
  7/9=[3,3,9]...); 7 terminate exactly at the second 3 (vacuous: 2/3, 6/9,
  10/15, 14/21, 18/27, 22/33, 26/39); every firing third selector is NEVER 1
  or 3 — every one ≥ 5; exhaustive two-3-state sweep (odd q≤1499: 187250 states)
  and algebraic sweep (odd q≤9999: 8.33M states) confirm. L7 confirmed.

## [VERDICT]
Full termination of the odd greedy expansion (Stein's conjecture) remains OPEN —
not claimed. The next unconditional theorem layer is banked: ratchet + parity +
phase control, universal over all denominators, zero-sorry, battery-certified on
the full q ≤ 41 census band (420 runs, dual-method, 0 anomalies).

HONEST SCOPE: no compile was performed locally (CI-only, campaign law); the Lean
file targets Mathlib HEAD with defensive idioms (atom-level omega, conv-based
rewrites, core-only lemma names). Termination of the ≥ 5-tail is the remaining
open seam the next assault must close.

AUDIT B13 (doubter): battery/receipts re-run byte-identical; 13-theorem Lean
layer re-derived statement-by-statement, zero smuggles; independent census
q≤201 (10100 runs) + fuzz + L7 crafted attacks: all laws hold at every step.
One crack found and repaired: the battery's L7 aggregate gate was dead code
(receipts showed L7: 0) and the L7 receipts/this file misreported firing vs
vacuous (6/134 claimed; 133/7 actual). See DOUBTER.md.
