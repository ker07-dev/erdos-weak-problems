# STRATEGIST — C-02 — FULL ASSAULT S110 — ERDŐS #1056: THE ROUTE MAP

**Role: STRATEGIST (cold-frame route architect). Target: the open core — M(p) unboundedness
(sup M = ∞ ⟺ k-systems for arbitrarily large k). Standing record: the S110 event-class
register (E1–E7, ATTACKER.md), the collision-floor law F1 (sharp at 2), the infinite
single-event families F8/F9/F10/F10e (Schur occupations), the k-ladder k = 2..13 (frontier
p₁₃ = 2374649, M = 14).**

---

## 1. THE ACTUAL TRUTH (one line)

**M unboundedness stands because every banked mechanism — Schur's argument, Lemma FF, the
families F8/F9/F10/F10e — forces exactly ONE event per prime (infinitude of PRIMES, never
accumulation of EVENTS on one prime), while event-stacking on a single prime is the
collision phenomenon itself (the open core, circular): no unconditional mechanism, classical
or Arsenal, forces even two events on one prime — yet stacks exist in nature (23: B=2,
61: B=3, 661: B=4, 2374649: 8 events), so the wall is a forcing wall, not an existence wall.**

The measured texture behind the wall: the chain is ~63% injective (C/(p−1) → 1−e⁻¹, the
Poisson(1) signature), so M(p) is a random-map load statistic with predicted growth
~ log p/log log p — the unboundedness conjecture is an equidistribution statement for j! mod p,
and that layer does not exist. The register E1 (mult(1) = 2 + c + 2A₊ + B) converts the core
into exact arithmetic: **sup M = ∞ ⟺ sup(c + 2A₊ + B) = ∞ on the +1 channel (same for the
−1/general channels) ⟺ the stack ladder D_k is unbounded**, where D_k := "some prime carries
k family-events". The banked census already certifies the ladder to rung 8 (2374649:
A₋=5, B=3, mult(−1)=14) — all finite instances, zero forcing.

---

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE 1 — THE DOUBLE-DIVISOR STACK LADDER (register-composition mechanism)

- **(a) Mechanism.** Primes dividing **two or more** n!±1 (n interior, any sign/parity) stack
  family-events on ONE prime; the S110 register E1/E2 converts each stack level into exact
  class arithmetic (even n stack → B-stack → mult(1) = 2 + c + B, mult(−1) = 1 + c′ + B;
  odd n stack with n! ≡ 1 → A₊-stack). The stack ladder: D_k (a prime with k stacked events)
  ⟹ M ≥ k + 2. The tail law: p | n!±1 ∧ p | m!±1 ⟺ the tail interval product
  ∏[n+1, m] ≡ ±1 (mod p) — **stacking IS adjacent unit-interval composition on one prime**.
  Verified instances (this session, python): 23 | 4!−1 ∧ 23 | 8!−1 (B=2, M=5 — the banked
  k=4 witness read-out IS the stack); 61 | 8!+1 ∧ 61 | 16!+1 (B=3, M=5); 661 (B=4);
  3011 (A₊=4); 71 (A₋=3); 2374649 (5 A₋ + 3 B = 8 events).
- **(b) Arsenal routing.** `FI_Base` (factmod oracle) + `FI_EventClass.lean` register defs
  (evB/evAplus/evAminus/reg1/regm1/multv — mounted S110, zero sorry) + E1/E2/E4/E6 composition
  laws (ATTACKER.md §2) + battery extension (`battery_eventclass.py` pattern → stack census on
  the gcd-lattice of {n!−1, n!+1}). Classical glue only: Lemma FF, Schur.
- **(c) First concrete lemma.** **D2 (the double-divisor law):** p | n!∓1 ∧ p | m!∓1 with
  even interior n < m ≤ p−3 ⟹ B(p) ≥ 2 ⟹ M(p) ≥ 5. Instance: p = 23 (n=4, m=8);
  dual instance p = 61 (8!+1 = 61·661, 16!+1 ≡ 0 mod 61). Kernel-decidable on the mounted
  architecture: every ingredient is one tree-product evaluation.
- **(d) Kill condition (win).** Exhibit, for every k, a prime carrying k stacked events
  (D_k for all k) — that IS sup M = ∞. **Route dies** if the stack census saturates (a
  universal bound on events per prime — contradicted by the banked ladder to rung 8, so the
  route dies only via stagnation: no forcing for D_k beyond census instances).

### ROUTE 2 — THE EQUAL-PRODUCT IDENTITY ROUTE (integer-identity mechanism, the general-value channel)

- **(a) Mechanism.** Exact integer identities among products of **disjoint consecutive
  intervals** — ∏[2,6] = ∏[8,10] = 720; ∏[5,7] = ∏[14,15] = 210 — force, at every prime
  p ≥ b+3 (b = max endpoint) dividing P−1, **simultaneous unit intervals on one prime**
  (each interval product ≡ 1 mod p), i.e. prefix-factorial collisions v_{b_i} = v_{a_i−1} on
  the GENERAL value channel (v ∉ {±1}) — precisely the un-mounted lane where the k = 2, 5, 7,
  8, 10 witnesses live. A k-branch identity at one prime ⟹ a k-system directly (the problem's
  literal object, no register needed). Verified: p = 719 = 720−1 (prime) carries the 2-system
  {[2,6], [8,10]} — and the banked F8 instance "6 → 719, M = 4" is exactly this identity's
  footprint (v₆ = 720 ≡ 1 = 1!, the fourth hit from the stack of the two intervals).
- **(b) Arsenal routing.** `FI_Base` `prodmodT/prodmod` (the oracle IS the interval-product
  evaluator) + `FI_Bridge` composition architecture + `ErdosTernary2` digit laws and
  `CardinalWorldsV2` (ternary signature + `v2r` 2-adic scaling) for the endpoint/carrier
  arithmetic — the Frontier pattern (3011's carriers 611/2205) — + `FI_EventClass` defs
  extended to the general channel.
- **(c) First concrete lemma.** **IDENTITY-TO-SYSTEM LAW:** k disjoint consecutive intervals
  with equal product P and a prime p ≥ b+3 dividing P−1 ⟹ k unit intervals on p (a k-system
  witness candidate). Ground instance: P = 720, p = 719, k = 2, certified by direct
  `factmod 719 6 = 1` and interval evaluation. Second: P = 210, p ∈ {11, 19} of 209 = 11·19,
  endpoint bound kills 11 (b = 15 > 10), admits 19 — where [5,7] ≡ [14,15] ≡ 210 ≡ 1 (mod 19)
  gives TWO DISJOINT unit intervals, NON-adjacent (v₇ = v₄ and v₁₅ = v₁₃, not hits of one
  value) — the seam instance proving the routes differ: the k-system structure law needs
  ADJACENT blocks (k+1 equal-value hits) = Route 1's tail law, not Route 2's disjoint identities.
- **(d) Kill condition (win).** Identity lattices with unbounded branch count k, each with an
  above-endpoint prime in P−1 ⟹ k-systems for all k ⟹ sup M = ∞. **Route dies** if the
  branch count of equal-product interval identities is uniformly bounded (the Mordell-type
  finiteness obstruction: mixed-length identities a(a+1)(a+2) = b(b+1) are elliptic-curve
  objects — 5·6·7 = 14·15 is one of few).

### ROUTE 3 — THE ROOT-OF-UNITY TOWER / 2-ADIC CHANNEL ROUTE (CardinalWorlds mechanism)

- **(a) Mechanism.** Extend the register from the ±1 channel up the 2^t-th root tower: the
  force-pair law T2 self-pairs exactly the channels x² ≡ ±1 ({±1, ±i}); every self-paired
  channel carries its own forced floor (the banked F5 parity law: p ≡ 1 (4) ⟹ |A⁻(±i)| odd
  via the even mirror fixed point m). Tower primes p ≡ 1 (mod 2^t) carry 2^{t−1} root channels;
  each paired channel class(x) ↔ class(±x⁻¹) contributes mirror-forced structure. The bet:
  as t grows the forced occupancy across ALL root channels compounds.
- **(b) Arsenal routing.** `Arsenal/CardinalWorldsV2.lean` (the `v2r` 2-adic scaling laws,
  `hasTernaryTwo` exact signature) + `CardinalWorlds`/`CardinalWorldsCore` + the Monolith GST
  2-adic layers (`GSTGraphV2SixAdic*`, `GSTU2DCanonical*`, the `carryAtPos_bound` carry law
  already composed in `FI_EventClassFrontier`) + `ErdosTernary2` + the `FI_EventClass` ±i
  extension (E2/F5 laws, ATTACKER.md §2).
- **(c) First concrete lemma.** **THE ±i REGISTER (E1's fourth-root analog):** for p ≡ 1 (4):
  mult(i) + mult(−i) = 2·(even mirror pairs carrying ±i) + [m ∈ A⁻(v_m)] — with the same
  partition/Wilson-anchoring proof shape as E1. Ground instances: p = 13 (i = 5, v₆ = 720 ≡ 5
  = i — midpoint ON the i-channel), p = 61, p = 109. Universal battery band immediately
  available (the `battery_eventclass.py` sweep pattern).
- **(d) Kill condition (win).** Unbounded forced occupancy of the root tower (M ≥ k via
  primes p ≡ 1 (2^t) with compounding channel floors). **Route dies** at the measured cap:
  the pigeonhole law F7 + the 0.632 measurement cap the distinct-value route at 2, and each
  root channel is a bounded-forcing object (O(1) forced hits per channel) — the honest
  expectation is a NEW theorem layer (the ±i register), not unboundedness.

---

## 3. THE RECOMMENDED FIRST STRIKE

**ROUTE 1, lemma D2 — the double-divisor certificate `FI_Stack.lean`.**

**Why this route, why now:**
1. **The first crack in the single-event ceiling is banked-instance, zero new construction:**
   23's two B-pairs ARE the divisors 23 | 4!−1 ∧ 23 | 8!−1; 61's B = 3 IS 8!+1 ∧ 16!+1.
   The S110 register already reads them out (E7 table: k=4 witness = "TWO B pairs"); the
   stack interpretation is the new mathematics, the data is certified on the floor.
2. **The whole first lemma is kernel-decidable on the mounted architecture** — `FI_Base`
   `factmod` + `FI_EventClass` defs, `by decide`, term budgets inside the banked FI_D pattern
   (~6k terms for p ≤ 71; p = 61 ≈ the `FI_EventClassData` 71-band scale). No compile-path
   risk beyond the banked CI-only route.
3. **It opens the stack census** (python, free): the gcd-lattice of {n!±1 : n ≤ N} —
   every off-diagonal gcd > 1 is a stack prime; scan for D_3, D_4, D_5… beyond the verified
   661 (B=4) and 2374649 (8 events). The census feeds every later round and tests all three
   routes' data layer at once.
4. Routes 2/3 stay mounted as flank attacks: Route 2's first lemma (identity-to-system at
   719) is one battery check + one `decide` away once Route 1's file lands; Route 3's ±i
   register is a doc-layer derivation on the banked E1 proof shape.

**Exact next action (one file + one battery extension):**
- `FI_Stack.lean` (problem dir): `import FI_Base` + `import FI_EventClass`; theorems
  `Nat.Prime 23 ∧ factmod 23 4 = 1 ∧ factmod 23 8 = 1 ∧ evB 23 = 2 ∧ reg1 23 = 5 ∧
  multv 23 1 = 5` and `factmod 61 8 = 60 ∧ factmod 61 16 = 60 ∧ evB 61 = 3 ∧
  multv 61 1 = 5` — all `by decide` (single tree-product evaluations, term-budgeted).
  Doc-layer: the D2 tail law (p | n!±1 ∧ p | m!±1 ⟹ ∏[n+1,m] ≡ ±1) — two lines on the
  recurrence v_{j+1} = (j+1)v_j.
- `battery_stack.py`: the stack census — for each prime p < 10⁵, count interior n ≤ p−3
  with n! ≡ ±1 (the event count = c + 2A₊+B-side read via the register classes); emit the
  D_k table (max stack per prime), the off-diagonal gcd-lattice of {n!±1} for n ≤ 200,
  and the equal-product identity spot-checks (719, 19). Receipt → `receipts_stack.txt`.

**The ladder after the strike:** D2 certified ⟶ census finds the D_k frontier ⟶ the forcing
question sharpened to its exact form ("make one prime divide k of the n!±1") ⟶ Route 2's
identity lattice and Route 3's tower enter as the two forcing candidates. The register E1 is
the dashboard; the stack is the battlefield.

**The engine never stops; it never lies.**
