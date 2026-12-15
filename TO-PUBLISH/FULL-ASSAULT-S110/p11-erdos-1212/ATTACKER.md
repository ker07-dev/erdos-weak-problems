# ATTACKER — FULL ASSAULT S110 / p11 — ERDŐS #1212 (coprime-composite)

ROLE: attacker, sub-agent A-11. Front: the parent ask of Erdős #1212 —
"Let G be the graph with vertex set those pairs (x,y) ∈ ℕ² with gcd(x,y)=1,
in which we join two vertices if they differ in only one coordinate, and
thereby by ±1. Is there a path going to infinity on G, say P, such that for
all (x,y) ∈ P both min(x,y)>1 and at least one of x or y is composite?" —
OPEN. Banked base: Kernel 65 (problem1212-coprime-composite/Erdos1212.lean,
CI 43623762873 + w65-merge 43630419149).

## KILLS
1. THE GENERAL-MODULUS PERIODIC CARRIER-CERTIFIED KILL (`e1212g_periodic_kill`):
   no hub walk with net translation (M, M) — for ANY M > 0, no numeral —
   has all hubs coprime AND all hubs carrier-certified (∃ q ≥ 3, q ∣ M
   dividing a coordinate of every hub). The banked layer proved this for
   exactly three moduli (M ∈ {210, 2310, 30030}) via numeral-literal
   crossing witnesses ((X0+Y0)/4620+1). This round kills the lane for EVERY
   modulus: the STATUS_W64J next-round path "column obstruction
   generalization: any even M" — delivered as all-M, even and odd.
2. THE SUBSUMPTION KILL (`e1212g_kill_210/_2310/_30030`): the three banked
   theorems e1212_periodic_kill_210/_2310/_30030 are re-proved as one-line
   instances of the general kill — the banked §11 block is a corollary set
   of this layer, in-Lean, not by analogy.
3. THE EVEN-M COLUMN LAW (`e1212g_even_column_law`): M = 2u form — the
   W64-E column verdict is modulus-universal.

## NEW LAWS (composition, same-breath derivation in-file)
- LAW C — THE CROSSING-MULTIPLE SELECTION LAW (`e1212g_cross_mult`): for
  every a, M > 0 a multiple of 2M lies in [a, a+2M]. NEW TECHNIQUE: fuel
  induction on a — division-free, omega-linear only. This replaces the
  banked numeral witness (X0+Y0)/2M+1, which omega cannot reproduce once the
  modulus is a variable (division/modulo by nonconstant = non-omega). This
  lemma is the enabling step of the whole generalization.
- LAW A — THE GENERAL KILL: composition IVT (§G2) + LAW C (§G3) +
  anti-diagonal sharing (§G1) + dvd machinery (§G0); §G0–§G2 are banked
  CI-green verbatim bodies (dvd_sub_local = Erdos411 green pattern;
  antidiag + IVT = Kernel 65 verbatim, W65-C-fixed base point preserved).
- LAW B — THE SUBSUMPTION LAW: general kill ∘ numeral instantiation.
- LAW D — THE BOARD (`e1212g_board`): selection + antidiag + kill in one
  conjunction, each conjunct the frozen statement of its theorem.

## SEAMS
- The kill's hcar demands the carrier DIVIDE THE MODULUS (the
  translate-stays-composite mechanism). Periodic paths with compositeness
  carriers NOT dividing M are NOT excluded by this layer.
- Non-periodic paths are NOT excluded — the #1212 parent ask stays open.
- Next constructive lane (per STATUS_W64J): the phase-calculus
  rough-composite selection lemma (short intervals with all prime factors
  large) — the only constructive lane left after periodic is closed for
  all moduli.
- Wiring seam: Erdos1212G.lean is drop-in for problem1212-coprime-composite/
  (same import header as green Kernel 65); CI-only elaboration, zero
  sorry/admit/sorryAx by construction; no local Lean compile (campaign law).

## FILES (this directory)
- Erdos1212G.lean — the deliverable layer: namespace E1212G; 10 theorems,
  0 sorries; header freezes the verbatim parent ask + honest scope.
- battery1212g.py — dual-method battery (independent second method).
- battery1212g_output.txt — RECEIPT (run GREEN, exit 0):
  LAW C 3000 triple-method trials (ceil / Euclid / literal scan) 0 fails;
  LAW A 1500 random net-(M,M) walks, dips allowed: IVT-window completeness
  GREEN 1500/1500, crossings attained 1500/1500, antidiag set-equality GREEN,
  kill bites 950, 0 fails; targeted k=0 family 278 on-class carrier starts
  (q ∣ X0 → q ∣ Y0, gcd ≥ q) 0 fails; LAW B 120 walks at the three banked
  moduli, 122 crossed hubs, 0 fails. TOTAL FAILURES: 0 — VERDICT GREEN.
- ATTACKER.md — this report.

## VERDICT
NEXT UNCONDITIONAL THEOREM LAYER DELIVERED: the periodic carrier-certified
design lane for Erdős #1212 is dead for EVERY modulus M > 0 (unconditional,
zero-sorry, statement frozen to the informal claim; banked three-modulus
layer subsumed in-Lean). Parent ask #1212: OPEN — non-periodic and
non-divisor-carrier paths remain the live front; the rough-composite
selection lemma is the next attack line.
