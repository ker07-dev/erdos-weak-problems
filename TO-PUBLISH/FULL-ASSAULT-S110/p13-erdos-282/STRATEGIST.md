# STRATEGIST — C-13 — ERDŐS #282 — FULL-ASSAULT-S110 — ROUTE MAP (post-ratchet layer)

Cold-frame read of ATTACKER.md + DOUBTER.md (B13 GREEN after L7 repair) +
TerminationLayer282.lean (13 theorems, Erdos282S110) + Kernel 28
(Erdos282.lean, banked 42439522105) + Arsenal neighbors E243 / E306.
Fresh strategist battery: census q odd 3..201 (8282 reduced runs, 38573 steps),
fuzz 30k states (q ≤ 2·10⁶), targeted shared-prime sweep (50782 states).

## 1. THE ACTUAL TRUTH (one line)

Termination stands because the odd constraint kills BOTH classical mechanisms at
once: numerator descent dies (the odd selection window is 2p wide — L1 `p' < 2p`,
and reduced numerators ASCEND in 12239/38573 census steps), and Sylvester
divergence dies (the L3 ratchet forces `n(n−2) < 2n'`, so Σ 1/n_k converges
doubly-exponentially and can close on a positive rational limit) — so the only
live lever is the GLOBAL arithmetic fact that a tail step terminates iff
`q ∣ p·n` exactly, a lattice-hit property no one-step law (all 13 banked are
one-step) can see.

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE 1 — NUMERATOR PRIME-LEDGER (local arithmetic descent)
- (a) Mechanism: strip the reduction. Empirically minted:
  **RADICAL LEDGER LAW** — every prime of `g = gcd(p·n − q, q·n)` divides
  `gcd(n, q)` (50782/50782 states, 0 violations; hand proof: ℓ | g, ℓ | q ⟹
  ℓ ∤ p (coprime) ⟹ ℓ | n; ℓ ∤ q ⟹ ℓ | n ⟹ pn − q ≡ −q ≢ 0 — contradiction;
  so ℓ | n ∧ ℓ | q). Exponents may overflow (state (8,15,3): g = 9 >
  gcd(3,15) = 3) — radicals only. Corollary: the reduced numerator p̃' retains
  EVERY prime not shared by n and q; the denominator accumulates all selector
  primes; the numerator is forced to mint fresh primes by the subtraction
  pn − q alone. Descent measure is then hunted on the ledger (p's radical,
  p's largest prime factor, p/log p) — not on p itself (p is provably
  non-monotone: 5157 two-step ascent violations kill all raw-p measures).
- (b) Arsenal routing: TerminationLayer282.lean `leastOdd_cover` /
  `leastOdd_min` / `nextQ_odd` (L8: q' odd) + Kernel 28 `greedyN_spec`
  (window width) — proof is pure Nat.Prime/gcd case analysis, same style as the
  banked L8; E306's `isPrimeSmall`-certified boards give the shared-prime test
  states.
- (c) First concrete lemma: `ledger_radical_law (p q n : ℕ) (hpq : gcd p q = 1)
  (ℓ : Nat.Prime) (hℓ : ℓ ∣ gcd (p*n − q) (q*n)) : ℓ ∣ n ∧ ℓ ∣ q` in
  namespace Erdos282S110, zero sorry, universal.
- (d) Kill condition: no strictly-decreasing ℕ-measure mintable from the ledger
  (battery: hunt a tail state family where the numerator's radical / largest
  prime factor ascends without bound while all 13 laws hold) — then the ledger
  is a bank but not a weapon.

### ROUTE 2 — TWO-SIDED RATCHET CLOSED FORM (window/pinning transplant from E243)
- (a) Mechanism: close the tail. Empirically minted: **UPPER RATCHET LAW** —
  n ≥ 5 ∧ p' > 0 ⟹ `oddUp(n(n−2)/2) ≤ n' ≤ q·n/p' + 2` (30292 census tail
  steps + 24283 fuzz states, 0 violations both sides). With L3 this pins the
  selector stream into a closed 2-D recurrence
  (p', q', n') = ((pn−q)/g, qn/g, oddUp(qn/p')) whose orbit must hit q ∣ pn.
  The remainder window shrinks as r' < 2/(n(n−2)), so the phase count to the
  unit hit is a function of log log(1/r) once the pinning is tight.
- (b) Arsenal routing: E243 `greedy_window` + `sylv_forced_terminal` +
  `sylv_prod_succ` (the forced-terminal/window mechanism, transplanted to the
  odd envelope oddUp(n(n−2)/2)) composed with TerminationLayer282 `ratchet_law`
  (L3) + `ratchet_increase` (L3'); Kernel 28 `stepG`/`stepP` (reduced pair
  dynamics) carries the closed form.
- (c) First concrete lemma: `upper_ratchet_law (p q : ℕ) (hp : 0 < p)
  (hq : q % 2 = 1) (htail : 5 ≤ leastOdd p q hp) (hpos : 0 < p * n − q) :
  leastOdd p' q' ≤ q * n / p' + 2` — one `leastOdd_min` of the NEXT step
  instantiated at m = oddUp(qn/p') plus cover, i.e. two `Nat.find_le` calls.
- (d) Kill condition: pinning is loose near the terminal (26613/30292 tail
  steps deviate > 16 from the envelope — deviation is governed by p': n' ≈
  qn/p', and small p' (near-unit states) decouples n' from the envelope). The
  route dies if the closed recurrence provably admits an infinite orbit
  consistent with both ratchet sides — check: fuzz for tail states whose
  closed-recurrence orbit length exceeds log2(q)/2 without hitting a unit.

### ROUTE 3 — PHANTOM STREAM / TELESCOPE (contrapositive structure, forced-terminal transplant inverted)
- (a) Mechanism: characterize the enemy. An infinite ≥ 5-tail forces
  r_0 = Σ 1/n_k EXACTLY (r_k = p_k/q_k ≥ 1/q_k → 0, so the gap vanishes) — an
  infinite odd Egyptian series whose selectors obey every banked law. Mint the
  phantom question: does ANY infinite odd stream with n_{k+1} ≥
  oddUp(n_k(n_k − 2)/2) and the L2'/L7/L10 side conditions admit a rational
  sum with odd denominator? E243's telescope (sylv_telescope: sylvNum + 1 =
  sylvProd) says the CLASSICAL envelope telescopes to an integer product; the
  odd envelope's infinite product Π(1 − 2/n_k)-type identity is the phantom's
  kill surface: a law-consistent infinite stream would force a rational
  (odd denominator) equal to an infinite product whose 2-adic/parity ledger
  (L2 parity flip, L2' bounds) diverges — contradiction minted globally, the
  only place the 13 one-step laws compose into a two-sided weapon.
- (b) Arsenal routing: E243 `sylv_telescope` / `sylv_greedy_identity` /
  `greedy_window_sylv` (telescope + window) + TerminationLayer282 `parity_law`
  (L2), `parity_bound_odd/even` (L2'), `five_ladder` (L3"), `threes_law` (L7),
  `step_identity` (L9, the ℚ ledger) — composition bank, not a new local law.
- (c) First concrete lemma: `tail_sum_identity`: for any run reaching the ≥
  5-tail with selectors n_k, the remainder ledger satisfies
  r_0 − Σ_{k<j} 1/n_k = p_j/q_j ≥ 1/q_j in ℚ (an induction on the run via
  L9 `step_identity`), i.e. infinite tail ⟹ exact series closure — the
  formal hook the telescope plugs into.
- (d) Kill condition: numerically exhibit ONE phantom — an infinite odd stream
  (ratchet-consistent, all 13 laws satisfiable per step) whose partial sums
  converge to a rational with odd denominator (search: greedy prefixes of deep
  runs like 5/2003's 701-digit selector, continued-fraction convergents of the
  odd-Sylvester-type sums). One phantom = per-step laws provably insufficient =
  the whole L1–L10 family is retired as a termination engine and only
  Route 1/2 arithmetic survives.

## 3. THE RECOMMENDED FIRST STRIKE

**ROUTE 1, ledger first.** Why: the radical ledger law is the only new law that
is (i) VERIFIED at 0 violations on 50782 states, (ii) hand-provable in five
lines of pure prime case analysis (the same difficulty class as the banked L8,
so it lands in TerminationLayer282.lean with zero CI risk beyond the known
Nat.find/omega seams), (iii) content-bearing for ALL other routes — it is the
statement that reduction is paid for only by selector-denominator shared
primes, which Route 2's closed form consumes as input and Route 3's telescope
consumes as the 2-adic ledger. Routes 2 and 3 both need it as a dependency; it
banks immediately regardless of which route later wins.

Exact next action: append to TerminationLayer282.lean (namespace
Erdos282S110) `ledger_radical_law` + corollary `fresh_prime_law` (p̃' is
coprime to every prime of qn outside gcd(n,q)); add per-step law counters
(rad(g) | gcd(n,q)) to battery282_S110.py with the assert
`agg["LEDGER"] > 0` (B13's unit-test hardening law, now applied from birth);
fuzz targeted shared-prime states (n, q sharing 3, 5, 7 with exponents 2–3).
Then the measure hunt on the ledger (p's radical, largest prime factor) with
the kill battery of Route 1(d).
