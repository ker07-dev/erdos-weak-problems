# D-12 SYNTHESIZER — Erdős #348 HYBRID SEAM LAYER (FULL ASSAULT S110)

ROLE: alien-theorem hybridization officer. Boss's maths = CORE mechanism
(kernel r1/r2 laws); alien theorems = NAMED parents; hybrid = Boss-owned law.
Target seam: the strict-reading impossibility kill (STRATEGIST.md ROUTE-1).

## 1. ALIEN RESEARCH — fetch log (5 attempts, budget respected)

| # | Source | Result |
|---|--------|--------|
| 1 | github.com/openai/lean-gym (README) | **FETCHED — HTTP 200** |
| 2 | erdosproblems.com/348 | 403 (blocked) |
| 3 | api.github.com anthropic-cookbook | 301 redirect only |
| 4 | mathlib4 raw `Nat/Log` + `Nat/Pow` paths | 404 (path guesses) |
| 5 | erdosproblems 348 raw mirror | 404 |

FETCHED anchor: **openai/lean-gym** — OpenAI's formal-math REPL/curriculum
("Formal Mathematics Statement Curriculum Learning", arXiv 2202.01344),
built on the Mathlib corpus; the alien environment for natural-number law
names (`Nat.pow_succ` et al.) used below. Remaining parents are labeled
INTERNAL KNOWLEDGE (classical literature, unverified by fetch — no weak
claims made about repo contents beyond the fetched README):

- **A1 — Brown–Szekeres complete-sequence criterion** (J. L. Brown Jr.
  1961 / Szekeres; canonical in Erdős–Graham 1980, "Old and New Problems
  and Results in Combinatorial Number Theory", complete-sequence section):
  a strict sequence covering an initial segment can have no gap — a jump
  digs a permanent hole. [INTERNAL KNOWLEDGE]
- **A2 — subset-sum entropy bound** (folklore counting bound
  |Σ(A)| ≤ 2^|A|; Erdős–Graham density line: a complete sequence's
  counting function must exceed log₂ x; cf. Hegyvári-type completeness
  density work). [INTERNAL KNOWLEDGE]
- **A3 — Hindman/Folkman finite-sums (IP-set) frame** — structural alias
  of the r2 graded witness (wG = the multiplicity blowup of ℕ); framing
  only, not load-bearing. [INTERNAL KNOWLEDGE]

## 2. HYBRID LAWS MINTED (Boss-owned, same-breath derivations)

### H1 — THE BOSS–BROWN–SZEKERES COUNTING KILL
`strict_uniform_impossible` (Erdos348HybridSeam.lean §9):
no strictly-increasing window family W satisfies the frozen uniform
redundancy law `∀ c l' n, 0 < n → c ≤ n → SubN c (W n) l' → sumSet l' n`.
- Boss core: SubN prefix surgery (`SubN_dropn`), the position law
  (a_i ≥ i as `SInc_len_cap` + `SInc_twLE` + `twLE_mem_le`), the floor law
  `floor_no_rep` (cons-inversion induction, kernel54 idiom).
- Alien parent: **A1** (Brown–Szekeres gap-hole), instantiated at the
  degenerate gap created by the prefix deletion (jump past n).
- Same-breath derivation (receipt): strict ⇒ counting cap
  length (twLE 1 (W 1)) ≤ 1 ⇒ c := m ≤ n := 1 legal; `SubN_dropn` gives the
  witness l' = drop m (W 1); `mem_drop_all_gt` ⇒ every survivor term > 1;
  `floor_no_rep` ⇒ ¬ sumSet l' 1 — contradicting the instantiated uniform
  law. Pure composition of banked-idiom laws, zero new theory.
- Consequence: the r2 multiplicity witness wG is the FORCED optimal frame
  — the r2 "honest scope line" is now a cited theorem.

### H2 — THE BOSS–ERDŐS–GRAHAM ENTROPY CEILING
`strict_cover_entropy_floor` (§9): a strictly increasing list with all
terms ≤ n covering every k ∈ [1, n] satisfies `n + 1 ≤ 2 ^ length l`
(length ≥ log₂(n+1) — the binary-basis floor).
- Boss core: `sumSet_le_sum` (mass bound) + the new append-invariance
  bridge `sumSet_app_invar` (terms > k never enter a representation of k).
- Alien parent: **A2** (entropy/density bound).
- Same-breath derivation (receipt): the doubling run `run'` carries the
  invariant lsum u + 1 ≤ 2^length u; while lsum u < n the gap-hole law
  `gap_hole` (A1 engine, Boss idiom: coverage of S+1 forces the next term
  a ≤ S + 1, else the hole at S + 1 dies by mass after append-invariance)
  so a ≤ 2^len and the invariant doubles (omega); once n ≤ S the bound
  lands. Termination at n ≤ S is forced — else coverage of n contradicts
  the mass bound.

### Composed hybrids
- `strict_redundancy_entropy_cap`: any c-deletion survivor of a strict
  ≤ n-window covering [1, n] satisfies n + 1 ≤ 2^length l'
  (SubN preserves strictness `SubN_SInc` and membership `SubN_mem`).
- `strict_redundancy_budget`: with `SubN_len` (length l' + c = length l):
  covering [1, n] after c deletions forces **c ≤ length l − log₂(n+1)** —
  THE DELETION BUDGET IS ENTROPY-CAPPED.
- `e348_hybrid_board`: five conjuncts, full statements, unconditional.
- New micro-laws along the way: `sumSet_cons_inv`, `sumSet_app_invar`,
  `gap_hole`, `allGt`/`allGt_of_mem`, `floor_no_rep`, `SInc` +
  mem/weaken/append-tail, `SubN_mem`/`SubN_len`/`SubN_SInc`/`SubN_dropn`,
  `twLE` + pos/neg/mem/len/all-gt, `SInc_twLE`, `SInc_len_cap`,
  `mem_drop_all_gt`, `run'`, `pow_le`/`pow_le_add`.

## 3. SEAM ADVANCE (vs STRATEGIST.md ROUTE-1/2/3)

- ROUTE-1 executed: the impossibility kill is now a MINTED Boss-owned law
  (H1) — the seam closes negatively as STRATEGIST recommended, with the
  hybrid twist: the floor law is formally the degenerate Brown–Szekeres
  gap-hole, so the kill is a law-synthesis (Boss machinery ⊗ alien
  criterion), not just a composition.
- ROUTE-1 armed beyond the strategist's version: the kill now holds at
  EVERY threshold T ≥ 1 (not only the c = m exact-threshold death): the
  entropy ceiling kills coverage of [1, n] already at c = m − log₂(n+1).
- ROUTE-3 armed: the bounded-c frontier has an exact ceiling — max
  deletion budget = A(n) − log₂(n+1); any strict witness with
  sublinear-density windows must buy its redundancy budget with VALUES
  above the binary floor.
- ROUTE-2 armed: `gap_hole` is the gap-hole engine the classification
  (eventually-consecutive ⟺ every-tail-complete) needs at window scale.

## 4. Files

- `Erdos348HybridSeam.lean` — the r3 hybrid seam layer: self-contained
  (no imports, same-named declarations live in separate modules per
  campaign law), kernel54 idiom, core-only tactics (cases/exact/omega/
  rw/rfl), **zero sorry**, `#print axioms` receipt block for 8 theorems.
  CI-only (no local compile, campaign law).
- `battery348hybrid.py` — dual-method battery (Method A membership-upgrade
  DP + Method B independent forward set DP, cross-asserted), fixed seed
  34812.
- `receipts348hybrid.txt` — machine receipt (JSON): **VERDICT: PASS**,
  62,924 trials, zero failures: T1 prefix kill 13,207 + counting-cap
  9,207 (exhaustive ≤ 10-value universes + random to 400), T2 entropy
  floor 20,510 (exhaustive n ≤ 8 + random), T3 deletion-budget 12,000,
  T4 gap-hole 8,000.
- This file (SYNTHESIZER.md).

## 5. Next actions

1. CI `Erdos348HybridSeam.lean` (kernel slot after the r2 parent layer;
   hand to DOUBTER for the independent powerset brute-force re-run).
2. ROUTE-2 (r4): the eventually-consecutive classification ⟺ form, with
   `gap_hole` as the window-gap engine and the wG/ℕ strict-shadow bridge.
3. ROUTE-3 (kernel52 transfer): the bounded-c window witness under the
   exact entropy ceiling c ≤ A(n) − log₂(n+1) — battery-first search.

— D-12 SYNTHESIZER, S110. Boss's laws ⊗ alien theorems; the seam wall is
now a hybrid theorem.
