# UNIVERSAL_PROOF.md — Erdős #939 (r-powerful sums, r = 4) — W1-h, ROUND-010, wave UNIVERSAL-UNCONDITIONAL

**Task ID:** W1-h. **Lane:** `/home/z/my-project/TO-PUBLISH/LAX/lane-939-algebraic/`.
**Standard (BOSS's law, binding):** a proof is UNIVERSAL UNCONDITIONAL iff valid for ALL n / ALL cases,
NO finite/bounded verification as a proof component, NO cutoffs, NO unproven conditions. Hunts
(prior hunts reached 10^15, 10^16, 10^19) = EVIDENCE only. Spine = general mathematics: universal
quantification, algebraic identities, descent, congruences valid for all parameters, modular
obstructions valid for all residue classes.

**Artifact discipline:** this file was created as a skeleton and filled section by section; every
section is complete on disk as written. Research + writing only. English only. No emojis.

---

**Contents.** §0 exact statement · §1 sources · §2 defect ledger (file-level) · §3 universal
structure theory (U1–U5) · §4 the 2-adic kernel law (W) · §5 the p-adic kernel filter (PF) and
the no-covering-obstruction theorem (LSC) · §6 descent registry and the genus wall · §7
counting/spacing laws (C4) and the a=1-lane identification (A1') · §8 honesty law: the
surviving obstruction · §9 adversarial audit · §10 status table.

<!-- SECTION 0 -->

## §0. THE EXACT STATEMENT AND DEFINITIONS

**Definition (r-powerful).** An integer n ≥ 1 is *r-powerful* if every prime p | n satisfies
p^r | n, equivalently v_p(n) ∈ {0} ∪ [r, ∞) for every prime p. n = 1 is r-powerful vacuously
(no prime divisors). "4-powerful" = r-powerful with r = 4.

**The target question (verbatim from the campaign's registered corpus statement,**
`FULL_PROOF_CAMPAIGN/P939/PROOF.md` §0 **and** `COMPLETE_PROOF.md` §0**):** do there exist
pairwise-coprime 4-powerful a, b, c with a + b = c? The two poles of the binding contract:
YES = an explicit machine-certified triple; NO = an impossibility theorem over ALL triples.
The r = 4 case is the frontier: r = 2 is trivially YES (9 + 16 = 25, all squares, pairwise
coprime), r = 3 is YES (two certified witnesses; see §1 sources), r = 4 is OPEN in both
directions.

**Standing notation for the whole document.** For a solution we write (a, b, c) with
a + b = c, pairwise coprime, all 4-powerful. The *kernel decomposition* (Theorem U1) writes
a = d1·x^4, b = d2·y^4, c = d3·w^4 with kernels d_i (4th-power-free) and bases x, y, w.
"rad(s)" is the product of the distinct primes dividing s. v_p is the p-adic valuation.

**What a universal unconditional proof of the NO-pole would require:** a mechanism that, for
EVERY pairwise-coprime triple of 4-powerful numbers without size restriction, derives a
contradiction. §3–§7 build and close the candidate mechanisms (valuation laws, CRT covering,
descent, spacing); §8 names exactly what survives.

## §1. SOURCES (read, per mission order — only these)

1. `/home/z/my-project/TO-PUBLISH/LAX/lane-939-algebraic/COMPLETE_PROOF_ALGEBRAIC.md` — the
   r = 3 algebraic-lane verdict (Collar Law, Birational Law, non-torsion/infinitude, Dimension
   Law), with verbatim quotations of AUDIT939_prior_hunt_bug.md and hunt939e.py (the 10^19 box)
   and of the R13-H mission order ("Prior: band 1e15→1e19 dual-validated zero coprime triples;
   census 1e23").
2. `/home/z/my-project/TO-PUBLISH/LAX/lane-939-algebraic/STATUS_ALGEBRAIC.md` — post-battery
   status for the r = 3 lane (banked theorems, honest scope, open fronts).
3. `/home/z/my-project/erdos-weak-problems/FULL_PROOF_CAMPAIGN/P939/PROOF.md` — the r = 4
   campaign brief: target, binding success contract, the vacuous-prior-hunt audit, structure
   theory engine list.
4. `/home/z/my-project/erdos-weak-problems/FULL_PROOF_CAMPAIGN/P939/COMPLETE_PROOF.md` — the
   r = 4 front assembly: theorem board, census engine + completeness proofs, structure theory
   (K, T, Q, F, KR), local obstruction profile (LOC), calibrated heuristic (CAL), named core,
   machine receipts R1–R8, Lean plan, closing statement.

Also present in the lane directory but NOT read (mission discipline: read only what is named):
`battery939alg.py`, `battery939alg_output.txt`, `battery939r4uni.py`,
`battery939r4uni_output.txt`. Their existence is recorded in the ledger (§2, item L0) as
adjacent artifacts; no content of them is used or claimed below.

Adjacent context quoted from the sources (not re-derived here): the r = 3 witnesses
271³ + 2³·3⁵·73³ = 919³ and 3⁴·29³·89³ + 7³·11³·167³ = 2⁷·5⁴·353³; the 10^16/10^19 zero
boxes; the density law and the Dimension Law (genus (r−1)(r−2)/2 of X^r + D·Y^r = Z^r).

<!-- SECTION 2 -->

## §2. DEFECT LEDGER (file-level precision)

Every item below is EVIDENCE ONLY, or a model-level claim, or a subclass-only identity, or a
bounded verification. NONE of them may serve as a proof component of a universal unconditional
theorem. Universal statements proved in §3–§7 are the only bankable content of this document.

- **L0.** Adjacent lane artifacts (existence recorded, not read, per mission discipline):
  `TO-PUBLISH/LAX/lane-939-algebraic/battery939alg.py`,
  `battery939alg_output.txt`, `battery939r4uni.py`, `battery939r4uni_output.txt`.
  Whatever they contain is NOT used or claimed in this document; any future merge must
  re-audit them independently.

### 2.A. Bounded hunts and computational absence certificates

- **L1.** `FULL_PROOF_CAMPAIGN/P939/COMPLETE_PROOF.md`, theorem board rows V15/V16 + §3 run
  table + §7 receipts R1/R5: **zero pairwise-coprime 4-powerful a+b=c with c ≤ 10^15**
  (census 40,048; 180,977,293 coprime pairs; hunt939c.py) and **c ≤ 10^16** (census 73,698;
  600,965,618 coprime pairs; hunt939d.py). Bounded absence certificates — evidence only.
- **L2.** Same file, §1 row CL and §3 "Growth law": census decade table N₄(10^k), k = 8..16
  (463, 905, 1740, 3311, 6235, 11653, 21660, 40048, 73698) with drift of N₄(X)/X^{1/4}
  (4.63 → 7.37). Bounded data; superseded as universal content by Theorem C4 (§7) and by the
  cited sharp asymptotic.
- **L3.** Same file, §1 row A1 + §7 R7: the a = 1 lane empty ≤ 10^16; smallest 4-powerful gap
  13 (243 → 256). Bounded. The universal identification of this lane is Theorem A1' (§7);
  its emptiness is OPEN unconditionally.
- **L4.** Same file, §5.1 LOC + §7 R4: local support tables (mod 16: 9/9; mod 81: 55/55;
  mod 625: 501/501; mod 2401: 2059/2059) and sumset solubility at the 16 tested moduli
  (m ∈ {primes ≤ 31} ∪ {16, 81, 625, 2401, 14641}). Bounded computational certificate of
  obstruction-ABSENCE. **Superseded:** Theorem LSC (§5) proves, for every modulus without
  bound, that no congruence obstruction exists — the bounded LOC data is now redundant as far
  as the kernel-filter formulation goes.
- **L5.** Same file, §5.2: p-adic pre-sieve pass rates over the 180,977,293 coprime pairs
  (2: 86.7%; 3: 87.2%; 5: 88.3%; 7: 90.9%; all four: 59.6% vs random 26.3%), fresh-prime
  law (2.27× boost), (odd,odd) rate 0.0883. Bounded measurement; model input only.
- **L6.** Same file, §5.3 CAL: the calibrated heuristic — E_unif(≤10^15) = 0.8217,
  E_unif(≤10^16) = 0.8233, E_cond = 1.7631, r = 3 model rejection factor ~30
  (E_cond = 64.47 vs 2 observed; Poisson tail ~10^-24), calibrated r = 4 expectation
  ≈ 0.03–0.06 over all sizes. **Model-level, data-derived, explicitly NOT a theorem** (the
  campaign's own label). Directs the campaign; proves nothing.
- **L7.** Same file, §5.4: closest filter-surviving sums c = 97, 113, 209, 307, 337, 499,
  593, 641 (primes/fresh-prime products dying at first fresh prime). Bounded anatomy.
- **L8.** Same file, §7 R2/R6 + §1 W3 + R8: r = 3 sibling hunts (≤ 10^12: 1 hit;
  ≤ 10^13: 2 hits) and the two machine-certified r = 3 witness factorizations. Certified
  instances of the SIBLING problem — evidence, and for r = 3 only, irrelevant to an r = 4
  universal proof.
- **L9.** `TO-PUBLISH/LAX/lane-939-algebraic/COMPLETE_PROOF_ALGEBRAIC.md`, §0 verbatim
  quotations: AUDIT939_prior_hunt_bug.md ("exhaustive box swept to 10^18 and 10^19 and the
  algebraic families … swept far beyond the box"), hunt939e.py ("THE TRUE BOX TO 10^19"),
  R13-H mission order ("Prior: band 1e15→1e19 dual-validated zero coprime triples; census
  1e23"). Bounded hunts: zero to 10^19, census reference 10^23 — evidence only.
- **L10.** `FULL_PROOF_CAMPAIGN/P939/PROOF.md` §2 and COMPLETE_PROOF.md §2: the DOUBLE
  VACUITY audit of the inherited hunt hunt939b.py — its generator multiplied only by p^4,
  so the old "1,777 ≤ 10^13" and "5,622 ≤ 10^15" counts were exactly the perfect-fourth-power
  counts; both prior sweeps re-verified FLT n = 4 and never touched the true r = 4 space.
  Defect of inherited evidence — already corrected by the campaign; recorded here so that no
  future round cites the pre-correction numbers.
- **L11.** `TO-PUBLISH/LAX/lane-939-algebraic/COMPLETE_PROOF_ALGEBRAIC.md` §5 and
  `STATUS_ALGEBRAIC.md` ("verified at 10 consecutive instances, open in general"): the r = 3
  family pairwise-coprimality (collar 6 ∤ X_n) verified for n = 1..10 (11 instances with
  witness2). Bounded instance verification — the campaign's own honest open point (2,3-adic
  dynamics). Not a proof component.
- **L12.** `COMPLETE_PROOF_ALGEBRAIC.md` §4 auxiliary receipts: 17 distinct multiples of P₀,
  reduction orders 2 (mod 5) and 7 (mod 13), height receipt digits(c_n)/n² → 8.91. Bounded
  receipts attached to a genuine proof (Lutz–Nagell is the proof); the receipts themselves are
  evidence.
- **L13.** `FULL_PROOF_CAMPAIGN/P939/COMPLETE_PROOF.md` §8 K2: the planned small-range
  NO-certificate kernel (234 numbers ≤ 10^7, 27,611 pairs) — a bounded sub-range theorem
  design; data-certificate format, not a universal theorem. Also §3 Theorems C and P
  (census/pair-scan completeness proofs): these are proofs ABOUT THE ENGINE for a fixed bound
  X — the completeness is per-run; the verdicts they support are bounded (L1).

### 2.B. Subclass-only algebraic identities and restricted-family results

- **L14.** Lemma F (COMPLETE_PROOF.md §4.4): the all-perfect-fourth-powers subclass is empty
  (FLT n = 4). Subclass-only: valid and universal *within* the subclass, but the subclass
  (kernels all 1) is a measure-zero part of the kernel-triple space.
- **L15.** Euler/Fermat square-area identities (COMPLETE_PROOF.md §6.2 note; §6.3): kernel
  triples (1, 1, t²) are empty by x⁴ + y⁴ = z² having no coprime solutions; (1, 4, 1) and
  (4, 1, 1) empty by the square-area descent. Subclass-only (§6 below gives the exact
  coverage).
- **L16.** Template-A wiring receipt (COMPLETE_PROOF.md §6.2, R5): the single instance
  1·1⁴ + 8·1⁴ = 3² ↔ (U, V) = (8, 16) on V² = U³ − 32U. Instance-level identity; the general
  2-covering correspondence for aX⁴ + bY⁴ = Z² is itself labeled an "open sub-core" by the
  campaign — an unproven condition if used as a lane guarantee.
- **L17.** The Dimension Law (COMPLETE_PROOF_ALGEBRAIC.md §6, Theorem 5): for r ≥ 4 each
  FIXED (r, D) lane is Faltings-finite — per-parameter finiteness, NOT a uniform no-go over
  the kernel-triple space (the campaign's own open item (c): "a uniform obstruction over all D
  would need the density heuristic, not currently a proof"). Faltings is an external deep
  theorem, per-parameter; it does not bound the union over parameters.
- **L18.** The r = 3 lane theorems (COMPLETE_PROOF_ALGEBRAIC.md Theorems 1–3: Collar Law,
  Birational Law, non-torsion infinitude): genuine universal theorems — but of the r = 3
  sibling, not of the r = 4 target. Clean mathematics; wrong exponent; cannot transfer
  (the genus wall, §6).

### 2.C. Clean universal content in the sources (no defect; re-proved/extended here)

Lemma K (kernel decomposition), Lemma T (2-adic dichotomy), Lemma Q (quality law), KR (kernel
reduction), the census-engine completeness method (as engine proofs), the Collar Law (r = 3),
and the birational/non-torsion engine (r = 3) are universal and unconditional in their scopes.
This document re-proves the r = 4 structure theory from scratch (§3), sharpens it (§4, §5:
Theorem W, Theorem PF, Theorem LSC), and adds the counting law C4 and the a = 1-lane
identification (§7).

## §3. UNIVERSAL STRUCTURE THEORY (all n, complete proofs)

Everything in this section is proved for ALL positive integers, no bounds, no cutoffs. U1, U4,
U5 re-prove the campaign's Lemmas K, Q, KR from scratch (independent of the source files); U2
and U3 sharpen them.

### 3.1 Theorem U1 (kernel decomposition — unique)

**Statement.** For every n ≥ 1: n is 4-powerful ⟺ there exist unique integers s ≥ 1 (the
*kernel*) and m ≥ 1 (the *base*) with n = s·m⁴, s 4th-power-free (v_p(s) ≤ 3 for all p), and
rad(s) | m.

**Proof.** (⇐) Let p | n = s·m⁴. If p | m: v_p(n) ≥ 4v_p(m) ≥ 4. If p ∤ m but p | s: the rad
condition rad(s) | m forces p | m — contradiction; so every p | n either divides m (v_p ≥ 4) or
divides s only — impossible by the rad condition. Hence v_p(n) ≥ 4 for every p | n. (⇒) Define
v_p(s) := v_p(n) mod 4 and v_p(m) := (v_p(n) − v_p(s))/4, over all p | n. Then n = s·m⁴ by
unique factorization; s is 4th-power-free since 0 ≤ v_p(s) ≤ 3. If p | s, then v_p(n) ≥ 4 and
v_p(n) ≢ 0 (mod 4), so v_p(n) − v_p(s) is a positive multiple of 4, hence v_p(m) ≥ 1, i.e.
p | m: rad(s) | m. **Uniqueness:** the definitions determine v_p(s) and v_p(m) for every p,
hence s and m. ∎

### 3.2 Theorem U2 (prime-partition law)

**Statement.** Let (a, b, c) be pairwise-coprime 4-powerful with a + b = c, and write the
kernel decompositions a = d1·x⁴, b = d2·y⁴, c = d3·w⁴ (U1). Then for every prime p, exactly
one of the following holds:
  (α) p divides none of the six objects d1, d2, d3, x, y, w;
  (β) p divides base_i and kernel_i of exactly one side i ∈ {a, b, c} (both, i.e. p | d_i and
      p | base_i);
  (γ) p divides base_i only, for exactly one i.
In particular: no prime divides objects belonging to two different sides; the kernels d1, d2,
d3 are pairwise coprime; the bases x, y, w are pairwise coprime; and v_p of the side i equals
v_p(d_i) + 4v_p(base_i), which is ≥ 4 always, and ≥ 5 in case (β).

**Proof.** Fix a prime p. Since gcd(a,b) = gcd(b,c) = gcd(a,c) = 1, p divides at most one of
the sides a, b, c; say it is side i (if none, then p divides no d_i (else p | side_i) and no
base_j (else p | side_j) — case (α)). So p | side_i = d_i·base_i⁴: p | d_i or p | base_i. Case
(β): both p | d_i and p | base_i — allowed; then v_p(side_i) = v_p(d_i) + 4v_p(base_i) ≥
1 + 4 = 5. Case (γ): p | base_i, p ∤ d_i: v_p(side_i) = 4v_p(base_i) ≥ 4. If p | d_i and
p ∤ base_i: then rad(d_i) | base_i (U1) forces p | base_i — contradiction; so this does not
occur. Cross-side exclusion: p | d_i and p | d_j (i ≠ j) would give p | side_i and p | side_j,
contradicting coprimality; p | base_i and p | base_j likewise; p | d_i and p | base_j likewise.
Kernels pairwise coprime and bases pairwise coprime follow. ∎

### 3.3 Theorem U3 (parity law: exactly one even side)

**Statement.** In any pairwise-coprime 4-powerful solution a + b = c, exactly one of a, b, c
is even; the even side is ≡ 0 (mod 16); the two odd sides have odd kernels and odd bases; if the
even side's kernel is odd, its base is even and v_2(even side) ∈ {4, 8, 12, …} (a positive
multiple of 4); if the even side's kernel is even (v_2(d) ∈ {1,2,3}), then by the rad
condition its base is even and v_2(even side) = v_2(d) + 4v_2(base) ≥ 5. Moreover at most one
of the three kernels is even, and at most one of the three bases is even.

**Proof.** If a and b were both even, 2 | gcd(a,b) — excluded; if both odd, c = a + b is even;
if exactly one of a, b is even, c is odd. So exactly one of the three sides is even (two even
sides would share the factor 2). The even side is 4-powerful and even, so v_2 ≥ 4, i.e. ≡ 0
(mod 16). An odd side i has v_2(side_i) = 0 = v_2(d_i) + 4v_2(base_i), forcing v_2(d_i) = 0
and v_2(base_i) = 0: odd kernel, odd base. For the even side, v_2(side) = v_2(d) + 4v_2(base)
≥ 4: if v_2(d) = 0 then 4v_2(base) ≥ 4 ⟹ v_2(base) ≥ 1 (even base, multiple-of-4 valuation);
if v_2(d) = e ∈ {1,2,3} then rad(d) | base forces v_2(base) ≥ 1 and v_2(side) = e + 4v_2(base)
≥ 5. If two kernels were even, two sides would be even — excluded (U2); if two bases were even,
two sides even — excluded. ∎

(This sharpens the campaign's Lemma T: the dichotomy is refined to the kernel/base split, and
"16 | the even side" is located exactly in the kernel structure.)

### 3.4 Theorem U4 (quality law)

**Statement.** rad(abc)⁴ ≤ abc < c³; hence rad(abc) < c^{3/4} and the abc-quality
q = log c / log rad(abc) > 4/3.

**Proof.** Every prime p | abc divides one of the sides, where v_p ≥ 4; so p⁴ | abc for every
p | abc, and rad(abc)⁴ = ∏_{p|abc} p⁴ divides ∏ p^{v_p(abc)} = abc (divisibility across
distinct primes), giving rad(abc)⁴ ≤ abc. Since a, b ≥ 1 and a + b = c, we have a, b ≤ c − 1 <
c, so abc < c³ (indeed ab ≤ (c/2)² < c²). ∎

**Consequence (the scarcity lens, unconditional):** every witness is an abc-hit of quality
> 4/3 — an element of a set no unconditional argument is known to control (§8).

### 3.5 Theorem U5 (kernel reduction — the (4,4,4) frame)

**Statement.** Pairwise-coprime 4-powerful a + b = c exist ⟺ there exist pairwise-coprime
4th-power-free kernels (d1, d2, d3) and pairwise-coprime bases (x, y, w), with the rad
conditions rad(d1) | x, rad(d2) | y, rad(d3) | w, and every prime of the six objects belonging
to a single side (U2), solving

  d1·x⁴ + d2·y⁴ = d3·w⁴   (the (4,4,4) kernel equation),

via a = d1x⁴, b = d2y⁴, c = d3w⁴.

**Proof.** U1 on each side; U2 transfers all coprimalities; the equation is a + b = c divided
through the decompositions. Conversely a solution of the kernel system with the stated
conditions yields sides that are 4-powerful by U1(⇐) and pairwise coprime by U2. ∎

## §4. THEOREM W — THE 2-ADIC KERNEL LAW (universal, new)

This is the full deliverable of the "valuation arguments (powerful ⇒ v_p ≥ 4 — build
parity/valuation contradictions valid for all n)" mechanism: a necessary congruence system on
the KERNELS, valid for every solution of every size.

**Lemma 0 (odd fourth powers mod 16).** For every odd z: z⁴ ≡ 1 (mod 16).
*Proof.* z odd ⟹ z² ≡ 1 or 9 (mod 16) (odd squares are ≡ 1 or 9 mod 16); squaring again,
1² = 1 and 9² = 81 ≡ 1 (mod 16). ∎

### 4.1 Theorem W (the mod-16 kernel law)

**Statement.** Let (a, b, c) be any pairwise-coprime solution of 4-powerful numbers with
a + b = c, kernels (d1, d2, d3), bases (x, y, w). Then:

(i) The two odd sides are congruent to their kernels mod 16: side_i ≡ d_i (mod 16) for each
    odd side i (since its base is odd and base⁴ ≡ 1 mod 16 by Lemma 0).

(ii) Exactly one of the three congruence laws holds, according to the unique even side:
    - **c even** (so a, b odd):  d1 + d2 ≡ 0 (mod 16), i.e. d2 ≡ −d1 (mod 16);
    - **a even** (so b, c odd):  d2 ≡ d3 (mod 16);
    - **b even** (so a, c odd):  d1 ≡ d3 (mod 16).

(iii) The even side contributes 0 (mod 16) (U3); in the "c even" case with d3 even,
      v_2(c) = v_2(d3) + 4v_2(w) ≥ 5 with v_2(w) ≥ 1 forced by rad(d3) | w; with d3 odd,
      v_2(c) = 4v_2(w) ≥ 4; and correspondingly for the other even-side choices.

**Proof.** By U3 exactly one side is even and ≡ 0 (mod 16), and the odd sides have odd kernels
and odd bases. For an odd side i: side_i = d_i·base_i⁴ ≡ d_i·1 = d_i (mod 16) by Lemma 0 —
this is (i). Reduce a + b = c mod 16 in the three cases:
- c even: a + b ≡ 0 (mod 16) ⟹ d1 + d2 ≡ 0 (mod 16) by (i) applied to a and b.
- a even: b ≡ c − a ≡ c (mod 16) ⟹ d2 ≡ d3 (mod 16) by (i).
- b even: a ≡ c − b ≡ c (mod 16) ⟹ d1 ≡ d3 (mod 16) by (i).
(iii) restates U3 with the rad-condition refinement. ∎

### 4.2 Corollary W1 (instant unconditional kills of kernel triples)

The following kernel triples are **unconditionally dead** (no solution of any size), by
Theorem W(ii) alone:

- Any triple with an even d3 and d1 + d2 ≢ 0 (mod 16): e.g. **(1, 1, 2), (1, 1, 4), (1, 1, 6),
  (1, 1, 8), (1, 1, 10), (1, 1, 12), (1, 1, 14)** — all have d1 + d2 = 2 ≢ 0 (mod 16) while
  d3 even forces c even (an even kernel makes its side the even side by U2/U3). In particular
  the "tempting" triple (1, 1, 2) — whose bare equation x⁴ + y⁴ = 2w⁴ has the integer solution
  (1, 1, 1) — is dead once the rad-condition rad(2) | w (i.e. w even) is imposed: 2w⁴ ≡ 0
  (mod 32) forces x⁴ + y⁴ ≡ 0 (mod 32), but odd fourth powers are 1 or 17 (mod 32) so
  x⁴ + y⁴ ∈ {2, 18} (mod 32) when x, y odd, and ≡ {1, 17} when exactly one is even — never 0.
- Any triple with an even d1 and d2 ≢ d3 (mod 16): e.g. **(2, 3, 1), (2, 5, 1), (6, 5, 1),
  (10, 1, 3)** — d1 even forces the a-side even, and then the mod-16 law demands
  d2 ≡ d3 (mod 16); 3 ≢ 1, 5 ≢ 1, 5 ≢ 1, 1 ≢ 3 (mod 16) respectively.
- Symmetrically any triple with an even d2 and d1 ≢ d3 (mod 16).
- Any triple with two even kernels (excluded already by U3's "at most one even kernel").

**The universal sieve content:** Theorem W is a *necessary condition on kernel triples alone*
(the bases enter only through their parity, which U3 fixes). The set of admissible kernel
triples is thus decimated by pure congruence: a triple survives only in one of the forms
  (odd, odd, even) with d1 + d2 ≡ 0 (mod 16);
  (even, odd, odd) with d2 ≡ d3 (mod 16);
  (odd, even, odd) with d1 ≡ d3 (mod 16);
  (odd, odd, odd) with one of the three laws according to which base is even.
Examples of surviving forms: (1, 15, 1) [1 + 15 = 16 ≡ 0]; (2, 1, 1) [1 ≡ 1]; (1, 15, 5);
(3, 13, 1); (5, 11, 1); (7, 9, 1) — all with c even; (2, 17, 1) with d2 ≡ d3 (mod 16): 
17 ≡ 1 (mod 16) ✓.

### 4.3 Corollary W2 (the 2-adic refinement mod 32/64 — no further kernel-level constraint)

Odd fourth powers mod 32 are ≡ 1 or 17, i.e. ≡ 1 (mod 16) with either class mod 32; the
finer classes are absorbed into the FREE choice of the odd bases mod 32 (an odd base can
realize both classes). Hence mod 32 and above impose no further condition on the KERNELS
beyond Theorem W: the 2-adic kernel-level obstruction is exactly the mod-16 law. (The
even side's valuation is separately constrained by U3(iii): v_2 ∈ 4ℤ_{≥1} with odd kernel, or
≥ 5 with ≡ v_2(d) mod 4 — both nonempty families.)

**Audit note (§9 cross-reference):** the mod-16 law kills triples; it does NOT kill the
problem — §5 proves (Theorem LSC) that a kernel triple passes every modulus simultaneously.

## §5. THEOREM PF — THE p-ADIC KERNEL FILTER; THEOREM LSC — NO COVERING OBSTRUCTION AT ANY MODULUS (universal, new)

Mechanism (2) of the mission order (universal CRT covering obstruction) is delivered here —
as a complete classification of what congruences can do to kernel triples (Theorem PF), and as
a theorem that the covering route is CLOSED for every modulus without exception (Theorem LSC).

### 5.1 Theorem PF (the general p-adic kernel filter)

**Statement.** Fix any prime p and any pairwise-coprime 4-powerful solution a + b = c with
kernels (d1, d2, d3), bases (x, y, w). Let H_p := {u⁴ : u ∈ (Z/pZ)*} be the fourth-power
residue subgroup of F_p*. Then:

(i) At most one of the three sides is divisible by p (U2).

(ii) Every p-unit side i satisfies side_i ≡ d_i·u_i (mod p) with u_i := base_i⁴ mod p ∈ H_p.
    (So the kernel is determined mod p only up to a fourth-power multiplier.)

(iii) For p ∈ {2, 3, 5} one has H_p = {1} (because (p−1) | 4), so every p-unit side
    satisfies side_i ≡ d_i (mod p), and the mod-p kernel laws hold exactly:
    - all three sides p-units:  d1 + d2 ≡ d3 (mod p);
    - a-side p-divisible (81 | a etc.):  d2 ≡ d3 (mod p);
    - b-side p-divisible:  d1 ≡ d3 (mod p);
    - c-side p-divisible:  d1 + d2 ≡ 0 (mod p).

(iv) |H_p| = (p−1)/gcd(4, p−1); for p ≥ 7 the filter is weaker mod p (H_p nontrivial), but
    the p-adic valuation law (side ≡ 0 mod p⁴ or a unit, at most one side divisible) holds at
    p^4 for every p.

**Proof.** (i) is U2. (ii): side_i = d_i·base_i⁴; mod p, if p ∤ d_i·base_i then side_i ≡
d_i·(base_i mod p)⁴ and (base_i mod p) ∈ F_p* so its fourth power lies in H_p. (iii): the
group F_p* is cyclic of order p − 1; the map u ↦ u⁴ has image of size (p−1)/gcd(4, p−1). For
p = 2, 3, 5: gcd(4, p−1) = p−1 (orders 1, 2, 4), so H_p = {1}. Reducing a + b = c mod p:
all-unit case gives d1·u1 + d2·u2 ≡ d3·u3 with u_i = 1, i.e. d1 + d2 ≡ d3 (mod p). If side a
is p-divisible then v_p(a) ≥ 4 ⟹ a ≡ 0 (mod p) and b ≡ c − a ≡ c (mod p) ⟹ d2 ≡ d3
(mod p); similarly b-side (d1 ≡ d3) and c-side (a + b ≡ 0 ⟹ d1 + d2 ≡ 0). (iv): cyclicity of
F_p*; the valuation law is U2's v_p(side) ∈ {0} ∪ [4, ∞) read mod p⁴. ∎

**Examples of unconditional kills by PF at p = 3 (all-3-unit case):** (1, 1, 7) fails
d1 + d2 ≡ d3 (mod 3) (2 ≢ 1) unless a side is 3-divisible; PF then forces 3 | x or 3 | y
(the a-side law d2 ≡ d3 and the b-side law d1 ≡ d3 both read 1 ≡ 1 (mod 3); the c-side law
1 + 1 ≡ 0 (mod 3) is false). **Forced-divisibility cascade (the mechanism):** each prime p
either kills a kernel triple outright or FORCES p-divisibility of a specific base. A complete
universal kill of a triple requires this cascade to run forever (an infinite descent);
§6 records exactly which triples have known complete cascades.

### 5.2 Theorem LSC (local solubility at EVERY modulus — the covering route is closed)

**Statement.** Define the *mod-m kernel-congruence test* for a kernel triple (d1, d2, d3)
(pairwise coprime, 4th-power-free) as: there exist residues (x, y, w) mod m such that
  (E) d1x⁴ + d2y⁴ ≡ d3w⁴ (mod m);
  (V) for every prime p | m with k = v_p(m): each side-residue d_i·base_i⁴ mod p^k is either
      a p-unit or ≡ 0 (mod p^{min(4,k)}), and at most one side-residue is non-unit;
  (R) for every p | m and every i with p | d_i: v_p(base-residue_i) ≥ 1 (the rad condition
      mod p);
  (C) no prime p | m divides two of the base-residues.
These are precisely the necessary conditions any true solution induces mod m (U2, U3, W, PF).
Then: **the kernel triple (1, 15, 1) passes the mod-m test for every m ≥ 2.** Consequently
there is NO modulus m at which all kernel triples fail: the universal CRT covering obstruction
DOES NOT EXIST — as a theorem, for all moduli, no bound.

**Proof.** Fix m = ∏ p^{k_p}. Define residues by CRT (moduli pairwise coprime):
  x ≡ 1 (mod p^{k_p}) for every p | m;
  w ≡ 2 (mod p^{k_p}) for every p ∈ {2} ∪ {p ≥ 7}, and w ≡ 1 (mod 3^{k_3}) and (mod 5^{k_5})
      when 3, 5 | m;
  y ≡ 1 (mod p^{k_p}) for p ∉ {3, 5};  y ≡ 3^{t₃} (mod 3^{k_3}), y ≡ 5^{t₅} (mod 5^{k_5}),
      where t_q := max(1, ⌈(k_q − 1)/4⌉).

Check the four conditions prime by prime. Note first the integer identity
  1 + 15·1 = 16 = 2⁴,
which is why the all-unit branch below works at every power.

- **p ∉ {3, 5}:** side residues are a ≡ 1·1⁴ = 1, b ≡ 15·1⁴ = 15, c ≡ 1·2⁴ = 16, and
  1 + 15 = 16 holds exactly — so (E) holds mod p^{k_p}. All three residues are p-units for
  p ∤ 30 — (V) holds with zero non-units. (R): p ∤ d_i = 1, 15 for p ∉ {3,5}: vacuous. (C):
  x = 1, y ≡ 1, w ≡ 2 are p-units: no p divides two bases. For p = 2 (included here):
  w ≡ 2 (mod 2^{k_2}) forces w⁴ ≡ 2⁴ = 16 (mod 2^{k_2}) — because w = 2 + 2^{k_2}j gives
  w⁴ = 16(1 + 2^{k_2−1}j)⁴ and (1 + 2^{k_2−1}j)⁴ ≡ 1 (mod 2^{k_2}) (each non-leading binomial
  term carries ≥ 2^{k_2+1}; for k_2 = 1 all terms vanish mod 2). So (E) holds at p = 2 with
  a ≡ 1, b ≡ 15, c ≡ 16 (mod 2^{k_2}): 1 + 15 = 16 ✓. (V) at p = 2: a, b are odd residues,
  c ≡ 0 (mod 16) hence ≡ 0 (mod 2^{min(4,k_2)}) — exactly one non-unit side, the c-side, as
  U3 demands. (C): x ≡ 1 and y ≡ 1 (mod 2^{k_2}) are odd, w ≡ 2 (mod 2^{k_2}) is even:
  the prime 2 divides only the base w. ✓
- **p = 3 (k = k₃):** b-residue = 15·(3^{t₃})⁴ has v₃ ≥ 1 + 4t₃ ≥ 1 + 4·max(1, (k−1)/4)
  ≥ max(5, k) ≥ k, hence b ≡ 0 (mod 3^{k}), in particular ≡ 0 (mod 3^{min(4,k)}) — (V) with
  exactly one non-unit side. a ≡ 1, c ≡ 1⁴ = 1 are 3-units. (E): 1 + 0 ≡ 1 (mod 3^{k}) ✓.
  (R): 3 | d2 = 15 and v₃(y) = t₃ ≥ 1 ✓. (C): x ≡ 1, w ≡ 1 are 3-units, y ≡ 0 (mod 3):
  no two bases share the factor 3 ✓.
- **p = 5 (k = k₅):** identical to p = 3 with 15 = 3·5 and t₅: b ≡ 0 (mod 5^{k₅}),
  a ≡ c ≡ 1, (E): 1 + 0 ≡ 1 ✓, (R): 5 | d2, v₅(y) = t₅ ≥ 1 ✓, (C) ✓.

CRT assembles (x, y, w) mod m from these pairwise-coprime prime-power conditions, so all
conditions hold simultaneously mod m. Since m was arbitrary (no bound, no cutoff), the triple
(1, 15, 1) is universally locally admissible, and the covering obstruction fails at every
modulus. ∎

**Remarks.**
(a) LSC upgrades the campaign's LOC (bounded computational certificate at 16 moduli, ledger
    L4) to an all-moduli theorem. The bounded tables are now evidence-only corroboration.
(b) LSC is a NO-lane *negative* result: it proves that no congruence argument can kill the
    problem — the obstruction (if any exists) is global, not local. It says nothing about
    actual solutions: the triple (1, 15, 1) asks for coprime solutions of x⁴ + 15y⁴ = w⁴ with
    rad(15) | y, a signature-(4,4,4) genus-3 problem, open (§6).
(c) The pair (Theorem W, Theorem LSC) is the exact boundary of the 2-adic/congruence engine:
    congruences sieve kernel triples (W, PF) but cannot cover the space (LSC).

## §6. THE DESCENT REGISTRY (norm/number-ring attacks and their exact walls)

Mechanism (1) of the mission order — algebraic descent on the powerful-sum equation via norm
equations and factorization in number rings — is registried here with exact coverage and exact
walls.

### 6.1 What descent kills unconditionally (complete coverage statement)

- **D1 (FLT n = 4 lane).** Kernel triple (1, 1, 1): the equation is x⁴ + y⁴ = w⁴ with
  pairwise-coprime x, y, w — empty by Fermat's descent (right triangle with square area).
  [Classical external theorem; not reproduced. Ledger L14.]
- **D2 (Euler lane).** Kernel triples (1, 1, t²) for any t: x⁴ + y⁴ = t²w⁴ = (t w²)² —
  empty, since x⁴ + y⁴ = z² has no coprime positive solutions (Fermat/Euler; equivalent to
  the square-area theorem). [Classical external.]
- **D3 (square-area lane).** Kernel triples (1, 4, 1) and (4, 1, 1): x⁴ + 4y⁴ = w⁴ gives
  the Pythagorean triple with legs x², 2y² and hypotenuse w², whose area is x²y² = (xy)² — a
  perfect square — dead by Fermat's square-area theorem; symmetrically 4x⁴ + y⁴ = w⁴
  (legs 2x², y²). [Classical external.]
- **D4 (2-adic congruence lane — this document).** All kernel triples failing the mod-16
  kernel law of Theorem W (Corollary W1): includes every (1, 1, even d3) and every
  (even d1, d2 ≢ d3 (mod 16)) shape. [Proved here, §4.]
- **D5 (p-adic congruence lane — this document).** All kernel triples failing the mod-p
  kernel laws of Theorem PF(iii) at p = 3, 5 in every branch. [Proved here, §5.]

**Coverage verdict:** D1–D5 are infinite families of dead kernel triples, but their union is
a proper subset of the kernel-triple space: a triple is killed only when EVERY branch of the
congruence laws fails, and triples such as (1, 15, 1), (2, 1, 1), (3, 13, 1), (5, 11, 1),
(7, 9, 1) have a live branch and so survive all of D1–D5. Direct checks: (1, 15, 1): c-even
law 1 + 15 = 16 ≡ 0 (mod 16) ✓, mod 3 and mod 5 in the b-side branch (3 | d2, 5 | d2):
d1 ≡ d3 (mod p): 1 ≡ 1 twice ✓ (this is the LSC triple, §5.2). (3, 13, 1): c-even law
3 + 13 = 16 ≡ 0 (mod 16) ✓; mod 3 in the a-side branch (3 | d1): d2 ≡ d3 (mod 3): 
13 ≡ 1 ✓; mod 5 in the all-unit branch: 3 + 13 = 16 ≡ 1 ≡ d3 (mod 5) ✓. (2, 1, 1):
a-even branch (d1 even): d2 ≡ d3 (mod 16): 1 ≡ 1 ✓; mod 3 and mod 5 live in the a-side
branch (d2 ≡ d3: 1 ≡ 1), forcing 3 | x and 5 | x — forced divisibility, not death. The
descent registry is a SIEVE, not a covering.

### 6.2 Why there is no uniform descent (the genus wall)

For a FIXED kernel triple (d1, d2, d3) the projective plane quartic d1X⁴ + d2Y⁴ = d3W⁴ is
smooth (the three partials 4d1X³, 4d2Y³, −4d3W³ vanish simultaneously only at the origin,
which is not a projective point), of genus g = (4−1)(4−2)/2 = 3. By Faltings' theorem
[external, deep, per-curve], each triple carries at most finitely many primitive rational
solutions. But:

- Faltings is per-triple: the union over the infinite kernel-triple space is uncontrolled —
  there is no uniform bound and no uniform emptiness theorem of this type (ledger L17; the
  campaign's own open item (c)).
- The r = 3 descent engines do not transfer: at r = 3 the diagonal lane X³ + DY³ = Z³ has
  genus 1 (birational to a Mordell curve; Mordell–Weil makes it infinite — the r = 3 family
  proof in COMPLETE_PROOF_ALGEBRAIC.md); at r = 4 the same lane has genus 3 and is
  Faltings-dead per parameter. The campaign's norm-layer reconstruction (PROOF.md §3:
  Q(√2)-quartic norm layer × ζ5 cyclic-quartic norm layer, j = 1728 twists) and the
  Template-A genus-1 sub-lane (signature (4,4,2): d1x⁴ + d2y⁴ = z², the 2-covering
  V² = U³ − 4d1d2U) are construction (YES-pole) shapes, not descent (NO-pole) shapes; the
  2-covering correspondence is itself an open sub-core (ledger L16).
- The only genuinely general NO-mechanism shape is the forced-divisibility cascade of §5.1:
  each prime either kills a triple or forces base divisibility. For a complete kill the
  cascade must be infinite (a descent); constructing one for an arbitrary surviving triple
  (e.g. (1, 15, 1)) is exactly as hard as the classical FLT-type problem for that triple —
  and no method is known that uniformizes this over all triples. In particular LSC shows the
  cascade never contradicts at any finite stage for the surviving triples.

**Registry verdict:** the NO-pole via descent is walled at (i) classical subclass kills
(D1–D3), (ii) congruence sieves (D4–D5), (iii) the per-triple Faltings wall, and (iv) the
absence of any uniform mechanism — the surviving obstruction is global (§8).

## §7. COUNTING AND SPACING LAWS; THE a = 1 LANE IDENTIFICATION (universal)

Mechanism (4) of the mission order — gap/spacing laws for powerful numbers valid for all
ranges — is delivered as an elementary from-scratch counting theorem (C4), the cited sharp
analytic law, and the exact identification of the a = 1 lane.

### 7.1 Theorem C4 (elementary counting law — from scratch, all X)

**Statement.** Let N₄(X) := #{n ≤ X : n is 4-powerful}. For every X ≥ 1:

  N₄(X) ≤ (2/3)·X^{1/2} + O(X^{1/6}).

**Proof.** By U1 every 4-powerful n ≤ X has the unique form n = s·m⁴ with s 4th-power-free
and rad(s) | m; in particular m⁴ ≤ n ≤ X so m ≤ X^{1/4}, and s ≤ X/m⁴. Fix m. Every prime
dividing s divides m (rad(s) | m), with exponent ≤ 3 (s is 4th-power-free); hence the number
of possible s for this m is at most ∏_{p | m} 4 = 4^{ω(m)}, and also at most ⌊X/m⁴⌋ (s is a
distinct integer ≤ X/m⁴). Since m ≥ 2^{ω(m)} (each of its ω(m) distinct primes is ≥ 2), we
get 4^{ω(m)} = 2^{2ω(m)} ≤ m². Therefore

  N₄(X) ≤ Σ_{m=1}^{⌊X^{1/4}⌋} min(m², X/m⁴).

Split at m₀ = X^{1/6}: for m ≤ m₀, m⁶ ≤ X so m² ≤ X/m⁴, and Σ_{m ≤ m₀} m² = m₀³/3 + O(m₀²)
= X^{1/2}/3 + O(X^{1/6}). For m₀ < m ≤ X^{1/4}, Σ X/m⁴ ≤ X·∫_{m₀}^∞ t⁻⁴ dt = X/(3m₀³) =
X^{1/2}/3. Total: N₄(X) ≤ (2/3)X^{1/2} + O(X^{1/6}). ∎

**Corollary C4' (universal sparsity law).** For all X ≥ 2: the density N₄(X)/X ≤
(2/3)·X^{−1/2} + O(X^{−5/6}) → 0, and the natural spacing scale of the set,
X/N₄(X) ≥ (3/2)·X^{1/2}·(1 + o(1)), tends to infinity — 4-powerful numbers are universally
sparse, with no cutoff. (Pointwise gaps are NOT controlled: 243 and 256 are 13 apart —
bounded observation, ledger L3.)

**Cited sharp law [external, analytic; not reproduced here]:** the classical asymptotic for
r-powerful counts (Erdős–Moll–Walsh / Ivić type) gives N₄(X) ~ C₄·X^{1/4} with
C₄ = ∏_p (1 + p^{-5/4} + p^{-3/2} + p^{-7/4}) (the campaign's PROOF.md §2 quotes C₄ ≈ 12);
the campaign's decade table (ledger L2) shows the secondary term is live through 10^16, i.e.
the asymptotic regime is far out — but the LAW itself is a theorem for all X, unlike the
bounded tables. The from-scratch C4 bound above is the self-contained substitute.

**What C4 does and does not do for the problem:** it quantifies the search space (a necessary
input to any density argument) but imposes no emptiness: a + b = c needs three members of a
thin set in an additive relation, and thinness alone does not forbid it (the a = 1 lane
identification below shows exactly what a "gap law" would have to become to kill a lane).

### 7.2 Theorem A1' (the a = 1 lane is exactly the consecutive-4-powerful pairs)

**Statement.** The following are equivalent: (i) a pairwise-coprime 4-powerful solution with
a = 1 (i.e., (1, b, c) with 1 + b = c, b, c 4-powerful); (ii) a pair of consecutive
4-powerful numbers (b, b + 1). Moreover every such pair is a pair of consecutive 2-powerful
(powerful) numbers, and any such triple would refute the classical conjecture that 8 and 9 are
the only consecutive powerful numbers [Erdős–Moll–Walsh / Golomb, external conjecture].

**Proof.** (i) ⟹ (ii): b and c = b + 1 are consecutive 4-powerful numbers. (ii) ⟹ (i): take
(a, b, c) = (1, b, b+1); a = 1 is 4-powerful vacuously and pairwise coprimality is automatic
(gcd(1, b) = 1, gcd(b, b+1) = 1). Since v_p ≥ 4 ⟹ v_p ≥ 2, every 4-powerful number is
2-powerful, so consecutive 4-powerful pairs are consecutive powerful pairs; 8 = 2³ (v₂ = 3)
and 9 = 3² (v₃ = 2) are not 4-powerful, so the "8 and 9 only" conjecture, if true, empties
the lane. ∎

**Exact position of the a = 1 lane (honest shape):** it sits strictly between two unconditional
landmarks: Mihăilescu's theorem (8, 9 are the only consecutive PERFECT POWERS — does not
apply, since 4-powerful numbers need not be perfect powers, e.g. 2⁵ = 32) and the EMW 8-9-only
conjecture (which implies the lane is empty — unproven). The lane is OPEN unconditionally;
it is empty up to 10^16 (bounded evidence, ledger L3). Killing it unconditionally would be a
strictly stronger statement than anything currently known about consecutive powerful numbers.

### 7.3 Position of the spacing mechanism (verdict)

Gap/spacing laws quantify scarcity (C4, cited sharp law) but cannot produce the NO-pole: the
congruence engine (W, PF) is the sharp local tool, it is a sieve only (LSC), and the additive
relation a + b = c is controlled by global arithmetic — the abc-quality wall (§8).

## §8. HONESTY LAW — THE SURVIVING OBSTRUCTION, NAMED TO THE WALL

**The complete state of the r = 4 front after this round's universal attack.**

Proved universal and unconditional this round: the structure theory (U1–U5), the mod-16
kernel law (W) with its instant triple-kills (W1), the general p-adic kernel filter (PF), the
all-moduli non-existence of a covering obstruction (LSC), the elementary counting law (C4)
with the sparsity corollary, the a = 1-lane identification (A1'), and — by classical external
engines — the subclass kills D1–D3. Every route a NO-proof could take has now been walked to
its wall:

- **Local/congruence route:** CLOSED BY THEOREM (LSC): no modulus kills all kernel triples.
  The congruence engine's exact residual power is the sieve W/PF on triples.
- **Descent route:** classical descents cover only the D1–D3 subclasses; for every surviving
  triple the forced-divisibility cascade never contradicts at any finite stage (LSC + §6.2);
  per-triple the problem is a genus-3 curve (Faltings-finite), and there is no uniform
  mechanism across the infinite kernel-triple space.
- **Spacing/counting route:** quantifies scarcity (C4), proves nothing about emptiness
  (§7.3); the a = 1 lane is exactly the consecutive-4-powerful problem (A1'), itself open and
  sandwiched between Mihăilescu and the EMW conjecture.

**The surviving obstruction (named precisely).** By U4, every pairwise-coprime 4-powerful
witness is an abc-triple with rad(abc) < c^{3/4}, i.e. of quality q > 4/3. The NO-pole of
#939 (r = 4) is the statement that the *pairwise-coprime 4-powerful subfamily* of the
quality-q > 4/3 abc-hits is empty. No unconditional technique in current mathematics controls
any quality-threshold abc-family: even the FINITENESS of the q > 4/3 family (for any fixed
threshold and any subfamily shaped like ours) is not provable unconditionally — the only
known sufficient engine is the abc conjecture itself.

**CONDITIONAL statement (quarantined — NOT part of the universal spine; an unproven
condition, clearly labeled):** under the abc conjecture with ε < 1/3 (e.g. ε = 1/4), there
are only finitely many pairwise-coprime 4-powerful triples: abc gives c ≤ K_ε·rad(abc)^{1+ε}
< K_ε·c^{3(1+ε)/4}, so c^{(1−3ε)/4} < K_ε bounds c. [Derivation: rad(abc) < c^{3/4} is
U4, unconditional; the abc input is the labeled condition.] The unconditional status of the
NO-pole: OPEN, walled behind the abc-quality barrier.

**The YES-pole (named, honest):** no witness is known; zero witnesses to 10^19 (bounded
evidence, ledger L9) and the blind hunt is calibrated-dead (model-level, ledger L6). The only
live construction shape is the named core of the campaign: rad-compatible kernel triples
with a solution of the (4,4,4) kernel equation — via the Template-A genus-1 (4,4,2) sub-lane
or the norm-layer twists — and its first open sub-core is the 2-covering correspondence
itself (ledger L16). Until a kernel-triple solution is produced, the YES-pole is OPEN.

**Overall verdict (honest scope):** Erdős #939 at r = 4 is OPEN in both directions. What this
round banked is the complete universal boundary of the elementary engine: the structure laws,
the exact congruence sieve (W/PF), the theorem that congruences cannot finish the job (LSC),
the exact location of the a = 1 lane (A1'), and the elementary counting law (C4) — with the
surviving obstruction named to the wall: the abc-quality barrier for the quality > 4/3 family.

## §9. ADVERSARIAL AUDIT

Each banked item is attacked as an adversary would; the defense is stated. External engines
are quarantined with labels.

- **U1 (kernel decomposition).** Attack: circularity with the definition. Defense: both
  directions proved by prime-factor bookkeeping only; uniqueness from the mod-4 split. Clean.
- **U2 (prime-partition).** Attack: the "exactly one of (α)(β)(γ)" trichotomy might miss a
  case. Defense: p not on any side ⟹ (α); p on side i ⟹ p | d_i or p | base_i; "p | d_i but
  p ∤ base_i" is excluded by rad(d_i) | base_i from U1. Exhaustive. Clean.
- **U3 (parity).** Attack: "exactly one even" when a, b both odd gives c even — is "zero even
  sides" possible? Defense: a + b = c with a, b odd forces c even; the parity case analysis is
  exhaustive; two even sides violate coprimality. Clean.
- **W (mod-16 kernel law).** Attack: odd side ≡ kernel (mod 16) needs the base odd — proved
  in U3 for odd sides; Lemma 0 (z⁴ ≡ 1 mod 16 for odd z) is checked by squaring twice.
  The three cases c/a/b-even are exhaustive (U3). The kills in W1 re-verify branch-forcing:
  an even kernel forces its side even (v₂(side) ≥ 5 > 0). Defense complete.
- **PF (p-adic filter).** Attack: cyclicity of F_p* [external, standard]; H_p = {1} for
  p ∈ {2, 3, 5} checked by orders 1, 2, 4 dividing 4. Branch analysis mirrors W. Clean.
- **LSC (no covering obstruction).** Attack vectors and defenses:
  (a) "The mod-m test (E)(V)(R)(C) is not the full set of necessary conditions — maybe the
      true necessary conditions are stronger and unsatisfiable at some m." Defense: (E), (V),
      (R), (C) are the stated necessary conditions derived from U2/U3/W/PF; the theorem's
      claim is exactly that THESE are always satisfiable — and they are the conditions any
      stronger covering argument must include. If a future round exhibits a genuinely
      stronger necessary congruence, LSC must be re-run against it; this is the honest scope.
  (b) The CRT construction: x = 1; w ≡ 2 (mod p^k) for p ∉ {3,5}, w ≡ 1 (mod 3^{k₃}5^{k₅});
      y ≡ 1 (mod p^k) for p ∉ {3,5}, y ≡ q^{t_q} (mod q^{k_q}) for q ∈ {3,5} with
      t_q = max(1, ⌈(k_q − 1)/4⌉). Checked: (E) via the exact identity 1 + 15 = 16 = 2⁴ at
      p ∉ {3,5} including p = 2 (binomial check for w⁴ ≡ 16 mod 2^{k}); at q ∈ {3,5} via
      v_q(15y⁴) ≥ 1 + 4t_q ≥ k_q so the b-side residue vanishes mod q^{k_q} and
      1 + 0 ≡ 1 = w⁴. (V): at p ∉ {3,5} all sides units; at p = 2 the c-side ≡ 16 is the
      unique non-unit with the correct 4-divisibility; at q ∈ {3,5} the b-side is the unique
      non-unit, divisible by q^{min(4,k_q)}. (R): q | d2 ⟹ q | y with v ≥ 1. (C): no prime
      divides two base residues at any p | m. Verified branch by branch in §5.2.
  (c) Scope honesty: LSC does NOT claim local solubility implies global anything; it claims
      only the non-existence of a covering obstruction of this form. Clean.
- **D1–D3 (classical kills).** These use FLT n = 4 / the Fermat square-area theorem /
  Euler's x⁴ + y⁴ = z² emptiness — classical external results, labeled, not reproduced.
  Their application to the named kernel triples is checked here ((1,1,t²): t²w⁴ = (tw²)²;
  (1,4,1): legs x², 2y², area (xy)²; (4,1,1): legs 2x², y², area (xy)²). Subclass-only —
  labeled as defects L14–L15.
- **C4 (counting).** Attack: double counting of n across m; the bound 4^{ω(m)} ≤ m²; the
  integral tail. Defense: U1 uniqueness gives each n exactly one m; 2^{ω(m)} ≤ m by distinct
  primes ≥ 2; Σ_{m > m₀} m^{-4} ≤ ∫_{m₀−1}^{∞} t^{-4} dt = O(m₀^{-3}). Clean; the O-constant
  is absolute.
- **A1' (a=1 lane).** Attack: none available — the equivalence is two lines and the
  containment 4-powerful ⊆ 2-powerful is definitional. The EMW/Mihăilescu attributions are
  external statements, labeled as such (one theorem, one conjecture).
- **Honesty-law self-check.** No bounded statement is used as a proof component anywhere in
  §3–§7: the only numbers appearing are structural (16 = 2⁴, 15 = 3·5, 81 = 3⁴, 625 = 5⁴,
  exponents 4 and residue classes). The single conditional (abc, ε < 1/3) is quarantined in
  §8 with an explicit label. The external engines (FLT4/Euler/Faltings/EMW asymptotic/
  Mihăilescu/abc) are each labeled. No partial result is mislabeled as complete: the problem
  itself remains OPEN and §10 says so in the first row.

## §10. STATUS TABLE (PROVEN-UNIVERSALLY / PROVEN-TO-THE-WALL / OPEN, exact shape)

| # | Statement | Status | Where |
|---|---|---|---|
| 1 | Existence of a pairwise-coprime 4-powerful triple a+b=c (the problem) | **OPEN** (both poles) | §0, §8 |
| 2 | U1 kernel decomposition n = s·m⁴, unique, rad(s) \| m | **PROVEN-UNIVERSALLY** | §3.1 |
| 3 | U2 prime-partition law (kernels/bases pairwise coprime; v_p(side) = v_p(d)+4v_p(base) ∈ {0}∪[4,∞), ≥ 5 in case (β)) | **PROVEN-UNIVERSALLY** | §3.2 |
| 4 | U3 parity law (exactly one even side; even side ≡ 0 mod 16; odd sides have odd kernel+base; v₂(even) ∈ 4ℤ≥1 or ≥ 5) | **PROVEN-UNIVERSALLY** | §3.3 |
| 5 | U4 quality law rad(abc)⁴ ≤ abc < c³, i.e. rad(abc) < c^{3/4} | **PROVEN-UNIVERSALLY** | §3.4 |
| 6 | U5 kernel reduction to the (4,4,4) equation d1x⁴+d2y⁴=d3w⁴ with rad-conditions | **PROVEN-UNIVERSALLY** | §3.5 |
| 7 | **W**: mod-16 kernel law — the three branch congruences on the odd kernels | **PROVEN-UNIVERSALLY (new)** | §4.1 |
| 8 | W1: infinite families of kernel triples unconditionally dead ((1,1,even d3), (2,3,1), (2,5,1), …) | **PROVEN-UNIVERSALLY (new)** — triples-level sieve, not problem-level | §4.2 |
| 9 | **PF**: general p-adic kernel filter; sides ≡ kernels mod p for p ∈ {2,3,5}; branch laws | **PROVEN-UNIVERSALLY (new)** | §5.1 |
| 10 | **LSC**: NO covering/congruence obstruction exists at ANY modulus (triple (1,15,1) passes every m) | **PROVEN-UNIVERSALLY (new)** — a NO-lane closure | §5.2 |
| 11 | D1–D3: subclass kills — (1,1,1) [FLT4], (1,1,t²) [Euler], (1,4,1)/(4,1,1) [square-area] | **PROVEN-UNIVERSALLY but SUBCLASS-ONLY** (external classical engines, labeled) | §6.1 |
| 12 | Per-kernel-triple finiteness (genus 3 + Faltings) | **PROVEN per-parameter (external)**; NOT uniform over triples | §6.2 |
| 13 | **C4**: N₄(X) ≤ (2/3)X^{1/2} + O(X^{1/6}), all X, from scratch; sparsity corollary | **PROVEN-UNIVERSALLY (new)** | §7.1 |
| 14 | Sharp count N₄(X) ~ C₄X^{1/4} | **EXTERNAL ANALYTIC THEOREM** (cited, not reproduced) | §7.1 |
| 15 | **A1'**: a=1 lane ⟺ consecutive-4-powerful pairs; ⊆ consecutive-powerful pairs; refutes EMW 8-9-only if nonempty | **PROVEN-UNIVERSALLY (new) as an identification**; emptiness of the lane: **OPEN** | §7.2 |
| 16 | Emptiness of the a = 1 lane (no consecutive 4-powerful numbers) | **OPEN** (implied by EMW conjecture; between Mihăilescu and EMW) | §7.2 |
| 17 | Finiteness of ALL r=4 solutions | **OPEN unconditionally; CONDITIONAL on abc (ε < 1/3)** — quarantined | §8 |
| 18 | NO-pole (no pairwise-coprime 4-powerful triple at any size) | **OPEN — PROVEN-TO-THE-WALL**: the abc-quality barrier (quality > 4/3 family); local routes closed by LSC, descent routes closed by §6 | §8 |
| 19 | YES-pole (construct a witness) | **OPEN** — the named core: rad-compatible kernel triples solving the (4,4,4) equation; Template-A genus-1 sub-lane; 2-covering correspondence an open sub-core | §8 |
| 20 | r=3 sibling lane (infinitude; collar for all n) | Infinitude **PROVEN** (adjacent lane); collar-for-all-n **OPEN** (bounded-verified n ≤ 10, ledger L11) | §1, §2 |

**Next actions (for the campaign):** (1) Lean formalization of the universal spine —
U1–U5, W, PF, LSC are all `omega`-friendly gcd/valuation algebra with no bounds; LSC is a
CRT construction checkable by `decide` for fixed m and provable in general by the argument of
§5.2. (2) The kernel-twist construction hunt on the Template-A genus-1 sub-lane (YES-pole
named core) — the only live witness engine. (3) Collar-for-all-n on the r=3 family
(adjacent lane). (4) NO further blind range escalation: calibrated dead (L6), and the
universal laws (C4, LSC) now bound what ranges can show.

---

*End of UNIVERSAL_PROOF.md. Written incrementally, section by section, on disk. No bounded
verification is used as a proof component; all evidence is ledgered in §2; the surviving
obstruction is named in §8; the status of the problem itself is OPEN (row 1).*
