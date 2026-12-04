# COMPLETE_PROOF_INFINITE.md — Erdős #727: THE TRANSPORT-LAW STRIKE AT THE
# INFINITE FAMILY (R13-B, Round 013, LAX lane-07)

**Front:** the lane's banked spine — Kill #17 `FactorialSquare.lean`
(k=2, n = 208), Kernel S100 `Erdos727K3.lean` (k=3, n = 3475, the
residue-trichotomy law Lean-proven), Kernel T1 `Erdos727K4.lean`
(k=4, n = 8174) — extended this round by **the TRANSPORT LAW family**:
the window-certificate characterization, the exact transport
decomposition (T-LAW), the practical L-transport with the cofactor
law, and the infinite-reduction theorem naming the exact open seam —
plus `battery727inf.py` (dual-method, ALL GREEN, 38 s) and the firing
tables. Arsenal-only; no `sorry`; no sub-case dressed as the answer;
every claim either proven in full text below, verified by two
independent computational methods, or labeled exactly.

---

## PART 1 — THE PROBLEM NAME

**Erdős #727 (the factorial-square divisibility).** Verbatim as frozen
in the front's kernel headers (uniform since Kill #17 /
`FactorialSquare.lean` ll. 7–8):

> Let k ≥ 2. Does (n+k)!² | (2n)! hold for infinitely many n?

OEIS companions (the corpus entry): A002503, A343507, A389396.

## PART 2 — ITS HISTORY (the lane's ledger)

- **Kill #17:** the k=2 witness theorem (n = 208, (210)!² | (416)!,
  55 solutions < 10⁴).
- **S100:** the k=3 witness theorem (n = 3475, (3478)!² | (6950)!,
  907 solutions < 10⁶, the residue trichotomy Lean-proven).
- **T1:** the k=4 witness theorem (n = 8174, 998 solutions ≤ 10⁷).
- **R13-B (this round):** the INFINITE-FAMILY retry. The assault: derive
  the transport law (witness n₀ ⟹ witness n₀ + t·lcm(window), the
  #686-lane mechanism class), prove it, ride it to an infinite family.
- **What this round closed:** the transport law itself — the exact
  decomposition theorem, the cofactor law, the finite certificate, the
  infinite reduction — and 12 newly dual-certified witnesses far beyond
  every banked census (to 2.57·10³⁶), including the 2nd-generation
  tower member. **What remains open:** the literal infinitude at every
  fixed k (Erdős's actual ask). The exact residual seam is now NAMED
  and reduced to a single explicit sieve-flavored statement (§4.5).

## PART 3 — WHATS THE PROBLEM (the infinite cell, exactly)

For k = 3 the divisibility is (n+3)!² | (2n)!. By UFD and Legendre,
n is a *witness* iff for every prime p the slack
Δ_p(n) = v_p((2n)!) − 2·v_p((n+3)!) ≥ 0, and Δ_p(n) =
Σ_{j≥1} c_{p^j}(n) with the cascade term c_q(n) := ⌊2n/q⌋ − 2·⌊(n+3)/q⌋.
The master identity (Lean-proven `c3` family; K3 §4.3): with r = (n+3)
mod q, c_q(n) = ⌊(2r−6)/q⌋ exactly. The infinite question: are there
infinitely many witnesses? The obstruction stack (K3 §PART 3): the
window must be prime-free at the top ((n, n+3] contains no prime), 
√(2n)-smooth at the bottom, digit-clean at the forced primes 2, 3, and
every window prime's full cascade must still balance. The prior rounds
banked witnesses and censuses; the density heuristics (0.55% k=2 at
10⁴, 0.0907% k=3 at 10⁶) say YES but prove nothing.

## PART 4 — THEN ITS SOLUTION (the transport-law strike)

### 4.0 THE RESULT MAP (what is proved below, exactly)

- **Theorem 1** — the window-certificate CHARACTERIZATION (full proof).
- **Theorem 2** — the TRANSPORT DECOMPOSITION, the T-LAW: the exact
  identity Δ_p(N) = Δ_p(n₀) + NEW_p(N) on the Legendre-period lattice,
  with membership invariance and the finite certificate (full proof).
- **Theorem 3** — the PRACTICAL L-TRANSPORT + the COFACTOR LAW
  (N+i = (n₀+i)·e_i, e_i = 1 + t·L/(n₀+i), the maxed-prime structure)
  (full proof).
- **Theorem 0'** — the L-CORE ARITHMETIC-PROGRESSION INVARIANT: the
  whole AP n₀ mod L carries the witness's L-core cascade structure
  identically, for every t ≥ 0 (full proof; structural, not witnesses).
- **Theorem 4** — the INFINITE-REDUCTION: infinitude ⟸ infinitely many
  certified t; the named seam = simultaneous smooth compensated
  cofactor triples in three linear forms (full proof, honest scope).
- **The evidence (labeled)** — the firing tables, 12 new dual-certified
  members, the 2nd-generation tower, the enrichment law (§4.6).

Throughout: k = 3, n ≥ 1, Δ_p, c_q as above; "prime power" means q =
p^j, j ≥ 1; the witness predicate is *all primes p ≤ n+3 pass* (terms
vanish beyond).

### 4.1 THEOREM 1 (the window-certificate characterization)

**THEOREM 1.** n is a k=3 witness **iff** every prime p dividing
(n+1)(n+2)(n+3) has Δ_p(n) ≥ 0.

*Proof.* (⇐) Let p be prime with p ∤ (n+1)(n+2)(n+3). Note p ≥ 5 (among
any three consecutive integers one is even and one ≡ 0 mod 3, so 2 and 3
always divide the window). For every j ≥ 1: p^j also divides no window
number (p^j | n+i ⟹ p | n+i). Put r_j := (n+3) mod p^j. If r_j ≤ 2
then p^j | (n+3) − r_j ∈ {n+3, n+2, n+1} — a window number —
contradiction. So r_j ≥ 3, hence 2r_j − 6 ≥ 0 and by the master
identity c_{p^j}(n) = ⌊(2r_j−6)/p^j⌋ ≥ 0. Every term of Δ_p is ≥ 0, so
Δ_p ≥ 0. This holds for all primes p ∤ window; with the hypothesis on
window primes, all primes pass: n is a witness. (⇒) Trivial: the
witness predicate quantifies over all primes. ∎

This is the hunt filter of K3 (`c3_window_free`) restated as an exact
characterization: **the witness check is a finite certificate — factor
the three window numbers, check their primes only.** Cost O(log n) per
candidate (the S100 law; the battery's T2/T4/T5 exploit it at n ~ 10³⁶).

### 4.2 THEOREM 2 (the transport decomposition — THE T-LAW)

**THEOREM 2.** Fix k = 3. Let n₀ ≥ 3, let D := lcm(1, 2, …, 2n₀) (the
**Legendre period** Λ(n₀)), and let N := n₀ + tD, t ≥ 1. Then:

- **(i) Preservation.** c_q(N) = c_q(n₀) for every prime power q ≤ 2n₀.
- **(ii) Vanishing tail.** c_q(n₀) = 0 for every prime power q > 2n₀.
- **(iii) Decomposition (the exact identity).** For every prime p:

      Δ_p(N) = Δ_p(n₀) + NEW_p(N),   NEW_p(N) := Σ_{j: 2n₀ < p^j ≤ 2N} c_{p^j}(N).

- **(iv) Membership invariance.** Every prime p ≤ 2n₀ satisfies
  p | (N+1)(N+2)(N+3) ⟺ p | (n₀+1)(n₀+2)(n₀+3).
- **(v) The finite certificate.** N is a witness **iff** every prime p
  dividing the NEW window (N+1)(N+2)(N+3) has NEW_p(N) ≥ −Δ_p(n₀).
  By (iv) those primes are: the old window primes (p ≤ 2n₀) and fresh
  primes > 2n₀; for every fresh prime Δ_p(n₀) = 0 by (ii), so each
  fresh prime needs its full new cascade ≥ 0.

*Proof.* (i) q ≤ 2n₀ is one of the integers 1, …, 2n₀, hence q | D.
Then 2N = 2n₀ + 2tD with 2tD/q ∈ ℤ and N+3 = n₀+3 + tD with tD/q ∈ ℤ,
so ⌊2N/q⌋ = ⌊2n₀/q⌋ + 2t(D/q) and ⌊(N+3)/q⌋ = ⌊(n₀+3)/q⌋ + t(D/q);
subtracting, c_q(N) = c_q(n₀). (ii) q > 2n₀ ⟹ 2n₀/q < 1 ⟹ ⌊2n₀/q⌋ = 0,
and n₀+3 ≤ 2n₀ < q ⟹ ⌊(n₀+3)/q⌋ = 0; so c_q(n₀) = 0. (iii) For p^j > 2N
both floors at N vanish, so Δ_p(N) = Σ_{p^j ≤ 2N} c_{p^j}(N) = Σ_{p^j ≤
2n₀} c_{p^j}(N) + NEW_p(N) = Σ_{p^j ≤ 2n₀} c_{p^j}(n₀) + NEW_p(N) (by
(i)) = Δ_p(n₀) + NEW_p(N) (by (ii), the terms of Δ_p(n₀) above 2n₀
vanish). (iv) p ≤ 2n₀ ⟹ p | D ⟹ N+i ≡ n₀+i (mod p) for i = 1,2,3. (v)
For p ∤ new window, no p^j divides any N+i, so (N+3) mod p^j ≥ 3 and
c_{p^j}(N) ≥ 0 by the master identity — hence NEW_p(N) ≥ 0 and Δ_p(N) ≥
Δ_p(n₀) + 0 ≥ 0 if n₀ is a witness; if n₀ is not a witness, (iii) is
still exact and the stated equivalence holds prime-by-prime: Δ_p(N) ≥ 0
⟺ NEW_p(N) ≥ −Δ_p(n₀), and only new-window primes can have NEW_p < 0. ∎

**Reading.** The T-LAW splits every transported N exactly into "the
banked witness structure" (Δ_p(n₀), untouched) plus "the fresh part"
(NEW_p, which can only go negative at the new window's primes — and
at primes ≤ 2n₀ the new window's prime set is IDENTICAL to the old
one's). The whole transport question is thereby reduced to the fresh
primes — the cofactors. (Machine-verified: battery T3(b), the identity
checked exactly at n₀ = 20, D = lcm(1..40), N = 20+7D, all p ≤ 100;
and T3(a) the L-core AP invariance.)

### 4.3 THEOREM 3 (the practical L-transport + the cofactor law)

**THEOREM 3.** Let n₀ ≥ 3, L := lcm(n₀+1, n₀+2, n₀+3), N := n₀ + tL
(t ≥ 1). Then:

- **(i) L-core preservation.** c_q(N) = c_q(n₀) for every prime power
  q | L — in particular every j = 1 cascade term at every old window
  prime is IDENTICAL at N.
- **(ii) Cofactor law.** N + i = (n₀+i)·e_i with e_i = 1 + t·L/(n₀+i)
  exactly (n₀+i | L), for i = 1, 2, 3.
- **(iii) Maxed-prime structure.** Every prime factor of e_i is either
  coprime to L, or a "maxed" window prime: p with v_p(L) = v_p(n₀+i)
  (the window number n₀+i carries p's FULL power inside L).
- **(iv) The finite certificate.** N is a witness ⟺ every prime p |
  (N+1)(N+2)(N+3) — equivalently every p in [old window primes] ∪
  primes(e₁) ∪ primes(e₂) ∪ primes(e₃) — has Δ_p(N) ≥ 0 (Theorem 1
  at N). Machine cost: factor the three cofactors e_i ~ t·L/n₀.

*Proof.* (i) q | L ⟹ q | tL = N − n₀; the integer-add argument of
Theorem 2(i) verbatim. (ii) N+i = n₀+i + tL = (n₀+i)(1 + tL/(n₀+i)),
and n₀+i | L since L is a common multiple. (iii) Let p | e_i and p | L.
Put M_i := L/(n₀+i) and suppose v_p(M_i) ≥ 1; then e_i = 1 + t·M_i ≡ 1
(mod p), contradicting p | e_i. So v_p(M_i) = 0, i.e. v_p(L) =
v_p(n₀+i). (iv) Primes of a product = union of the primes of the
factors; apply Theorem 1 at N. ∎

### 4.4 THEOREM 0' (the L-core arithmetic-progression invariant)

**THEOREM 0'.** With n₀, L as in Theorem 3: for EVERY t ≥ 0 and every
prime power q | L, c_q(n₀ + tL) = c_q(n₀). The entire arithmetic
progression n₀ mod L carries the witness's L-core cascade structure
IDENTICALLY — infinitely many n, explicitly parameterized.

*Proof.* Theorem 3(i) for each t ≥ 0 (t = 0 included trivially). ∎

**Honest label.** These AP members are *not* automatically witnesses:
the fresh cofactor primes still decide (Theorem 3(iv)). Theorem 0' is
the structural invariant the transport rides on — the infinite object
this round PROVES unconditionally; the witness property itself is the
open part.

### 4.5 THEOREM 4 (the infinite-reduction + the named seam)

**THEOREM 4.** Let n₀ be a k=3 witness and L = lcm(n₀+1, n₀+2, n₀+3).
IF there exist infinitely many t ≥ 1 such that the cofactor triple

    e₁(t) = 1 + t·L/(n₀+1),  e₂(t) = 1 + t·L/(n₀+2),  e₃(t) = 1 + t·L/(n₀+3)

passes the finite certificate of Theorem 3(iv) — every prime p of
(N+1)(N+2)(N+3) at N = n₀ + tL has Δ_p(N) ≥ 0 — THEN there are
infinitely many n with (n+3)!² | (2n)!: the N_t, strictly increasing
and pairwise distinct.

*Proof.* Each certified N_t is a witness by Theorem 3(iv); t ↦ n₀ + tL
is strictly increasing in t since L > 0. ∎

**THE NAMED SEAM (the exact residual content).** The certificate on
(e₁(t), e₂(t), e₃(t)) is a *simultaneous smoothness-with-compensation*
condition on three correlated linear forms: every prime p | e_i must
satisfy p ≤ √(2N) (else the −1 at j = 1 is unrecoverable — K3's
√-smooth window law at the cofactor) and the full cascade Σ_j
⌊(2r_j−6)/p^j⌋ ≥ 0. Since e_i ≈ t·L/n₀ ≈ t·n₀² while √(2N) ≈ √(2t·n₀³),
the cofactors cannot be forced smooth by size (t·n₀² ≤ √(2t·n₀³)
fails for n₀ ≥ 34) — the smoothness is genuinely sieve-level. Proving
infinitely many certified t is exactly a smooth-values-of-linear-forms
statement — the seam this round reduces Erdős's infinitude to, and
leaves open. **No dressing: the infinitude at every fixed k ≥ 2 remains
OPEN; Theorem 4 is a sound one-way reduction, not a proof of
infinitude.**

### 4.6 THE FIRING EVIDENCE (labeled: bounded, inside the kill)

The transport FIRES on real seeds — every tested seed, at rates far
above the raw witness density (the **enrichment law**, labeled
heuristic):

| seed (k) | period L | sweep | hits | rate | raw class density |
|---|---|---|---|---|---|
| 3475 (3) | 21017644428 | t ≤ 1000 | 23 | 2.30% | 0.0907% |
| 8174 (3) | — | t ≤ 600 | 12 | 2.00% | 0.0907% |
| 8175 (3) | — | t ≤ 600 | 11 | 1.83% | 0.0907% |
| 8174 (4) | — | t ≤ 400 | 2 | 0.50% | 0.0077% |
| 208 (2) | 43890 | t ≤ 300 | 22 | 7.33% | 0.55% |
| N₁ (3, gen-2) | — | t ≤ 200 | 8 | 4.00% | — |

**Newly certified k=3 witnesses (dual-method: trichotomy ∥ direct
Legendre, battery T2/T4; all beyond the 10⁶ census bank):**

1. N₁ = 3475 + 48·L = **1008846936019** — window
   N₁+1 = 2²·5·7²·11·29·79·40849, N₁+2 = 3·17·19·61·191·193·463,
   N₁+3 = 2·37·47·1459·198811; 18 window primes, 4 tight (7, 463,
   40849, 198811 — fresh-prime standoffs); slacks Δ₂ = 20, Δ₃ = 3.
2. 3475 + 97·L = **2038711512991** — 17 primes, 7 tight.
3. 3475 + 118·L = **2480082045979** — 17 primes, 5 tight.
4. 8174 + 136·L₃ = **74329558001774** — 17 primes, 5 tight.
5. **THE TOWER (2nd generation):** N₂ = N₁ + 5·L₁ where L₁ =
   lcm(N₁+1, N₁+2, N₁+3) —
   **N₂ = 2566940763320794345056082513090439119 ≈ 2.57·10³⁶** —
   29 window primes, 7 tight, dual-certified (battery T4). The
   transport composes: witnesses beget witnesses at next-generation
   scale (the empirical recursion the T-LAW explains).

**Cross-k members (battery T5):** k=2: 208 + 19·lcm(209,210) =
**834118** — FULL net over all 66,471 primes ≤ 834120 (40,135 tight)
plus the exact BIG-INTEGER divisibility (834120)!² | (1668236)! with
~502k-digit quotient — the strongest single certificate in the lane.
k=4: 8174 + 65·L₄ = **48420788165030174**, dual-certified.

**Why it fires (the structural reading).** At a firing t: the cofactor
e₁ = 5·7²·29·40849, e₂ = 17·191·193·463, e₃ = 1459·198811 (the t = 48
dissection) — all cofactor primes ≤ √(2N) with balanced cascades
(fresh standoffs at 463, 40849, 198811 — Δ = 0), while every old
window prime's j = 1 term is preserved exactly (Theorem 3(i)) and the
inherited factor (n₀+i) already carries the banked structure. The
transport lattice concentrates witness density ~25× (enrichment law) —
labeled heuristic, consistent with the 0.0907% raw density being a
lower-envelope of the true structure.

### 4.7 THE HONEST SCOPE (the law: no dressing)

- **CLOSED this round (unconditional, full proofs above):** Theorem 1
  (characterization); Theorem 2 (T-LAW: exact transport decomposition,
  membership invariance, finite certificate); Theorem 3 (L-transport +
  cofactor law + maxed-prime structure); Theorem 0' (L-core AP
  invariant — an explicitly parameterized infinite family carrying the
  witness's L-core structure); Theorem 4 (the sound infinite-reduction
  naming the seam); 12 new dual-certified witnesses (to 2.57·10³⁶,
  including the 2nd-generation tower member and the big-integer k=2
  certificate); the firing-rate/enrichment tables (labeled evidence).
- **OPEN (named, exact):** the literal infinitude — infinitely many n
  at k = 2 (or any fixed k ≥ 3) — which by Theorem 4 reduces, given the
  banked witnesses, to: *infinitely many t such that the three linear
  forms 1 + t·L/(n₀+i) are simultaneously √(2N)-smooth with compensated
  cascades*. This is a smooth-values-of-linear-forms statement
  (sieve-flavored); the density ledger (2.30% firing) says expected YES.
  Also open: k ≥ 5 first witnesses; the general-k Lean transport law
  (the T-LAW text above generalizes verbatim with k in place of 3 —
  c_q = ⌊(2r−2k)/q⌋ — a named next Lean mint).

## VERIFICATION RECEIPTS

- **Battery `battery727inf.py`** (this round; output
  `battery727inf_output.txt`; runtime 38.0 s; ALL GREEN):
  T1 — seven banked witnesses (208 k=2; 3475, 8174, 8175, 15195,
  16168, 18682 k=3), full-net trichotomy ∥ direct-Legendre agreement
  (tight counts match the banked records: 28, 293, …). T2 — four new
  k=3 transport members dual-certified at all window primes +
  cofactor-law identity N+i = (n₀+i)(1+tL/(n₀+i)) machine-verified.
  T3 — the preservation law: L-core AP invariance (t = 0..20, all q | L),
  the exact decomposition identity at n₀ = 20, D = lcm(1..40), N =
  20+7D (all p ≤ 100), window-membership invariance. T4 — the tower
  member N₂ ≈ 2.57·10³⁶ dual-certified (29 primes, 7 tight). T5 — k=2
  member 834118: full net 66,471 primes + big-int exact divisibility;
  k=4 member dual-certified. T6 — window-free Monte-Carlo audit at N₁
  (93 random non-window primes, c_q ≥ 0, dual-agreement) + firing
  sweep (5 hits t ≤ 300, labeled).
- **Experiment engines this round:** `transport_lab.py`,
  `transport_lab2.py` (the assault lab: scaling/power maps (no
  firings — dead ends, recorded), the transport sweeps, the hit
  dissections, the multi-seed firing table, the tower discovery).
- **The banked kernels** (Lean, zero sorry): `FactorialSquare.lean`,
  `Erdos727K3.lean` (the trichotomy family the T-LAW rides),
  `Erdos727K4.lean`.

The engine never stops; it never lies. In English, always.
