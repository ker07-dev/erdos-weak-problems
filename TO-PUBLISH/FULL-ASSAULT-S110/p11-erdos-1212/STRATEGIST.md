# STRATEGIST — FULL ASSAULT S110 / p11 — ERDŐS #1212 — THE ROUTE MAP

ROLE: strategist C-11, cold-frame route architect. Inputs read: ATTACKER.md,
DOUBTER.md (verdict GREEN, all moduli), Erdos1212G.lean (S110 layer),
problem1212-coprime-composite/Erdos1212.lean (banked Kernel 65), DERIVATION.md,
STATUS_W64J.md, problem291-harmonic-gcd/Erdos291.lean (lcm ladder), problem142
L-BP receipts. Parent ask #1212: OPEN.

## 1. THE ACTUAL TRUTH

The parent ask stands because nothing forces an infinite path's composite hubs
onto a fixed modulus lattice: the S110 kill fires only at crossed hubs whose
carriers divide the walk modulus (hcar: q ∣ M) — non-periodic ascents and
per-period fresh non-divisor carriers never guarantee a crossing where the
moduli-free anti-diagonal law can share a carrier and break coprimality.

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE 1 — THE FABRICATED ROUGH-COMPOSITE LADDER (constructive YES)
- (a) MECHANISM: explicit construction, no density. The two-phase ladder
  (x-phase of (q_min−3)/2 certified moves, CRT y-restore — DERIVATION.md
  round-2) with phase-ends FABRICATED as products of window primes placed by
  Bertrand windows instead of sieve-found rough numbers — the
  Jacobsthal/Mertens gap is bypassed by building the rough composite where
  the ladder needs it, under the self-consistency invariant x < q_min(y)/2.
- (b) ARSENAL ROUTING: Kernel 65 §6 phase-law instances
  (phase203_sweep / phase203_coprime — the engine-corrected (q−3)/2 landing
  law) + §7 p103/p105 two-phase witness scaffolds (the certified data
  pattern); Erdos1212G §G3 e1212g_cross_mult (the division-free
  window-selection engine — same selection-law shape, repurposed from
  crossing multiples to phase-end placement); problem142-ap-free L-BP
  (Bertrand in-package: prime q ∈ (2L, 4L]; sieve + binomial magnitude
  chain, battery-green) as the prime source; §9 ErdosTernary2/
  CardinalWorlds bridge as CI-clean glue.
- (c) FIRST CONCRETE LEMMA: `e1212n_rough_window` — for every B and every
  certified window of length (q_min(y)−3)/2 under the ladder invariant, an odd
  composite phase-end with least prime factor > B exists inside it: L-BP
  twice (q ∈ (2B, 4B] and the cofactor r in its Bertrand window), the ±2
  phase slack absorbing the product's factor-2 range.
- (d) KILL CONDITION: the assembled infinite ladder ⇒ FULL YES for #1212 —
  parent ask closed positively, kernel promotion with the phase pattern as
  the certificate.

### ROUTE 2 — THE SCALED-MODULUS LCM KILL (negative; the non-divisor seam)
- (a) MECHANISM: multi-period aggregation. P = L periods of a net-(M, M)
  walk form ONE net-(M·L, M·L) walk; LAW C at the scaled modulus puts a
  crossed hub with (X+Y) ≡ 0 mod 2·M·L in the widened window; every carrier
  q ≤ C divides L (lcm ladder), hence divides X+Y at the crossed hub — the
  banked anti-diagonal law shares it to both coordinates — coprimality
  dies. The carrier need NOT divide M: the exact seam S110 left open, dead
  for every bounded carrier class.
- (b) ARSENAL ROUTING: Erdos1212G verbatim and modulus-parametric — §G0
  dvd_sub_local, §G1 e1212g_antidiag, §G2 e1212g_ivt, §G3
  e1212g_cross_mult (all take M as a variable: M := M·L is drop-in), §G4
  e1212g_periodic_kill as the engine; problem291-harmonic-gcd/Erdos291.lean
  `e291_LN_dvd` (banked CI-green, same import header as Kernel 65: every k
  with 1 ≤ k ≤ C divides LN C — the in-package lcm ladder; zero Mathlib).
- (c) FIRST CONCRETE LEMMA: `e1212h_bounded_carrier_kill` — no ±2-step walk
  with net (M·L, M·L), all hubs coprime, all carriers bounded 3 ≤ q ≤ C,
  even start-sum: one application of e1212g_periodic_kill at modulus M·L,
  hcar built from q ≤ C → q ∣ LN C (e291_LN_dvd) → q ∣ M·L (dvd_trans +
  mul witness). Stack with the DOUBTER hS0-removal note (odd-carrier
  crossing) to drop the even-start-sum hypothesis.
- (d) KILL CONDITION: every periodic design with carriers from any fixed
  bounded (finite/sieve) carrier set — divisor or non-divisor — is dead for
  every modulus and every carrier bound C. Residual: per-period fresh
  unbounded carriers (Route 3) and non-periodic paths (Routes 1/3).

### ROUTE 3 — THE SKELETON-FORCING DECOMPOSITION (negative; non-periodic)
- (a) MECHANISM: discrete-geometry forcing, no density. adj_parity_flip
  splices every infinite habitat path to its odd-odd B-hubs — an infinite
  ±2 one-coordinate walk on composite coprime hubs; pigeonhole on residues
  mod 2M extracts finite sub-walks with net (M, M); if compositeness inside
  the extracted piece is forced to recur through a bounded carrier class,
  Route 2's scaled kill fires on the piece.
- (b) ARSENAL ROUTING: Kernel 65 §2–§4 structural habitat laws (deg_table
  ≤ 4, adj_one_coord, adj_parity_flip, habitat_anchor_rows — the B-hub
  skeleton engine) + §8 directed_death / §7 comp925_closed as finite-cutoff
  calibration; Erdos1212G §G2 IVT + §G4 kill as terminal consumer; classic
  glue = pigeonhole only.
- (c) FIRST CONCRETE LEMMA: `e1212f_skeleton` — every infinite path in the
  habitat (gcd = 1, min > 1, a composite coordinate at every vertex)
  splices to a ±2 one-coordinate B-hub walk with all hubs odd-odd,
  composite, coprime (evens are auto-composite intermediates;
  adj_parity_flip + habitat laws, the p103 shape globalized).
- (d) KILL CONDITION: the forcing step (compositeness recurrence in residue
  classes ⇒ bounded carriers on an extracted net-(M, M) piece) hands the
  piece to the general kill ⇒ parent ask closed NO; if forcing fails, the
  SAME skeleton is Route 1's ladder object — the front splits precisely on
  the forcing question.

## 3. THE RECOMMENDED FIRST STRIKE — ROUTE 2

WHY: the only route with zero new mathematics — pure instantiation of the
dual-verified S110 layer (GREEN, doubter-probed at 104 moduli) — converting
the largest honest seam (non-divisor carriers, bounded classes) into a
frozen unconditional theorem in one file; Routes 1 and 3 need new
fabrication/forcing lemmas with unbounded CI cost. Route 2 banks ground
that both other routes then stand on (Route 3 consumes its kill; Route 1
must dodge its carrier bounds).

EXACT NEXT ACTION: write Erdos1212H.lean (namespace E1212H; drop-in for
problem1212-coprime-composite/, same import header as Kernel 65/G plus the
Erdos291 kernel; zero sorry/admit/sorryAx; CI-only):
1. `e1212h_cross_mult_L` — LAW C at scaled modulus M·L (the §G3 fuel body
   verbatim with M := M·L);
2. `e1212h_bounded_carrier_kill` — e1212g_periodic_kill (M·L) with hcar
   from e291_LN_dvd + Nat.dvd_trans + mul-witness glue;
3. `e1212h_board` — the frozen conjunction.
Then battery1212h.py (random net-(M·L, M·L) walks at fresh moduli with
bounded carriers, L = lcm(1..C) to keep magnitudes sane; kill-bite census;
odd-M vacuity line) + doubter re-probe + CI elaboration + `#print axioms`
receipt for E1212H. One round, ≤ 3 theorems, zero new mechanism.
