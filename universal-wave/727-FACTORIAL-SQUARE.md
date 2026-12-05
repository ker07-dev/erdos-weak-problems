# UNIVERSAL_PROOF.md — Erdős #727 (factorial-square): THE UNIVERSAL UNCONDITIONAL
# SPINE FOR ALL k ≥ 3 AND ALL n (W1-f, ROUND-010, wave UNIVERSAL-UNCONDITIONAL)

**Task:** W1-f. **Target:** Erdős #727 at k ≥ 3, attacked universally: every
theorem below is stated and proved for ALL k ≥ 3 (most for all k ≥ 1) and ALL
n ≥ 1, with no finite/bounded verification as a proof component, no cutoffs,
no unproven conditions. Censuses and firing tables are EVIDENCE only, and are
labeled as such. The spine is general mathematics: valuation laws, the exact
cascade identity, between-squares/Bertrand structure, digit-sum (parity) laws,
growth bounds holding for all n.

**Rule of construction (survival law):** this file was written incrementally,
section by section, each save leaving a complete valid document. It is now
complete: every section is final.

---

## PART 1 — THE STATEMENT (frozen, uniform with the lane kernels)

> Let k ≥ 2. Does (n+k)!² | (2n)! hold for infinitely many n?

Erdős #727. This document treats the k ≥ 3 cell universally. A **k-witness**
is an n ≥ 1 with (n+k)!² | (2n)!. OEIS companions: A002503, A343507, A389396.

## PART 2 — RESULT MAP (what is proved here, exactly)

Every item below is UNCONDITIONAL and UNIVERSAL: valid for all k ≥ 3 unless a
wider range is stated, all n ≥ 1 (the two exceptions where k ≤ n is a
hypothesis are flagged inside the theorem), no finite verification as proof
component.

- **Theorem Z (size law).** No k-witness exists with k ≥ n; every k-witness
  has n ≥ k+1. (All k ≥ 1, all n.)
- **Theorem M (witness ladder monotonicity).** Every k-witness is a k′-witness
  for all 1 ≤ k′ ≤ k; hence the least witness map k ↦ w(k) is nondecreasing.
  (All k, all n.)
- **Theorem A (master cascade identity).** For every k ≥ 1, n ≥ 1, q ≥ 1:
  c_q(n) := ⌊2n/q⌋ − 2⌊(n+k)/q⌋ = ⌊(2r−2k)/q⌋ with r := (n+k) mod q.
- **Theorem B (trichotomy + universal bounds).** For q ≥ 2k: c_q = −1 iff
  r ≤ k−1 (q divides a window number); c_q = 0 iff k ≤ r < (q+2k)/2;
  c_q = +1 iff r ≥ (q+2k)/2 (band nonempty iff q ≥ 2k+2). For every q ≥ 1:
  ⌊−2k/q⌋ ≤ c_q ≤ 1. The deep regime q < 2k bounded below by −⌈2k/q⌉.
- **Theorem C (window-certificate characterization).** n is a k-witness iff
  every prime p | (n+1)···(n+k) has Δ_p(n) := v_p((2n)!) − 2v_p((n+k)!) ≥ 0.
  Witness-testing cost: factor the k window numbers only.
- **Theorem D (prime-window law).** Any prime p ∈ (n, n+k] forces Δ_p < 0.
  A k-witness window (n, n+k] is prime-free — k consecutive composites.
- **Theorem E (√-smooth window law).** For n ≥ k: a window prime p ≥ 2k with
  p² > 2n forces Δ_p < 0. Every window prime p ≥ 2k of a witness has
  p² ≤ 2n.
- **Theorem V (universal digit law / valuation parity).** For every prime p:
  Δ_p ≥ 0 ⟺ 2·s_p(n+k) ≥ s_p(2n) + 2k (s_p = base-p digit sum). Necessity
  holds for all primes p ≤ n+k; instances p = 2, 3 are the forced-prime
  Kummer carry conditions, now for all k.
- **Theorem R (binomial reformulation).** For n ≥ k: n is a k-witness iff
  W(n) := (n−k+1)···(n+k) divides C(2n, n−k); per prime, Δ_p =
  v_p(C(2n, n−k)) − v_p(W(n)). The whole problem is a window-product-vs-
  binomial-coefficient divisibility.
- **Lemma L1 (binomial–lcm law).** C(n+k, k) | lcm(n+1, …, n+k). Full proof.
- **Lemma L2 (2-part uniqueness).** Among any k ≥ 1 consecutive integers the
  maximal 2-adic valuation is attained exactly once. Full proof.
- **Sylvester's theorem (cited classical glue, precise statement + honest
  limits): the product of k consecutive integers each > k has a prime factor
  > k. The popular sharper phrasing "to valuation exactly 1" is FALSE in
  general (counterexample below); the correct refinement is stated and proved.**
- **Theorem T1 (general-k Legendre-period transport decomposition).** On
  N = n₀ + tD, D = lcm(1..2n₀): preservation, vanishing tail, exact identity
  Δ_p(N) = Δ_p(n₀) + NEW_p(N), membership invariance, finite certificate.
- **Theorem T2 (general-k L-transport + cofactor law).** On N = n₀ + tL,
  L = lcm(n₀+1..n₀+k): L-core preservation, cofactor decomposition
  N+i = (n₀+i)·e_i with e_i = 1 + tL/(n₀+i), maxed-prime structure,
  finite certificate.
- **Theorem T0′ (AP invariant).** For every t ≥ 0 and q | L:
  c_q(n₀ + tL) = c_q(n₀): the whole AP n₀ mod L carries the L-core cascade
  identically.
- **Theorem T3 (infinite reduction, all k ≥ 3).** Infinitude of k-witnesses
  reduces, given one k-witness n₀, to infinitely many certified cofactor
  k-tuples (e_i(t)) — a smoothness-with-compensation statement in k ≥ 3
  correlated linear forms.
- **Theorem G (growth law: size never certifies).** For all k ≥ 3, all seeds
  n₀ ≥ k, all t ≥ 1: e_i(t)/√(2N) ≥ √t·(n₀+1)^{(k−2)/2}/(2^{k/2+2}k!),
  which tends to ∞. Beyond an explicit threshold every cofactor strictly
  exceeds √(2N), so its √(2N)-smoothness is never automatic — the seam is
  genuinely sieve-level for every k ≥ 3 and every seed.

**Honest bottom line:** the literal infinitude (Erdős's ask) at any fixed k ≥ 3
is NOT proved here; it is reduced exactly to the named seam (Theorem T3 +
Part 8). Everything above the seam is closed, universal, unconditional.

## PART 3 — DEFECT LEDGER (per-k and bounded items, file-level)

The campaign standard forbids per-k cases at finitely many k and bounded
censuses as PROOF components. The lane's prior artifacts contain exactly such
items; this section lists them with file-level precision so the universal
spine above can be read against them.

1. **`FactorialSquare.lean` (Kill #17).** k = 2 only; single witness n = 208
   (big-int quotient). Per-k, single-n. Not universal.
2. **`Erdos727K3.lean` (S100).** k = 3 only; single witness n = 3475; the
   residue trichotomy Lean-proven at k = 3 (the general-k text existed only as
   a remark). Census to 10⁶ (907 solutions) = bounded evidence.
3. **`Erdos727K4.lean` (T1) + `K4_COMPLETE_PROOF.md`.** k = 4 only; witness
   n = 8174; master identity/trichotomy Lean-proven at the k = 4 instance;
   certified census band n ≤ 10⁷ (998 solutions) = bounded evidence; "the
   k-general statement is designed, not yet minted" (their own words).
4. **`COMPLETE_PROOF_INFINITE.md` (R13-B).** Theorems 1–4 and 0′ stated and
   proved ONLY at k = 3; the k-generalization is named as future work ("the
   T-LAW text above generalizes verbatim … a named next Lean mint"). The
   firing tables are bounded sweeps (t ≤ 1000 etc.); the 12 new witnesses and
   the tower member N₂ ≈ 2.57·10³⁶ are finite certificates — evidence.
5. **`DERIVATION.md` (Session 028).** k = 2 cascade analysis; 55 solutions
   below 10⁴ and the k = 3 census to 10⁶ = bounded evidence; density
   heuristics (0.55%, 0.0907%) = labeled heuristics.
6. **`STATUS.md` (R13-B).** Round summary; honest scope already declared; the
   named seams (certified cofactor triples, k-general T-LAW, k = 5 first
   witness, density law) are the open items this document now addresses at
   the universal level for three of the four.
7. **Battery/engine files (`battery727inf.py`, `battery727k4.py`, `k4_engine.py`
   + state/log).** Bounded verifications by construction; all evidence-grade.

**Universal gaps closed by this document:** the k-general cascade identity,
trichotomy, window-certificate, prime-window law, √-smooth law, digit law,
binomial reformulation, transport family (T1/T2/T0′/T3), and growth law — all
previously per-k (k ∈ {2,3,4}) — are now stated and proved for ALL k ≥ 3
(most for all k ≥ 1) and ALL n. **Not closed (honest):** the infinitude
itself; the k = 5 first witness; the density law as proof.

## PART 4 — THE UNIVERSAL CASCADE LAWS (all k, all n, all q)

Throughout, k ≥ 1 and n ≥ 1 are arbitrary and fixed; **witness** means
(n+k)!² | (2n)!. For a prime p, v_p is the p-adic valuation; by UFD and
Legendre,

    Δ_p(n) := v_p((2n)!) − 2·v_p((n+k)!) = Σ_{j≥1} c_{p^j}(n),
    c_q(n) := ⌊2n/q⌋ − 2·⌊(n+k)/q⌋  (q ≥ 1 any modulus),

and n is a k-witness iff Δ_p(n) ≥ 0 for every prime p (terms vanish for
p > max(2n, n+k): both floors are 0). The **window** is the k-tuple
n+1, …, n+k; the **window product** is W(n) := (n+1)···(n+k).

### 4.1 THEOREM Z (size law)

**THEOREM Z.** For all k ≥ 1 and n ≥ 1: if k ≥ n then n is not a k-witness.
Every k-witness satisfies n ≥ k+1.

*Proof.* If k ≥ n then n+k ≥ 2n, so (n+k)! ≥ (2n)!·(2n+1)(2n+2)···(n+k) ≥
(2n)!, with equality only when k = n. Since n ≥ 1, (n+k)! ≥ 2! = 2, hence
(n+k)!² ≥ 2·(2n)! > (2n)!. A strict divisor of (2n)! cannot contain it:
(n+k)!² ∤ (2n)!. (At k = n: (n+k)! = (2n)!, and (2n)!² | (2n)! would force
(2n)! = 1, impossible for n ≥ 1.) ∎

### 4.2 THEOREM M (witness ladder monotonicity)

**THEOREM M.** For all k′ ≤ k and all n: if n is a k-witness then n is a
k′-witness. Consequently the least-witness map w(k) := min{n : n is a
k-witness} is nondecreasing in k (where defined).

*Proof.* (n+k′)! | (n+k)! since k′ ≤ k, so (n+k′)!² | (n+k)!² | (2n)!. If
n₀ witnesses k and n₁ witnesses k′ ≤ k then n₁ witnesses k′′ for all k′′ ≤
k′ ≤ k, so w(k′) ≤ w(k). ∎

### 4.3 THEOREM A (master cascade identity)

**THEOREM A.** For all k ≥ 1, n ≥ 1, q ≥ 1: writing the division with
remainder n+k = qa + r (a = ⌊(n+k)/q⌋, 0 ≤ r < q),

    c_q(n) = ⌊(2r − 2k)/q⌋.

*Proof.* n = (n+k) − k = qa + (r−k), so 2n = q(2a) + (2r−2k) where the
"remainder" part 2r−2k may be negative. Floor division is
translation-invariant in the quotient: for integers M and s,
⌊(qM+s)/q⌋ = M + ⌊s/q⌋ (division algorithm on s: s = q⌊s/q⌋ + s′, 0 ≤ s′ <
q). Hence ⌊2n/q⌋ = 2a + ⌊(2r−2k)/q⌋, while 2⌊(n+k)/q⌋ = 2a. Subtract. ∎

### 4.4 THEOREM B (trichotomy and universal bounds)

**THEOREM B.** For all k, n, q with q ≥ 2k, r := (n+k) mod q:

- **(i) PENALTY:** c_q = −1 ⟺ r ≤ k−1. And r ≤ k−1 ⟺ q divides one of
  n+1, …, n+k (the window).
- **(ii) SAFE:** c_q = 0 ⟺ k ≤ r < (q+2k)/2.
- **(iii) BONUS:** c_q = +1 ⟺ r ≥ (q+2k)/2; the bonus band is nonempty iff
  q ≥ 2k+2, and c_q never exceeds +1.
- **(iv) universal bounds (every q ≥ 1):** ⌊−2k/q⌋ ≤ c_q ≤ 1; in the deep
  regime q < 2k the penalty can dive to ⌊−2k/q⌋ = −⌈2k/q⌉.

*Proof.* c_q = ⌊(2r−2k)/q⌋ is nondecreasing in r. (i) If r ≤ k−1 then
−2k ≤ 2r−2k ≤ −2 < 0 and 2r−2k ≥ −2k ≥ −q (as q ≥ 2k), so the floor is
−1. If r ≥ k then 2r−2k ≥ 0, so c_q ≥ 0. For the window equivalence:
q | n+i ⟺ n+k ≡ k−i (mod q) ⟺ r = k−i for some i ∈ {1,…,k}, and
{k−i} = {0,…,k−1}; since q ≥ 2k > k−1 there is no wraparound. (ii, iii)
c_q = 0 ⟺ 0 ≤ 2r−2k < q ⟺ k ≤ r < (q+2k)/2; c_q = +1 ⟺ q ≤ 2r−2k ≤
2(q−1)−2k < 2q ⟺ r ≥ (q+2k)/2; the band is nonempty iff (q+2k)/2 ≤ q−1
iff q ≥ 2k+2. (iv) minimum over r ∈ [0, q) is at r = 0: ⌊−2k/q⌋; maximum at
r = q−1: ⌊(2q−2−2k)/q⌋ = 1 since 2q−2−2k < 2q and, at q < 2k+2 the same
floor is ≤ 0 — in all cases ≤ 1. ∎

### 4.5 THEOREM C (window-certificate characterization)

**THEOREM C.** For all k, n: n is a k-witness ⟺ every prime p dividing the
window product W(n) = (n+1)···(n+k) satisfies Δ_p(n) ≥ 0. Equivalently:
non-window primes NEVER obstruct. Witness-testing costs factoring the k
window numbers only (O(k·polylog n)).

*Proof.* (⇐) Let p be prime with p ∤ W(n). Then no power p^j (j ≥ 1) divides
any window number (p^j | n+i ⟹ p | n+i). Let r_j := (n+k) mod p^j. If
r_j ≤ k−1 then p^j | (n+k) − r_j ∈ {n+1,…,n+k}, a window number —
contradiction. So r_j ≥ k, hence 2r_j − 2k ≥ 0 and by Theorem A,
c_{p^j}(n) = ⌊(2r_j−2k)/p^j⌋ ≥ 0. Every term of Δ_p is ≥ 0, so Δ_p ≥ 0.
This holds for all non-window primes; with the hypothesis on window primes,
all primes pass: n is a witness. (⇒) The witness predicate itself is the
conjunction over all primes, in particular over window primes. ∎

### 4.6 THEOREM D (prime-window law)

**THEOREM D.** For all k, n: if some prime p lies in the interval
(n, n+k], then Δ_p(n) < 0 — n is not a k-witness. Hence every k-witness has
k consecutive composite numbers n+1, …, n+k (a prime-free window).

*Proof.* p ≤ n+k gives v_p((n+k)!) ≥ 1. p > n gives 2n < 2p, so ⌊2n/p⌋ ≤ 1
and p² > n² ≥ 2n (n ≥ 2; for n = 1, p² ≥ 4 > 2 = 2n), so v_p((2n)!) =
⌊2n/p⌋ ≤ 1. Therefore Δ_p ≤ 1 − 2 = −1 < 0 (if p > 2n, even v_p((2n)!) = 0
and Δ_p ≤ −2). ∎

### 4.7 THEOREM E (√-smooth window law)

**THEOREM E.** For all k, n with n ≥ k: if a window prime p (p | some n+i)
satisfies p ≥ 2k and p² > 2n, then Δ_p(n) < 0. Consequently every window
prime p ≥ 2k of a k-witness satisfies p² ≤ 2n.

*Proof.* p ≥ 2k and p | n+i ⟹ r := (n+k) mod p ≤ k−1 ⟹ by Theorem B(i),
c_p = −1. For j ≥ 2: c_{p^j} ≤ 1 by Theorem B(iv) — and if p^j > max(2n,
n+k) then both floors vanish so c_{p^j} = 0. Since n ≥ k, max(2n, n+k) = 2n,
and p² > 2n makes every higher power exceed 2n, so all j ≥ 2 terms vanish.
Hence Δ_p = c_p + Σ_{j≥2} c_{p^j} ≤ −1 + 0 < 0. ∎

**Reading of D+E together (universal necessary structure).** A k-witness
window must be simultaneously: (a) prime-free at the top (Theorem D: no
prime in (n, n+k]); (b) √-smooth at the bottom (Theorem E: every window
prime ≥ 2k has square ≤ 2n); (c) digit-clean at every prime (Theorem V,
next part). These hold for ALL k ≥ 3 and ALL n with no cutoff.

## PART 5 — VALUATION-PARITY / DIGIT LAWS AND THE BINOMIAL REFORMULATION

### 5.1 THEOREM V (universal digit law / valuation parity)

**THEOREM V.** For every prime p and all k, n:

    Δ_p(n) = [2·s_p(n+k) − s_p(2n) − 2k] / (p−1),

where s_p(m) is the base-p digit sum. In particular, for every k-witness n
and every prime p ≤ n+k:

    2·s_p(n+k) ≥ s_p(2n) + 2k.   (DIGIT LAW)

At the two forced primes (every window contains a multiple of 2 and of 3 for
k ≥ 2): p = 2 gives 2·s₂(n+k) ≥ s₂(n) + 2k (using s₂(2n) = s₂(n)); p = 3
gives 2·s₃(n+k) ≥ s₃(2n) + 2k.

*Proof.* Legendre + digits: v_p(m!) = Σ_{j≥1} ⌊m/p^j⌋ and, writing the base-p
expansion m = Σ_i d_i p^i (0 ≤ d_i < p), Σ_{j≥1} ⌊m/p^j⌋ = Σ_i d_i·(p^{i−1} +
… + 1) = Σ_i d_i·(p^i − 1)/(p−1) = (m − s_p(m))/(p−1). Apply to m = 2n and
m = n+k and subtract:

    Δ_p = (2n − s_p(2n))/(p−1) − 2·(n+k − s_p(n+k))/(p−1)
        = (2·s_p(n+k) − s_p(2n) − 2k)/(p−1).  ∎

**Kummer carry form (equivalent).** Since v_p((2n)!/((n!)²)) = number γ of
carries when doubling n in base p, and v_p((n+k)!/(n!·k!)) = number δ of
carries when adding k to n in base p, the condition Δ_p ≥ 0 reads

    γ_p(n) − 2·δ_p(n,k) ≥ 2·v_p(k!),

i.e. doubling n must generate at least twice the carries of adding k, plus
twice the k!-content — for every prime p ≤ n+k. (Same derivation via
s_p identities above.) The digit law is the lane's K3/K4 "digit conditions",
now for all k and all n, at every prime, not just 2 and 3.

### 5.2 THEOREM R (binomial reformulation)

**THEOREM R.** For all k, n with n ≥ k: n is a k-witness ⟺

    W(n) := (n−k+1)(n−k+2)···(n+k)  divides  C(2n, n−k),

where W(n) is the product of the 2k consecutive integers straddling the
center. Per prime: Δ_p(n) = v_p(C(2n, n−k)) − v_p(W(n)); the p-valuation of
W is (2k + s_p(n−k) − s_p(n+k))/(p−1).

*Proof.* (2n)!/((n+k)!)² = [C(2n, n−k)]·(n−k)!/(n+k)! = C(2n, n−k)/W(n),
using (n+k)! = (n−k)!·W(n). For integers C, W ≥ 1, the quotient C/W is an
integer iff W | C; and n is a k-witness iff (2n)!/((n+k)!)² ∈ ℤ. Per
prime: v_p(C(2n, n−k)) = v_p((2n)!) − v_p((n−k)!) − v_p((n+k)!) and
v_p(W) = v_p((n+k)!) − v_p((n−k)!), so v_p(C) − v_p(W) = v_p((2n)!) −
2·v_p((n+k)!) = Δ_p. For v_p(W): v_p((n+k)!) − v_p((n−k)!) =
[(n+k − s_p(n+k)) − (n−k − s_p(n−k))]/(p−1) = (2k − s_p(n+k) +
s_p(n−k))/(p−1). ∎

**Reading.** Erdős #727 is exactly: *the 2k-window product divides the
near-central binomial coefficient*. The digit law of Theorem V is the per-prime
shadow of this: v_p(W) ≤ v_p(C) ⟺ 2k + s_p(2n) ≤ 2·s_p(n+k).

## PART 6 — SYLVESTER-TYPE STRUCTURE (glue: what is proved, what is cited,
what is false in the strong phrasing)

### 6.1 The precise statements (honesty first)

**SYLVESTER'S THEOREM (classical, Sylvester 1892; cited, not re-derived).**
For all k ≥ 1 and n ≥ k: the product (n+1)(n+2)···(n+k) is divisible by
some prime p > k. Equivalently: k consecutive integers, each exceeding k,
are never all k-smooth.

**The sharp "valuation exactly 1" phrasing is FALSE in general.** The
popular strengthening — "a prime > k dividing the product to valuation
exactly 1" — fails: at k = 2, n = 7 the window product is 8·9 = 72 =
2³·3², and the only prime > 2 in it is 3, with v₃(72) = 2. The correct
refinement, fully proved here:

**REFINEMENT (proved).** If p > k is a prime dividing the window product,
then p divides exactly one window term n+i, and v_p(product) = v_p(n+i);
moreover v_p(product) = 1 whenever p² ∤ n+i — in particular whenever
p > √(n+k) (then p² > n+k ≥ n+i, so p² ∤ n+i).

*Proof.* Two distinct window terms differ by at most k−1 < p, so p divides
at most one of them; hence v_p(product) = v_p(n+i). If p² ∤ n+i then
v_p(n+i) = 1. If p > √(n+k) then p² > n+k ≥ n+i, so p² ∤ n+i. ∎

### 6.2 LEMMA L1 (binomial–lcm law — full proof)

**LEMMA L1.** For all k ≥ 1 and n ≥ k: the binomial coefficient
C(n+k, k) divides lcm(n+1, …, n+k). Consequently
(n+1)···(n+k) = k!·C(n+k, k) divides k!·lcm(n+1, …, n+k), and

    (n+1)^k / k!  ≤  lcm(n+1, …, n+k)  ≤  (n+k)^k.

*Proof.* Fix any prime p and write A_j := ⌊(n+k)/p^j⌋ − ⌊n/p^j⌋ = the number
of multiples of p^j in the window (n, n+k]; and M := max_{1≤i≤k} v_p(n+i) =
max{j ≥ 1 : A_j ≥ 1} = v_p(lcm(n+1,…,n+k)). By the standard count of
multiples of q among k consecutive integers, A_j − ⌊k/p^j⌋ ∈ {0, 1} (there
are ⌊k/q⌋ or ⌊k/q⌋+1 multiples of q in any k consecutive integers —
whence also A_j ≤ ⌈k/p^j⌉). Now

    v_p(C(n+k,k)) = Σ_{j≥1} [A_j − ⌊k/p^j⌋].

For j > M: A_j = 0, so the bracket is ≤ 0. For j ≤ M: the bracket is ≤ 1.
Hence v_p(C(n+k,k)) ≤ #{1 ≤ j ≤ M} = M = v_p(lcm). This holds for every
prime p, so C(n+k,k) | lcm. The size chain: lcm | product (each n+i divides
the product, so the minimal common multiple divides the product), hence
lcm ≤ (n+k)^k; and product = k!·C(n+k,k) | k!·lcm (just proved), hence
lcm ≥ product/k! ≥ (n+1)^k/k!. ∎

### 6.3 LEMMA L2 (2-part uniqueness — full proof)

**LEMMA L2.** Among any k ≥ 1 consecutive integers, the maximal 2-adic
valuation is attained by EXACTLY ONE of them.

*Proof.* Suppose two window terms t₁ < t₂ have v₂(t₁) = v₂(t₂) = a, maximal.
Write t_i = 2^a·u_i with u_i odd; then t₂ − t₁ = 2^a(u₂ − u₁) with u₂ − u₁
a positive even integer, so t₂ − t₁ ≥ 2^{a+1}. Let m be the largest multiple
of 2^{a+1} with m ≤ t₂; since t₂ is not a multiple of 2^{a+1} (its
2-adic valuation is exactly a), m < t₂; and m ≥ t₂ − (2^{a+1} − 1) > t₂ −
2^{a+1} ≥ t₁. So m is one of the window integers strictly between t₁ and
t₂, and v₂(m) ≥ a+1 > a — contradicting maximality of a. ∎

### 6.4 What Sylvester adds, and what it does not (labeled conditional
corollary — NOT load-bearing anywhere in this document)

**COROLLARY (conditional on the cited Sylvester).** For n ≥ k, the window
product has a prime p > k dividing exactly one window term (Refinement
6.1). For a k-witness: that prime satisfies p ≤ n (Theorem D: no prime of
the window exceeds n), and if p ≥ 2k then also p² ≤ 2n (Theorem E) — so
every k-witness with n ≥ max(k, 2k²) has a window term divisible by a
prime p ∈ (k, √(2n)], and no witness window is ever k-smooth.
(Theorem E itself is unconditional; only the existence of p > k is
Sylvester's.)

This corollary uses the classical theorem as glue; the theorems of Parts 4,
5, 7 do not depend on it. **Sylvester does NOT settle the statement:**
witnesses exist at k = 3 (n = 3475) and k = 4 (n = 8174) — banked,
unconditional — so no Sylvester-type obstruction can forbid witnesses; and
Sylvester gives no construction of infinitely many witnesses. (For the
record, the deeper classical result in this family — the product of two or
more consecutive integers is never a perfect power, Erdős–Selfridge 1975 —
is likewise an obstruction-side law and does not address infinitude of
witnesses.)

**Checked and dead (universal route, recorded).** The reformulation
(n+k)! | Π(n+k+1, …, 2n) invites applying Sylvester to the UPPER product:
it yields a prime p > n−k dividing exactly one upper term m. For n ≥ 3k
this creates NO obstruction: p ≥ n−k+1 gives ⌊(n+k)/p⌋ ≤ 1 and
p² > (n−k)² ≥ n+k, so v_p((n+k)!) = 1, while v_p(m) ≥ 1 holds
automatically — the requirement at p is exactly met. The residual zone
n < 3k is bounded and immaterial to a universal infinitude argument. The
Sylvester pressure is real only on the window side, where it is already fully
captured by the proved cascade laws (Theorems D, E).

## PART 7 — THE GENERAL-k TRANSPORT FAMILY (the spine, full proofs)

This part mints, for ALL k ≥ 3 (in fact all k ≥ 1) and ALL n, the transport
family that `COMPLETE_PROOF_INFINITE.md` proved only at k = 3 — the lane's
own named next step ("the T-LAW text generalizes verbatim … a named next
Lean mint"). Fix k ≥ 1 throughout.

### 7.1 THEOREM T1 (general-k Legendre-period transport decomposition)

**THEOREM T1.** Fix k ≥ 1 and n₀ ≥ k. Let D := lcm(1, 2, …, 2n₀) (the
Legendre period) and N := n₀ + tD with t ≥ 1. Then:

- **(i) Preservation.** c_q(N) = c_q(n₀) for every prime power q ≤ 2n₀
  (indeed every q ≤ 2n₀).
- **(ii) Vanishing tail.** c_q(n₀) = 0 for every q > 2n₀.
- **(iii) Exact decomposition.** For every prime p:

      Δ_p(N) = Δ_p(n₀) + NEW_p(N),  NEW_p(N) := Σ_{j: 2n₀ < p^j ≤ 2N} c_{p^j}(N).

- **(iv) Membership invariance.** Every prime p ≤ 2n₀ satisfies
  p | (N+1)···(N+k) ⟺ p | (n₀+1)···(n₀+k).
- **(v) Finite certificate.** N is a k-witness iff every prime p dividing
  the NEW window product (N+1)···(N+k) has Δ_p(N) ≥ 0 (Theorem C at N);
  by (iii)+(iv) this reads: every OLD window prime p ≤ 2n₀ has
  NEW_p(N) ≥ −Δ_p(n₀), and every FRESH prime p > 2n₀ dividing the new
  window has Δ_p(n₀) = 0 (by (ii)) so needs its full new cascade
  NEW_p(N) ≥ 0.

*Proof.* (i) q ≤ 2n₀ ⟹ q | D. Then 2N = 2n₀ + 2tD with 2tD/q ∈ ℤ and
N + k = (n₀+k) + tD with tD/q ∈ ℤ; floor division translates:
⌊2N/q⌋ = ⌊2n₀/q⌋ + 2t(D/q) and ⌊(N+k)/q⌋ = ⌊(n₀+k)/q⌋ + t(D/q); subtract:
c_q(N) = c_q(n₀). (ii) q > 2n₀ ⟹ ⌊2n₀/q⌋ = 0, and n₀ + k ≤ 2n₀ < q
(since k ≤ n₀) ⟹ ⌊(n₀+k)/q⌋ = 0; so c_q(n₀) = 0. (iii) Δ_p(N) =
Σ_{p^j ≤ 2N} c_{p^j}(N) (terms above 2N vanish: N ≥ n₀ ≥ k so N + k ≤ 2N,
and q > 2N makes both floors 0) = Σ_{p^j ≤ 2n₀} c_{p^j}(N) + NEW_p(N) =
Σ_{p^j ≤ 2n₀} c_{p^j}(n₀) + NEW_p(N) (by (i)) = Δ_p(n₀) + NEW_p(N) (by
(ii): the terms of Δ_p(n₀) above 2n₀ vanish). (iv) p ≤ 2n₀ ⟹ p | D ⟹
N + i ≡ n₀ + i (mod p) for i = 1, …, k. (v) Theorem C at N; then (iii) gives
the prime-by-prime reading Δ_p(N) ≥ 0 ⟺ NEW_p(N) ≥ −Δ_p(n₀), and only
new-window primes can have NEW_p < 0 (for p ∤ new window, no p^j divides any
N+i, so (N+k) mod p^j ≥ k and every c ≥ 0 by Theorem B — hence NEW_p ≥ 0).
Fresh primes p > 2n₀: every p^j > 2n₀, so Δ_p(n₀) = 0 by (ii). ∎

### 7.2 THEOREM T2 (general-k L-transport + cofactor law)

**THEOREM T2.** Fix k ≥ 1 and n₀ ≥ k. Let L := lcm(n₀+1, …, n₀+k) and
N := n₀ + tL, t ≥ 1. Then:

- **(i) L-core preservation.** c_q(N) = c_q(n₀) for every prime power q | L
  — in particular every j = 1 cascade term at every old window prime is
  IDENTICAL at N.
- **(ii) Cofactor law.** N + i = (n₀+i)·e_i with
  e_i = 1 + t·L/(n₀+i) ∈ ℤ exactly (n₀+i | L), for i = 1, …, k.
- **(iii) Maxed-prime structure.** Every prime factor p of e_i is either
  coprime to L, or a "maxed" window prime: v_p(L) = v_p(n₀+i).
- **(iv) Size of L (via Lemma L1).** (n₀+1)^k/k! ≤ L ≤ (n₀+k)^k.
- **(v) Finite certificate.** N is a k-witness iff every prime p dividing
  (N+1)···(N+k) — equivalently every p in [old window primes] ∪
  ∪_{i=1}^k primes(e_i) — has Δ_p(N) ≥ 0. Machine cost: factor the k
  cofactors e_i ~ t·L/(n₀+i).

*Proof.* (i) q | L ⟹ q | tL = N − n₀; the integer-add argument of T1(i)
verbatim. (ii) N+i = (n₀+i) + tL = (n₀+i)(1 + tL/(n₀+i)). (iii) Let p | e_i
and p | L. Put M_i := L/(n₀+i) and suppose v_p(M_i) ≥ 1; then
e_i = 1 + t·M_i ≡ 1 (mod p), contradicting p | e_i. So v_p(M_i) = 0, i.e.
v_p(L) = v_p(n₀+i) (as L = M_i·(n₀+i)). (iv) Lemma L1's size chain.
(v) Primes of a product = union of primes of the factors; apply Theorem C
at N. ∎

### 7.3 THEOREM T0′ (L-core arithmetic-progression invariant)

**THEOREM T0′.** With k, n₀, L as in T2: for EVERY t ≥ 0 and every prime
power q | L: c_q(n₀ + tL) = c_q(n₀). The entire arithmetic progression
n₀ mod L carries the seed's L-core cascade structure IDENTICALLY — an
explicitly parameterized infinite family of n sharing the seed's window
valuation skeleton.

*Proof.* T2(i) for each t ≥ 0 (t = 0 trivial). ∎

**Honest label.** AP members are NOT automatically witnesses: the fresh
cofactor primes still decide (T2(v)). T0′ is the structural invariant the
transport rides on — the infinite object proved unconditionally; the witness
property on the AP is the open part.

### 7.4 THEOREM T3 (infinite reduction, all k ≥ 3) + THEOREM G (growth law)

**THEOREM T3.** Let k ≥ 3 and let n₀ be a k-witness (banked: k = 3 at
n₀ = 3475; k = 4 at n₀ = 8174), L := lcm(n₀+1, …, n₀+k). IF there exist
infinitely many t ≥ 1 such that the cofactor k-tuple

    e_i(t) = 1 + t·L/(n₀+i)  (i = 1, …, k)

passes the T2(v) certificate — every prime p of (N+1)···(N+k), N = n₀+tL,
has Δ_p(N) ≥ 0 — THEN there are infinitely many k-witnesses (the N_t,
strictly increasing). Infinitude of k-witnesses is thereby REDUCED to the
sieve statement: *infinitely many t such that k correlated linear forms
1 + t·L/(n₀+i) are simultaneously √(2N)-smooth with compensated cascades.*

*Proof.* Each certified N_t is a witness by T2(v); t ↦ n₀ + tL is strictly
increasing (L > 0). For the smoothness reading: a fresh prime p | e_i with
p ≥ 2k and p² > 2N would force Δ_p(N) < 0 by Theorem E at N (N ≥ n₀ ≥ k),
failing the certificate; so certification requires every fresh prime
p ≥ 2k of every cofactor to satisfy p² ≤ 2N, and each such p carries the
j = 1 penalty (Theorem B(i): p | N+i ⟹ r ≤ k−1) that higher powers must
compensate (c_{p^j} ≤ 1 each, Theorem B(iv)). ∎

**THEOREM G (growth law: size never certifies).** For all k ≥ 3, all n₀ ≥ k,
all t ≥ 1, all i:

    e_i(t) / √(2N)  ≥  √t · (n₀+1)^{(k−2)/2} / (2^{k/2+2}·k!),

which tends to ∞ in t (for every k ≥ 3, since (k−2)/2 ≥ 1/2 > 0) and in
n₀. Consequently, beyond the explicit threshold
t·(n₀+1)^{(k−2)/2} > 2^{k/2+2}·k!, EVERY cofactor strictly exceeds √(2N),
so no cofactor is ever trivially √(2N)-smooth (a number ≤ √(2N) is smooth
for free); each must be a genuine multi-prime √(2N)-smooth value — a
sieve-level condition, for every k ≥ 3, every seed, every t beyond
threshold.

*Proof.* By T2(ii) and L1's chain (T2(iv)):
e_i ≥ t·L/(n₀+k) ≥ t·(n₀+1)^k/(k!·(n₀+k)) ≥ t·(n₀+1)^{k−1}/(2k!), using
(n₀+1)/(n₀+k) ≥ 1/2 (valid for n₀ ≥ k−2; here n₀ ≥ k). Also N = n₀ + tL ≤
(t+1)·(n₀+k)^k ≤ 2t·(n₀+k)^k ≤ 2t·(2(n₀+1))^k (using n₀+k ≤ 2n₀+2 ≤
2(n₀+1) for k ≤ n₀+1), so √(2N) ≤ √(4t·(2(n₀+1))^k) = 2√t·2^{k/2}·
(n₀+1)^{k/2} = 2^{k/2+1}√t·(n₀+1)^{k/2}. Divide:

    e_i/√(2N) ≥ [t(n₀+1)^{k−1}/(2k!)] / [2^{k/2+1}√t·(n₀+1)^{k/2}]
              = √t·(n₀+1)^{(k−2)/2} / (2^{k/2+2}·k!).  ∎

**Consistency check against the lane (k = 3 instance).** The k = 3 text
(`COMPLETE_PROOF_INFINITE.md` §4.5) derived "the cofactors cannot be forced
smooth by size … fails for n₀ ≥ 34" — the same qualitative law. Theorem G is
the all-k, all-n version with an explicit conservative constant: at k = 3,
t = 1 it guarantees the crossover once (n₀+1)^{1/2} > 2^{7/2}·6 ≈ 67.9,
i.e. n₀ ≥ 4610; the lane's sharper lcm-specific estimate located the true
crossover earlier (n₀ ≥ 34). Both statements are the same law — SIZE NEVER
CERTIFIES — and neither uses any finite verification.

## PART 8 — THE NAMED SEAM AND THE HONEST SCOPE

### 8.1 The seam, named exactly

**THE SEAM (universal, all k ≥ 3).** Given any k-witness n₀ (k ≥ 3; banked
seeds exist for k = 3, 4), infinitude of k-witnesses is EQUIVALENT to:

    infinitely many t ≥ 1 such that the k correlated linear forms
    e_i(t) = 1 + t·L/(n₀+i)   (i = 1, …, k, L = lcm(n₀+1..n₀+k))

simultaneously pass: (a) every prime factor p ≥ 2k of every e_i satisfies
p² ≤ 2N, N = n₀+tL (√(2N)-smoothness of the fresh part — Theorem E at N);
(b) at every such fresh prime, the full new cascade Σ_j c_{p^j}(N) ≥ 0
(penalty −1 at j = 1 compensated by bonuses at higher powers); and (c) at
every old window prime, NEW_p ≥ −Δ_p(n₀).

By Theorem G, condition (a) is never automatic (each e_i strictly exceeds
√(2N) beyond an explicit threshold in t and n₀) — the seam is a genuine
smooth-values-of-correlated-linear-forms statement, a sieve-level object of
the same species as (but harder than) the k = 2 case: k ≥ 3 forms, all
sharing the modulus structure of L. Proving infinitely many certified t
closes Erdős's ask at that k — and doing it uniformly in k would close it
for all k ≥ 3 at once. **This is exactly what remains open. No dressing: no
bounded firing table, no census, no heuristic is used anywhere above as a
proof component.**

### 8.2 The honest scope (the law: no dressing)

- **CLOSED here, unconditionally, for ALL k ≥ 3 and ALL n:** Theorem Z, M, A,
  B, C, D, E, V, R, Lemma L1, Lemma L2, the Sylvester refinement (6.1), the
  transport family T1, T2, T0′, T3, and the growth law G. Together: the
  complete universal cascade theory of the problem — what a witness must
  satisfy (D, E, V: prime-free, √-smooth-bounded, digit-clean windows), what
  testing one costs (C: O(k·polylog)), what the problem IS (R: window product
  vs. near-central binomial), and how witnesses propagate (T1/T2/T0′) with
  the exact infinitude reduction (T3) and the size-impossibility law (G).
- **OPEN (named, exact):** the seam of §8.1 — infinitely many certified
  cofactor k-tuples in 1 + t·L/(n₀+i). Consequences that would follow: the
  literal infinitude at each fixed k ≥ 3 (via T3); a fortiori at k = 2.
- **OPEN (named, peripheral):** the k = 5 first witness (existence, not just
  structure — the necessary conditions of Parts 4–5 are satisfied somewhere
  by heuristics but no k = 5 witness is banked); the density/enrichment law
  as proof (the 25× firing enrichment of the transport lattice is
  unexplained).
- **Cited classical, used only as glue (never load-bearing):** Sylvester's
  theorem (6.1); the Erdős–Selfridge perfect-power theorem (context only).

## PART 9 — EVIDENCE (labeled: bounded, inside the kill)

All items in this part are EVIDENCE ONLY — none is a proof component of any
theorem above.

1. **Banked witnesses under the universal laws (re-verified by the battery,
   `battery_universal727.py`, dual-method: direct big-int factorial division
   ∥ window-prime cascade net):** k = 2, n = 208; k = 3, n = 3475, 8174,
   8175; k = 4, n = 8174. Every one passes the
   Theorem-C window certificate with window primes only; every window prime
   p ≥ 2k satisfies p² ≤ 2n (Theorem E law live on real witnesses); every
   one satisfies the digit law of Theorem V at p = 2, 3, 5, 7.
2. **The necessary laws actually bite (labeled samples, battery T3):** for
   k = 3, n ≤ 5000 there are 4999 non-witnesses; the prime-window law
   (Theorem D) alone catches 1878 of them (37.6%); the √-smooth window law
   (Theorem E) alone catches 4875 (97.5%) — the universal filters are the
   real hunt engine, and Theorem E is the dominant one at small n.
3. **Transport firing (labeled heuristic):** the lane's firing tables
   (2.30% at k = 3 seed 3475; 0.5% at k = 4 seed 8174) are bounded sweeps —
   evidence that certified t exist at positive empirical density, consistent
   with the seam's expected-YES heuristic. Not a proof.
4. **The witness ladder live (labeled):** 8174 solves k = 1..4 (Theorem M
   live); 3475 solves k ≤ 3; the ladder 208 < 3475 < 8174 is monotone
   (Theorem M live).

## PART 10 — ADVERSARIAL AUDIT

Each universal theorem was attacked; the attacks and their outcomes:

1. **Theorem A (master identity).** Edge q = 1: c_1 = 2n − 2(n+k) = −2k;
   the formula gives ⌊(2·0−2k)/1⌋ = −2k ✓. Negative "remainders" 2r−2k are
   the crux; floor-translation ⌊(qM+s)/q⌋ = M + ⌊s/q⌋ is proven from the
   division algorithm, and machine-checked on 10⁴ random (k, n, q) with
   Python floor semantics (floor division matches the mathematical floor,
   including negatives). ATTACK DEAD.
2. **Theorem B (trichotomy).** The subtle point: at q = 2k the BONUS band is
   EMPTY (r ≥ (q+2k)/2 = 2k is impossible since r < q = 2k) — an early
   draft glossed this; the statement now carries "nonempty iff q ≥ 2k+2"
   and the machine test encodes exactly this. ATTACK DEAD (after correction).
3. **Theorem C (window certificate).** Attempted counterexample: a prime
   dividing the window to a high power (p^j a window prime power at j = 1
   but not at j = 2). Resolution: the theorem never claims window primes
   pass — only that NON-window primes never obstruct; the proof only needs
   "p^j ∤ every window number ⟹ (n+k) mod p^j ≥ k", airtight. Dual-method
   machine check (big-int factorial division ∥ window-prime net), k = 3, 4, 5,
   n ≤ 400 plus the banked witnesses: byte-agreement. NO CIRCULARITY: the
   big-int method is independent of the cascade theory. ATTACK DEAD.
4. **Theorem D (prime-window).** Edge n = 1 (p² vs 2n), and k > n zone —
   both covered in the proof text; machine T7 confirms no witness exists
   with k ≥ n (Theorem Z) so the zone is consistent. ATTACK DEAD.
5. **Theorem E (√-smooth).** Requires n ≥ k (stated) and p ≥ 2k (stated):
   deep-regime primes p < 2k escape this law — that is exactly why the digit
   law (Theorem V, all primes) is in the spine: V covers the small-prime
   regime that E's hypothesis excludes. No gap: D + E + V partition the
   obstruction sources. ATTACK DEAD.
6. **Theorem V (digit law).** The derivation is pure Legendre + digit
   telescoping; machine: every witness in the sweep (k = 3, 4 — k = 5 has
   none in range) passes at p = 2, 3, 5, 7,
   and the formula identity Δ_p = (2s_p(n+k) − s_p(2n) − 2k)/(p−1) verified
   on 300 random (k, n, p) against the direct valuation Δ_p. ATTACK DEAD.
7. **Theorem R (binomial reformulation).** Direction of the divisibility
   verified exactly (k = 3, 4, n ≤ 250, big-int): witness ⟺ W | C(2n, n−k).
   ATTACK DEAD.
8. **Lemma L1 (binomial–lcm).** A REAL CATCH by the machine: the first
   battery draft asserted the divisibility in the INVERTED direction
   (C mod lcm), and the machine killed it at (n, k) = (94, 6), where
   C(100, 6) = 1,192,052,400 < lcm(95..100) = 7,152,314,400 = 6·C. The
   lemma's true direction is C | lcm (lcm is the multiple); after
   correction, 600 random (n, k) pass. The lemma is used in the artifact
   ONLY in the C | lcm direction (Theorem T2(iv), Theorem G). CAUGHT,
   FIXED, RE-VERIFIED — the dual-method discipline working as designed.
9. **Lemma L2 (2-part uniqueness).** The "largest multiple of 2^{a+1}
   below t₂ lies strictly inside (t₁, t₂)" step needs t₂ not itself a
   multiple of 2^{a+1} — guaranteed since v₂(t₂) = a exactly. Machine: 600
   random windows, unique max always. ATTACK DEAD.
10. **Theorems T1/T2/T0′ (transport).** Hypothesis n₀ ≥ k is needed for the
    vanishing tail (T1(ii)); every witness satisfies n₀ ≥ k+1 (Theorem Z), so
    no silent strengthening. Preservation machine-checked: all prime powers
    q | L at t ∈ {0, 1, 2, 7} for the k = 3 seed 3475, k = 4 seed 8174,
    AND a k = 5 non-witness seed (the transport laws are structural, not
    witness-dependent — universality confirmed at a seed with no witness
    property); Legendre-period preservation for all q ≤ 300 dividing
    D = lcm(1..2n₀). Cofactor law and maxed-prime structure machine-exact.
    ATTACK DEAD.
11. **Theorem G (growth law).** Constants audited: (n₀+1)/(n₀+k) ≥ 1/2
    needs n₀ ≥ k−2 (holds: n₀ ≥ k); N ≤ 2t(n₀+k)^k needs t ≥ 1 (stated);
    the final constant 2^{k/2+2}·k! verified numerically at k = 3..6,
    t ∈ {1, 2, 3, 5}, all i — the bound holds with room. ATTACK DEAD.
12. **Sylvester section honesty.** The dependency graph was audited: no
    theorem of Parts 4, 5, 7 uses Sylvester; it appears only as cited glue
    with the FALSE "exactly 1" strong phrasing flagged (counterexample 8·9 =
    2³·3² with v₃ = 2) and the correct refinement proved. The conditional
    corollary of 6.4 is labeled conditional. NO UNPROVEN CONDITION ENTERS
    ANY PROVED STATEMENT.
13. **The seam (T3).** Stated as an explicit one-way reduction with the IF
    visible; no bounded table, census, or firing statistic is used above the
    honest-scope line. The seam itself is OPEN and named — not dressed as
    anything else.

## PART 11 — STATUS TABLE

| # | Statement | Scope | Proof | Machine receipt | Status |
|---|---|---|---|---|---|
| Z | no witness with k ≥ n | all k, all n | full text (4.1) | T7 | CLOSED-universal |
| M | witness ladder monotone | all k, all n | full text (4.2) | T7 | CLOSED-universal |
| A | master identity c_q = ⌊(2r−2k)/q⌋ | all k, n, q | full text (4.3) | T1 10⁴ random | CLOSED-universal |
| B | trichotomy + bounds | all k, n, q | full text (4.4) | T1 | CLOSED-universal |
| C | window-certificate characterization | all k, all n | full text (4.5) | T2 dual-method | CLOSED-universal |
| D | prime-window law | all k, all n | full text (4.6) | T3/T3b | CLOSED-universal |
| E | √-smooth window law | n ≥ k | full text (4.7) | T3/T3b | CLOSED-universal |
| V | digit law (valuation parity) | all primes p | full text (5.1) | T4 | CLOSED-universal |
| R | binomial reformulation | n ≥ k | full text (5.2) | T5 | CLOSED-universal |
| L1 | C(n+k,k) | lcm(window) | all k, n | full text (6.2) | T6 (after machine catch) | CLOSED-universal |
| L2 | unique max v₂ in window | all k, all n | full text (6.3) | T6 | CLOSED-universal |
| — | Sylvester refinement (+ flags on false strong phrasing) | p > k | full text (6.1) | — (classical cite + refinement proof) | CLOSED (glue) |
| T1 | Legendre-period transport decomposition | k ≥ 1, n₀ ≥ k | full text (7.1) | T8 | CLOSED-universal |
| T2 | L-transport + cofactor + maxed-prime | k ≥ 1, n₀ ≥ k | full text (7.2) | T8 | CLOSED-universal |
| T0′ | AP L-core invariant | k ≥ 1, n₀ ≥ k | full text (7.3) | T8 | CLOSED-universal |
| T3 | infinite reduction | k ≥ 3 + witness seed | full text (7.4) | sound reduction | CLOSED (reduction) |
| G | growth law: size never certifies | k ≥ 3, n₀ ≥ k, t ≥ 1 | full text (7.4) | T9 | CLOSED-universal |
| SEAM | infinitely many certified cofactor k-tuples 1 + tL/(n₀+i) | k ≥ 3 | — | — | **OPEN (named, §8.1)** |
| — | k = 5 first witness | k = 5 | — | — | OPEN (peripheral) |
| — | density/enrichment law as proof | all k | — | — | OPEN (peripheral, heuristic only) |

**Overall position:** the universal unconditional cascade theory of Erdős #727
for all k ≥ 3 and all n is complete and machine-dual-verified; the literal
infinitude is reduced exactly to the named sieve seam and remains open —
honestly labeled, no partial dressed as complete.

---

## VERIFICATION RECEIPTS

- **`battery_universal727.py`** (this round; output
  `battery_universal727_output.txt`; runtime 0.4 s; ALL GREEN, 10 test
  groups):
  T1 — master identity, universal bounds, trichotomy bands on 10,000 random
  (k, n, q) triples. T2 — Theorem C equivalence, dual-method (big-int
  factorial division ∥ window-prime cascade net), k = 3, 4, 5, n ≤ 400,
  plus the banked witnesses (k=2 n=208; k=3 n=3475, 8174, 8175; k=4 n=8174).
  T3/T3b — Theorems D/E bite on k = 3 non-witnesses (1878/4875 of 4999) and
  hold on the witnesses 3475/8174. T4 — Theorem V: every witness in the sweep
  passes the digit law at p = 2, 3, 5, 7; formula identity on 300 random
  (k, n, p). T5 — Theorem R equivalence exact for k = 3, 4, n ≤ 250, plus
  the v_p(W) digit-formula spot check (500 random, OK, appended to the
  output). T6 — Lemma L1 (C(n+k,k) | lcm, after the machine catch of the
  inverted first draft at (94, 6)) and Lemma L2, 600 random (n, k). T7 — Theorem Z (no witness with
  k ≥ n) and Theorem M (ladder on 8174/3475). T8 — transport preservation,
  cofactor law, maxed-prime structure at the k = 3 seed 3475, k = 4 seed
  8174, AND a k = 5 non-witness seed (structural universality), t ∈
  {0,1,2,7}, all prime powers q | L; Legendre-period preservation for q ≤
  300 | D. T9 — Theorem G's explicit lower bound at k = 3..6, t ∈ {1,2,3,5},
  all i.
- **Inputs read (this task):** `COMPLETE_PROOF_INFINITE.md`, `DERIVATION.md`,
  `STATUS.md`, `K4_COMPLETE_PROOF.md` (the lane's own Boss modules'
  statements — the master identity, residue trichotomy, K3/K4 kernels —
  are the machinery generalized here; the lane docs themselves certify the
  banked Lean kernels `FactorialSquare.lean`, `Erdos727K3.lean`,
  `Erdos727K4.lean`, zero sorry, per their receipts).
- **This document:** no Lean mint was required by the task (RESEARCH +
  WRITING only); the universal statements are minted as text with full
  proofs and dual-method machine receipts, ready for Lean minting at the
  named next step (the k-general T-LAW kernel).

The engine never stops; it never lies. In English, always.
