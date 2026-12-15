# STRATEGIST.md — C-15 / FULL ASSAULT S110 — ROUTE MAP for Erdős #1073

**Author:** STRATEGIST (cold-frame route architect). **Target:** the remaining
component named by Kernel 34 and the S110 front: THE ASYMPTOTIC LAW
A(x) ≤ x^{o(1)}. Inputs read this volley: ATTACKER.md, DOUBTER.md,
`Erdos1073Front.lean`, kernel `problem1073-factorial-mod/Erdos1073.lean`
(T1–T10 board). All census numbers below recomputed this volley (python3).

## §0 THE BOARD (banked, what any route must route through)

- **Kernel 34 (CI 42552313506):** T1 `erdos1073_window` (witness n ⇒ every
  prime p ∣ u has n < p); T2 `erdos1073_saturation` (n ≥ p ∣ u ⇒ u ∤ n!+1,
  forever); T4 `erdos1073_master`/`_sqrt` (∃n collapses to [1, P(u)) resp.
  n·n < u); T5 `erdos1073_cluster` (hits below x ↔ witnesses n·n < x); T6/T7
  censuses (A(10⁴) = 28 exact, W131 = 131 pairs at 10⁶); T8
  `erdos1073_wilson_gen` (p prime, p² ∣ (p−1)!+1 ⇒ p² is a hit, witness
  p−1); T9 `erdos1073_brocard_gen` (n!+1 = m² ⇒ m² is a hit, witness n);
  T10 bridge; explicit-witness AC-multiplication idiom.
- **Front S110:** Law 1 `erdos1073_sharp_window` (composite u, witness n ⇒
  (n+1)² ≤ u; tight at 25, 169, next 316969 = 563² ∈ W131); Law 2
  `erdos1073_ratio` (two witnesses ⇒ u ∣ Q−1, Q = n₂!/n₁!); Law 3
  `erdos1073_gap3` (witnesses of the same composite u differ by ≥ 3;
  FALSE for primes — 61, 71 counterexamples, DOUBTER §2); Law 4
  `erdos1073_portrait` (all primes of u live in (n, x), (n+1)² < x); front
  master `erdos1073_S110_front` (∃n collapses to (n+1)² < x).
- **Census state (recomputed):** A(10³) = 7, A(10⁴) = 28, A(10⁵) = 60,
  A(10⁶) = 131. Local exponent log A/log x = 0.282, 0.362, 0.356, 0.353 —
  flat ≈ 0.35 across 10⁴–10⁶; A·ln x/√x = 2.6 → 1.8. The census currently
  tracks the RANDOM-MODEL law A(x) ≈ c·√x/log x = x^{1/2+o(1)}, not
  x^{o(1)} — no empirical decay of the exponent yet. Witness-18 fact
  (recomputed): 18!+1 = 19·23·29·61·67·123610951 carries FIVE primes in
  (18, 10⁵) and alone owns 19 of the 60 hits at 10⁵ (437 … 94001).

## §1 THE ACTUAL TRUTH (one line)

**Every hit u < x is a product of ≥ 2 primes of the SAME integer n!+1, all
> n with (n+1)² ≤ u — so the law stands or falls on exactly one quantity:
the number of n < √x for which n!+1 carries two co-prime prime divisors in
the open window (n, x); the banked structure (window, saturation, sharp
window, gap-3, portrait) constrains WHICH u qualify but none constrains HOW
MANY, and the census to 10⁶ tracks the random model x^{1/2+o(1)} — the law
is precisely the assertion that the factorial-residue walk n! mod q is
anti-random at the second-prime level, with the Wilson-square and
Brown-square channels (T8/T9) the only named x^{o(1)} contributors in hand.**

Corollary of the truth line: the divisor-union bound Σ d(n!+1) (dead,
e^{c√x}, ATTACKER §4) dies for a structural reason — it counts divisors of
n!+1 of ALL sizes, while only the (n, x)-window primes of n!+1 manufacture
hits below x (T1 + portrait); the correct bookkeeping object is
ω_{(n,x)}(n!+1), not d(n!+1).

## §2 THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE 1 — ANALYTIC ANTI-RANDOMNESS (incidence/moment route; proves the law; needs new external mathematics)

- **(a) Mechanism.** Split by witness: hits with witness n are exactly the
  composite divisors of n!+1 in [(n+1)², x), and every prime factor of such
  a divisor is an (n, x)-prime of n!+1 (portrait + T1). Upper:
  #{hits with witness n} ≤ 2^{ω_{(n,x)}(n!+1)} (divisor↔prime-support
  subset map; kernel AC-multiplication idiom). So the law reduces to the
  moment/incidence bound Σ_{n<√x} 2^{ω_{(n,x)}(n!+1)} ≤ x^{ε} for every ε —
  equivalently square-root cancellation in the factorial-residue counts
  N_{√x}(q) = #{n < min(√x, q) : n! ≡ −1 (mod q)} summed over q < x
  (Weil/Burgess-type input on exponential sums with factorials). Anti-random
  target: once p ∣ n!+1 lands in (n, x), a SECOND prime q ∣ n!+1 with
  q ∈ (p, x) must be ≪ 1/q-likely.
- **(b) Arsenal laws/modules routed through.** T5 cluster (union-over-n
  frame), T1 window (n < q force — every (n, x)-prime incidence is
  in-window), T2 saturation (incidences are genuine [1, q)-counts, nothing
  above), front Law 2 ratio (two solutions n₁ < n₂ of n! ≡ −1 mod q give
  q ∣ Q−1, Q = block product — the rigidity feed), front Law 3 gap-3
  (composite side only; gives the trivial per-u ceiling ⌈P(u)/3⌉), front
  Law 4 portrait (the (n, x)-support bookkeeping), kernel
  prime_dvd_fact / mul_div_own (the minFac algebra).
- **(c) First concrete lemma.** `erdos1073_subset_upper`: for composite
  u < x with witness n, every prime factor of u is a prime q of n!+1 with
  n < q < x — hence hits-with-witness-n inject into the power set of
  the (n, x)-primes of n!+1. Kernel-green proof (portrait + T1 + T2).
  Python twin (same volley): measure N(q) for all primes q < 10⁶ by the
  engine1073 incremental-modular-factorial pattern — the empirical
  incidence distribution that the analytic input must beat.
- **(d) Kill condition.** The prime-level scan (DOUBTER already shows
  N(61) ≥ 4, N(71) ≥ 5 — no per-q sparsity exists) plus the moment
  computation confirm Σ 2^{ω} ≫ √x·const with no cancellatable structure —
  then Route 1 caps at the qualitative x^{1/2} ceiling the census already
  implies and the law CANNOT be proven by incidence control.

### ROUTE 2 — STRUCTURAL CHANNEL CLOSURE (algebraic; entirely inside the banked CI-green vocabulary)

- **(a) Mechanism.** Decompose A(x) = |Brown squares| + |Wilson-prime
  squares| + |genuine multi-prime composites|. The named channels are
  x^{o(1)}-capped by their parent structures (Brown pairs n!+1 = m²: known
  exactly n ∈ {4, 5, 7} → 3 members; Wilson primes: 5, 13, 563 known,
  conjecturally ~log log x). The engine is the equality law: sharp-window
  equality u = (n+1)² forces u to be a Wilson-prime square (equality in the
  Nat.mul_le_mul chain pins minFac u = n+1 and cofactor = n+1), and the
  genuine composites are pushed off the equality wall by gap-3 + ratio
  rigidity — channel-resolved censuses then measure whether the genuine
  channel decays as the named channels predict.
- **(b) Arsenal laws/modules routed through.** Front Law 1
  `erdos1073_sharp_window` + `erdos1073_sharp_tight` (equality data 25,
  169), kernel T8 `erdos1073_wilson_gen` (the equality channel's
  generator), kernel T9 `erdos1073_brocard_gen` (the Brown channel's
  generator), kernel W131 (316969 = 563² at 10⁶ — the third equality
  case), front Law 3 gap-3 + Law 2 ratio (the off-wall rigidity), kernel
  T2 saturation.
- **(c) First concrete lemma.** `erdos1073_equality_wilson`: u ≥ 2
  composite, witness n ≥ 1, u ∣ n!+1, (n+1)·(n+1) = u ⇒ ∃ p, p.Prime ∧
  u = p·p ∧ n = p−1 ∧ (p·p) ∣ (p−1)!+1 — sharp-window equality IS the
  Wilson-prime square (the DOUBTER §5 hardening note, now a frozen ∀-law).
  Proof reuses the front's own sharp-window skeleton line-for-line
  (equality in the minFac·cofactor chain; minFac_prime / minFac_dvd /
  mul_div_own / cofactor_two / window only).
- **(d) Kill condition.** A battery full-window scan finds an equality
  case u = (n+1)² ≤ 10⁶ that is NOT a Wilson-prime square (W131 decides:
  none exists — 25, 169, 316969 only), OR the channel-resolved census at
  10⁶/10⁷ shows the genuine-multi-prime channel NOT decaying — then the
  channels are real but the asymptotic weight sits in the uncontrolled
  channel and Route 2 stalls at census laws with no summit.

### ROUTE 3 — RANDOM-MODEL LOWER BOUND (disproof route; the census currently points here)

- **(a) Mechanism.** The pair map runs DOWNWARD: every pair of distinct
  (n, x)-primes p < q of n!+1 with (n+1)² ≤ p·q < x manufactures a hit
  (p·q composite, p·q ∣ n!+1 by the AC-multiplication idiom, witness n) —
  distinct pairs give distinct products, so A(x) ≥ Σ_{n<√x}
  (ω_{(n,x)}(n!+1) choose 2) − overlaps. If ω_{(n,x)}(n!+1) has
  random-model order (mean log log x − log log n; witness 18 already shows
  ω = 5 at x = 10⁵), then A(x) ≫ √x/log x = x^{1/2+o(1)} and Erdős's
  question answers NO. The analytic heart: a lower bound for
  Σ_{n<√x} ω_{(n,x)}(n!+1) = Σ_{q<x} N_{√x}(q) at average order.
- **(b) Arsenal laws/modules routed through.** Kernel T10 bridge +
  explicit-witness AC-multiplication (compose two coprime divisors of n!+1
  into a hit — kernel-green), kernel T5 cluster (overlap discipline),
  front Law 4 portrait (every manufactured pq obeys it), front Law 1
  sharp window ((n+1)² ≤ pq is the manufacture gate), battery Method A/B
  (incremental modular factorial — the engine for the 10⁷ extension).
- **(c) First concrete lemma.** `erdos1073_pair_lower`: p < q primes,
  u' := p·q ∣ n!+1 with n ≥ 1, (n+1)·(n+1) ≤ p·q, p·q < x ⇒ p·q is
  counted by A(x) (4 ≤ u', ¬Prime, witness n). Mirror of Route 1's upper
  map; kernel-green (cofactor_two + dvd-trans + AC multiplication).
  Python twin: A(10⁷) by Method A + channel-resolved counts — the local
  exponent at 10⁷ is the route's live/dead gauge.
- **(d) Kill condition.** The 10⁷/10⁸ censuses show the local exponent
  falling (A(10⁷) ≲ 250 with exponent ≤ 0.25 and dropping) — the random
  model is a pre-asymptotic illusion, Route 3 dies, and all momentum
  returns to Routes 1/2 with the anti-randomness hypothesis vindicated.

## §3 THE RECOMMENDED FIRST STRIKE

**ROUTE 2, lemma `erdos1073_equality_wilson`, this volley.**

**Why this route first:** (i) it is the only first lemma whose proof is
100% inside the banked CI-green vocabulary — the equality analysis reuses
the front's sharp-window proof skeleton line-for-line (equality in
`Nat.mul_le_mul` against both minFac factors pins minFac u = n+1 and
cofactor = n+1), so worst-case CI repair is the single-lemma-name class
the campaign already handles; (ii) it converts the DOUBTER's §5 hardening
note into a frozen ∀-theorem — the campaign's discipline of banking every
empirical regularity as law; (iii) it is dual-purpose for the whole map:
the same volley's battery (full-window equality scan over W131 ∪ T28 ∪
A(10⁵), channel-resolved census at 10⁶, and the A(10⁷) Method-A scan)
produces exactly the measurements that (α) fire or clear Route 3's kill
condition, (β) isolate the residue-random remainder that Route 1 must
bound, (γ) close Route 2's own equality chapter. One volley informs all
three routes while banking a hard theorem.

**Exact next action:** write `Erdos1073Equality.lean` (import surface
identical to the front — `Arsenal.ErdosTernary2.Basic`,
`Arsenal.CardinalWorlds`, `Arsenal.CardinalWorldsV2`; frozen statements,
zero sorry, kernel-green moves only) containing:
`erdos1073_equality_wilson` (the Wilson-square equality channel),
`erdos1073_pair_upper` (the subset injection — Route 1's reduction),
`erdos1073_pair_lower` (the pair manufacture — Route 3's mirror), and
`erdos1073_channel_split` (every hit is Brown-square ∨ Wilson-square ∨
genuine multi-prime composite — the channel decomposition as a frozen
disjunction, routing T8/T9 and cofactor_two). Twin battery
`battery1073equality.py` (Method A + Method B dual, engine1073 pattern):
equality-channel scan to 10⁶, channel-resolved census of the 131 W131
members, A(10⁷) full census with max witness and local exponent, N(q)
prime-level residue scan to 10⁶ for Route 1's incidence table. Receipts
GREEN required before freeze.

## §4 STRATEGIST'S LAW (honesty lines)

- The census (flat local exponent ≈ 0.35 through 10⁶, tracking 2√x/ln x)
  is formally compatible with BOTH the law (pre-asymptotic) and its
  negation (x^{1/2+o(1)}); the 10⁷ extension is the cheapest decisive
  measurement available and rides along every route.
- The union-of-divisors bound is dead for a structural reason (§1
  corollary) and stays dead; ω_{(n,x)}(n!+1) is the only live bookkeeping
  object.
- Routes 1/2 prove, Route 3 disproves — they are mutually exclusive truth
  claims; the campaign banks theorems under all three without prejudice
  until the census or the analytic input breaks the symmetry.
