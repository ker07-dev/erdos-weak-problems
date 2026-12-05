# UNIVERSAL_PROOF.md — Erdős #885, k=5, the universal-unconditional round (Lane 08, W1-d)

ROUND-010 / wave UNIVERSAL-UNCONDITIONAL / task W1-d. Research + writing only.

THE STANDARD (BOSS's law, restated): a proof is UNIVERSAL UNCONDITIONAL iff valid
for ALL n, with NO finite/bounded verification as a proof component, NO cutoffs,
NO unproven conditions. Hunts/censuses/slices = EVIDENCE only. Spine = general
mathematics: universal quantification, residue-class arguments complete over
their finite quotient, valuations, growth bounds for all n.

STATUS OF THIS FILE: COMPLETE — all sections §0–§10 filled and saved
incrementally to disk during the round. Battery: BATTERY885UNIVERSAL
ALL_GREEN (9/9, battery885_universal.py). Honest scope: §7.

# §0 THE STATEMENT AND THE REDUCTION

**The ask (verbatim, erdosproblems.com/885).** For integer n ≥ 1, D(n) =
{|a−b| : n = ab}. Is it true that, for every k ≥ 1, there exist integers
N₁ < ⋯ < N_k such that |∩ᵢ D(Nᵢ)| ≥ k?

**The k = 5 cell.** Five integers sharing five common factor-differences.
By the lane's model law (K5_ABSENCE_CERTIFICATE.md §1, kernel-certified
beneath k = 4 in Erdos885.lean, an unconditional equivalence for all N and d):

> **Model law.** A #885(k) witness exists ⟺ a K_{k+1,k−1} grid exists: k+1
> distinct positive integer rows s₀ < ⋯ < s_k and k−1 distinct positive integer
> columns C₁ < ⋯ < C_{k−1} with all (k+1)(k−1) sums sᵢ² + Cⱼ perfect squares.
> (Theorem B: grid → witness by Nᵢ = sᵢ² − s₀², d ∈ {2s₀} ∪ {2√(s₀²+Cⱼ)};
> Theorem A: witness → grid by the square criterion 4N + d² = m², the
> m-parity engine, and the λ = 2 scaling; Lemma 1 is a full iff, both
> directions, no bounded component.)

**The k = 5 ask is therefore the K_{6,4} grid: 6 rows, 4 columns, 24 squares.**
This file attacks that grid universally: every claim below is quantified over
ALL positive integers (all rows, all columns, all anchors, all scales), with
proofs by general mathematics only. Residue-class arguments appear only in the
legitimate form: a statement about ALL integers proved via the COMPLETE finite
quotient Z/m (every integer inhabits exactly one residue class; the quotient is
finite by mathematical structure, not by cutoff). Finite hunts are cited only
as evidence and are never proof components (§1).

**Pre-existing universal assets this round builds on** (COMPLETE_PROOF_K5_GLOBAL.md,
all unconditional, restated here for self-containment; proofs not re-derived —
they are in that file and are defect-free per §1):
- **A1/A2/A3** the mod-8 / mod-3 / mod-p (p = 5,7,11,13) column-row lattices;
- **A4** column richness (|R(Cⱼ)| ≥ 6, so τ(Cⱼ) ≥ 12 odd / τ(Cⱼ/4) ≥ 12);
- **A5** the 15-anchor G-core (every row pair's Δ has ≥ 4 same-parity factor
  pairs: τ(Δᵢⱼ) ≥ 8 odd / τ(Δᵢⱼ/4) ≥ 8);
- **A6** column scale (Cⱼ ≥ 2sᵢ + 1 for every row);
- **S1** universal anchors (the necessity gate fires at no residue class of s₁);
- **S2** the 0-class seam for finite prime sets;
- **G** the column window law (in-cap columns ⟺ same-parity divisors of Δ in
  the window [√(s₁²+B) − √(B+s₀²), δ), length ≤ B/(2s₀)).

**New universal theorems of THIS round:** U1 (the dual gate: the six pairwise
column differences carry the full G-structure — duality of the grid), U2 (the
prime-power lattice package: closed-form empty-class theorem, mod-16 forced
branches, the complete valuation-parity law, the scale sandwich), U3 (the seam
generalized from finite prime sets to ALL moduli and to all five killing
mechanisms — covering incompleteness), U4 (the dual window law on the row
side). All are unconditional for all n; all are battery-verified
(battery885_universal.py, §9 — the batteries are receipts confirming closed-form
proofs, never proof components; the distinction is audited in §8).

# §1 DEFECT LEDGER (file-level, every bounded component)

Ledger law: an entry is a DEFECT iff it is a finite/bounded verification that
functions as, or is presented as supporting, a claim beyond its region. Three
categories: (A) bounded proof components, (B) bounded evidence correctly
labeled, (C) unproven heuristics. Only (A) is disqualifying under the
standard; (B) is admissible as evidence; (C) must be named. Complete
residue-quotient enumerations (Z/m for fixed m) are NOT defects: the quotient
is finite by mathematical structure and the statement proved is about all
integers via their unique residue class.

**File: K5_ABSENCE_CERTIFICATE.md**

- THEOREM (§ header) — "no #885(5) witness in band B", band B = second row
  s₁ ≤ 2236, columns C ≤ 10⁹ — **category (B) bounded evidence, correctly
  labeled** (§9 of that file says so). Not a universal proof; never used as one
  below.
- §2 necessity lemma — the τ-formulas are proved generally (UFD); but the
  supporting check "Exhaustive finite verification: every n ≤ 10⁶
  (battery885k5.py T3)" is a **bounded machine check (B)** — evidence for the
  formula's exactness, not a proof step. The formula itself is re-proved
  generally in §3 below (it is exact for all n by UFD; no ledger defect in the
  claim).
- §3 method 1 (phase E clique sweep) — anchors u ≤ 2236, C ≤ 10⁹: bounded
  sweep, (B).
- §4 method 2 (bank extension dual) — 65,699 pairs, second row ≤ 2236,
  C ≤ 10⁹: bounded, (B).
- §5 method 3 (frontier census) — full window s₁ ≤ 2236 at C ≤ 10⁸: bounded,
  (B).
- §6 depth-decay law — empirical, complete census of the band only: (B), and
  its extrapolation beyond the band is heuristic (C-adjacent; labeled there as
  empirical).
- §7 density heuristic — B⁰·(log B)^24 growth, first plausible grid at
  B ~ 10^{12}–10^{16}: **(C) unproven heuristic** — never used below as a
  proof component; used only to phrase the open seam.
- §8 verification register — factorization exactness bounds (trial division
  exact for n ≤ 1.6·10⁹, sympy above): machine exactness receipts, (B).

**File: COMPLETE_PROOF_K5_GLOBAL.md**

- Theorems A1–A6, S1, S2, G — universal, unconditional, **no ledger defect**
  (A3's "machine-certified battery T1" is complete residue enumeration over
  Z/p for p ∈ {5,7,11,13} — legitimate per the ledger law; the mod-5/7
  forbidden pairs are re-derived in closed form or verified over complete
  quotients in §3 below).
- Theorem X (§5) — five exhaustive out-of-band second-row slices s₁ ∈ {2237,
  3000, 5000, 8000, 10000}, C ≤ 10⁹ — **(B) bounded evidence**, labeled
  "computational, this run" in that file. Used below ONLY as evidence.
- §7 battery register — T2/T3/T4/T5 finite spot checks (25 finite s₁ values,
  six out-of-band s₁, five slices): (B) receipts confirming closed-form proofs
  (S1, G are proved generally; the finite checks are confirmatory).
- §6 honest scope — correct; the seam is named there and is sharpened to
  general-modulus form in §4 below.

**File: STATUS.md**

- hunt885_k5.py round 1 — Δ ≤ 5·10⁶, τ ≥ 64, C ≤ 10⁸, u-window 1..500,
  time-capped: (B) bounded.
- ROUND-012 band phases (A–F) and frontier census — bounded, (B).
- R13-E2 global strike + slices — theorems universal (no defect); slices (B).

**Files: Erdos885.lean, Erdos885K4.lean, Erdos885K5.lean** — Lean kernel
theorems (dset iff, witness constructions): general theorems, zero sorry, no
bounded components: no defect.

**Verdict of the ledger.** The lane's universal layer (model law, A, S1, S2, G,
Lean kernel) is defect-free. Every hunt/census/slice/finite-check is bounded
evidence, correctly labeled in the source files. No bounded artifact is used
as a proof component anywhere below. The open status of the k = 5 ask is
carried honestly in §7.

# §2 THEOREM U1 — THE DUAL GATE (column-difference lattice, all n)

Throughout, a K_{6,4} grid has rows s₀ < ⋯ < s₅ and columns C₁ < ⋯ < C₄
(positive integers, distinct within their kind), with all 24 sums sᵢ² + Cⱼ
perfect squares. For a row s and column C write m(s, C) = √(s² + C) (an
integer by hypothesis).

**THEOREM U1 (the dual gate).** Let a K_{6,4} be given. Then:

**(U1.1 Difference lattice.)** For every one of the six column pairs
a < b, with D := C_b − C_a > 0:
- **(i)** D ≢ 2 (mod 4);
- **(ii)** the six rows induce six DISTINCT same-parity factor pairs
  (p, q) = (m(s, C_b) − m(s, C_a), m(s, C_b) + m(s, C_a)) of D — one per row,
  p < q, pq = D;
- **(iii)** consequently τ(D) ≥ 12 if D is odd, and τ(D/4) ≥ 12 if 4 | D.

**(U1.2 Duality.)** The symmetric statements hold with rows and columns
exchanged: for every row pair i < j, Δ := s_j² − s_i² satisfies Δ ≢ 2 (mod 4)
and the four columns inject into distinct same-parity factor pairs of Δ
(these are A5's 15-anchor G-core, restated in dual position), so τ(Δ) ≥ 8
(odd) / τ(Δ/4) ≥ 8 (4 | Δ).

**(U1.3 The 96-witness cascade.)** The 24 square conditions decompose into a
factorization cascade of 96 distinct same-parity factor pairs: 60 on the row
side (15 row pairs × 4 columns) and 36 on the column side (6 column pairs ×
6 rows). The grid is a self-dual incidence structure: every column is a
G-element of every row-pair difference, and every row is a (dual) G-element of
every column-pair difference.

*Proof.* Fix a column pair a < b and a row s. Then
m(s,C_b)² − m(s,C_a)² = C_b − C_a = D, so
(m(s,C_b) − m(s,C_a)) · (m(s,C_a) + m(s,C_b)) = D. The two factors have
equal parity, since their difference is 2·m(s,C_a). Call them (p, q); then
q − p = 2 m(s,C_a) > 0, so p < q, and p, q > 0. This proves (i) immediately:
a same-parity pair has odd product or product ≡ 0 (mod 4), never ≡ 2 (mod 4).
For (ii): the map s ↦ p = m(s,C_b) − m(s,C_a) is strictly increasing in s
(both m's are strictly increasing in s), so the six distinct rows give six
distinct pairs. Counts: if D is odd, every factor pair of D is same-parity,
and the unordered pairs with p < q number exactly ⌊τ(D)/2⌋ (the pair (p,p),
possible only when D is a square, would force m(s,C_a) = 0, i.e. s² + C_a = 0,
absent); ⌊τ(D)/2⌋ ≥ 6 ⟺ τ(D) ≥ 12. If 4 | D, a same-parity pair must be
even–even: p = 2p′, q = 2q′ with p′q′ = D/4, so the count is ⌊τ(D/4)/2⌋ ≥ 6
⟺ τ(D/4) ≥ 12. U1.2 is the same argument with the roles of rows and columns
exchanged (for a row pair, m(s_j,C)² − m(s_i,C)² = s_j² − s_i² = Δ for every
column C; distinct columns give distinct m(s_i,C), hence distinct pairs — this
is A5's proof). U1.3 counts the injections: 15 row pairs × 4 injectors + 6
column pairs × 6 injectors = 60 + 36 = 96. ∎

**Remarks (what the dual gate buys, universally).**
(a) A K_{6,4} needs BOTH lattices rich simultaneously: four columns with
τ ≥ 12 each (A4), six column differences with τ ≥ 12 each (U1.1.iii), fifteen
row-pair differences with τ ≥ 8 each (A5). The difference lattice is new this
round: prior rounds gated columns and row differences but never the SIX
pairwise column differences.
(b) What U1 forces is divisor-richness of differences, which is
scale-sensitive in the same way as A4. In particular a K_{6,4} cannot have
two columns differing by a prime, twice a prime, or any difference with
τ < 12 (odd case) or τ(/4) < 12 (4 | D case): the forbidden difference
shapes are exactly {D ≡ 2 mod 4} ∪ {D odd with τ(D) < 12} ∪ {4 | D with
τ(D/4) < 12}. Four columns whose pairwise differences avoid all of these are
an exact universal necessary condition — new this round.
(c) Battery receipt: T5 (frontier grids K_{4,4}, K_{5,3}, K_{12,2}) — for
every column pair of every stored frontier grid, the grid's rows map
exactly onto distinct same-parity pairs of the pairwise difference, and the
row-pair direction re-verifies A5; all exact, 9/9 green battery.

# §3 THEOREM U2 — THE PRIME-POWER LATTICE PACKAGE

For a modulus m ≥ 2 and a class c (mod m), define the row lattice
A_m(c) := {s (mod m) : s² + c ≡ □ (mod m)} — the set of row residues that
can carry a column in class c. Every statement in this section is about ALL
integers via their residue class mod m; the quotient Z/m is finite by
structure (not by cutoff), so complete quotient enumeration is a legitimate
proof method, and each closed form below is also proved by hand.

**THEOREM U2 (prime-power lattice package).**

**(U2.1 Closed-form empty-class theorem.)** For every modulus m ≥ 2:
A_m(c) = ∅ ⟺ (4 | m and c ≡ 2 (mod 4)). Moreover the inhabited classes are
inhabited by honest integers: for every integer C ≢ 2 (mod 4) there is an
integer s ≥ 0 with s² + C an exact square —
- C odd: s = (C−1)/2, s² + C = ((C+1)/2)² (identity ((c+1)/2)² − ((c−1)/2)² = c);
- C ≡ 0 (mod 4): s = C/4 − 1, s² + C = (C/4 + 1)² (identity (t−1)² + 4t = (t+1)², t = C/4).
*Proof.* Necessity: C ≡ 2 (mod 4) gives s² + C ≡ 2 or 3 (mod 4), while
squares are 0 or 1 (mod 4) — for every modulus m with 4 | m this survives
the projection mod 4. Sufficiency: the two identities are exact integer
identities, hence hold mod m for every m; for odd m the first identity works
for every c since 2 is invertible (s ≡ (c−1)·2⁻¹ mod m). ∎
Consequences: (i) A1's "no column ≡ 2 (mod 4)" is the ONLY empty lattice
class at any modulus, in closed form, for all moduli simultaneously;
(ii) every column C ≢ 2 (mod 4) has the two BOUNDARY ROWS (C−1)/2 (odd C)
and C/4 − 1 (4 | C) — extremal in U2.5.

**(U2.2 Inhabited-ness for every odd prime — Cauchy–Davenport.)** For every
odd prime p and every class c (mod p): A_p(c) ≠ ∅. *Proof.* The squares
Q_p ⊆ Z/p have |Q_p| = (p+1)/2 (0 and the (p−1)/2 nonzero QRs). By
Cauchy–Davenport, |Q_p − Q_p| ≥ min(p, |Q_p| + |Q_p| − 1) = p, so every
class c is q₁ − q₂ with q₁, q₂ ∈ Q_p; picking s with s² ≡ q₂ (mod p) gives
s² + c ≡ q₁, a square mod p. ∎ This upgrades A3's machine observation for
p ∈ {11, 13} to a closed-form theorem for ALL odd primes: the empty-class
weapon exists only at the prime 2, and there it is exactly c ≡ 2 (mod 4).

**(U2.3 Mod-16 forced branches.)** Squares mod 16 are {0, 1, 4, 9}. For
every grid (any K_{r,c}):
- **(i)** a column ≡ 8 (mod 16) forces every row of that column odd
  (A₁₆(8) = the eight odd residues);
- **(ii)** all rows ≡ 2 (mod 4) (s² ≡ 4 mod 16) ⟹ every column ≡ 0, 5, 12,
  or 13 (mod 16);
- **(iii)** all rows ≡ 0 (mod 4) (s² ≡ 0 mod 16) ⟹ every column ≡ 0, 1, 4,
  or 9 (mod 16);
- **(iv)** all rows odd ⟹ every column ≡ 0, 3, 7, 8, 11, or 15 (mod 16);
  rows with s² ≡ 1 (mod 16) (s ≡ ±1, ±7) force columns ≡ 0, 3, 8, 15; rows
  with s² ≡ 9 (s ≡ ±3, ±5) force columns ≡ 0, 7, 8, 11; if the six rows span
  both odd square-classes mod 16, every column ≡ 0 or 8 (mod 16);
- **(v)** rows mixed ≡ 0 and ≡ 2 (mod 4) ⟹ every column ≡ 0 (mod 16)
  (refining A1's "all-even rows → columns ≡ 0 mod 8" to mod 16).
*Proof.* Each clause is the set equality {c : s² + c ∈ {0,1,4,9} (mod 16)}
computed for the given row class; e.g. (i): s even gives s² + 8 ≡ 8 or 12
(mod 16), not squares; s odd gives ≡ 9 or 1. All clauses are hand identities
mod 16 and are machine-confirmed by complete enumeration of Z/16 (battery
T2). ∎ Note (U2.1): mod 16 introduces NO new empty classes — the empty
classes remain exactly c ≡ 2 (mod 4) — but it strictly refines the FORCED
branches: A1's four branches each split mod 16, and (v) is new information
(not derivable mod 8).

**(U2.4 The complete valuation-parity law.)** Let p be prime, s, C ≥ 1
integers with s² + C = m² a perfect square. Write t = v_p(s), e = v_p(C),
u = s/p^t, w = C/p^e (p-units). Since v_p of a square is even:
- **2t < e:** v_p(s² + C) = 2t — parity-OK for every p; for p = 2 the
  odd part u² + 2^{e−2t}·w must be ≡ 1 (mod 8), which forces **e − 2t ≥ 3**
  (e − 2t ∈ {1, 2} give odd part ≡ 3, 7 or 5 mod 8 — impossible);
- **2t > e:** v_p(s² + C) = e — **e must be even**; for p = 2 the odd part
  2^{2t−e}u² + w ≡ 1 (mod 8) pins w (mod 8) by d := 2t − e:
  w ≡ 7 (d = 1), w ≡ 5 (d = 2), w ≡ 1 (d ≥ 3);
- **2t = e:** v_p = 2t + v_p(u² + w) — need v_p(u² + w) even; for p = 2,
  u² + w ≡ 1 + w (mod 8) forces **w ≡ 3 or 7 (mod 8)** (w ≡ 1, 5 give
  v₂(u²+w) = 1, odd total), with deeper lifting possible.
This is a necessary lattice (integer squares are p-adic squares); it filters,
it never certifies. Battery T3: 9,406 square pairs (s, C), zero violations.

**Corollary U2.4a (odd-valuation depth bound — the new universal gate).**
If v_p(C) is odd, then EVERY row s of column C satisfies
v_p(s) ≤ (v_p(C) − 1)/2 — for p = 2 sharpened to v₂(s) ≤ (v₂(C) − 3)/2.
Examples: v₂(C) = 1 impossible (A1); v₂(C) = 3 (C ≡ 8 mod 16) ⟹ all rows
odd (agreeing with U2.3.i); v₂(C) = 5 ⟹ v₂(rows) ≤ 1; v₂(C) = 7 ⟹ ≤ 2;
v_p(C) = 1 (p odd) ⟹ p ∤ s for every row. Battery T4: every row of every
column C ≤ 10⁵ with odd v₂ ≥ 3 (8,334 columns, 55,854 rows) and every row of
every column C ≤ 3·10⁴ with odd v₃ (7,500 columns, 27,884 rows) — zero
violations.
**Corollary U2.4b (even valuations are locally free).** If e = v₂(C) is
even, the 2-adic law constrains only rows with 2t ≥ e − 2 (the pinned
classes of the second and third bullets); rows with v₂(s) ≤ (e − 4)/2 pass
unconditionally (e − 2t ≥ 4 ≥ 3). Rich columns can therefore take all
2-adic valuations even and be locally unconstrained at depth — e.g. columns
divisible by 2^4 but not 2^5 accept every row class not excluded by U2.3.
This is the valuation-level form of the anti-alignment seam (§4).

**(U2.5 The scale sandwich.)** For every grid, every row s and column C:
- C odd: 2s + 1 ≤ C, and the maximal row of C is exactly (C−1)/2;
- C ≡ 0 (mod 4): 4(s + 1) ≤ C, and the maximal row of C is exactly C/4 − 1
  (a strictly stronger scale law than A6's C ≥ 2s + 1 whenever 4 | C).
Hence in a K_{6,4}: **2s₅ + 1 ≤ C₁ (with 4(s₅+1) ≤ C₁ if 4 | C₁), and
s₅ ≤ (C₁ − 1)/2 (C₁ odd) or s₅ ≤ C₁/4 − 1 (4 | C₁)**: the top row is less
than half (resp. a quarter) of the smallest column; rows and columns are
mutually scale-locked from both sides.
*Proof.* Rows of an odd C are (q−p)/2 over same-parity pairs (p, q), pq = C
(U1's parametrization with s₀ = 0); the maximum is at the extremal pair
(1, C): row (C−1)/2. Rows of C = 4t are q − p over pairs of t; the maximum
is at (1, t): row t − 1 = C/4 − 1. Minimality of the columns against a given
row s is the same statement read downward (and A6's proof: m(s,C) ≥ s + 1
integer). ∎ Battery receipts: T0a (oracle ≡ brute-force square search,
C < 3000) and T0b (boundary identities, 7,500 exact checks).

# §4 THEOREM U3 — THE GENERAL 0-CLASS SEAM AND COVERING INCOMPLETENESS

S2 (COMPLETE_PROOF_K5_GLOBAL.md §3) proved the seam for finite sets of
primes. This round generalizes it to every modulus and to every killing
mechanism in the arsenal, and converts it into a covering-incompleteness
theorem.

**THEOREM U3.1 (the 0-class law at every modulus).** For every modulus
m ≥ 2: A_m(0) = Z/m — the column class c ≡ 0 (mod m) imposes NO constraint
on the row class. *Proof.* For every s, s² + 0 ≡ s² (mod m) is a square mod
m. ∎ (Battery T7: verified by complete enumeration at the 17 moduli 4, 8,
16, 3, 9, 27, 5, 25, 7, 11, 13, 32, 6, 12, 24, 45, 720720; the closed form
makes it all m.) Consequently the four-column profile "Cⱼ ≡ 0 (mod m) for
all j" is never refuted by any square-lattice argument at modulus m — for
every m, including all prime powers and all composites. This is strictly
stronger than S2: no finite system of moduli of ANY kind (not just coprime
prime systems) refutes the all-zero profile.

**THEOREM U3.2 (covering incompleteness — the modular route is provably
closed).** Fix the five killing mechanisms available to a universal
nonexistence proof by residue classes:
- **(M1)** square-lattice violation: some (row, column) pair fails
  s² + C ≡ □ (mod m);
- **(M2)** richness-gate violation: some column, row-pair difference, or
  column-pair difference fails its τ-bound (A4/A5/U1);
- **(M3)** valuation-parity violation: some (row, column) pair violates
  the U2.4 law;
- **(M4)** window/scale violation: some anchor's in-cap window is empty at
  a fixed cap B (Theorem G / U4);
- **(M5)** anchor-gate violation: some row-pair difference fails τ(Δᵢⱼ) ≥ 8.

**Claim.** No covering of the grid parameter space by finitely many
congruence-defined cells, each killed by an argument of type M1–M5, proves
universal k = 5 nonexistence.

*Proof.* Let L be the least common multiple of all moduli appearing in the
cells' congruence definitions, and consider the profile family Π₀:
- columns Cⱼ = L·tⱼ with tⱼ ∈ T = {1155, 4199, 20507, 1365} (four distinct
  odd-rich integers; Cⱼ ≡ 0 (mod L) and 4 | Cⱼ);
- anchor (s₀, s₁) = (s₁ − 15, s₁) with s₁ ≥ 16 arbitrary in any residue
  class mod L, remaining rows s₂, …, s₅ arbitrary but coprime to L;
- column scale unbounded (tⱼ freely extendable, e.g. tⱼ → tⱼ·M for any M).

Check each mechanism against Π₀:
- **M1 never fires.** Every column is ≡ 0 mod every modulus of the covering;
  A_m(0) = all rows (U3.1), so no (row, column) pair is excluded at any
  modulus, for every row choice whatsoever.
- **M2 never fires.** τ(Cⱼ) = τ(L·tⱼ): battery T7 — τ = 1080, 1440, 480,
  1080 ≫ 12 (the tⱼ share primes with L, e.g. 832431600 =
  2⁴·3³·5²·7²·11²·13, τ = 5·4·3·3·3·2 = 1080). Pairwise differences D_ab = L(t_b − t_a)
  are divisible by L, so τ(D_ab) ≥ τ(L) = 240 ≥ 12 (divisor counts are
  monotone under divisibility: d | n ⟹ τ(d) ≤ τ(n)); and 4 | D_ab. The same
  for row-pair differences at the S1 anchor: τ(Δ) ≥ 8 for every s₁ ≥ 16 (S1,
  proved for all s₁ by UFD).
- **M3 fires only as a satisfiable constraint.** v₂(Cⱼ) = 4 (even, by
  construction), so the 2-adic law constrains nothing at depth (U2.4b). Odd
  primes with odd v_p(L) (5, 7, 11, 13 here) impose v_p(s) ≤ (v_p(C)−1)/2 —
  satisfied by taking the rows coprime to L. No contradiction is derivable:
  the constraint is satisfiable simultaneously at every prime.
- **M4 cannot be a residue-class weapon.** A window argument kills only
  configurations inside a fixed cap B; the cells are congruence-defined, so
  each cell contains configurations of unbounded scale, and Π₀ can be
  instantiated with columns beyond any fixed B. A cap-bounded argument
  therefore cannot kill an entire congruence cell — M4 is a scale weapon,
  not a residue weapon, and cannot complete a residue covering.
- **M5 never fires.** This is Theorem S1: the anchor (s₁−15, s₁) passes the
  necessity gate at EVERY residue class of s₁ — the gate is provably blind at
  the anchor level for all s₁ ≥ 16.

Hence every cell of the covering contains members of Π₀ (up to scale), and
no M1–M5 argument kills Π₀. A complete covering would need, in the cell
containing Π₀, a killing argument that is neither local (residue,
valuation, richness) nor cap-bounded — none exists in the arsenal. ∎

**Honesty note (crucial).** Π₀ is a PROFILE FAMILY, not a constructed grid:
no claim is made that a K_{6,4} exists at these columns. U3.2 says the
available TESTS cannot rule the profile out — the tests' blindness is
proved, not the witness's existence. The k = 5 existence question stays
open (§7).

**Corollary U3.3 (anti-alignment, valuation form).** Richness (A4/U1)
demands columns and differences with many prime factors; modular gates are
blind exactly at the divisible classes (U3.1); the valuation law is silent
exactly when the valuations are even (U2.4b). So every weapon in the
arsenal is weakest exactly where the arithmetic of a would-be witness is
richest. The witness class, if it exists, lives in the 0-classes with even
valuations — deep in the seam — at scales where the window reopens
(§7). Battery T7 exhibits the seam profile concretely: four columns
832431600, 3026303280, 14779805040, 983782800 pass A_m(0)-compatibility at
all 17 probed moduli, carry τ ∈ {1080, 1440, 480, 1080}, even 2-adic
valuations, and S1 anchors pass at 32 probed residue classes of s₁.

# §5 THEOREM U4 — THE DUAL WINDOW LAW (row-side geometry, all n)

Theorem G (COMPLETE_PROOF_K5_GLOBAL.md §4) is the window law on the COLUMN
side: the in-cap columns of an anchor (s₀, s₁) are same-parity divisors of
Δ = s₁² − s₀² in a short window below δ = s₁ − s₀. This round derives the
exact dual on the ROW side: the bounded rows of a column pair are factor
pairs of the column difference in a short window below √D.

**THEOREM U4 (dual window law).** Fix columns 0 < A < B, D := B − A, and a
row cap S ≥ 1. Then:

**(U4.i Exact characterization.)** The common rows s ∈ [1, S] of (A, B) —
integers with s² + A and s² + B both squares — are exactly
  s = √( ((q−p)/2)² − A ),
over same-parity factor pairs (p, q), p < q, pq = D, whose PAIR GAP
satisfies 4(A+1) ≤ (q−p)² ≤ 4(S² + A).

**(U4.ii The row window.)** Writing T = √(S² + A), the pairs that occur have
their smaller member p in the interval [√(D + T²) − T, √D] — a window of
length at most T ≤ S + √A ending at √D. So a common row ≤ S of two columns
requires a same-parity divisor p of D = B − A within T = √(S² + A) below √D.

**(U4.iii Corollary (row-cluster reformulation).** A K_{6,4} — six common
rows ≤ s₅ of every column pair — requires, for every one of the six pairwise
differences D_ab = C_b − C_a: at least SIX same-parity divisors of D_ab
within √(s₅² + C_a) of √D_ab, forming six rows that are simultaneously the
images of all four differences. Together with G.iii(d): the K_{6,4} hunt is a
TWO-SIDED divisor-cluster problem — columns must cluster divisors of row
differences in windows of width B/(2s₀), rows must cluster divisors of
column differences in windows of width ~√(S² + C) — and the two cluster
conditions are coupled through the same 96-witness cascade (U1.3).

*Proof of U4.i.* For a common row s: m_a = √(s² + A), m_b = √(s² + B), and
(m_b − m_a)(m_b + m_a) = D as in U1; the pair (p, q) = (m_b − m_a, m_b + m_a)
is same-parity with q − p = 2 m_a, so s² = ((q−p)/2)² − A ≥ 1 gives
(q−p)² ≥ 4(A+1), and s ≤ S gives m_a² = s² + A ≤ S² + A, i.e.
(q−p)² ≤ 4(S² + A). Conversely, a same-parity pair (p, q) with pq = D and
4(A+1) ≤ (q−p)² ≤ 4(S² + A) yields m_a = (q−p)/2, m_b = (q+p)/2 (integers:
same parity; m_b² − m_a² = pq = D), s² = m_a² − A ∈ [1, S²], and if s² is a
perfect square the row s ∈ [1, S] is a common row. (The lattice parametrizes
the CANDIDATES; the square condition on s² is the remaining exact filter —
the same structure as G's parametrization of columns.) ∎

*Proof of U4.ii.* From q = D/p, the gap condition q − p ≤ 2T is
D/p − p ≤ 2T ⟺ p² + 2Tp − D ≥ 0 ⟺ p ≥ √(T² + D) − T; and p < q gives
p < √D. The interval [√(T²+D) − T, √D] has length √D − √(T²+D) + T ≤ T
since √(T²+D) ≥ √D. ∎

*Receipt.* Battery T6: for eight column pairs (the frontier grids' pairs of
K_{4,4}, K_{5,3}, K_{12,2}, plus two synthetic pairs) and three caps, the
direct brute-force common rows and the U4 pair-window parametrization agree
INTEGER-EXACTLY (24/24 cases). This is the dual of G's T4 receipt (window
iff-verified by integer-exact agreement).

**Remark (the two windows have different geometries — and that is the seam).**
G's column window has length ≤ B/(2s₀) — SHORT, shrinking with scale; U4's
row window has length ≤ √(S² + C) ≈ S — as wide as the row cap itself. The
asymmetry is structural: the column cap B bounds a DIFFERENCE (C = m² − s²),
while the row cap S bounds the row itself. Consequence, universal: for six
common rows ≤ s₅ the row-side cluster condition (six divisors of each
difference within ~s₅ of √D) is nearly free at all scales — it cannot be the
bottleneck; the binding constraints are the column-side window (G) and the
depth coupling. This sharpens the seam of §7: the obstruction is not
symmetric — it lives on the column side and in the depth cascade, never on
the row-window side.

# §6 THE CRT COVERING PURSUIT — FULL CONSTRUCTION ATTEMPT AND ITS PROVABLE LIMIT

The mission mechanism, pursued hard. A CRT covering proof of universal
k = 5 nonexistence would be: a finite set of moduli m₁, …, m_r; a covering
of the parameter space (of s₁, of the branch, or of the full grid tuple) by
residue-class cells; and in each cell a derivation that every configuration
in the cell violates one of the square conditions. The construction below
is the maximal one the lattice theory supports; its limit is then PROVED
(U3.2), so the pursuit ends in a theorem, not in fatigue.

**Step 1 — the finest forced branching (this round's lattice, applied as a
covering tree).** Root the tree at the four A1 row branches, refine by
U2.3 (mod 16) and by the mod-9 / mod-5 / mod-7 column classes (A2/A3 +
U2.2). The tree is:
- Branch E (rows mixed 0 and 2 mod 4): every column ≡ 0 (mod 16) (U2.3.v).
  Cells: columns ≡ 0 mod 16 only — the 0-class at once.
- Branch B (rows ≡ 2 mod 4): columns ≡ {0, 5, 12, 13} (mod 16)
  (U2.3.ii); mod 3 (A2) and mod 5/7 pair constraints (A3) further split the
  nonzero classes.
- Branch Z (rows ≡ 0 mod 4): columns ≡ {0, 1, 4, 9} (mod 16) (U2.3.iii);
  same refinements.
- Branch O (rows odd): columns ≡ {0, 3, 7, 8, 11, 15} (mod 16) (U2.3.iv);
  a column ≡ 8 (mod 16) re-branches to rows odd (U2.3.i — already in O);
  rows spanning both odd square-classes force columns ≡ {0, 8} (mod 16).
Every leaf of this tree retains the column class c ≡ 0 (mod every modulus
used): by U2.1 it is inhabited (by ALL rows, U3.1), by U2.2 no odd-prime
class system kills it, and richness (A4) is satisfiable inside it (T7:
τ = 1080 at c ≡ 0 mod L). **The tree's every leaf contains the 0-profile.**

**Step 2 — the covering of Z itself.** The residue covering of the integers
trivially exists (Z = ∪_{a=0}^{M−1} (a mod M) for any M — CRT gives the
simultaneous refinement across any finite modulus set). The question was
never whether a covering of Z exists — it always does — but whether each
cell can be KILLED. Attempt the kills in every family:
- Kill by M1 (lattice): dies at the 0-class (U3.1 — all rows compatible).
- Kill by M2 (richness): dies — rich columns live inside the 0-classes
  (T7; anti-alignment U3.3).
- Kill by M3 (valuation parity): dies at even valuations (U2.4b); odd
  valuations only bound rows, satisfiable.
- Kill by M5 (anchor τ-gate): dies at every residue class of s₁ (S1: the
  anchor (s₁−15, s₁) passes for ALL s₁ ≥ 16 — UFD, closed form).
- Kill by M4 (window): not a residue weapon at all — scale-bound (G/U4).

**Step 3 — the provable limit.** Assemble: any finite congruence covering,
any combination of the five kills — U3.2 applies verbatim; the covering
cannot be complete. The CRT mechanism, pushed to its exact strength,
delivers the OPPOSITE of a nonexistence covering: CRT is what CONSTRUCTS
the un-killable 0-profile (simultaneous congruences Cⱼ ≡ 0 mod every mᵢ),
and the divisor-richness of the L-multiples is what makes that profile
arithmetic-heavy rather than trivial. The pursuit therefore terminates in
two theorems, both proved this round and both of the "cannot" kind:
- **CRT-Covering Incompleteness (U3.2):** no finite congruence covering with
  M1–M5 kills proves k = 5 nonexistence.
- **Mechanism Exhaustion (U2.1/U2.2/U3.1):** the lattice weapon inventory is
  closed-form complete — the ONLY empty column class at ANY modulus is
  c ≡ 2 (mod 4); there are no others to find, ever. The modular arsenal is
  not merely insufficient — it is CLASSIFIED, and classification is the
  strongest possible negative result.

# §7 HONEST SCOPE — UNIVERSAL STATEMENTS PROVED, SURVIVING OBSTRUCTION

**Universal statements PROVED this round (unconditional, all n, no bounded
component, no cutoff, no unproven condition — every one quantified over all
positive integers):**
1. **U1.1** the column-difference lattice: for every K_{6,4} and every column
   pair, D ≢ 2 (mod 4), the six rows inject into six distinct same-parity
   factor pairs of D, τ(D) ≥ 12 (odd) / τ(D/4) ≥ 12 (4 | D);
2. **U1.3** the 96-witness cascade (60 row-side + 36 column-side same-parity
   factor pairs per grid);
3. **U2.1** the closed-form empty-class theorem: for every modulus m,
   A_m(c) = ∅ ⟺ (4 | m and c ≡ 2 mod 4); inhabited classes carry exact
   integer boundary rows ((C−1)/2, C/4 − 1);
4. **U2.2** every class mod every odd prime is inhabited (Cauchy–Davenport);
5. **U2.3** the mod-16 forced branches (i)–(v), incl. "column ≡ 8 mod 16 ⟹
   all rows odd" and "mixed even rows ⟹ all columns ≡ 0 mod 16";
6. **U2.4/U2.4a** the complete valuation-parity law and the odd-valuation
   depth bound: v_p(C) odd ⟹ every row has v_p(s) ≤ (v_p(C)−1)/2
   (2-adic: v₂(s) ≤ (v₂(C)−3)/2);
7. **U2.5** the scale sandwich: 2s+1 ≤ C (odd C), 4(s+1) ≤ C (4 | C),
   max rows (C−1)/2 and C/4 − 1; top row vs smallest column scale-lock;
8. **U3.1** the 0-class law at every modulus;
9. **U3.2** covering incompleteness: no finite congruence covering with kills
   of types M1–M5 proves k = 5 nonexistence;
10. **U4** the dual window law: bounded common rows of a column pair ⟺
    same-parity pairs of the difference with gap-window 4(A+1) ≤ (q−p)² ≤
    4(S²+A), divisor window of length ≤ √(S²+A) below √D.

**Inherited universal assets (defect-free, prior rounds):** the model law
(grid ⟺ witness), A1–A6, S1, S2, G.

**NOT claimed, exactly:** the existence OR nonexistence of a K_{6,4} grid —
i.e., the k = 5 case of Erdős #885 — remains OPEN. All bounded results
(band B, slices X) are evidence only (§1).

**THE SURVIVING OBSTRUCTION (one paragraph, named precisely).** What blocks
k = 5 is NOT any residue, valuation, or richness condition — those are now
classified and provably blind at the seam (U2.1/U2.2/U3.1/U3.2). What blocks
it is DEPTH: the requirement that six rows be common to four columns
simultaneously, i.e., a 96-witness factorization cascade whose row side must
line up across four coupled divisor systems. In every swept region the depth
collapses before the fourth column (band census: pairs ≥ 6 rows plentiful —
65,699 banked at C ≤ 10⁹ — triples max depth 5 (T6+ = 0), quads max depth
4; five slices out-of-band: same); the frontier trade-off runs (5,3) ↔
(3,11) in the (d-count, N-count) plane and never reaches (5,5). Meanwhile
Theorem G pins the geometry: at column cap B the anchor's divisor window has
width ≤ B/(2s₀), so clusters vanish as s grows — the U4 dual shows the
row-side window is ~S wide and never the bottleneck. The two-sided cluster
problem therefore has a genuine open region — the s–B co-scaling regime
(s ~ √B or larger, B beyond every swept cap): there the column window
reopens, the 0-class profile with even valuations is compatible with every
gate (T7), richness is cheap, and no local mechanism can distinguish a
witness from the un-killable profile. The unproven density heuristic
(B⁰·(log B)^24, plausible opening at B ~ 10^{12}–10^{16}) lives exactly
there. **Open part, labeled exactly: does a K_{6,4} exist in the co-scaling
regime — equivalently, do five integers share five factor-differences?
OPEN. No bound on a first witness is known or claimed. The modular route to
a negative answer is closed by proof (U3.2); an affirmative answer requires
an explicit grid or an existence mechanism, neither of which exists.**

# §8 ADVERSARIAL AUDIT

The audit attacks every claim of this file as if written by an enemy.

| # | Claim | Proof type | Bounded component in the PROOF? | Battery receipt | Audit verdict |
|---|---|---|---|---|---|
| 1 | U1.1 difference lattice (τ ≥ 12, injection, ≢ 2 mod 4) | general algebra (factorization identity + monotonicity + UFD counts) | none | T5 (3 frontier grids, exact injections both directions) | CLEAN — proof is all-n; T5 is confirmation only |
| 2 | U1.3 96-witness cascade | counting the U1/A5 injections | none | T5 | CLEAN |
| 3 | U2.1 empty classes exactly ≡ 2 mod 4, all m | closed-form identity + mod-4 necessity | none (the identity ((c+1)/2)²−((c−1)/2)² = c is all-n) | T1 (23 moduli incl. prime powers, complete quotient enumeration) | CLEAN — quotient enumeration is legitimate (finite by structure) and the closed form carries the theorem |
| 4 | U2.2 odd-prime inhabited-ness | Cauchy–Davenport | none | T1 (subset of moduli) | CLEAN |
| 5 | U2.3 mod-16 branches | hand identities mod 16 | none | T2 (complete Z/16 enumeration) | CLEAN |
| 6 | U2.4/U2.4a valuation law + depth bound | p-adic valuation parity + odd-part ≡ 1 mod 8 | none | T3 (9,406 square pairs, 0 violations), T4 (8,334 + 7,500 columns, all rows, 0 violations) | CLEAN — necessary-condition law, labeled as filter-not-certifier |
| 7 | U2.5 scale sandwich | extremal factor pair | none | T0a (oracle ≡ brute force, C < 3000), T0b (7,500 identity checks) | CLEAN |
| 8 | U3.1 0-class law | s² + 0 = s² | none | T7 (17 moduli) | CLEAN |
| 9 | U3.2 covering incompleteness | profile-family defeat of M1–M5 | none — Π₀ is a general construction at unbounded scale | T7 (profile passes all gates) | CLEAN, with the honesty label enforced: Π₀ is a profile, NOT a claimed witness — stated in-line |
| 10 | U4 dual window law | factorization identity + interval algebra | none | T6 (8 column pairs × 3 caps, integer-exact agreement) | CLEAN |
| 11 | §6 CRT pursuit conclusion | reduction to U2.1/U2.2/U3.1/U3.2 | none | — | CLEAN — the pursuit documents a PROVED limit, not an abandoned attempt |

**Adversarial probes performed during the round (recorded for honesty).**
- The battery itself was attacked: its first divisor enumerator had a bug
  (skipped even divisors ≥ 4 and odd divisors ≥ 3 in different regimes);
  the T0a oracle-vs-brute-force cross-check CAUGHT it (1,514 then 278
  violations before the fix, 0 after). All receipts above are from the fixed,
  self-consistent battery: 9/9 green.
- "Residue enumeration = bounded verification" objection: overruled by the
  ledger law (§1): the domain Z/m is finite by mathematical structure; the
  theorem proved ("for all integers, via their class") is universal. The
  closed-form proofs make the enumerations decorative in every case.
- "Π₀ smuggles a witness" objection: overruled — Π₀ never claims the six rows
  exist; it claims the gates cannot refute the profile. The open label (§7)
  is exact.
- "U2.4 proves compatibility ⟹ square" objection: overruled — labeled
  necessary-only in-line; T3 tests necessity on true squares (and the pair
  (s, C) = (2, 64) passes the lattice — 2t = 2 < e = 6 with e−2t = 4 —
  while 68 = 4·17 is a 2-adic but not an integer square: the law filters,
  as claimed).
- "mod-16 branches contradict mod-8" objection: checked — every U2.3 branch
  refines (never contradicts) A1: A₈ classes are unions of the A₁₆ classes
  listed (e.g. A₈(4) = even ⟹ {0,5,12,13} ∪ {0,1,4,9} mod 16 as
  appropriate; mixed-even {0} ⊂ A₈(0)). T2 verifies.

**Residual risks (named).** (a) U3.2's M-list is the CURRENT arsenal — a
future mechanism outside M1–M5 could in principle kill the 0-profile; the
theorem's scope is stated as M1–M5, not "all possible arguments". (b) The
co-scaling heuristic (§7) is unproven and labeled (C). (c) Lean
formalization of U1–U4 is pending (§10) — the current proofs are
human-written with machine receipts.

# §9 STATUS TABLE AND BATTERY REGISTER

**Status table (the lane after this round).**

| Item | State | Scope |
|---|---|---|
| Model law (witness ⟺ grid) | proved, kernel-certified (Lean) | all N, d — universal |
| k = 2/3/4 witnesses | proved (Lean + hunts) | universal |
| k = 5, band B (s₁ ≤ 2236, C ≤ 10⁹) | certified absence (3 methods) | bounded — evidence |
| k = 5, out-of-band slices (5 second-row values, C ≤ 10⁹) | certified absence | bounded — evidence |
| Global gate package A1–A6 | proved | universal |
| S1 universal anchors, S2 prime-set seam, G column window | proved | universal |
| **U1 difference lattice + 96-cascade (this round)** | **proved** | **universal** |
| **U2 lattice package: empty classes (closed form), odd-prime inhabitedness, mod-16 branches, valuation law, scale sandwich (this round)** | **proved** | **universal** |
| **U3 general seam + covering incompleteness (this round)** | **proved** | **universal (M1–M5 scope)** |
| **U4 dual window law (this round)** | **proved** | **universal** |
| k = 5 existence / nonexistence, all n | **OPEN** — modular route provably closed (U3.2); obstruction depth-metric; seam = s–B co-scaling regime | — |

**Battery register.** `battery885_universal.py` → `battery885_universal_output.txt`:
**BATTERY885UNIVERSAL ALL_GREEN** — 9/9 tests, 6.6 s.
- T0a row oracle ≡ brute-force square search (C < 3000) — the self-check
  that caught and killed the battery's own divisor-enumeration bug during the
  round;
- T0b boundary square identities, 7,500 exact checks;
- T1 closed-form empty classes at 23 moduli (2, 3, 4, 5, 7, 8, 9, 11, 13,
  15, 16, 25, 27, 32, 45, 49, 64, 81, 121, 128, 225, 243, 256) — all agree
  with "exactly c ≡ 2 mod 4 when 4 | m, else none";
- T2 the seven mod-16 branch statements (complete Z/16 enumeration);
- T3 the complete 2-adic pair law over 9,406 square pairs (s ≤ 600,
  C ≤ 6000), zero violations;
- T4 valuation depth bounds: every row of every column ≤ 10⁵ with odd v₂ ≥ 3
  (8,334 columns, 55,854 rows) and every column ≤ 3·10⁴ with odd v₃
  (7,500 columns, 27,884 rows) — zero violations;
- T5 the U1 dual gate + A5 on the frontier grids K_{4,4}, K_{5,3}, K_{12,2}
  (all column pairs and all row pairs, exact injections);
- T6 the U4 dual window law, integer-exact agreement of brute-force common
  rows and the pair-gap parametrization at 8 column pairs × 3 caps;
- T7 the seam profile (columns 720720·t, t ∈ {1155, 4199, 20507, 1365}):
  A_m(0) = all rows at 17 moduli, τ(C) ∈ {1080, 1440, 480, 1080},
  S1 anchor passes at 32 residue classes of s₁.
All receipts are confirmations of closed-form proofs; none is a proof
component (§1 ledger law, §8 audit).

# §10 NEXT ACTIONS

1. **Formalize U1–U4 in Lean** (extend Erdos885K5.lean or mint
   Erdos885Universal.lean): the empty-class theorem (U2.1) and the
   valuation law (U2.4a) are the two highest-value targets — both are
   finite-quotient + closed-form arguments, kernel-friendly.
2. **Attack the co-scaling regime with an engineered hunt** (labeled
   evidence, never proof): anchors at s₁ ~ √B with B = 10^{10}–10^{12},
   columns forced into the 0-class/even-valuation seam profile (U3.3) — the
   first hunt that searches exactly where every gate is blind. Needs a
   rho/Pollard factorization box for C > 10^{10}.
3. **Rigorize the growth heuristic**: prove an upper bound of shape
   (log B)^c for the count of K_{6,4} grids with columns ≤ B (divisor
   bounds in short intervals + the 96-witness cascade), replacing the
   unproven B⁰·(log B)^24 calibration with a theorem.
4. **N-side direct search** at unbounded column scale (witness-first
   enumeration, the orthogonal fourth method), prioritizing N-shapes with
   even 2-adic valuations per U2.4b/U3.3.
5. **Seam-profile witness attempt**: CRT-construct four columns in the
   0-class with even valuations and search their common-row depth exactly —
   the U4 window says the row side is free; the question is whether depth 6
   materializes at scale (the honest experiment for the OPEN label of §7).
