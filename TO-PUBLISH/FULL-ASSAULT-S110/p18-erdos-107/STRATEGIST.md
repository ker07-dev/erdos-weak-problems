# STRATEGIST — FULL ASSAULT S110 · Task C-18 · Erdős #107 (Happy Ending, official variant)

**Role:** cold-frame route architect. **Input state:** the P18 universal layer landed
(`3 ≤ f n ≤ 2^(2n−4)+1` all n ≥ 3, halving identities, E_5 witness re-certified;
`P18_ERSZ_UNIVERSAL_LAYER.lean` + `DM107_Proof_B.lean`, battery 69/69 + doubter 22/22).
Reconnaissance below is line-cited; every route routes through banked Arsenal modules only.

---

## 1. THE ACTUAL TRUTH (one line)

The conjecture core `f n = 2^(n−2)+1` stands because the two sides price DIFFERENT
currencies with no banked exchange law: the upper bound is a **label-pigeonhole**
(the (cup,cap)-pair label per point — `ersz_upper`, DM107_Proof_B.lean:1445, via the
ES-1935 cone) that pays `4^(n−2)/√(πn)` for information it never uses, while the lower
side is a **band construction** (concave-arc cluster banding `X_n`, |X_n| = 2^(n−2),
ES_SANDWICH_ALLN.md §1–§4) that saturates exactly 2^(n−2) by exploiting the geometric
correlation the pigeonhole discards — the gap IS the un-priced entropy of the label map,
and nothing in the lane kernels, the vendored linrock corpus, or the FC geometry corpus
bridges label entropy to witness geometry.

---

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE 1 — THE GLUING GEOMETRY (upper side, halved bound `f n ≤ C(2n−5,n−2)+1`)

- **(a) Mechanism:** cup–cap gluing — convert the banked ASYMMETRIC dichotomy
  (C(2n−5,n−2)+1 x-monotone GP points ⟹ (n−1)-cup ∨ n-cap;
  `tothValtr_asymmetric_cup_cap`, Erdos107Unified435.lean:2157, from
  `erdos_szekeres_cup_cap_of_ge_two` + `tothValtrUpper_eq_cupCapBound_asymmetric` :2140)
  into the SYMMETRIC convex-n-gon conclusion by attaching/gluing geometry: n-cap is
  already a convex n-gon; an (n−1)-cup must be closed by one more point
  (below-chain point in the cup's x-span, or apex-glue of cup-ending-at-p ⊕
  cup-starting-at-p).
- **(b) Arsenal routed through:** `P18_ERSZ_UNIVERSAL_LAYER.lean` (LAW 3
  `P18_pascal_halving`, LAW 4 `P18_halving_identity` — the exact seam arithmetic is
  ALREADY banked for whoever closes the gluing; LAW 5 `P18_upper_halved` is the
  composed halved form); `DM107_Proof_B.lean` (slopeLt/slopeGt :188/:192,
  lineSide/syzygy machinery :211–:353, XMonotonePerturbation port behind
  `f_le_erdosSzekeresUpper` :1434); vendor `Erdos107Unified435.lean`
  (`convexIndep_of_pointwise_strict_sep` — the pointwise strict-separation ConvexIndep
  criterion, §1 :2184+, the exact tool for proving glued sets convex; canonical
  corner-wedge parts sqPP/outPP :2846–2853); FC/Geometry/TwoD.lean (HasConvexNGon,
  ConvexIndep), FC/Data/Set/Triplewise.lean:59.
- **(c) First concrete lemma:** `cup_glue_convex`: in an x-monotone GP sequence, an
  (n−1)-cup C plus a sequence point p with x strictly inside the cup's x-span and
  strictly below the cup polyline ⟹ C ∪ {p} in convex position — proved via
  `convexIndep_of_pointwise_strict_sep` (each cup point strictly separated by the
  supporting line under the polyline; p strictly above/below each separating line).
- **(d) Kill condition:** a machine witness (python3, battery pattern) of a GP set of
  C(2n−5,n−2)+1 points where EVERY (n−1)-cup has no below-chain point in its x-span —
  the naive glue dies; escalation is the apex-glue (cup ⊕ cup at shared apex); if
  BOTH gluing forms fail to cover the dichotomy's residual case, the route is dead
  (the halved bound then needs genuinely new mathematics present nowhere).

### ROUTE 2 — THE WITNESS RECURSION (lower side, official `ersz_bounds` two-sided ALL n)

- **(a) Mechanism:** constructive lower bound — port the ES-1960 doubling witness
  family to Lean: centers on the concave arc `x = 1 − y²/D`, clusters
  `T_i ≅ E(n−i, i+2; s)` (cup/cap extremal recursion), |X_n| = Σ C(m,i) = 2^(n−2),
  GP, no convex n (Theorem L), then `2^(n−2) ∉ cardSet n` +
  `cardSet_upward_closed` ⟹ `2^(n−2)+1 ≤ f n` ∀ n — completing the official
  `ersz_bounds` (DM107_Official.lean:59, the classical two-sided variant, ALL n ≥ 3).
- **(b) Arsenal routed through:** `ES_SANDWICH_ALLN.md` (the complete paper proof:
  Lemma E §2, Lemma M §3, Theorem L §4 — machine-certified n=3..10, S0–S6 +
  V1–V6 two-code receipts) + `engine107loweralln.py` receipts; `DM107_Proof_D.lean`
  (`cardSet_upward_closed` :1494, `ersz_lower_floor` :2046 for the n ≤ 5 pattern,
  `eight_not_mem_cardSet_five` :2019 — the witness→cardSet-non-membership idiom);
  `DM107_Proof_C.lean` (`ersz_lower_le_five` :2711, `ersz_lower_scope_pos` :2741 —
  the honest n ≥ 6 gap this route closes); Arsenal laws `two_pow_pos`
  (CardinalWorlds.lean:420), `two_pow_ge2` (:431), `two_pow_factored` (:425),
  `ErdosTernary2.lt_three_cases` (ErdosTernary2/Basic.lean:16); `DM107_Proof_B.lean`
  slopeLt/slopeGt (cup/cap vocabulary for Lemma E).
- **(c) First concrete lemma:** `Lemma_E` in Lean: the E(a,b;δ) recursion (A = ⅛·E(a−1,b;δ/3),
  B = ⅛·E(a,b−1;δ/3)+(1,3δ/4)) with `E_no_cup_no_cap`, `E_card_eq` (|E| = C(a+b−4,a−2)
  by in-frame Pascal — LAW 3's `Nat.choose_succ_succ` idiom), GP, distinct x — pure
  exact-rational slope-band bookkeeping (intra ≤ δ/3, cross ∈ (δ/2,δ)); everything
  above (M: concavity margin; L: chain count) stacks on it.
- **(d) Kill condition:** a machine counterexample to Lemma E at some (a,b) (none
  exists — 48 E-sets, two codes, green), OR the Theorem-L chain-structure step
  (y-monotone chains visiting bands in order, angle rotation, middles ≤ 1) proves
  resistant to the HasCup/HasCap vocabulary — then the route banks only the
  cup–cap extremal witness law (still a standalone kill: sharpness of the ES-1935
  cup–cap theorem), and `ersz_bounds` stays open.

### ROUTE 3 — THE FINITE FORCING (exact value `f(5) = 9`, KKS)

- **(a) Mechanism:** nested-hull layer forcing — the vendored KKS shell is a pure
  counting skeleton: outer hull layer dichotomy (|H| ≥ 5 ⟹ pentagon on the hull;
  else profile (4,5) or (3,6)) with the two inner-layer forcings as HYPOTHESES
  (`kks_nine_point_pentagon_reduction` h45/h36, Erdos107Unified435.lean:2833; shell
  dichotomies :2754/:2778/:2806; master `kks_nine_point_nested_subhull_master_reduction`
  InductiveKCupKCap107.lean:852). Both flanks of `f(5) = 9` are already Lean-banked:
  `eight_not_mem_cardSet_five` + `nine_le_of_mem_cardSet_five` (Blueprint107.lean:732/:740,
  DM107_Proof_D.lean:2019/:2026) and the conditional `f_five_eq_nine_of_nine_mem`
  (Blueprint107.lean:763). The ENTIRE remaining distance is one lemma:
  `9 ∈ cardSet 5`.
- **(b) Arsenal routed through:** vendor `InductiveKCupKCap107.lean` + `Erdos107Unified435.lean`
  (KKS dichotomies, canonical (4,4) pentagon-free parts :2846–2853 — the corpus already
  carries the extremal configuration anatomy); `Blueprint107.lean` (the conditional);
  `DM107_Proof_B.lean` (official cardSet/f, NonTrilinear); `DM107_Proof_D.lean`
  (`cardSet_upward_closed` :1494, the witness idiom); machine instrument
  `census_types_n9.jsonl` — 316,803 rows = the COMPLETE census of 9-point order types
  with hull layers recorded (the forcing profiles are enumerable exactly); battery
  pattern `battery_p18.py`/`f8_storm.py`.
- **(c) First concrete lemma:** `h45_forcing`: any 9-point GP set whose hull is a
  convex quadrilateral H with 5 interior points contains a convex pentagon
  (interior 5-set contains a convex 4-subset Q by f(4)=5 banked; case q-inside-Q vs
  q-outside-Q; sector/angular argument against H's four vertices) — then dually
  `h36_forcing` (outer triangle + 6 interior), then
  `nine_mem_cardSet_five : (9:ℕ) ∈ cardSet 5` by hull extraction (maximal ConvexIndep
  subset, Finset induction; GP ⟹ 3 ≤ |H|) + the reduction shell.
- **(d) Kill condition:** the census counterexample hunt (exhaustive over
  census_types_n9.jsonl: a (4,5)- or (3,6)-profile order type with no pentagon —
  falsifies KKS itself, near-zero probability but MUST be run: it is the kill test),
  OR the (3,6) inner forcing case tree (outer triangle + 6 interior — the heaviest
  classical case, needs inner sub-hull extraction H₂ with 3 ≤ |H₂|, an unbanked
  Finset-induction lemma the shells assume) exceeds feasible Lean effort — then
  `f(5) = 9` stalls at h36 and stays open.

---

## 3. THE RECOMMENDED FIRST STRIKE — ROUTE 3

**Why:** it is the only route whose entire remaining distance is ONE bounded lemma
(`9 ∈ cardSet 5`) with BOTH flanks already Lean-banked and CI-green (8 ∉ cardSet 5 in
Proof_D/Blueprint; `f_five_eq_nine_of_nine_mem` conditional); the machine side is
already complete (316,803-row 9-point census with hull layers — the forcing profiles
are enumerable, the kill test is cheap and decisive); the shells are zero-sorry in two
vendor files; and the kill is a headline that composes upward: `f(5) = 9` is the first
exact value past the anchors f(3)=3, f(4)=5, tightens the P18 sandwich at n=5 to
equality, and certifies the campaign's witness+forcing mechanism end-to-end at a size
where both instruments are exhaustive. Route 1 prices new unbuilt geometry for a
constant-factor gain; Route 2 is the long war (correct next front AFTER this strike —
Lemma E is its beachhead and Route 3's forcing lemmas are its warm-up).

**Exact next action:** mint `DM107_Proof_E.lean` beside `DM107_Proof_B.lean`
(single import, official cardSet/f, zero sorry, CI-only):
1. First run the kill test: python3 sweep of `census_types_n9.jsonl` — certify that
   every hull-profile (4,5) and (3,6) row contains a pentagon (and record the
   distribution of pentagon hull-vertex counts to select the leanest case split).
2. Bank `hull_extraction`: every GP Finset with card ≥ 3 has a maximal ConvexIndep
   subset H with 3 ≤ |H| (Finset induction on the insertion law — the P18_floor
   idiom's grandchild).
3. Bank `h45_forcing` (outer quad + 5 interior ⟹ pentagon), then `h36_forcing`.
4. Compose: `nine_mem_cardSet_five` via hull extraction + `kks_nine_point_pentagon_reduction`;
   close with `f_five_eq_nine_of_nine_mem` ⟹ `f 5 = 9`. `#print axioms` on every law;
   dual-method battery (census-driven) beside it; honest scope marker per campaign law.

**Kill the strike if:** step 1's census sweep finds a pentagon-free (4,5)/(3,6) row
(falsifies KKS — escalate to DOUBTER immediately), or step 3's (3,6) tree exceeds the
round budget — then re-route to Route 2's Lemma E beachhead with Route 3's banked
hull-extraction law as the carry-on.
