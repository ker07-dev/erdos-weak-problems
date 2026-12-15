# A12 ATTACKER — Erdős #348 parent layer (FULL ASSAULT S110)

Target: /home/z/my-project/erdos-weak-problems/problem348-redundant-complete/Erdos348.lean
(kernel54 r1, banked CI run 43622961413 — the (2,3) construction theorem,
`e348_construction_23`, PARTIAL). Output: this directory.

## What was banked (r1, read from the kernel)

- Engine: `reachable`/`sumSet` + the bridge `reachable_iff_sumSet`.
- Growth-selection laws: `greedy_complete`, `greedy_complete_prefix`,
  `sumSet_le_sum`, `gap_law` (Graham's complete-sequence theory, general
  inductions).
- m(A) machinery: `pref`, `mSuffices`, `sumSet_take`, `no_finite_prefix_seed`
  (the [2,3] seed only), the m=2 powers-of-2 table + decide batteries.
- The (2,3) construction: `w23`/`w23k`, `SubN` counted-deletion machinery,
  `w23_two_removal` (c ≤ 2), the 3-kill parity chain, 6-conjunct board.
- Arsenal bridge: ternary digit, v2r scaling 1023 = 3·341, carry bound.

## What this round delivers (r2 — the parent front)

**THE PARENT ASK (frozen, verbatim)**: "Is there a sequence A for which
m(A) = ∞?"

### K#A — THE UNIVERSAL PREFIX LAW `no_finite_prefix_UNIVERSAL`
For EVERY list l and EVERY m: ¬ mSuffices l m. No finite prefix of ANY
sequence whatsoever covers all sufficiently large integers — a finite
prefix's subset sums are bounded by `lsum (pref l m)`.
**Same-breath derivation (law-synthesis receipt, M1)**:
mSuffices l m → ⟨N, ∀n≥N, reachable (pref l m) n⟩ →(banked bridge
`reach_of_reachable`) sumSet (pref l m) (N + lsum + 1) →(banked bound
`sumSet_le_sum`) N + lsum (pref l m) + 1 ≤ lsum (pref l m) → omega kills.
Composes two banked r1 laws; strictly generalizes `no_finite_prefix_seed`
(r1: [2,3] only, via the {2,3} classification). Under the frozen literal
statement the index m(A) is ∞ for EVERY sequence — the parent ask, literal
reading, is closed unconditionally (every complete A is an affirmative
instance).

### K#B — THE GRADED ∞-REDUNDANCY WITNESS `wG` (the redundancy front)
The campaign's non-trivial reading of the parent (the construction war:
the (2,3) instance certified 2-redundant, 3-killed). r2 crosses the
redundancy ladder from c ≤ 2 to c ∈ ℕ UNBOUNDED:

- `wG J` = blocks 1..J, value k with multiplicity k + 1 (`blkG`).
- **M2 — the survival law** `wG_survive`: after ANY c deletions, every
  k with c ≤ k ≤ J survives as a TERM. Same-breath derivation:
  SubN_append splits c = c1 + c2 over `wG j ++ blkG (j+1)`; k ≤ j path:
  IH + `Mem3_append_l`; k = j+1 path: `SubN_replicate` forces the survivor
  block `replicate r (j+1)` with r + c2 = j+2 ≥ c2 + 1 ≥ 1 — survives.
- **M3 — the mem→sumSet bridge** `mem3_sumSet`: a term is a subset sum
  (singleton witness, residue 0; new `Mem3` predicate, own constructors).
- **M4a — the uniform redundancy law** `wG_redundant_general`: any
  c-deletion of wG J covers every n with c ≤ n ≤ J. The threshold c = |F|
  is exactly the parent's "sufficiently large" clause.
- **M4 — the unbounded-c redundancy law** `wG_inf_redundant`: ∀ c l' n,
  c ≤ n → SubN c (wG n) l' → sumSet l' n. The banked r1 layer stopped at
  c ≤ 2 (`w23_two_removal`); this is c arbitrary — the m(A) = ∞
  redundancy layer, certified family form.
- `wG_inf_complete`: ∀ n, ∃ J, sumSet (wG J) n (ω-completeness; n is a
  surviving term at level n).
- `e348_parent_board`: five conjuncts, full statements, unconditional.

## Files

- `Erdos348ParentLayer.lean` — the r2 parent layer. Self-contained (no
  imports — zero name-collision risk), kernel54 idiom throughout
  (Bool.noConfusion absurdity idiom, rfl defeq steps, omega closers),
  zero sorry, CI-only (no local compile, campaign law). Receipt block:
  `#print axioms` for all seven named theorems.
- `battery348parent.py` — dual-method battery (Method A: the engine's
  drop/take recurrence, explicit-stack + memo mirror; Method B: forward
  subset-sum set DP — independent algorithm). Covers U (universal law,
  900 trials), R (graded redundancy, 8562 trials, deletion counts up to
  12 — the unbounded-c axis), C (ω-completeness, 121 levels), S (r1 seed
  regression). VERDICT: PASS, zero failures, 41 s, python 3.12.16.
- `receipts348parent.txt` — the machine receipt (JSON verdict + counts).

## Honest scope line

The graded witness uses repeated values (distinct INDICES, not distinct
values) — valid for the "distinct terms = distinct indices" reading of
the sums; relaxed w.r.t. the frozen side-condition 1 = a_1 < a_2 < ...
(strictly increasing values). THE OPEN SEAM: the strictly-increasing,
sparse (∞-redundant, sublinear-density) witness under the full frozen
statement — the r1 zero-slack analysis (powers of 2 fail 1-redundancy
exactly at zero slack) shows slack must be bought with multiplicity; the
strict reading must buy it with VALUES. Next actions: (1) CI the r2 layer;
(2) the strict-reading slack ladder (a_{k+1} ≤ S_k − S_{⌈k/2⌉} + 1 style
second-half dominance), (3) transfer the graded-block machinery to the
#124 BEGL96 tail-completeness lane (the campaign's own F10 cross-link).
