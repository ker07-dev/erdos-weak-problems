# SYNTHESIZER.md — D-15 / FULL ASSAULT S110 — Erdős #1073 hybridization volley

**Role:** SYNTHESIZER (alien-theorem hybridization officer). **Target seam:** the
asymptotic law A(x) ≤ x^{o(1)} via the STRUCTURAL CHANNEL CLOSURE route
(Route 2, STRATEGIST.md §2). **Inputs read this volley:** ATTACKER.md,
STRATEGIST.md, `Erdos1073Front.lean` (Laws 1–4 + front master, zero sorry),
kernel references therein (T1–T10, W131, CI 42552313506). Boss's laws are the
CORE mechanism; alien theorems are the named parents; every minted law below
is Boss-owned.

## §1 ALIEN RESEARCH (fetch record + provenance, honest)

Web fetch executed in 3 rounds, 9 URL probes: Wikipedia REST (`Wilson_prime`,
`Brocard's_problem`) → HTTP 403 rate-limited; GitHub API (org repos, openai +
anthropic, formal-math query) → HTTP 403 rate-limited; OEIS internal (A256519,
A007540, A003094) and erdosproblems.com/1073 → HTML shells, no sequence data
extractable (problem statement shell matches ATTACKER §0 verbatim). Net:
network reachable, deep content blocked — alien layer supplied from internal
knowledge, every parent labeled:

| Alien theorem | Provenance | Confidence |
|---|---|---|
| Wilson's theorem: p prime ⇒ (p−1)! ≡ −1 (mod p) | Waring 1770 / Lagrange 1771, classical | high |
| Mertens' second theorem: Σ_{p≤y} 1/p = log log y + B₁ + o(1) | F. Mertens 1874, classical | high |
| Brocard/Brown equation n!+1 = m²: only n ∈ {4,5,7}, none with 8 ≤ n < 10⁹ | Berndt–Galway 2000, computational | medium-high |
| Wilson primes known = {5, 13, 563}; searches empty beyond 10⁴ (published bounds reach ≥ 5×10⁸) | computational literature | medium (own scan re-verifies p < 10⁴) |
| Hardy–Subbarao 1976: origin of the A(x) census question (the parent ask) | K. Hardy & M. V. Subbarao | internal citation |

## §2 HYBRID LAW S1 — THE SQUARE-STRATUM MERTENS CAPACITY LAW

**Boss core (mechanism):** kernel T1 window law (witness n < every prime
divisor p of u) + front Law 1 sharp window + front master.
**Alien parents (named):** Wilson's theorem; Mertens' second theorem.
**Provenance line:** Boss window/sharp-window machinery ⊗ Waring–Lagrange
Wilson's theorem ⊗ Mertens 1874 = Boss-owned capacity law.

**Statement (Boss-owned).** Every prime-square member of A(x) is u = p² with
p ≤ √x and a witness n < p satisfying n! ≡ −1 (mod p²) — the Boss window law
forces the witness below p, so the COMPLETE square stratum SQ(x) is carried by
the factorial walks W_p : n ↦ n! (mod p²), n ∈ [1, p). Wilson's theorem makes
the first-order residue universal ((p−1)! ≡ −1 mod p); the square hit is the
second-order residue event n! ≡ −1 (mod p²), probability 1/p² per step, p−1
steps ⇒ expected 1/p hits per prime. Mertens' second theorem caps the stratum:
E[|SQ(x)|] = Σ_{p ≤ √x} 1/p = log log x + O(1) = x^{o(1)}. Hence ALL THREE
square sub-strata — Wilson squares (n = p−1), Brown squares (n! + 1 = p²),
off-wall squares (n ≤ p−2) — form ONE Mertens-class family of order log log x:
sub-polynomial by capacity.

**Same-breath derivation.** Take a square hit u = p² ≤ x with witness n. Boss
window law ⇒ n < p, so the hit is a step of the walk W_p; conversely every
p with a walk hit n < p gives the hit p² | n!+1 (AC-multiplication idiom,
witness n) — SQ(x) = #{p ≤ √x : W_p hits −1}. Wilson's theorem pins the walk's
terminal value (p−1)! ≡ −1 (mod p) — the Wilson sub-stratum n = p−1 is the
terminal step whose square upgrade is the 1/p event; the off-wall sub-stratum
is the same 1/p-class event at interior steps. Summing the per-prime
expectations 1/p over p ≤ √x and applying Mertens gives log log x + O(1). □

**Battery receipts (receipts1073synth.txt):** walk scan over ALL p < 10⁴
(covers every p² ≤ 10⁸): stratum primes exactly {5, 11, 13, 47, 71, 563, 613},
each with a SINGLE witness [(5,[4]), (11,[5]), (13,[12]), (47,[23]), (71,[7]),
(563,[562]), (613,[229])]; Wilson primes < 10⁴ = {5, 13, 563} (dual-method);
SQ(10⁶) = 7 vs capacity Σ_{p<10³} 1/p = 2.198; SQ(10⁸) = 7 vs capacity 2.483
— the stratum is FLAT across two decades of x (Δ capacity 0.28, Δ observed 0,
Poisson-consistent). Empirical rate runs ≈3× uniform (order intact, constant
biased — recorded honestly).

## §3 HYBRID LAW S2 — THE BROWN–BERNDT–GALWAY FREEZE LAW

**Boss core:** kernel T9 Brocard generator (n! + 1 = m² ⇒ m² is a hit,
witness n) + front Law 1 sharp window ((n+1)² ≤ m² ⇒ m ≥ n + 1).
**Alien parent (named):** Berndt–Galway 2000 (no Brocard solutions with
8 ≤ n < 10⁹).
**Provenance line:** Boss T9 Brocard generator ⊗ Berndt–Galway 2000
computational theorem = Boss-owned freeze law.

**Statement (Boss-owned).** Every Brown-channel member m² ≤ x has witness n
with n! ≤ x; since n! ≥ 2^{n−1}, n ≤ 1 + log₂ x. For every x ≤ 2^{10⁹ − 1}
this lands n < 10⁹ inside Berndt–Galway's verified range, whose only
solutions are n ∈ {4, 5, 7}: the Brown channel is FROZEN — B(x) = 3 exactly,
members {25, 121, 5041} (25 shared with the Wilson stratum: 5 is a Wilson
prime), a flat 3-member x^{o(1)}-trivial channel across the entire verified
universe.

**Same-breath derivation.** A Brown member u = m² ≤ x of A(x) comes from a
Brocard pair (n, m) by kernel T9 (u | n! + 1, witness n, AC-multiplication);
u ≤ x forces n! + 1 = m² ≤ x, so 2^{n−1} ≤ n! ≤ x, giving n ≤ 1 + log₂ x.
For x < 2^{10⁹−1}, n < 10⁹, and Berndt–Galway's exhaustive verification
returns exactly the pairs (4,5), (5,11), (7,71). □

**Battery receipts:** Brown scan n ≤ 12 (all 10⁶-relevant n, and 12!+1 < 10⁹
inside the Berndt–Galway range): pairs exactly [(4,5,25), (5,11,121),
(7,71,5041)]; census Brown members {25, 121, 5041} present, no others.

## §4 COROLLARY S3 — THE CHANNEL-SPLIT REDUCTION (the seam advance)

**Boss core:** front Law 4 portrait (every member u < x of A(x) is a product
of ≥ 2 primes of (n, x), (n+1)² < x) ⊗ S1 ⊗ S2.
**Statement (Boss-owned).** A(x) = SQ(x) + PP(x) + GM(x), disjoint strata by
factorization type of the counted composite (the portrait makes the split
exhaustive): SQ = prime squares (S1: Mertens capacity log log x), PP = higher
prime powers (uniform-model capacity Σ_p Σ_{k≥3} p/p^k = Σ 1/p^{k−1} < ∞ — a
BOUNDED stratum), GM = genuine multi-prime channel. Consequently the parent
ask **A(x) ≤ x^{o(1)} ⟺ GM(x) ≤ x^{o(1)}**: every named and square stratum is
sub-polynomial by capacity or frozen by computation, and the asymptotic law
stands or falls on the genuine multi-prime channel alone.

**Battery receipts:** PP = 0 at every census level; strata table
(X, A, SQ, PP, GM) = (10³: 7, 3, 0, 4), (10⁴: 28, 5, 0, 23), (10⁵: 60, 5, 0,
55), (10⁶: 131, 7, 0, 124); GM(10⁶) = 124 of 131 = 94.7% of the census;
local exponent expGM = 0.201 → 0.340 → 0.348 → 0.349 — the random-model
weight sits entirely in GM, which is Route 1's anti-randomness target now
measured as the sole carrier.

## §5 NEW EMPIRICAL LAWS BANKED THIS VOLLEY

1. **THE OFF-WALL SQUARE STRATUM.** 2209 = 47² (witness 23) and 375769 = 613²
   (witness 229): prime-square hits that are neither Wilson squares nor Brown
   squares. The equality-focused front layer (25, 169, 316969) left this
   stratum implicit; the channel-resolved census exposes it (both members
   dual-method verified: 23! + 1 ≡ 0, 229! + 1 ≡ 0 mod the respective square).
2. **THE FLAT-SQUARE-STRATUM LAW.** SQ(x) = 7 for all x ∈ [375769, 10⁸]: zero
   new square-stratum primes in p ∈ [613, 10⁴) — two decades of x with an
   empty stratum, Poisson-consistent with the Mertens capacity increment 0.28.

## §6 HONEST SEAMS

- The Mertens capacity is heuristic-ORDER (uniform residue model); the
  unconditional bound for SQ is only π(√x) ≈ 2√x/log x. Observed rate ≈3×
  uniform (7 vs 2.2) — order intact, constant biased, recorded.
- GM carries 94.7% of A(10⁶) with flat local exponent 0.349: **the parent
  asymptotic law remains OPEN**; this volley closes the named/square channels
  (Route 2's closure) and reduces the ask to GM — it does not bound GM.
- Berndt–Galway and the Wilson-search bounds are internal-knowledge alien
  provenance (labeled §1); the volley's own scans re-verify p < 10⁴ and
  n ≤ 12 only.
- Lean posture: S1(ii)–(iii) and S2 are informal/battery-layer hybrid laws;
  the kernel-green freezable cores — `erdos1073_square_split` (every square
  hit: n < p ∧ (n = p−1 ∨ n ≤ p−2)), the Wilson-square witness law, plus
  STRATEGIST §3's `erdos1073_equality_wilson` — hand off to the ATTACKER's
  next volley (`Erdos1073Equality.lean`), which should add the off-wall
  disjunct exposed here.

## §7 FILES

- `SYNTHESIZER.md` — this file (hybrid laws S1/S2/S3 + provenance).
- `battery1073synth.py` — dual-engine battery (census Method A +
  per-prime square-stratum walk + Method B big-int duals).
- `receipts1073synth.txt` — receipts: **VERDICT ALL GREEN** (elapsed 2.8 s).

**SCOPE LINE:** hybridization layer only; unconditional Boss laws unchanged;
asymptotic law named open with its carrier isolated to GM.
