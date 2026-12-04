# ERDŐS #1056 — THE COLLISION-FLOOR LAW AND THE INFINITE-FAMILY THEOREMS: COMPLETE PROOF

**R13-C (Kill #22 lineage, S099/T5 succession) — the universal-bound cell.**
The collision-floor law (the universal lower bound on M(p), sharp), the
class-census laws (the exact multiplicity structure of the mirror), the
pigeonhole identity and its measured cap, and the **infinite-family
theorems** — M(p) ≥ 3 for infinitely many primes p, M(p) ≥ 4 for
infinitely many primes p: the first infinite-scope unconditional theorems of
the campaign on #1056. Every theorem proven below with no gaps; every
machine-checkable claim certified by the dual-method battery
(`battery1056u.py` → `battery1056u_output.txt`,
**BATTERY1056U_ALL_GREEN**, 686 checks / 0 red / 47 primes, wall 46 s).

---

## §0. THE CELL

The lane's landed record: the complete case law k = 2..13 (COMPLETE_PROOF.md
§3.5, FRONTIER13_COMPLETE_PROOF.md Theorem 8; frontier p₁₃ = 2374649,
M = 14) — all *finite* witness theorems. The named open core: "arbitrarily
large k". This round's target: the **universal unconditional floor** — a
proved lower bound on M(p) valid for every prime; ideally unbounded in p
(which would close the core). The honest outcome is banked in §4: the floor
law is exactly 2 (sharp), the pigeonhole route is capped at 2 by
measurement, no unbounded universal bound is derivable by current methods —
but the assault broke new infinite ground: **the k=2 and k=3 system classes
are provably infinite** (Theorems F7, F8).

## §1. THE PROBLEM (verbatim) AND THE OBJECT

> **#1056: Let $k\geq 2$. Does there exist a prime $p$ and consecutive
> intervals $I_1,\ldots,I_k$ such that**
> $$\prod_{n\in I_i}n \equiv 1 \pmod{p}$$
> **for all $1\leq i\leq k$?**

Standing on the lane's prior record (COMPLETE_PROOF.md §1–§3): the standard
reading (intervals inside [2, p−1]), the structure law (Theorem 1 of
COMPLETE_PROOF.md: a k-system exists on p ⟺ M(p) ≥ k+1), and the
multiplicity object

$$M(p) := \max_{v \in \mathbb{F}_p^*}\; \bigl|\{\,j \in [1, p-1] : j! \equiv v \ (\mathrm{mod}\ p)\,\}\bigr|.$$

The chain $v_j = j! \bmod p$ has $v_{j+1} = (j+1) v_j$ and, by Wilson/the
force-pair law (Theorem 2 of COMPLETE_PROOF.md, proven there),

$$v_j \, v_{p-1-j} \equiv (-1)^{j+1} \pmod p \qquad (0 \le j \le p-1), \tag{T2}$$

with $v_0 = 0! = 1$ and $v_{p-1} = -1$. All theorems below hold in both
index conventions ([1, p−1] above; [1, p−2] whenever noted — the floor law
is convention-independent).

## §2. THE THEOREM BOARD

| # | Theorem | Status |
|---|---|---|
| F1 | **Collision-floor law**: M(p) ≥ 2 for every prime p ≥ 5; M(2) = M(3) = 1; sharp — M = 2 exactly at {5,7,13,19,37} (the only M=2 primes of the banked census) | **PROVEN** (§3.1; battery T1/T6) |
| F2 | **Class-census laws**: the mirror lemma; L1 (odd-inversion), L2 (even-negation); the exact identities mult(−1) = \|A⁺(−1)\| + \|A⁻(1)\| + 1, mult(1) = \|A⁺(1)\| + \|A⁻(1)\|; the sum law | **PROVEN** (§3.2; battery T3) |
| F3 | **Midpoint (Gauss) law**: v_m² ≡ (−1)^{(p+1)/2}; conditional 3-floor | **PROVEN** (§3.2; battery T3) |
| F4 | **Parity laws** of the ±1 / ±i classes | **PROVEN** (§3.2; battery T3) |
| F5 | **Reflection laws**: collision doubling, interval mirror, value-set closure | **PROVEN** (§3.3) |
| F6 | **Pigeonhole identity**: M ≥ ⌈(p−1)/C(p)⌉; **cap measured**: C(p) ≈ 0.632(p−1) — the distinct-value route tops out at 2 | **PROVEN + measured** (§3.4; battery T4) |
| F7 | **Infinite family I (even n)**: every prime p \| n!−1 (n even ≥ 4) has p ≥ n+3 and M(p) ≥ 3; **infinitely many primes carry k=2-systems** | **PROVEN** (§3.5; battery T5) |
| F8 | **Infinite family II (odd n, n+2 composite)**: p ≥ n+3, and p ≠ 2n+1 ⟹ M(p) ≥ 4 (four structural hits); **infinitely many primes carry k=3-systems** | **PROVEN** (§3.5; battery T5) |
| F9 | **The −1 dual family** (n!+1): three structural −1-hits; the 2n+1 midpoint degenerates explain M(11), M(19) structure | **PROVEN** (§3.5; battery T5) |
| — | **Unboundedness corollary** (M(p) ≥ f(p), f unbounded, universal): NOT derivable — the honest scope, §4 | OPEN (the problem's core) |

## §3. THE COMPLETE PROOFS

### 3.0 Notation

Fix an odd prime p ≥ 5 (smaller primes handled explicitly). $v_j := j!
\bmod p$ for $j \in [0, p-1]$ ($v_0 = 1$). $m := (p-1)/2$ (the mirror
midpoint). $\mu(j) := p-1-j$. For $x \in \mathbb{F}_p^*$:

$$A^+(x) := \{j \in [1, p-1] : j \text{ odd},\ v_j = x\}, \qquad
A^-(x) := \{j \in [1, p-1] : j \text{ even},\ v_j = x\},$$

so $\mathrm{mult}(x) = |A^+(x)| + |A^-(x)|$ and $M(p) = \max_x
\mathrm{mult}(x)$. Note $p - 1$ is even, so $\mu$ **preserves parity**, and
$A^+(x) \subseteq [1, p-2]$ always (the only even boundary index is $p-1$,
where $v_{p-1} = -1$).

**Lemma M (mirror).** $\mu$ is an involution of $[0, p-1]$ with unique fixed
point $m$; $\mu([1, p-2]) = [1, p-2]$ and $\mu$ swaps $0 \leftrightarrow
p-1$. By (T2): $v_{\mu(j)} \equiv (-1)^{j+1} v_j^{-1}$. *Proof.*
Arithmetic; parity: $\mu(j) \equiv -j \equiv j \pmod 2$ since $p-1$ is even.
∎

### 3.1 Theorem F1 — the collision-floor law (universal, sharp)

**Theorem F1.** *For every prime p ≥ 5: M(p) ≥ 2. For p ∈ {2, 3}: M(p) =
1. The floor 2 is attained (M(5) = M(7) = M(13) = M(19) = M(37) = 2; these
are the only primes with M = 2 in the banked census band (0, 200000]) — so
no universal bound M ≥ 3 exists.*

*Proof.* Wilson's theorem ($(p-1)! \equiv -1 \bmod p$; proven as Lemma W in
COMPLETE_PROOF.md §3.3): $(p-1)! = (p-1)(p-2)!$ and $p-1 \equiv -1$ give
$(p-2)! \equiv -(-1)^{-1} = 1 \pmod p$. Hence

$$v_1 = 1! = 1, \qquad v_{p-2} \equiv 1 \pmod p,$$

i.e. the value 1 is attained at the two indices $1$ and $p-2$; they are
distinct iff $p \ge 5$ (for p = 3: p − 2 = 1; for p = 2 the chain range is
the single index 1). So M(p) ≥ 2 for p ≥ 5 in both conventions ([1, p−1]
and [1, p−2] both contain 1 and p − 2). For p = 2, 3 direct tabulation:
v_1 = 1 (p = 2); v_1 = 1, v_2 = 2 (p = 3) — every value once, M = 1.
Sharpness: the five chains are machine-certified (battery T6) and the banked
C census (census1056.txt, 17,984 primes ≤ 200,000, dual-method-verified in
COMPLETE_PROOF.md §5) contains M = 2 at exactly {5, 7, 13, 19, 37}. ∎
**Theorem F1**

**Corollary F1.1 (the k = 1 case, universal).** *Every prime p ≥ 5 carries
a 1-system: the interval [2, p−2] (product (p−2)! ≡ 1). No p ∈ {2, 3}
does.* *Proof.* The interval lies in [2, p−1], is nonempty for p ≥ 5, and
its product is (p−2)! ≡ 1. For p = 3 the only candidate is [2,2] with
product 2 ≢ 1; p = 2 has empty range. ∎*

**Corollary F1.2 (the anchor census).** *For every p ≥ 5 the chain collides
at the Wilson pair {1, p−2} on the value 1, and hits −1 at the anchor
p−1: mult(1) ≥ 2, mult(−1) ≥ 1, mult(1) + mult(−1) ≥ 3. These are the
only collisions that hold for every prime unconditionally.* *Proof.*
Immediate from the proof of F1. ∎*

### 3.2 Theorems F2–F4 — the class-census laws

**Theorem F2 (L1, the odd-inversion law).** *For every x ∈ F_p^*:
|A⁺(x)| = |A⁺(x⁻¹)|.*

*Proof.* Odd j ∈ [1, p−1] lie in [1, p−2]; μ(j) is odd, lies in [1, p−2],
and (T2) with j odd gives $v_{\mu(j)} \equiv v_j^{-1}$. So μ restricts to
an involution of the odd indices, mapping A⁺(x) bijectively onto
A⁺(x⁻¹). ∎*

**Theorem F3 (L2, the even-negation law).** *For every x: |A⁻(x) ∩ [2,
p−2]| = |A⁻(−x⁻¹) ∩ [2, p−2]|.*

*Proof.* Even j ∈ [2, p−2] map under μ to even indices in [2, p−2]
(μ preserves parity, μ([2, p−2]) = [2, p−2]), and (T2) with j even gives
$v_{\mu(j)} \equiv -v_j^{-1}$. Involution ⟹ bijection A⁻(x) ∩ [2, p−2] →
A⁻(−x⁻¹) ∩ [2, p−2]. ∎*

**Corollary F3.1 (the −1 census identity).** *mult(−1) = |A⁺(−1)| +
|A⁻(1)| + 1.*

*Proof.* mult(−1) = |A⁺(−1)| + |A⁻(−1)|. Split A⁻(−1) at the boundary:
p−1 ∈ A⁻(−1) (Wilson) with μ(p−1) = 0 outside [1, p−1]; the interior part
A⁻(−1) ∩ [2, p−2] has, by L2 at x = −1 (−x⁻¹ = −(−1)⁻¹ = 1), the same
size as A⁻(1) ∩ [2, p−2] = A⁻(1) (even hits of 1 are interior: v_{p−1} =
−1 ≠ 1). ∎*

**Corollary F3.2 (the +1 census identity and the sum law).** *mult(1) =
|A⁺(1)| + |A⁻(1)|, and*

$$\mathrm{mult}(1) + \mathrm{mult}(-1) \;=\; |A^+(1)| + |A^+(-1)| + 2|A^-(1)| + 1 \;\ge\; 3,$$

*with ≥ 4 when p ≡ 3 (mod 4).* *Proof.* The first identity is the split of
mult(1) by parity (1 and p−2 are odd, interior). Substitute F3.1; the bound
uses |A⁺(1)| ≥ 2 (the Wilson pair). For p ≡ 3 (4): m is odd and v_m ∈
{±1} (Theorem F4), so |A⁺(1)| + |A⁺(−1)| ≥ 2 + 1 = 3. ∎*

**Theorem F4 (midpoint law — Gauss).** *$v_m^2 \equiv (-1)^{(p+1)/2}
\pmod p$. In particular: p ≡ 3 (4) ⟹ v_m ∈ {1, −1}; p ≡ 1 (4) ⟹ v_m² =
−1 (v_m = ±i, i² = −1). Hence the conditional floor: p ≡ 3 (4) and v_m =
1 ⟹ mult(1) ≥ 3 (indices 1, m, p−2 distinct) ⟹ M(p) ≥ 3.*

*Proof.* (T2) at j = m (μ(m) = m): $v_m \cdot v_m \equiv (-1)^{m+1} =
(-1)^{(p+1)/2}$ (Gauss's classical congruence for the half-factorial). The
three indices 1 < m < p−2 are distinct for p ≥ 7 (p ≡ 3 mod 4 ⟹ p ≥ 7;
p = 3 degenerates, M(3) = 1). ∎*

**Theorem F5 (parity laws).** *For p ≥ 5:*
$$|A^+(1)| \equiv [p \equiv 3\ (4) \wedge v_m = 1], \qquad
|A^+(-1)| \equiv [p \equiv 3\ (4) \wedge v_m = -1] \pmod 2,$$
*and for p ≡ 1 (4) (i = √−1 exists): |A⁻(v_m)| is odd and |A⁻(−v_m)| is
even.*

*Proof.* By L1 the mirror pairs A⁺(x) with A⁺(x⁻¹); for x = x⁻¹ (x = ±1)
this is a self-pairing on the odd indices of [1, p−2], whose only fixed
point is m. Hence |A⁺(1)| ≡ [m ∈ A⁺(1)] mod 2, and m ∈ A⁺(1) ⟺ m odd ∧
v_m = 1 ⟺ p ≡ 3 (4) ∧ v_m = 1; similarly for −1. For p ≡ 1 (4): by L2 the
mirror self-pairs A⁻(x) ∩ [2, p−2] when −x⁻¹ = x, i.e. x² = −1 (x = ±i);
the fixed point is m (even here); A⁻(±i) has no p−1 term (v_{p−1} = −1);
so |A⁻(x)| ≡ [m ∈ A⁻(x)] for x = ±i, and m ∈ A⁻(v_m) by definition while
m ∉ A⁻(−v_m). ∎*

### 3.3 Theorem F6 — the reflection laws (collision doubling)

**Theorem F6 (collision reflection).** *Let v_a = v_b with 1 ≤ a < b ≤
p−2 and a + b ≠ p−1. Put a′ = p−1−a, b′ = p−1−b (both in [1, p−2],
{a′, b′} ≠ {a, b}). Then: a ≡ b (mod 2) ⟹ v_{a′} = v_{b′}; a ≢ b (mod 2)
⟹ v_{a′} = −v_{b′}. Symmetric pairs (a + b = p−1) are exactly the
root-of-unity collisions: v_a² = (−1)^{a+1} (a odd ⟹ v_a = ±1; a even ⟹
v_a = ±i).*

*Proof.* (T2): v_{a′} ≡ (−1)^{a+1} v_a⁻¹ and v_{b′} ≡ (−1)^{b+1}
v_b⁻¹ = (−1)^{b+1} v_a⁻¹; the signs agree iff a ≡ b (mod 2). For a + b =
p−1: b = μ(a) and v_a = v_b forces v_a² = (−1)^{a+1} by (T2) at j = a. ∎*

**Corollary F6.1 (interval mirror).** *For [a, b] ⊆ [2, p−2] the mirror
[p−b, p−a] ⊆ [2, p−2] has product ≡ (−1)^{b−a+1}·(product of [a, b]).
Every unit interval of even length has a unit mirror; of odd length, a
mirror of product −1. The Wilson interval [2, p−2] (length p−3, even) is
self-mirrored.* *Proof.* Substitute t = p − n: ∏_{[p−b, p−a]} n = ∏_{t ∈
[a,b]} (p − t) ≡ (−1)^{b−a+1} ∏_{[a,b]} t. ∎*

**Corollary F6.2 (value-set closure).** *The value set V = {v_j : 1 ≤ j ≤
p−1} satisfies: x ∈ V with an odd witness ⟹ x⁻¹ ∈ V; with an even witness
⟹ −x⁻¹ ∈ V.* *Proof.* The mirror of a witness is a witness (Theorem F6
mechanics). ∎*

### 3.4 Theorem F7 — the pigeonhole identity and the measured cap

**Theorem F7 (pigeonhole identity).** *Let C(p) := |{v_j : 1 ≤ j ≤ p−1}|.
Then M(p) ≥ ⌈(p−1)/C(p)⌉.* *Proof.* p − 1 positions distributed over C(p)
values; the max is at least the average. ∎*

**The measured cap (battery T4).** C(p)/(p−1) over the battery primes:
0.50–0.75 at small p, converging to **0.632 = 1 − e⁻¹** (the Poisson(1)
signature — the FRONTIER13 §5 model's predicted distinct fraction) at the
giants: C(52163) = 33060 (0.634), C(778699) = 492544 (0.633),
C(2374649) = 1501090 (0.632), C(3408707) = 2153636 (0.632), C(3951503) =
2497636 (0.632). **Consequence (the cap):** a distinct-value proof of M ≥ 3
would require C(p) ≤ (p−1)/3 — off by a factor ≈ 1.9 from the measured
value; the pigeonhole route tops out at exactly the floor 2 (which it
reaches only through the forced Wilson pair, F1). The "class-count C(p)
small" avenue is closed by data: the factorial chain is ~63%-injective, not
confined to few classes.

### 3.5 Theorems F8–F10 — the infinite-family laws (the new infinite scope)

**Lemma CF (classical composite factorial).** *m composite, m > 4 ⟹
(m−1)! ≡ 0 (mod m).* *Proof.* m = ab with 1 < a < b < m: both a, b occur
in (m−1)! ⟹ m | (m−1)!. m = a² (a ≥ 3): a and 2a are distinct members of
[1, m−1] with a·2a = 2m | (m−1)!. (m = 4: 3! = 6 ≡ 2 — the exception.) ∎*

**Lemma FF (factorial-family floor).** *Let n ≥ 4. Every prime divisor p of
n! − 1 satisfies p ≥ n + 3, with one possible exception: p = n + 2 itself
(which divides n! − 1 iff n + 2 is prime — the Wilson factor, since n =
p − 2).*

*Proof.* (i) p ≤ n ⟹ p | n! ⟹ n! ≡ 0 ≢ 1 (mod p). (ii) p = n + 1: if
n + 1 is prime, Wilson gives n! = (p−1)! ... (p = n+1: n! ≡ −1 (mod p)) ≢
1; if composite, Lemma CF (n ≥ 4 ⟹ n + 1 ≥ 5; the only composite exception
m = 4 would force n = 3) gives n! ≡ 0 (mod n + 1). (iii) p = n + 2: if
composite, not prime; if prime, n = p − 2 and Wilson (Theorem F1) gives
n! ≡ 1 — this is precisely the Wilson factor. ∎*

**Theorem F8 (the even-n family — M ≥ 3 infinitely often).** *For every
even n ≥ 4 and every prime p | n! − 1: p ≥ n + 3 (no exceptions: n + 2 is
even > 2, never prime) and*

$$M(p) \;\ge\; 3 \qquad \text{(the value 1 at the three distinct indices } 1,\ n,\ p-2).$$

*Consequently the set {p prime : M(p) ≥ 3} — equivalently (structure law),
the set of primes carrying k = 2 systems — is infinite.*

*Proof.* Lemma FF with n even: the exception p = n + 2 is impossible (even
> 2), so p ≥ n + 3, i.e. 1 < n ≤ p − 3 < p − 2. The three hits of 1:
v_1 = 1, v_n = 1 (p | n! − 1), v_{p−2} = 1 (Wilson) — distinct indices.
Infinitude: for each even n ≥ 4 pick any prime divisor pₙ of n! − 1 (n! − 1
≥ 23 > 1); then pₙ ≥ n + 3. If the set S = {p : M(p) ≥ 3} were finite
with maximum P, choose even n > P − 3: pₙ ≥ n + 3 > P contradicts pₙ ∈ S.
(The infinitude mechanism is Schur's classical argument for n! ± 1; the
multiplicity content is the lane's.) ∎ **Theorem F8**

**Theorem F9 (the odd-n family — M ≥ 4 infinitely often).** *Let n ≥ 5 be
odd with n + 2 composite (e.g. every n ≡ 1 (mod 6), n ≥ 7). Then:*

1. *every prime p | n! − 1 satisfies p ≥ n + 3 (Lemma FF: n + 1 even >
   2, n + 2 composite — both exceptions vanish);*
2. *every such p with p ≠ 2n + 1 has M(p) ≥ 4 — the value 1 at the four
   distinct indices 1, n, p−1−n, p−2;*
3. *at least one prime factor p ≠ 2n+1 always exists (n! − 1 ≢ (2n+1)^a:
   reduce mod n: n! − 1 ≡ −1 while (2n+1)^a ≡ 1 — contradiction for
   n ≥ 3);*
4. *the set {p prime : M(p) ≥ 4} — the primes carrying k = 3 systems — is
   infinite.*

*Proof.* (1) is Lemma FF with both exception slots closed by parity. (2):
v_1 = 1, v_n = 1, v_{p−2} = 1 (as in F8), and for the fourth index:
p−1−n is odd (mirror preserves parity), lies in [2, p−2], and by the
odd-inversion law (L1/Theorem F2) v_{p−1−n} = v_n⁻¹ = 1. Distinctness:
1 < n (n ≥ 5); n ≤ p−3 < p−2; p−1−n ∉ {1, n, p−2} ⟺ p ∉ {n+2,
2n+1} — p ≥ n+3 kills n+2, and p = 2n+1 is excluded by hypothesis (it is
the midpoint case: n = (p−1)/2, where the mirror collapses onto n itself
and only three hits remain). (3): if the only prime factor were 2n+1 then
n! − 1 = (2n+1)^a; mod n, LHS ≡ −1, RHS ≡ 1 (as 2n+1 ≡ 1), and n ≥ 3
separates ±1 — contradiction; hence some prime factor ≠ 2n+1 exists, with M
≥ 4 by (2). (4): for each odd n ≡ 1 (6), n ≥ 7, Lemma FF + (3) yield a
prime p ≥ n+3 with M(p) ≥ 4. If {p : M(p) ≥ 4} had maximum P, take odd
n ≡ 1 (6) with n > P: every prime factor of n! − 1 exceeds n + 2 > P − 3,
and one of them (≠ 2n+1) carries M ≥ 4 — larger than P. Contradiction. ∎
**Theorem F9**

**Theorem F10 (the −1 dual family).** *Let n ≥ 5 be odd. Every prime
divisor p of n! + 1 satisfies p ≥ n + 3, and every such p ≠ 2n + 1
carries M(p) ≥ 3 via the value −1 at the three distinct indices n,
p−1−n, p−1. (Infinitude is not claimed: the pure-power collapse
n! + 1 = (2n+1)^a is not excluded by the mod-n trick — and it happens:
5! + 1 = 121 = 11².)*

*Proof.* p ≤ n ⟹ n! ≡ 0 ⟹ n! + 1 ≡ 1 ≢ 0. p = n + 1: even > 2. p = n +
2: if composite, not prime; if prime, n = p − 2 and n! ≡ 1 (Wilson, F1) so
n! + 1 ≡ 2 ≢ 0 (mod p). Hence p ≥ n + 3. Then v_n = −1; by the
odd-inversion law v_{p−1−n} = v_n⁻¹ = −1; v_{p−1} = −1 (Wilson). The
indices n, p−1−n, p−1 are distinct iff p ≠ 2n+1 (midpoint) — for p =
2n+1 only the pair {n, p−1} survives: **the midpoint degenerate**
(the battery exhibits it: 5! + 1 = 11² with 11 = 2·5 + 1 — the −1 class of
11 is exactly {5, 10}; 9! + 1 = 19·71·269 with 19 = 2·9 + 1 — the −1 class
of 19 is exactly {9, 18}, and M(19) = 2). ∎*

**The structural join (the new infinite case law).** By the structure law
(COMPLETE_PROOF.md Theorem 1):

> **Corollary F9.1.** *2-systems of consecutive unit intervals exist on
> infinitely many primes (Theorem F8). 3-systems exist on infinitely many
> primes (Theorem F9). These are the first infinite-scope unconditional
> theorems on #1056: the per-k witness statements (k = 2: p = 11; k = 3:
> p = 17, …, k = 13: p = 2374649) are all finite; the families above are
> infinite. The smallest witnesses are family instances: 17 = a factor of
> 5! − 1 (odd-n family: the four hits {1, 5, 11, 15} of the k = 3 witness
> are exactly the structural four); 71 = 7! + 1 (dual family: the −1 class
> {7, 63, 70} of the k = 6 witness is exactly the structural three plus
> force-pairs).*

**Machine instances (battery T5).** Even n: 4 → 23 (M = 5); 6 → 719
(M = 4); 8 → 23, 1753; 10 → 29, 125131; 12 → 479001599; 16 → 3041,
6880233439; 18 → 59, 226663, 478749547; 20 → 124769, 19499250680671 —
every factor ≥ n+3 ✓, every factor satisfies n! ≡ 1 (mod p) ✓. Odd n ≡ 1
(6): 7 → 5039 (M = 7; 1-hits {1, 7, 2519, 5031, 5037} ⊇ structural {1, 7,
5031, 5037}); 13 → 1733 (M = 8), 3593203; 19 → 653 (M = 4 — the 1-hits
are *exactly* {1, 19, 633, 651}, the structural four), 2383907, 78143369;
25 → 149 (M = 5), 907 (M = 6), 114776274341482621993. Dual family: 7 → 71;
9 → 71, 269 (−1 hits {9, 259, 268} — exactly the structural three);
13 → 83 (−1 hits {13, 69, 82} ⊇ structural {13, 69, 82}), 75024347.

### 3.6 Why the constructive ladder stops at four hits

The structural hits of the families are exactly {1, n, p−1−n, p−2} (value 1;
odd n) or {1, n, p−2} (even n) or {n, p−1−n, p−1} (value −1; dual). A
fifth hit requires a second *interior* solution of j! ≡ ±1 — i.e. a prime p
dividing two different n! ± 1 — which is precisely the open core (the
multiplicity phenomenon itself): no construction in the families forces it.
The next rungs (M ≥ 5 infinitely often, …, sup M = ∞) are the problem's
open ladder (§4).

## §4. THE HONEST SCOPE (the unboundedness corollary is NOT derivable)

**The target was:** M(p) ≥ f(p) for every prime p with f unbounded — which
would close the problem's core unconditionally. **The outcome:**

1. **The universal floor is exactly 2** (Theorem F1, sharp at {5,7,13,19,37}
   — the only M=2 primes of the certified (0, 2·10⁵] band; the f13 band
   (10⁶, 4.7·10⁶] has min M = 8). Any universal f(p) ≥ 3 (even beyond a
   banked bound) requires distribution results for j! mod p (the chain is
   ~63%-injective, §3.4) — no such results exist: this is the open
   equidistribution layer. The **banked finite fact** — every prime in
   [41, 2·10⁵] has M ≥ 3, and every prime in (10⁶, 4.7·10⁶] has M ≥ 8 —
   is certified census data, not a theorem; we record the natural
   **conjecture** (min-M → ∞) as banked-evidence-only.
2. **The pigeonhole is capped at 2** (Theorem F7 + measurement): the
   distinct-value route cannot exceed the floor.
3. **What is proved infinite:** M ≥ 3 infinitely often (F8), M ≥ 4
   infinitely often (F9) — the k = 2 and k = 3 system classes are infinite.
   The constructive ladder stops at 4 (§3.6): a fifth structural hit has no
   forcing mechanism.
4. **Open (the problem's core):** k-systems for arbitrarily large k —
   sup M = ∞. Frontier: k = 13 (p₁₃ = 2374649, M = 14); no M ≥ 15 below
   4.7·10⁶ (certified); the growth law predicts the first M ≥ 15 near
   1.0·10⁷ (FRONTIER13 §5).

The floor law + the two infinite families are this round's unconditional
yield; the unboundedness corollary remains open, honestly scoped.

## §5. THE VERIFICATION LOG (this session, all commands re-run)

| # | Check | Method | Result |
|---|---|---|---|
| 1 | `python3 battery1056u.py` (→ `battery1056u_output.txt`) | dual-method battery: direct chains (47 primes: floor exhibits, spread, all 16 banked witnesses k=2..13 incl. 2374649/3408707/3951503, U-family primes) ∥ the proved laws (T1 floor + Wilson pair; T2 census agreement for primes ≤ 2·10⁵ + banked-witness M agreement 16/16 + structural hit sets; T3 force-pair identity for all j, L1, L2, both census identities, midpoint, parity, sum law — on every prime incl. the giants; T4 pigeonhole; T5 the three families with full factorizations and direct chains; T6 sharpness + census cross-check) | **BATTERY1056U_ALL_GREEN — 686 checks, 0 red, wall 46.2 s** (< 120 s law) |
| 2 | census greps (independent) | M = 2 lines of census1056.txt; min-M ladder; f13 band extremes | M = 2 exactly at {5,7,13,19,37}; min-M firsts {2:5, 3:11, 4:17, 5:23, 6:109, 7:71, 8:673, 9:599, 10:3011, 11:27901, 12:52163}; f13 band min M = 8 (first 1000033), M = 14 exactly at {2374649, 3408707, 3951503} — matches the lane's banked records |
| 3 | pre-flight law verification (scratch) | laws on 17 primes incl. 52163/109379/111641 | all class laws GREEN; C/(p−1) → 0.632 |

**Artifacts banked (this round):** `battery1056u.py`,
`battery1056u_output.txt`, `COMPLETE_PROOF_UNBOUNDED.md` (this file),
`STATUS.md`, the SUBMISSION.md strike. Prior-round artifacts (census files,
witness batteries, Lean kernels) unchanged and reused as banked evidence.

**Adversarial audit notes (this round):**
- *Parity of the mirror:* the force-pair mirror j ↦ p−1−j preserves index
  parity (p−1 even) — the L1/L2 laws are parity-split, not
  value-inversion-split; the battery verifies both laws on every prime.
- *p ∈ {2, 3}:* degenerate (anchor coincidences); all class-census theorems
  stated for p ≥ 5; the floor law stated for all primes with the boundary
  M(2) = M(3) = 1 certified.
- *The 2n+1 collapse:* the odd-n family loses its fourth hit exactly at
  p = 2n+1 (midpoint self-mirror); the mod-n kill (−1 ≢ 1) proves the
  pure-power case never exhausts n! − 1 — verified in battery T5(iii)-(iv)
  including the live degenerates 11 and 19.
- *The dual family's infinitude is deliberately NOT claimed* (the
  (2n+1)^a obstruction is real: 5!+1 = 11²) — instances only, honestly
  labeled.

**Scope honesty.** Proven here: F1–F10 — the universal collision-floor law
(sharp), the class-census laws (L1/L2, census identities, midpoint, parity,
sum), the reflection/mirror laws, the pigeonhole identity with the measured
cap, and the two infinite-family theorems (k=2-systems and k=3-systems
exist on infinitely many primes — the first infinite-scope unconditional
theorems of the campaign on #1056). **Not proven: any unbounded universal
floor; M ≥ 5 infinitely often; the problem's core (arbitrarily large k).**
The engine never stops; it never lies. In English, always.
