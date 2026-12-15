# STRATEGIST REPORT — FULL-ASSAULT-S110 / p04-erdos-406 (C-04, cold-frame route architect)

Target: Erdős #406 — the universal cap/growth front. Inputs read: ATTACKER.md
(D1–D6 landed, 56/120 window kills, K₀ = 251 collision), DOUBTER.md (GREEN,
all laws re-verified), DeficitWindow406.lean, CapLaw406.lean (Kernel 68),
caplaw/MANIFEST.md, MahlerStream406.lean (S096 socket),
rider_stream406_output.txt (S095 six-stream receipt). Two fresh verifications
run this session (python3, exact big-int): the exact top-room law and the
stream-limit digit periodicity scan — both recorded below.

## 1. THE ACTUAL TRUTH (one line)

The cap stands because every banked law is **axis-local**: the Archimedean
laws pin *ratios* (the top room), the period/rung laws (P1–P3) die at depth
`2 + log₂ M`, the stream laws pin *3-adic residues* — while the rider's
2-adic collision depth `1.58·M` lives in **none of these regimes**: no law
converts "M+1 terms spread over 2^t classes" into a depth bound, and that
conversion is precisely anti-concentration — the missing law is a bound on
the **global collision depth as a function of support length**.

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE-1 — THE TOP-ROOM SIEVE (Archimedean axis; exact-law upgrade of D1–D6)

* **(a) Mechanism.** The rider's digit-sum cap is exact, not bracketed:
  a rider needs `2·4^K + 1 ≤ 3^(M*+1)` with `M* = i_max(4^K)`. This session
  verified (400/400 exact agreement): **K is dead ⟺ frac(K·log₃4) ≥ 1 − log₃2
  = 0.3691…** — the banked D-window brackets (34/27, 53/42) are rational
  approximations of this single exact law. Kills **76/120** (banked: 56) and
  **63.5% of K ≤ 400**; the ceiling density is 1 − log₃2 = 63.1% +
  o(1) (equidistribution, log₃4 ∉ ℚ). Sharper certificate pairs
  (`3^612 < 2^970`, `2^1054 < 3^665` — both verified true) tighten the
  Lean-form brackets toward the exact law.
* **(b) Arsenal routed.** `DeficitWindow406` (D1–D6 spine, window_kill,
  rider_window_membership), `CapLaw406` (Kernel 68: v2r_two_pow,
  three_pow_ternaryLog3_le, cap_squeeze idiom, erdos406_classification socket),
  `CardinalWorlds` / `CardinalWorldsV2` (v2r, ternaryLog3 engine).
* **(c) First concrete lemma.** `top_room_law`:
  `2^(2K+1) + 1 ≤ 3^(i_max(4^K)+1) ↔ frac(K·log₃4) < 1 − log₃2`
  (kernel-form: the certificate pair `2^(2K+1) < 3^(M*+1)` decided per
  equivalence class; the +1/−log₃2 constants carried by the two kernel
  certificates `2^84 < 3^53`, `3^17 < 2^27` upgraded to `3^612 < 2^970`).
* **(d) Kill condition (honest ceiling).** **Cannot close alone.** The
  survivor lattice `Λ = {K : frac(K·log₃4) < 1 − log₃2}` (36.9% density,
  boxed with pinned M*) is the route's terminal product, not its victim.
  Value: mint of unconditional finite kills (63.5% density, all-parameter)
  and the exact boxed-rider census that ROUTE-2 and ROUTE-3 must annihilate.

### ROUTE-2 — THE BLOCK-COLLISION CAP (2-adic structural axis; the wall-breaker)

* **(a) Mechanism.** Dichotomy on support density. **Dense** supports close
  to `[0,M]`: the sum is `(3^(M+1)−1)/2`-controlled, and its valuation is
  LTE/period-law controlled (P1 exactness `v2(3^(2^j)−1) = j+2` — banked).
  **Sparse** supports gap-split into two-block collisions `x + 3^g·y`; the
  outer collision `x ≡ −3^g·y (mod 2^t)` folds via the P2/P3 periodicity lift
  into a strictly smaller-position problem at the SAME depth — a carry-
  controlled descent on M. Induction yields the extremal-curve cap
  `v2*(M) ≤ M + C` (empirical backbone: C = 4 through M = 34, per
  `v2star_table.json`; the MANIFEST's own observation — extremals are MITM
  two-block collisions, shifts preserve neither excess nor value — is the
  no-stacking evidence the law formalizes).
* **(b) Arsenal routed.** `BlockLaw406`, `TailFDecomposition406`,
  `TwoAdic406` (banked block/tail language), `DeficitWindow406` P1–P3
  (period law, periodicity lift, occupancy rung — the folding machinery),
  `CapLaw406` (composition socket `erdos406_no_riders_above_250_of_cap` +
  `erdos406_classification_of_cap_and_census`), `caplaw/v2star_table.json`
  (extremal curve), `ErdosTernary2.Basic` (digit glue).
* **(c) First concrete lemma.** `block_split_descent`: if
  `v2(∑_{i∈S} 3^i) ≥ t` and S splits at gap g into A (positions < g) and
  B, then B's positions fold mod `2^(t−2)` (P2 lift) and
  `v2(∑S) ≤ v2(Σ_A + Σ_folded) + 2` with the folded position range
  strictly below M — the descent step; dense floor case:
  `dense_LTE_bound`: near-dense sums are `(3^(M+1)−1)/2`-close, valuation
  bounded by P1's LTE exactness.
* **(d) Kill condition.** `v2star_cap_C`: `v2*(M) ≤ M + C` with explicit
  `C ≤ 185` — composed with the banked Kernel-68 socket (census below 2^520)
  ⟹ **the act, unconditional, zero hypotheses.** Risk: carry-stacking across
  depth levels is exactly what the +4 extremals exhibit; the descent must
  pay ≤ 2 per level and terminate in ≤ C/2 levels.

### ROUTE-3 — THE STREAM-LIMIT NON-NATURALITY (3-adic axis; the socket closure)

* **(a) Mechanism.** The S096 socket is banked machine-formal:
  `the_last_hypothesis_of_compression_and_three_heads` — no rider at the
  three eligible heads `{1,4,7}` (u mod 27 ∈ {4,16,1}) ⟹ no Cantorian
  `K ≥ 8`. The ladder pins a **unique** residue class `uhat_s mod 3^(s+1)`
  per head per depth (two-method verified to depth 40, head-disjointness
  banked) — so any natural rider must EQUAL the stream limit
  `u* = lim_s uhat_s` as a 3-adic. **The kill is `u* ∉ ℕ`** — a
  non-terminating ternary expansion. This session extracted all six limits'
  ternary digits to depth 41: **all six digit streams are aperiodic**
  (genuine periodicity test, periods ≤ 20 rejected; the only hits are
  degenerate tail-tautologies at s₀ = 25). Remaining content: prove
  non-naturality from the cofactor-tower recurrence (Mahler-type functional
  equation on the c_s tower, `c_0 = 1, c_1 = 7, c_2 = 9709`).
* **(b) Arsenal routed.** `MahlerStream406` (§1 downward closure, §2
  rider_head_unique, §3 eligible_head_spectrum, §4 lock-to-rider bridge,
  §5 the socket), `MahlerRider406` + `MahlerDiagonal406` (the c_s tower,
  c_diff_dvd), MonolithGate chain (`GSTWorldtraceMahler`, the scaled
  compression), `stream_receipt406.py` / `rider_stream406_output.txt`
  (depth-40 receipt: every head's depth-41/42 candidate check FAILS —
  riders already dead below 3^41 per head).
* **(c) First concrete lemma.** `stream_limit_nonterminal` (head 7 first —
  its residues [1,1,1,28,28,28…] show the cleanest tower structure): the
  digit stream `d_s` of `u*₇` obeys the tower's explicit digit recurrence;
  the stream is non-eventually-zero ⟹ `u*₇ ∉ ℕ` ⟹ no rider at head 7.
* **(d) Kill condition.** `no_rider_heads_{1,4,7}` (three theorems) ⟹
  socket ⟹ `¬∃ K ≥ 8, CantorianPower K`; + kernel-decided K ≤ 7 (K ∈
  {2,3} already dead in Kernel 68) + banked census ⟹ **the act with zero
  open hypotheses.** Sub-case: if a limit's digits turn out eventually
  periodic with a nonzero cycle digit, `u* = p/q` with `q ∤ 3^∞` ⟹
  non-natural ⟹ the kill lands in one step.

## 3. THE RECOMMENDED FIRST STRIKE — ROUTE-3

**Why.** (i) The socket is banked machine-formal — zero further reduction
work stands between the three kills and the act. (ii) The open seam shrank
from a universal anti-concentration law over ALL 0/1-ternary sums to
**three explicit 3-adic limit objects** — the smallest open target in the
campaign. (iii) The kill condition (non-naturality of one explicit 3-adic)
is a finite-structure/recurrence question with a depth-40 exact receipt in
hand and aperiodicity already confirmed to depth 41 this session.
(iv) ROUTE-1 is density-capped by construction (63.1% ceiling — it feeds,
never closes); ROUTE-2 is the wall-breaker but its first lemma is a genuine
new law with carry-stacking risk — hold as the second wave with ROUTE-1's
boxed-lattice product as its input.

**Exact next action.** Extend the six-stream ladder from depth 40 to depth
≈120 (python3 exact big-int, two-method as in stream_receipt406.py), extract
the three eligible heads' digit sequences, run the periodicity test at
length 120. Outcome A (period p with a nonzero cycle digit): land
`stream_limit_nonterminal` immediately as the rational non-naturality kill
— three lemmas, socket compose, THE ACT. Outcome B (aperiodic): the
recurrence itself (the c_s tower's Mahler-type functional equation) is the
law to synthesize — state `stream_limit_nonterminal` over
`MahlerStream406` imports in a fresh module (MODULE-FORGE:
`StreamLimit406.lean`), theorem shape: rider at head a ⟹ u = u*ₐ ⟹ digit
recurrence non-terminating ⟹ contradiction.
