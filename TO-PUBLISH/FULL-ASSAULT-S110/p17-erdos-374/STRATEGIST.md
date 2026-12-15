# FULL ASSAULT S110 — p17 — ERDŐS #374 STRATEGIST ROUTE MAP (C-17)

**Position read.** Kernel 33 (`Erdos374.lean`, CI 42527356579) + the S110 family
layer (`Erdos374_D3_Families.lean`, 21 theorems, sha 921de023…5c44f7) hold:
parity law both directions, prime exclusion, D₂ = squares census (≤ 400),
D₃ exact table (38 ≤ 250), D₄ witnesses (96), tail-absorption
(`tail_law`/`tail_law2`), 7 D₃ + 2 D₄ squarefree channels, the Ω(√n) D₃
floor (exactness-conditional), the census-scoped D₄ floor. Doubter B-17
scoped the one crack (243 = 3·9² ∈ D₃). Open: D₅/D₆ channels, the k=3-exclusion,
the global D₂ converse, the growth orders, |D₆| ≫ n.

---

## 1. THE ACTUAL TRUTH (one line)

**The parent ask stands because every landed law is witness-side or
census-scoped: F is defined by MINIMALITY, and minimality — the exclusion
"no shorter tuple" — is the entire unsolved content, exactly as the
√n-channel families can never reach the linear |D₆| ≫ n question.**

Two structural blockers, both named: (i) exactness F(u·s²) = k needs the
Erdős–Selfridge-shaped D₂ converse (kernel: census only to 400) plus the
k=3-exclusion (one known exception, 243); (ii) |D₆| ≫ n is a subset-XOR
covering-density statement (Kernel 33 §3 GF(2) reduction) nobody has bounded.

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE 1 — THE EXCLUSION KERNEL (band-parity geometry; kills imposters)

- **(a) Mechanism.** Prime bands descending from m: for a!·b!·m! = r² the
  Legendre-parity rows force, band by band, congruence conditions on b.
  Top band: every prime p ∈ (m/2, m] has v_p(a!) = 0, v_p(m!) = 1, so
  v_p(b!) must be odd, hence p ≤ b; Bertrand then forces **b > m/2**.
  Descending bands ((m/4, m/2], …) pin b into shrinking residue sets; for
  m = 3s² the constraint set collapses finitely with s = 9 the unique
  collision — the k=3-exclusion as a band-descent sieve.
- **(b) Arsenal routing.** `Erdos374.lean`: `vff_eq_vp_fact`, `vp_fact_bound`,
  `vp_fact3_bound`, `vp_fact4_bound`, `parRow4_iff`, `rowEqP_iff`,
  `even_vals_square`/`par_of_sq`. S110 layer: `tail_law2` (the b = m−1
  channel reduces to σ(m)). New module `Erdos374_K3Exclusion.lean`.
- **(c) First concrete lemma — THE TOP-BAND LAW (B1), already minted-verified
  this session:** for every 3-witness a < b < m with a!·b!·m! = r² and
  m ≥ 4: **b > m/2**. Engine receipt (this session, Legendre parity rows,
  all 44 three-witness m ≤ 250, including all 7 non-family kernel members and
  243 itself — witness (3, 241)): **0 violations**. Lean form: pure
  `vp_fact3_bound` + Bertrand (cited as glue; decidable bands ≤ 400
  battery-side).
- **(d) Kill condition.** Engine census to N = 10⁴ finds a second
  3s²-exception in a pattern defeating band descent (infinite collision
  family), or band constraints stall at b ∈ (m/2, m) without closure — then
  the exclusion rescope-or-die, escalate Route 3.

### ROUTE 2 — THE D₅/D₆ CASCADE (composition; mints new depth)

- **(a) Mechanism.** Squarefree-Multiple Family Law iterated: prefix
  (a,b,c[,d]) with ∏aᵢ!·u = square ⟹ m = u·s² carries F(m) ≤ 5 (≤ 6).
  Channel arithmetic (verified this session): sf(2!·3!·5!) = 10 →
  **m = 10s²: F ≤ 5**; sf(2!·3!·5!·7!) = 14 → **m = 14s²: F ≤ 6** (tuple
  (2,3,5,7,m−1,m) — a 6-tuple, the first D₆-side infinite channel);
  sf(2!·3!·5!·7!·11!) = 22 → m = 22s²: F ≤ 7, which CORPUS FORBIDS
  (D_k = ∅ for k > 6) — so 22s² owns a shorter witness: a built-in probe.
  The trap the doubter named is already live: 10 ∈ D₃ (witness 6!·7!·10! =
  (10!)², re-verified this session) — the u = 10 channel breaks exactness
  at s = 1 exactly like 243.
- **(b) Arsenal routing.** S110: `tail_law2` (depth-(k) tail collapse),
  `d3_family_member`/`d4_family_member` pattern → new `d5_family_member`,
  `d6_family_member`; Kernel 33 squarefree-part extraction (parity law);
  engine culture: `doubter374_engine.py` position tables + binary search,
  #1108 pair-XOR hash (`problem1108-subset-kernel` transferred, Kernel 33 §3).
- **(c) First concrete lemma.** **D₆ WITNESS CHANNEL:** for every s ≥ 1,
  `2!·3!·5!·7!·(14·s²) = (10080·s)²` (this session: 2!·3!·5!·7! =
  2⁹·3⁴·5²·7, so ×14s² = 2¹⁰·3⁴·5²·7²·s² = (2⁵·3²·5·7·s)² = (10080·s)²)
  ⟹ F(14s²) ≤ 6, hence |D₆ ∩ [1,n]| ≥ (witness-side) ⌊√(n/14)⌋ — the first
  depth-6 channel statement, witness-side honest.
- **(d) Kill condition.** Exactness trap at scale: if EVERY cheap channel
  member lands in D₃∪D₄ (the 10s²/243 disease generalized — engine census
  to 10⁴ decides), the cascade mints zero new level-set members and Route 2
  is a witness-side shell — pivot to Route 1 exclusions first.

### ROUTE 3 — THE D₂ CONVERSE IMPORT (Erdős–Selfridge kernelization)

- **(a) Mechanism.** Bank the global law "∏_{i=a+1}^{m} i never a square for
  m ≥ a+2" (Erdős–Selfridge, square case) as a named corpus-classical law
  — classical = GLUE per campaign law, never the core mechanism — then
  complete every conditional floor: D₃ floor and Σ_u ⌊√(n/u)⌋ − 7 combined
  floor become unconditional; D₂ = {n²} global closes the kernel's own
  census-to-400 debt.
- **(b) Arsenal routing.** Kernel 33: `erdos374_D2_law` (census form ≤ 250),
  `d2_census_decide`, `d2w_iff`; S110: `d3_growth_floor` hypothesis side;
  new `Erdos374_D2Converse.lean` wrapping the imported law + the
  conditional→unconditional adapters. No new core mechanism — this route's
  product is a completion service for Routes 1–2.
- **(c) First concrete lemma.** **D₂ CONVERSE ADAPTER:** assuming the named
  classical law L_ES, for all m: F(m) = 2 ⟺ m is a square — and hence for
  every non-square u·s²: F(u·s²) ≥ 3 unconditionally. (One Lean theorem,
  `tail_law` + L_ES, zero census window.)
- **(d) Kill condition.** Boss's law itself: a classical theorem as CORE
  mechanism is forbidden — Route 3 dies the moment it claims to PROVE the
  converse rather than import glue; and the k ≥ 3 exclusions are NOT
  reducible to E–S (the 243 exception proves the reduction false at k = 3),
  so Route 3 alone lifts no D₄/D₅/D₆ floor.

## 3. THE RECOMMENDED FIRST STRIKE

**ROUTE 1 — the exclusion kernel, entry via the Top-Band Law B1.**

**Why.** (i) It is the doubter's own named first front (the 243 repair
explicitly requests it). (ii) It is the only route that converts a banked
census-scoped law into an unconditional one (the D₄ floor) — highest
conversion value per theorem. (iii) Route 2's cascade INHERITS the same
exclusion debt (the doubter: "a k=4-exclusion is needed — scope it BEFORE
stating floors"; the 10 ∈ D₃ trap at s = 1, verified this session, is the
first casualty) — so the band-descent machinery of Route 1 is the
prerequisite lever for any honest Route 2 statement. (iv) Route 3 is
glue-only by campaign law and lifts nothing at k ≥ 3. B1 is already
engine-verified (44/44 witnesses ≤ 250, zero violations) — the route opens
with a banked law, not a hope.

**Exact next action.** Extend `doubter374_engine.py` (pair-XOR hash rows,
N: 10³ → 10⁴) to output the full exception sets E₃ = {s : 3s² ∈ D₃},
E₁₅ = {s : 15s² ∈ D≤3}, and every 3-witness's b-position histogram
(expected: b ∈ (m/2, m) throughout — B1 at 10⁴ scale); then mint
`Erdos374_K3Exclusion.lean` opening with B1 (statement: `∀ a b m r, a < b →
b < m → 4 ≤ m → fact a * fact b * fact m = r*r → m/2 < b`, proof:
`vp_fact3_bound` band algebra + Bertrand-as-glue) and descend the bands
((m/4, m/2], (m/8, m/4], …) toward F(3s²) = 4 for all s ≠ 9.

---
*Strategist receipts this session: channel arithmetic u ∈ {10, 14, 22}
(prefixes (2,3,5), (2,3,5,7), (2,3,5,7,11)), 6!·7!·10! = (10!)², and the
B1 top-band law 0/44 violations ≤ 250 — all in-session python3, logged in
the bash transcript of C-17.*
