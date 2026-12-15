# DOUBTER — B-13 — ERDŐS #282 — FULL-ASSAULT-S110 — AUDIT OF WAVE-1 (A-13)

ROLE: adversarial auditor of the termination-ratchet layer
(TerminationLayer282.lean, battery282_S110.py, receipts). Boss's maths only;
independent re-implementation; every file read once; ≤30 tool calls.

## VERDICT

**[GREEN — after one RED crack found and repaired].**
The 13-theorem Lean layer is mathematically sound and statement-faithful
(re-derived by hand, see §4); the battery is honest in its per-step law
checking; the receipts were genuinely machine-generated. One real crack in
L7 **bookkeeping** (dead gate ⇒ misleading counts in receipts, L7 receipts,
and ATTACKER.md) — repaired in place, artifacts regenerated, all laws then
re-verified independently. The underlying laws were never false.

## 1. INDEPENDENT RE-RUN (battery vs receipts)

`python3 battery282_S110.py` → exit 0, 0 anomalies, receipts
**byte-identical** to the deposited artifact (md5
`5f90b55ecb79d68cf3e4c492e3021e0b`), 420/420 runs terminated, 1756 steps
law-checked. PASS.

## 2. CRACK HUNT — all attacks on the ratchet family failed to break any law

Independent method (zero reuse of battery logic): selector pinned by its
**defining property** (odd ∧ cover `den ≤ num·n` ∧ minimality `num·(n−2) < den`
— this pins n uniquely), slow-scan cross-check; simulation on auto-reduced
pairs; L9 via exact `Fraction`; laws at every step.

- **Census q odd 3..201, all 10100 runs** (beyond the banked band): 0
  anomalies; every run terminated; every law (L1, L2, L2', L3, L3', L3",
  L5, L7, L8, L9, L10) holds at every step. Deepest: 19 steps at 5/139.
  Structure verified on every run: 1-prefix (strict descent, L5 live in
  crafted runs, e.g. 26/9 → [1,1,3,3,5,45]) ⊕ ≤ two 3s ⊕ strictly
  increasing odd tail ≥ 5.
- **Band q ≤ 41 recount** matches the battery receipts exactly: L1=L2=L8=L9
  =1756, L2o 983, L2e 773, L3=L3i 923, L3f 157, L5 0; dual-method
  (doubter's own raw-vs-reduced code) 420/420 identical selector sequences;
  raw-numerator-1 steps = 74 = battery's L10. (L10 reduced-pair count 406
  vs raw 74: representative-dependent instantiations of the *universal*
  theorem — both valid.)
- **L7 crafted attack**: exhaustive two-3-state sweep, odd q ≤ 1499 —
  187,250 two-3 states: 187,000 fire (third selector ALWAYS ≥ 5), 250
  vacuous (terminate exactly at the second 3). Algebraic sweep, odd q ≤ 9999
  — 8,330,000 states: third selector 3 needs `9q ≤ 3p''` ⟺ `q ≤ p`
  (absurd for a 3-state, which is proper); third selector 1 needs `p'' ≥ 9q`
  ⟺ `3p ≥ 5q` (absurd). **A third 3 is impossible** — independent hand
  proof: from a 3-state (p,q): p' = 3p−q, p'' = 9p−6q, q'' = 9q; selector 3
  at (p'',q'') requires 9q ≤ 3p'' ⟺ 27q ≤ 27p ⟺ q ≤ p, contradicting
  p < q (every 3-state is proper).
- **Ratchet hand re-proof (L3)**: minimality gives p(n−2) < q; then
  p'(n−2) = pn(n−2) − q(n−2) < qn − q(n−2) = 2q; scale by n:
  p'(n−2)n < 2qn ≤ 2·(p'·n') (cover of n'); cancel p' > 0:
  n(n−2) < 2n'. L3' from 3n ≤ n(n−2) < 2n'; L3" from 15 < 2n' ∧ n' odd;
  L2 from pn−q ≡ p−q+2k ≡ p+1 (mod 2); L1, L5, L8, L9, L10 all
  re-derived. All hold universally.
- **Fuzz**: 20,000 random states (odd q ≤ 2·10⁶, p ≤ 10⁶): all one-step
  laws + L3-family lookahead (6726 firings) + L7 two-3 lookahead (2461
  firings) PASS.
- **Spot large q** (251…2003, ~44 runs incl. 5/2003 with a 701-digit
  selector): all terminated, laws per step. No counterexample anywhere.

## 3. THE RED CRACK (found, repaired)

- `battery282_S110.py` L7 aggregate gate `seq[1][1]*3 − seq[1][2]*3 > 0`
  computes 3(p₁−q₁) > 0 with q₁ = 3q₀; for every proper fraction p₁ < q₁,
  so the gate is **always false — dead code**. Receipts honestly printed
  `L7: 0` (the aggregate never fired) while the law actually fires 133× in
  the band. (The per-step guard "no three consecutive 3s" *was* live, so
  the census data itself was law-checked — only the aggregate bookkeeping
  died.)
- `L7_receipts282_S110.txt` (original) was self-contradictory: claimed
  "firing runs: 0 / vacuous (terminated exactly at the second 3): 140"
  while its own listed data contains runs with 4–10 selectors
  (4/5=[3,3,9,45], 38/39 with 14 selectors, …).
- `ATTACKER.md` misreported the same data the other way ("6 FIRE / 134
  vacuous"). Truth: **133 firing / 7 vacuous** (2/3, 6/9, 10/15, 14/21,
  18/27, 22/33, 26/39 — i.e. 2/3 scaled).

## 4. LEAN AUDIT (TerminationLayer282.lean, 343 lines)

- Smuggle scan (rg): **zero** `sorry`/`admit`/`native_decide`/`axiom`/
  `unsafe`/`#eval` (only the header phrase "zero `sorry`"). Kernel 28
  (`problem282-odd-greedy/Erdos282.lean`) present in the Arsenal repo.
- 13 theorems present: overshoot_law, parity_law, parity_bound_odd,
  parity_bound_even, nextQ_odd, step_identity, ratchet_law,
  ratchet_increase, five_ladder, one_law, threes_law, unit_law,
  unit_terminates. All statements **faithful** to the frozen informal laws
  (ℕ truncated-sub trivialities aside). L7's selection-fact hypothesis
  package is honest: `cover ∧ p<q` characterizes selector = 3 exactly;
  `hstep1/hstep2` match nextP/nextQ; the conclusion concerns
  leastOdd(p'', 9q) = the true two-step state. The bridge lemmas
  (leastOdd_cover / leastOdd_min with m=1) are two-liners.
- Proof skeletons re-derived by hand: L3's three-stage chain
  (contraction → scale → cover → cancel) is sound; the `omega`
  atom-abstraction over nonlinear products is real and load-bearing but
  every atom relation is linear and the `hdef : … := rfl` bridge in
  `leastOdd_min` correctly links the `Nat.find` atom to the `leastOdd`
  atom. No local compile attempted (campaign law) — CI-bound as declared.

## 5. REPAIRS EXECUTED

1. `battery282_S110.py`: dead L7 aggregate gate replaced by
   `len(seq) >= 3` continuation semantics (+ in-code repair note).
2. `receipts282_S110.txt` regenerated: **only** the L7 line changed
   (0 → 133); all other 30+ lines byte-identical (diff-verified).
3. `L7_receipts282_S110.txt` regenerated honestly (133 firing, all third
   selectors ≥ 5; 7 vacuous; exhaustive + algebraic sweep results).
4. `ATTACKER.md` corrected (133/7, seam note, audit paragraph).
5. New doubter artifacts: `doubter282_B13.py`,
   `doubter_receipts282_B13.txt`. Originals backed up in /tmp
   (`receipts_orig.txt`, `L7_receipts_orig.txt`).

## 6. HARDENING NOTES (next wave)

- The **structure theorem** (1-phase ⊕ ≤ two 3s ⊕ strictly increasing ≥ 5
  tail) is now machine-enforced per run by the doubter — bank it in Lean as
  the next layer; termination ≡ finiteness of the ≥ 5-tail (still OPEN,
  honestly not claimed; census 3..201 all terminate).
- Unit-test law counters: a single `assert agg["L7"] > 0` would have caught
  the dead gate instantly. Add band-invariant assertions (L1=1756, L3=923,
  …) so receipt drift self-detects.
- Document L10's representative dependence (raw 74 vs reduced 406 in band)
  — both are valid instantiations of the universal theorem.
- CI seam list is honest (Nat.find idiom, atom-level omega, push_cast/
  field_simp chain); the `hdef := rfl` atom bridge is the most fragile link
  — keep it explicit.

## FILES

- audited: TerminationLayer282.lean (md5 05613a3c5ef3dfe63efa745b3270394d),
  battery282_S110.py, receipts282_S110.txt, L7_receipts282_S110.txt,
  ATTACKER.md
- repaired: battery282_S110.py, receipts282_S110.txt,
  L7_receipts282_S110.txt, ATTACKER.md
- added: doubter282_B13.py, doubter_receipts282_B13.txt, DOUBTER.md
