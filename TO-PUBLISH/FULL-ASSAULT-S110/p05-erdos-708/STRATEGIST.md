# STRATEGIST.md — C-05, FULL-ASSAULT S110 (Erdős #708, the g-ladder)

Role: STRATEGIST (cold-frame route architect). Inputs read: this dir ATTACKER.md +
DOUBTER.md (the S110 periodicity rung: T1/T2k eternal obstruction, exact periodic
values n=8/9; g(n) ≥ n+1 certified n ∈ [3,2000]); lane-06 COMPLETE_PROOF_ALLN.md
(the parametric clone/shift CRT family A(n;p,q), Lemmas L1–L6, sweep receipt);
Arsenal kernels `problem708-product-divisibility/Erdos708.lean` (banked 8-row
witness census + g(4) box master + enum duality) and this dir `Erdos708Period.lean`
(§0–§6 all-n spine + §7 period layer). Fresh calibration `strategist_calib.py`
(own code, receipts below). No git ops, no local Lean compile.

## THE CALIBRATION (strategist_calib.py, own implementation of the tuning object)

gap(c) = e₂ − Σ_{s∈S_F} v₂(c+s), the ONLY searched quantity (t is pure CRT:
moduli p^{Kp+1}, q^{Kq+2}, 2^J pairwise coprime ⟹ t exists for ANY (p,q,r,c);
M = the unique n-th p-or-q multiple; the branch is forced by q∣M or p∣M).
- **CAL-1:** n ∈ [8,150] ∪ {200,500,1000,2000}: 147/147 rows certified, 0
  failures, first-hit pair, c ≤ 96 (battery convention reproduced independently).
- **CAL-2:** mean(gap) over the full c-lattice is NEGATIVE on every winning row
  (−0.55 … −4.86). Pure averaging cannot prove existence.
- **CAL-3:** EVERY good c is EVEN (10/10 front rows, odd count = 0); good sets
  are arithmetic progressions with 2-adic difference: n=8: {2,10,18,26,34,42}
  (c ≡ 2 mod 8); n=17: {0,16,32,…} (c ≡ 0 mod 16); n=16: {12,28,44,60,76}
  (c ≡ 12 mod 16). Density 6–13%. THE GAP IS A 2-ADIC CLASS CONDITION.
- **CAL-4:** fixed lattice certificates (pair, r, c, t) stretch across RUNS of n
  as M grows: (37,31,r=27,c=0) covers 11 values of n; (31,37,30,0) covers 11;
  (5,3,1,2) covers n ∈ {8,10,11} (the banked t=114050 stretch).

## 1. THE ACTUAL TRUTH (one line)

The forcing machinery (L1–L6, the pigeonhole master, the all-n spine
`erdos708_alln_cover_bound`/`erdos708_alln_minB`) is uniform in (A, t, n); the
ladder law stands ONLY on the tuning step F-ALLN-1 — the existence of a 2-gap ≥ 1
is a negative-mean 2-adic alignment fluctuation with no uniform sign law, certified
per-n by finite search (0 failures in every sweep; means < 0 everywhere).

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE 1 — THE ALIGNED-SUBLATTICE MEAN LAW (statistical/equidistribution mechanism)
- (a) Mechanism: average gap over the 2-adic aligned sub-lattice c ≡ 0 mod 2^a
  (not the full c-lattice, whose mean is negative — CAL-2). On that sub-lattice
  the clone law L6 fires: v₂(c+s) = v₂(s) for every position with v₂(s) < a, so
  the gap is constant except over the ≤ ⌊M/2^a⌋ high-valuation positions — a
  low-dimensional residual lattice. Prove the conditional mean is > 0 at some a.
- (b) Arsenal routing: Erdos708Period §7 `l7_periodCell708` + `l8_supplyTransport708`
  (supply transport = the averaging engine), `l6` 2-offset layer (`hL2708_g8/g9`
  instantiation pattern), banked lane L6; glue: the enum duality
  `e708_enum_sound/complete` (Erdos708.lean).
- (c) First concrete lemma: `alignedMean708`: mean of gap over c ≡ 0 (mod 2^a)
  = e₂ − Σ_{s∈S_F, v₂(s)<a} v₂(s) − Σ_{high s} (closed floor-sum over
  ⌊M/2^a⌋ free cells), a closed form; positivity at a = ⌈log₂M⌉ − O(1).
- (d) Kill condition: the aligned deficit e₂ − Σ_{s∈S_F, v₂(s)<a} v₂(s) stays
  ≤ 0 for an infinite n-subsequence at EVERY a (CAL shows it is already negative
  at full alignment for the n=8-type rows: −2 at c=0). If no a repairs an
  infinite family, the mean law never fires — route dead.

### ROUTE 2 — THE CARRY COLLAPSE (exact digit-sum algebra mechanism)
- (a) Mechanism: every gap term is a floor-sum closed form: Σ_{j≤m} v₂(qj+w)
  = Σ_k #{j ≤ m : qj ≡ −w mod 2^k} (q odd invertible mod 2^k — exact floor
  counts). At aligned c the deficit degenerates to the CARRY identity
  s₂(u) + s₂(v) − s₂(u+v) = #carries of the binary addition u+v: the 2-gap IS
  a carry count, and c is the free alignment that forces a carry. Mint the gap
  as one closed expression and pick the alignment by formula, not by hunt.
- (b) Arsenal routing: `Arsenal/ErdosTernary2/Basic.lean` (the digit-representation
  law bank — mint the binary twin beside `lt_three_cases`/digit-value laws),
  Erdos708Period `vpMulStep708` (the no-primality forcing step),
  `vp_mul_prime708` (prime-axis additivity), `vpf_char` (valuation
  characterization ANY base ≥ 2 — the floor-sum engine), banked
  `e708_prod_append`; the Erdos708.lean census rows (8 exact-min theorems)
  are the calibration anchors.
- (c) First concrete lemma: `carryGap708`: for clone-p/shift-q, q odd, at
  c ≡ 0 mod pq the gap decomposes as C(m,e) = s₂(m) + s₂(e) − s₂(m+e)
  (the carry count of m + e, e from the c-lattice) + Δ_p + Δ_ov, each Δ a
  signed floor-sum; exhibit e* (a value sharing a 1-bit with m — e* = m
  itself is in-lattice since 2^J ≥ 4M) forcing C ≥ 1 with Δ ≥ 0.
- (d) Kill condition: the r-perturbation (r ≠ 0 breaks pure factorial closure
  of the q-class) and the overlap mismatch (ov_F vs ov_A desync) contribute
  NEGATIVE Δ terms; if their sum swallows the carry (gap ≤ 0 at every formula-c
  alignment) for an infinite family, the closed form never reaches +1 — dead.

### ROUTE 3 — THE RUNG-STRETCH INDUCTION (transport/induction mechanism)
- (a) Mechanism: climb n by stretching M = max(A) along one fixed lattice
  certificate (pair, r, c, t): identities persist across the rung M → next
  p-or-q multiple (CAL-4: runs of up to 11 n's; drift 0 at aligned c for all
  new elements with v₂ < a); at boundary events (modulus upgrades p^{K+1},
  q^{K+2}, 2^J; overlap desyncs) hop to a fresh lattice from the 55-pair bank.
  Law: the hop graph covers [8, ∞) with bounded inter-hop gaps.
- (b) Arsenal routing: Erdos708Period T1 `erdos708_cert_periodic` (the
  horizontal period transport — the stretch is its vertical twin: same four
  identities, M the moving parameter), `win708_shift708`, `sel708_shift708`,
  banked `l1_clone708`/`l2_shift708`/`l6_offset708` (Erdos708Period §0–§6),
  `e708_superset_law` (window-growth superset cover law, Erdos708.lean).
- (c) First concrete lemma: `stretchPreserve708`: if the four identities hold
  at (A(M), t) with (Kp, Kq, J) and M' is the next p-or-q multiple below the
  three modulus boundaries, they hold at (A(M'), t) with
  gap' = gap + v₂(x_new) − v₂(c + x_new); at c ≡ 0 mod 2^a the drift is
  exactly 0 for every new element with v₂ < a (the L6 clone law).
- (d) Kill condition: desync density — ov_F and ov_A increment at
  interleaved points (~q−1 desyncs per q multiples of M), and if the desync
  repair (r ↦ r ± 1 re-CRT) loses the 2-gap at a positive density of repair
  points, every rung needs a fresh tune and the induction collapses back to
  the per-n search — dead.

## 3. THE RECOMMENDED FIRST STRIKE — ROUTE 2 (the carry collapse)

WHY: (i) it is the only route that converts the searched fluctuation into an
EXACT closed form — one law family kills F-ALLN-1 for ALL n ≥ 8 at once, no
covering argument, no induction bookkeeping; (ii) the calibration hard-points
it: CAL-3 proves the good-c sets already ARE 2-adic classes — the phenomenon
is a congruence law, the closed form exists and only needs minting; (iii) it
routes the deepest Arsenal laws (ErdosTernary2 digit bank + Erdos708Period's
no-primality forcing vpMulStep708 + vpf_char) — maximal Arsenal reuse, minimal
new machinery; (iv) Routes 1 and 3 are its natural fallbacks: the aligned
sub-lattice mean (Route 1) is the carry law averaged, and the drift-zero
stretch (Route 3) is the carry law transported — a Route-2 closed form feeds
both.

EXACT NEXT ACTIONS:
1. Extend `strategist_calib.py`: write gap(c) as pure floor-sums (Σ_k
   #{j ≤ m : qj ≡ −w mod 2^k}); cross-verify the closed form reproduces all 147
   rows (byte-parity with the direct-v₂ computation).
2. Solve the explicit-alignment decision problem: per (M, p, q, r) derive the
   deterministic c*(M,p,q,r) (read the good 2-adic class off the closed form);
   run a ZERO-SEARCH formula sweep n = 8..2000. Green sweep = the tuning lemma
   in closed form.
3. Mint `Erdos708Tuning.lean` (CI-only, zero sorry): `carryGap708` +
   the closed-form gap law + `erdos708_gap_exists : ∀ n ≥ 8, ∃ p q r c M,
   the four identities + 2-gap ≥ 1`, composed with the banked all-n spine
   `erdos708_alln_cover_bound` ⟹ `g(n) ≥ n+1 for every n ≥ 3` (n=3 classical
   ErSu59, n=4..7 the banked kernel rows, n ≥ 8 the tuning law) — the
   general-n ladder lower bound, unconditional. This also closes F-ALLN-3
   (the Lean minting of L1–L6 + the all-n theorem) at the same stroke.
4. CI submission of the tuning rung (campaign law: CI is the runner of
   record). F-ALLN-2 (the upper bound g(n) ≤ n+1, the equality law) stays a
   separate later rung — the superset/padding law `e708_superset_law` +
   composition law `e708_composition_law` are the already-banked upper-bound
   engines for it.
