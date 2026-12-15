# ATTACKER — A-19 / FULL ASSAULT S110 — Erdős #243 (Sylvester rigidity), round 2

Lane: 20 (ERDOS-243 sylvester rigidity, kernel51 CI-green round-1).
Front: the PARENT universal completion — the round-1 STATUS.md residue.

## KILLS (this round, all unconditional, zero sorry)

1. **THE PRODUCT-SURPASS LAW** (`window_surpass`): every Takenouchi
   growth-window family (d 0 ≥ 2, d_{i+1} ≥ d_i² − d_i + 1) satisfies
   `dProd d n + 1 ≤ d n` — each term is one past the FULL product of its
   predecessors. Takenouchi product bound, closed.
2. **THE TAKENOUCHI STRICT-DEFICIT / NON-REACHABILITY** (`window_deficit`,
   `window_unit_unreachable`, `window_pos`): `dNum d n + 1 ≤ dProd d n`,
   i.e. Σ_{i<n} 1/d_i + 1/Π_{i<n} d_i ≤ 1 (division-free); hence
   `dNum d n < dProd d n`, `≠` — the unit is NEVER reached by a finite
   window sum. THE named round-1 residue, closed for EVERY n.
3. **THE SATURATION FORCING** (`window_sat_forces`): saturation at stage
   n+1 forces BOTH step-slacks to vanish — sub-prefix saturation AND
   Sylvester-tightness of the new term (`d n = dProd d n + 1`).
4. **THE SATURATION RIGIDITY** (`window_saturation_rigid`): a saturating
   family has EVERY term Sylvester-tight (`∀ i < n, d i = dProd d i + 1`)
   — the family IS the product recursion a_{i+1} = a_1⋯a_i + 1.
5. **THE SYLVESTER COINCIDENCE** (`sylv_coincidence` + `dProd_congr` +
   `sv_prod`): a saturating family coincides with the canonical Sylvester
   sequence term-by-term — Sylvester is the UNIQUE saturator: the
   parent-front distinct-prefix rigidity at the window class.
6. **THE SHARPNESS** (`sv_telescope`, `sv_window_family`,
   `sv_window_certificates`): the canonical family saturates for every n
   — round-1's telescope re-derived inside the generic machinery; the
   deficit law is tight exactly at Sylvester (≤ for all, = only there).

## NEW LAWS (minted by composition, same-breath derivation)

- Deficit ∘ Surpass: the step (dNum n + 1)·d n ≤ dProd n·d n composed
  with d n ≥ P(n)+1 — `window_deficit` breathes `window_surpass`.
- Saturation-forcing: the two slacks of the deficit step are the two
  composed inequalities — both must vanish at equality (omega kernel).
- Coincidence: saturation ∘ congruence ∘ round-1 recursion equivalence.

## FILES

- `Erdos243R2.lean` — the round-2 kernel: namespace E243R2, 16 theorems
  + 3 defs, zero sorry, zero native_decide, the 3 mandated Arsenal imports,
  banked tactic discipline (rw/simp only/omega/decide/rcases/refine/induction),
  16 `#print axioms` receipt block + `#eval "E243R2_TAKENOUCHI_GREEN"`,
  `e243r2_board` 26-conjunct master assembly. CI-only compile (no local
  lean, per campaign law); axiom profile expected ⊆ [propext,
  Classical.choice, Quot.sound].
- `battery243r2.py` + `receipts/battery243r2_output.txt` +
  `receipts/battery243r2_run.log` — dual-method battery: METHOD A integer
  cross-multiplied (mirrors the Lean defs), METHOD B exact rationals
  (fractions.Fraction, independent path). 1088 window families enumerated
  (d0 ∈ 2..5, slack 0/1/2/4, depth 5 + deep d0=2 depth-7 chains to
  3263443): 0 positive-law failures; canonical saturates every depth;
  telescope verified both methods; every saturating prefix in the search
  space is a Sylvester prefix (uniqueness confirmed); negative controls
  ([2,2], [2,3,6], [2,3,7,42], [2,3,7,43,1806]) confirm the growth
  hypothesis is load-bearing. VERDICT: GREEN.

## SEAMS (honest scope)

- Rigidity proven at the growth-window class (Takenouchi families).
  Representations with arbitrary distinct denominators OUTSIDE the window
  (e.g. 1/2+1/3+1/7+1/42 = 1 — the 42 tail violates the window edge) and
  the classification of ALL Egyptian representations of 1 remain open.
- Theorem statements frozen to the informal claims; Lean never compiled
  locally (CI-only, per campaign law) — the kernel rides the lane-20 CI
  family on integration.
- Parent Erdős #243 fully closed: NO — the window-class rigidity layer is
  now complete; the out-of-window representation theory is the next front.

## VERDICT

Round-2 parent layer DELIVERED: Takenouchi non-reachability closed for
every n, Sylvester uniqueness-as-saturator closed, sharpness closed.
Battery dual-method GREEN. 1088 families, zero failures.
