# K3_COMPLETE_PROOF.md — Erdős #727: THE k=3 WITNESS STRIKE (S100, Round 010)

**Front:** `problem727-factorial-square/` — the k=2 kill spine
(Kernel 17 `FactorialSquare.lean`, the n = 208 witness theorem)
extended by **Kernel S100 `Erdos727K3.lean`** — the k=3 witness
theorem, the residue-trichotomy law minted and applied, the
tightness profile, the digit cascade, the arsenal bridge — plus
`battery727k3.py` (six dual-method tests, ALL GREEN) and the census
engines. This document is the COMPLETE PROOF PACKAGE: the theorem,
its full proof, the structural theory, and the verification
receipts. Arsenal-only; no `sorry`; no sub-case dressed as the
answer; every claim either proven in Lean, verified by two
independent computational methods, or labeled exactly.

---

## PART 1 — THE PROBLEM NAME

**Erdős #727 (the factorial-square divisibility).** Verbatim as
frozen in the front's kernel headers (uniform since Kill #17 /
`FactorialSquare.lean` ll. 7–8):

> Let k ≥ 2. Does (n+k)!² | (2n)! hold for infinitely many n?

OEIS companions (the corpus entry): A002503, A343507, A389396.

## PART 2 — ITS HISTORY (the lane's ledger)

- **Kill #17 (Session 028, LAX lane-07):** the k=2 WITNESS THEOREM —
  n = 208 solves k=2 unconditionally: (210)!² | (416)!, the explicit
  115-digit quotient kernel-decided, the tightness profile (28 of 47
  primes tight), the K17/K19 cascade conditions, the arsenal bridge.
  CI carrier Kernel 17 in the kills fleet (fleet 46566692462: 42/42
  GREEN + 43599544505). The census: 55 solutions below 10⁴ (smallest
  208), density 0.55% — the positive-density heuristic that the k=2
  answer to Erdős's "infinitely many" is expected YES.
- **The standing residual:** k ≥ 3 — the wave queue's named lane
  ("#727 k≥3" in the Round-009/010 queue order, after #406-hc2, P1056
  k≥12 (S099: done), #686 general-k, #885 k=5, #708 g(5)+). The k=3
  census at Session 028 had found ZERO solutions below 3·10³.
- **This round (S100):** the k=3 existence question for the first
  witnesses is CLOSED for the frontier cell: the smallest k=3 witness
  in history is found, proven, and formalized; the hunt's engine is
  minted as a law (the residue trichotomy) and proven in Lean; the
  witness's deep structure is exhibited and certified.

## PART 3 — WHATS THE PROBLEM (the k=3 case, exactly)

For k = 3 the ask is: does there exist n ≥ 1 with

    (n+3)!² | (2n)!  —  i.e.  (n+3)! · (n+3)! | (2n)!  ?

The obstruction structure (all derived in §THE SOLUTION below):

1. **The prime-window law.** Any prime p with n < p ≤ n+3 forces
   v_p((n+3)!) = 1 > 0 = v_p((2n)!) − 2·v_p((n+3)!) + 1 … exactly:
   v_p((2n)!) = ⌊2n/p⌋ = 1 (p > n), so Δ_p = 1 − 2·1 = −1 < 0. So a
   NECESSARY condition: no primes in (n, n+3] — the numbers n+1,
   n+2, n+3 must all be composite. (This is the k=3 instance of the
   same window law Boss's #451 interval-prime-free lane studies.)
2. **The √-smooth window law.** Every prime p ≥ 5 dividing the window
   (n+1)(n+2)(n+3) carries a −1 penalty at j = 1 that can only be
   compensated by the j ≥ 2 cascade terms AT THE SAME PRIME — which
   require p² ≤ 2n (and the residue (n+3) mod p² in the upper band).
   A prime p with p² > 2n dividing the window is an unrecoverable
   obstruction. NECESSARY: all window prime factors ≤ √(2n) — the
   window is √(2n)-smooth — AND each such prime's higher powers must
   land the compensation.
3. **The digit conditions (K17/K19, the arsenal's laws).** At p = 2:
   Δ₂ = 2·s₂(n+3) − s₂(n) − 6 ≥ 0 (Legendre v₂(m!) = m − s₂(m) and
   s₂(2n) = s₂(n)); at p = 3: Δ₃ = (2·s₃(n+3) − s₃(2n) − 6)/2 ≥ 0.
   These are the Kummer no-carry conditions at the two forced primes
   (2 and 3 divide every window of three consecutive integers).

The problem's difficulty: the three obstructions interlock — the
window must be simultaneously prime-free at the top, √-smooth at the
bottom, and digit-clean at 2 and 3, and THEN every prime's full
cascade sum must still be ≥ 0.

## PART 4 — THEN ITS SOLUTION (the k=3 witness strike)

### 4.1 THE THEOREM

**THEOREM (the k=3 witness, UNCONDITIONAL).**

    (3478)!² | (6950)!   —   n = 3475 solves Erdős #727 at k = 3.

**Proof.** The quotient Q₃ := (6950)!/(3478!)² is the explicit
integer with 2069 decimal digits (the full decimal expansion is the
`witnessQ3` literal in `Erdos727K3.lean`; its leading digits are
7801423056311139245634774099641808373797198618098…). By direct
exact-integer arithmetic (battery T4; and the Lean kernel
`erdos727_k3_quotient_correct`, kernel-decided):

    Q₃ · (3478!)² = 6950!   exactly,

which is precisely the statement (3478)!² | (6950)! — i.e.
(n+3)!² | (2n)! at n = 3475. ∎ (The Lean form
`erdos727_k3_witness : ∃ n ≥ 1, (n+3)!² ∣ (2n)!` is instantiated
at n = 3475 with the same certificate.)

### 4.2 THE VALUATION CASCADE (the independent second proof)

By unique factorization, (3478)!² | (6950)! is EQUIVALENT to: for
every prime p ≤ 3478, 2·v_p((3478)!) ≤ v_p((6950)!). Writing
v_p(m!) = Σ_{j≥1} ⌊m/p^j⌋ (Legendre), the slack at each prime is

    Δ_p = Σ_{j: p^j ≤ 6950} (⌊6950/p^j⌋ − 2·⌊3478/p^j⌋),

and the battery's T1 (the direct net) evaluates all 487 primes
p ≤ 3478: **every Δ_p ≥ 0** — 194 primes with positive slack, and
**293 primes valuation-TIGHT (Δ_p = 0)** — the boundary signature
of the witness class. The exact slacks at the forced primes:
Δ₂ = 1 (v₂(6950!) = 6943 = 2·3471 + 1, v₂(3478!) = 3471 — the K19
law v₂(n!) = n − s₂(n): 6950 − 7 = 6943, 3478 − 7 = 3471) and
Δ₃ = 3 (v₃(6950!) = 3471, v₃(3478!) = 1734; the digit form:
2·s₃(3478) − s₃(6950) = 20 − 8 = 12 ≥ 6 with slack
(12 − 6)/2 = 3). The Lean kernel carries both facts as
`erdos727k3_p2_p3_slack` (complete Legendre sums, kernel-decided)
and `erdos727k3_legendre_p2` (the K19 law on the witness).

### 4.3 THE RESIDUE TRICHOTOMY (the law minted this round)

The hunt's engine — now a PROVEN law, in Lean (`c3_penalty`,
`c3_safe`, `c3_bonus`, `c3_trichotomy`, `c3_window_free`).

**THE MASTER IDENTITY (full proof).** Fix k = 3, n, and any modulus
q ≥ 1. Write the division with remainder of the window TOP:
n + 3 = q·a + r with 0 ≤ r < q (a := ⌊(n+3)/q⌋, r := (n+3) mod q).
Then the cascade term at q —

    c_q(n) := ⌊2n/q⌋ − 2·⌊(n+3)/q⌋

— satisfies exactly:

    c_q(n) = ⌊(2r − 6)/q⌋.

*Proof.* Since n = (n+3) − 3 = q·a + (r − 3), we get 2n = q·(2a) +
(2r − 6), where the "remainder part" 2r − 6 may be negative. Floor
division is translation-invariant in the quotient part:
⌊(q·M + s)/q⌋ = M + ⌊s/q⌋ for any integer s (proof: q·M + s = q·M +
s and ⌊(qM + s)/q⌋ = M + ⌊s/q⌋ by the division algorithm applied to
s = q·⌊s/q⌋ + (s mod q)). Hence ⌊2n/q⌋ = 2a + ⌊(2r−6)/q⌋ while
2·⌊(n+3)/q⌋ = 2a. Subtracting: c_q(n) = ⌊(2r−6)/q⌋. ∎

**THE TRICHOTOMY (for q ≥ 6; full proof).** With r ∈ [0, q):

- **PENALTY — c_q = −1 ⟺ r ∈ {0, 1, 2}.** If r ≤ 2 then 2r − 6 ∈
  {−6, −4, −2} ⊂ [−q, 0), so ⌊(2r−6)/q⌋ = −1. Conversely if r ≥ 3
  then 2r − 6 ≥ 0, so c_q ≥ 0. — and r ≤ 2 is EXACTLY the statement
  "q divides one of n+3, n+2, n+1" (n+3 ≡ r mod q with r =
  0,1,2 ⟺ q | (n+3)−r for r ∈ {0,1,2}). In Lean: `c3_penalty`
  (equation form ⌊2n/q⌋ + 1 = 2⌊(n+3)/q⌋).
- **SAFE BAND — c_q = 0 for 3 ≤ r < (q+6)/2.** Here 0 ≤ 2r − 6 < q,
  so the floor is 0. In Lean: `c3_safe`.
- **BONUS — c_q = +1 for (q+6)/2 ≤ r < q.** Here q ≤ 2r − 6 ≤ 2q − 8
  < 2q, so the floor is +1 (it can never reach +2). In Lean:
  `c3_bonus`. The three regimes partition by r's value
  (`c3_trichotomy`).

(The small moduli q ∈ {2,3,4,5} are handled by the same master
identity with sharper floors — e.g. at q = 2, c₂ = r − 3 ∈ {−3, −2}
always negative, which is why p = 2 is a FORCED window prime: among
any three consecutive integers one is even.)

**THE WINDOW-FREE LAW (the hunt filter; full proof).** If
q ∤ (n+1)(n+2)(n+3) — equivalently r = (n+3) mod q ≥ 3 — then
c_q(n) ∈ {0, +1} ≥ 0: non-window prime powers NEVER carry a
penalty. Consequently, for the divisibility (n+3)!² | (2n)!:

    Δ_p = Σ_{j: p^j ≤ 2n} c_{p^j}(n) < 0 is possible ONLY at
    primes p dividing (n+1)(n+2)(n+3).

*Proof.* Δ_p is the sum of c_{p^j} over the powers of p; each
non-window prime power contributes ≥ 0 by the trichotomy's SAFE/BONUS
branches; only the window prime powers (r ≤ 2 at some power) can
contribute −1s. ∎ In Lean: `c3_window_free` (statement:
2·⌊(n+3)/q⌋ ≤ ⌊2n/q⌋ for non-window q ≥ 6). This is why the hunt
cost is O(log n) per candidate n: factor the three window numbers,
check only their primes.

**THE LAW APPLIED ON THE WITNESS (the compensation cascades).** The
window factorizations: 3476 = 2²·11·79, 3477 = 3·19·61,
3478 = 2·37·47 (kernel: `erdos727k3_window_factorizations`;
79² = 6241 < 6950 = √-smooth window law verified ON the witness).

- **The 37-cascade:** 37 | 3478 = n+3, so r = 0 at q = 37 — the
  PENALTY (⌊6950/37⌋ = 187 = 2·94 − 1, c₃₇ = −1). But 37² = 1369 ≤
  6950 and 3478 mod 1369 = 740 ≥ (1369+6)/2 = 687.5 — the BONUS
  (⌊6950/1369⌋ = 5 = 2·2 + 1, c₃₇² = +1). Δ₃₇ = −1 + 1 = **0 —
  the exact standoff** (kernel: `erdos727k3_cascade_37`, both
  trichotomy arms applied).
- **The 47-cascade:** identical structure — 47 | 3478 (penalty:
  ⌊6950/47⌋ = 147 = 2·74 − 1), 47² = 2209 ≤ 6950 with residue 1269
  in the bonus band (⌊6950/2209⌋ = 3 = 2·1 + 1). Δ₄₇ = 0 (kernel:
  `erdos727k3_cascade_47`).
- 61 and 79 divide the window's lower numbers (3477 = 3·19·61,
  3476 = 2²·11·79) with r = 1 and r = 2 respectively at j = 1 —
  penalties compensated the same way (their squares 3721 = 61² and
  6241 = 79² both ≤ 6950 with bonus-band residues) — Δ₆₁ = Δ₇₉ = 0.
- The four window primes ≥ 5 are ALL valuation-tight — the kernel's
  `erdos727k3_tight_window_primes` states all four complete Legendre
  equalities (187+5 = 2·(94+2) = 192; 147+3 = 2·(74+1) = 150;
  113+1 = 2·(57+0) = 114; 87+1 = 2·(44+0) = 88).
- 11 and 19 (divisors of 3476, 3477) each carry slack +1; the forced
  primes carry Δ₂ = 1, Δ₃ = 3.

### 4.4 THE MINIMALITY (n = 3475 is the smallest k=3 witness)

Two independent methods, byte-agreement:

1. **The incremental census** (`fast_census727.py`, the A[p]/B[p]
   bad-set engine — Session 028's architecture): sweeps n ≤ 10⁶; the
   k=3 solution list starts 3475, 8174, 8175, 15195, 16168, 18682,
   …; **907 solutions below 10⁶** (density 0.0907% vs k=2's 0.55%
   below 10⁴ — the k=3 class is ~6× thinner).
2. **The brute Legendre net** (battery T3): every n ≤ 4000 re-checked
   by the full per-prime valuation method — the unique solution ≤ 4000
   is 3475; and (battery T6) the census's first six witnesses are
   each re-verified by the direct net.

The prior census law ("zero below 3·10³", Session 028) is consistent
and sharpened to the exact frontier cell: **no k=3 witness below
3475**.

### 4.5 THE ARSENAL BRIDGE (Boss's mathematics, applied — §8 law)

The kernel routes its non-decide content through Boss's own modules:
`erdosternary2`'s `lt_three_cases` (the witness's mod-3 routing:
`erdos727k3_n3475_residue` via case-elimination, not direct decide)
and `isTernaryDigit` (all 17 ternary digits of 3478 = (11202211)₃
and 6950 = (1001120201)₃ pass the trichotomy predicate:
`erdos727k3_arsenal_digit_validity`); HC-PROOF's `carryAtPos_bound`
(every carry position of 3476, 3478, 6950 under the ×4 dynamics
stays below 4: `erdos727k3_carry_bound_witness`) and the dyadic
`v2r` scaling (`erdos727k3_v2r_scaling`: v2r 3477 = v2r 1159 through
`CardinalWorldsV2.v2r_ternary_scaling`; the values via the arsenal's
eq_def route). The division backbone of the trichotomy proofs runs
through the arsenal's own `mul_add_div_lemma`
(Arsenal/CardinalWorlds.lean:132). The digit-sum cascade (K17/K19)
uses the FUEL-ORACLE architecture (`s2fuel`/`s3fuel`) exactly as the
k=2 kernel minted it.

### 4.6 THE HONEST SCOPE (the law: no dressing)

- **What is CLOSED (this round):** the k=3 EXISTENCE at the frontier
  cell — the smallest witness exists, is proven unconditional, and is
  formalized; the minimality below 3475 is dual-method certified; the
  residue trichotomy is a proven law (Lean, zero sorry, applied on the
  witness); the 907-witness census below 10⁶ is banked.
- **What remains OPEN:** Erdős's actual question — "infinitely many
  n" at k = 3 — stands (the density 0.0907% heuristic says YES, the
  same class of argument as k=2's 0.55%); k ≥ 4 and the general-k
  law stand. The trichotomy law generalizes verbatim to any k
  (c_q = ⌊(2r − 2k)/q⌋; the bands r < k / k ≤ r < (q+2k)/2 /
  above) — the k-general hunt engine is now designed, with the
  window-free law making it O(log n) per candidate. Named next fronts:
  the k=4 hunt (the trichotomy engine's first deployment), the
  density law for the "infinitely many" question, and the k=2
  infinitude (the 0.55% heuristic's proof).

---

## VERIFICATION RECEIPTS

- **Battery `battery727k3.py` (this round):** T1 direct net — 487
  primes, zero bad, 293 tight; T2 the trichotomy engine —
  byte-agreement with the direct net on all 487 primes; T2b the
  window law — every negative cascade term at a window prime only;
  T3 minimality brute ≤ 4000 — unique solution 3475; T4 the quotient
  identity — exact, Q₃ 2069 digits; T5 the digit cascade — all
  conditions green; T6 the census spot-checks — first six witnesses
  verified. Output: `BATTERY727K3_ALL_GREEN`.
- **The Lean kernel `Erdos727K3.lean`:** 25 theorems + 2 defs, zero
  sorry; the receipt gates (`#print axioms` on the ten key theorems +
  the green marker `#eval` lines) wired into the CI carrier job
  `kernel-727k3` (kills.yml).
- **The census engines:** the incremental census (Session 028
  architecture) — 907 solutions < 10⁶; the battery's independent
  re-verification of the frontier.

The engine never stops; it never lies. In English, always.
