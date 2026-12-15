# STRATEGIST REPORT — FULL-ASSAULT-S110 / p09-erdos-289 (C-09, cold-frame route architect)

Target: Erdős #289, the k=2 equal-tower seam — the odd terminal equation
`q1·P2 + q2·P1 = 2^t·(P1·P2)` (T10 `Erdos289Seam.lean`, 6933 at-crest pairs
pass the 2-shadow and die at odd cells ≤ 41; the equation itself open). Inputs
read: ATTACKER.md, DOUBTER.md, `Erdos289Seam.lean`, `battery289seam.py` +
output, lane-289-tower bank (`COMPLETE_PROOF_K2.md`, `STATUS_K2.md`),
`problem289-intervals/Erdos289.lean` (Kernel 64), Arsenal (`ErdosTernary2.Basic`,
CardinalWorlds). Two fresh verifications run this session (python3, exact
big-int / Fractions): `strategist289_probe.py` → `strategist289_probe_output.txt`
(dyadic census + coupling check) and `strategist289_probe2_output.txt`
(extinction certificates). Both recorded below.

## 1. THE ACTUAL TRUTH (one line)

The odd terminal equation stands because it is EXACTLY the statement that BOTH
windows are dyadic-harmonic — `P1 ∣ q1` and `P2 ∣ q2`, i.e. the odd denominator
parts cancel inside each window separately, `σ(Wi) = ri/2^t` with `ri` odd —
with a common scale t and complementary numerators `r1 + r2 = 2^t`: the 2-adic
spine is fully spent (the crest pins `v2(Q) = t`, the 2-shadow passes), and the
residue is a pure SINGLE-WINDOW odd-prime support question that no banked law
answers — whether ANY window `[a,c]` with `a ≥ 2`, `|W| ≥ 2` has dyadic
harmonic sum at all.

Derivation (p-adic case-split on the carriers, odd prime p, `a = v_p(P1)`,
`b = v_p(P2)`, `c = v_p(q1)`, `d = v_p(q2)`): `v_p(q1P2 + q2P1) = a + b` forces
`c ≥ a ∧ d ≥ b` in every live case (equality on one side, or unit
non-cancellation) — hence `P1 ∣ q1 ∧ P2 ∣ q2`; conversely `q1/P1 + q2/P2 = 2^t`
with both integer is the equation itself. Verified synthetically 2000/2000
this session; consistent with the anchor (`[2,3]`: `P1 = 3 ∤ q1 = 5`, `σ = 5/6`
non-dyadic, and the pair dies at cell m = 3).

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE-1 — THE COUPLING-TO-EXTINCTION CHAIN (odd-prime support axis; the full kill in hand)

* **(a) Mechanism.** Reduce the two-window equation to one-window dyadicity,
  then extinguish the dyadic class entirely: (1) coupling — the equation forces
  `P1 ∣ q1 ∧ P2 ∣ q2` (the case-split above), so `σ(Wi) = ri/2^t`; (2)
  unique-divisor paving — an odd prime p dividing EXACTLY ONE element n of a
  window W forces `v_p(σ(W)) = −v_p(n) < 0` (mod-p argument on
  `Σ W!/n`, the banked Lemma-3/T9 shape), killing dyadicity; (3) top-half
  placement — if `a ≤ c/2` then `c ≥ 4` and Bertrand puts an odd prime in
  `(c/2, c) ⊆ W`, unique in W (its double exceeds c): dead; (4) spacing — in the
  top-half branch (`a ≥ ℓ`), any odd prime of any element needs a second
  multiple within span `ℓ − 1`, so all covered primes are `≤ ℓ − 1`; (5)
  Sylvester — the product of `ℓ` consecutive integers each exceeding `ℓ` has a
  prime `> ℓ`, which is then unique in W (spacing); the borderline `a = ℓ`
  runs Sylvester on the last `ℓ − 1` elements. Net: NO window `a ≥ 2`,
  `|W| ≥ 2` is dyadic — the equation's carrier class is empty.
* **(b) Arsenal routed.** `Erdos289Seam` (T10: `e289s_odd_equation`,
  `e289s_twin_split`, `e289s_classification` — the reduction's input),
  `Erdos289Descent` (T8 equal-tower forcing — the necessity gate),
  `Erdos289Paving` (T9 prime kit / paving cell — the unique-divisor screen's
  native home), `Erdos289Tower` (T7 tower/champion laws),
  `ErdosTernary2.Basic` (glue); classical glue: Bertrand's postulate +
  Sylvester's theorem (elementary binomial-coefficient Nat proofs, importable
  or self-contained).
* **(c) First concrete lemma.** `e289d_coupling`: the odd equation's RHS
  `q1·P2 + q2·P1 = 2^t·(P1·P2)` implies `P1 ∣ q1 ∧ P2 ∣ q2` — pure min/max
  valuation case algebra in the E289S kit idiom (no Mathlib); same-breath
  companion `e289d_unique_divisor`: odd p unique in W ⟹ `v_p(σ(W)) = −v_p(n)`.
* **(d) Kill condition.** `e289d_dyadic_extinction`: no window `a ≥ 2`,
  `c ≥ a + 1` has dyadic σ ⟹ composed with T8 forcing + T10 odd equation ⟹
  **THE k=2 EQUAL-TOWER KILL, unconditional, all parameters** (with the banked
  T7/T8 kills this closes the entire k=2 front). Session receipts: dyadic
  census at `c ≤ 240`: class = singletons `[2^k]` and `[1,2]` ONLY (0 windows
  with `a ≥ 2, |W| ≥ 2`); certificate census: all 28441 windows carry a
  unique-divisor odd prime (0 paving-clean survivors); branch split 14161
  Bertrand-half / 14280 top-half — matching the theory's two branches exactly.

### ROUTE-2 — THE COMPLEMENTARITY MAGNITUDE CAP (Archimedean axis; the Crown route)

* **(a) Mechanism.** Grant dyadic windows exist; the twin condition then
  demands the SAME t with `r1 + r2 = 2^t` while the windows are
  Archimedeanally separated (gap-shadow: `x = n1 + 2^t`, `y = n2 − 2^t ≥ 2^{t+1}`
  inside the gap; summits `2^t·u_i` with `u2 ≥ u1 + 2`). The crown holesum
  cap/drain/topfree boxes squeeze `σ(Wi) = ri/2^t` against window position and
  length so the two odd numerators cannot complement — an inequality-system
  empty-box contradiction, zero prime-support input.
* **(b) Arsenal routed.** `Erdos289Crown` (holesum cap/drain/topfree),
  `Erdos289Descent` (gap-shadow, merged-tower), `Erdos289Tower` (champion
  bounds on t), `Erdos289Seam` (crest/r-profile as input).
* **(c) First concrete lemma.** `e289c_complement_box`: a dyadic twin at common
  t satisfies two-sided bounds `lo(ℓi, a, c) ≤ ri/2^t ≤ hi(...)` from the crown
  laws with `r1 + r2 = 2^t` — a two-window inequality system to render
  inconsistent.
* **(d) Kill condition.** An explicit empty box (e.g. every top-half dyadic
  window at scale t has `σ > 1/2 + ε`, so two of them overshoot 1). Genuinely
  independent belt: works even if extinction resists; dies trivially if the
  dyadic class is empty (nothing to box — ROUTE-1 already won).

### ROUTE-3 — THE CONSTRUCTIVE CELL-LANE ASCENT (decidability axis; the certificate cascade)

* **(a) Mechanism.** Keep the T10 mod-m lane but split it per window (the
  coupling makes the screens separable): each window dies at its OWN
  unique-divisor odd prime p — a constructive, computable certificate. The
  ascent turns the unbounded screen lane into a constructive existence lemma
  per structured window class (`a ≤ c/2` band via explicit prime tables;
  `a ≥ ℓ` band via binomial-coefficient descent) — no Bertrand/Sylvester
  existence theorem as a global law, the prime is exhibited.
* **(b) Arsenal routed.** `Erdos289Paving` (paving cell, doubling laws),
  `Erdos289Seam` (`e289s_mod_lane` / `e289s_mod_screen` — the screen
  statements), `battery289seam.py` kill spectrum (6933 at-crest pairs, cells
  ≤ 41 — the certificate census structure), the decide-anchor idiom
  (`e289s_board` style).
* **(c) First concrete lemma.** `e289p_constructive_cell`: a fuel-constructive
  function returning the unique-divisor odd prime for each structured window
  class, with the catch (`v_p(Q) = 0 < v_p(target)`) delivered through
  `e289s_mod_screen`.
* **(d) Kill condition.** Constructive cell existence for ALL parameters ⟹
  extinction without the classical existence theorems; degrades to bounded
  receipts if any infinite class resists a closed-form certificate — then it
  feeds, never closes. The 6933-pair spectrum (kills spread over 12 cells) is
  this route's own receipt: no single cell kills all pairs, exactly why the
  constructive ∃-form (per-window prime) is mandatory.

## 3. THE RECOMMENDED FIRST STRIKE — ROUTE-1

**Why.** (i) The reduction is complete and in hand THIS SESSION: odd equation
⟺ both-windows-dyadic + complementarity (synthetic 2000/2000; the census is
consistent with the anchor and the at-crest kill spectrum). (ii) Of the four
extinction lemmas, two are banked in shape (unique-divisor paving = the
Lemma-3/T9 mod-p argument; top-half placement = the banked Bertrand placement
of Theorem 6.5) and two are classical glue of the standard kind (Bertrand,
Sylvester — elementary binomial-coefficient Nat proofs). (iii) The empirical
base is TOTAL: the class the law must annihilate is exactly empty at
`c ≤ 240` (0 dyadic windows `a ≥ 2, |W| ≥ 2`; 28441/28441 windows carry a
unique-divisor odd prime). (iv) It closes the named campaign target: the whole
k=2 front, unconditional. ROUTE-2 is the fallback if extinction resists
formalization; ROUTE-3 is the certificate spine that de-risks the Lean minting
of ROUTE-1's two classical glue laws.

**Exact next action.** Mint `Erdos289Dyadic.lean` (T11, MODULE-FORGE,
namespace `E289D`, core-Nat, zero sorry) in the problem directory, in this
order: (1) `e289d_unique_divisor` (fuel induction on the window, T9-kit
style); (2) `e289d_coupling` (valuation case-split on `e289s_odd_equation`'s
carriers, E289S-kit idiom); (3) `e289d_dyadic_of_witness` (T8 forcing + T10
equation + coupling ⟹ both `σ(Wi) = ri/2^t`); (4) `e289d_extinction` (Bertrand
+ Sylvester as import-free Nat proofs or named-classical-glue hypotheses ⟹ no
window `a ≥ 2, |W| ≥ 2` is dyadic); (5) `e289d_k2_equal_tower_kill` (the
composition: ¬∃ gapped equal-tower pair with `σ1 + σ2 = 1`), plus the
`#print axioms` block, decide anchors for the seam pair, and battery mirror
extension (dyadic census + certificate census as new battery parts); then wire
beside the Paving/Crown kernels in kills.yml — after DOUBTER nits 1–3 (drop
the unused CardinalWorlds imports, fix the header wording, fix the theorem
count). Doubter audit of the new kernel closes the round.
