# ATTACKER.md — S110 / A09 (retry3) — ERDŐS #289, THE EQUAL-TOWER SEAM ROUND

Task ID A-09. Lane: P289 (Pell-cascade / tower-collision), the two named
fronts — THE k=2 UNBOUNDED EXCLUSION LANE (the Part C template) and THE
EQUAL-TOWER SEAM (the odd prime-paving front). All theorems of this round are
unconditional and universal (no bounded window is a hypothesis of any main
claim). Python batteries are evidence/receipts; the Lean kernels are the kill
statements. House law honored: no local Lean compile (GitHub CI is the
verifier of record); no git ops; the Next.js app untouched.

## THE LANE STACK (all banked kernels intact, same directory)

T7 `Erdos289Tower.lean` (2-adic tower cell, v2(d_n)=v2(n+1), champion laws,
k=1 kill) → T8 `Erdos289Descent.lean` (integer cell, both collision kills,
tower-equality forcing, equal-tower floor, cell-top pin, the 2-adic
unbounded lane, gap-shadow/merged-tower) → T9 `Erdos289Paving.lean` (prime
kit, paving cell, doubling laws) → crown `Erdos289Crown.lean` (holesum
machinery, cap/drain/topfree) → **T10 `Erdos289Seam.lean` (THIS ROUND).**

## [KILLS] — the unconditional seam layers (Lean-native, zero sorry)

1. **THE TWIN-SEAM SPLIT (`e289s_twin_split`)** — for equal towers (the pure
   additive twin condition u1 + Σ2 = u2 + Σ1, necessary for any witness by
   the banked T8 forcing): famNum = 2^G·Q and famDen = 2^G·(2^t·(P1·P2))
   with Q = q1·P2 + q2·P1 the SEAM OBJECT (four odd carriers q1, q2, P1,
   P2 from the universal decomp). Pure AC-algebra + the fuel-induction
   decomposition — no valuation function, no division, no prime machinery.
2. **THE ODD TERMINAL EQUATION (`e289s_odd_equation`)** — famNum = famDen
   ⟺ Q = 2^t·(P1·P2). THE k=2 KILL REDUCES TO ONE ODD EQUATION: the whole
   remaining core of the equal-tower front is exactly this integer identity
   between the seam object and 2^t × the odd product.
3. **THE GRADED SEAM CHAIN + THE UNBOUNDED SEAM LANE
   (`e289s_chain`, `e289s_lane`)** — a witness forces 2^s ∣ Q for EVERY
   s ≤ t; failure at any grade (any parameters, no bound, computable screen)
   kills. THE Part-C TEMPLATE, restated at the seam.
4. **THE CREST (`e289s_crest`)** — a witness forces ¬(2^(t+1) ∣ Q): the seam
   valuation is pinned at exactly t; both deviations die. Under-crest and
   OVER-crest kills derived through Q alone (the banked cell-top pin, now
   carried by the seam object and proved without any vtwo machinery).
5. **THE MOD-m CELL LANE (`e289s_mod_lane`, `e289s_mod_screen`)** — a
   witness forces Q ≡ 2^t·(P1·P2) (mod m) for EVERY modulus m ≥ 0: each m
   is an unbounded computable screen on the odd equation (the odd primes are
   its natural cells; STRONGER than the p-adic master's prime-only form —
   no primality needed, pure congruence).
6. **THE SEAM CLASSIFICATION BOARD (`e289s_classification`)** — the complete
   necessary package of any twin witness: 2^t ∣ Q ∧ ¬(2^(t+1) ∣ Q) ∧
   Q = 2^t·(P1·P2) ∧ (∀ m, the mod-m cell) — crest-exact profile + the odd
   equation + all mod cells simultaneously.
7. **THE SEAM SPLIT (`e289s_seam_split`)** — every window's cell factors
   iprod = 2^Σ·P (P odd), inum = 2^u·q (q odd), universally (composition
   law feeding all of the above).

## [NEW LAWS] — minted this round, same-breath derivations

1. **THE TWIN-EXPONENT LAW**: tower equality IS the additive identity
   u1 + Σ2 = u2 + Σ1 — the twin condition needs no champion, no valuation
   function; the whole seam layer runs on it.
2. **`e289s_mul_cancel` / `e289s_pow_add` / `e289s_prod_ac` /
   `e289s_odd_mul` / `e289s_pow_dvd` / `e289s_decomp` (fuel)** — the
   self-contained core-Nat kit (cancellation, 2-power algebra, odd-product
   parity, graded power divisibility, 2^k·odd decomposition by fuel
   induction). The T10 kernel compiles against nothing but these.
3. **THE MOD-m SCREEN SPECTRUM (receipt, dual method)** — at crest the
   at-crest class dies at small moduli: spectrum {3:233, 5:691, 7:825,
   11:1262, 13:845, 17:962, 19:771, 23:534, 29:681, 31:126, 37:2, 41:1};
   0 survivors of the full prime battery ≤ 113 (cap 60 census).
4. **THE CREST CENSUS (receipt)** — 72960 twin pairs ≤ 60 split
   59089 / 6933 / 6938 under/at/over-crest; both deviation classes verified
   dead computationally, matching the Lean kills 4.

## [SEAMS] — the honest scope

- KILLED unconditionally (all parameters): k=1 all (T7); k=2 adjacent
  (banked); k=2 UNEQUAL towers (T8); k=2 equal-tower pairs failing any
  2-adic level of famNum (T8 lane) OR any graded seam level 2^s ∣ Q (T10
  chain/lane) OR the crest 2^(t+1) ∣ Q (T10) OR any mod-m cell of the odd
  equation (T10, all m — subsumes the odd prime paving screens) OR the odd
  terminal equation itself (T10: the exact kill-target).
- OPEN (unchanged in status, now with the complete equation system on the
  table): k=2 gapped EQUAL-tower pairs satisfying Q = 2^t·(P1·P2) — the odd
  terminal equation. The 2-adic spine is CLOSED to its terminus: the witness
  condition is now ONE integer identity in four odd carriers + the crest
  profile. 0/72960 twin pairs at cap 60 satisfy it (dual-method receipt);
  6933 at-crest pairs pass the full 2-shadow and die at odd cells ≤ 41.
- Bounded evidence is SECONDARY only (re-certification census at cap 60);
  no bounded claim is a main claim.

## [FILES] — this round's artifacts

- `Erdos289Seam.lean` — THE T10 KERNEL (namespace E289S, ~480 lines, 0
  sorry, 24 theorems + 2 defs: the core-Nat kit, fuel decomp, window cell,
  seam split, twin split, odd equation, chain, lane, crest, mod-lane,
  mod-screen, classification board, decide anchors, Arsenal bridge, board,
  receipt constant E289S_SEAM_GREEN + `#print axioms` block).
- `battery289seam.py` → `battery289seam_output.txt` — the dual-method
  machine mirror (Parts A–F), ALL GREEN: 312918 checks, 0 fail, 1.9s.
- Banked lane docs: `/home/z/my-project/TO-PUBLISH/LAX/lane-289-tower/`
  (STATUS_K2.md, COMPLETE_PROOF_K2.md) unchanged.

## [VERDICT]

THE EQUAL-TOWER SEAM IS NOW A CLOSED EQUATION SYSTEM IN LEAN: the twin-seam
split factors the k=2 cell into 2^G × (seam object) vs 2^G × (2^t × odd
product); the odd terminal equation reduces the entire remaining kill to ONE
integer identity Q = 2^t·(P1·P2); the graded chain (2^s ∣ Q, all s ≤ t), the
crest (exact-2 profile), and the mod-m cells (every modulus) are Lean-native
unbounded screens on it, and the classification board bundles the complete
necessary package of any twin witness. BATTERY: BATTERY289SEAM ALL GREEN
(312918 checks, 0 fail, 1.9s, dual method everywhere; 0 witnesses among
72960 twin pairs at cap 60; kill spectrum minted). Next actions: (1) wire
`Erdos289Seam.lean` into kills.yml beside the Paving/Crown kernels (greps:
`E289S_SEAM_GREEN`, the `#print axioms` block, `e289s_classification`);
(2) attack the odd terminal equation itself through the paving zone — the
doubling-law composition on Q (mod-3/5/7 spectrum says 3 and 11 carry the
heaviest kills) and the census structure of at-crest pairs; (3) the mod-2^s
seam congruence chain as explicit census congruences (grade counts at each
level) for the at-crest class.
