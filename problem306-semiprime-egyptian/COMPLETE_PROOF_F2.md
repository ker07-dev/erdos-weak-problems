# R13-J — ERDŐS #306 — THE F2 SUFFICIENCY FRONT — COMPLETE PROOF FILE (honest scope)

Task: R13-J #306 F2 sufficiency. Artifacts: `battery306f2.py` + `battery306f2_out.txt`
(this directory, mirrored to `/home/z/my-project/TO-PUBLISH/LAX/lane-306-F2/`).
All theorem statements below are verbatim from this round; all quoted lane text is verbatim.

---

## 0. THE FROZEN CAMPAIGN INTERPRETATION (verbatim from the lane files)

From `problem306-semiprime-egyptian/Erdos306.lean` (header, verbatim):

> "(A semiprime = product of two distinct or equal primes; the in-house
> interpretation fixed in the campaign: denominators `n_i = p * q` with
> `p < q` DISTINCT primes, distinct denominators, finite sums, target
> rationals `a/b` with `b` squarefree.)"

From `problem306-semiprime-egyptian/hunt306.py` (engine docstring, verbatim):

> "For a/b with b squarefree, find n_1 < ... < n_k DISTINCT semiprimes
> (p*q, p<q primes) with a/b = sum 1/n_i. Greedy + backtracking search."

Prior state (THE_CORE.md, verbatim):

> "#306 (THE JUNCTURE CLOSED: validity = squarefree-n, 277/277/0 at n<=30;
> THE PARENT NO — 1/4 unrepresentable at any term count; 181 exact
> witnesses; the weak/exact separation at window 31)"

> "... the live queue: ... #306 F2 sufficiency."

---

## 1. THE F2 CELL, DEFINED

**F2(a/b) :⟺ a/b is reduced, 0 < a/b < 1, and b is squarefree.**
(The validity cell: by Theorem A below, F2 is EXACTLY the maximal candidate class —
no fraction outside F2 is representable, at any term count.)

**F2 SUFFICIENCY CONJECTURE (the universal unconditional law):** every F2 fraction
a/b equals Σ_{i=1}^k 1/n_i for some finite k, with n_i distinct squarefree
semiprimes (p·q, p<q primes). This is the live front. This round delivers:
Theorems A, B, B', C, D' (all fully proved, universal), a 903-witness bank
(181 banked + 722 new, dual-method verified), the residual prime map, and the
honest statement of what remains open (§9).

---

## 2. THEOREM A — THE VALIDITY LAW (the juncture; THE PARENT NO, universal; PROVEN)

**Statement.** Let n_i = p_i q_i with p_i < q_i primes (squarefree semiprimes),
n_i distinct, k ≥ 1 arbitrary, and let Σ_{i=1}^k 1/n_i = a/b in lowest terms.
Then b is squarefree. In particular, every reduced fraction with non-squarefree
denominator — 1/4, 3/4, 1/8, 1/9, 5/16, ... — is unrepresentable AT ANY TERM COUNT.

**Proof.** Each n_i is squarefree, so L := lcm(n_1, …, n_k) is squarefree
(v_ℓ(L) = max_i v_ℓ(n_i) ≤ 1 for every prime ℓ). Then
Σ 1/n_i = M/L with M = Σ_i L/n_i ∈ ℤ, so the reduced denominator b divides L
and is therefore squarefree. ∎

This generalizes the prior Lean `no_rep_quarter_two` (the two-term 1/4 case) and
the W56 engine finding "1/4 and 3/4 are structurally impossible under the campaign
squarefree-b law" to ALL non-squarefree denominators at ALL term counts: THE PARENT NO.

---

## 3. THEOREM B — THE AMICABLE PRIME-PAIR SPLIT LAW (universal, PROVEN; a=1 case)

**Statement.** Let p, r, s be primes, pairwise distinct, r < s. Then

  1/p = 1/(p·r) + 1/(p·s) + 1/(r·s)  ⟺  (r−1)(s−1) = p + 1.

When the certificate (r−1)(s−1) = p+1 holds, 1/p is represented in THREE distinct
squarefree semiprimes.

**Proof.** Common denominator prs (pairwise distinct primes ⟹ squarefree):
1/(pr) + 1/(ps) + 1/(rs) = (s + r + p)/(prs). This equals 1/p
⟺ p(r + s + p) = prs ⟺ r + s + p = rs ⟺ rs − r − s + 1 = p + 1
⟺ (r−1)(s−1) = p+1. The three denominators pr, ps, rs are pairwise distinct
(equality would force p = r or p = s) and each is a product of two distinct
primes. ∎

**Corollary B.1 (the prime-split cell).** Every prime p for which p+1 admits a
divisor d with d+1 and (p+1)/d + 1 both prime owns a 3-term representation.
Battery: **139/139 instances dual-verified** for primes p < 2000 (certificate
sweep). Residual primes < 2000 (no such certificate — the ≥4-term frontier map):
{2, 13, 37, 53, 61, 67, 73, 89, 97, 109, 113, 127, 151, 157, …} (164 primes;
full list in `battery306f2_out.txt`). Examples:
 1/3 = 1/6 + 1/10 + 1/15 [cert 1·4 = 4]; 1/5 = 1/10 + 1/35 + 1/14 [1·6 = 6];
 1/7 = 1/21 + 1/35 + 1/15 [2·4 = 8]; 1/11 = 1/22 + 1/143 + 1/26 [1·12 = 12];
 1/31 = 1/93 + 1/527 + 1/51 [2·16 = 32]; 1/47 = 1/235 + 1/611 + 1/65 [4·12 = 48].

---

## 4. THEOREM B' — THE GENERAL-NUMERATOR AMICABLE SPLIT LAW (universal, PROVEN)

**Statement.** Let m, r, s be primes, pairwise distinct, and a ≥ 1 an integer. Then

  a/m = 1/(r·m) + 1/(s·m) + 1/(r·s)  ⟺  (a·r − 1)(a·s − 1) = a·m + 1.

**Proof.** Common denominator mrs: the sum equals (s + r + m)/(mrs) = a/m
⟺ a·rs = r + s + m ⟺ a²rs − ar − as = am (multiply by a, subtract)
⟺ (ar−1)(as−1) = a²rs − ar − as + 1 = am + 1. ∎

Battery: **67 instances dual-verified** (a ∈ {2,3}, m prime < 1000), e.g.
 2/31 = 1/22 + 1/62 + 1/341? — battery exact: 2/37 = 1/26 + 1/74 + 1/481
 [cert (2·2−1)(2·13−1) = 3·25 = 75 = 2·37+1]; see output for the 67-line table.

---

## 5. THEOREM C — THE WINDOW PAIR LAW (e-ratio identity; universal, PROVEN)

**Statement.** For a finite set S of k ≥ 2 primes, with e_j the elementary
symmetric functions of S:

  Σ_{ {p,q} ⊆ S, p<q } 1/(pq) = e_{k−2}(S) / e_k(S).

For k = 3 (amicable triples): 1/(ab) + 1/(ac) + 1/(bc) = (a+b+c)/(abc).

**Proof.** Multiply by e_k = ΠS: the pair {p,q} contributes Π(S∖{p,q}) = e_k/(pq),
and the sum over all pairs of complementary products is e_{k−2}. For k = 3 the
complements are single primes: total (a+b+c)/(abc). ∎

This is the structural law the pair-window engines ride (the W56 "complement
subset-sum" engine is the k-large instance). Battery: **56/56 amicable triples
dual-verified**; anchor board (the prior Lean amicable certs, now generalized):
 {2,3,5}→1/3, {2,5,7}→1/5, {3,5,7}→1/7, {2,3,7}→2/7.

---

## 6. THEOREM D' — THE SUBSET-e PRIME SPLIT LAW (universal, PROVEN; the composite-b cell)

**Statement.** Let m be squarefree with prime set P(m), let ∅ ≠ T ⊆ P(m, and let
q be a prime with q ∤ m and q > max(T). If  Σ_{p∈T} m/p = a·q  (a ≥ 1), then

  a/m = Σ_{p ∈ T} 1/(p·q),

a representation of a/m as a sum of |T| distinct squarefree semiprimes.

**Proof.** Each denominator p·q is a product of two distinct primes (p < q since
q > max T), and the |T| denominators are distinct (distinct p). Since m is
squarefree and q ∤ m, m·q is the lcm of {p·q : p ∈ T}. Hence
Σ_{p∈T} 1/(pq) = (Σ_{p∈T} m/p)/(m·q) = (a·q)/(m·q) = a/m. ∎

**Corollary D'.1 (full-support case).** If q := Σ_{p|m} m/p = e_{ω(m)−1}(P(m)) is
prime (and exceeds every p | m — automatic), then 1/m = Σ_{p|m} 1/(p·q) in ω(m)
terms. Battery instances: 1/6 = 1/10+1/15 [q=5]; 1/10 = 1/14+1/35 [q=7];
 1/30 = 1/62+1/93+1/155 [q=31]; **1/42 = 1/82+1/123+1/287 [q=41]**;
 1/66 = 1/122+1/183+1/671 [q=61]; 1/70 = 1/118+1/295+1/413 [q=59];
 1/78 = 1/142+1/213+1/923 [q=71]; **1/105 = 1/213+1/355+1/497 [q=71]** —
 the engine-capped target 1/105 CRACKED BY LAW; 1/154 [q=113]; 1/165 [q=103]; …
Battery: **522 instances dual-verified** (m ≤ 5000, a ∈ {1,2}, all subsets T),
of which **518 are new witnesses beyond the banked 181** (b > 30).

---

## 7. LEMMA E — DISJOINT-UNION CLOSURE (universal, PROVEN)

If x = Σ 1/n_i and y = Σ 1/m_j with {n_i} ∩ {m_j} = ∅ (all distinct squarefree
semiprimes), then x + y is representable (by the union). ∎ (Trivial; the gluing
law for combining law-instances and engine witnesses into boards.)

---

## 8. THE BATTERY — DUAL-METHOD VERIFICATION (battery306f2.py, 7.3s, GREEN)

Per the mission spec, the law is verified at 30+ instances by TWO INDEPENDENT
METHODS — representation search ∥ the theorem's structural prediction:

* **M1 — representation search**: Engine G (greedy + bounded backtracking over a
  790,683-entry semiprime table ≤ 4·10^6) and Engine W (pair-window remainder
  DFS with suffix pruning, window escalation 11→41, direct ∥ complement modes).
* **M2 — structural prediction**: the certificate of each theorem (B: (r−1)(s−1)
  = p+1; B': (ar−1)(as−1) = am+1; D': Σ m/p = a·q) predicting the exact identity,
  verified by (i) exact `Fraction` summation, (ii) INTEGER cross-multiplication /
  lcm-arithmetic Σ L/n = a·L/b, (iii) trial-division structural audit (distinct,
  squarefree, exactly-two-prime factors) — independent of the search engines.

| Part | Content | Dual-method verdict |
|---|---|---|
| 0 | Banked round-1 witnesses re-verified (46, embedded from EVIDENCE_306.txt) | 46/46 |
| 1 | Theorem B sweep, primes p < 2000 | **139/139** (≥30 required: PASS) |
| 1b | Theorem B' sweep (a ∈ {2,3}, m < 1000) | 67/67 |
| 1c | Theorem D' sweep (m ≤ 5000, subsets T) | **522/522** |
| 2 | Theorem C amicable triples | 56/56 |
| 3 | Engine frontier beyond b ≤ 30 | 8 cracked + dual-verified |
| 3b | Hard-target escalation (micro-windows + deep DFS) | 3 cracked (1/37, 1/61, 1/42) |

**Engine-cracked witnesses** (beyond the law families; all dual-verified):
 1/13 = 1/39 + 1/51 + 1/65 + 1/85 + 1/221 (5 terms, window 17);
 1/53 = 1/119+1/371+1/391+1/437+1/901+1/1007+1/1219 (7 terms);
 1/67 = 1/221+1/377+1/391+1/493+1/667+1/871+1/1943 (7 terms);
 1/73 = 1/187+1/253+1/391+1/803+1/1679 (5 terms);
 1/37 = 1/87+1/111+1/319+1/407+1/1073 (5 terms, S={3,11,29,37});
 1/61 = 1/123+1/183+1/697+1/1037+1/2501 (5 terms, S={3,17,41,61});
 15/31 (8 terms); 2/37 = 1/26+1/74+1/481 (Theorem B' instance); 5/42 = 1/14+1/21.

**Witness bank total: 181 (banked) + 722 (new) = 903 F2 fractions represented**,
every one carrying an explicit certificate and dual verification.

**Honest engine caps (reported, never hidden):** 2/105, 1/210, 29/31 — no witness
this round (engine budgets); the UNIT (1 = Σ 1/n_i) remains NOT LANDED (prior
state; DFS exhausted windows ≤ 53) and lies outside the F2 cell (b = 1).

---

## 9. THE F2 CELL STATUS — HONEST SCOPE

**PROVEN (universal, this file):**
1. THEOREM A: representability ⟹ b squarefree. The F2 cell is exactly the
   maximal candidate class; the parent NO holds at any term count (1/4-class dead).
2. THEOREM B / B': the amicable split laws — every prime p (resp. a/m) carrying
   the certificate is representable in 3 terms (139 + 67 verified instances;
   universal statements, unconditional).
3. THEOREM C: the window pair law (e-ratio identity) — the structural law of
   the pair-window engines, generalizing the prior amicable-triple certs.
4. THEOREM D': the subset-e prime split law — the composite-b cell: 522 verified
   instances including 1/42, 1/105, and the 2/1155-class numerator-2 instances.
5. LEMMA E: disjoint-union closure (board gluing).

**NOT CLAIMED (the live front, stated exactly):** the universal converse
"F2 ⟹ representable" for ALL squarefree b. Open components, mapped:
 (i) the residual primes (164 below 2000; of these 1/13, 1/37, 1/53, 1/61, 1/67,
 1/73 are engine-cracked with 5–7-term witnesses; the rest are ≥4-term open
 candidates); (ii) engine-capped witnesses 2/105, 1/210, 29/31; (iii) the
 numerator boards a/p for composite a; (iv) the UNIT. The weak/exact separation
 at window 31 (prior state) persists for the unit-class targets.

No numerics are presented as proof; every proof above is complete and
self-contained; the battery is labeled evidence inside the kill, per doctrine.

## 10. ARTIFACTS

- `battery306f2.py` + `battery306f2_out.txt` — dual-method battery (GREEN, 7.3s).
- `COMPLETE_PROOF_F2.md` (this file), `STATUS_F2.md`.
- Mirrored to `/home/z/my-project/TO-PUBLISH/LAX/lane-306-F2/`.
- Prior lane files: `Erdos306.lean`, `hunt306.py`, `hunt_w56*.py`, `EVIDENCE_306.txt`,
  `STATUS.md` (all in this directory).
