# FULL ASSAULT S110 — Task C-14 — STRATEGIST — ERDŐS #1108 — THE ROUTE MAP

**Role:** STRATEGIST (cold-frame route architect). **Base:** `/home/z/my-project/erdos-weak-problems`
(campaign branch). **Inputs audited:** `ATTACKER.md`, `DOUBTER.md` ([GREEN], census-28 banked),
`Erdos1108Spine.lean` (21 theorems), `problem1108-subset-kernel/SubsetKernelLaw.lean`,
`problem1108-allprime/Erdos1108AllPrime.lean` (the full board `erdos1108ap_complete`).

**Board state.** Banked: the 2-adic cascade law `full_cascade_v2`, the Legendre spine
`legendre_lam_add`, pair machinery `pair_flat`/`pair_jump`/`pair_level_exact`/`pair_level_ge`,
the new iff layer `cascade_square_iff` (Σ square ⟺ C(S) = 2^e·u² with Λ(j₀)+e even),
`root_spine`/`root_spine_k`, the all-prime engine `all_prime_isolated_min` /
`all_prime_power_obstruction`, the window `r1_window_congruence`, the web `r5_obstruction_web`,
the Brocard channel web `r7_*`, `r6_brocard_bounded`. Open: (a) finitely many kth powers in
A = {Σ_{n∈S} n!}; (b) finitely many powerful values. Census-28: exactly 15 squares; only two
with j₀ > 0 (144 = [4,5], 5184 = [4,5,7]), both min = 4 = 2j₀, both FULL bottom pair.

## 1. THE ACTUAL TRUTH (one line)

The finiteness asks stand because the entire banked engine is VALUATION-BASED (2-adic cascade
+ singleton-bottom p-pins), while the object that now decides square-hood — oddPart(C(S)), a
many-term sum sitting on the FULL (non-singleton) bottom structure the occupancy gate itself
forces — is invisible to every banked law: nothing in the Arsenal constrains the arithmetic of
a multi-term factorial sum beyond its prime-by-prime valuations at singleton bottoms.

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE-1 — THE MIN-CHANNEL VALUATION PIN (p-adic, composition-only)

**(a) Mechanism.** For ANY nonempty S with minimum b appearing once: every prime p | (b+1)
puts b ALONE in its p-block automatically — because b+1 is the first integer of the NEXT
p-block when p | b+1 (p·(b/p + 1) = b+1). The banked all-prime isolated-minimum law then pins
**v_p(Σ_{a∈S} a!) = v_p(b!) EXACTLY**, and kth powers force **k | v_p(b!)**. One law unifies
three banked artifacts: r7_channel_vp_zero (b=1), inst_law_p2 (b=3, p=2), inst_law_p3 (b=2, p=3).

**(b) Arsenal routed.** `Erdos1108AllPrime.all_prime_isolated_min` +
`all_prime_power_obstruction` (the block hypothesis is DERIVED: p | b+1 → p·(b/p+1) = b+1 ≤ a
via `Nat.div_add_mod`), landing on `Erdos1108Spine.cascade_square_iff`'s square family;
`SubsetKernelLaw.botPair` for the full-pair instance b = 2j₀ (every odd prime p | 2j₀+1 —
and 2j₀+1 is odd ≥ 3, so at least one always exists).

**(c) First concrete lemma.** `min_prime_channel`: p.Prime → countB b S = 1 → (∀ a ∈ S, b ≤ a)
→ (b+1) % p = 0 → vp p (sumFacts S) = vp p (fact b); corollary `min_channel_kth`: + Σ = n^k
(k ≥ 2) → k ∣ vp p (fact b); square form: **every square of A satisfies 2 | v_p(b!) for every
odd prime p | (b+1)**; full-pair form: 2 | v_p((2j₀)!) for every odd p | 2j₀+1.
Battery THIS round: 20,000 random lists + all census squares — ZERO failures.

**(d) Kill condition.** Prime-power towers: b+1 = p^a passes for EVERY odd p, EVERY a
(v_p((p^a−1)!) = (p^a−1)/(p−1) − a is always even — verified p ≤ 31, a ≤ 12, zero violations);
survivor density ≈ 34% (1358/4000). The channel FILTERS, it cannot alone bound — dead as a
standalone finiteness proof, alive as the constraint engine for Routes 2/3.

### ROUTE-2 — THE QR-GAP LEGENDRE SIEVE (multiplicative, window-based)

**(a) Mechanism.** Not valuation — quadratic residue density. If Σ = r² with max m and
second-max m′, then for EVERY d ∈ (m′, m] the window congruence kills all terms ≥ d, so
**r² ≡ T (mod d) with T = Σ_{a∈S, a≤m′} a! FIXED** — hence T is a QR (or 0) modulo every
prime q in the element gap (m′, m]. A fixed integer being a QR modulo many consecutive primes
is a density-2^{−π} event: the first genuinely multiplicative law of the campaign on 1108.

**(b) Arsenal routed.** `Erdos1108AllPrime.r1_window_congruence` (banked for ALL d ≥ 2 — the
window clause of `r5_obstruction_web` component 4), `vp`/`qfact` machinery for the prime-divisor
count of T, `Erdos1108Spine.k_channel` for the k-generalization; stated core-only as
∃ x, x·x ≡ T (mod q) — no Legendre-symbol import needed.

**(c) First concrete lemma.** `gap_QR_law`: S ≠ [] → Σ = r·r → m = max S → m′ = max of rest →
∀ prime q, m′ < q ≤ m → (∃ x, x·x % q = T % q) ∨ T % q = 0. Census sanity: [1,2,3] (q=3,
T=3≡0), [4,5] (q=5, T=24≡4=2²), [4,5,7] (q=7, T=144≡4=2²) — all pass.

**(d) Kill condition.** Dense sets: consecutive elements leave NO prime in the gap, and
T ≡ 0 (mod q) rescues QR trivially; the sieve fires only when gap primes outnumber the prime
divisors of T (a log T / log m′ bound against the gap prime count) — i.e. only on gappy S.
Dies if the square family is always dense.

### ROUTE-3 — THE OCCUPANCY-GATE STRUCTURAL SPLIT (the Lean-queued debt)

**(a) Mechanism.** Structural classification, not arithmetic: Lean-mint the queued
occupancy-parity law (C(S) ≡ |S ∩ P_{j₀}| mod 2) by the even-sum list induction; combined with
the Λ-parity gate of `cascade_square_iff` it FORCES full bottom pairs on every j₀ ≥ 1 square,
splitting the entire square family into exactly two named channels: the **j₀ = 0 channel**
(min ∈ {0,1}, Brocard-adjacent — the r7 web applies) and the **j₀ ≥ 1 full-pair channel**
(min = 2j₀, {2j₀, 2j₀+1} ⊆ S — feeds ROUTE-1 with b = 2j₀).

**(b) Arsenal routed.** `SubsetKernelLaw.pair_flat` + `pair_jump` + `pair_level_exact` +
`pair_level_ge` (the exact kernel machinery ATTACKER already marked as ready for the even-sum
induction) + `Erdos1108Spine.cascade_square_iff`/`root_spine` + `Erdos1108AllPrime.r7_*` and
`r6_brocard_bounded` (semantics of the j₀=0 half).

**(c) First concrete lemma.** `v2_sum_ge` (fuel-induction: a list of terms each with v₂ ≥ k
sums to v₂ ≥ k), then `occupancy_parity`: cascadeC S % 2 = (countB (2·botPair S) S +
countB (2·botPair S + 1) S) % 2, then `full_pair_gate`: j₀ ≥ 1 → s₂(j₀) odd → Σ = r² →
bottom-pair occupancy ≥ 2 (battery-minted becomes Arsenal-green).

**(d) Kill condition.** The j₀ = 0 channel is Brocard-equivalent: `r6_brocard_bounded` already
proves square-finiteness of A ⟹ boundedness of the 1876 Brocard equation — the 150-year problem
lives inside this half. The split TRANSFERS hardness, does not resolve it; dies as a closer if
the j₀ = 0 family is infinite.

**Incompatibility.** Route-1 pins single primes by block arithmetic; Route-2 sieves MANY primes
by residue density; Route-3 builds no arithmetic at all — a Lean induction gate. Three disjoint
mechanisms; downstream, 3 feeds 1 (full pair → b = 2j₀), 1 arms 2 (v_p pins sharpen T's room).

## 3. THE RECOMMENDED FIRST STRIKE — ROUTE-1: THE MIN-PRIME CHANNEL

**Why.** (i) PURE COMPOSITION of the banked `all_prime_isolated_min` — the block hypothesis
p·(b/p+1) ≤ a is ARITHMETICALLY AUTOMATIC from p | b+1 (one step: p·(b/p+1) = b+1 ≤ a);
zero new induction, zero sorry, CI-green on sight. (ii) Maximum law-synthesis: one theorem
unifies r7_channel_vp_zero, inst_law_p2, inst_law_p3 — three banked artifacts become corollaries.
(iii) It lands the first hard pin exactly where the census says the live family sits: both
j₀ > 0 squares have min = 4 = 2j₀ with p = 5 | 5 = b+1. (iv) Battery already GREEN this round
(20,000 random lists + census, zero failures). (v) It arms Routes 2/3 with the divisibility
constraint 2 | v_p(b!) they need as input.

**Exact next action.** Write `Erdos1108MinChannel.lean` in this directory + byte-identical CI
copy at `erdos-weak-problems/problem1108-subset-kernel/`: import the AllPrime kernel (vp,
sumFacts, countB, memB, fact — inst_law_p2's home), namespace `Erdos1108MinChannel`, theorems:
(1) `block_of_dvd_succ`: (b+1) % p = 0 → p·(b/p + 1) = b+1;
(2) `min_prime_channel`: p.Prime → countB b S = 1 → (∀ a, memB a S → b ≤ a) → (b+1) % p = 0 →
vp p (sumFacts S) = vp p (fact b);
(3) `min_channel_kth`: same + sumFacts S = n^k, 2 ≤ k → k ∣ vp p (fact b);
(4) `min_channel_square_gate`: same + sumFacts S = r·r → 2 ∣ vp p (fact b);
(5) `full_pair_channel` (instance form: b = 2j₀, p odd prime, p ∣ 2j₀+1);
master conjunction + CI smoke instances: [1,2,3] (p=2, b=1 → v₂(9) = 0 = v₂(1!)) and
[4,5] (p=5, b=4 → v₅(144) = 0 = v₅(4!)). Route-2's `gap_QR_law` is the next volley's target.
