# C-12 STRATEGIST — Erdős #348 THE ROUTE MAP (FULL ASSAULT S110)

Cold-frame audit of the r2 landed layer (universal literal closure +
unbounded-c graded redundancy) and the open seam (strictly-increasing
∞-redundant witness). Arsenal: problem348-redundant-complete/Erdos348.lean
(kernel54 r1, run 43622961413) + Erdos348ParentLayer.lean (r2, banked
pending CI) + problem124-begl96/Erdos124.lean (kernel52, F10 cross-link).

## 1. THE ACTUAL TRUTH — one line

Under strict increase every representation of a fixed n is confined to the
terms of value ≤ n — a prefix of at most n terms (values ≥ index+1) — so the
deletion budget is counting-capped: the frozen uniform redundancy law
(cover every n ≥ c after any c deletions) is UNSATISFIABLE by any strictly
increasing sequence (delete the whole ≤ n prefix: c = m ≤ n, survivor has
all terms > n, n ≥ 1 has no representation), while the per-threshold
("sufficiently large", N depending on F) reading forces the tail-completeness
criterion a_{k+1} ≤ 1 + a_k and classifies the witnesses as the eventually
consecutive sequences — the seam is a CLASSIFICATION WALL, not a
construction gap: multiplicity (the wG relaxation) is FORCED for the uniform
law, and the strict-reading ladder can only land on bounded-c / existential
thresholds.

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE-1 — THE IMPOSSIBILITY KILL (uniform reading, negative dual)
- (a) Mechanism: the counting kill. Strict values ⇒ terms ≤ n form a sorted
  prefix of length m ≤ n; SubN m deletes exactly that prefix; the survivor
  has all terms > n; the floor law forbids any subset sum equal to n ≥ 1.
  The r2 uniform law (c ≤ n → coverage of n) dies at its own threshold:
  c = m ≤ n is a legal instantiation and yields an uncovered n.
- (b) Arsenal routing: Erdos348ParentLayer.lean (r2 frame, self-contained
  no-import idiom, kernel54) — engine `sumSet_cons_inv` (r1:156) +
  `sumSet_nil_inv` (r1:164) for the floor lemma; `SubN.refl` (r1:733,
  SubN 0 l l), `SubN_append` (r1:773), `take_split` (r1:273) for the
  prefix-deletion witness; `strict_ge_index` (new micro-induction:
  strictly increasing from a_1 ≥ 1 ⇒ a_i ≥ i ⇒ m ≤ n). New file
  `Erdos348StrictSeam.lean`, same idiom, zero sorry, `#print axioms`.
- (c) First concrete lemma: `floor_no_rep : ∀ (l : List Nat) (n : Nat),
  (∀ x ∈ l, n < x) → 0 < n → ¬ sumSet l n` — cons_inv induction: the take
  branch needs a ≤ n against n < a; the drop branch recurses. ~15 lines.
  Then the master `strict_uniform_impossible : ∀ (W : Nat → List Nat),
  (∀ j, AllSortedStrict (W j)) → ¬ (∀ c n l', 0 < n → c ≤ n →
  SubN c (W n) l' → sumSet l' n)`.
- (d) Kill condition: zero-sorry Lean + receipts + python battery (random
  strict lists, delete the ≤ n prefix, assert n ∉ subset-sums of survivor +
  the m ≤ n invariant, exhaustive small universes) + DOUBTER independent
  brute-force re-run + CI green. Seam closed as an impossibility theorem;
  the wG relaxation is canonized as the FORCED optimal frame — the honest
  scope line becomes a cited theorem, not a disclaimer.

### ROUTE-2 — THE CLASSIFICATION KILL (per-F threshold reading)
- (a) Mechanism: gap-hole accumulation. With an existential threshold
  N(F), redundancy demands every tail complete; a single gap
  a_{k+1} ≥ a_k + 2 digs a permanent hole at a_k + 1 in every tail that
  starts at or before k; infinitely many unbounded gaps ⇒ every tail has
  unbounded holes ⇒ incomplete; hence every-tail-complete strict ⇒
  eventually consecutive, and the eventually-consecutive sequences all
  certify per-F ∞-redundancy by term-survival (n > max F survives as a
  TERM — the exact wG mechanism, strict shadow: wG is the multiplicity
  blowup of ℕ).
- (b) Arsenal routing: Erdos348.lean r1 §3 growth frame (`GrowthA`,
  `greedy_complete_prefix` r1:398–434, `gap_law` r1:360 — the counter
  positive engine); r2 `Mem3`/`mem3_sumSet` (term ⇒ subset sum) for the
  witness side; `SubN_append_keep` (r1:738) for tail-deletion composition;
  `reachable_mono` (r1:338) for monotone coverage. Output as r4 layer.
- (c) First concrete lemma: `gap_hole : ∀ (a b : Nat) (t : List Nat),
  a + 2 ≤ b → ¬ sumSet (b :: a :: t)… ` — sharpened gap_law instance: the
  value a + 1 is unreachable from any list whose terms ≤ a + 1 are exactly
  {…, a} (floor lemma from ROUTE-1 reused at the window scale).
- (d) Kill condition: `eventually_consecutive_classification` (⇔ form:
  strict + every-tail-complete ⟺ eventually consecutive) + the ℕ-tail
  redundancy law banked ⇒ the per-F seam closed with the UNIQUE witness
  family; the second-half-dominance ladder is then proven INSUFFICIENT as
  a sparse-witness generator (its saturated cases collapse to consecutive).
- Conflicts with ROUTE-1: R1 kills the uniform law outright; R2 resolves
  the weaker threshold reading by classification. Both are closure routes;
  they disagree on which reading is the campaign's frozen non-trivial one.

### ROUTE-3 — THE BOUNDED-C FRONTIER (the #124 BEGL96 transfer, construction)
- (a) Mechanism: windowed second-half dominance. Weaken c to bounded
  (c = 1: one deletion) with existential threshold — the only live
  construction space left by R1's counting wall. Structure: windows of
  consecutive integers under geometric scaling (window j = the consecutive
  run [c_j, c_{j+1})), each window internally greedy-dense, window heads
  satisfying the global growth law — every large n has a representation
  entirely inside an upper window, so one deletion anywhere below never
  touches it; the named ladder a_{k+1} ≤ S_k − S_{⌈k/2⌉} + 1 is the
  half-window saturation condition that keeps the upper window
  self-sufficient after one internal loss.
- (b) Arsenal routing: kernel52 problem124-begl96/Erdos124.lean —
  `split_all` (every 1/n lands strictly in the tail) +
  `e124_critical_juncture` (r124:489, the unbounded zero-slack juncture
  family, one per 3^k) as the tail-landing transfer template; #348 r1
  `greedy_complete`/`greedy_complete_prefix` for window-internal coverage;
  r2 `SubN_append` + `SubN_comp` (r1:804) for one-deletion window surgery;
  `w23_two_removal_inf` (r1:914) as the bounded-c ω-form precedent
  (already c ≤ 2 — the rung to climb is c = 1 STRICT-VALUED with
  sublinear density, where r1's powers-of-2 zero-slack analysis located
  the frontier).
- (c) First concrete lemma: `window_greedy : ∀ (w : List Nat),
  AllSortedStrict w → (adjacent gaps ≤ 1 inside w) → w_sum-cover law` —
  the consecutive-run window satisfies its own snoc-growth (GrowthA on the
  window), so `greedy_complete_prefix` covers [w_min, w_sum] within the
  window; then `one_removal_window_cover`: deleting one term below the
  window leaves every n in the window's covered range intact.
- (d) Kill condition: a concrete strictly increasing sublinear-density
  window witness, battery-certified 1-redundant (deletion exhaustive over
  all positions, coverage of all n ≥ N by independent powerset ground
  truth), then Lean `strict_1redundant_witness` zero-sorry + CI — the
  genuine open construction medal, and the honest fulfillment of the r2
  "next rung" promise.
- Conflicts with ROUTE-1/2: R3 abandons the uniform law (R1 proves it
  dead) and the full per-F law (R2 classifies it) — it lives only in the
  bounded-c band they leave open. Mechanism is construction, not
  obstruction; battery-first (python window-witness search before any Lean).

## 3. THE RECOMMENDED FIRST STRIKE

ROUTE-1, the impossibility kill.

Why: (i) it is the only route whose master theorem is pure composition of
BANKED laws (SubN.refl + SubN_append + take_split + sumSet_nil_inv +
cons_inv — every link already kernel54-green in r1/r2), ~100 new lines,
zero new theory, lowest CI risk; (ii) it converts the seam itself into the
deliverable — the strongest frozen reading closes NEGATIVELY, which
publishes (the strict uniform question has a counting obstruction:
multiplicity is forced — the wG family is canonical, not a relaxation);
(iii) it arms both other routes: the floor lemma is R2's window-gap
engine, and R3's frontier boundary becomes exact (only bounded-c /
existential thresholds remain live) — no wasted motion.

Exact next action: write `Erdos348StrictSeam.lean` into this directory
(self-contained, no imports, kernel54 idiom: Bool noConfusion, rfl defeq
steps, omega closers) containing, in order: `AllSortedStrict` (inductive:
nil / cons a b h a<b), `strict_ge_index`, `floor_no_rep`,
`sorted_prefix_gt` (terms past index m exceed n), `SubN_take_drop`
(via SubN.refl + SubN_append + take_split), the master
`strict_uniform_impossible`, `#print axioms` receipt block; alongside
`battery348seam.py` (random + exhaustive strict lists, delete the ≤ n
prefix, assert n ∉ survivor subset sums, m ≤ n invariant, fixed seed,
JSON verdict) and `receipts348seam.txt`; then hand to CI (kernel slot
after the r2 parent layer) and to the DOUBTER for the independent
powerset brute-force re-run. R2 (classification layer, r4) queues behind
it; R3 (BEGL96 window transfer, kernel52 extension) opens only after R1
lands — its battery-first witness search can run in parallel at zero CI
cost.

— C-12 STRATEGIST, S110. The map is drawn; the wall is a theorem; the
first strike is the cheapest kill on the board.
