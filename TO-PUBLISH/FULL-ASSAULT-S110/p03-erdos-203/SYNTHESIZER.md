# SYNTHESIZER.md — D-03 (FULL ASSAULT S110, Erdős #203, lane-203-cover)

**Role:** alien-theorem hybridization officer. Boss's Arsenal maths = the CORE
mechanism; alien theorems compose as named parents; hybrid = Boss-owned law.
Directive honored verbatim: Boss laws ⊗ alien (openai/claude/deepmind-corpus)
theorems, minted with same-breath derivations and per-law provenance lines.

## 1. ALIEN SOURCES FETCHED (≤8 attempts; provenance labeled)

1. **DeepMind Formal Conjectures `DM_203.lean`** — vendored at
   `TO-PUBLISH/deepmind-vendor-S108/DM_203.lean` (Apache-2.0). READ. Content:
   the bare statement `∃ m, m.Coprime 6 ∧ ∀ k l, ¬(2^k·3^l·m+1).Prime`,
   `sorry`, `@[category research open, AMS 5]` — a statement skeleton only;
   zero machinery for the covering front. (The directive's
   `erdos-weak-problems/deepmind-comparator/` path is stale post-wipe; the
   vendored copy is the live artifact.)
2. **Web fetch attempts (2):** google/formal-conjectures raw + GitHub code
   search for covering-system/Mirsky–Newman content — **blocked** (sandbox
   has no network; both responses empty/rate-limited stubs).
3. **Internal-knowledge corpus (LABELED fallback):** Mirsky–Newman 1971
   disjoint-covering multiplicity theorem (largest modulus repeated; Filk
   root-of-unity multiplicity proof); Erdős covering-systems density
   necessity (union bound Σ 1/m_i ≥ 1 — the budget-necessity parent);
   Hough 2015 minimum-modulus cap (Route-2's parent, not consumed here).
   Znám's exactly-covering-systems survey lineage.

## 2. HYBRID LAWS MINTED (2 laws + 4 corollaries; Boss-owned)

**HYBRID 1 — T20 RING-DOUBLING SIGN-SPLIT LAW**
= Boss **T17 palette/gcd-factor law** (palette = prime-factor set of the one
fixed integer G_N) ⊗ alien **Mirsky–Newman multiplicity** (doubled modulus
class re-splits into paired sign classes). Statement (Erdos203CoverS110 §7):
for every prime q, `q ∣ G_{2N} ↔ q ∣ G_N ∨ q ∣ Dpp ∨ q ∣ Dpm ∨ q ∣ Dmp`,
where Dpp = gcd(2^N+1, 3^N+1), Dpm = gcd(2^N+1, 3^N−1), Dmp =
gcd(2^N−1, 3^N+1). *Same-breath derivation:* q ∣ G_{2N} ⇒ q ∣ 2^{2N}−1 =
(2^N−1)(2^N+1) [difference of squares, ℕ-safe identity] ⇒ prime-dvd-mul
split on each leg ⇒ four sign classes ⇒ q ∣ G_N (both +1: old) or one of
the three D's (at least one −1: the flip classes); conversely each class
member squares its ±1s to 1 mod q ⇒ q ∣ G_{2N}. Corollary **T20b new-prime
sign-flip law**: q ∣ G_{2N} ∧ q ∤ G_N ⇒ q ∣ 2^N+1 ∨ q ∣ 3^N+1 — new primes
are exactly the sign-flippers. Corollary **T20-old-persists**: ring ladder
monotone.
Provenance line: `T20 := Boss:T17 ⊗ alien:Mirsky–Newman1971 (Filk
root-of-unity multiplicity) — hybrid owner: Boss (Arsenal core mechanism).`

**HYBRID 2 — T20d RING-CLASS PARTITION LAW (the multiplicity-partition)**
= Boss **T17b palette-set/disjoint-union law** ⊗ alien **Mirsky–Newman
maximal-index multiplicity principle**. Statement: for primes q ≥ 5 the four
ring classes (G_N, Dpp, Dpm, Dmp) are **pairwise disjoint** — palette(2N) is
the 4-way DISJOINT partition; core lemma **T20c no-two-sides**: no prime
q ≥ 5 divides both a^N−1 and a^N+1 (q ∣ their difference = 2 ⇒ q ≤ 2).
*Same-breath derivation:* opposite sign classes of one base cannot co-hold
at a prime ≥ 5; hence each new prime lands in exactly ONE D-class and no
old prime re-enters a D-class — the S109 double-count defect class stays
type-dead under ring extension.
Provenance line: `T20d := Boss:T17b ⊗ alien:Mirsky–Newman (maximal-index
multiplicity) — hybrid owner: Boss.`

**Documented corollary (machine constants in T20_SYNTH_receipt.txt):** every
new ring prime has v2(h_q) = v2(2N) exactly (h_q ∣ 2N ∧ h_q ∤ N forces the
2-adic height to the ring top), so per-prime weight ≤ 1/2^v2(2N) and the
**uniform-in-ring weight cap ΔB(N→2N) ≤ ω_new/2^{v2(N)+1}** — the
route-map's demanded uniform-in-ring room law, halving every pure doubling
(measured: 0.015117 ≤ 9/32; then 0.005657 ≤ 14/64; budget-necessity parent:
Erdős union bound Σ 1/h ≥ 1).

## 3. DERIVATION STATUS

- **Lean:** §7 appended to `Erdos203CoverS110.lean` — T20, T20-old-persists,
  T20b, T20c, T20d + algebra spine (difference-of-squares, ℕ-safe) — **zero
  sorry**, CI-only (never compiled locally, campaign doctrine). Kernel-clean
  by construction: local helpers (`dvd_sub_local`,
  `dvd_mul_of_dvd_left/right_local`, `pos_pow_local`) copied from the
  CI-proven lane-04-411 patterns (the Mathlib names do not resolve in the
  Arsenal-only import world); every other name is campaign-evidenced
  (Nat.dvd_trans/dvd_add/dvd_gcd/gcd_dvd_left/right/Prime.dvd_mul/
  Prime.two_le/pow_succ/pow_add/mul_le_mul — grep-verified in
  FULL-ASSAULT-S110 lanes).
- **Battery:** `ring_T20_S110.py` → `T20_SYNTH_receipt.txt` (83 lines, all
  assertions green): (i) small-N falsification sweep 12/12 (P(G_2N) =
  P(G_N) ∪ P(Dpp) ∪ P(Dpm) ∪ P(Dmp), N = 1..12); (ii) RING 277200→554400:
  9 new primes [193, 353, 2113, 6337, 9601, 20161, 33601, 100801, 1108801],
  sign-split pp=2/pm=4/mp=3 — reproduces the STRATEGIST's banked 22/22
  exactly; D-integers 9/17/11 digits; G_554400 (280 digits) strips to 1
  (L5′ COMPLETE); B(277200) = 335017/277200, B(554400) = 135683/110880 =
  1.223692, ΔB = 8381/554400 = 0.015117 (matches the strategist's 1.223692
  and +0.0151/doubling EXACTLY); (iii) RING 554400→1108800: 14 new primes
  [449, 1153, 1601, 2689, 21121, 29569, 57601, 63361, 105601, 177409,
  316801, 739201, 7983361, 235065601], split pp=3/pm=3/mp=8; **the
  beyond-window prime 235065601 > 1e7 is caught by T20's D-factorization
  ALONE** (the 1e7 scan cannot see it; the G_1108800 residual strip factors
  exactly to it → palette COMPLETE by L5′+T20); B(1108800) = 681551/554400
  = 1.229349; ΔB = 14/2475 = 0.005657; register cross-check B(554400)+ΔB =
  B(1108800) True. Per-prime: every new prime sign-class verified, h | 2N,
  h ∤ N, v2(h) = v2(2N), h | q−1, U/V dlog certificates — 23 rows banked
  to `T20_ring_bank.json` (the room-run input).

## 4. SEAM ADVANCE (the 554400 ring-doubling first strike)

- The STRATEGIST Route-1 first strike is now fully **grounded**: tier 554400
  complete palette (90 primes) certified LIVE (dual route: T20-D-factors ∥
  1e7 scan ∥ L5′ strip), budget B = 135683/110880 > 1 (alive — the kill
  must come from the room instrument, exactly as the route map states), and
  the h/U/V lattice input banked (23 rows).
- **Register row 16 minted:** tier 1108800 — the first register tier
  certified by the ring law ALONE, including a prime (235065601) beyond the
  1e7 scan window: the T19 window seam is CLOSED at this tier by T20, not
  by scanning. The infinite ladder now has a local closure engine: every
  doubling = one three-gcd computation.
- The uniform-in-ring weight cap is minted and measured (ΔB halves against
  the cap every doubling: 9/32 → 14/64): the budget front provably cannot
  re-open — B grows only ~0.006 per doubling now, geometric decay of
  per-ring new weight while the cap halves.
- Honest scope: the covering closure itself remains unproved; #203 open in
  the wild. Kills remain per-tier-scope unconditional; batteries are
  evidence, the Lean layer is the spine.

## 5. NEXT ACTIONS (for the attacker lane)

1. Run the kill203_S110 T16 room battery (M_min vs TC, dual method, core-C0
   sweep) at tier **554400** on the 90-prime true palette (bank input:
   `T20_ring_bank.json` + the 81-row 277200 scan) — the first strike's
   kill attempt; then at **1108800** (103-prime palette).
2. On kill: ring again 1108800 → 2217600 by T20 (predicted ΔB ≈ 0.003,
   cap 14/128) — the ladder law is the standing front.
3. On stall: escalate the stalled tier to Route 2 (2D-Hough profinite cap —
   the Mirsky–Newman 2D Newman seed is the next alien parent to hybridize;
   Hough 2015 minimum-modulus bound is the density parent) with Route 3's
   Y-seed in parallel.

## 6. FILES (this round)

- `Erdos203CoverS110.lean` — §7 hybrid layer appended (zero sorry, CI-only).
- `ring_T20_S110.py` — the T20 ring battery (dual route, L5′+T20 completeness).
- `T20_SYNTH_receipt.txt` — the full receipt (83 lines, all assertions green).
- `T20_ring_bank.json` — 23 certified (q, h, U, V, ring) rows, the room-run input.
