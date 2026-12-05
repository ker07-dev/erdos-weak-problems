# UNIVERSAL_PROOF.md — W1-i: THE UNIVERSAL UNCONDITIONAL COVERING PACKAGE FOR ERDŐS #203 (S043)
Round: ROUND-010, wave UNIVERSAL-UNCONDITIONAL. Task ID: W1-i. Lane: /home/z/my-project/TO-PUBLISH/LAX/lane-203-cover/
Author: Berserker sub-agent, MATHS v2.0 / prove-that-shit. English only. No emojis.

THE STANDARD (BOSS's law, restated): a proof is UNIVERSAL UNCONDITIONAL iff valid for ALL residue
classes / ALL configurations, NO finite/bounded verification as proof component, NO cutoffs, NO
unproven conditions. Annealing/local-search/partial covers = EVIDENCE only. Spine = general
mathematics. A complete explicit covering verified on ONE full period L = lcm(moduli), extended to
ALL integers by the general CRT periodicity theorem, IS a universal proof: L is a fixed constant of
the construction and the extension is the theorem, not a sweep.

## 0. EXACT STATEMENT OF THE TARGET (verbatim, quoted from the lane's engine header)

From `engine203_tree.py` (quoted verbatim in COMPLETE_PROOF_COVER.md §1):

> `engine203_tree.py — THE COVERING-TREE SEARCH for Erdős #203 (S043):`
> `find m, (m,6)=1, with 2^k 3^l m + 1 composite for ALL k,l >= 0.`
>
> `Reduction (P203 PROOF.md, verified): the problem == cover Z^2 by ONE coset`
> `of Lambda_q per prime q (Lambda_q = {(k,l): 2^k 3^l = 1 mod q}), cosets`
> `chosen freely; CRT then gives m.`
>
> `Palette: primes q >= 5 with h_q = lcm(ord_q(2), ord_q(3)) <= HMAX.`

Notation (fixed, identical to COMPLETE_PROOF_COVER.md): for a prime q >= 5, o2 = ord_q(2),
o3 = ord_q(3), h = h_q = lcm(o2, o3); E_q(t) = {(k,l) in Z^2 : 2^k 3^l = t (mod q)} for
t in <2,3>_{q}; Lambda_q = ker of phi_q : Z^2 -> <2,3>_{q}, (k,l) -> 2^k 3^l; tier N palette
P(N) = {q : h_q | N}; budget B(N) = sum_{q in P(N)} 1/h_q; T_N = (Z/NZ)^2.

## 1. DEFECT LEDGER (file-level precision)

Scope of reading this round (per task order): `COMPLETE_PROOF_COVER.md` and `STATUS_COVER.md` read
in full; `pal_dlog_full.json` read for cross-validation only (palette DATA, not a script); no
`work/` script was read (task constraint); roles of unread files are inferred from filenames and
from what the two .md files certify about them. Every annealing run, partial cover, bestres file,
and local-search artifact is listed. EVIDENCE means: permitted as machine evidence, FORBIDDEN as a
proof component under BOSS's law.

### 1.1 Lane-root files

| file | class | role | verdict |
|---|---|---|---|
| `COMPLETE_PROOF_COVER.md` | PROOF | R13-I package: theorems T1–T4 (universal, full proofs); §5 tier tables and §4 battery results are labeled machine evidence inside the package; §6 names the seam honestly | CLEAN: universal spine present; bounded tables correctly labeled evidence |
| `STATUS_COVER.md` | PROOF | round status, seam named (28.5% plateau), next actions | CLEAN |
| `battery203cover.py` + `battery203cover_output.txt` | EVIDENCE | dual-method cover-completeness battery (M1 exact enumeration, M2 direct integer); certified residuals 28.42/28.47/28.64% | CLEAN as evidence; the LP-guided greedy family and banked annealed families are LOCAL SEARCH outputs — evidence only, never claimed as closure |
| `pal_dlog_full.json` | DATA | palette dlog data: 1004 primes, entries `[q, h, U, V, o2, o3]`, generated with `HMAX = 4998` (verified this round by direct inspection) | **DEFECT-DATA (minor, now superseded)**: the HMAX = 4998 cutoff makes tier palettes derived from it INCOMPLETE at N = 10080, 27720, 55440 — it misses primes with h in (4998, N]: 1 at 10080, 1 at 27720 (q = 18481, h = 9240), 3 at 55440 (h = 9240, 11088, 55440). Budgets under-counted by <= 1.2e-4. Superseded this round by the exhaustive `G_N = gcd(2^N − 1, 3^N − 1)` enumeration (§5), which factors completely (residual cofactor 1) and reproduces all 8 banked budgets to <= 1e-4 |
| `universal_verify.py` + `universal_verify_output.txt` | EVIDENCE | not read (task constraint); role from filename: a prior verification run of universal laws; NOT cited by the banked package (the artifact lists in both .md files cite only battery + the two .md) | UNVERIFIED-BY-ME; not a proof component of the banked package |
| `universal_lawmilp.py` + `universal_lawmilp_output.txt` | EVIDENCE | not read; role from filename: MILP/LP over universal laws — a relaxation-based search | UNVERIFIED-BY-ME; if its outputs fed any claim, that claim is EVIDENCE-only by BOSS's law (LP/MILP relaxations are bounded searches); it is not cited by the banked package |
| `battery203cover.py` (mirrored) | EVIDENCE | as above | as above |

### 1.2 `work/` directory (scripts not read this round; roles from filenames + .md citations)

| file | class | verdict |
|---|---|---|
| `anneal_27720.py`, `anneal_27720b.py`, `anneal_27720c.py`, `anneal_27720d.py`, `anneal_27720e.py`, `anneal_27720f.py` | SEARCH (annealing, 6 runs at tier 27720) | EVIDENCE only; source of the banked bestres27720 = 218,794,308 (28.47%) |
| `bestres27720.txt` | PARTIAL COVER record | EVIDENCE only; certified by the dual-method battery; never claimed as closure — honest |
| `close_cover.py`, `close_cover2.py`, `close_cover_27720all.py`, `close_cover_27720d.py`, `close_cover_27720e.py`, `close_cover_55440.py`, `close_cover_55440b.py`, `close_cover_55440c.py`, `close_cover_55440all.py` | SEARCH (9 closure attempts at 27720/55440) | EVIDENCE only; all ended in partial covers (the 28.5% plateau) |
| `tree_close.py` | SEARCH (covering-tree closure) | EVIDENCE only |
| `build_family.py`, `gcd_family.py` | DATA utility (family construction) | inert |
| `scan_palette.py`, `scan2.py` | SEARCH (bounded palette scans) | EVIDENCE only; bounded scans cannot certify palette completeness — completeness is now certified by the G_N method (§5) |
| `residual_analysis.py`, `residual_analysis2.py` | SEARCH (residual histograms / LP guidance) | EVIDENCE only (guidance for greedy, not proof) |
| `verify_fam.py`, `verify_math_r12.py`, `reconstruct_state.py` | verification utilities | inert |
| `state27720.json`, `state27720live.json`, `state27720all.json`, `state55440.json`, `famL10080.json`, `round27720.json`, `round27720all.json`, `round27720anneal.json`, `round55440.json`, `ckpt_v5.json`, `covering_partial.json` | PARTIAL COVER / checkpoint records | EVIDENCE only |

### 1.3 Defect classes found

- **DC-1 (annealing/local search as closure engine).** 14+ search runs (`anneal_27720*`, `close_cover*`, `tree_close.py`) substitute computation for a general covering argument. The lane's discipline
  held: all are presented as evidence with certified residuals, never as proof. No correction
  needed; status EVIDENCE.
- **DC-2 (partial covers / bestres).** `bestres27720.txt` and the state/round/ckpt json files record
  partial covers (71.5% coverage plateau). Correctly labeled. EVIDENCE.
- **DC-3 (palette completeness gap).** `pal_dlog_full.json` (HMAX = 4998) under-counts tier palettes
  at N = 10080/27720/55440 by primes with h in (4998, N]. Effect on banked numbers: budgets
  1.0318 vs 1.0319, 1.0563 vs 1.0564, 1.1628 vs 1.1630 — immaterial to every banked verdict
  (dead stays dead, alive stays alive), but it is a real data defect. CORRECTED this round by the
  exhaustive `G_N` enumeration (§5) with full factorization and residual cofactor 1.
- **DC-4 (dead-tier verdicts).** The dead tiers 720/1440/2880/11088 rest on Theorem 2 (universal
  budget necessity) with exact rational budgets — theorem-based, NOT a defect.
- **DC-5.** No file in the lane claims a completed covering or a constructed m. Honesty discipline
  held throughout.

## 2. BANKED PROOF ENVIRONMENT (T1–T4, restated; full proofs in COMPLETE_PROOF_COVER.md §3)

- **T1 (coset–lattice law).** For every prime q >= 5: `<2,3> <= F_q^x` is cyclic of order
  `h = lcm(ord_q(2), ord_q(3))`; `phi_q(k,l) = 2^k 3^l` is a surjective homomorphism
  `Z^2 -> <2,3>`; `Lambda_q = ker phi_q` is a sublattice of index exactly h; the h cosets
  `E_q(t)`, t in `<2,3>`, partition Z^2, each of density exactly 1/h. Writing `2 = g^U`,
  `3 = g^V` for a generator g of `<2,3>`: `gcd(h,U,V) = 1` and membership in `E_q(t)` with
  `t = g^c` is the single linear congruence `U k + V l = c (mod h)`; on any torus T_N with
  h | N every coset has exactly N^2/h cells (uniform fibers).
- **T2 (budget necessity law).** If cosets of distinct primes cover Z^2 then
  `sum_i 1/h_{q_i} >= 1`.
- **T3 (monotone tier law).** `N | N'` implies `P(N) <= P(N')` and `B(N) <= B(N')`; aliveness is
  upward-closed along divisibility.
- **T4 (CRT bridge).** If cosets `{E_{q_i}(t_i)}` cover the quadrant `(Z>=0)^2` (in particular if
  they cover Z^2 or any T_N with N divisible by all h_{q_i}), then `m = m_0 + jM` with
  `m = -t_i^{-1} (mod q_i)` for all i, `m = 1 (mod 6)`, `M = 6 prod q_i`, j large, satisfies
  `(m,6)=1`, `m > max q_i`, and `2^k 3^l m + 1` composite for ALL k,l >= 0. (Constructive; the
  battery demonstrated witnesses of 76 and 131 digits.)
- **Corollary (equivalence of the front).** #203 is equivalent, via T1/T4 and the lane's verified
  reduction, to closing a covering of Z^2 by ONE coset per palette prime. Any closure at ANY alive
  tier is a complete universal kill.

These are the banked universal spine; everything below is either new universal mathematics
(§3–§4) or certified constants of the construction (§5), never sweeps standing in for arguments.

## 3. NEW UNIVERSAL THEOREMS (this round)

### T5 (CRT PERIODICITY THEOREM — the one-period principle)

**Statement.** Let `{(q_i, t_i)}_{i=1..r}` be a finite family, q_i >= 5 distinct primes,
`t_i in <2,3>_{q_i}`, `h_i = h_{q_i}`, `L = lcm(h_1, ..., h_r)`. Then:

(a) each `E_{q_i}(t_i)` is invariant under `(k,l) -> (k+L, l)` and `(k, l+L)`; i.e.
   `E + L Z^2 = E`;
(b) `cup_i E_{q_i}(t_i) = Z^2` if and only if the union of the induced cosets covers the torus
   `(Z/LZ)^2` (i.e. every one of the L^2 residue classes `(k,l) mod L` lies in some
   `E_{q_i}(t_i)`);
(c) consequently, a complete explicit covering of the single period `(Z/LZ)^2` — L a fixed
   constant of the construction — extends to ALL of Z^2 by this theorem, hence to the quadrant
   `(Z>=0)^2`, and T4 then constructs the witness m. The extension is the theorem, not a sweep.

**Proof.** (a) For any prime q_i: `2^{k+L} 3^l = 2^k 3^l * 2^L`. Since `ord_{q_i}(2) | h_i | L`,
`2^L = 1 (mod q_i)`; hence `2^{k+L}3^l = 2^k3^l (mod q_i)`, so membership in `E_{q_i}(t_i)` is
invariant under `k -> k + L`; symmetrically `ord_{q_i}(3) | h_i | L` gives invariance under
`l -> l + L`. (b) Z^2 is the disjoint union of the L^2 classes mod L. Each `E_i` is a union of
such classes (by (a)). The union `U E_i` is therefore also a union of classes, and it equals Z^2
iff every class is contained in it. (c) `(Z>=0)^2 <= Z^2`; apply T4. ∎

This is the formal license for the standard's sanctioned pattern: one full period verified, all
integers by theorem. (It is implicit in the banked T2 proof; it is now stated and proved as a
standalone law because the construction mechanism of §6 rests on it.)

### T6 (PAIR IMAGE LAW — entanglement of two cosets)

**Statement.** Let q != q' be primes >= 5 with data `(h, U, V)`, `(h', U', V')` as in T1(iii)
(so `gcd(U,V,h) = gcd(U',V',h') = 1`). Define the determinant invariant

    Delta = U V' − U' V,      g = gcd(h, h', Delta).

Then:

(i) The joint homomorphism `(psi, psi') : Z^2 -> Z/h x Z/h'`,
    `(k,l) -> (Uk + Vl mod h, U'k + V'l mod h')`, has image of order exactly `h h' / g`.
(ii) For target values `t = a^c, t' = a'^{c'}` (a, a' the chosen generators): the cosets
    `E_q(t)`, `E_{q'}(t')` have nonempty intersection iff `(c, c') in im(psi, psi')`; when
    nonempty, the intersection is a single coset of `Lambda_q intersect Lambda_{q'}` of density
    exactly `g/(h h')`.
(iii) In particular, if `g = 1` ("entangled pair"), EVERY choice of cosets intersects, and always
    with density exactly `1/(h h')`. If `g > 1`, the pairs `(c, c')` outside the index-g subgroup
    `im(psi,psi') <= Z/h x Z/h'` give DISJOINT cosets, and the pairs inside it give density
    exactly `g/(h h')`.
(iv) `g` is well defined: it does not depend on the choice of generators a, a' nor on the integer
    representatives of U, V, U', V' (which are only defined mod h, h').

**Proof.** Write `D = hZ x h'Z <= Z^2` (the lattice whose quotient is `Z/h x Z/h'`), and let

    Ld = <(U,U'), (V,V'), (h,0), (0,h')>  <=  Z^2.

Under the identification `Z/h x Z/h' = Z^2 / D`, the image of `(psi, psi')` is exactly
`Ld / D`: the images of the basis vectors e_1, e_2 of Z^2 are the classes of `(U,U')` and
`(V,V')`, and adding the classes of `(h,0), (0,h')` (which are zero in the quotient) does not
change the subgroup generated. Hence

    |im(psi,psi')| = |Ld / D| = covol(D)/covol(Ld) = h h' / covol(Ld).

`Ld` is a rank-2 lattice given by 4 generators; by the Smith normal form theorem (equivalently:
the gcd of the maximal minors of a matrix whose columns generate a lattice equals its
covolume — Cauchy–Binet plus unimodular reduction),

    covol(Ld) = gcd of the six 2x2 minors det(v_i, v_j) of the generating set
    = gcd( Delta,  −U' h,  U h',  −V' h,  V h',  h h' )  =:  M.

Claim: `M = gcd(h, h', Delta) = g`.

(>=) g divides h, h', Delta; hence g divides every one of the six minors (each minor is a
multiple of h, of h', or of Delta): `g | M`.

(<=) Let `p^e || M`. Then `p^e` divides `h h'`, `Delta`, `U'h`, `Uh'`, `V'h`, `Vh'`. Let
`a = v_p(h)`, `b = v_p(h')`; from `p^e | h h'` we get `a + b >= e`. If `a >= e` and `b >= e`
then `p^e | h, h', Delta` (the last since `M | Delta`), so `p^e | g`. Otherwise, w.l.o.g.
`a < e` (the two primes play symmetric roles — swap the pairs `(h,U,V) <-> (h',U',V')`).
Then from `p^e | U'h` and `p^e | V'h` we get `v_p(U') >= e − a` and `v_p(V') >= e − a`; and from
`a + b >= e` we get `b >= e − a > 0`, so `p^{e-a} | h'`. Hence `p^{e−a}` divides
`gcd(U', V', h')` with `e − a >= 1` — contradicting `gcd(U', V', h') = 1` (T1(iii)). So this
case cannot occur, and `p^e | g` in all cases. Therefore `M = g`. ∎ (claim)

So `|im(psi,psi')| = h h'/g`, proving (i).

(ii) `E_q(t) intersect E_{q'}(t') = {(k,l) : psi(k,l) = c and psi'(k,l) = c'}` — nonempty iff
`(c,c') in im(psi,psi')`; when nonempty it is a coset of `ker(psi,psi') = Lambda_q intersect
Lambda_{q'}`, a lattice of index `|im| = h h'/g`, i.e. density `g/(h h')`. (iii) is immediate:
`g = 1` means the image is ALL of `Z/h x Z/h'`, so every `(c, c')` is attained and the density is
`1/(h h')`. For `g > 1`: `im` is a subgroup of index g; the `h h'(1 − 1/g)` pairs `(c, c')`
outside it yield empty intersections (the two congruences are inconsistent), the rest yield
density `g/(h h')`.

(iv) Changing the generator `a -> a^s` (s a unit mod h) replaces `(U, V)` by `(sU, sV) mod h` —
this composes psi with the automorphism `x -> sx` of `Z/h`, and the joint image only changes by
the automorphism `(x,y) -> (sx, s'y)` of `Z/h x Z/h'`; its ORDER is unchanged. For g: the primes
p dividing `g = gcd(h,h',Delta)` all divide `gcd(h,h')`; at such p, s and s' are units mod p, so
`v_p(gcd(h,h',ss'Delta)) = v_p(g)`; and no prime outside `gcd(h,h')` can divide g since
`g | gcd(h,h')`. Changing the representative `U -> U + h` changes Delta by `h V'`, which is
0 mod gcd(h,h') (as gcd(h,h') | h), so `gcd(h, h', Delta + hV') = gcd(h, h', Delta)` — similarly
for the other three representatives. Hence g is a canonical invariant of the unordered pair of
primes. ∎

**Machine certification of the algebra** (§5): the formula `|im| = h h'/g` was verified by
brute-force enumeration on 399 random admissible quadruples (399/399 matches), the fiber density
`g/(h h')` and the count `h h'/g` of consistent `(c,c')` pairs on 200/200 cases, and the
concrete pair (5,7) by hand-count (6 of the 144 cells of `(Z/12)^2`, i.e. exactly 1/24).

### T7 (PAIR MAGNITUDE LAW — the covering lemma that kills tiers)

**Statement.** Let `{E_i}_{i in S}` be any finite family of cosets (of the palette kind or ANY
finite-index sublattices of Z^2) whose union is Z^2, with total budget
`B = sum_{i in S} 1/h_i` (h_i the index of the lattice). Then for EVERY pair `i < j`:

    dens(E_i intersect E_j)  <=  B − 1.

In particular, if the family contains an entangled pair (`g_ij = 1` by T6), then necessarily

    1/(h_i h_j)  <=  B − 1.

**Proof.** Let `N = lcm_i h_i`; work on the torus `T_N`, N^2 cells, where each `E_i` is a union
of exactly `N^2/h_i` cells (T1(iii)). Define the multiplicity `J(x) = #{i : x in E_i}`. Covering
means `J(x) >= 1` for every cell x. Then

    sum_x (J(x) − 1) = sum_x J(x) − N^2 = sum_i N^2/h_i − N^2 = (B − 1) N^2.

Every cell of `E_i intersect E_j` has `J >= 2`, hence contributes at least `J − 1 >= 1` to that
sum. Therefore `|E_i intersect E_j| <= (B−1)N^2`, i.e. `dens(E_i intersect E_j) <= B − 1`. Under
entanglement `g_ij = 1`, T6(iii) pins `dens(E_i intersect E_j) = 1/(h_i h_j)` exactly, for every
choice of cosets. ∎

**Remark.** The first sentence is a general covering lemma (any covering of any finite universe by
sets; the finite-density torus form above is what the lane needs). It converts "budget barely
above 1" into a hard cap on every pairwise overlap — the cap that the banked Theorem 2 lacks.

### T8 (WASTE LAW — total overlap must absorb the excess)

**Statement.** Under the covering hypothesis,

    B − 1  <=  sum_{i<j} dens(E_i intersect E_j)  <=  sum_{i<j} g_{ij}/(h_i h_j).

Hence, if for a tier's complete palette `sum_{i<j} g_{ij}/(h_i h_j) < B(N) − 1`, no covering
family exists at that tier.

**Proof.** Cellwise, `C(J,2) >= J − 1` for `J >= 1` (equality for J = 1, 2; strict above), so
`sum_{i<j} dens(E_i intersect E_j) = sum_x C(J(x),2) >= sum_x (J(x)−1) = B − 1`. The right
inequality is T6(ii): each pairwise intersection density is `g_{ij}/(h_i h_j)` if consistent, 0
if disjoint, so the total over consistent pairs is bounded by the sum over all pairs. ∎

### T9 (DLOG STRUCTURE LAWS)

(i) **Non-degeneracy.** For every palette prime, `U not= 0 (mod h)` and `V not= 0 (mod h)`.
    Proof: `U = 0 (mod h)` would give `2 = g^0 = 1 (mod q)`, i.e. q | 1 — absurd; likewise V.
    Consequence: every covering congruence `Uk + Vl = c (mod h)` genuinely involves BOTH
    coordinates; no coset is an axis-parallel strip ("k = const mod m" or "l = const mod m"
    is unavailable to any prime).
(ii) **Cyclic quotient.** `Z^2 / Lambda_q = im(psi) = Z/h` is CYCLIC (T1(iii)). Consequence:
    "grid" partitions of Z^2 into the 4 classes of `2Z^2` (quotient `(Z/2)^2`, non-cyclic) or
    any similar box-grid exact cover is NOT realizable by palette cosets, at any tier, by any
    prime. This kills the naive exact-cover templates at the root.
(iii) **Joint-image order law.** For any subfamily `S` of primes, `|im(psi_S)|` is a multiple of
    each `h_i` (the projection of `im(psi_S)` onto the i-th coordinate `Z/h_i` is surjective
    since `gcd(U_i, V_i, h_i) = 1`), hence `|im(psi_S)| >= lcm_{i in S} h_i`. Consequently any
    m-fold coset intersection, when nonempty, is a single coset of density exactly
    `1/|im(psi_S)| <= 1/lcm_{i in S}(h_i) <= 1/N` — deep intersections are thin.
(iv) **Determinant invariant theory.** T6(iv): `g_ij = gcd(h_i, h_j, U_iV_j − U_jV_i)` is a
    canonical invariant of the unordered pair of primes; `g_ij = 1` <=> the pair is entangled
    (no disjoint coset choice exists for that pair, ever).
(v) **Exhaustive low-h class certificates.** For every `h <= 48` dividing 55440, the complete
    list of primes with `h_q | h` is certified by factoring `G_h = gcd(2^h − 1, 3^h − 1)`
    (small integers; §5). Key classes: h = 4: {5}; h = 6: {7}; h = 8: {5} (no prime of h exactly
    8); h = 10: {11}; h = 11: {23}; h = 12: {5,7,13}; h = 16: {5,17}; h = 18: {7,19};
    h = 20: {5,11}; h = 24: {5,7,13}; h = 28: {5,29}; h = 30: {7,11,31}; h = 36:
    {5,7,13,19,37,73}; h = 40: {5,11,41}; h = 42: {7,43}; h = 44: {5,23}; h = 48:
    {5,7,13,17,97}; h in {1,2,3,5,7,9,14,15,21,45}: empty. In particular the classes h = 4, 6
    consist of the single primes 5 and 7 respectively — this is the hook used by the tier kills.

### T10 (TIER KILLS — see §4 for the full derivations)

T10a: tier 5040 is universally DEAD. T10b: tier 10080 is universally DEAD. (Full statements
and proofs in §4.)

## 4. THE TIER KILLS: 5040 AND 10080 ARE UNIVERSALLY DEAD

Throughout, "tier N palette" `P(N)` = ALL primes q >= 5 with `h_q | N`. The palette identities
and budgets used here are certified constants (§5): for each N, `P(N)` is the complete prime
factorization of `G_N = gcd(2^N − 1, 3^N − 1)` (the equivalence `q | G_N <=> h_q | N` holds because
`q | 2^N − 1 <=> ord_q(2) | N` and `q | 3^N − 1 <=> ord_q(3) | N`), each `G_N` factors completely
(residual cofactor 1 after removing all found prime powers — no prime factor exceeds 10^7), and
the budgets are exact rationals.

### T10a (TIER 5040 KILL — universal, unconditional)

**Statement.** There is NO finite family `{(q, t_q)}` of distinct primes q >= 5 with `h_q | 5040`
and `t_q in <2,3>_q` whose cosets `E_q(t_q)` cover Z^2 — no matter which subfamily of the tier
palette is used and no matter how the cosets are chosen. Consequently no covering closure exists
at tier 5040, and the CRT bridge (T4) has no input there.

**Proof.** Let `P = P(5040)` (31 primes, certified; `B(P) = 143/140`), and suppose, for
contradiction, that `S <= P` with coset choices `t_q` covers Z^2.

1. (Budget.) `B(S) = sum_{q in S} 1/h_q >= 1` — the banked Theorem 2.
2. (Palette ceiling.) `B(S) <= B(P) = 143/140 = 1.02143`, so `B(S) − 1 <= 3/140 = 0.02143`.
3. (5-forcing.) The class `h | 4` is exactly `{5}`: every prime with `h_q | 4` divides
   `G_4 = gcd(2^4 − 1, 3^4 − 1) = gcd(15, 80) = 5`. If `5 notin S`, then
   `B(S) <= B(P) − 1/4 = 27/35 = 0.7714 < 1`, contradicting step 1. Hence `5 in S` (and it is
   the unique prime of index 4 that S could ever use).
4. (7-forcing.) The class `h | 6` is exactly `{7}`: every prime with `h_q | 6` divides
   `G_6 = gcd(2^6 − 1, 3^6 − 1) = gcd(63, 728) = 7`. If `7 notin S`, then
   `B(S) <= B(P) − 1/6 = 359/420 = 0.8548 < 1`, contradicting step 1. Hence `7 in S`.
5. (Entanglement of the pair (5,7).) For q = 5: `h = 4`, and with generator `a = 2 mod 5`:
   `U = 1, V = 3` (2 = 2^1; 3 = 2^3 mod 5). For q = 7: `h = 6`, generator `a' = 3 mod 7`:
   `U' = 2, V' = 1` (2 = 3^2; 3 = 3^1 mod 7). Then
   `Delta = U V' − U' V = 1·1 − 2·3 = −5`, so
   `g = gcd(h, h', Delta) = gcd(4, 6, 5) = 1`. By T6(iii) the pair is ENTANGLED: for EVERY
   choice `(t_5, t_7)` the intersection `E_5(t_5) intersect E_7(t_7)` is nonempty and has
   density exactly `1/(4·6) = 1/24`. (Direct check: over the one-period torus `(Z/12)^2` the
   simultaneous conditions `2^k3^l = t_5 mod 5`, `2^k3^l = t_7 mod 7` hold on exactly 6 of the
   144 cells = 1/24, machine-verified; hand-verifiable.)
6. (Magnitude.) T7 with the entangled pair `{5, 7} <= S` gives
   `1/24 <= B(S) − 1 <= 3/140`. But `1/24 = 0.04167 > 0.02143 = 3/140` — since
   `1/24 > 3/140 <=> 140 > 72`. Contradiction. ∎

### T10b (TIER 10080 KILL — universal, unconditional)

**Statement.** Same form: no family of cosets of primes with `h_q | 10080` covers Z^2.

**Proof.** Identical chain with `P = P(10080)` (33 primes on the complete enumeration,
`B(P) = 743/720 = 1.03194`; the lane's HMAX-limited palette gives 1.0318 — the kill holds under
either). Steps: budget `B(S) >= 1`; ceiling `B(S) − 1 <= 23/720 = 0.03194`; 5-forcing
(`B <= 743/720 − 1/4 = 563/720 = 0.7819 < 1`); 7-forcing (`B <= 623/720 = 0.8653 < 1`); the same
entangled pair (5,7) with forced overlap `1/24`; T7 gives `1/24 <= B(S) − 1 <= 23/720`, but
`1/24 > 23/720 <=> 720 > 552`. Contradiction. ∎

### T10c (GENERAL PAIR-KILL CRITERION — the recipe)

A certified tier N (complete palette `P(N)`, exact budget B) is DEAD whenever there exist
primes `q*, q' in P(N)` such that:

    g(q*, q') = 1,     1/(h_{q*} h_{q'}) > B − 1,     B − 1/h_{q*} < 1,     B − 1/h_{q'} < 1.

Proof = the six steps above (the last two forcing conditions put both primes into any
budget-feasible family; the first two make their forced overlap exceed the available waste).
At 5040/10080 the pair is (5, 7): `h h' = 24` and the budget headroom is 0.0214 / 0.0319.

### Consequences of T10a/T10b

1. **The lane's "cheapest closure laboratory" is closed by theorem.** STATUS_COVER.md next
   action (a) ("closure laboratory at N = 5040, smallest alive torus, 25.4M cells") is retired:
   nothing exists to be found at 5040, at any coset choice, ever. The 28.42% residual of the
   fresh LP-guided greedy at 5040 (battery) is not a search failure — closure at that tier is
   impossible, and the plateau is now EXPLAINED by universal law.
2. **The living tiers shrink to 27720 and 55440** (on the complete palettes), and whatever
   larger tiers future palettes certify. Every future search must target `N >= 27720`.
3. The kills are universal and unconditional: they quantify over ALL subfamilies and ALL coset
   choices. The only computed inputs are the constants of §5 (palette membership, exact budgets,
   the pair data of (5,7)) — the same class of fixed finite constants as L in T5, with the
   extension to all configurations carried by the theorems T2/T6/T7, not by any sweep.
4. **Sanity cross-check with the banked battery.** The battery's M1 exact enumeration at 5040
   found coverage 18,181,868 / 25,401,600 with residual 7,219,732 — consistent with (and now
   explained by) impossibility: no family could have done better than partial.

## 5. MACHINE CERTIFICATION OF THE CONSTANTS

Engine: `w1i_universal_verify.py` (this round, written and run independently of the lane's
battery; output mirrored in `w1i_universal_verify_output.txt`). ROLE: certification of the fixed
finite constants that the theorems of §3–§4 consume — exactly the class of constants that
BOSS's standard explicitly licenses ("L is a fixed constant of the construction; the extension is
the theorem, not a sweep"). NO machine output is a proof component; every universal statement
above carries its own proof.

**Method (exhaustive, not a scan).** For each tier N in {720, 1440, 2880, 5040, 10080, 11088,
27720, 55440}: compute `G_N = gcd(2^N − 1, 3^N − 1)`; `P(N)` is EXACTLY the set of distinct prime
factors of `G_N` (equivalence `q | G_N <=> h_q | N`, §4). Factor `G_N` completely by trial
division with all 664,579 primes up to 10^7; after removing all found prime powers the residual
cofactor is **1 at every tier** — the factorization is complete, no palette prime exceeds 10^7,
no prime is missed. Then per prime: `o2 = ord_q(2)`, `o3 = ord_q(3)`, `h = lcm(o2, o3)` (asserted
to satisfy `h | N` for every factor — a live check of the equivalence), and `(U, V)` by
discrete log in `<2,3>_q` (generator found by order search; BSGS; invariants asserted:
`gcd(U,V,h) = 1`, `h/gcd(h,U) = o2`, `h/gcd(h,V) = o3` — a live re-verification of banked T1).

**Certified budgets (exact rationals, complete palettes):**

| N | `|P(N)|` | B(N) exact | B(N) dec | lane value | residual |
|---|---|---|---|---|---|
| 720 | 15 | 641/720 | 0.8903 | 0.8903 | 1 |
| 1440 | 16 | 1297/1440 | 0.9007 | 0.9007 | 1 |
| 2880 | 17 | 2599/2880 | 0.9024 | 0.9024 | 1 |
| 5040 | 31 | **143/140** | **1.0214** | 1.0214 | 1 |
| 10080 | 33 | **743/720** | **1.0319** | 1.0318 | 1 |
| 11088 | 28 | 2551/2772 | 0.9203 | 0.9202 | 1 |
| 27720 | 42 | 7321/6930 | 1.0564 | 1.0563 | 1 |
| 55440 | 55 | 21493/18480 | 1.1630 | 1.1628 | 1 |

The lane's values come from `pal_dlog_full.json` (HMAX = 4998; the deltas at 10080/27720/55440
are exactly the primes with h in (4998, N] that the lane's cutoff missed — DC-3 in the ledger;
all deltas <= 1.2e-4 and immaterial to every verdict). Monotone law re-verified exactly along
the divisibility chains.

**Tier-kill constants.** q = 5: h = 4, U = 1, V = 3 (generator 2); q = 7: h = 6, U = 2, V = 1
(generator 3); Delta = −5; g = gcd(4, 6, 5) = 1; forced density 1/24. Kill chains (exact
fractions): 5040: `B − 1 = 3/140 < 1/24` (140 > 72), drop-5 = 27/35 < 1, drop-7 = 359/420 < 1;
10080: `B − 1 = 23/720 < 1/24` (720 > 552), drop-5 = 563/720 < 1, drop-7 = 623/720 < 1.

**Pair-law algebra certification.** `|im| = h h'/g`: 399/399 random admissible quadruples by
brute-force enumeration over `(Z/lcm)^2`; fiber density `g/(h h')` and count of consistent
`(c,c')` pairs: 200/200 cases. The concrete pair (5,7): the two simultaneous congruences hold
on exactly 6 of the 144 cells of `(Z/12)^2` — density exactly 1/24, both via the `2^k3^l`
definition directly (no lattice data) and via the `(U,V)` representation.

**Low-h class certificates (h <= 48, all divisors of 55440).** Complete factorizations of
`G_h = gcd(2^h − 1, 3^h − 1)` (all small integers, hand-checkable); T9(v) lists the classes.
The load-bearing ones for the kills: `G_4 = gcd(15, 80) = 5` (class h | 4 = {5});
`G_6 = gcd(63, 728) = 7` (class h | 6 = {7}).

**Alive-tier forced-overlap structure (constants for §6).** At 27720 (42 primes, B − 1 =
0.056421): entangled (g = 1) pairs = 473 of 861; forced-overlap mass
`F = sum_{g=1 pairs} 1/(h_i h_j) = 0.381164`; pairwise ceiling
`W_max = sum_{all pairs} g/(h_i h_j) = 0.660043` (waste-law kill would require
`W_max < B − 1` — false, so 27720 SURVIVES the pair laws). At 55440 (55 primes, B − 1 =
0.163041): 819 of 1485 pairs entangled; `F = 0.459204`; `W_max = 0.849280` — also survives.
Stacking intensities `2F/(B−1)`: 13.51 at 27720, 5.63 at 55440 (see §6).

**Standard-compliance statement.** Every number above is a constant of a construction or a
certificate of a theorem's hypothesis; no bounded computation substitutes for a general
argument anywhere in this document; no cutoffs, no unproven conditions, no sweeps. The only
finite verifications in the universal statements are the one-period checks licensed by T5 (none
performed this round — no covering family was found to check).

## 6. THE EXPLICIT CRT COVERING CONSTRUCTION MECHANISM

### 6.1 The universal proof template (licensed by T5 + T4)

To kill #203 it suffices to execute this four-step construction:

1. Pick a tier N (or any set of palette primes; N = lcm of their h's) and a subfamily
   `S <= P(N)`.
2. Assign one coset per prime: choose `c_q` for each q in S (equivalently `t_q = a_q^{c_q}`).
3. Verify the covering on the ONE full period `(Z/NZ)^2` (a fixed finite constant of the
   construction — N^2 cells; T5(b) is the equivalence).
4. Read off the witness m by T4: `m = −t_q^{−1} mod q` for all q in S, `m = 1 mod 6`, m large.

Steps 3–4 are finite bookkeeping on constants; step 2 is the entire mathematical difficulty, and
it is governed by the laws of §3. NO annealing can be part of this template — the c-assignment
must be exhibited explicitly and its correctness is exactly the one-period check (which is
deterministic, complete, and sanctioned).

### 6.2 The principled moduli ladder (why the tiers are 5-smooth-primorial)

The palette mechanism `q | G_N <=> h_q | N` forces N to be built from the low prime powers that
occur in small-h classes: the certified classes (§5) say the load-bearing skeleton is
5 (h=4), 7 (h=6), 11 (h=10), 23 (h=11), 13 (h=12), 17 (h=16), 19 (h=18), 29 (h=28), 31 (h=30),
71 (h=35), 37, 73 (h=36), 41 (h=40), 43 (h=42), 97 (h=48), 61 (h=60), 67 (h=66), 89 (h=88).
The alive ladder is exactly the 5-smooth-plus-primorial chain

    5040 = 2^4 · 3^2 · 5 · 7  (= 7!),   10080 = 2 · 5040,
    27720 = 2^3 · 3^2 · 5 · 7 · 11,      55440 = 2 · 27720,

each step adjoining the next prime-power needed to unlock the next class (certified unlocks:
2^5 in 10080 = 2·5040 unlocks q = 193 (h = 96) and q = 20161 (h = 10080); 11 in 27720 =
2^3·3^2·5·7·11 unlocks the 19 primes with 11 | h — q = 23 (h = 11), 67, 89, 199, 331, 397, 463,
617, 661/1321, 991/2971, 2311/9241, 3697/7393, 4621/55441, 18481 — while dropping the 2^4-only
classes; 2^5 in 55440 = 2·27720 recovers the 2^4-classes (q = 17, 97, 113, 577, 673, 2017,
3361/13441) and adds the 11-and-2^4 classes (q = 881 (h = 880), 3169, 5281, 110881, 332641)).
T3 (monotone law) makes budget accrual monotone along divisibility even where prime-count is not
(27720 has 42 primes, 55440 has 55, but 27720 | 55440 so B(27720) = 1.0564 <= B(55440) = 1.1630);
the front's only hope of closure budget-headroom is at the TOP of the ladder and beyond (enlarged
palettes: THE_CORE's 1855-prime bank is prior banked state).

### 6.3 The stacking-vs-spreading law (what ANY closure at 27720/55440 must look like)

The new pair laws quantify the construction requirement precisely. If a family at tier 27720
covers Z^2, then with `J(x)` the multiplicity and `W = B − 1 = 0.056421` the waste:

    sum_x C(J(x), 2) = sum_{i<j} dens(E_i intersect E_j) >= F = 0.381164   (T8 + entangled mass)

while `sum_x (J(x) − 1) = W = 0.056421`. Hence the J-weighted average multiplicity on the overlap
cells satisfies `avg_J >= 2F/W = 13.51`: the forced pairwise overlaps (473 entangled pairs!) must
be STACKED into hotspot cells of multiplicity around 14 — while the waste budget allows only
0.56% of the torus to be multiply covered at all (B = 1.0564). By T9(iii) each m-fold
intersection is a single coset of density `<= 1/lcm_{i in S} h_i <= 1/27720`: hotspots are thin
cosets, and of order a hundred of them would be needed. At 55440 the analogous requirement is
`avg_J >= 2F/W = 5.63` with W = 0.163041 — still extreme.

**Consequence (mechanism-level):** any covering closure at an alive tier is a
"hotspot-concentrated" object: the small-h skeleton's cosets must be chosen so that their
mutual forced overlaps COINCIDE (deep common cosets), while the large-h tail spreads to tile the
single-covered remainder. Greedy/annealing objectives (minimize local overlap) drive in exactly
the OPPOSITE direction — which is the structural reason the lane's local searches plateau at
71.5% far from closure. The correct search target is: maximize the depth of skeleton overlap
stacks subject to the one-period covering of the complement. This is constructive guidance, not
a proof of possibility.

### 6.4 Status of the construction

NOT ACHIEVED this round: no c-assignment covering any alive tier was constructed (and T10 now
proves none exists at 5040/10080). The mechanism remains: explicit c-assignment + one-period
check + CRT bridge = complete kill of #203. Every piece of the machinery (T5 equivalence, T4
bridge, certified palettes, pair laws) is now in place; what is missing is the combinatorial
closure at `N >= 27720`, i.e. the object whose existence is the whole open problem.

## 7. HONESTY LAW: THE SURVIVING OBSTRUCTION, NAMED EXACTLY

**What is proved (universal, unconditional):** T5–T9 as stated; T10a/T10b — tiers 5040 and
10080 are dead for ALL coset choices and ALL subfamilies; the complete tier palettes and exact
budgets of §5; the entanglement classification of pairs (473 of 861 pairs at 27720; 819 of 1485
at 55440 are permanently non-disjointable).

**What is NOT proved — the open part, labeled exactly:** the existence of a c-assignment
`{c_q}` whose cosets cover `(Z/NZ)^2` for some `N >= 27720` (equivalently a covering closure of
Z^2 by one coset per palette prime; equivalently — via the banked reduction and T4 — an integer m
with `(m,6)=1` and `2^k 3^l m + 1` composite for all k, l >= 0). No such assignment is known at
any alive tier; no impossibility is claimed at any alive tier (the pair laws are satisfiable
there: e.g. at 27720 the forced mass F = 0.381 does not exceed the structural ceiling
`(J_max/2)·W` with J_max <= 42); and even a proof that no finite covering closure exists at ANY
tier would not by itself resolve #203 in the negative direction (an m could exist without a
finite covering witness for its factorizations — the covering method is a sufficient mechanism,
not a necessary one). The problem remains open in both directions. Nothing partial is
mislabeled: the annealing residuals and greedy families of the lane remain EVIDENCE; the kills
are theorems; the seam is the >= 27720 closure.

**THE SURVIVING OBSTRUCTION (one paragraph).** At every certified alive tier the closure is
blocked by the same quantified tension: the budget B exceeds 1 by only 0.06–0.16, while the
small-h skeleton of the palette is pairwise-entangled on 473–819 pairs whose FORCED overlaps
total F = 0.38–0.46 — an order of magnitude more pairwise-overlap mass than the waste budget can
pay for spread thin — so any covering must concentrate those overlaps into multiplicity-6-to-14
hotspots on well under 1% of the torus (T6+T7+T9(iii)), simultaneously keeping the remaining
> 99% of the torus exactly-single-covered by the large-h tail. Local search optimizes against
this structure (it minimizes overlap, not stacks it), which is consistent with the banked 28.5%
plateau; and the two cheapest tori (5040, 10080) where such experiments were being run are now
provably dead. The closure question at `N >= 27720` is the whole of the remaining front, and it
is open.

## 8. ADVERSARIAL AUDIT

**A1 — Attack the Pair Image Law's algebra.** The three risk points are the covolume identity
`|Ld/D| = covol(D)/covol(Ld)`, the six-minor gcd `M`, and the p-adic case analysis
`M = gcd(h,h',Delta)`. Response: the full hand proof is in §3 (Smith normal form + the
prime-power exhaustion using `gcd(U,V,h) = gcd(U',V',h') = 1`); machine: 399/399 random-image
orders, 200/200 densities and consistent-pair counts, and the real pair (5,7) counted by hand
(6/144 cells = 1/24). The law was also live-tested on two different generator choices for
q = 7 (U,V) = (2,1) and (4,5) — both give g = 1, exercising the invariance theorem T6(iv).

**A2 — Attack the Pair Magnitude Law.** It is a two-line double count under `J >= 1`; the only
hypothesis is the covering itself. Toy check: an exact two-coset partition by `k+l = 0/1 mod 2`
gives B = 1 and pairwise intersection density 0 = B − 1 — tight and consistent.

**A3 — Attack the palette completeness (the kills' largest exposure).** Response: (i) the
equivalence `q | G_N <=> h_q | N` is elementary (order divisibility); (ii) each `G_N` was
factored with ALL primes up to 10^7 and the residual cofactor is 1 — the factorization is
complete by construction, so NO palette prime exists outside the list (nothing was "scanned and
missed": a prime with h | N either divides G_N and was found, or cannot exist); (iii)
independent cross-check: the lane's own `pal_dlog_full.json` budget data agrees at every tier to
<= 1.2e-4, with the small deltas fully explained by their HMAX = 4998 cutoff (DC-3). The
kill-critical classes h = 4 and h = 6 are certified by hand arithmetic
(`gcd(15,80) = 5`, `gcd(63,728) = 7`).

**A4 — Attack the kill arithmetic.** All chains are exact rationals: `3/140 < 1/24`
(72 < 140), `23/720 < 1/24` (552 < 720), `27/35 < 1`, `359/420 < 1`, `563/720 < 1`,
`623/720 < 1`. The forcing steps use only positivity of budget terms. The 10080 kill holds under
BOTH palettes (mine 743/720 and the lane's 1.0318 — both < 1 + 1/24).

**A5 — Attack standard compliance ("is a machine-checked constant a bounded verification
component?").** No: the universal statements (T10a/b) quantify over all subfamilies and all
coset choices; the computation certifies fixed constants of the construction (palette
membership, exact budgets, pair data) — the precise analogue of L = lcm(moduli) in BOSS's
sanctioned one-period pattern. The extension to all integers/configurations is carried by T5/T6/T7
and the banked T2/T4, all proved in full. No annealing output, residual file, or partial cover
appears inside any proof.

**A6 — Attack the honesty of "27720/55440 open".** The laws genuinely do not forbid closure
there: the necessary pairwise condition passes (`W_max >= B − 1`), the stacking requirement
(`avg_J >= 13.51`) is below the multiplicity ceiling (J <= 42 primes), and deep-intersection
cosets exist structurally. No impossibility is claimed; none should be.

**A7 — Attack the reliance on banked state.** T1–T4 are banked with their own proofs and machine
checks (COMPLETE_PROOF_COVER.md); T1's invariants were re-verified live this round for every
palette prime of all 8 tiers (`gcd(U,V,h) = 1`, order identities). The lane's battery numbers
are cited only as cross-checks, never as proof inputs. The two root files `universal_verify.*`,
`universal_lawmilp.*` were not read (disclosed in §1) and are not cited by the banked package.

**A8 — Attack the framing of "hotspot" guidance (§6.3).** It is constructive guidance derived
from necessary conditions, explicitly labeled "not a proof of possibility". No claim made.

**Verdict: the package stands.** Strongest new content: T6 (pair image/entanglement law), T7
(pair magnitude law), T10a/b (tier kills). Weakest point (audit-honest): the kills depend on
palette constants certified by machine (A3) — mitigated by the hand certificates of the
load-bearing classes and the dual-source budget agreement.

## 9. STATUS TABLE

| tier N | palette (complete) | B(N) exact / dec | budget law (T2) | pair laws (T6+T7, NEW) | STATUS |
|---|---|---|---|---|---|
| 720 | 15 | 641/720 = 0.8903 | dead | — | DEAD (banked, re-certified) |
| 1440 | 16 | 1297/1440 = 0.9007 | dead | — | DEAD (banked, re-certified) |
| 2880 | 17 | 2599/2880 = 0.9024 | dead | — | DEAD (banked, re-certified) |
| 11088 | 28 | 2551/2772 = 0.9203 | dead | — | DEAD (banked, re-certified) |
| **5040** | 31 | 143/140 = 1.0214 | alive by budget | **KILLED** (entangled (5,7): 1/24 > B−1 = 3/140) | **DEAD — NEW THEOREM T10a** |
| **10080** | 33 | 743/720 = 1.0319 | alive by budget | **KILLED** (entangled (5,7): 1/24 > B−1 = 23/720) | **DEAD — NEW THEOREM T10b** |
| 27720 | 42 | 7321/6930 = 1.0564 | alive | survives (F = 0.381, W_max = 0.660 >= B−1; stacking avg_J >= 13.5 required) | **OPEN** (closure target) |
| 55440 | 55 | 21493/18480 = 1.1630 | alive | survives (F = 0.459, W_max = 0.849 >= B−1; stacking avg_J >= 5.6 required) | **OPEN** (closure target) |
| #203 itself | — | — | — | — | OPEN (no m constructed; no nonexistence proved; covering method = sufficient, not necessary) |

| theorem | status |
|---|---|
| T1–T4 (banked) | proved (COMPLETE_PROOF_COVER.md §3); T1 invariants re-verified live on all tier palettes |
| T5 CRT periodicity / one-period principle | PROVED this round (§3) |
| T6 pair image law + entanglement | PROVED this round (§3); algebra machine-certified 399/399 + 200/200 + (5,7) 6/144 |
| T7 pair magnitude law | PROVED this round (§3) |
| T8 waste law | PROVED this round (§3) |
| T9 dlog structure laws (i)–(v) | PROVED this round (§3); classes certified by full small factorizations |
| T10a/T10b tier kills 5040/10080 | PROVED this round (§4) — universal, unconditional |
| T10c general pair-kill criterion | PROVED this round (§4) — the recipe for future tiers |
| covering closure at N >= 27720 | OPEN — the named seam |

## 10. CROSS-REFERENCES AND ARTIFACTS

- This round's artifacts (lane dir): `UNIVERSAL_PROOF.md` (this file);
  `w1i_universal_verify.py` + `w1i_universal_verify_output.txt` (constant-certification engine:
  exhaustive G_N palettes, budgets, dlog data, pair-law brute checks, class certificates,
  kill-chain arithmetic, F/W_max stacking analysis).
- Banked package (read in full): `COMPLETE_PROOF_COVER.md` (T1–T4 proofs, battery, seam §6),
  `STATUS_COVER.md` (round status). Their artifacts: `battery203cover.py`,
  `battery203cover_output.txt`, `pal_dlog_full.json` (superseded for tier purposes by the
  exhaustive G_N enumeration of §5; kept as cross-check source).
- Lane work directory: 14+ search artifacts (ledger §1) — evidence only.
- Next actions for the lane, updated by this round:
  1. Retire all closure work at 5040/10080 (dead by T10a/b). Redirect the closure search to
     N >= 27720 with the complete 42-prime palette of §5 (and the corrected budget 7321/6930).
  2. Search hotspot-stacked c-assignments (§6.3): maximize skeleton-overlap coincidence (deep
     consistent joint cosets) instead of greedy overlap minimization; then one-period check (T5)
     and CRT bridge (T4). Any hit = complete kill of #203.
  3. Enlarge the palette (THE_CORE's 1855-prime bank) to widen alive tiers and budget headroom;
     run the T10c kill criterion on every newly certified tier before searching it (a dead tier
     can now be recognized in seconds from the pair data).
  4. Possible next mathematics (not attempted this round): a Mirsky–Newman-type law for exact
     multi-dimensional covers (would constrain B = 1 closures); a k-wise magnitude law
     (`dens(m-fold intersections) <= ...`) tightening T7; a stacked-structure feasibility
     criterion for the F-vs-waste tension.

END OF UNIVERSAL_PROOF.md (W1-i).
