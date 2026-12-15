# STRATEGIST.md — FULL ASSAULT S110, p07 (C-07): ERDŐS #686 — THE ROUTE MAP
Target: the k=5 SQUARE classification (all-k channel is banked: zero-sorry `erdos686_allk`).
Position read from ATTACKER.md/DOUBTER.md + lane-05 (Erdos686K2Class, Erdos686K3, Erdos686GeneralK,
battery686gk/univ/ak, engine686k3_census) + this round's verification receipt (python, below).

## 0. VERIFICATION RECEIPT (this strategist, one run, dual-method where cited)
- k=3 square witnesses EXIST (n<80, m<2500): (47,1)N=70², (13,4)N=4², (25,11)N=3²,
  (1679,4)N=4756², (1679,13)N=1189² — 5. k=4 square witnesses EXIST:
  (1679,32) N=2378² = 4·1189² via the gap-one Pell solution W(1679)=2378·W(32)−1
  (W(x)=x²+5x+5; P₄(x)=W(x)²−1 verified). k=5: 0 witnesses (n<60, m<1500).
- 1+4 alignment (u=r²v ∧ P₄(u)P₄(v)=□): 0 hits r<26, v<150. 2+3 alignment
  (k=2 square (m,n) ∧ P₃(m+2)P₃(n+2)=□): 0 hits over the 15 k=2 squares n<25, m<900.
- k=2 square t-family in band: 10,14,…,58 (=chev a₁-layer y≡2 mod 4), 99,195 (=a₂=4v²−1).
- PARITY SIEVE (necessary classes for a k=5 square witness): v₂(P₅) parity splits
  15/32 residues, v₃ splits 15/27, v₅ splits 105/125 → allowed pair fractions
  735/1024, 585/729, 15225/15625 (CRT-combined ≈ 0.56) — non-vacuous, no single prime
  kills alone (both parities occur per prime).
- LINEAR CAP: N = P₅(m)/P₅(n) ≥ ((m+1)/(n+5))⁵ (0 violations; proof = the five
  cross-multiplications (m+i)(n+5) ≥ (m+1)(n+i), i=1..5). For t ≤ 600: m ≤ 12.92·(n+5)
  (asymptotically tight: m/n → t^{2/5}).
- Diagonal law: for any prime q, m ≡ n (mod q) ⇒ the ratio is a QR mod q — NO local
  Legendre obstruction can exist at ANY k. Empty-battery explainers must be global.

## 1. THE ACTUAL TRUTH (one line)
The k=5 square classification stands because every closure mechanism the campaign owns
terminates at k=4: the Pell divisor-oracle requires a polynomial square-form 2^a·P_k(x)=W(x)²−c,
which exists exactly at k ∈ {2,4} (banked scarcity law; k=5 is odd-degree — dead by parity),
the census found witnesses at k=2/k=3/k=4 but 0 at k=5 (evidence ≠ proof), and no local
character obstruction can even in principle exist (diagonal law) — so at k=5 the square
equation P₅(m)=t²P₅(n) is pure genus-2 geometry: no unit/oracle group to generate witnesses,
no invariant to forbid them, and every reduction (per-n curve y²=P₅(n)P₅(x), the c-family
quintic y²=∏(cΛ/(n+i)+1), the 1+4 and 2+3 alignments) re-lands on the SAME genus-2 wall.

## 2. THREE INCOMPATIBLE ATTACK ROUTES
### ROUTE 1 — THE SPLIT-ALIGNMENT ORACLE HUNT (∃ arm: find the first k=5 square witness)
- (a) MECHANISM: transplant the k=4 Pell oracle into k=5 through the composition lattice.
  Sufficiency: 5 = 1+4 with u = r²v ∧ P₄(u) = q²P₄(v) gives RepK 5 (qr)² (r²v−1) (v−1)
  (the k=1 quotient is exactly the square r²); and 5 = 2+3 with RepK 2 t² m n ∧
  P₃(m+2)P₃(n+2) = s² gives RepK 5 (ts)² m n. The k=4 side is oracle-solvable:
  (qW(v)−W(u))(qW(v)+W(u)) = q²−1 (divisor-pair seal per q); substituting u = r²v
  COLLAPSES the alignment to the banked Pell-cap parabola: 4U+5 = □ with
  r² = (√(4U+5)−5)/(2v) — the exact 4Y+5 object battery686univ already scanned.
- (b) ARSENAL: Erdos686AllK (Pk_split, Pk_compose, repk_compose, erdos686_allk_cfamily);
  Erdos686K2Class (chev chain, mutual-pair descent, gap laws, the airtight t≤1000
  divisor-pair seal — the method to clone); Erdos686K3 (k=3 square witness laws, the
  chain law; the witness list above is the alignment substrate); Erdos686GeneralK
  (P₄ = W²−1 square-form channel, the divisor oracle); battery686gk T8b glue identity
  (node 1679 serves the k=3 and k=4 squares simultaneously); battery686univ (4Y+5
  Pell-cap parabola scan, j ≤ 60).
- (c) FIRST CONCRETE LEMMA: `k5_square_of_align14` : W(r*r*v)^2 - q*q*W(v)^2 = 1 - q*q →
  RepK 5 ((q*r)*(q*r)) (r*r*v-1) (v-1) — one Pk_split + repk_compose application (ring;
  sizes by omega). Twin: `k5_square_of_align23` (2+3 form). Both are one-line laws today.
- (d) KILL CONDITION: a hit (r,v,q) or (m,n,t,s) = the FIRST k=5 SQUARE WITNESS —
  the ∃ arm closes, the classification flips nonempty (the k=3 precedent: census found
  4 where the form analysis said nothing). Negative output: certified-empty decomposable
  subfamilies to stated depth — the channel narrows to non-decomposable witnesses.

### ROUTE 2 — THE GENUS-2 GLOBAL DESCENT (∄ arm: prove P₅(m)P₅(n) is never a square)
- (a) MECHANISM: a uniform mixed 2·3·5-adic parity invariant, the two-block
  Erdős–Selfridge transplant. The k=5-exclusive levers: in every 5-window the maximal
  2-adic valuation is attained by a UNIQUE term (two tied terms force a strictly-between
  higher-valuation term — the between-them argument); exactly one multiple of 5 per
  window (v₅ = valuation of that unique term); v₃ structure mod 27. WARNING (verified):
  two-block squares DO exist at k=3 — the invariant must be 5-specific or it dies.
- (b) ARSENAL: Erdos686AllK (dvd_window, Pk_succ, Pk_shift — the valuation spine);
  Erdos686GeneralK (window laws); CardinalWorldsV2.v2r / ErdosTernary2 carryAtPos
  (Boss's 2-adic depth reader as the valuation-law substrate — the bridge pattern);
  battery686ak T8 root-matching engine (promoted from census to theorem: the
  residue-forcing lemma behind it is dvd_window).
- (c) FIRST CONCRETE LEMMA: `k5_unique_max_v2` (decide table mod 32 + interval argument),
  then `k5_parity_sieve` : RepK 5 (t*t) m n → (m mod 32, n mod 32) ∈ Allowed₂ ∧
  (m mod 27, n mod 27) ∈ Allowed₃ ∧ (m mod 125, n mod 125) ∈ Allowed₅ — finite decide
  tables (fractions 735/1024 · 585/729 · 15225/15625, this round's receipt).
- (d) KILL CONDITION: the CRT lattice over 2^a·3^b·5^c proves the allowed set EMPTY →
  `erdos686_k5_nosquare` (full ∄ classification, one theorem). OR the lattice exhibits
  a parity-legal pair — then Route 2 dies honestly, the local avenue is closed forever,
  and the front flips all weight to Route 1 (the sieve survives as a band-accelerator).

### ROUTE 3 — THE BAND-TO-KERNEL LIFT (∄-in-box arm: the certified band becomes a Lean theorem)
- (a) MECHANISM: certificate reflection. Per fixed n, a k=5 square witness forces:
  (i) m ≡ explicit residues mod the odd-exponent kernel of P₅(n) (root-matching, derivable
  in Lean from dvd_window); (ii) the LINEAR CAP m ≤ ⌈t^{2/5}⌉·(n+5) from
  N ≥ ((m+1)/(n+5))⁵. The per-n candidate list shrinks from the global m ≤ 7787 cap to
  ~12.9·n cells, sieve-filtered ~2×; python emits per-n certificates; Lean re-checks each
  by kernel decide on small equalities — the Erdos686AllK §5b edge-receipt pattern, scaled.
- (b) ARSENAL: Erdos686AllK (RepK, dvd_window, the decide-receipt architecture);
  ErdosTernary2 / CardinalWorldsV2 (the arsenal-bridge certificate-checker pattern);
  battery686ak T8 (the engine whose output is being lifted); the CI-only compile gate.
- (c) FIRST CONCRETE LEMMA: `k5_linear_cap` : RepK 5 N m n → (m+1)^5 ≤ N·(n+5)^5 —
  five lines (the i=1..5 cross-multiplications, each omega+ring off Pk_succ); then
  `erdos686_k5_square_band_empty : ∀ t ≤ 600, ∀ n ≤ 600, ¬∃ m, RepK 5 (t*t) m n`.
- (d) KILL CONDITION: the theorem lands zero-sorry (band banked in Lean — doubter
  hardening note #4 discharged); the lattice method then extends the band ~10×/round at
  constant compute (cap + sieve replace the brute 360k-cell grid).

## 3. THE RECOMMENDED FIRST STRIKE
ROUTE 3, first slice = the parity sieve + linear cap + boxed Lean emptiness. WHY: zero
mathematical risk (the band's emptiness is already dual-certified by disjoint methods;
only the Lean layer is missing — the exact layer-gap this front just closed for the
All-K law); its two minted lemmas are the shared substrate (the sieve is Route 2's first
rung; the cap collapses Route 1's hunt lattice ~50×); decide-receipts only, CI-only.
NEXT ACTION (one round): python the mod-32/27/125 tables + per-n candidate counts under
the cap; write `Erdos686K5Square.lean` (namespace Erdos686K5S: `k5_linear_cap`,
`k5_residue_sieve`, `erdos686_k5_square_band_empty` + edge receipts; 0 sorry, decide
only, Arsenal imports ErdosTernary2/CardinalWorlds/V2) + `battery686k5sq.py` (dual:
root-matched ∥ cap+sieve lattice); CI copy to erdos-weak-problems/problem686-pell-ratio/.
Second round fires Route 1's alignment hunt on the collapsed lattice (the 4U+5 parabola
re-scan under the cap), keeping Route 2's lattice computation running as the ∄-probe.
