# STRATEGIST.md — C-03 ROUTE MAP — Erdős #203 (covering / coset-lattice), FULL-ASSAULT-S110

Role: cold-frame route architect. Register state honored: 15 tiers dead (9 T16-room,
6 budget/pair), T17/T17b/T18/T19 landed, covering closure NOT proved, wild problem open.
Doctrine: Boss's Arsenal maths is the core mechanism; classical results are glue; zero sorry, CI-only.

## 1. THE ACTUAL TRUTH (one line)

The covering closure is decided by exact tiling consistency and by NOTHING else: the
assignable weight diverges on both sides (B(277200) = 335017/277200 = 1.208575, B(554400)
= 1.223692, +0.0151 per doubling, log-log growth — a budget argument can never kill the
covering globally), the enemy's targets are coupled to ONE integer (t_q = −m^{-1} mod q;
for q > m the enemy has zero per-prime freedom), all 15 kills are LOCAL exact-cover
infeasibilities, and the unscoped ladder tail (h > 277200) is the sole reason #203 stands
open — the closure falls only if a global structural cap proves the covering uses a
bounded-h palette, and stands otherwise all the way up the infinite coupled ladder.

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE 1 — RING-DOUBLING LEDGER (combinatorial exact-cover + the T20 sign-split law)
- **(a) Mechanism:** per-tier exact cover-infeasibility (the only mechanism that has ever
  killed a live-by-budget tier), driven by a NEW ring law: palette(2N) = palette(N) ∪
  P(Dpp) ∪ P(Dpm) ∪ P(Dmp), where Dpp = gcd(2^N+1, 3^N+1), Dpm = gcd(2^N+1, 3^N−1),
  Dmp = gcd(2^N−1, 3^N+1) — every new prime at ring 2N (h | 2N, h ∥ N) has v_2(ord) at
  the top of the ring, forcing 2^N ≡ ±1 ∧ 3^N ≡ ±1 with at least one "−1".
- **(b) Arsenal routing:** Erdos203CoverS110: T17 (palette/gcd-factor law — the D's are
  GN-type integers, extension = hard exact ceiling), T17b (palette Finset/Disjoint-union
  law — the S109 double-count defect class stays type-dead), T19 (large-prime cap on the
  stripped cofactors — measured 0 at both live rings); mint **T20** into Erdos203CoverS110.
- **(c) First concrete lemma:** T20 RING LAW — LIVE-VERIFIED this session, 22/22 new
  primes (RING-1 27720→55440: 13 new, sign-split pp=5/pm=3/mp=5/other=0, banked
  palettes 42→55 reproduced exactly; RING-2 277200→554400: 9 new = [193, 353, 2113,
  6337, 9601, 20161, 33601, 100801, 1108801], split pp=2/pm=4/mp=3/other=0), the three
  D-integers are 9–18 digits, G stripped cofactors = 1 — palette(554400) is COMPLETE
  (90 primes, all ≤ 10^7 window) with G_M of only 280 digits.
- **(d) Kill condition:** the 554400 room run (M_min > TC on the 90-prime true palette)
  fails for every core C0 and the ring stalls at a live tier — then Route 1 remains the
  standing continuation instrument but the kill-front stops until a uniform-in-ring room
  law (new weight per doubling ~0.0151 and shrinking) is minted; it dies as a closure
  route the moment a covering is found at any ring.

### ROUTE 2 — PROFINITE CAP / 2D-HOUGH (structural covering theory — the closure route)
- **(a) Mechanism:** prove the two-dimensional modulus-minimum cap: any covering of Z²
  by one-coset-per-prime Λ_q (E_q = coset of ker(Z² → H_q), [Z²:Λ_q] = |H_q|) contains a
  prime with h_q ≤ C, an absolute constant — then the enemy's covering uses a bounded-h
  palette ⊆ palette(lcm(1..C)), the closure question becomes FINITE, and one room-engine
  sweep at the mega-tier closes #203 in the wild (no m exists) — or finds the covering.
- **(b) Arsenal routing:** ErdosTernary2 (lt_three_cases kernel pattern — the case-split
  machine for the cap's residue splits), Erdos203CoverS110 T17b (palette Finset law
  underwrites the finite sweep), T19 (cap semantics: bounded h ⟹ bounded weight);
  classical Mirsky–Newman–Hough ω-multiplicity argument = glue only.
- **(c) First concrete lemma:** the 2D Newman seed — in a finite Λ-coset covering of Z²,
  the maximal index [Z²:Λ_max] is attained together with its 2-multiple (the
  root-of-unity multiplicity identity lifted to two variables: Σ c_i x^{a_i} y^{b_i}
  (1−x^{m_i}…) vanishing on the torus forces paired indices).
- **(d) Kill condition:** an unconstrained covering of N² with all h_q > C exists (cap
  false), or the proved cap C exceeds the computational ceiling (10^7 scan window /
  CI tier scale) — the route then closes nothing and only bounds the tail.

### ROUTE 3 — BOX-TRAP CERTIFICATE FACTORY (positive-side prime forcing — T21 law)
- **(a) Mechanism:** small-prime absorption — every prime q ≤ 2Y+1 satisfies
  h_q | lcm(1..2Y) (both orders ≤ q−1 ≤ 2Y divide lcm(1..2Y)) — LIVE-VERIFIED (all
  q ≤ 99 absorbed into lcm(1..198)); hence at tier N_Y = lcm(1..2Y) the palette carries
  every prime ≤ 2Y+1, every composite 2^k3^lm+1 ≤ (2Y+1)² in the box {(k,l)} has a
  palette divisor, and box-restricted cover-infeasibility (M_box > 0 for every
  assignment) forces EVERY m ≤ M_Y to own a certified PRIME 2^k3^lm+1 with named (k,l).
- **(b) Arsenal routing:** Erdos203CoverS110 T17 (absorption is a GN instance: q ≤ 2Y+1
  ⟹ q | G_{N_Y}), T19, kill203 engine's dual-method M_min restricted to the box; mint
  **T21** (SMALL-PRIME ABSORPTION LAW) into Erdos203CoverS110.
- **(c) First concrete lemma:** the Y-seed: Y ≈ 10^3 — box = {(k,l) : 2^k3^lm+1 ≤
  (2Y+1)², m ≤ M_Y}, palette = all primes ≤ 2Y+1, one M_box exact-cover run per m-class
  — produces the first positive register: bounded-m 2D-Sierpiński nonexistence with
  named prime witnesses, plus the triaged survivor list (enemy candidates for Routes 1–2).
- **(d) Kill condition:** some m ≤ M_Y covers its whole box (a bounded 2D Sierpiński) —
  Route 3 stops certifying for that m (its tail escapes to Routes 1–2); if that m covers
  the entire lattice, #203 is answered YES and every route dies with it.

## 3. THE RECOMMENDED FIRST STRIKE

**ROUTE 1 at the next ring, tier 554400.** Why: it is the only route whose next action is
a single engine run on already-verified ground — palette(554400) complete (90 primes,
G_M stripped to 1, window-clean), B = 1.223692 > 1 so the kill must come from the room
instrument, and the T20 ring law (verified 22/22) converts every future doubling into a
9–18-digit three-gcd computation; Routes 2 and 3 each require minting a research-grade
lemma before their first run executes. Exact next action: (1) run the kill203_S110 room
battery at tier 554400 on the 90-prime true palette with the core-C0 sweep as at 277200,
dual-method M_min, kill factor printed as an exact rational; (2) bank T20 (ring-doubling
sign-split law) + the 554400 palette row into Erdos203CoverS110.lean, zero sorry,
CI-only, with Dpp/Dpm/Dmp as decide-checked constants; (3) on kill, ring again:
554400 → 1108800 by T20 (predicted new weight ≈ 0.015, shrinking) — the ladder law
becomes the standing front; on stall, escalate the stalled tier to Route 2's cap
program with Route 3's Y-seed running in parallel as the certificate factory.
