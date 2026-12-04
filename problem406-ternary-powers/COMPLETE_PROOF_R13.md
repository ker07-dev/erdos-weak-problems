# COMPLETE_PROOF — LANE-406-SUSTAIN (R13-A): THE UNIVERSAL CAP-LAW FRONT

**Erdős Problem #406 — the ternary digits of the powers of four.**
Session R13-A. Author: Berserker sub-agent (MATHS v2.0 / prove-that-shit engine).
Everything below is stated with explicit universal quantifiers and proved in full.
The honest scope is stated at the end and nowhere dressed up.

---

## 0. THE PROBLEM, RESTATED VERBATIM (the task's own words)

> "TARGET: Erdős #406 (Boss's own anchor front). Problem essence: prove that for
> every K ≥ 1, the ternary (base-3) expansion of 4^K contains NO digit 2
> (equivalently: digit3(4^K) p ≠ 2 for all positions p). This is the
> HFTAIL/CantorianPower hypothesis: `CantorianPower K := ∀ p ≥ 1,
> digit3 (4^K) p ≠ 2`; the act ⟺ ¬∃K ≥ 8 CantorianPower K."

Clarification of the target's two faces (they are one object):

* **The hypothesis** `CantorianPower K` says 4^K is a *0/1-ternary* number
  (all ternary digits in {0,1}).
* **The act** — the mission's kill — is `¬∃ K ≥ 8, CantorianPower K`: every
  4^K with K ≥ 8 DOES contain a ternary digit 2 at some position p ≥ 1.
* The public form of Erdős #406: *does 2^n contain the digit 2 in its ternary
  expansion for every n ≥ 9?* The odd exponents are unconditionally dead
  (Theorem 1 below), so the public form and the act-form are the same problem
  on 4^K = 2^{2K}.

**Known machine landscape (banked, this campaign):** the 0/1-ternary powers
of two below 2^500 are exactly {1, 4, 256} = {4^0, 4^1, 4^4} (Kernel 38's
census, run 42912135608; re-verified dual-method in battery_406u2.py §T1 —
**labeled finite evidence, not a claim of this document**).

### 0.1 Definitions

* `digit3(n, p) := (n / 3^p) mod 3` — the p-th ternary digit, position 0 =
  least significant.
* `noTernaryTwo(n)` : all ternary digits of n lie in {0, 1}.
* `CantorianPower K :⟺ ∀ p ≥ 1, digit3(4^K, p) ≠ 2`. (Position 0 is always
  1: 4 ≡ 1 (mod 3), so 4^K ≡ 1 (mod 3) — the p ≥ 1 bound is harmless.)
* **The act** : `¬∃ K ≥ 8, CantorianPower K`.
* For K ≥ 1 write **K = 3^σ · u with σ = v₃(K) ≥ 0 and 3 ∤ u** — the
  *three-free core* u and its depth σ.
* For a finite S ⊆ ℕ: `N(S) := Σ_{i∈S} 3^i`; `M_k(S) := Σ_{i∈S} C(i,k)`
  (binomial moments); `c_s := (4^{3^s} − 1)/3^{s+1}` (the tower coefficient).

---

## PART I — THE 3-ADIC FRONT (the digit structure of 4^K at its low positions)

### Theorem 1 (MOD-3 PARITY LAW — the odd-exponent extinction). 
**For every odd n ≥ 1: digit3(2^n, 0) = 2. Consequently, no power 2^n with
n odd is 0/1-ternary, and every 0/1-ternary power of two has the form 4^K.**

*Proof.* digit3(N, 0) = N mod 3. Since 2 ≡ −1 (mod 3), for odd n:
2^n ≡ (−1)^n = −1 ≡ 2 (mod 3). Hence the least significant ternary digit of
2^n is 2. The last sentence is immediate. ∎

### Theorem 2 (THE LTE FRONT LAW — universal, unconditional). 
**For every σ ≥ 0 and every m ≥ 0:**
$$4^{\,3^{\sigma}\,m} \;\equiv\; 1 + 3^{\sigma+1}\,m \pmod{3^{\sigma+2}}.$$

*Proof.* Induction on σ.

**Base σ = 0:** the binomial expansion of (1+3)^m gives
4^m = Σ_{j=0}^{m} C(m,j) 3^j = 1 + 3m + Σ_{j≥2} C(m,j) 3^j, and every term
with j ≥ 2 is divisible by 9 = 3^{0+2}. Hence 4^m ≡ 1 + 3m (mod 9).

**Step σ → σ+1:** assume 4^{3^σ m} = 1 + 3^{σ+1}m + 3^{σ+2}q for some
integer q (this is the induction hypothesis as an exact identity). Put
x := 3^{σ+1}m + 3^{σ+2}q = 3^{σ+1}(m + 3q). Then
4^{3^{σ+1} m} = (4^{3^σ m})^{3} = (1+x)^3 = 1 + 3x + 3x² + x³, and:

* 3x = 3^{σ+2}m + 3^{σ+3}q ≡ 3^{σ+2}m (mod 3^{σ+3});
* 3x² = 3^{2σ+3}(m+3q)², and 2σ+3 ≥ σ+3 (as σ ≥ 0), so 3x² ≡ 0 (mod 3^{σ+3});
* x³ = 3^{3σ+3}(m+3q)³, and 3σ+3 ≥ σ+3, so x³ ≡ 0 (mod 3^{σ+3}).

Hence 4^{3^{σ+1} m} ≡ 1 + 3^{σ+2} m (mod 3^{σ+3}). ∎

### Corollary 2.1 (THE ZERO-BAND AND FRONT DIGIT — universal). 
**For every K ≥ 1, writing K = 3^σ·u with 3 ∤ u:**
* **(zero band)** digit3(4^K, p) = 0 for all 1 ≤ p ≤ σ;
* **(front digit)** digit3(4^K, σ+1) = u mod 3 ∈ {1, 2}.

*Proof.* By Theorem 2 (with m = u), 4^K ≡ 1 + 3^{σ+1}u (mod 3^{σ+2}). Then
4^K − 1 ≡ 3^{σ+1}u (mod 3^{σ+2}); so v₃(4^K − 1) ≥ σ+1, i.e. 4^K ≡ 1
(mod 3^{σ+1}) — which says precisely that the ternary digits at positions
1, …, σ are 0 (position 0 is 1). Dividing, (4^K − 1)/3^{σ+1} ≡ u (mod 3),
which is the digit at position σ+1. ∎

### Theorem 3 (THE FRONT KILL — universal, unconditional). 
**For every K ≥ 1 whose three-free core satisfies u ≡ 2 (mod 3):**
$$\text{digit3}\bigl(4^K,\; v_3(K)+1\bigr) = 2,$$
**so 4^K is not Cantorian.**

*Proof.* Immediate from Corollary 2.1: with σ = v₃(K), the digit at σ+1
equals u mod 3 = 2, a position ≥ 1. ∎

### Theorem 4 (THE SURVIVOR REDUCTION — the composition). 
**The act (¬∃ K ≥ 8 CantorianPower K) is equivalent to:**
**every K ≥ 8 whose three-free core satisfies u ≡ 1 (mod 3) has a ternary
digit 2 somewhere in 4^K.**

*Proof.* (⇐) Suppose the act fails: some CantorianPower K ≥ 8 exists, with
core u. By Theorem 3, u ≢ 2 (mod 3) (else 4^K would carry a 2-trit at
position v₃(K)+1 ≥ 1, contradicting CantorianPower); and 3 ∤ u by
definition of the core. Hence u ≡ 1 (mod 3). (⇒) Trivial: if every
u ≡ 1 (mod 3) exponent is killed, then by Theorem 3 every K ≥ 8 is killed. ∎

**The residual, named:** the *survivor lattice*
L = {K ≥ 8 : K = 3^σ·u, 3 ∤ u, u ≡ 1 (mod 3)}.
The act ⟺ every K ∈ L fires (owns a 2-trit). Everything outside L is
unconditionally dead by Theorem 3 — **this is the exact, fully proven frontier
of the problem in its exponent-side shape.**

---

## PART II — THE DYADIC SIDE (the moment lattice of a 0/1-ternary value)

### Theorem 5 (THE BINOMIAL RESOLUTION — S097's law, full proof). 
**For every i ≥ 0: 3^i = Σ_{k=0}^{i} C(i,k) 2^k.**

*Proof.* Binomial theorem on 3 = 2 + 1. ∎

### Theorem 6 (THE MOMENT TOWER — universal). 
**For every finite S ⊆ ℕ and every depth t ≥ 1:**
$$\Bigl(\sum_{i\in S} 3^i\Bigr) \;\equiv\; \sum_{i\in S}\,\sum_{k<t} \binom{i}{k}2^k \pmod{2^{t}}.$$
**A 0/1-ternary value mod 2^t IS its truncated binomial-moment sum.**

*Proof.* For each i ∈ S, Theorem 5 gives
3^i − Σ_{k<t}C(i,k)2^k = Σ_{k ≥ t}C(i,k)2^k, divisible by 2^t. Sum over
i ∈ S. ∎

### Theorem 7 (THE RIDER PINS — universal). 
**If 4^K is Cantorian with position set S (the set of positions carrying
digit 1, so Σ_{i∈S}3^i = 4^K = 2^{2K}), then for EVERY depth t with
1 ≤ t ≤ 2K:**
$$\sum_{i\in S}\,\sum_{k<t} \binom{i}{k}2^{k} \;\equiv\; 0 \pmod{2^{t}}.$$

*Proof.* t ≤ 2K gives 2^t | 2^{2K} = N(S); by Theorem 6, N(S) mod 2^t equals
the truncated moment sum mod 2^t. ∎

**The census rungs (the first four pins, unfolded):** for a Cantorian 4^K,
with m = |S|, Σ₁ = Σ_{i∈S} i, Σ₂ = Σ_{i∈S} C(i,2), Σ₃ = Σ_{i∈S} C(i,3):

| rung | the congruence (t) | applies when |
|---|---|---|
| t = 1 | m ≡ 0 (mod 2) | K ≥ 1 |
| t = 2 | m + 2Σ₁ ≡ 0 (mod 4) | K ≥ 1 |
| t = 3 | m + 2Σ₁ + 4Σ₂ ≡ 0 (mod 8) | K ≥ 2 |
| t = 4 | m + 2Σ₁ + 4Σ₂ + 8Σ₃ ≡ 0 (mod 16) | K ≥ 2 |

*Proof of the table.* The truncated moment sum at t = 1 is Σ_{i∈S}1 = m;
at t = 2 it is Σ_{i∈S}(1 + 2i) = m + 2Σ₁; at t = 3 it adds 4Σ_{i∈S}C(i,2);
at t = 4 it adds 8ΣC(i,3). Apply Theorem 7. The depth bound t ≤ 2K needs
2^t | 4^K, i.e. t ≤ 2K. ∎

### Theorem 8 (ANTI-CASCADE KILL — universal). 
**For every finite S ⊆ ℕ and every depth t ≥ 1: if the truncated moment sum
misses the congruence, i.e. Σ_{i∈S}Σ_{k<t}C(i,k)2^k ≢ 0 (mod 2^t), then**
$$v_2\Bigl(\sum_{i\in S}3^i\Bigr) < t.$$

*Proof.* By Theorem 6, v₂(N(S)) < t ⟺ N(S) ≢ 0 (mod 2^t) ⟺ the truncated
moment sum is ≢ 0 (mod 2^t). ∎

*(This is the machine-checkable kill family: a "census miss" at rung t pins
the 2-adic valuation strictly below t. For a Cantorian 4^K the valuation is
exactly 2K — so every rung t ≤ 2K is a necessary condition; the CAP question
lives entirely here.)*

---

## PART III — THE PERIOD LAW AND THE OCCUPANCY LADDER (the rungs as census)

### Theorem 9 (THE PERIOD LAW — universal, with exactness). 
**For every j ≥ 1:**
$$3^{2^{j}} = 1 + 2^{j+2}\cdot(\text{odd integer}).$$
**In particular 3^{2^j} ≡ 1 (mod 2^{j+2}) and 3^{2^j} ≢ 1 (mod 2^{j+3}).**
**Equivalently, for every t ≥ 3 the sequence p ↦ 3^p (mod 2^t) is periodic
with period 2^{t−2}: for all p ≥ 0, 3^{p + 2^{t−2}} ≡ 3^p (mod 2^t).**

*Proof.* Induction on j. **Base j = 1:** 3² = 9 = 1 + 8·1 = 1 + 2^{1+2}·odd.
**Step:** suppose 3^{2^j} = 1 + 2^{j+2}c with c odd. Then
3^{2^{j+1}} = (3^{2^j})² = (1 + 2^{j+2}c)² = 1 + 2^{j+3}c + 2^{2j+4}c²
= 1 + 2^{j+3}(c + 2^{j+1}c²), and c + 2^{j+1}c² is odd (odd + even).
The congruence and non-congruence statements follow at once. For the
periodicity: 3^{p+2^{t−2}} = 3^p · 3^{2^{t−2}} ≡ 3^p (mod 2^t) by the j =
t−2 case (valid since t ≥ 3 ⟹ t−2 ≥ 1). ∎

### Theorem 10 (THE OCCUPANCY LADDER — universal). 
**Suppose 4^K is Cantorian with position set S, and let t satisfy
3 ≤ t ≤ 2K. Define the occupancy vector n_r := |{i ∈ S : i ≡ r (mod 2^{t−2})}|
for r = 0, …, 2^{t−2}−1. Then**
$$\sum_{r=0}^{2^{t-2}-1} n_r\,3^{r} \;\equiv\; 0 \pmod{2^{t}}.$$
**In particular (t = 3, period 2): the MOD-8 BUDGET LAW — with E := #even
positions in S and O := #odd positions, E + 3O ≡ 0 (mod 8) whenever K ≥ 2;
and (t = 4, period 4): n₀ + 3n₁ + 9n₂ + 11n₃ ≡ 0 (mod 16) whenever K ≥ 2.**

*Proof.* 2^t | N(S) = Σ_{i∈S}3^i (t ≤ 2K). By Theorem 9, 3^{i} ≡ 3^{i mod
2^{t−2}} (mod 2^t); collecting terms by residue class gives the displayed
congruence. The mod-8 case: 3^p mod 8 is 1 (p even), 3 (p odd), so N(S) ≡
E + 3O (mod 8); K ≥ 2 ⟹ 8 | 4^K. The mod-16 case: 3^p mod 16 cycles with
period 4 through 1, 3, 9, 11. ∎

*(The ladder is the rung system of Part II compressed by periodicity: at every
depth t ≤ 2K the Cantorian hypothesis forces one explicit linear congruence
mod 2^t on the occupancy counts of the position classes. The three known
riders satisfy every rung — verified dual-method in battery_406u2.py §T9:
4 = 3+1 gives E+3O = 4 (K = 1 is below the law's K ≥ 2 premise, as v₂(4) = 2
< 3); 256 = 3^5+3^2+3+1 gives E+3O = 8 ≡ 0 (mod 8), t = 4 sum 16 ≡ 0
(mod 16), t = 5 sum 32 ≡ 0 (mod 32).)*

---

## PART IV — THE SECOND AND THIRD FRONT (the depth-pinned digit laws)

### Theorem 11 (TOWER COEFFICIENTS — universal). 
**For every s ≥ 0, c_s = (4^{3^s}−1)/3^{s+1} is an integer, c_s ≡ 1 (mod 3),
and the cubic recursion holds:**
$$c_{s+1} \;=\; c_s + 3^{s+1}c_s^{2} + 3^{2s+1}c_s^{3},$$
**whence c_{s+1} ≡ c_s (mod 3^{s+1}) (THE TOWER STABILITY LAW). In
particular c₀ = 1, c₁ = 7, c₂ = 9709, and c_s ≡ 7 (mod 9) for all s ≥ 1,
c_s ≡ 16 (mod 27) for all s ≥ 2.**

*Proof.* c_s is an integer with c_s ≡ u mod 3 = 1 (mod 3) by Theorem 2 with
m = 1 (the s-depth instance: 4^{3^s} ≡ 1 + 3^{s+1} (mod 3^{s+2})). For the
recursion: 4^{3^{s+1}} = (4^{3^s})³ = (1 + 3^{s+1}c_s)³, so
4^{3^{s+1}} − 1 = 3^{s+2}c_s + 3^{2s+3}c_s² + 3^{3s+3}c_s³; dividing by
3^{s+2} gives c_{s+1} = c_s + 3^{s+1}c_s² + 3^{2s+1}c_s³. The two error
terms are multiples of 3^{s+1} (2s+1 ≥ s+1 as s ≥ 0), giving the stability.
c₀ = (4−1)/3 = 1; c₁ = (64−1)/9 = 7; c₂ = (4⁹−1)/27 = 9709. Stability gives
c_s ≡ c₁ = 7 (mod 9) for s ≥ 1 (each step from s ≥ 1 changes c by a multiple
of 3^{s+1} ≥ 9), and c_s ≡ c₂ = 9709 ≡ 16 (mod 27) for s ≥ 2. ∎

### Theorem 12 (SECOND-ORDER FRONT LAW — universal). 
**For every σ ≥ 1 and every u ≥ 1:**
$$4^{3^{\sigma}u} \;\equiv\; 1 + 3^{\sigma+1}\,(u\,c_{\sigma}) \pmod{3^{\sigma+3}},$$
**so the two front digits are digit3(4^{3^σ u}, σ+1) = (u c_σ) mod 3 and
digit3(4^{3^σ u}, σ+2) = ⌊(u c_σ mod 9)/3⌋.**

*Proof.* 4^{3^σ u} = (1 + 3^{σ+1}c_σ)^u = 1 + u·3^{σ+1}c_σ +
C(u,2)·3^{2σ+2}c_σ² + Σ_{j≥3}C(u,j)3^{jσ+j}c_σ^j. The j = 2 exponent
2σ+2 ≥ σ+3 holds iff σ ≥ 1; every j ≥ 3 exponent j(σ+1) ≥ 3σ+3 ≥ σ+3.
So mod 3^{σ+3} only the linear term survives. The digit read-off: write
u c_σ ≡ r + 3s (mod 9) with r ∈ {0,1,2}, s ∈ {0,1,2}; then
1 + 3^{σ+1}(uc_σ) ≡ 1 + 3^{σ+1}(r + 3s) (mod 3^{σ+3}), whose ternary digits
at σ+1, σ+2 are r, s. ∎

### Theorem 13 (THIRD-ORDER FRONT LAW — universal). 
**For every σ ≥ 2 and every u ≥ 1:**
$$4^{3^{\sigma}u} \;\equiv\; 1 + 3^{\sigma+1}(u\,c_{\sigma}) \pmod{3^{\sigma+4}},$$
**so the three front digits at σ+1, σ+2, σ+3 are the base-3 digits of
(u c_σ mod 27).**

*Proof.* As in Theorem 12, but now the j = 2 exponent 2σ+2 ≥ σ+4 holds iff
σ ≥ 2, and j ≥ 3 exponents satisfy 3σ+3 ≥ σ+4 iff σ ≥ 1. ∎

### Theorem 14 (THE FRONT LADDER KILLS — universal, unconditional). 
**Every K = 3^σ·u with 3 ∤ u in any of the following classes is dead
(4^K contains a trit 2, so K is not Cantorian):**
* **(first front)** u ≡ 2 (mod 3), any σ ≥ 0 — dies at position σ+1
  (Theorem 3);
* **(second front)** u ≡ 1 (mod 9) and σ ≥ 1 — dies at position σ+2;
* **(third front)** u ≡ 13 (mod 27) and σ ≥ 2 — dies at position σ+3.

**Consequently the survivor lattice refines to: for σ = 1, cores
u ≡ 4, 7 (mod 9); for σ ≥ 2, cores u ∈ {4, 7, 16, 22, 25} (mod 27).**

*Proof.* Second front: u ≡ 1 (mod 9) and c_σ ≡ 7 (mod 9) give u c_σ ≡ 7
(mod 9); Theorem 12 reads digit σ+2 = ⌊7/3⌋ = 2. Third front: u ≡ 13
(mod 27) and c_σ ≡ 16 (mod 27) give u c_σ ≡ 208 ≡ 19 (mod 27); 19 = 1 +
0·3 + 2·9 in base 3, so Theorem 13 reads digit σ+3 = 2. The refinement
counts the residue classes u ≡ 1 (mod 3) (nine classes mod 27), removes
{1, 10, 19} (= u ≡ 1 mod 9) and {13}. ∎

*(Verified exhaustively in battery_406u2.py §T4–§T5. This ladder is the
elementary, fully-proven face of the campaign's GST survivor-tree machinery —
the arsenal's green engines `GSTTheAct.front_law`, `GSTTowerFire`, and the
S095/S096 rider-class collapse carry the same content in Lean, with the
six-head/three-head spectrum matching {u ≡ 1 mod 3} → heads {1,4,7}.)*

---

## PART V — SHAPE LAWS (the size and window of a Cantorian rider)

### Theorem 15 (TOP-DIGIT WINDOW — universal). 
**Suppose 4^K is Cantorian with position set S, i_max := max S. Then:**
$$3^{i_{\max}} \;\le\; 2^{2K} \;\le\; \frac{3^{i_{\max}+1} - 1}{2},$$
**equivalently 2^{2K+1} + 1 ≤ 3^{i_max+1} and 3^{i_max} ≤ 2^{2K}. Moreover
|S| ≤ i_max + 1. Since log₃ 2 < 1, the window [⌈log₃(2^{2K+1}+1)⌉ − 1,
⌊2K log₃ 2⌋] for i_max has width at most 1.**

*Proof.* 3^{i_max} is one term of the sum N(S) = 2^{2K}, and all terms are
positive: 3^{i_max} ≤ N(S). Upper bound: every element of S is ≤ i_max, so
N(S) ≤ Σ_{i=0}^{i_max} 3^i = (3^{i_max+1} − 1)/2 (geometric series; equality
iff S = {0,…,i_max}). The window: combine the two displayed inequalities.
Width: the interval [log₃(2^{2K+1}+1) − 1, 2K log₃ 2] has length
< 1 + log₃ 2 − log₃(2^{2K}) + ... — directly: (2K+1)log₃2 − 2K log₃ 2 =
log₃ 2 < 1, and the two integer endpoints differ by at most 1. |S| ≤ i_max+1
since S ⊆ {0,…,i_max}. ∎

---

## PART VI — THE CAP-COMPOSITION (the named residual, stated honestly)

### Theorem 16 (CAP-COMPOSITION — conditional on the named open input
CAP(185); every other input is proven or banked). 
**Assume the cap law CAP(185): every 0/1-ternary ("primitive Cantor")
number n satisfies v₂(n) ≤ ternaryLog₃(n) + 185. Assume the banked census:
the 0/1-ternary powers of two below 2^500 are exactly {1, 4, 256}. Then the
act holds: no K ≥ 8 is Cantorian.**

*Proof.* Suppose CantorianPower K, K ≥ 8. Then n = 4^K is 0/1-ternary with
v₂(n) = 2K, and by Theorem 15, ternaryLog₃(n) = i_max ≤ 2K·log₃ 2. The
certificate 2^84 < 3^53 (verified in battery §T12) gives log₃ 2 < 53/84. So
2K ≤ i_max + 185 ≤ 2K·(53/84) + 185, hence (31/84)·2K ≤ 185, i.e.
62K ≤ 15540, K ≤ 250. Then 2K ≤ 500, so 4^K = 2^{2K} lies below 2^500,
and the census forces 4^K ∈ {1, 4, 256} — i.e. K ∈ {0, 1, 4} — contradicting
K ≥ 8. ∎

**Honest status of Theorem 16:** CAP(185) is an open statement (the
anti-concentration wall; in the minted moment-lattice language of Theorems
6–8 it is exactly the assertion that the rider-pin congruence system is
unsatisfiable at depth t = M + 186 for every S ⊆ [0, M)). Theorem 16 is
therefore a reduction, not a kill: it is recorded here because the task's
success contract names this composition shape ("∀ K ≥ K0 combined with the
banked census closes ALL K") — and the composition boundary is exactly
K0 = 251: **any universal kill of the exponents K ≥ 251, composed with the
census below 2^500, closes every K.** The frontier is precisely that
statement, and it remains open.

---

## PART VII — THE HONEST SCOPE (the law that never dresses a partial)

**Proven in this document, universal and unconditional (no hypotheses, no
finite windows as claims, no unproven constants):**

1. Theorem 1 — every odd power of two is dead at position 0.
2. Theorem 2 / Corollary 2.1 — the LTE front law: the exact congruence
   4^{3^σ m} ≡ 1 + 3^{σ+1}m (mod 3^{σ+2}) for all σ, m; the zero band and
   the front digit.
3. Theorem 3 — the front kill: every exponent with core ≡ 2 (mod 3) is dead.
4. Theorem 4 — the survivor reduction: the act ⟺ the u ≡ 1 (mod 3) lattice
   dies.
5. Theorems 5–8 — the binomial resolution, the moment tower, the rider pins,
   the anti-cascade kills (S097's cascade theory, here with complete
   mathematical proofs).
6. Theorems 9–10 — the period law (with exactness) and the occupancy ladder,
   including the mod-8 budget law E + 3O ≡ 0 (mod 8).
7. Theorems 11–14 — the tower coefficients, the second- and third-order
   front laws, and the front-ladder kills (the survivor lattice refines to
   u ∈ {4,7} (mod 9) at σ = 1 and u ∈ {4,7,16,22,25} (mod 27) at σ ≥ 2).
8. Theorem 15 — the top-digit window.

**NOT proven (the honest remainder):**

* **The act itself** — ∀K ≥ 8: 4^K has a trit 2. This is Erdős #406, open.
  This document does not claim it.
* **CAP(185)** — the moment-lattice sustainability bound (anti-concentration
  wall). The act, in the minted lattice language, is the unsatisfiability of
  the rider-pin system at the deep rungs; the three known riders
  (K = 0, 1, 4) satisfy every rung they owe (t ≤ 2K), so no finite prefix of
  the ladder alone can close the kill — the interaction across depths is the
  open content.
* **The survivor-lattice termination** (the rows past the three fronts — the
  arsenal's ForcedInfinity/treeBad machinery measures this lattice
  empirically; its universal termination is open).

**The next machine shape (for the following round):** the residual is one
statement — *every K ≥ 8 with core u ≡ 1 (mod 3) fires* — and it has two
already-minted equivalent faces: the depth-ladder of Theorems 12–14 (3-adic
side) and the moment-lattice of Theorems 6–8 (2-adic side). Both faces are
machine-checked in battery_406u2.py (12 sections, dual-method, ALL GREEN).

---

## APPENDIX — THE BANKED CENSUS (labeled finite evidence)

Powers of two 2^n, n = 0..499, checked by two independent methods (full
ternary-string scan; digit-by-digit modular exponentiation): the 0/1-ternary
ones are exactly {1, 4, 256} = 2^0, 2^2, 2^8. First banked as Kernel 38's
census (run 42912135608). Re-verified in this lane (battery_406u2.py §T1).
**This is finite supporting evidence only; it enters the universal claims
nowhere except Theorem 16's explicitly conditional composition.**
