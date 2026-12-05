# WALL ATTACK 2-j — ERDŐS #306 — LANE 306-F2 — S106 — TASK 2-j-MIN

Lane: /home/z/my-project/TO-PUBLISH/LAX/lane-306-F2/
Standard (BOSS's law, unchanged): a proof is UNIVERSAL UNCONDITIONAL iff valid for ALL
parameters, NO finite/bounded verification as proof component, NO cutoffs, NO unproven
conditions. Batteries = EVIDENCE only. Spine = general mathematics.
Read this round (only): `UNIVERSAL_PROOF.md` (Theorems A′, B, B′, C, D′, E, F, G, N1, M, I;
defect ledger D1–D14; the prime-pair pinning wall §4.3; the named escape §4.3).
This file: research + writing only. No git, no push, no servers.

---

## 0. THE ASSIGNMENT AND THE OUTCOME (honest, stated up front)

The assignment: prove ONE genuine theorem attacking the prime-base wall. The wall
(UNIVERSAL_PROOF.md §4.3, defect D12): every known exact-fit certificate (B, B′, D′, F, G)
pins at least two auxiliary primes to coupled linear/rational forms — twin-prime-type
conditions — and unconditional mathematics proves no infinite instances for any such pair.
The named escape: **additive prime-sum decoupling via ternary Goldbach** (Helfgott: every
odd N > 5 is a sum of three primes — PROVED, usable as parent). Candidate routes: (a) a
decoupling slice, (b) a CRT replacement eliminating the twin-prime tie, (c) an exact-count
extension of Theorem A′ on a slice.

Outcome of this round, stated honestly before any proof:

1. **Route (c) is DELIVERED and complete** — Theorem J1 (+ Theorem J2): the exact-count
   extension of Theorem A′ on the prime-base slice. A′(iii) gives k ≥ ⌈ω(b)/2⌉ = 1 at the
   prime base; J1 raises the true floor to **k ≥ 3 for every a/p**, and J2 classifies the
   entire two-term cell exactly, proving that at k = 2 the twin-prime tie is not an
   artifact of certificate design but the ENTIRE content of the cell (equivalence with the
   twin-prime infinitude). This is the exact-count spine the wall actually has.
2. **Route (a) in its pure form is CLOSED, provably** — Theorem J4: no semiprime-Egyptian
   certificate can hold as an identity on a hyperplane w+x+y = N(t) while its free primes
   appear in the denominators (residue obstruction, complete proof). Consequence: Helfgott's
   black box (pure existence of a prime triple with controlled sum) cannot trigger any
   certificate of this problem. The additive escape does not fail for lack of effort; it is
   structurally dead in the pure form. What survives of (a) is exactly the SEAM: prime
   points on an algebraic curve inside the Goldbach triangle — named precisely in §7.
3. **Route (b) is CLOSED, provably** — Theorem J3 (total pinning): in any certificate,
   with all auxiliary primes but one fixed, the last is pinned to AT MOST ONE value
   (an explicit rational formula). There is no slack anywhere for CRT or Dirichlet to
   widen; every certificate is a lattice of pinned values, and slice coverage reduces to
   prime-values-at-scale — exactly defect D12.
4. **The positive Helfgott content is isolated and proved** — Theorem J5: the identity
   bank contains exactly ONE additive object, the k = 3 pair-window numerator u+v+z; every
   pairwise-distinct prime triple certifies the F2 fraction red((u+v+z)/(uvz)) in exactly
   three terms; the certified set is infinite; and by Helfgott every odd N ≥ 7 occurs as
   such a numerator-sum. A second, previously unnamed wall is exposed here: Helfgott's
   black box does not certify DISTINCT summands (N ∈ {7, 9, 11, 13, 17} provably admit no
   distinct prime triple — complete finite arithmetic in §5).

Every theorem below carries a complete proof. No battery output is used as a proof
component anywhere. The five small-integer exception lists of §5 are hand arithmetic of
the same class the lane's audit already allows ("small verifiable arithmetic inside
derivations", §5 audit table row "Numbers in file"); they are spelled out divisor-by-divisor
so any reader can re-derive them without a machine.

Notation (inherited from the lane): SQ = {pq : p < q primes} (squarefree semiprimes);
a/b is always reduced; F2(a/b) :⟺ 0 < a/b < 1, b squarefree; k = term count;
ω(m) = number of distinct prime factors; P(m) = set of prime divisors.

---

## 1. THEOREM J1 — THE PRIME-BASE EXACT COUNT (route (c): the exact-count extension of A′)

**Statement.** Let p be prime and 1 ≤ a < p. Then a/p admits NO representation as a sum of
reciprocals of distinct squarefree semiprimes with k ≤ 2 terms:

  a/p ≠ 1/n for any n ∈ SQ  (k = 1 impossible),
  a/p ≠ 1/n₁ + 1/n₂ for any distinct n₁, n₂ ∈ SQ  (k = 2 impossible).

Consequently **every representation of a/p — whenever one exists — has k ≥ 3 terms.**
For comparison, Theorem A′(iii) gives only k ≥ ⌈ω(p)/2⌉ = 1 on this slice; J1 is the
exact-count extension, and the floor 3 is attained: 1/3 = 1/6 + 1/10 + 1/15,
1/5 = 1/10 + 1/14 + 1/35, 1/7 = 1/15 + 1/21 + 1/35, 1/11 = 1/21 + 1/33 + 1/77
(B-law instances: 1/p = 1/(pr) + 1/(ps) + 1/(rs) ⟺ (r−1)(s−1) = p+1; e.g. 1/7 has
(r,s) = (3,5); each identity is exact arithmetic, each denominator a distinct SQ).

**Proof.** Suppose a/p = Σ_{i=1}^{k} 1/n_i with n_i ∈ SQ pairwise distinct.

*k = 1.* Then 1/n₁ = a/p, so n₁ = p/a ∈ ℤ. Since 1 ≤ a < p and p is prime, a | p forces
a = 1, hence n₁ = p — a prime, not a product of two distinct primes. Not in SQ. Contradiction.

*k = 2.* First, p divides at least one denominator. Re-derivation of A′(i) for k = 2:
let L = lcm(n₁, n₂). Then Σ_i L/n_i = aL/p ∈ ℤ. Now v_p(aL/p) = v_p(a) + v_p(L) − 1
= v_p(L) − 1 (p ∤ a since 1 ≤ a < p), and an integer has v_p ≥ 0, so v_p(L) ≥ 1; but
v_p(L) = max(v_p(n₁), v_p(n₂)), so p | n₁ or p | n₂. WLOG p | n₁. Since n₁ ∈ SQ is
squarefree, n₁ = p·q with q prime, q ≠ p.

Then 1/n₂ = a/p − 1/(pq) = (aq − 1)/(pq), hence n₂·(aq − 1) = pq, so (aq − 1) | pq.
Because gcd(aq − 1, q) = gcd(−1, q) = 1, we get (aq − 1) | p, and since aq − 1 ≥ 1 and p
is prime, aq − 1 ∈ {1, p}:

- aq − 1 = 1, i.e. aq = 2. Then (a, q) = (1, 2) (q prime). If p ≠ 2 this gives
  n₂ = pq/(aq−1) = 2p = n₁ — the two denominators coincide, contradicting distinctness.
  If p = 2 then n₁ = p·q = 4 = 2·2 is not a product of two distinct primes — n₁ ∉ SQ,
  contradicting the hypothesis outright. Either way dead.
- aq − 1 = p. Then n₂ = pq/p = q — a prime, not a semiprime. Dead.

Both cases die; k = 2 is impossible. ∎

**Corollary J1.1 (the lane's open 1/2-item, partially resolved).** p = 2 forces a = 1,
so **1/2 has no representation with k ≤ 2**: any witness for 1/2 — if one exists — needs
k ≥ 3 terms. This closes the "could 1/2 have a short witness" question negatively at
k ≤ 2, for 1/2 and equally for 2/3, 3/5, …, 29/31, every prime-base numerator target.

**Corollary J1.2 (term-count lower bound at the prime base, sharpened).** For every F2
fraction a/p with p prime: k_min(a/p) ≥ 3. A′(iii) stated k ≥ 1; the truth on this slice
is 3. The 3-term cell itself is NOT classified (see §7 seam item 3): the B-law covers
1/p with (r−1)(s−1) = p+1 solvable, B′ covers a/m; the non-window 3-term patterns are
open (lane N1 honest scope).

---

## 2. THEOREM J2 — THE EXACT TWO-TERM CELL (the twin-tie is the whole cell)

### J2(i) The divisor criterion (complete classification of k = 2)

**Statement.** Let a/b be reduced with 0 < a/b < 1. Then a/b = 1/n₁ + 1/n₂ for distinct
n₁, n₂ ∈ SQ **if and only if** there exists an integer D with

  D | b²,  D ≠ b,  a | (D + b),  n₁ := (D + b)/a ∈ SQ,  n₂ := (b²/D + b)/a ∈ SQ.

For each such D the pair {n₁, n₂} is unique (D and b²/D yield the same unordered pair),
so the criterion enumerates ALL two-term representations with no search: the candidate
set is finite (divisors of b²) and the integrality a | (D + b) already forces
a | (b²/D + b) (proof below), so nothing outside it exists.

**Proof.** (⟹) Let a/b = 1/n₁ + 1/n₂. Then b(n₁ + n₂) = a·n₁n₂. Multiply by a and
complete the product:

  (a·n₁ − b)(a·n₂ − b) = a²n₁n₂ − ab(n₁ + n₂) + b² = a·(a·n₁n₂ − b(n₁+n₂)) + b² = b².

Set D := a·n₁ − b. Since 1/n₂ > 0, we have 1/n₁ < a/b, i.e. b < a·n₁, so D ≥ 1, and D·(a·n₂ − b) = b² shows D | b² and a·n₂ − b = b²/D. Finally D + b = a·n₁ is divisible by a, and D = b would force a·n₁ = a·n₂, i.e. n₁ = n₂, excluded. All stated conditions hold, with n₁ = (D+b)/a and n₂ = (b²/D+b)/a.

(⟸) Given D | b² with D ≥ 1, D ≠ b, a | (D+b), and both quotients in SQ, put
E := b²/D ∈ ℤ. From D ≡ −b (mod a) and DE = b² we get −bE ≡ b² (mod a), i.e.
b(E + b) ≡ 0 (mod a); since gcd(a, b) = 1 this forces E + b ≡ 0 (mod a) — the second
integrality is automatic, not an extra hypothesis. Now (a·n₁ − b)(a·n₂ − b) = D·E = b²,
which expands to a·(a·n₁n₂ − b(n₁+n₂)) = 0, i.e. a·n₁n₂ = b(n₁+n₂), i.e.
1/n₁ + 1/n₂ = a/b. Distinctness: n₁ = n₂ ⟺ D = b²/D ⟺ D = b, excluded. ∎

**Remark.** The criterion is mathematics, not search: it says the two-term cell of ANY
F2 target is exhausted by the divisors of b². (The lane's engines searched this space
empirically; J2(i) shows it was never larger than |div(b²)|.)

### J2(ii) The prime base has an empty two-term cell (second proof of J1's k = 2)

For b = p prime the criterion's candidates are D ∈ {1, p, p²} with the congruences
a | (D + p): D = 1 needs a | p + 1; D = p needs a | 2p, i.e. (gcd(a, p) = 1) a ∈ {1, 2};
D = p² needs a | p(p + 1), i.e. (gcd(a, p) = 1) a | p + 1. Kill each (Ω = number of
prime factors with multiplicity; n ∈ SQ ⟺ Ω(n) = 2 with distinct primes):

- D = 1: n₁ = (p + 1)/a and n₂ = p(p + 1)/a = p·n₁. If n₁ ∈ SQ then Ω(n₂) = 3, so
  n₂ ∉ SQ; if Ω(n₁) ≤ 1 then n₁ ∉ SQ. Dead.
- D = p: n₁ = 2p/a and n₂ = 2p/a coincide. For a = 1 both equal 2p — not distinct;
  for a = 2, n₁ = p is a prime — not SQ (p odd). Dead.
- D = p²: n₁ = p(p + 1)/a = p·((p+1)/a), n₂ = (p+1)/a. n₁ ∈ SQ forces
  Ω((p+1)/a) ≤ 1 (else n₁ has ≥ 3 prime factors), which makes n₂ a prime or 1 —
  not SQ. Dead.

The two-term cell at the prime base is empty for every a — a second, independent route
to J1's k = 2 elimination, this one through the criterion. ∎

### J2(iii) The unit cell IS the twin-prime cell (the tie is exactly load-bearing)

**Statement.** Let p < q be primes. The unit 1/(pq) admits a two-term representation
1/(pq) = 1/n₁ + 1/n₂ with distinct n₁, n₂ ∈ SQ **if and only if p + q is prime** — and
p + q can be prime only for p = 2, i.e. **iff (q, q+2) is a twin-prime pair**. When it
exists, the representation is unique up to order:

  1/(2q) = 1/(2(q+2)) + 1/(q(q+2))   (equivalently 1/(pq) = 1/(p·r) + 1/(q·r), r = p+q).

**Corollary J2.1 (the twin-tie equivalence at the bottom of the wall).** The set of
semiprime units with a two-term representation is {1/(2q) : q, q+2 both prime}. Hence:
*infinitely many units are 2-term representable ⟺ the twin-prime conjecture.* At k = 2,
eliminating the twin-prime tie (route (b)) is not merely unproven — it is EQUIVALENT to
the twin-prime infinitude. The wall's tie is exactly the content of the bottom cell.

**Proof of J2(iii).** Apply J2(i) with a = 1, b = pq: D | p²q², so D = p^i·q^j with
i, j ∈ {0, 1, 2}; n₁ = pq + D must lie in SQ, n₂ = p²q²/D + pq likewise. All nine
exponent pairs:

- (i,j) = (0,0), D = 1: n₂ = p²q² + pq = pq(pq + 1): contains p, q, and the factors of
  pq+1 ≥ 7 ⟹ ≥ 3 prime factors ⟹ ∉ SQ. Dead.
- (1,0), D = p: n₁ = pq + p = p(q+1). If p ≥ 3 then q ≥ 5 is odd, so q+1 is even and
  ≥ 6, giving n₁ ≥ 3 prime factors. If p = 2 then n₁ = 2q + 2 = 2(q+1) = 2·2·((q+1)/2),
  also ≥ 3 prime factors (q odd ⟹ (q+1)/2 ≥ 2). Dead.
- (0,1), D = q: symmetric, n₁ = q(p+1) ≥ 3 prime factors by the same parity argument
  (p+1 even); for p = 2, n₁ = 3q can be in SQ, but then n₂ = 4q²/q + 2q = 6q has three
  prime factors. Dead.
- (1,1), D = pq: n₁ = 2pq — three prime factors. Dead.
- (2,0), D = p²: n₁ = pq + p² = p(q + p) and n₂ = q² + pq = q(q + p). Both are in SQ
  **iff q + p is prime** (p, q, q+p pairwise distinct when q + p > q > p). If p, q are
  both odd, q + p is even and ≥ 3 + 5 = 8, hence composite. So p = 2 and q + 2 is
  prime — the twin pair. Alive: exactly the claimed representation
  1/(2q) = 1/(2(q+2)) + 1/(q(q+2)) (cross-multiply: (q + 2)/(2q(q+2)) = 1/(2q) ✓).
- (0,2), D = q²: n₁ = q(q + p), n₂ = p² + pq = p(q+p) — the same unordered pair as
  D = p². No new representation.
- (2,1), D = p²q: n₁ = pq + p²q = pq(1 + p): 1 + p ≥ 3 has a prime factor, so n₁ has
  ≥ 3 prime factors. Dead. (1,2), D = pq²: symmetric. Dead.
- (2,2), D = p²q²: n₁ = pq(1 + pq): ≥ 3 prime factors. Dead.

Exactly the twin cell survives, with the unique pair. ∎

**Examples (exact arithmetic).** 1/6 = 1/10 + 1/15 (twins 3,5);
1/10 = 1/14 + 1/35 (twins 5,7); 1/22 = 1/26 + 1/143 (twins 11,13);
1/34 = 1/38 + 1/323 (twins 17,19); 1/58 = 1/62 + 1/899 (twins 29,31);
1/82 = 1/86 + 1/1763 (twins 41,43). A non-twin unit for contrast: 1/14 has q + 2 = 9
composite and its divisor set yields nothing (D = 4 gives n₁ = 18 = 2·3² ∉ SQ), so
1/14 has NO two-term representation — as the theorem predicts for p = 2, q = 7 non-twin.
(Evidence battery: all 35 units pq ≤ 2000 with two-term representations are exactly the
twin units; zero outside. EVIDENCE, not proof — the proof is the enumeration above.)

**Remark (the additive split is the twin cell).** The classical splitting identity
1/(pq) = 1/(p·r) + 1/(q·r) with r = p + q IS the whole two-term unit cell; J2(iii)
shows it fires exactly on twin pairs, i.e. the additive certificate "r = p + q with r
prime" is the twin-prime condition in disguise at k = 2. This is the first place the
campaign's wall becomes an equivalence rather than an obstruction-symptom.

---

## 3. THEOREM J3 — TOTAL PINNING (route (b) closed: there is no slack for CRT/Dirichlet)

**Statement.** Fix a finite pool of prime symbols. Let n₁, …, n_k be pairwise distinct
formal denominators, each the product of two distinct symbols of the pool (a certificate
shape). Fix the target a/b (reduced, 0 < a/b < 1). Assign arbitrary fixed prime values to
all symbols EXCEPT one symbol w, and suppose w occurs in at least one denominator. Then
the set of prime values of w for which

  Σ_{i=1}^{k} 1/n_i = a/b

(with every n_i evaluating to a valid squarefree semiprime) contains **at most one
element**. Explicitly, the equation determines w uniquely if at all:

  w = A / (a/b − C),  where A = Σ_{i : w | n_i} 1/ℓ_i > 0 (ℓ_i = the fixed cofactor of w
  in n_i), and C = Σ_{i : w ∤ n_i} 1/n_i.

**Proof.** With every symbol except w fixed at a prime value, each denominator is either
w·ℓ_i (ℓ_i the fixed prime value of the other factor — distinct from w's symbol, so the
product is a legitimate semiprime whenever the assigned values differ) and contributes
(1/ℓ_i)·(1/w), or does not contain w and contributes a constant 1/n_i. Hence

  Σ_i 1/n_i = A/w + C,  with A and C fixed rational numbers and A > 0

(A > 0 because at least one denominator contains w and each cofactor is a prime ≥ 2; a
sum of positive rationals is positive). The equation A/w + C = a/b is equivalent to
w = A/(a/b − C): a single rational value. At most one prime satisfies it. ∎

**Corollary J3.1 (no free parameter ever ranges freely).** If a certificate shape is
required to hold for a FIXED target a/b for infinitely many prime values of w (all other
symbols fixed), it is impossible: A/w + C = a/b has at most one solution. So no
certificate for a fixed target has any genuinely free auxiliary prime — each is pinned
to at most one value per assignment of the others.

**Corollary J3.2 (verdict on route (b), the CRT replacement).** A CRT re-organization of
a certificate family merely permutes the assignments of the non-w symbols across residue
classes. For every assignment, J3 pins w to at most one value. Therefore across a whole
CRT layer, the set of achievable auxiliary primes for a given target is a finite
explicitly-computable set of pinned values, and covering an infinite slice of targets
unconditionally requires proving primality of pinned values on the whole slice — exactly
defect D12 (the prime-pair pinning wall). The rigidity theorem J3 is blind to residue
classes: no CRT structure can soften it. Eliminating the twin-prime tie by certificate
redesign is therefore impossible at k = 2 (J2(iii): the tie is the whole cell) and
re-pins at every k ≥ 3 (J3). What would be needed is a prime-values-at-scale theorem
(Hardy–Littlewood class) — open.

**Remark.** J3 is consistent with, and explains, every certificate in the lane's bank:
B pins (r, s) through (r−1)(s−1) = p+1 (fix p and one of r, s — the other is pinned);
B′, D′, F-α, F-β, G all exhibit the same one-value pinning (e.g. F-α at (a,b) = (2,3)
pins d = 5c+6 — battery spot-checks in §6). The lane's engines were, unknowingly,
enumerating pinned values; J3 proves that is ALL any engine could ever do.

---

## 4. THEOREM J4 — NO ADDITIVE DECOUPLING (route (a) closed in its pure form)

This is the theorem the escape-route paragraph of UNIVERSAL_PROOF.md §4.3 asked to be
either built or killed. It is killed.

**Statement.** Let t be a target symbol, F a finite set of fixed primes, and w, x, y
pairwise distinct free prime symbols. Let n₁, …, n_k be pairwise distinct formal
denominators, each the product of two distinct symbols from {w, x, y} ∪ F ∪ {t}, with at
least one denominator containing w. Let α, β ∈ ℤ with (α, β) ≠ (0, 0). Then

  Σ_{i=1}^{k} 1/n_i = 1/t

does **not** hold identically as an identity of rational functions in (w, x, t) under
the hyperplane substitution y := αt + β − w − x.

Equivalently: **no semiprime-Egyptian certificate can have the additive condition
w + x + y = N(t) as its complete triggering law** — an identity that would fire for every
prime triple with the prescribed sum (the only shape Helfgott's existence-only black
box could trigger) does not exist whenever the free primes actually appear in the
denominators.

**Proof.** Let G(w, x, t) := Σ_i 1/n_i − 1/t after the substitution y := αt + β − w − x.
We show G has a pole at w = 0 as a rational function over the field ℚ(x, t); a function
with a pole is not the zero function, so G ≢ 0 and the identity fails.

Expand G in the variable w over ℚ(x, t) and read the coefficient of 1/w (the residue at
w = 0). Every denominator containing w is of one of three shapes; the remaining
denominators (and the term −1/t) do not contain w and contribute no 1/w-coefficient:

- n_i = ℓ·w with ℓ ∈ F ∪ {t}: the term 1/(ℓw) has residue 1/ℓ.
- n_i = w·x: the term 1/(wx) has residue 1/x.
- n_i = w·y: since y = αt + β − w − x, we have wy = w·(c − w) with c := αt + β − x, and
  1/[w(c−w)] = (1/c)·(1/w) + (1/c)·(1/(c−w)), so the residue is 1/c = 1/(αt + β − x).

Hence the residue of G at w = 0 is

  R(x, t) = Σ_{ℓw-terms} 1/ℓ + ε₁/x + ε₂/(αt + β − x),

with ε₁ = 1 iff some denominator is wx, ε₂ = 1 iff some denominator is wy. Each
summand is a rational function with positive coefficients. We claim R ≢ 0, in two cases.

*Case A: some denominator has the form ℓw.* Let Λ := Π_ℓ ℓ, the product of the cofactor
symbols appearing in the ℓw-terms (a positive constant, or a positive multiple of a
power of t if the target symbol t is one of the cofactors — in either case a nonzero
element of ℚ[t] with Λ(1) > 0). Multiply R by Λ·x·(αt + β − x) and extract the
coefficient of x². Each ℓw-term contributes (Λ/ℓ)·x(αt+β−x) = (Λ/ℓ)·[(αt+β)x − x²],
with x²-coefficient −Λ/ℓ. The ε₁-term contributes Λ(αt+β−x): x²-coefficient 0. The
ε₂-term contributes Λx: x²-coefficient 0. The total x²-coefficient is

  −Λ · Σ_ℓ (1/ℓ),

a polynomial in t which is nonzero because at t = 1 it evaluates to Λ(1)·Σ_ℓ (1/ℓ(1)) > 0
(every fixed prime ℓ(1) = ℓ > 0 and the symbol t contributes 1). Therefore R·Λx(αt+β−x)
is a nonzero polynomial, so R ≢ 0.

*Case B: no ℓw-denominator; the w-containing denominators are among {wx, wy}.* If only
one of ε₁, ε₂ equals 1, R = 1/x or R = 1/(αt+β−x) ≢ 0. If both, then
R = 1/x + 1/(αt+β−x) = (αt+β)/[x(αt+β−x)], which is identically zero iff αt + β ≡ 0
— excluded by hypothesis. (If neither, no denominator contains w — excluded.)

In all admissible cases R ≢ 0. So G, whose Laurent expansion at w = 0 is R/w + (terms
regular at w = 0), has a genuine pole at w = 0. Hence G ≢ 0 in ℚ(w, x, t): the identity
does not hold on the hyperplane. ∎

**Degenerate remark.** For (α, β) = (0, 0) the hyperplane is w + x + y = 0, which
contains no point with positive coordinates — no prime triple exists on it and no
certificate could ever be triggered; the hypothesis (α, β) ≠ (0, 0) only excludes this
vacuous shape (in the intended applications N(t) = αt + β ≥ 7 on the slice, so the
hypothesis is automatic).

**Corollary J4.1 (the Helfgott black box cannot trigger any certificate).** Helfgott's
theorem guarantees, for every odd N > 5, that SOME primes w, x, y with w + x + y = N
exist — and nothing more: it gives no control over which triple. A certificate provable
from that black box alone would therefore have to be valid for EVERY prime triple on the
hyperplane (so that the guaranteed triple is automatically admissible). Theorem J4
proves that no such certificate exists whenever the auxiliary primes appear in the
denominators — and they must appear, or they are not auxiliary primes at all. Hence:
**no F2-sufficiency argument can be assembled as [ternary Goldbach existence] +
[an Egyptian identity].** The additive escape of §4.3 is closed in its pure form, by
proof, not by effort-exhaustion.

**Corollary J4.2 (what survives of route (a)).** A certificate can still hold at SOME
prime triples of the hyperplane — equivalently, at prime points of the algebraic curve
{G = 0} ∩ {w + x + y = N(t)} inside the Goldbach triangle. Helfgott's black box provides
no selection principle for such points, and no unconditional selection theorem exists:
for LINEAR conditions the selection problem is exactly the Goldbach/twin class (J2(iii)
proves the k = 2 instance as an exact equivalence: the additive split r = p + q fires
precisely on twin pairs); for genuine curves it is Schinzel-class. This is the exact
remaining seam of the additive route — named in §7 item 1. The reachable content of the
additive idea is Theorem J5 below: the additive prime-sum does sit inside the identity
bank — as the k = 3 window numerator — but it cannot be steered to a prescribed target.

---

## 5. THEOREM J5 — THE ADDITIVE OBJECT AND ITS REACH (Helfgott as parent)

**Remark J5.0 (the k = 3 window is the only additive door in the bank).** In the lane's
Theorem-G family, the numerator of a pair-collection Π over a prime set S is
N(Π) = Σ_{(p,q)∈Π} Π(S∖{p,q}) — a sum of (|S|−2)-fold products of primes. For |S| = 2
the "products" are empty products (units). For |S| = 3 the terms are SINGLE primes, and
the numerator is the elementary symmetric function e₁(S) = the prime-sum. For |S| ≥ 4
every term is a product of two or more primes. So the one additive object in the entire
identity bank is the k = 3 window numerator u + v + z — the only place a prime-sum sits
directly inside a certificate. J4 bolted the door for steering it; J5 measures what it
actually reaches.

**Statement (Theorem J5).**
(a) For all pairwise distinct primes u, v, z:

  1/(uv) + 1/(uz) + 1/(vz) = (u + v + z)/(uvz),

and the reduced fraction red((u+v+z)/(uvz)) is an F2 fraction (value < 1 since
u+v+z ≤ 3z < 6z ≤ uvz; reduced denominator divides the squarefree uvz) that is certified
3-term representable with the three distinct SQ-denominators uv, uz, vz. [This is
Theorem C of the lane at k = 3, restated in additive dress; proof: common denominator
uvz: the three terms are z/(uvz), v/(uvz), u/(uvz).]
(b) The certified set V := {red((u+v+z)/(uvz)) : u < v < z primes} is INFINITE.
(c) Numerator-sums: by Helfgott's theorem (every odd integer > 5 is a sum of three
primes — unconditional, PROVED), for every odd N ≥ 7 there exist primes w, x, y with
w + x + y = N. If the triple is pairwise distinct, the F2 fraction red(N/(wxy)) is
certified in (a)'s sense with numerator-sum exactly N: every odd N ≥ 7 is realized as
an additive window numerator, up to distinctness.
(d) The distinctness wall (new, named here): N ∈ {7, 9, 11, 13, 17} admit NO pairwise
distinct prime triple (complete arithmetic below); every odd 19 ≤ N < 600 does
(EVIDENCE battery §6); distinctness in general is NOT guaranteed by Helfgott's black box.

**Proof of (b).** Suppose V were finite, say {v₁, …, v_m}. Take any triple (u, v, z)
with u < v < z and value v_i := red((u+v+z)/(uvz)) ∈ V. Then v_i·uvz = u+v+z ≤ 3z, so
v_i·uv ≤ 3, i.e. uv ≤ 3/v_i — a bound depending only on v_i. Hence only finitely many
pairs (u, v) can underlie a triple of value v_i; and for each such pair the value
equation v_i·uvz = u+v+z pins z uniquely: z = (u+v)/(v_i·uv − 1). So each v_i is
realized by finitely many triples, and V finite would mean finitely many triples in
total. But (2, 3, q) for primes q > 3 gives infinitely many pairwise distinct triples.
Contradiction. ∎

**Arithmetic for (d) — the five provable exceptions.** Enumerate prime triples
(p ≤ q ≤ r), p+q+r = N, by their minimum p ≤ N/3:

- N = 7: p = 2, q+r = 5 ⟹ (2,2,3). Repeated.
- N = 9: p = 2, q+r = 7 ⟹ (2,2,5); p = 3, q+r = 6 ⟹ (3,3,3). Repeated.
- N = 11: p = 2, q+r = 9 ⟹ (2,2,7); p = 3, q+r = 8 ⟹ (3,3,5). Repeated.
- N = 13: p = 2, q+r = 11 ⟹ no prime pair (2,9),(3,8),(4,7),(5,6) — 9, 8, 4, 6
  composite; p = 3, q+r = 10 ⟹ (3,3,7), (3,5,5). Repeated.
- N = 17: p = 2, q+r = 15 ⟹ (2,2,13); p = 3, q+r = 14 ⟹ (3,3,11), (3,7,7); p = 5,
  q+r = 12 ⟹ (5,5,7). Repeated.

For contrast, N = 15 already has the distinct triple (3, 5, 7) — the window behind
1/7 = 1/15 + 1/21 + 1/35.
Every odd 19 ≤ N < 600 admits a distinct triple (battery §6 — EVIDENCE); whether
{7, 9, 11, 13, 17} is the complete exception list is exactly the distinctness wall:
proving it for ALL N needs quantitative representation counts (cutoff-type estimates),
which this lane's standard excludes as proof components. ∎ (of the five exceptions;
the "complete list" claim is deliberately NOT made as a theorem.)

**Remark J5.1 (what J5 does and does not say).** J5 says the additive structure of
Helfgott's theorem is genuinely present in the F2 problem — as the k = 3 window
numerator — and populates an infinite certified set of 3-term representations with
every odd sum N ≥ 7 realized (up to distinctness). It does NOT advance prime-base
sufficiency: the certified fractions are the ones the window happens to produce, and by
J4 they cannot be steered to a prescribed a/b. The additive door opens onto an infinite
corridor that never reaches a chosen room.

---

## 6. EVIDENCE — BATTERY (EVIDENCE ONLY; NO claim in §1–§5 uses it as a component)

Battery file: `wall_attack_2j_evidence.py`, output `wall_attack_2j_evidence_out.txt`
(this round, this lane). Defect-register entries for this artifact:

| # | Check | Bound | Verdict | Role |
|---|---|---|---|---|
| E1 | prime-base two-term cell via the J2(i) criterion, all primes p ≤ 200, all 1 ≤ a < p | p ≤ 200 | 0 representations | evidence |
| E2 | brute-force double-check of E1, p ≤ 13, SQ ≤ 3000 | — | 0 pairs | evidence |
| E3 | criterion-vs-brute cross-validation, all reduced a/b with b squarefree ≤ 90, SQ ≤ 2000 | b ≤ 90 | 1761 targets, 0 mismatches | evidence |
| E4 | unit cell pq ≤ 2000 via criterion | pq ≤ 2000 | 35 reps, all twin, none outside | evidence |
| E5 | k=3 window identity, all distinct triples u<v<z ≤ 60 | — | 680/680 GREEN; 676 distinct certified fractions | evidence |
| E6 | distinct-triple scan, odd 7 ≤ N < 600 | N < 600 | no-triple-at-all: none; no-distinct-triple: exactly {7,9,11,13,17} | evidence |
| E7 | F-α rigidity spot-checks (d = 5c+6 pinned; identity holds iff d prime) | c ∈ {5,7,13,37,53} | 5/5 | evidence |
| E8 | symbolic stress-test of J4: random certificate shapes (k = 2..6, factor pools over w,x,y,t + fixed primes), 10 affine forms (α,β); does Σ1/n_i − 1/t vanish identically after y := αt+β−w−x? | 10 forms × 5 sizes × 200 trials | 0 zeroes | evidence |

All of E1–E8 are bounded checks. The theorems of §1–§5 rest on: J1 (two elementary
divisibility arguments), J2(i) (an exact algebraic equivalence), J2(iii) (a nine-case
divisor enumeration over D | p²q²), J3 (one line of partial fractions), J4 (a residue
computation), J5 (the k = 3 window identity + an infinitude argument + the five-N
arithmetic). None of these uses a battery output.

---

## 7. REMAINING SEAM (exact, honest, per the honesty law)

1. **The additive route (a) — the surviving shape.** J4 kills the pure decoupling. What
   remains is selection: prime points on the curve {G = 0} ∩ {w+x+y = N(t)} inside the
   Goldbach triangle. Helfgott's black box guarantees a triple exists somewhere in the
   triangle, not on the curve. No unconditional selection theorem exists: for linear
   conditions selection is exactly the Goldbach/twin class (J2(iii) proves the k = 2
   instance as an exact equivalence with twins), for higher-degree curves it is
   Schinzel-class. Until a selection theorem exists, the additive escape delivers
   exactly J5's corridor and nothing more.
2. **The distinctness wall (new, named this round).** Helfgott's black box does not
   certify pairwise-distinct summands; N ∈ {7, 9, 11, 13, 17} provably admit none;
   full distinct-ternary coverage is only approachable through quantitative
   representation counts — cutoff mathematics, outside this lane's standard.
   Even the additive object that DOES exist (J5) is filtered by a second wall.
3. **The k = 3 cell at the prime base is open beyond the window pattern.** J1 raises the
   entry cost at the prime base to k ≥ 3 and exhibits 3 as attained; but WHICH a/p have
   3-term representations is open: the B/B′ patterns cover the window shapes; the
   non-window 3-term patterns (one-p-containing; cross; shared — lane N1's honest scope)
   are unclassified. The exact-count ladder continues: k = 4, 5, … cells unclassified.
4. **The twin-tie is exact at k = 2 and structural above it.** J2(iii): infinite
   2-term-representable units ⟺ twin primes. J3: at every k, each auxiliary prime is
   pinned to at most one value per assignment of the others; so unconditional coverage
   of any infinite slice needs prime-values-at-scale (D12) — open. CRT organization
   (route (b)) cannot change this: J3's rigidity is residue-blind.
5. **F2 sufficiency itself is untouched at the prime base.** Nothing here advances
   representability of 1/p for all p; the lane's characterization (prime-base coverage +
   additive decoupling) stands, with the second component now PROVABLY impossible in
   its pure form (J4) and the first now known to cost at least 3 terms (J1) with the
   k = 3 cell partially open (item 3). The residual primes {2 (needs k ≥ 3), 89, 97,
   109, …} and the composite-reduction conditions of Theorem I (D13) are unchanged.

---

## 8. VERDICT + ARTIFACTS

**Universal statements proved this round, each with complete proof, valid for all
parameters, no cutoffs, no verification components:**

1. **Theorem J1** — prime-base exact count: for every prime p and 1 ≤ a < p, no k ≤ 2
   SQ-representation of a/p exists; every representation has k ≥ 3; floor attained
   (1/3, 1/5, 1/7, 1/11). Corollaries: 1/2 (and 2/3, …, 29/31) need k ≥ 3.
2. **Theorem J2** — the exact two-term cell: (i) the divisor criterion
   (D | b², a | D+b, quotients in SQ) is a complete classification of all two-term
   representations; (ii) the prime-base cell is empty; (iii) the unit cell equals the
   twin-prime cell, unique pair {2(q+2), q(q+2)}; infinitely many 2-term units ⟺ twin
   primes.
3. **Theorem J3** — total pinning: in any certificate, fixing all auxiliary primes but
   one pins the last to at most one value, w = A/(a/b − C), A > 0. No free parameters;
   CRT/Dirichlet redesigns cannot decouple (route (b) closed).
4. **Theorem J4** — no additive decoupling: no certificate identity holds on any
   hyperplane w+x+y = αt+β when a free prime appears in a denominator (residue
   obstruction); hence Helfgott's black box alone can trigger no certificate (route (a)
   closed in pure form; seam = prime-point selection on curves).
5. **Theorem J5** — the additive object and its reach: the k = 3 window numerator
   u+v+z is the bank's only additive object; every distinct prime triple certifies
   red((u+v+z)/(uvz)) in 3 terms; the certified set is infinite; every odd N ≥ 7 is a
   prime-triple sum (Helfgott); N ∈ {7, 9, 11, 13, 17} provably lack distinct triples
   (distinctness wall).

**Artifacts:** `WALL_ATTACK_2j.md` (this file); `wall_attack_2j_evidence.py`;
`wall_attack_2j_evidence_out.txt` (EVIDENCE only). Read this round: `UNIVERSAL_PROOF.md`.

**Adversarial audit (self-check) of the five theorems:**

| Claim | Audit question | Verdict |
|---|---|---|
| J1 | Is the k=2 elimination complete, including p = 2, a = 1? | Yes: p | n₁ gives n₁ = pq; aq−1 | p forces aq−1 ∈ {1, p}; both branches die (coincidence / prime q); p = 2 branch dies because n₁ = 4 ∉ SQ. PASS |
| J2(i) | Does the criterion miss representations with an₁ = b (D = 0)? | D = 0 would need 1/n₂ = 0; impossible. D ≥ 1 forced by 1/n₁ < a/b. PASS |
| J2(iii) | Is the nine-case enumeration exhaustive? | D = p^i q^j, i,j ∈ {0,1,2} — all nine listed; each killed by prime-factor counting except (2,0)/(0,2); those require q+p prime, which forces p = 2 (odd+odd = even ≥ 8 composite) — the twin pair. PASS |
| J3 | Could a denominator contain w twice? | No — denominators are products of two DISTINCT symbols. All w-terms are 1/(ℓw); A > 0 always. PASS |
| J4 | Can positive residues cancel at w = 0? | Case A: x²-coefficient of the cleared residue is −Λ·Σ1/ℓ, nonzero at t = 1 — no cancellation. Case B: 1/x + 1/(αt+β−x) vanishes only for αt+β ≡ 0, excluded. Degenerate (0,0) hyperplane has no positive points. PASS |
| J4 corollary | Is "black box cannot trigger any certificate" overclaimed? | Stated precisely: a certificate provable from the black box alone must be valid for every triple on the hyperplane (existence-only gives no selection); J4 kills all such identities. The "some triples" shape is routed to the seam, not claimed impossible. PASS |
| J5(b) | Is the infinitude argument cutoff-free? | Yes: finite-value hypothesis ⟹ bounded uv ⟹ pinned z per pair ⟹ finitely many triples; contradiction with the infinite family (2,3,q). No numerics. PASS |
| J5(d) | Are the five exceptions verified or proved? | Proved by divisor-level arithmetic displayed in full (each N's triple list is ≤ 4 entries); the completeness of the five-list is NOT claimed as a theorem and is labeled evidence (battery E6). PASS |
| Numbers in file | Any numeral as proof? | Numerals are small arithmetic inside derivations (triple lists, example identities, e.g. 1/6 = 1/10 + 1/15) or labeled EVIDENCE. PASS |

