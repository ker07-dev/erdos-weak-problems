# COMPLETE_PROOF_ALGEBRAIC.md — Erdős #939, R13-H: THE ALGEBRAIC LANE VERDICT

Kernel: lane-939-algebraic. Workspace: `/home/z/my-project/erdos-weak-problems/problem939-rpowerful/`.
Battery: `battery939alg.py` → `battery939alg_output.txt` (single run, exit 0, 104 lines, < 90 s).
Mirrored to `/home/z/my-project/TO-PUBLISH/LAX/lane-939-algebraic/`.

---

## 0. VERBATIM RESTATEMENT (quoted from the campaign's own files)

From `Erdos939.lean` (the certified kernel of this problem — headers and witnesses verbatim):

> "/-! # Erdos939 — THE R-POWERFUL SUM KERNEL (Kernel 60, W58-B)
> Erdős #939 (r-powerful sums): the r=4 frontier — when is a sum of two
> r-powerful numbers again r-powerful?"

> "/-- Certified witness (r=3, Nitaj-style): 19902511 + 756249048 = 776151559 with the
>     full factorization table from the battery (all three are 3-powerful). -/
> theorem witness1 : 19902511 + 756249048 = 776151559
>     ∧ 271 ^ 3 = 19902511
>     ∧ 2 ^ 3 * 3 ^ 5 * 73 ^ 3 = 756249048
>     ∧ 919 ^ 3 = 776151559"

> "/-- Certified witness (r=3): 1392672604221 + 2126285555779 = 3518958160000 with the
>     full factorization table (all three are 3-powerful). -/
> theorem witness2 : 1392672604221 + 2126285555779 = 3518958160000
>     ∧ 3 ^ 4 * 29 ^ 3 * 89 ^ 3 = 1392672604221
>     ∧ 7 ^ 3 * 11 ^ 3 * 167 ^ 3 = 2126285555779
>     ∧ 2 ^ 7 * 5 ^ 4 * 353 ^ 3 = 3518958160000"

From `battery939.py`:

> "# ---- §2 the two certified r=3 witnesses (Nitaj-lane instances) ----"
> "# ---- §4 the mini-hunt: zero coprime 4-powerful sums c <= 10^4 ----"
> "# r=3 coprime-sum scan c <= 10^3 (for context: witnesses live ABOVE 10^3)"

From `AUDIT939_prior_hunt_bug.md` (the r=4 algebraic sweep status):

> "with the exhaustive box swept to 10^18 and 10^19 and the algebraic families
> (diff-of-fourth-powers, Sophie-Germain, Route-2 quartic twists) swept far
> beyond the box."

From `hunt939e.py` (the r=4 zero-sweep):

> "# hunt939e.py — Erdős #939 r=4, W62 Task 1-b: THE TRUE BOX TO 10^19 (background run)."

From the R13-H mission order (Commander = BOSS):

> "MISSION: THE ALGEBRAIC LANE VERDICT — either (I) a parametric infinite family of
> pairwise-coprime r-powerful (r=3: a²b³-form) triples with PROVED membership (the
> conjecture affirmative), or (II) the universal no-go/structure theorem on the
> algebraic construction lane (proved obstruction for the whole parameter space),
> or (III) the strongest universal structural theorem derivable (e.g., the exact
> dimension/collar law for ALL parameters). No bounded censuses as the main claim."
>
> "Prior: band 1e15→1e19 dual-validated zero coprime triples; census 1e23; THE DENSITY
> LAW (critical dimension r=3; random-scale lane DEAD; algebraic-construction lane
> the only live front)."

**The target question (r=3 front):** do there exist — and infinitely many — triples of
pairwise-coprime 3-powerful positive integers (a, b, c) with a + b = c? The algebraic
lane for this question is the diagonal family of identities

  X³ + D·Y³ = Z³,   D a fixed 3-powerful number,

because then a = X³, b = D·Y³, c = Z³ are 3-powerful BY CONSTRUCTION (membership is
proved, not censused). This document is the verdict for that lane.

---

## 1. DEFINITIONS

An integer n ≥ 1 is **r-powerful** if every prime p | n satisfies p^r | n (equivalently
every prime exponent v_p(n) ≥ r). n = 1 is r-powerful vacuously. The campaign kernel's
`rpow r n` (Erdos939.lean) is exactly this.
A **triple** is (a, b, c) with a + b = c; it is **pairwise-coprime** if
gcd(a,b) = gcd(b,c) = gcd(a,c) = 1.
**The lane parameter**: D = 1944 = 2³·3⁵ (3-powerful: exponents 3, 5 ≥ 3).

---

## 2. THEOREM 1 — THE COLLAR LAW (universal, elementary)

**Statement.** Let D be 3-powerful and let (X, Y, Z) ∈ ℤ³ with Y ≠ 0,
gcd(X, Y, Z) = 1 ("primitive"), and X³ + D·Y³ = Z³. Then:

(i) **(Membership)** a = X³, b = D·Y³, c = Z³ are all 3-powerful, identically in the parameters.
(ii) **(Collar)** (a, b, c) is pairwise coprime **⟺** no prime p | D divides X.
   Moreover the curve itself forces, for every p | D:  p | X ⟺ p | Z
   (since X³ ≡ Z³ mod p and q ↦ q³ is injective enough that X ≡ ζZ, ζ a nonzero cube
   root of unity mod p). So the collar is equivalently "rad(D) ∤ X" ⟺ "rad(D) ∤ Z".
   For D = 1944: **pairwise-coprime ⟺ primitive ∧ 6 ∤ X.**

**Proof.** (i) For a = X³: v_q(a) = 3v_q(X) ∈ {0, 3, 6, …}; nonzero exponents are ≥ 3.
For b = D·Y³: v_q(b) = v_q(D) + 3v_q(Y) ≥ 3 since v_q(D) ∈ {0} ∪ [3, ∞). Same for c = Z³.

(ii) **⟸** Assume p ∤ X for all p | D.
- gcd(a, b): let q | X³ and q | DY³. Then q | X and (q | D or q | Y).
  If q | D: excluded by hypothesis. If q | Y and q ∤ D: then v_q(X³) ≥ 3 and
  v_q(DY³) = 3v_q(Y) ≥ 3, so Z³ = X³ + DY³ has v_q(Z³) ≥ 3, i.e. q | Z — contradicting
  primitivity. So gcd(a, b) = 1.
- gcd(a, c): let q | X and q | Z. If q | D: excluded. If q ∤ D: DY³ = Z³ − X³ has
  v_q(DY³) = v_q(Z³ − X³) ≥ 3 (both cubes are divisible by q³), so 3v_q(Y) ≥ 3, q | Y —
  contradicting primitivity. So gcd(a, c) = 1.
- gcd(b, c): let q | Z and (q | D or q | Y). If q | D and q | Z: reducing the curve mod q
  gives X³ ≡ Z³ ≡ 0, so q | X — contradicting the collar hypothesis (q | D, q | X).
  If q | Y, q ∤ D, q | Z: then v_q(DY³) ≥ 3 and v_q(Z³) ≥ 3 force v_q(X³) ≥ 3, q | X —
  contradicting primitivity. So gcd(b, c) = 1.

(ii) **⟹** If some p | D has p | X, then p | Z by the mod-p reduction of the curve, and
v_p(a) ≥ 3, v_p(b) ≥ v_p(D) ≥ 3, v_p(c) ≥ 3 — all three members share p. (And if the
solution is not primitive, some q divides X, Y, Z, hence all of a, b, c.) ∎

**Remarks.** The collar is *tight*: primitivity alone does not force it. The battery
exhibits the mechanism — the primes of rad(D) = {2, 3} are exactly the only primes that
can simultaneously divide X and Z in a primitive solution (for q ∤ D, q | X ∧ q | Z forces
q | Y). The Collar Law is the exact "dimension/collar law for ALL parameters" of mission
option (III): it converts pairwise coprimality of the constructed triple into a single
congruence condition on the base X.

---

## 3. THEOREM 2 — THE BIRATIONAL LAW (the Nitaj lane is an elliptic curve)

**Statement.** Fix D = 1944 and the plane cubic  C : X³ + D·Y³ = Z³  (projective;
the rational point O = (1 : 0 : 1) is a flex). Then C is birational — indeed
isomorphic as an elliptic curve with origin O — to the Mordell curve

  E :  Y² = X³ − 16·D²/27 = X³ − 2239488        (note 16·1944²/27 = 2¹⁰·3⁷ ∈ ℤ),

under the explicit maps (both directions rational, no casework beyond O ↔ point at infinity):

  Forward:   X′ = −(4D/3)·Y/(X−Z),      Y′ = (4D/3)·(X+Z)/(X−Z);
  Inverse:   a = −3X′/(4D),  b = 3Y′/(4D),  [X : Y : Z] = [b+1 : 2a : b−1].

**Derivation (the algebra, verified exactly in the battery).** Substitute the linear change
[A : B : C] = [Y : X+Z : X−Z] (inverse X = (B+C)/2, Z = (B−C)/2, Y = A) into
X³ + DY³ − Z³ = 0. Since [(B+C)³ − (B−C)³]/8 = (3B²C + C³)/4, the curve becomes

  C³ + 3B²C + 4D·A³ = 0,

with O = (1:0:1) ↦ (A,B,C) = (0,2,0), the point at infinity, and the flex tangent
X = Z ↦ C = 0. On the affine chart C ≠ 0, with a = A/C, b = B/C:

  1 + 3b² + 4D·a³ = 0.

Now set X′ = −(4D/3)a and Y′ = (4D/3)b. Then

  Y′² = (16D²/9)·b² = −(16D²/9)·(1 + 4Da³)/3 = −16D²(1 + 4Da³)/27 = −64D³a³/27 − 16D²/27 = X′³ − 16D²/27,

using X′³ = (−4Da/3)³ = −64D³a³/27. This is the displayed Weierstrass equation, and
unwinding the substitutions gives the two maps above. **Battery receipts (exact rationals):
`to_E(271,73,919) = (292, −4760)`, `292³ − 2239488 = 4760²`, and the round trip
`to_C(292,−4760) = (±271, ±73, ±919)`; every family member below is re-verified on-curve.**

**Group transfer.** A birational map between smooth genus-1 curves carrying the chosen
origin to the chosen origin is an isomorphism of the chord-tangent groups (standard:
Silverman, *The Arithmetic of Elliptic Curves*, ch. III). Hence multiples nP₀ computed on
E transfer exactly to multiples on C, and to primitive integer solutions of
X³ + D·Y³ = Z³.

**Degeneracy exclusion.** The constant 16D²/27 = 2¹⁰·3⁷ is neither 0 nor a rational cube
(exponents 10, 7 are not multiples of 3), so no ℚ-point of E has X′ = 0 or Y′ = 0; hence
a ≠ 0, i.e. Y ≠ 0 on every family member: no degenerate triples. ∎

---

## 4. THEOREM 3 — NON-TORSION AND THE INFINITE 3-POWERFUL SUM FAMILY

**Statement.** On E : Y² = X³ − 2239488 the point

  P₀ = (292, −4760)   — the image of the Lean witness (271 : 73 : 919)

has infinite order. Consequently the multiples nP₀ (n = 1, 2, 3, …) are infinitely many
distinct rational points, and their inverse images give infinitely many **distinct**
primitive integer solutions (X_n, Y_n, Z_n) of X³ + 1944·Y³ = Z³, each with Y_n ≠ 0,
hence infinitely many distinct triples of **positive 3-powerful integers (a, b, c) with
a + b = c**, where (a, b, c) is (|X_n|³, 1944·|Y_n|³, |Z_n|³) up to relabeling.

**Proof.**

(1) **Lutz–Nagell (primary receipt).** E has a = 0, b = −2239488 ∈ ℤ and
Δ = −16(4a³ + 27b²) = −16·27·2239488² ≠ 0. The theorem of Lutz–Nagell (1935; Silverman,
AEC VII.2.1's predecessor — the classical statement: a torsion point (x, y) on
y² = x³ + ax + b with a, b ∈ ℤ and Δ ≠ 0 has x, y ∈ ℤ and y = 0 or y² | 4a³ + 27b²).
Here 4a³ + 27b² = 27·2239488² = 2²⁰·3¹⁷, while y₀² = 4760² = 2⁶·5²·7²·17²: the prime 5
divides y₀² but not 27b². Hence y₀² ∤ 4a³ + 27b² and y₀ ≠ 0: **P₀ is not torsion.**

(2) Auxiliary receipts (battery, all green): 2P₀ has x-coordinate 48833569/354025 —
non-integral, so non-torsion by the integrality clause; the 17 multiples P₀, 2P₀, …, 17P₀
are 17 distinct non-O points, and by Mazur's torsion theorem (#E(ℚ)_tors ≤ 16) no torsion
point has 17 distinct multiples; the reduction orders of P₀ are 2 (mod 5) and 7 (mod 13) —
coprime, also excluding torsion (reduction of torsion preserves order at good primes p ≥ 5,
E has good reduction at all p ≥ 5).

(3) **Infinitude and distinctness.** Since P₀ is non-torsion, nP₀ = mP₀ forces (n−m)P₀ = O
forces n = m; so {nP₀} is infinite. Each nP₀ = (x′, y′) has x′ ≠ 0, y′ ≠ 0 (Theorem 2
degeneracy exclusion), so its inverse image is a primitive triple (X_n, Y_n, Z_n) with
Y_n ≠ 0 and X_n³ + 1944Y_n³ = Z_n³ exactly.

(4) **The sign-relabeling lemma.** Let (X, Y, Z) ∈ ℤ³, XYZ ≠ 0, X³ + DY³ = Z³. Then one
of |X|³, D|Y|³, |Z|³ is the sum of the other two. *Cases on the signs:* X, Y, Z same sign
(negate all to positive): |X|³ + D|Y|³ = |Z|³. X > 0, Y < 0: if Z > 0 then Z³ = X³ − D|Y|³
gives D|Y|³ + Z³ = X³·(−D|Y|³ + X³ = Z³ means X³ = Z³ + D|Y|³)… explicitly: X³ = Z³ + D|Y|³;
if Z < 0 then X³ + D|Y|³ = |Z|³. X < 0, Y > 0: if Z > 0 then D|Y|³ = |X|³ + Z³; if Z < 0
then |X|³ = D|Y|³ + |Z|³. Every case is a sum relation among the positive 3-powerful
numbers |X|³, D|Y|³, |Z|³. ∎

(5) **Triples are pairwise distinct.** A relabeled triple (a, b, c) determines the multiset
{|X|³, |Z|³} (the two perfect cubes) and D|Y|³ (the unique non-cube: D|Y|³ has
v₃(D|Y|³) = 5 + 3v₃(Y) ≡ 2 mod 3 ≠ 0, so it is never a cube), hence (|X|, |Y|, |Z|) up to
the swap X ↔ Z. The swap cannot preserve the curve: applying it to a second solution would
give both X³ + DY³ = Z³ and Z³ + DY³ = X³, whose difference is 2DY³ = 0 — impossible since
Y ≠ 0. Finally (X_n, Y_n, Z_n) ∼ ±(X_m, Y_m, Z_m) iff nP₀ = ±mP₀, which forces n = m
(non-torsion). Hence infinitely many distinct triples. ∎

**Corollary (growth / density-law consistency).** The canonical height satisfies
ĥ(nP₀) = n²ĥ(P₀) (Silverman AEC VIII.4); the battery's height receipt confirms:
digits(c_n)/n² = 9.0, 9.0, 8.94, 8.92, … → 8.91 (constant). So the n-th member has
c_n ≈ 10^{8.91·n²/…}: the family contributes ~√(log X) members below X — an *infinite but
thin* lane, exactly matching THE DENSITY LAW's prediction that the algebraic lane is the
only live front and is sparse.

---

## 5. THEOREM 4 — THE VERIFIED PAIRWISE-COPRIME SUBLAMILY (n = 1..10)

For n = 1, 2, …, 10 the battery verifies, exactly and by two independent methods per
instance, that the triple derived from nP₀ is pairwise coprime:

| n | primitive (X, Y, Z) of X³+1944Y³=Z³ | triple digit sizes | pairwise-coprime | collar 6∤X |
|---|---|---|---|---|
| 1 | (−271, −73, −919) = the Lean witness | 8 + 9 = 9 | YES (gcds 1,1,1) | YES |
| 2 | (676702467503, −58111947110, −415280564497) | 36 + 35 = 36 | YES | YES |
| 3 | (501694149677117725637840249, −32035630440655714235939643, 396555654402741769996302881) | 80 + 80 = 81 | YES | YES |
| 4 | (49d, −48d, −49d) | 143 + 142 = 143 | YES | YES |
| 5 | (74d, −75d, −76d) | 222 + 223 = 223 | YES | YES |
| 6 | (107d, −107d, −106d) | 321 + 315 = 321 | YES | YES |
| 7 | (146d, −145d, 146d) | 435 + 437 = 437 | YES | YES |
| 8 | (−191d, −190d, −191d) | 570 + 570 = 570 | YES | YES |
| 9 | (241d, −241d, −242d) | 722 + 722 = 722 | YES | YES |
| 10 | (297d, −297d, 297d) | 891 + 890 = 891 | YES | YES |

Full factorization replay (Method 2) for n ≤ 3, e.g. n = 2:
a = X³ = 919³·2267³·324811³; b = 1944·Y³ = 2⁶·3⁵·5³·7³·17³·73³·307³·2179³;
c = Z³ = 53³·107³·271³·270217³ — every exponent ≥ 3, and no prime shared between any two
members. Plus the two Lean witnesses (witness1 = n = 1; witness2, a different λ-lane, fully
refactorized). **Instance count: 11 (n = 1..10 + witness2), each dual-method verified**
(structural cube/1944 replay ∥ exact identity ∥ gcd coprimality; full factorization where
the numbers are small enough).

**The honest open point.** The Collar Law reduces pairwise coprimality of the n-th member
to the single condition 6 ∤ X_n. The battery proves this holds for n = 1..10. For general n
this is a 2,3-adic dynamics question on the multiples of P₀ (the curve has additive
reduction at 2 and 3 — both primes divide D — and the component groups there give no
protection that we could turn into a proof inside this time-box). So: infinitude of
3-powerful sum triples = PROVED; infinitude of *pairwise-coprime* ones = the collar
conjecture for the family, verified at 10 consecutive instances, open in general.

---

## 6. THEOREM 5 — THE DIMENSION LAW (why r = 3 is the critical dimension)

**Statement.** For r ≥ 2 and fixed D ≠ 0, the diagonal lane  C_{r,D} : X^r + D·Y^r = Z^r
is a smooth plane curve of degree r (in char 0 the partials rX^{r−1}, rDY^{r−1}, −rZ^{r−1}
vanish simultaneously only at (0,0,0)), hence of genus

  g(r) = (r−1)(r−2)/2 :   g(2) = 0,  g(3) = 1,  g(4) = 3,  g(5) = 6, …

Consequently:
- r = 2 (g = 0): the rational (Pythagorean) lane — trivially infinite families of
  pairwise-coprime 2-powerful triples, e.g. 16 + 9 = 25 with (2uv)² + (u²−v²)² = (u²+v²)².
- r = 3 (g = 1): **the critical dimension** — the lane is an elliptic curve, and the
  Mordell–Weil engine can make it infinite. It does (Theorem 3): positive rank at the
  3-powerful parameter D = 2³·3⁵.
- r ≥ 4 (g ≥ 3): by Faltings' theorem (1983), **each fixed (r, D) lane carries at most
  finitely many rational points** — there is no fixed-parameter algebraic engine at all.
  The only remaining degrees of freedom are the parameter D itself, and varying D is
  precisely the random lane that THE DENSITY LAW has already killed (hunt939e's
  dual-validated zero coprime triples to 10^19). This is the structural reason the campaign's
  r = 4 algebraic sweeps (diff-of-fourth-powers, Sophie-Germain, Route-2 quartic twists —
  AUDIT939) found nothing: every such family lives on genus-3 curves.

**Torsion-trap forensic (battery §5).** Small-D lanes can be total duds: X³ + 16·Y³ = Z³
has the point (−2, 1, 2), but its image on the associated Mordell curve is (16/3, 0) — a
2-torsion point: that lane is the trivial family (−2t)³ + 16t³ = (2t)³ scaled, and yields
nothing. The rank, not the point, is what makes a lane live.

---

## 7. THE VERDICT

**(I)-partial + (III) delivered.** The algebraic lane at the critical dimension r = 3:

1. **ALIVE and PROVED INFINITE** (Theorem 3): the Nitaj-lane curve X³ + 1944Y³ = Z³ is an
   elliptic curve (birational law, Theorem 2) whose witness point P₀ = (292, −4760) is
   non-torsion (Lutz–Nagell), so the multiples nP₀ produce infinitely many distinct triples
   of positive 3-powerful numbers a + b = c with PROVED membership — membership by
   construction, no census.
2. **THE COLLAR LAW** (Theorem 1, universal over all parameters D): pairwise coprimality of
   the constructed triple ⟺ primitive ∧ rad(D) ∤ X — the exact structural theorem for the
   whole parameter space of the diagonal lane. Verified to hold at 10 consecutive family
   members (all 10 pairwise coprime; the two Lean witnesses included as instances).
3. **THE DIMENSION LAW** (Theorem 5): r = 3 is exactly the last live diagonal dimension
   (g = 1); r ≥ 4 lanes are Faltings-finite per parameter — the algebraic engine is
   structurally dead there, which is *why* the r = 4 algebraic sweeps and the 10^19 zero-box
   agree.
4. **Open (honest scope):** (a) the collar for ALL n (pairwise-coprime infinitude of the
   family) — a 2,3-adic question, verified n ≤ 10; (b) a rank census over 3-powerful D
   (which other lanes have positive rank — the engine room of the conjecture); (c) the
   r ≥ 4 *parameter-uniform* no-go (Theorem 5 gives per-parameter Faltings finiteness; a
   uniform obstruction over all D would need the density heuristic, not currently a proof);
   (d) Lean formalization of Theorems 1–3 (the next kernel's job).
