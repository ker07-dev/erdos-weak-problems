# STRATEGIST.md — S110 / C-20 — Erdős #124 BEGL96 route map (round 3)

Cold-frame read: ATTACKER + DOUBTER + kernel52 STATUS + Erdos124ParentLayer.lean + battery receipts,
plus fresh numeric probes (run in this dir, receipts below). Boss's maths only; every route routes
through banked Arsenal law names.

## 1. THE ACTUAL TRUTH

The general-S classification stands because tail completeness is a **two-lock door** — the
**metric lock** (every sorted-tail term must be exactly coverable by strictly-later tail terms;
the 63-spine proves this for unit fractions only) and the **arithmetic lock** (the representable q
are exactly the localization Z_(P_S) intersected with the subset-sum closure of S's valuation
lattice; the odd-set/support obstruction is the prototype) — and the descent engine's carrier
family (denominators m·u, u ∈ template) has **convergent total mass exactly 7/3**, which
hard-caps the non-unit numerator at a ≤ 2: no banked law converts splits into numerator
coverage for general S.

Probe receipts (this dir, python3, exit-clean):
- Template total mass = (3/2)(4/3)(7/6) = **7/3 exactly**; box partials climb 2.1725 → 2.3036 →
  2.3284 → 7/3 (monotone box census). **7/3 < 3 ⟹ m-scaled carrier caps numerator at a ≤ 2.**
- **2/m = 1/m + Σ_{s∈T} 1/(s·m)** for m ∈ {5,97,1000}: 9 distinct carriers, all ≥ m.
- 1/2 = 1/3+1/7+1/48+1/336 and 2/3 = 1/3+1/4+1/12 from template elements alone
  (non-unit coverage is real — via subset sums, not the carrier).
- 1/5 unreachable from the template (element scan to 400): consistent with support law.
- Sums of distinct odd reciprocals: **0 even reduced denominators** over exhaustive small subsets.
- Template subset sums: **0 foreign primes** in reduced denominators.

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE-1 — NUMERATOR-CARRIER CEILING (vertical: positive construction + frozen boundary)

- **(a) Mechanism.** Extend the m-scaled carrier family: u = 1 ∈ template (mem_1) joins the
  8-split, giving **2/m = 1/m + Σ_{s∈T} 1/(s·m)** — 9 distinct denominators, all ≥ m ≥ N.
  The template total-mass law (triple geometric product 7/3) caps EVERY subset sum of
  {1/(m·u)} at 7/(3m) < 3/m — so 3/m is unreachable through the carrier: the non-unit boundary
  becomes a frozen **iff** (carrier family: a ≤ 2 exactly).
- **(b) Arsenal routing.** Kernel52 `E124.split_all` / `split_all_S347`; parent `E124P.mem_1`,
  `leaf_distinct` (63-adic injectivity carries the 9-carrier distinctness), `csum_eq` (mass
  conservation), `e124p_tail_complete` (the a = 1 case); box-census pattern from kernel
  hunt124/verify124 tables (grid-dominance, core-only cross-multiplied Nat shell). ErdosTernary2
  carriers stay out — the carrier is binary; ternary enters only at block counts.
- **(c) First concrete lemma.** `e124p_two_over_m` : ∀ m ≥ 1,
  2/m = 1/m + Σ_{s∈T} 1/(s·m), 9 distinct carriers ≥ m — pure assembly (split_all at x = m
  plus mem_1); zero new mechanism.
- **(d) Kill condition.** Lean-frozen `e124p_carrier_ceiling`: any finite distinct
  {u_i ⊆ template} has Σ 1/u_i ≤ 7/3 (box-dominance + geometric comparison) ⟹ 3/m ∉ carrier
  sums. Together: **the non-unit classification theorem for the carrier family** — and the
  DOUBTER crack-1 boundary sharpens from prose to an iff.

### ROUTE-2 — SPLIT-WITNESS KAKEYA (metric completeness: the general-S positive half)

- **(a) Mechanism.** The 8-way split IS the completeness witness: for every tail element x,
  1/x = Σ_{s∈T} 1/(s·x) with every s·x a strictly-later tail element (closure + growth) — the
  Kakeya condition (term ≤ strictly-later tail sum) at every position with **exact equality,
  zero slack**. Non-unit coverage rides greedy/DFS reduction over the sorted tail; general S is
  then classified as **split-complete** (admitting an internal exact split system with
  distinctness) + localization ⟹ BEGL96 tail completeness for all small P-local rationals,
  non-unit included.
- **(b) Arsenal routing.** Kernel52 `e124_critical_juncture` (zero-slack splits at infinitely
  many junctures = the greedy-termination cushion), `S347_closed_mul` (tail closure under the
  split), parent `leaf_lower`/`leaf_upper` (sorted-tail spacing), `e124p_deep_split` (the
  8-conjunct composite = the per-position witness), `e124p_spine_ternary` (ErdosTernary2
  digit carriers drive the spine positions 63·3^d); Arsenal CardinalWorldsV2 (infinite
  carry/world laws — room-for-greedy), Monolith `GSTCanonicalTailStateIso` (tail-state
  transport for the general-S transfer step).
- **(c) First concrete lemma.** `e124p_split_witness_kakeya` : ∀ x ∈ S347 with x ≥ N,
  1/x = Σ_{s∈T} 1/(s·x) ∧ ∀ s ∈ T, s·x > x ∧ s·x ∈ S347 — then the metric corollary: every
  sorted-tail term ≤ the sum of its strictly-later tail (assembly: split_all_S347 + leaf_upper
  ordering).
- **(d) Kill condition.** Frozen `e124p_local_complete`: ∀ N, ∀ q with 0 < q ≤ tail-ε(N) and
  q's reduced denominator {2,3,7}-smooth, ∃ finite distinct template elements ≥ N with
  Σ 1/d_i = q — the BEGL96 property for the template S over its localization, non-unit
  included. General-S kill: transfer theorem "split-complete S ⟹ tail-complete over
  Z_(P_S)".

### ROUTE-3 — SUPPORT/VALUATION LATTICE (the necessity half: obstructions)

- **(a) Mechanism.** Subset sums of reciprocals of S have reduced denominators with prime
  support ⊆ P_S — so 1/5 is unreachable from the FIXED template (closes DOUBTER's open seam
  outright). Deeper: the p-adic valuation lattice of S gates reachable residue classes —
  distinct odd reciprocals sum only to odd reduced denominators (probe: 0 exceptions), so
  S = odds fails at q = 1/2 **despite divergent reciprocal mass**. Necessity tri-law:
  localization + valuation-lattice reachability + metric mass; combined with Route-2's
  sufficiency this is the full general-S classification iff-theorem.
- **(b) Arsenal routing.** `problem406-ternary-powers/TwoAdic406.lean` (2-adic valuation
  engine), `bulldoze/problem404-padic-kernel/KernelLaw.lean` (padic kernel laws = the
  valuation-lattice machinery), `problem261-funnels/FunnelStructure.lean` (merge/death
  certificates = the coverage/collision ledger), parent `leaf_distinct_aux` (63-adic
  valuation injectivity — the same lattice argument at the template's own factorization).
- **(c) First concrete lemma.** `e124p_support_closure` : for any finite distinct D ⊆ template,
  the reduced denominator of Σ 1/d has prime factors ⊆ {2,3,7} (Nat divisibility + gcd
  reduction shell, core-only); corollary: 1/5 ∉ fixed-template subset sums — the foreign-prime
  law, one frozen theorem closing the DOUBTER seam.
- **(d) Kill condition.** Frozen necessity law: S BEGL96-tail-complete ⟹ (i) every reachable
  q has denominator support ⊆ P_S, (ii) S's valuation lattice p-generates the reachable
  residue classes, (iii) tail mass ≥ target q. Negative laws kill wrong S-class candidates
  (odds, single-prime S = {2^k} dyadic-only, template-without-4) by obstruction.

Routes are mechanism-disjoint: carrier arithmetic (R1) vs metric coverage (R2) vs valuation
lattice (R3); they meet only in the final classification iff.

## 3. THE RECOMMENDED FIRST STRIKE — ROUTE-1

**Why.** Zero new mechanism — `e124p_two_over_m` is pure assembly of banked green laws
(split_all + mem_1 + leaf_distinct); it delivers the first **non-unit** theorem in one
session; and the mass-cap ceiling (7/3 < 3) converts the DOUBTER's honest-scope boundary
demand into a frozen iff. Route-2 needs a newly minted metric law plus greedy termination;
Route-3 needs new padic machinery — both land one session later, and R1's ceiling is the
clean boundary against which both are then stated.

**Exact next action.** Append `§8 CARRIER` to `Erdos124ParentLayer.lean` (namespace E124P,
kernel spellings, core-only discipline):
1. `template_mass_box` — box partial sums monotone, bounded by 7/3 via grid dominance
   (cross-multiplied Nat shell; census table as `decide` constants).
2. `e124p_two_over_m` — the 9-carrier assembly (a = 2 non-unit kill).
3. `e124p_carrier_ceiling` — any finite distinct carrier subset sums ≤ 7/(3m) < 3/m
   (a ≥ 3 negative law; the boundary theorem).
4. DOUBTER-repair corollary `inS347 m → leaves ∈ template ∧ ≥ N` (one-line assembly of
   deep_split conjuncts 6 + 1) + spine-vs-T' distinctness clause (crack-2 repair).
5. Fold `e124p_support_closure` (Route-3's foreign-prime law) into the same § as the
   seam-closer — it is a Nat-divisibility shell, no new mechanism.
Then extend `battery124p.py` with the three receipt blocks (probes already green in this
dir: 2/m identity, box-mass monotone census, odd-set parity sweep, support sweep, 1/2 and
2/3 subset-sum witnesses, 1/5 unreachability). CI compile of THIS file stays the standing
obligation before anything else banks.
