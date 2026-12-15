# STRATEGIST — S-19 / FULL ASSAULT S110 — Erdős #243 (Sylvester rigidity), round 3 route map

Role: cold-frame route architect. Inputs consumed: ATTACKER.md, DOUBTER.md,
Erdos243R2.lean (problem dir), kernel 51 = Arsenal/problem243-sylvester/Erdos243.lean
(round-1, CI-green), adjacent Arsenal: problem124-begl96/Erdos124.lean (kernel 52),
problem282-odd-greedy/Erdos282.lean, problem291-harmonic-gcd/Erdos291.lean,
problem306-semiprime-egyptian/Erdos306.lean.

## 1. THE ACTUAL TRUTH (one line)

The window engine is a two-slack composition (window_surpass ∘ window_deficit);
the instant the growth edge d_{k+1} ≥ d_k² − d_k + 1 fails, the tail CONSUMES the
surpass slack (1/d_{k+1} ≥ 1/P(k), equality at 42 = P(3)) and lands the unit —
so out-of-window classification is not a window problem at all: it is the
representation theory of the greedy remainder 1/P(k) (kernel51 sylv_telescope:
Σ_{i<k} 1/sylv(i) = 1 − 1/P(k)), the lcm-divisor / pseudoperfect world where
slack forcing has zero grip.

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE 1 — GREEDY-DEVIATION FORCING (Farey-window engine)

(a) Mechanism: run kernel51's `greedy_window` (the Farey/ceiling forcing law)
step-by-step along an arbitrary sorted distinct representation of 1. Greedy on 1
never terminates (it IS the Sylvester chain), so every finite representation has
a FIRST deviation index j from greedy; re-instantiate the two-slack law
(E243R2 `window_deficit`) outside the window with reversed slack and classify
the deviation profile (d_j vs sylv(j), residual gap).

(b) Arsenal routed through: kernel51 — greedy_window, sylv_window,
sylv_forced_terminal, forced_terminal_42/6; Erdos243R2 — window_surpass,
window_deficit, window_unit_unreachable, window_sat_forces.

(c) First concrete lemma: `first_deviation_undershoot` — if 1 = Σ_{i<m} 1/d_i
(d strictly sorted, d_0 ≥ 2) and j is the least index with d_j ≠ sylv(j), then
d_j > sylv(j) and 0 < 1 − Σ_{i≤j} 1/d_i < 1/P(j) (division-free cross-multiplied
form via sylvNum/dProd).

(d) Kill condition: the profile must yield a LAW. Dead if unit-representation
families exist with jointly arbitrary (deviation index, residual gap) — profile
= noise, no classification theorem exists on this mechanism.

### ROUTE 2 — TAIL-REDUCTION + SPLIT-CLOSURE (telescope + divisibility engine)

(a) Mechanism: by kernel51 `sylv_telescope`, EVERY representation whose prefix
is the Sylvester greedy prefix of length k has tail = an exact representation of
1/P(k); the split identity 1/n = 1/(n+1) + 1/(n(n+1)) then generates the
canonical infinite tail family (split-closure of the greedy remainder).

(b) Arsenal routed through: kernel51 — sylv_telescope, sylv_prod_succ,
sylv_forced_terminal; Erdos243R2 — sv_telescope, dProd_congr, sylv_coincidence;
Erdos124 (kernel 52) — split_all / unit_split_decided / S347_closed_mul (the
tail stratification interface).

(c) First concrete lemma: `e243_prefix_reduction` — 1 = Σ_{i<k} 1/sylv(i) +
Σ_j 1/e_j ⟺ Σ_j 1/e_j = 1/P(k) (division-free via sylvNum), together with
`e243_split` (1/n = 1/(n+1) + 1/(n(n+1)): d1·d2 = n·d2 + n·d1, omega) and the
k=3 certificate 1/42 = 1/43 + 1/1806 (77658 = 75852 + 1806, decide) — uniting
the DOUBTER witnesses [2,3,7,42] and [2,3,7,43,1806] in ONE law; the iterated
split chain yields [2,3,7,43,1807,3263442]; [2,3,6] is the k=2 tail (1/P(2) = 1/6).

(d) Kill condition: split-closure must COVER the greedy-prefix tails. Already
pre-triggered by hand: 1/6 = 1/10 + 1/15 and 1/6 = 1/9 + 1/18 are NOT
split-chain generated — split-closure is a PROPER canonical subfamily. Route
survives only as: prefix-reduction law + canonical-family generation +
Erdos124-S347 stratification of the residual tail space; full tail
classification exits to Route 3.

### ROUTE 3 — LCM-DIVISOR / PSEUDOPERFECT STRATIFICATION (divisor-sum engine)

(a) Mechanism: cross-multiply Σ 1/d_i = 1 by L = lcm(d_i): Σ L/d_i = L — unit
representations ARE divisor-subset sums of pseudoperfect numbers; stratify the
out-of-window space by denominator arithmetic class (odd-only: Erdos282
odd-greedy closure; semiprime-only: Erdos306; 3-smooth: Erdos124 inS347).

(b) Arsenal routed through: Erdos291 — lcmd, e291_lcmd_mul_gcd,
e291_dvd_lcmd_left/right, e291_LN_dvd; Erdos282 — erdos282_odd_closure,
greedyN_spec, erdos282_representation/TerminateIn; Erdos306 — isSemiprime,
semiprime_cert_*; Erdos124 — inS347/S347 closure.

(c) First concrete lemma: `e243_lcm_pseudoperfect_bridge` — Σ_{i<m} 1/d_i = 1
(cross-multiplied) ⟺ ∃ L ≠ 0, (∀ i, d_i ∣ L) ∧ Σ_{i<m} L/d_i = L with L/d_i
distinct proper divisors — L is pseudoperfect; corollary: every unit
representation's lcm is pseudoperfect, so out-of-window classification IS the
pseudoperfect divisor-subset problem.

(d) Kill condition: FULL classification dies at Sierpiński's open pseudoperfect
problem — the bridge is terminal and yields no further law; route survives only
as class-level stratification theorems. Kill it if the class laws reduce to
Erdos291/282 glue with no #243-specific content.

## 3. THE RECOMMENDED FIRST STRIKE — ROUTE 2

Why: (1) the only route whose first lemma explains 4/4 DOUBTER-witnessed
out-of-window unit representations ([2,3,6], [2,3,7,42], [2,3,7,43,1806],
[2,3,7,43,1807,3263442]; the seed edge [1,2] is the d0-boundary, kernel51's
two_term_one territory) by ONE mechanism; (2) it rides three CI-green kernels
directly (kernel51 telescope/forced-terminal, E243R2 sv_telescope, Erdos124
split law) — maximal Arsenal reuse, zero new machinery, all glue classical;
(3) Routes 1 and 3 are self-degrading by their own kill conditions (profile
noise; Sierpiński openness), while Route 2's kill condition is
BATTERY-TESTABLE this round.

Exact next action: mint `Erdos243R3.lean` in this dir (namespace E243R3,
campaign discipline: the 3 mandated Arsenal imports, rw/simp only/omega/decide/
rcases/refine/induction, zero sorry, #print axioms receipt block, board
`e243r3_board`, #eval "E243R3_SPLIT_GREEN", CI lane-20) with the theorem ladder:

1. `e243_split (n ≥ 1)`: division-free split identity —
   (n+1)·(n·(n+1)) = n·(n·(n+1)) + n·(n+1) (Nat.mul_comm + omega).
2. `e243_witness_42`: 1/42 = 1/43 + 1/1806 division-free —
   43·1806 = 42·1806 + 42·43 (decide: 77658 = 77658).
3. `e243_split_chain_sat`: the m-fold iterated split of 1/P(k) is exact
   (induction on m along the chain, E243R2-style defs copied in-namespace).
4. `e243_prefix_reduction (k)`: Sylvester-prefix unit representations ⟺ tail
   sums to 1/P(k) — via the telescope (re-proved in-namespace per R2 pattern).
5. `e243r3_board` + receipts; battery extension in battery243r2.py: enumerate
   the split-closure chains (dual method, exact Fraction) AND the kill-test
   census of ALL representations of 1/6 and 1/42 with denominators ≤ 5000
   (expect non-split tails: [10,15], [9,18], [8,24], [12,15,20,30?]-class) —
   the honest scope line for round 4: split-closure is canonical subfamily,
   tail census feeds the Erdos124-S347 stratification interface.

— STRATEGIST S-19, C-19. Budget honored: 16 tool calls.
