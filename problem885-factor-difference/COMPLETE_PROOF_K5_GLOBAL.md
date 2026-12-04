# COMPLETE_PROOF_K5_GLOBAL.md — Erdős #885, k=5, the universal-unconditional strike (Lane 08, R13-E2)

# THE PROBLEM (verbatim, erdosproblems.com/885)

> For integer n ≥ 1, D(n) = {|a−b| : n = ab}. Is it true that, for every
> k ≥ 1, there exist integers N₁ < ⋯ < N_k such that |∩ᵢ D(Nᵢ)| ≥ k?

Notation (lane law, K5_ABSENCE_CERTIFICATE.md §1, kernel-certified beneath
k=4 in Erdos885.lean): a #885(k) witness ⟺ a K_{k+1,k−1} grid — k+1 distinct
positive rows s₀ < s₁ < ⋯ < s_k, k−1 distinct positive columns C₁ < ⋯ < C_{k−1},
all (k+1)(k−1) sums sᵢ² + Cⱼ perfect squares (Theorems A/B: Theorem B maps grid →
witness via Nᵢ = sᵢ² − s₀², d = (2s₀) ∪ (2√(s₀²+Cⱼ)); Theorem A conversely via the
square criterion 4N + d² = m², m-parity engine, λ=2 scaling). **The k=5 ask is the
K_{6,4} grid: 6 rows, 4 columns, 24 squares.** The certified band (three complete
methods): no K_{6,4} with second row s₁ ≤ 2236 and columns C ≤ 10⁹.

# THE MISSION (verbatim) AND THE OUTCOME

Mission: "prove the k=5 obstruction for ALL s₁: a modular/valuation covering that
fires at every residue class of s₁ (the theorem: NO k=5 configuration exists for any
s₁ ≥ 1), or the parametric infinite family (members PROVED), or the classification
theorem. Mechanism: the absence band's three methods share a spine — find it,
generalize to ∞, PROVE the covering is complete. If the full covering needs one
uncovered class, PROVE the class's obstruction separately or honestly name the seam."

**OUTCOME OF THE STRIKE (this round).** The universal strike lands as four
unconditional theorems — **A** (the global gate package: necessary conditions on
every K_{6,4} anywhere, for every s₁ ≥ 1, no band restriction), **S1** (universal
anchors: the necessity gate provably fires at NO residue class of s₁), **S2** (the
0-class seam: no finite modular covering can close k=5 — the seam is PROVEN, not
merely named), **G** (the column window law: the exact ∞-geometry of the hunt) —
plus the computational extension **X** (five exhaustive out-of-band second-row
slices at C ≤ 10⁹: no K_{6,4}, no 6-row triple). The full nonexistence for all s₁ is
**NOT claimed**: S1+S2 prove why the modular strike cannot complete; the obstruction
is depth-metric, and the honest seam is the s–B co-scaling regime (§7). Battery:
`battery885global.py` → `battery885global_output.txt`, **BATTERY885GLOBAL_ALL_GREEN**
(7 tests, 6.9 s, dual-method).

# §0 THE SPINE OF THE THREE METHODS

The band's three complete methods (clique sweep, bank-level extension dual, frontier
census) enumerate the same two primitives: **(i)** the columns of a grid are the
same-parity factor pairs of every pairwise Δ = sⱼ² − sᵢ² (the G-map: C ↔ pair (p, q),
q = Δ/p); **(ii)** a witness is row-set depth — intersections of R(C) (rows of C =
factor-pair differences of C). Method 1 = clique over primitive (i); method 2 =
pair-extension over primitive (ii); method 3 = census over primitive (ii). The kill
in-band was primitive (ii) at depth 6 (no triple of columns ever reached 6 common
rows: T6+ = 0). The global strike below generalizes both primitives to ALL s₁ and
all scales, and proves the exact limit of the strike.

# §1 THEOREM A — THE GLOBAL GATE PACKAGE (unconditional, all s₁ ≥ 1)

**THEOREM A.** Every K_{6,4} grid — 6 distinct positive integer rows s₀ < ⋯ < s₅,
4 distinct positive integer columns C₁ < ⋯ < C₄, all 24 sums sᵢ² + Cⱼ perfect
squares — satisfies all of the following, for every s₁, at every column scale:

**(A1) Column parity and the mod-8 row lattice.** No column is ≡ 2 (mod 4)
(equivalently, no column is ≡ 2 or 6 mod 8). For c = C mod 8 the allowed row
classes are A₈(0) = any; A₈(1) = {s ≡ 0 (mod 4)}; A₈(3) = A₈(7) = {s odd};
A₈(4) = {s even}; A₈(5) = {s ≡ 2 (mod 4)}; A₈(2) = A₈(6) = ∅. Consequently all 24
pairs lie in the lattice and the four columns' residues mod 8 are pairwise
compatible — in particular no mixture of 1 with {3,5,7}, of 5 with {3,7}, of {3,7}
with 4 — and **the six rows share one mod-4 branch: all odd, or all ≡ 0 (mod 4),
or all ≡ 2 (mod 4), or all even (the last with every column ≡ 0 mod 8).**
*Proof.* Squares mod 8 are {0, 1, 4}; for each c ∈ {0,…,7} solve s² + c ∈ {0,1,4}
over s² ∈ {0,1,4} — the six case rows above; c ∈ {2,6} has no solution. The branch
statement follows since A₈(1) = {0,4} (mod 8), A₈(5) = {2,6}, A₈(3) ∪ A₈(7) = odd
are pairwise disjoint and A₈(4) = even ⊇ both even branches. ∎

**(A2) The mod-3 lattice.** A column ≡ 1 (mod 3) forces every row ≡ 0 (mod 3); a
column ≡ 2 (mod 3) forces every row ≢ 0 (mod 3); hence the four columns cannot mix
residues 1 and 2 mod 3. *Proof.* Squares mod 3 are {0,1}: s² + 1 ≡ □ ⟹ s² ≡ 0;
s² + 2 ≡ □ ⟹ s² ≡ 1. ∎

**(A3) The mod-p lattices, p ∈ {5, 7, 11, 13} (machine-certified, battery T1).**
Mod 5: forbidden column pairs (1,3), (2,3), (2,4) (e.g. c ≡ 2 allows rows ±2, c ≡ 3
allows rows ±1 mod 5 — disjoint). Mod 7: forbidden pairs (1,5), (2,3), (4,6). **Mod
11 and mod 13: NO forbidden pairs and NO empty classes — every column residue admits
rows of both parities: the pairwise modular weapon provably degenerates for p ≥ 11.**

**(A4) Column richness.** |R(Cⱼ)| ≥ 6 for every column (the six grid rows are
distinct elements of R(Cⱼ)); hence τ(Cⱼ) ≥ 12 if Cⱼ is odd, and τ(Cⱼ/4) ≥ 12 if
4 | Cⱼ. *Proof.* |R(C)| = ⌊τ(C)/2⌋ (C odd) / ⌊τ(C/4)/2⌋ (C = 4t) — the row oracle
of the certificate §1; ⌊τ/2⌋ ≥ 6 ⟺ τ ≥ 12. ∎

**(A5) The 15-anchor G-core.** For every one of the 15 row pairs (sᵢ, sⱼ), the four
columns are four distinct elements of G(sᵢ, sⱼ); hence Δᵢⱼ = sⱼ² − sᵢ² has ≥ 4
same-parity factor pairs (τ(Δᵢⱼ) ≥ 8 in the odd case; τ(Δᵢⱼ/4) ≥ 8 in the 4 | Δ
case; Δ ≡ 2 (mod 4) impossible). *Proof.* C ↦ (m, m′) = (√(sᵢ²+C), √(sⱼ²+C)) is
injective in C, m′ − m and m′ + m have product Δᵢⱼ and equal parity; distinct
columns give distinct same-parity factor pairs. (This is the certificate's §2
necessity lemma, lifted from the minimal pair to all 15 pairs and stated without any
band restriction.) ∎

**(A6) Column scale.** Every column satisfies Cⱼ ≥ 2s₁ + 1. *Proof.*
m′ = √(s₁² + Cⱼ) > s₁ is an integer, so m′ ≥ s₁ + 1 and
Cⱼ = m′² − s₁² ≥ (s₁+1)² − s₁² = 2s₁ + 1. ∎

# §2 THEOREM S1 — UNIVERSAL ANCHORS (the s₁-covering cannot fire)

**THEOREM S1.** For every integer s₁ ≥ 16 the anchor (s₀, s₁) = (s₁ − 15, s₁)
passes the necessity gate (A5): Δ = 15(2s₁ − 15) is odd and admits at least 4
same-parity factor pairs; in particular τ(Δ) ≥ 8. **Therefore the anchor-level
necessity gate excludes no residue class of s₁ whatsoever — no covering built from
(A5) can fire at every residue class of s₁; the universal modular strike is provably
blind at the anchor level.**
*Proof.* Put v = 2s₁ − 15; v is odd and v ≥ 17 (s₁ ≥ 16). Δ = 15v is odd, so every
factor pair of Δ is same-parity, and the number of unordered pairs is ⌈τ(Δ)/2⌉.
By unique factorization, with g = gcd(v, 15): g = 1 ⟹ τ(Δ) = 4τ(v) ≥ 4·2 = 8;
g = 3 ⟹ Δ = 3²·5·(v/3) ⟹ τ(Δ) ≥ 3·2·2 = 12; g = 5 ⟹ τ(Δ) ≥ 2·3·2 = 12;
g = 15 ⟹ Δ = 3²·5²·(v/15) ⟹ τ(Δ) ≥ 3·3·2 = 18. In all cases τ(Δ) ≥ 8 ⟹ ≥ 4
same-parity pairs, and s₀ = s₁ − 15 ≥ 1. ∎
(Battery T3: verified at the 10 in-band s₁ ∈ {16, 100, 500, 1000, 1500, 1800, 2000,
2100, 2200, 2236} and the 15 out-of-band s₁ ∈ {2237, 2500, 3000, 4000, 5000, 8000,
10⁴, 1.5·10⁴, 2·10⁴, 5·10⁴, 10⁵, 2·10⁵, 3·10⁵, 5·10⁵, 10⁶}.)

# §3 THEOREM S2 — THE 0-CLASS SEAM (modular coverings are provably incomplete)

**THEOREM S2.** Let P be any finite set of primes. The residue profile
"all four columns ≡ 0 (mod p) for every p ∈ P" is compatible with every mod-p
square-compatibility constraint of (A1)–(A3): for any row s and any p ∈ P,
s² + 0 ≡ s² (mod p) is a square. The profile is inhabited by arbitrary distinct
positive columns (Cⱼ = M·tⱼ with M = ∏_{p∈P} p and distinct tⱼ ≥ 1). **Therefore no
covering of the K_{6,4}s by residue-class contradictions modulo a finite set of
primes can be complete: the all-zero column class is never refuted — the universal
modular/valuation nonexistence theorem does not exist as a finite covering. The seam
is PROVEN, not merely unattempted.**
*Proof.* s² mod p is by construction a quadratic residue for every s; adding 0
changes nothing; the lattice constraint for column class 0 is vacuous
(A_M(0) = all row residues — battery T1, verified at every M ∈ {4, 8, 3, 5, 7, 11,
13}). CRT/separate primes give the simultaneous profile. ∎

**The anti-alignment corollary (why the strike is structurally self-defeating).**
Gate (A4) demands rich columns (τ(C) ≥ 12), i.e. columns with many prime factors;
the modular gates (A1)–(A3) are blind exactly at the divisible classes (c ≡ 0 mod
M). Richness pushes columns INTO the seam; the covering's weapon excludes precisely
what the witness's arithmetic requires. Battery T6 exhibits the seam concretely:
the columns {840, 1680, 2520, 3360} pass every modular gate at every probed modulus,
are rich (|R(840)| = 8, τ(840) = 32), and fail only at depth (their common row set
is empty) — gates pass, depth kills. The obstruction that closed the band is
**depth-metric** (the pair→triple collapse), and depth does not lift to residue
classes.

# §4 THEOREM G — THE COLUMN WINDOW LAW (the spine's geometry, generalized to ∞)

**THEOREM G.** Fix an anchor (s₀ < s₁), Δ = s₁² − s₀², δ = s₁ − s₀, and a cap B.

**(G.i) Exact window characterization.** The positive columns C ≤ B of the anchor are
exactly
  C(p) = ((p + Δ/p)/2)² − s₁²  (= ((Δ/p − p)/2)² − s₀²)
over same-parity divisors p of Δ with **p < δ** and **(p + Δ/p)² ≤ 4(s₁² + B)**.

**(G.ii) The window.** The in-cap divisors p lie in the half-open real interval
  [√(s₁² + B) − √(B + s₀²), δ),
whose length is [√(B+s₀²) − s₀] − [√(s₁²+B) − s₁] ≤ √(B+s₀²) − s₀ = B/(√(B+s₀²)+s₀)
≤ **B/(2s₀)**. So an in-cap positive column requires a same-parity divisor of Δ
within B/(2s₀) below δ = s₁ − s₀.

**(G.iii) Corollaries.**
(a) Every positive column ≥ 2s₁ + 1 (this is A6).
(b) For the universal anchor of S1, the p = 5 column is exactly
C = 2(2s₁ − 15)² − 50 = 8s₁² − 120s₁ + 400: **the column scale of a fixed anchor
shape grows quadratically in s₁** (the p = 13 column, when 13 | 2s₁ − 15, is
14((2s₁−15)² − 169)/169 ≈ 0.33s₁² — the best possible).
(c) At B = 10⁹ the universal anchor's in-cap count provably decays to 0 (battery
T3: 4 columns at s₁ = 2237 → 1 at s₁ = 2·10⁴ → 0 for every probed s₁ ≥ 5·10⁴;
window length shrinks as ~B/(2s₁)).
(d) **Divisor-cluster reformulation of the whole hunt:** the four columns of a K_{6,4}
at cap B are four DISTINCT same-parity divisors of Δ = s₁² − s₀² inside ONE window of
width B/(2s₀) ending at δ, together with the 6-row depth condition across their
R-sets. At B = 10⁹ in-band (s₁ ≤ 2236) the window is ≥ 10⁹/4472 ≈ 223,000 wide —
clusters are plentiful, depth fails; at s₁ ≫ √B the window is ~B/(2s₁) wide —
clusters vanish (battery T4: engineered anchors with τ(Δ) ∈ {50, 98, 100, 162} at
s₁ ∈ {10⁵, 10⁶} have 0 (one case: 1) in-cap columns at 10⁹ — even τ(Δ) = 162 does
not place a divisor in a ~500-wide window). The witness must live where both hold —
the s–B co-scaling regime.
*Proof of G.i.* Given C, put m = √(s₀² + C), m′ = √(s₁² + C); then m′² − m² = Δ,
so (m′ − m)(m′ + m) = Δ with both factors of one parity, p = m′ − m, q = m′ + m
gives C = ((p+q)/2)² − s₁², and conversely. Positivity: C = m² − s₀² > 0 ⟺ m > s₀
⟺ q − p > 2s₀ ⟺ p < δ, since f(p) = Δ/p − p is strictly decreasing and
f(δ) = (s₁+s₀) − (s₁−s₀) = 2s₀. The cap is m′² ≤ s₁² + B. ∎
*Proof of G.ii.* p + Δ/p ≤ 2T at T = √(s₁²+B) ⟺ p² − 2Tp + Δ ≤ 0 ⟺
p ∈ [T − √(T² − Δ), T + √(T² − Δ)]; and T² − Δ = s₀² + B. The interval clipped to
p < δ is [T − √(B+s₀²), δ); its length is δ − T + √(B+s₀²) = [√(B+s₀²) − s₀] −
[T − s₁] ≤ √(B+s₀²) − s₀ = B/(√(B+s₀²) + s₀) ≤ B/(2s₀), using T ≥ s₁. ∎
(Battery T4 verifies the iff of G.i/G.ii by integer-exact agreement of the window
test with the direct enumeration at six out-of-band s₁, and the length bound.)

# §5 THEOREM X — THE OUT-OF-BAND SLICES (computational, this run)

**THEOREM X (machine, this run).** For each s₁ ∈ {2237, 3000, 5000, 8000, 10000},
the exhaustive second-row slice — every anchor (s₀, s₁) with 0 ≤ s₀ < s₁, every
positive column C ≤ 10⁹ of each anchor (exact same-parity pair enumeration), full
R(C) row sets, all pair/triple/quad intersections, row-0 variant included —
contains **no K_{6,4}** and **no triple of columns with ≥ 6 common rows**:

| s₁ | s₀ covered | anchors ≥ 4 cols | distinct cols | K_{6,2} pairs (d ≥ 6) | max pair depth | max triple depth | K_{6,4} hits |
|---|---|---|---|---|---|---|---|
| 2237 | [0, 2237) | 1,396 | 8,653 | 30 | 7 | 4 | **0** |
| 3000 | [0, 3000) | 1,450 | 7,625 | 339 | 9 | 4 | **0** |
| 5000 | [0, 5000) | 2,380 | 10,722 | 169 | 9 | 4 | **0** |
| 8000 | [0, 8000) | 3,364 | 12,195 | 212 | 8 | 3 | **0** |
| 10000 | [0, 10000) | 3,843 | 12,550 | 216 | 8 | 4 | **0** |

Read: the certified absence ceiling (second row ≤ 2236, columns ≤ 10⁹) is extended
by five exhaustive second-row slices at the same column cap; the band's kill-point —
the third column never reaches depth 6 — **persists out-of-band**, while pairs stay
plentiful (the depth-decay law of the certificate §6 continues: max pair depth 7–9
per single-second-row slice, no 6-row triple). Engine soundness: the ≥ 4-in-cap-column
gate is exactly the necessity bound (a K_{6,4} at the anchor needs 4 in-cap G-elements);
Δ ≡ 2 (mod 4) anchors have no columns; row-0 anchors handled with the square-column
variant (threshold 5 + C = □). R(C) and G-columns are the certificate's exact
parametrizations; square tests by isqrt; factorizations exact (trial division by
primes ≤ 46000 covers every n ≤ 46000² = 2.116·10⁹ appearing).

# §6 THE HONEST SCOPE

**Claimed (unconditional, every s₁ ≥ 1, every scale — no band restriction):**
Theorems A1–A6 (necessary conditions on every K_{6,4} anywhere), S1 (universal
anchors: the necessity gate fires at no s₁ residue class), S2 (the 0-class seam:
no finite modular covering can prove k=5 nonexistence — proven incompleteness, plus
the anti-alignment corollary), G (the exact column window law, the divisor-cluster
reformulation, and the quadratic column-scale law).

**Claimed (computational, this run, C ≤ 10⁹):** Theorem X — five exhaustive
out-of-band second-row slices; together with the certified band: no #885(5)
witness with second row ≤ 2236 (band) or second row ∈ {2237, 3000, 5000, 8000,
10000} (this run), columns ≤ 10⁹.

**NOT claimed:** nonexistence of k=5 witnesses in general — the parent ask
("for every k") stays OPEN. The band's §7 density heuristic (B⁰·(log B)^24,
first plausible (6,4) grid at column scale ~10^{12}–10^{16}) is CONSISTENT with
Theorem G: at B ~ 10^{12+} the window B/(2s₀) is wide enough again for divisor
clusters, while at B = 10⁹ it collapses for s₁ ≥ ~10⁵. **The named seam:** between
"clusters plentiful" (small s₁ — but depth fails there, T6+ = 0 in-band AND
out-of-band) and "scale large enough for depth" (clusters vanish at fixed B) lies
the s–B co-scaling regime, where neither the modular gates (S2: provably blind at
the 0-classes) nor the window law (G.ii: window ~B/2s₁) nor computation so far
reaches. The universal modular strike does not complete — by proof, not by omission.

# §7 BATTERY REGISTER

`battery885global.py` → `battery885global_output.txt`:
**BATTERY885GLOBAL_ALL_GREEN**, 7 tests, 6.9 s, 70 receipt lines.
T1 modular lattice machine-proof (M ∈ {4,8,3,5,7,11,13}: empty classes, incompatible
column pairs, A_M(0) = all — the seam) · T2 eleven in-band structural points (6
frontier grids: all-squares + G-membership + gates; N-sides of the k2/k3/k4
witnesses, the 5-fold k3 witness, and the 11-chain: brute factor-pair D-sets +
square criterion 4N + d² = m², incl. N₁₁ = 6940454976 without factorization) ·
T3 S1 universal anchors, 10 in-band + 15 out-of-band s₁, with the closed-form
p = 5 column C = 2v² − 50 verified against the G-construction · T4 G window law
iff-verified by integer-exact agreement at six out-of-band s₁, window length ≤ B/2s₀,
five engineered rich anchors (τ(Δ) up to 162) probed at the 10⁹ cap · T5 the five
exhaustive out-of-band slices of Theorem X · T6 seam inhabitation {840, 1680, 2520,
3360} (gates pass, |R(840)| = 8, common rows 0 — depth kills) · T7 dual-method:
sympy divisors/factorint cross-checks (8 identities) + G-construction ≡ direct square
search at anchor (2, 22) over cap 3·10⁵.
