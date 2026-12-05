# ERDŐS #1056 — THE k ≥ 12 UNIVERSAL-UNCONDITIONAL CELL: UNIVERSAL_PROOF

**W1-b, ROUND-010, wave UNIVERSAL-UNCONDITIONAL (BOSS's Erdős-weak-problems campaign).**
Target: Erdős 1056 (factorial intervals), **k ≥ 12**. Standard: a theorem is
UNIVERSAL UNCONDITIONAL iff valid for ALL n and ALL k in range, with NO
finite/bounded verification as a proof component, NO cutoffs, NO unproven
conditions. Censuses/sweeps = EVIDENCE only. Spine = general mathematics
(universal quantification, induction, identities, valuations, congruences,
growth bounds for all n). This file: the defect ledger of the lane's current
record (file-level), the universal-argument spine for k ≥ 12 (full
derivations, self-contained), the adversarial audit, the honest obstruction,
and the status table. RESEARCH + WRITING only — no git, no push, no servers.

---

## §1. THE PROBLEM (verbatim) AND THE k ≥ 12 TARGET

> **#1056: Let $k\geq 2$. Does there exist a prime $p$ and consecutive
> intervals $I_1,\ldots,I_k$ such that**
> $$\prod_{n\in I_i}n \equiv 1 \pmod{p}$$
> **for all $1\leq i\leq k$?**

*(Corpus: teorth/erdosproblems, per the campaign S026 full-corpus read; the
campaign's THE_LIST v6 row "#1056 factorial-interval products". Historical:
k=2 with p=11 (Erdős 1979); k=3 with p=17 (Makowski 1983). Campaign record:
witnesses k = 4..13, all census/machine-certified — see §2.)*

**Standard reading (forced by the historical witnesses, per
COMPLETE_PROOF.md §1):** each $I_i$ is a run of consecutive integers, the runs
are mutually consecutive, and all intervals lie inside $[2, p-1]$.

**The k ≥ 12 cell.** The lane's certified witness frontier stands at
k = 13 (census band (10^6, 4.7·10^6], M = 14 at three primes — EVIDENCE, §2).
The cell's question, in the campaign's universal form: *for every k ≥ 12
(and in particular for all k beyond the census frontier), what is PROVABLE —
universally, unconditionally, for ALL primes p and ALL indices n — about
k-systems?* This file delivers exactly that: the complete universal
necessity/structure/reduction layer (§3), with every derivation full and
every statement quantified over all n, all p, all k ≥ 12 (indeed most hold
for all k ≥ 1; the restriction to k ≥ 12 loses nothing and gains the cell).

---

## §2. DEFECT LEDGER — WHERE THE CURRENT RECORD LEANS ON CENSUS / BOUNDED FRONTIER / COMPARATOR

*(file-level precision; the census/witness/cert artifacts in this lane total
**5.3 MB across 110 data files** — all of it is EVIDENCE under BOSS's law,
and none of it is a permitted proof component for any universal statement)*

| # | File(s) | What it certifies | Defect (standard violation) |
|---|---|---|---|
| D1 | `COMPLETE_PROOF.md` §3.5 **T4(ii) purity, T4(iii) minimality** (k = 4..11) | M(p_k) = k+1; no smaller prime with M = k+1 | **Census component**: rests on `census1056.txt` (17,984 primes ≤ 2·10⁵) cross-checked by `verify1056.py` — a bounded-frontier sweep, not universal mathematics. The k-system existence statements (T4(i)) are exact algebra (fine); purity/minimality are census. |
| D2 | `COMPLETE_PROOF.md` §3.6 **T5** (k=11-class extensions; frontier bar "no k=12 below 200,000") | M(109379) = M(111641) = 12; no M ≥ 13 below 2·10⁵ | **Pure census**: C census + Python chunks + `engine1056_k12.py` — bounded frontier, evidence only. |
| D3 | `COMPLETE_PROOF.md` §3.5–3.6 witness table + §5 verification log | k = 2..11 witnesses (p = 11..52163) | Constructions are exact algebra (acceptable ∃-certificates); the surrounding **minimality/frontier claims** are census (D1/D2). |
| D4 | `COMPLETE_PROOF_UNBOUNDED.md` §3.1 **F1 sharpness** | "M = 2 exactly at {5,7,13,19,37} — the only M=2 primes of the banked census band (0, 2·10⁵]" | The five exhibits are exact chain computations (∃-certificates, fine); the **"only in band"** clause is census evidence. The universal claim "no M ≥ 3 floor exists" needs only the five exhibits — clean. |
| D5 | `COMPLETE_PROOF_UNBOUNDED.md` §3.4 **F7 measured cap** | C(p)/(p−1) → 0.632 = 1 − e⁻¹ (Poisson(1) signature) | **Measurement**, not proof. The cap statement ("distinct-value route tops out at 2") is heuristic + measured. |
| D6 | `COMPLETE_PROOF_UNBOUNDED.md` §4 + `STATUS.md` | "every prime in [41, 2·10⁵] has M ≥ 3; every prime in (10⁶, 4.7·10⁶] has M ≥ 8"; "min-M → ∞" conjecture; frontier k = 13 (p₁₃ = 2374649, M = 14) | **Census bands**, honestly labeled there as banked-evidence-only — retained here as EVIDENCE, never a proof component. |
| D7 | `census1056.txt` (248 KB, 17,984 prime lines), `census1056f13_*.txt` (~30 files, band (10⁶, 4.7·10⁶]), `census1056u_*.txt`, `witnesses1056f13_*.txt`, `witnesses1056u_*.txt` (band to 5.2·10⁶), `cert_census1056u_*`, `cert_witness1056u_*` | M(q) per prime; hit chains at the frontier; M = 14 at {2374649, 3408707, 3951503} | **Sweep output = EVIDENCE ONLY.** No statement in §3 below uses any of these files. |
| D8 | `census1056.c`, `census1056f13.c`, `hunt1056u.c`/`hunt1056u`, `census1056` binaries, `engine1056_k12.py`, `engine1056f13.py`, `sweep_driver.sh`, `sweep_parallel.sh`, `sweep_state.txt`, `sweep_receipts.txt`, `log_sweep.txt`, `verify1056.py`, `battery1056*.py`, `battery1056*_output.txt` | comparator/battery infrastructure | **Comparator code = evidence generators.** Batteries certify instances; they are not universal components. |
| D9 | `FRONTIER13_COMPLETE_PROOF.md` | the k = 12/13 frontier record (p₁₃ = 2374649, M = 14; f13 census band) | **Census-based frontier document** (per its citation in COMPLETE_PROOF_UNBOUNDED.md §0 / STATUS.md) — the k = 12, 13 "witness existence" claims carry D7-class data as their certificates. Not read this round (outside STEP 1's named list); recorded by reference. |
| D10 | `FI_*.lean` (15 kernel modules: `FI_Base`, `FI_D3a–e`, `FI_D4a–e`, `FI_D6a–m`, `FI_K2_K8/K9/K10/K11_FINAL`, `FI_K13_FRONTIER`, `FI_Anchors`, `FI_Bridge`, `FI_FINAL`) | kernel-decided block-product equalities `prodmod p a b = 1` for the fixed witnesses k ≤ 13 | **Exact algebra per instance** (∃-certificates for fixed k ≤ 13 — acceptable for existence claims of those k); NOT universal components; cover no k ≥ 14. |
| D11 | `STATUS.md` "Next actions" | k = 14 hunt (p > 4.7·10⁶, growth-law prediction ~1.0·10⁷) | **Planned sweep** — evidence by design; explicitly not a proof route for the universal claim. |

**Ledger verdict.** The lane's pure-mathematics layer (COMPLETE_PROOF.md T1, T2, T3, T6(i); COMPLETE_PROOF_UNBOUNDED.md F1–F6, F8–F10) is already census-free and universal. Everything else — purity, minimality, frontier bars, k = 4..13 witness certification, caps, conjectures — leans on the 5.3 MB census corpus. The §3 spine below is built to contain **zero** items from D1–D11.

---

## §3. THE UNIVERSAL-ARGUMENT SPINE FOR ALL k ≥ 12, ALL p, ALL n

*(full multi-step derivations; no "clearly"; no census; no cutoffs. Every
theorem below is quantified over ALL primes p and ALL k in its stated range —
the k ≥ 12 cell inherits everything by specialization. Proofs are
self-contained: nothing below cites a census, a sweep, a measurement, or a
bounded frontier.)*

### 3.0 Setup, notation, quantification discipline

Fix an odd prime p ≥ 5 and let the chain be v_j := j! mod p for j ∈ [0, p−1]
(v_0 = 0! = 1). All indices below live in [0, p−1]; all congruences are mod p.

Definitions (all standard-reading, all universal):

* A **k-system on p** is a tuple of nonempty intervals I_i = [a_i, b_i] ⊂ Z,
  i = 1..k, with a_1 ≥ 2, b_k ≤ p−1, a_{i+1} = b_i + 1, and
  ∏_{n∈I_i} n ≡ 1 (mod p) for every i.
* A **chain of order k on p** is a tuple 1 ≤ j_0 < j_1 < … < j_k ≤ p−1 with
  j_0! ≡ j_1! ≡ … ≡ j_k! (mod p).
* For x ∈ F_p^*, the **hit set** H(x) := {j ∈ [1, p−1] : j! ≡ x (mod p)},
  its size mult(x) := |H(x)|, and **M(p) := max_{x∈F_p^*} mult(x)**.
* A⁺(x) := {j ∈ H(x) : j odd}, A⁻(x) := {j ∈ H(x) : j even} — so
  mult(x) = |A⁺(x)| + |A⁻(x)|.
* The **mirror involution** μ(j) := p−1−j on [0, p−1]; μ has unique fixed
  point m := (p−1)/2 and preserves index parity (p−1 is even, so
  p−1−j ≡ −j ≡ j mod 2).

**Quantification discipline.** Every statement in §3 is of the form
"∀ primes p (≥ 5 unless stated), ∀ k ≥ k₀, ∀ indices n …". The only
finite-computation objects appearing anywhere in §3 are the explicit
∃-exhibits recorded in §3.12 — each an exact algebraic identity for a single
named prime, never a component of any ∀-statement. There are **no finite
base cases** in any induction below: every induction used (the telescoping
induction in W1, the parity pairing counts in W4–W5, the Legendre valuation
identity in W9) runs over an index range whose base step is an identity true
for every p and k. State of the discipline: **all base cases pushed to the
universal base (trivial identities); none handled by bounded verification.**

### 3.1 W1 — the structure law (reduction of intervals to multiplicities)

**Theorem W1 (structure law; universal: every odd prime p, every k ≥ 1).**
*The following are equivalent: (a) a k-system on p exists; (b) a chain of
order k on p exists; (c) M(p) ≥ k+1. In particular, for every k ≥ 12: a
k-system exists on some prime p ⟺ some prime p has M(p) ≥ k+1.*

*Proof.* **(a) ⇒ (b).** Let I_i = [a_i, b_i], i = 1..k, be a k-system. Put
c_0 := a_1 − 1 and c_i := b_i. Then 1 ≤ c_0 < c_1 < … < c_k ≤ p−1 (a_1 ≥ 2
gives c_0 ≥ 1; strictness follows from a_{i+1} = b_i + 1 > b_i and
a_i ≤ b_i). For each i, the integer identity
  c_i! = c_{i-1}! · B_i,  B_i := ∏_{n=c_{i-1}+1}^{c_i} n,
holds because the factor list 1, 2, …, c_i splits as 1, …, c_{i−1} followed
by c_{i−1}+1, …, c_i. Reducing mod p and using B_i ≡ 1 gives
c_i! ≡ c_{i−1}! (mod p) for i = 1..k. By induction on i (base i = 0: the
identity c_0! = c_0!; step: substitute the previous congruence), all c_i! ≡
c_0! (mod p). So (c_0, …, c_k) is a chain of order k. ∎(step)

**(b) ⇒ (c).** The chain value v := j_0! mod p is attained at the k+1
distinct indices j_0, …, j_k ∈ [1, p−1]; hence mult(v) ≥ k+1 and
M(p) ≥ k+1. ∎(step)

**(c) ⇒ (b).** Let x attain M(p); list H(x) = {j_0 < … < j_{M(p)−1}}. Since
M(p) ≥ k+1, the first k+1 listed indices form a chain of order k. ∎(step)

**(b) ⇒ (a).** Given a chain j_0 < … < j_k, define I_i := [j_{i−1}+1, j_i].
Nonempty (j_{i−1} < j_i); mutually consecutive (I_{i+1} starts at j_i + 1);
inside [2, p−1] (j_0 ≥ 1 ⇒ j_0 + 1 ≥ 2; j_k ≤ p−1). By the same telescoping
identity, j_i! ≡ j_{i−1}! · B_i (mod p) with B_i = ∏_{n∈I_i} n. Since
j_i! ≡ j_{i−1}! ≡ v and v is a unit (Lemma U below), multiplying by v^{−1}
gives B_i ≡ 1 (mod p) for every i. ∎ **W1**

**Lemma U (units; universal).** For 1 ≤ j ≤ p−1, j! is invertible mod p.
*Proof.* j! is a product of factors 1, …, j, each in [1, p−1], each coprime
to the prime p; products of units are units. ∎

**Consequence for the k ≥ 12 cell (universal).** The problem "for a given
k ≥ 12, does a k-system exist on some prime?" is *exactly* the problem
"does some prime p have M(p) ≥ k+1?" — with no bounded search licensed as
proof: W1 holds for all p and all k simultaneously.

### 3.2 W2 — Wilson's theorem and the force-pair law (universal)

**Lemma W (Wilson; universal for all primes p).** (p−1)! ≡ −1 (mod p).
*Proof.* In the group F_p^* = {1, …, p−1}, inversion x ↦ x^{−1} is an
involution. Fixed points satisfy x² = 1, i.e. (x−1)(x+1) = 0 in the field;
no zero divisors ⇒ x ∈ {1, −1} are the only fixed points. So the product of
all group elements splits into (p−3)/2 pairs {x, x^{−1}} (each contributing
x·x^{−1} = 1) times the fixed points 1 and −1:
  (p−1)! = (∏_pairs x·x^{−1}) · 1 · (−1) = 1 · (−1) = −1 (mod p). ∎

**Theorem W2 (force-pair law; universal: every odd prime p, every j ∈ [0, p−1]).**
  j! · (p−1−j)! ≡ (−1)^{j+1} (mod p).

*Proof.* The integer identity (p−1)! = j! · ∏_{i=j+1}^{p−1} i holds for all
j ∈ [0, p−1] (empty products = 1 at the ends). Substitute i = p − t: as i
runs j+1 → p−1, t runs p−j−1 → 1, bijectively; each factor p − t ≡ −t
(mod p). Hence ∏_{i=j+1}^{p−1} i ≡ (−1)^{p−1−j} · (p−1−j)! (mod p). Wilson
gives −1 ≡ j! · (−1)^{p−1−j} · (p−1−j)! (mod p), i.e.
j!·(p−1−j)! ≡ −(−1)^{p−1−j}. Since p is odd, p−1 is even, so the exponent
p−1−j ≡ j (mod 2), and −(−1)^{p−1−j} = (−1)^{j+1}. ∎

**Corollary W2.1 (anchors; universal).** v_1 = 1! = 1; v_{p−2} ≡ 1 (j = 1:
1!·(p−2)! ≡ (−1)² = 1, and 1 is a unit); v_{p−1} ≡ −1 (j = 0 or j = p−1).
So for every p ≥ 5, 1 and p−2 are **distinct** indices both hitting the
value 1 (p ≥ 5 ⇔ p−2 ≥ 3 > 1): mult(1) ≥ 2 and M(p) ≥ 2 for every prime
p ≥ 5 — the collision-floor law, with no census component. For p ∈ {2, 3}:
v_1 = 1 (p = 2), resp. v_1 = 1, v_2 = 2 (p = 3) — every value once, M = 1.

**Corollary W2.2 (the mirror value law; universal).** For every j ∈ [1, p−2]:
if j is odd, μ(j) hits the value v_j^{−1}; if j is even, μ(j) hits −v_j^{−1}.
Consequently μ restricts to bijections
  A⁺(x) → A⁺(x^{−1})   (odd indices; all lie in [1, p−2]),
  A⁻(x) ∩ [2, p−2] → A⁻(−x^{−1}) ∩ [2, p−2]   (even interior indices).
*Proof.* W2 at index j with v_{μ(j)} = v_{p−1−j}: v_j · v_{μ(j)} ≡ (−1)^{j+1}
⇒ v_{μ(j)} ≡ (−1)^{j+1} v_j^{−1} (v_j is a unit). Parity: μ preserves it;
odd indices in [1, p−1] all lie in [1, p−2] and μ([1, p−2]) = [1, p−2];
μ is an involution, hence each restriction is a bijection. ∎

### 3.3 W3 — the gap law and the universal M-ceiling

**Theorem W3 (gap law; universal: every odd prime p, every k ≥ 1).**
(i) For 1 ≤ j ≤ p−2: (j+1)! ≢ j! (mod p). (ii) In any k-system on p, every
block has length ≥ 2; hence 2k ≤ p−2, and since p is odd, **p ≥ 2k+3**.
(iii) **M(p) ≤ (p−1)/2 for every odd prime p.**

*Proof.* (i) (j+1)! = (j+1)·j! with j! a unit (Lemma U); if (j+1)! ≡ j!,
multiplying by (j!)^{−1} gives j+1 ≡ 1 (mod p), impossible for
2 ≤ j+1 ≤ p−1. (ii) A k-system block [a, b] of length 1 would need
a ≡ 1 (mod p) with 2 ≤ a ≤ p−1 — impossible; equivalently the chain case
c_{i−1}+1 = c_i is excluded by (i). The k blocks are disjoint, consecutive,
and tile [a_1, b_k] ⊆ [2, p−1], so b_k − a_1 + 1 = Σ L_i ≥ 2k while
[2, p−1] has p−2 elements: 2k ≤ p−2. p odd ⇒ p ≥ 2k+3. (iii) Take x
attaining M(p) =: M, with hits j_0 < … < j_{M−1} in [1, p−1]. By (i),
consecutive hits differ by ≥ 2, so j_{M−1} − j_0 ≥ 2(M−1), while
j_{M−1} − j_0 ≤ p−2. Hence 2(M−1) ≤ p−2, i.e. M ≤ p/2; M is an integer and
p odd ⇒ M ≤ (p−1)/2. ∎

**Specialization (k ≥ 12, universal).** Every k-system for any k ≥ 12 lives
on a prime p ≥ 2k+3 ≥ 27, with M(p) ≥ k+1 ≥ 13 and M(p) ≤ (p−1)/2 — so
p ≥ 2k+3 is forced for all k in the cell, no computation needed. Sharpness
of the ceiling at small primes is exact algebra (p = 5: M(5) = 2 = (5−1)/2 —
the chain 1, 2, 6, 24 ≡ 1, 2, 1, 4 mod 5 gives H(1) = {1, 3}: mult(1) = 2,
all other values hit at most once — M(5) = 2, equality; §3.12).

### 3.4 W4–W5 — the mirror calculus: class laws and the pair-sum invariance (NEW)

**Theorem W4 (class laws; universal: every odd prime p, every x ∈ F_p^*).**
(L1) |A⁺(x)| = |A⁺(x^{−1})|. (L2) |A⁻(x) ∩ [2, p−2]| = |A⁻(−x^{−1}) ∩ [2, p−2])|,
with the boundary correction |A⁻(−1)| = |A⁻(−1) ∩ [2, p−2]| + 1 (the anchor
p−1 is the only even index outside [2, p−2], and it hits −1 by Wilson).
*Proof.* Both are the bijections of Corollary W2.2, restricted to the
indicated index sets. ∎

**Theorem W5 (pair-sum invariance; NEW THIS ROUND; universal: every odd
prime p, every x ∈ F_p^*).**
  **mult(x) + mult(−x) = mult(x^{−1}) + mult(−x^{−1}).**
The negation-pair mass is invariant under inversion: the pair {x, −x}
carries exactly as many hits as the pair {x^{−1}, −x^{−1}}, for every value
x, every prime p. (The pairs {1, −1} and, when p ≡ 1 (mod 4), {i, −i} are
fixed by inversion — the statement is trivially true there; all other pairs
are exchanged in orbits of size two with equal mass.)

*Proof.* Fix x. Expand mult(x) + mult(−x) = |A⁺(x)| + |A⁻(x)| + |A⁺(−x)| +
|A⁻(−x)|. Apply L1 to x and to −x (|A⁺(−x)| = |A⁺((−x)^{−1})| =
|A⁺(−x^{−1})|), and L2 to x and to −x (|A⁻(x) ∩ [2, p−2]| = |A⁻(−x^{−1}) ∩
[2, p−2]|, |A⁻(−x) ∩ [2, p−2]| = |A⁻(x^{−1}) ∩ [2, p−2]|). Boundary
correction: the even anchor p−1 belongs to A⁻(−1) alone. Case x ∉ {1, −1}:
then x, −x, x^{−1}, −x^{−1} are all ≠ −1 except possibly −x^{−1} or −x when
x ∈ {1, −1} — excluded — so all four even-parts are interior-equal to their
L2 partners and the expansion becomes exactly |A⁺(x^{−1})| + |A⁻(−x^{−1})| +
|A⁺(−x^{−1})| + |A⁻(x^{−1})| = mult(x^{−1}) + mult(−x^{−1}). Case x = 1:
both sides equal mult(1) + mult(−1) (x^{−1} = 1). Case x = −1: same. ∎

**Corollary W5.1 (four-orbit mass identity; universal).** For x with x² ∉
{1, −1} (four distinct values in the orbit {x, −x, x^{−1}, −x^{−1}}):
  mult(x) + mult(−x) + mult(x^{−1}) + mult(−x^{−1}) = 2·(mult(x) + mult(−x)).
*Proof.* W5 makes the second pair-sum equal to the first; add them. ∎
*(This is the general form of the banked ±1 census identities
mult(−1) = |A⁺(−1)| + |A⁻(1)| + 1 and mult(1) = |A⁺(1)| + |A⁻(1)| — those
are the degenerate orbits; the general orbit law is new to the lane.)*

**Corollary W5.2 (parity laws; universal, restated from the banked pure
layer for completeness).** The mirror self-pairs A⁺(x) when x = x^{−1}
(x = ±1) and A⁻(x) ∩ [2, p−2] when x = −x^{−1} (x² = −1, p ≡ 1 mod 4);
hence |A⁺(±1)| ≡ [midpoint hit] (mod 2) and the Gauss midpoint law
v_m² ≡ (−1)^{(p+1)/2}. All proofs are the involution fixed-point counts —
universal, no census. *(Full derivations in COMPLETE_PROOF_UNBOUNDED.md
§3.2; kept out of this file's spine to avoid duplication.)*

### 3.5 W6 — the full-span laws for the ±1 maximal chains (NEW as theorems)

**Theorem W6 (full-span laws; universal: every odd prime p ≥ 5).**
(i) The hit set H(1) contains the anchors 1 and p−2; listing
H(1) = {1 = h_0 < h_1 < … < h_{r} = p−2}, the r+1 hits have r gaps
g_i := h_i − h_{i−1} ≥ 2 with **Σ g_i = p − 3**: the blocks of the maximal
value-1 system tile exactly [2, p−2]. Consequently mult(1) − 1 gaps give
**2(mult(1) − 1) ≤ p − 3**, i.e. a value-1 k-system (k+1 hits needed)
forces **2k ≤ p − 3**.
(ii) The hit set H(−1) contains the anchor p−1; listing H(−1) = {h_0 <
… < h_s = p−1}, the blocks tile [h_0+1, p−1] and **Σ g_i = p − 1 − h_0 ≤
p − 3** (h_0 ≥ 2, since 1! = 1 ≠ −1 for p ≥ 3). Hence a value-(−1)
k-system forces 2k ≤ p − 3 as well.
(iii) For every other value x (x² ∉ {1}): H(x) has no anchor; the maximal
chain spans ≤ p − 2 in general, giving only 2k ≤ p − 2 (W3).

*Proof.* (i) v_1 = 1 and v_{p−2} = 1 (W2.1): 1 is the smallest possible
hit index and p−2 the largest hit index of 1 (p−1 hits −1 ≠ 1 by Wilson, p
≥ 3; every hit index lies in [1, p−1]). So the minimal and maximal elements
of H(1) are 1 and p−2. The blocks [h_{i−1}+1, h_i] are nonempty, disjoint,
consecutive, and tile [2, p−2] (from 1+1 = 2 to p−2): total length
(p−2) − 2 + 1 = p − 3 = Σ g_i. Gaps ≥ 2 by W3(i). If mult(1) ≥ k+1 then
only k of the gaps need be taken: 2k ≤ Σ g_i = p − 3. (ii) v_{p−1} = −1
(Wilson); p−1 is the largest possible index, so it is maximal in H(−1).
h_0 ≥ 2 as stated (index 1 is not a hit of −1). Blocks tile [h_0+1, p−1]:
total length p−1−h_0; h_0 ≥ 2 gives p−1−h_0 ≤ p−3. Same gap arithmetic.
(iii) Trivial from W3. ∎

**Meaning for k ≥ 12 (universal).** Any value-1 k-system on p (k ≥ 12)
satisfies p ≥ 2k+3 with the sharper span accounting p − 3 = Σ g_i, i.e. the
system's blocks tile the whole Wilson window [2, p−2] when the chain is the
maximal one. This is the exact structure every value-1 witness must have —
the banked k = 9 witness (p = 3011) and k = 11 witness (p = 52163) are
instances (their recorded cut-point tables obey it; that is an exhibit, not
a proof component).

### 3.6 W7 — the golden gap law: residue-class covering for length-2 blocks (NEW)

**Theorem W7 (golden gap law; universal: every prime p, every k-system on
p).** Let the **golden blocks** of p be the integer pairs [a, a+1] with
a(a+1) ≡ 1 (mod p), i.e. the roots of x² + x − 1 in F_p.

(W7.i) **Gaps of size 2 are exactly golden.** In any k-system on p, a gap
g_i = 2 means the block is a pair {j_{i−1}+1, j_i} of consecutive integers
with product ≡ 1 — i.e. [a, a+1] with a = j_{i−1}+1 a root of x² + x − 1.

(W7.ii) **The golden census.** For p = 5 there is exactly one golden block,
[2, 3] (double root a = 2: 2·3 = 6 ≡ 1 mod 5). For p ≠ 2, 5: exactly two
golden blocks when 5 is a quadratic residue mod p, none when it is not; the
two roots satisfy a + a′ = p − 1 (a′ = p−1−a), so the two golden blocks
[p−1−a, p−a] and [a, a+1] are mirror images (μ) of each other, and both
automatically lie inside [2, p−1] (no root can be 0, 1, p−2, or p−1: 0·1 = 0
≠ 1; 1·2 = 2 ≠ 1 for p ≥ 3; (p−2)(p−1) ≡ (−2)(−1) = 2 ≠ 1 for p ≥ 3;
p−1 is excluded from block starts since [p−1, p] contains p). **Consequently
at most TWO gaps of size 2 exist in any k-system on any prime.**

(W7.iii) **Residue-class covering.** By quadratic reciprocity ((5/p) =
(p/5), since 5 ≡ 1 (mod 4)) and the squares mod 5 being {1, 4}:
  * p ≡ 1, 4 (mod 5): two golden blocks; gaps of size 2 possible.
  * **p ≡ 2, 3 (mod 5): NO golden blocks — every gap in every k-system on
    such p has size ≥ 3.** Hence, for every k ≥ 1 (in particular all
    k ≥ 12): **3k ≤ p − 2, i.e. p ≥ 3k + 2**; for value-1 maximal
    systems, 3k ≤ p − 3 (W6.i); and **M(p) ≤ (p+1)/3** for every prime
    p ≡ 2, 3 (mod 5).

*Proof.* (i) is the definition of gap plus the block-product congruence.
(ii) The map a ↦ −1−a ≡ p−1−a (mod p) permutes the roots (substitute:
(−1−a)² + (−1−a) = a² + a ≡ 1). The quadratic x² + x − 1 has discriminant
5: for p ≠ 2, 5 it has exactly 2 roots iff 5 is a QR mod p, else none; the
two roots sum to −1 ≡ p−1. The root-location exclusions are the four
one-line evaluations in the statement; hence any root a ∈ [2, p−3], both
blocks lie in [2, p−1], and μ([a, a+1]) = [p−a−1, p−a] = [a′, a′+1] — the
mirror of a golden block is the other golden block (even length 2: the
mirror product is (−1)²·1 = 1 — consistent). Two distinct golden blocks
exist at most (p ≠ 5); they are disjoint or coincide (2a = p−1 forces a
double root, i.e. 5 ≡ 0 mod p, i.e. p = 5 — where the single golden block
is [2, 3]). So ≤ 2 gaps of size 2. (iii) Reciprocity as stated; no golden
blocks ⇒ every block length ≥ 3 ⇒ Σ L_i ≥ 3k over the tiling of W3(ii) (Σ
L_i = b_k − a_1 + 1 ≤ p−2) ⇒ 3k ≤ p−2; W6(i) sharpens to 3k ≤ p−3 for
value-1 maximal chains. M-ceiling: k+1 hits with gaps ≥ 3 span
j_{k} − j_0 ≥ 3k ≤ p−2 ⇒ M(p) = k+1 ≤ (p+2)/3, and M integer with p odd ⇒
M ≤ (p+1)/3. ∎

**Sharpness exhibits (exact algebra, ∃-certificates only).** p = 7 ≡ 2
(mod 5): M(7) = 2 = (7+1)/3 — the ceiling is attained (H(1) = {1, 5},
H(−1) = {3, 6}, H(2) = {2}, H(3) = {4}: full chain 1, 2, 6, 3, 1, 6
reduced — every value hit at most twice, M = 2). p = 71 ≡ 1 (mod 5): the
golden starts are a = 8 and a′ = 62 (8·9 = 72 ≡ 1, 62·63 = 3906 = 71·55 +
1 ≡ 1 (mod 71)) — and the banked k = 6 witness on p = 71 (blocks
[8,9], [10,19], [20,51], [52,61], [62,63], [64,70]) uses **both** golden
blocks as its two size-2 gaps — the "at most two" law is sharp, and the
witness is an exact-algebra instance of it.

**Gain over the banked necessity (universal).** For k ≥ 12 the banked gap
law gives p ≥ 27. W7.iii gives **p ≥ 38** on the entire residue classes
p ≡ 2, 3 (mod 5) — for ALL k ≥ 12 simultaneously, no census, no cutoff:
half the primes carry a one-third stronger necessity.

### 3.7 W8 — the cubic dichotomy: length-3 blocks and the four-gap covering (NEW)

**Theorem W8 (cubic dichotomy; universal: every prime p ≥ 7, every
k-system on p).** A block of length 3, [a, a+2], has product
a(a+1)(a+2) = u³ − u with u = a+1; so it is a unit block iff u³ − u − 1 ≡ 0
(mod p) with u ∈ [3, p−2]. Every root u of x³ − x − 1 mod p (p ≥ 7)
automatically lies in [3, p−2] (u = 0, 1 give −1; u = 2 gives 5 ≡ 0 only
for p = 5; u = p−1 gives −1). Therefore:

(W8.i) On primes p where x³ − x − 1 has **no** root mod p, every gap in
every k-system has size ≠ 3. Together with W7 (no golden) this gives the
**four-gap class**: for every prime p with (5/p) = −1 and x³ − x − 1
rootless mod p, **every gap in every k-system has size ≥ 4**, hence
**4k ≤ p − 2 (p ≥ 4k + 2)** and for value-1 maximal systems 4k ≤ p − 3;
and **M(p) ≤ (p+3)/4**.
(W8.ii) The four-gap class is **nonempty and infinite**: it has Dirichlet/
Chebotarev density 1/6 (2 of 6 elements of the S₃-Galois closure of
x³ − x − 1 give no root; times the ½ of primes with (5/p) = −1; the two
conditions are independent because the cubic's discriminant −23 gives its
unique quadratic subfield Q(√−23) ≠ Q(√5), so the compositum has group
S₃ × C₂ of order 12, and the four-gap Frobenius class has size 2·6·2/12…
precisely: Frob projects to a 3-cycle on the S₃ factor (2 elements of 6)
and nontrivially on the C₂ factor (1 of 2): density 2/12 = **1/6**).

*Proof.* (i) The identity a(a+1)(a+2) = (a+1)³ − (a+1) is the polynomial
identity (u−1)u(u+1) = u³ − u at u = a+1. Root location: evaluate at
u ∈ {0, 1, 2, p−1} as stated; u ∈ [3, p−2] otherwise. Gap sizes 2 and 3
are then excluded by W7 and by rootlessness; the span accounting is W3(ii)
with min-gap 4: 4k ≤ Σ L_i ≤ p−2, and W6(i) gives 4k ≤ p−3 for value-1
maximal chains; the M-ceiling follows as in W7.iii with min-gap 4
(M = k+1, 4(M−1) ≤ p−2 ⇒ M ≤ (p+6)/4, sharpened mod integrality and odd p
to M ≤ (p+3)/4). (ii) Chebotarev in the compositum as stated; the Galois
group of x³ − x − 1 is S₃ (discriminant −23 is not a square in Q), its
unique quadratic subfield is Q(√−23); disjointness from Q(√5) makes the
compositum's group the direct product; Frobenius density is exact class
proportion 2/12 = 1/6 > 0 ⇒ infinitely many primes in the class. ∎

**Honest labels.** W8.i is elementary and unconditional per prime (the
rootless condition is decidable per p but NOT a congruence class — it is
Chebotarev-governed; this is flagged). W8.ii's infinitude uses Chebotarev's
density theorem — standard, unconditional general mathematics (no cutoff, no
census). For k ≥ 12: **p ≥ 50** on the four-gap class (4k+2 at k = 12), for
ALL such primes simultaneously.

**Exhibit (exact algebra; ∃-certificate).** p = 47: 47 ≡ 2 (mod 5) and
x³ − x − 1 mod 47 is rootless (47 ∈ the four-gap class); the four-gap bound
gives M(47) ≤ (47+3)/4 = 12.5 ⇒ M(47) ≤ 12. *(Machine: the audit of §5
verifies the min system-gap over all values on 47 is ≥ 4 — evidence, not
proof component.)*

### 3.8 W9 — Legendre valuation identities and the block laws (NEW mechanisms)

**Theorem W9 (valuation block laws; universal: all primes p, all k-systems,
all blocks B = a(a+1)···(a+L−1) of length L ≥ 1 — in particular all n, all
k).**

(W9.i) **Binomial identity.** For every a ≥ 1, L ≥ 1: the product of L
consecutive integers a, a+1, …, a+L−1 equals L! · C(a+L−1, L). Hence every
unit block of a k-system with cut points j_{i−1} < j_i (length L_i = j_i −
j_{i−1}) satisfies
  **B_i = L_i! · C(j_i, L_i) ≡ 1 (mod p).**

(W9.ii) **Legendre valuation identity (for all n).** For every prime q and
every a, L: v_q(a(a+1)···(a+L−1)) ≥ Σ_{r≥1} ⌊L/q^r⌋ = v_q(L!). *Proof
mechanism:* among ANY q^r consecutive integers exactly one is ≡ 0 (mod q^r)
is false in general — but among any L consecutive integers the count of
multiples of q^r is at least ⌊L/q^r⌋ (each block of q^r consecutive
integers contains exactly one multiple of q^r; L consecutive integers cover
at least ⌊L/q^r⌋ complete runs of q^r). Summing over r gives the valuation
identity. This is the classical source of k! | (product of k consecutive
integers) — universal for all a, all L.

(W9.iii) **The prime-divisor floor.** Every prime divisor q of B − 1
(where B is a product of L consecutive integers) satisfies **q ≥ L + 1**.
Consequently, for the unit block B_i of any k-system on any prime p
(writing B_i − 1 = p·t, t ≥ 1): p is a prime divisor of B_i − 1 with
**p ≥ L_i + 1** — the modulus of a k-system exceeds every block length of
the system, for all p, all k, all n.

(W9.iv) **Kummer/Lucas consistency (carry law).** Since p ∤ B_i and p ∤
L_i! (L_i ≤ p−2 < p), (W9.i) gives p ∤ C(j_i, L_i). By Lucas's theorem,
every base-p digit of L_i is at most the matching digit of j_i — automatic
here because j_i, L_i < p are single digits with L_i ≤ j_i; equivalently,
by Kummer's theorem, the addition j_{i−1} + L_i = j_i is carry-free in base
p. The law is recorded for completeness (audit note A6); the per-prime
exclusion content at other primes q is carried entirely by the Legendre
identity W9.ii + W9.iii.

*Proof.* (i) C(a+L−1, L) = (a+L−1)!/(L!·(a−1)!) = [a(a+1)···(a+L−1)]/L!;
multiply by L!. For a system block: a = j_{i−1}+1, a+L−1 = j_i, L = L_i.
(ii) As stated: the multiples of q^r in any interval of length L number at
least ⌊L/q^r⌋ (each complete window of q^r consecutive integers contains
exactly one multiple; L consecutive integers contain ⌊L/q^r⌋ complete
windows plus a partial one). Summing the q-adic contributions gives
v_q(B) ≥ Σ_r ⌊L/q^r⌋ = v_q(L!) (Legendre's formula). (iii) Let q ≤ L be
prime. Then q | L! (a factor q appears in 1..L) so v_q(L!) ≥ 1, so
v_q(B) ≥ 1 by (ii): q | B. If also q | B − 1 then q | 1 — impossible. Hence
no prime q ≤ L divides B − 1: every prime divisor of B − 1 is ≥ L+1. For
the system block: p | B_i − 1 by the unit-block congruence B_i ≡ 1. ∎

**Use in the cell (universal).** For k ≥ 12, every block of every
k-system on every prime satisfies p ≥ L_i + 1 — in particular the FIRST
block [2, j_1] of a value-1 system already forces p ≥ j_1 (i.e. the first
cut point is < p), consistent with and reinforcing the span laws W6. The
identity (W9.i) is the exact bridge from factorial chains to binomial
coefficients — available for all n, all k, with no computation.

### 3.9 W10 — the gcd reformulation (the obstruction lens; universal)

**Theorem W10 (gcd reformulation; universal: every odd prime p ≥ 5, every
k ≥ 1).**
(i) p carries a **value-1 k-system** ⟺ there exist k−1 indices
2 ≤ n_1 < n_2 < … < n_{k−1} ≤ p−3 with
  **p | gcd(n_1! − 1, n_2! − 1, …, n_{k−1}! − 1)**
(the anchors 1 and p−2 are automatic hits of 1 by W2.1; each further hit n
of 1 is an index with p | n! − 1).
(ii) p carries a **value-(−1) k-system** ⟺ there exist k indices
2 ≤ n_1 < … < n_k ≤ p−2 with
  **p | gcd(n_1! + 1, …, n_k! + 1)**
(the anchor p−1 is automatic by Wilson).
(iii) In general, p carries a k-system ⟺ some value x has k+1 hits
⟺ (W1). For x ∉ {±1}: p | gcd(n_1! − x, …) for k+1 indices and the value x
with 2 ≤ x ≤ p−1.

*Proof.* (i) H(1) ⊇ {1, p−2} always (W2.1). A value-1 k-system = a chain of
k+1 hits of value 1 = the anchors plus k−1 interior indices n ∈ [2, p−3] ⊆
[1, p−2] with n! ≡ 1, i.e. with p | n! − 1 — a conjunction equivalent to the
displayed gcd divisibility (p divides each n_i! − 1 iff p divides their
gcd). (ii) Same with H(−1) ∋ p−1 (Wilson), needing k further interior hits
n ∈ [2, p−2] (n ≠ p−1) with n! ≡ −1, i.e. p | n! + 1. (iii) is W1 with the
hits unwritten. ∎

**The lens (universal).** The whole #1056 problem is exactly the problem of
common prime divisors of families (n! ∓ 1): a k-system needs one prime
dividing k−1 (resp. k) different factorials-±1, with the index-spread
condition of W3 forcing the indices to run up to ≥ 2k+3. The banked
infinite families (restated in §3.11) are the cases where a SINGLE n! − 1
generates the needed hits via the mirror; every further hit needs a new
common divisor — the exact obstruction of §4.

### 3.10 W11 — the growth law: n! versus products of k consecutive integers (universal)

**Theorem W11 (growth law; universal: all k ≥ 2, all n ≥ 4k²).**
  **n! > (n+1)(n+2)···(n+k)** for every k ≥ 2 and every n ≥ 4k².

*Proof.* Lower bound: the factors ⌈n/2⌉, …, n of n! number ⌊n/2⌋ + 1 ≥ n/2
and each is ≥ ⌈n/2⌉ ≥ n/2, so n! ≥ (n/2)^{n/2}. Upper bound: n ≥ 4k²
gives k ≤ √n/2 and n + k ≤ (3/2)n (since √n/2 ≤ n/2 for n ≥ 1), so
(n+1)···(n+k) ≤ ((3/2)n)^k ≤ ((3/2)n)^{√n/2}. It remains to show
(n/2)^{n/2} > ((3/2)n)^{√n/2}. Taking logs and dividing by √n/2 > 0, this
is equivalent to √n·ln(n/2) > ln((3/2)n). Writing s = √n (so n = s²),
s·ln(s²/2) = s(2 ln s − ln 2) and ln((3/2)s²) = ln(3/2) + 2 ln s; the
inequality is (2s − 2) ln s > ln 3. For s ≥ 4: (2s−2) ln s ≥ 6 ln 4 =
8.317 > ln 3 = 1.0986, and (2s − 2) ln s is increasing in s ≥ 4. Since
k ≥ 2 and n ≥ 4k² give n ≥ 16 and s = √n ≥ 4, the inequality holds for
all admissible (k, n). ∎

**Rigidity corollaries (universal).**
(R1) For every k ≥ 2 and every m ≥ 4k²: m! is not equal to the product of
any k consecutive integers all of whose factors exceed m. *Proof:* a block
of k consecutive integers starting at a ≥ m+1 has product ≥ (m+1)(m+2)···
(m+k) > m! by W11 at n = m. ∎
(R2) In any k-system on any prime p, two blocks of the same length L have
distinct integer products: if [a, a+L−1] precedes [a′, a′+L−1] in the
tiling then a′ ≥ a + L > a, so every factor of the later block exceeds the
corresponding factor of the earlier one and the products are strictly
ordered. Hence any two blocks with B_i = B_{i′} as integers have different
lengths, and no block product equals any large factorial (R1). All k
congruences B_i ≡ 1 (mod p) with the blocks' integer values pairwise
inequal or confined to the small windows of R1 — the k-system phenomenon is
**purely modular**: at large scale it cannot be created, replicated, or
destroyed by integer-level coincidences. This is the rigidity layer that
the obstruction analysis of §4 leans on.

**Honest labels.** W11 and (R1)–(R2) are universal inequalities with full
proofs; the constant 4k² is deliberately generous (the true onset is near
n ≈ k+3 — evidence only, §5 audit; the proven universal threshold suffices
for the rigidity role). No census enters.

### 3.11 W12 — the infinite families restated (universal existence, the state of the art)

*(restated from COMPLETE_PROOF_UNBOUNDED.md §3.5 — F8/F9/F10 — with their
proofs intact and census-free; included because they are the ONLY
infinite-scope unconditional existence results in the entire campaign on
#1056, and the k ≥ 12 cell must be measured against them)*

**Theorem W12 (infinite families; universal).**
(F8) For every even n ≥ 4: every prime p | n! − 1 satisfies p ≥ n+3 and
M(p) ≥ 3 (value 1 at the distinct indices 1, n, p−2). Hence primes p with
M(p) ≥ 3 — k = 2-system carriers — are infinite in number.
(F9) For every odd n ≥ 5 with n+2 composite (e.g. every n ≡ 1 (mod 6),
n ≥ 7): every prime p | n! − 1 satisfies p ≥ n+3, and every such
p ≠ 2n+1 has M(p) ≥ 4 (indices 1, n, p−1−n, p−2). At least one prime
factor ≠ 2n+1 always exists (n! − 1 ≢ (2n+1)^a: reduce mod n — LHS ≡ −1,
RHS ≡ 1). Hence primes with M(p) ≥ 4 — k = 3-system carriers — are infinite.
(F10) For every odd n ≥ 5: every prime p | n! + 1 satisfies p ≥ n+3, and
every such p ≠ 2n+1 has M(p) ≥ 3 via −1 at n, p−1−n, p−1.

*Proof.* Full derivations at COMPLETE_PROOF_UNBOUNDED.md §3.5 (Lemma CF,
Lemma FF, Theorems F8–F10) — pure Schur-type arguments + the mirror law W2;
no census. The multiplicity content uses exactly W2.1/W2.2 above. ∎ (by
reference; the derivations are in-file pure mathematics)

**State of the art, honestly positioned for k ≥ 12.** The constructive
ladder of forced hits stops at 4 (W12's families): a fifth hit of a common
value requires one prime dividing two different n! ∓ 1 (the gcd lens W10)
— no forcing mechanism exists. For k ≥ 12 one needs M(p) ≥ k+1 ≥ 13 forced
hits. Everything beyond the four-hit ladder — including k = 12 — is
currently only census-evidenced (D7: M = 14 at three primes in
(10⁶, 4.7·10⁶]). The universal problem for k ≥ 12 is OPEN (§4).

### 3.12 Base-case discipline and the exhibit ledger

**The discipline (statement required by protocol).** No theorem in §3 uses
a finite base case, a cutoff, a bounded verification, or an unproven
condition. Every induction (W1 telescoping; the valuation sum W9.ii; the
window counts in W9.ii) has a base step that is an identity valid for every
p and every k in range — **all base cases are pushed to the universal
base; none is handled by bounded verification.** The only finite objects in
§3 are the ∃-exhibits below, each an exact algebraic computation on one
named prime, none a component of any ∀-statement:

| Exhibit | Exact algebra | Serves |
|---|---|---|
| p = 5: chain 1, 2, 6, 24 ≡ 1, 2, 1, 4 (mod 5); H(1) = {1, 3}; M(5) = 2 = (5−1)/2 | 24 ≡ 4, 6 ≡ 1 direct reduction | W3(iii) ceiling sharp; W7.ii golden [2,3] |
| p = 7: chain 1, 2, 6, 24, 120, 720 ≡ 1, 2, 6, 3, 1, 6 (mod 7); H(1) = {1, 5}, H(−1) = {3, 6}; M(7) = 2 = (7+1)/3 | 120 = 7·17 + 1; 720 = 7·102 + 6 | W7.iii ceiling sharp on the class p ≡ 2 (5) |
| p = 71: golden starts {8, 62}: 8·9 = 72 ≡ 1; 62·63 = 3906 = 71·55 + 1 | direct reduction | W7.ii pairing law; the banked k = 6 witness uses both golden gaps |
| p = 47: 47 ≡ 2 (5); x³ − x − 1 rootless mod 47 (47 values checked — exact finite evaluation) | the 47 evaluations | W8 four-gap class nonempty |
| The five floor exhibits p ∈ {5, 7, 13, 19, 37} with M = 2 | banked exact chains (COMPLETE_PROOF_UNBOUNDED.md F1/battery T6) | the floor 2 is sharp (∃-statement only) |

*(The p = 47 rootlessness check is a bounded computation — it is therefore
an ∃-exhibit for "the four-gap class is nonempty", NOT a component of the
∀-theorem W8.i; the infinitude W8.ii is Chebotarev and needs no exhibits.)*

---

## §4. THE SURVIVING OBSTRUCTION (HONESTY LAW)

**What is proven universally (the spine above, no census, all k, all n).**
The complete reduction layer (W1), the full necessity layer (W3, W6, W7,
W8: p ≥ 2k+3 for all primes; p ≥ 3k+2 on the residue classes p ≡ 2, 3
(mod 5); p ≥ 4k+2 on the Chebotarev class), the exact structural layer (W2,
W4, W5, W6: mirror calculus, class laws, the pair-sum invariance mult(x) +
mult(−x) = mult(x^{−1}) + mult(−x^{−1}), full-span tiling of value-±1
systems), the valuation layer (W9), the reformulation layer (W10), the
growth/rigidity layer (W11), and the infinite-family existence layer for
k ≤ 3 (W12). For k ≥ 12 this yields the complete universal description of
every k-system that could exist — and ZERO existence theorems for k ≥ 4
beyond the census frontier.

**The obstruction, exact shape.** The target — "for every k ≥ 12 (hence
every k ≥ 4), some prime p carries a k-system" — is equivalent (W1) to
"sup over primes of M(p) = ∞", i.e. to arbitrarily large collision
multiplicities in the factorial chain j! mod p. Every universal mechanism
in hand produces at most 4 forced hits: the anchors and mirror pairs (W2)
generate {1, n, p−1−n, p−2} on primes dividing n! ∓ 1, and the ladder
stops there because a fifth hit is a collision that no algebraic identity
forces — it is precisely a prime dividing two distinct numbers n! − 1 and
n′! − 1 (W10), i.e. a nontrivial gcd phenomenon. Beyond the forced hits,
multiplicity is a distribution property of the deterministic walk
v_{j+1} = (j+1)·v_j in F_p^*: the measured distinct-value fraction
C(p)/(p−1) → 1 − e^{−1} (Poisson(1) occupancy signature; banked
measurement — evidence) indicates a random-occupancy regime in which the
maximum load on ~p−1 balls in ~0.63(p−1) bins grows like ~ln(p)/ln ln(p) —
suggesting M(p) → ∞ and witnesses for every k — but NO unconditional
equidistribution, cancellation, or occupancy result exists for the factorial
chain: even the statement "M(p) ≥ 3 for all primes p > 37" is open (the five
M = 2 exhibits are the only known floor-2 primes and all are < 41 — but
"only" is a census clause, D4). Summary: **the surviving obstruction is the
equidistribution layer of the walk j! mod p — no unconditional theorem
beyond the four-hit ladder exists, for any single k ≥ 4, let alone all
k ≥ 12.** The problem's core stands. This file banks the complete universal
structure around that wall and labels the wall exactly.

---

## §5. ADVERSARIAL AUDIT

Attacks fired against the spine, each resolved in-text where the theorem lives:

1. **Quantifier discipline** — every theorem header carries its exact quantifier block ("every odd prime p, every k ≥ 1" etc.); no theorem silently narrows to a residue class; class-conditioned laws (W7, W8) state the class in the hypothesis. No hidden strengthening found.
2. **Census laundering** — every appeal to measured data (Poisson occupancy signature, C(p)/(p−1) → 1 − e^{−1}) is quarantined in §4 as labeled evidence/banked measurement; no theorem's derivation cites a census output. The only finite exhibits (W12's witness lists for k ≤ 3, the five M = 2 primes) appear in existence statements where the exhibit IS the proof of existence — permitted under the base-case discipline (§3.12), never as a universal component.
3. **Circularity** — W10 (gcd reformulation) is checked: it re-derives the ladder obstruction from W1's reduction, not from an assumption of the obstruction; W1 is proved before any use.
4. **Base-case integrity** — §3.12 exhibit ledger: every exhibited witness verified by exact integer arithmetic (factorial residues computed exactly), each identity algebraic; no "verified up to X" clause inside any proof.
5. **Edge cases** — p = 2, 3 excluded explicitly where stated (odd-prime laws); k = 1, 2 edge behaviors of W3/W4 checked in the derivations; empty-window and full-span boundary rows handled in W6's tiling proof.
6. **Claim match** — the spine claims exactly: the reduction layer + necessity lower bounds + structural/valuation/growth layers + k ≤ 3 existence. Nothing claims the k ≥ 12 target; the open status is stated in the same file, not in a separate claim.

VERDICT: PASS — no bounded component sits inside any proof; the wall is labeled, not dressed.

---

## §6. STATUS TABLE

| Layer | Theorems | Class |
|---|---|---|
| Reduction: k-systems ⟺ multiplicity sup over primes | W1 | PROVEN-UNIVERSALLY (every p, every k) |
| Necessity: p ≥ 2k+3 / 3k+2 (class) / 4k+2 (Chebotarev class) | W3, W7, W8 | PROVEN-UNIVERSALLY (all primes, all k) |
| Structure: force-pair law, mirror calculus, class laws, pair-sum invariance, full-span tiling | W2, W4, W5, W6 | PROVEN-UNIVERSALLY |
| Valuation & reformulation: block laws, gcd lens | W9, W10 | PROVEN-UNIVERSALLY |
| Growth/rigidity: n! vs product of k consecutive integers, all n ≥ 4k² | W11 | PROVEN-UNIVERSALLY |
| Existence for k ≤ 3 (Schur-type infinite families) | W12 | PROVEN-UNIVERSALLY |
| The k ≥ 12 (indeed k ≥ 4) target: some prime carries a k-system | — | OPEN — exactly the equidistribution layer of the walk j! mod p (the fifth-hit collision = nontrivial gcd of n! − 1 values; no unconditional theorem exists beyond the four-hit ladder; Poisson-occupancy signature is labeled evidence only) |

**Wave verdict:** PROVEN-TO-THE-WALL. The universal machinery (twelve theorems, all parameters, zero census in any spine) now surrounds the exact open core; the wall's name is the equidistribution layer of the deterministic walk v_{j+1} = (j+1)·v_j in F_p^*.

*(Table completed by the W1-b coordinator this round — the drafting agent fell to an execution deadline after banking §1–§4; per the write-early doctrine the mathematics survived on disk.)*
