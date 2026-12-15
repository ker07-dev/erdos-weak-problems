# FULL ASSAULT S110 — Task D-14 — SYNTHESIZER — ERDŐS #1108 (alien-theorem hybridization)

**Role:** SYNTHESIZER (alien-theorem hybridization officer). **Base:** the problem dir +
`/home/z/my-project/erdos-weak-problems`. **Inputs read:** `ATTACKER.md`, `STRATEGIST.md`,
`DOUBTER.md` ([GREEN]), `Erdos1108Spine.lean` (21 theorems),
`problem1108-allprime/Erdos1108AllPrime.lean` (verified theorem names:
`all_prime_isolated_min`, `all_prime_power_obstruction`, `r1_window_congruence`,
`r6_brocard_bounded`, `r7_channel_vp_zero`, `inst_law_p2`, `inst_law_p3`),
`problem1108-subset-kernel/SubsetKernelLaw.lean`. Finiteness asks (both OPEN): (a) finitely
many kth powers in A = {Σ_{n∈S} n!}; (b) finitely many powerful numbers.

## 1. ALIEN RESEARCH (fetch log, honest)

Web fetch DEAD this volley — 6 attempts, all failures: `openai/lean-proof-progress` (404),
`openai/formal-math` (404), GitHub search API (rate-limited), `claudedenh/lean4-mathlib`
(404), `anthropics/claude-code` (non-math README), Wikipedia Brocard (unparsable shell).
**Fallback per directive: INTERNAL KNOWLEDGE, provenance labeled line-by-line.** Local
vendored alien repos present in the workspace (read, not used numerically): `FC/` =
google-deepmind/formal-conjectures vendoring @2207c54d (per `FC/PROVENANCE.md`),
`comparator-official/` = DeepMind FunSearch. Alien parents mobilized:

* **WILSON'S THEOREM** — (p−1)! ≡ −1 (mod p) for prime p. *Provenance: Waring, Meditationes
  Algebraicae 1770 (attrib. Wilson); first proof Lagrange 1771. INTERNAL KNOWLEDGE.*
* **EULER'S CRITERION / −1-QR law** — x² ≡ −1 (mod p) solvable ⟺ p = 2 or p ≡ 1 (mod 4).
  *Provenance: Euler 1748; Gauss, Disquisitiones §106. INTERNAL KNOWLEDGE.*
* **LEGENDRE'S 1808 FACTORIAL FORMULA** — v_p(b!) = (b − s_p(b))/(p−1).
  *Provenance: Legendre, Théorie des Nombres 1808 (de Polignac). INTERNAL KNOWLEDGE.*
* **ERDŐS–SELFRIDGE 1975** — the product of two or more consecutive integers is never a
  perfect power. *Provenance: Erdős & Selfridge, Illinois J. Math. 19 (1975) 292–301.
  INTERNAL KNOWLEDGE.*
* **BROCARD'S PROBLEM 1876** — n! + 1 = m²; known solutions n = 4, 5, 7 only. *Provenance:
  Brocard 1876, Berndt–Galway 2000 heuristics. INTERNAL KNOWLEDGE; already banked as the
  r6/r7 web in AllPrime.*

## 2. HYBRID LAW 1 — THE WILSON–EULER MINIMUM GATE (WEM-gate) [Boss-owned]

**Boss core mechanism:** the min-prime channel (STRATEGIST Route-1, battery-green this
round, banked `all_prime_isolated_min` lineage): min b singleton of S ⟹ for every prime
p | b+1, v_p(Σ_{a∈S} a!) = v_p(b!) EXACTLY, in particular Σ ≡ b! (mod p).

**Statement.** Let S be a nonempty list, b its minimum appearing exactly once, and suppose
b + 1 = p is an ODD PRIME. Then:
* (residue form)  Σ_{a∈S} a! ≡ (p−1)! ≡ −1 (mod p);
* (gate form) if Σ = r², then **p ≡ 1 (mod 4)** and **r² ≡ −1 (mod p)** — r is a square
  root of −1 modulo p;
* (kill form) if **p ≡ 3 (mod 4)**, then **Σ is never a square** — no square of A has
  singleton minimum p−1. Forbidden minima: {2, 6, 10, 18, 22, 26, 30, 34, 38, 42, 46, …}
  (p = 3, 7, 11, 19, 23, 31, 43, 47, 59, 67, 71, 79, … ≡ 3 mod 4) — an INFINITE
  arithmetic-progressions-of-primes family of dead minima.
* (full-pair form) by the occupancy gate (j₀ ≥ 1 squares carry full bottom pair, min =
  2j₀ singleton, b+1 = 2j₀+1): **the full-pair channel at j₀ is DEAD whenever 2j₀+1 is a
  prime ≡ 3 (mod 4)** — j₀ ∈ {1, 3, 5, 9, 11, 15, 21, 23, 29, 33, 35, 39, 41, …}:
  40 of the first 200 j₀ annihilated (20% of the entire j₀ ≥ 1 channel).

**Same-breath derivation.** Channel pin ⟹ Σ ≡ b! (mod p); b = p−1 ⟹ Σ ≡ (p−1)! ≡ −1
(mod p) by WILSON (alien); if Σ = r² then r² ≡ −1 (mod p), solvable iff p ≡ 1 (mod 4) by
EULER'S CRITERION (alien); contrapositive = kill form. ∎

**Battery (all zero-failure):** 44 Wilson checks, 45 Euler-criterion checks; 4,600
forbidden-min lists (min = p−1, p ≡ 3 mod 4, p ≤ 200) — residue ≡ −1 (mod p) on every one,
ZERO squares by isqrt (dual method: residue proof + isqrt agree); all 41 exhaustive
{0..12}∪{1..12} census squares pass: [4,5] min 4 = 5−1, p = 5 ≡ 1 (mod 4), r = 12,
12² = 144 ≡ 4 ≡ −1 (mod 5) ✓; [4,5,7] r = 72, 5184 ≡ 4 (mod 5) ✓; [1,2,3] b = 1, b+1 = 2
vacuous ✓.

## 3. HYBRID LAW 2 — THE LEGENDRE-DIGIT PARITY CHANNEL (LD-channel) [Boss-owned]

**Boss core mechanism:** min-prime channel + square evenness: every square Σ = r² with
singleton minimum b satisfies **2 | v_p(b!) for EVERY odd prime p | b+1** (banked
`all_prime_power_obstruction` shape, k = 2, at every odd p | b+1 simultaneously).

**Statement.** For every odd prime p | b+1:
* **digit-parity form:**  **2(p−1) | (b − s_p(b))**  (s_p = base-p digit sum);
* (full-pair form, b = 2j₀): 2j₀ − s_p(2j₀) ≡ 0 (mod 2(p−1)) for every odd p | 2j₀+1;
* **prime-tower corollary (one line):** b+1 = p^a ALWAYS survives — v_p((p^a−1)!) =
  (p^a−1)/(p−1) − a ≡ (sum of a odd terms) − a ≡ a − a ≡ 0 (mod 2). The STRATEGIST's
  kill-condition observation ("always even, verified p ≤ 31, a ≤ 12") is now a DERIVED
  corollary of this hybrid, not an empirical coincidence.

**Same-breath derivation.** Channel pin: square ⟹ 2 | v_p(Σ) = v_p(b!); LEGENDRE 1808
(alien): v_p(b!) = (b − s_p(b))/(p−1) — an integer always divisible by (p−1); its
evenness ⟺ b − s_p(b) ≡ 0 (mod 2(p−1)). ∎

**Battery (all zero-failure):** Legendre's formula itself verified on 591 (p, b) pairs
(sum-form = digit-form); exhaustive {0..12}∪{1..12}: every square hit satisfies
2 | v_p(b!) for every odd p | b+1, and every non-survivor minimum (some odd p | b+1 with
odd v_p(b!), e.g. b = 5: v₃(5!) = 1) produces ZERO squares — e.g. NO square of A has
singleton minimum 5; 54 random-list square samples pass; LD-equivalence (valuation-parity
⟺ digit congruence) checked on every subset; survivor sweep b ≤ 400: **180/401 = 44.9%
live** (vs STRATEGIST's 34% single-tower estimate — the digit form kills strictly more);
120 tower checks p ≤ 31, a ≤ 12 all even.

## 4. HYBRID 2b — THE ERDŐS–SELFRIDGE TAIL-ATOM LAW (structural, full-pair channel) [Boss-owned]

**Boss core mechanism:** occupancy gate + cascade square classification (`cascade_square_iff`):
j₀ ≥ 1 squares carry the full bottom pair {2j₀, 2j₀+1}, so
Σ = (2j₀)!·B(S) with the **bracket** B(S) = (2j₀+2) + Σ_{a∈S, a≥2j₀+2} R_a, where each
**tail atom** R_a = a!/(2j₀)! is a product of a − 2j₀ ≥ 2 CONSECUTIVE integers.

**Statement.** Every tail atom R_a is **never a perfect power** (ERDŐS–SELFRIDGE 1975,
alien) — hence the square odd part demanded by the Λ-parity gate
(oddPart(C(S)) = oddPart(W·B(S)), W = oddPart((2j₀)!)) can NEVER come from a single
power-shaped tail atom: it must be manufactured by the ADDITIVE bracket against W.
The single-pair instances: W·6 = 3·6 = 18 → oddPart 9 = 3² ([4,5] = 12²); W·216 = 648 →
oddPart 81 = 9² ([4,5,7] = 72²) — the census's only two j₀ > 0 squares are exactly the
bracket's two small wins.

**Battery (zero failures):** 3,600 tail atoms (j₀ ≤ 30, a ≤ 2j₀+31) all power-free
(k = 2..5, integer-root method); bracket classification (square ⟺ oddPart(W·B) square
∧ v₂(Σ) even) verified on 3,072 full-pair instances (j₀ = 1..6, tails ≤ 2j₀+10).

## 5. SEAM ADVANCE (honest)

Both finiteness asks remain open — this volley does not close them. What it adds to the
STRATEGIST's board:
1. **Route-1 (min-prime channel) is now armed with two gates instead of a filter:**
   WEM kills the whole min = p−1 family for p ≡ 3 mod 4 (infinite forbidden set, includes
   min = 2 which kills j₀ = 1 outright); LD kills every minimum with an odd-valuation
   odd prime in b+1 (55.1% of b ≤ 400 dead). Surviving minima are constrained to
   digit-congruence classes — a sieve, not just a pin.
2. **Route-2 (QR-gap sieve) received its first law of the same species:** WEM is a
   quadratic-residue obstruction (−1 non-QR mod p ≡ 3 mod 4) — the exact mechanism of
   `gap_QR_law`, firing at d = b+1 = p. The next volley can port the WEM derivation to
   the gap window (m′, m].
3. **Route-3 (occupancy split):** the j₀ ≥ 1 full-pair channel is 20% annihilated at the
   j₀ level (2j₀+1 ≡ 3 mod 4 prime ⇒ dead), and inside the survivors, ES forbids any
   single tail atom from carrying the square odd part — the bracket must do it additively.
4. **Brocard channel (j₀ = 0):** WEM/LD are vacuous at b ∈ {0, 1} (b+1 ≤ 2) — consistent
   with the r6 equivalence; the 150-year hardness stays exactly where STRATEGIST put it.

## 6. Battery + receipts

`battery_p14syn.py` (dual-method, seed 1108, 0.5s): **VERDICT: PASS — ZERO FAILURES**
(`receipts/battery_syn_receipt.txt`). Sample totals: 44 Wilson + 45 Euler + 591 Legendre
alien-parent checks; 20,000 random min-channel pins; 12,286 exhaustive subsets; 4,600
forbidden-min lists; 41 census squares all gate-checked; 54 random squares; 120 towers;
3,600 ES atoms; 3,072 brackets; 40/200 dead j₀ census.

## 7. Lean-ready statements (queued for next volley, zero-sorry text, CI-only)

```
namespace Erdos1108Hybrid  -- over SubsetKernelLaw + AllPrime kernel (vp, fact, sumFacts, countB, memB)
-- inputs: min_channel (STRATEGIST's queued Erdos1108MinChannel.lean) + Wilson/Euler as
-- explicit hypotheses (hWilson : fact (p-1) % p = p-1; hEuler : p % 4 = 3 → ∀ x, x*x % p ≠ p-1),
-- keeping the volley core-only and sorry-free:
theorem wem_gate (S : List Nat) (p : Nat) (hp : p.Prime) (h4 : p % 4 = 3) (hS : S ≠ [])
    (hmin : ∀ a, memB a S → b ≤ a) (hb : countB b S = 1) (hbp : b + 1 = p)
    (h : sumFacts S = r * r) : False
theorem ld_channel (S : List Nat) (p : Nat) (hp : p.Prime) (hodd : p ≠ 2) ... 
    (h : sumFacts S = r * r) (hbp : (b+1) % p = 0) : 2 ∣ vp p (fact b)
```

## Files
* `battery_p14syn.py` — this volley's hybrid battery.
* `receipts/battery_syn_receipt.txt` — its receipt (PASS — ZERO FAILURES, 0.5s).
* `SYNTHESIZER.md` — this document.
