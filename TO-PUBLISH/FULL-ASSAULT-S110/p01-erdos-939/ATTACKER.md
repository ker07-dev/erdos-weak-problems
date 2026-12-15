# ATTACKER.md — FULL ASSAULT S110, Task A-01 — Erdős #939 (r-powerful sums, r = 4)

**Front attacked:** THE SQUARE-W FILTER over the certified row generators of the five live
D-lanes (moduli 243 / 729 / 3125 / 3888 / 23328) + ORDER-BASED NON-TORSION CERTIFICATES.
**Standard:** universal unconditional — all parameters, no cutoffs, no finite verification as
a proof component. Batteries = receipts only. Banked: COLLAR LAW, BIRATIONAL LAW
(X³+1944Y³=Z³ ↔ y²=x³−2239488), Lutz–Nagell P₀ infinitude, DIMENSION LAW (r≥4 Faltings-dead),
band census 1e19, S109 lane receipts.

---

## KILLS

1. **THE SQUARE-W FRONT IS REDUCED, NAMED, AND INHABITED.** The filter's target is the
   Fermat-quartic `x⁴ + D·z⁴ = t⁴` (Lean: `sqw_square_seam` / `sqw_square_converse`, both
   directions, zero-sorry). A square-w row on lane D is EXACTLY a positive solution of that
   classical equation — the front is now a named object with 400 years of descent machinery
   aimed at it. And the seam is NOT vacuous: **lane D = 3125 carries the square-w row
   (x, z, t) = (5, 2, 15) at n = 1** — 5⁴ + 3125·2⁴ = 15⁴, giving the 4-powerful sum triple
   (625, 50000, 50625). The banked S109 walk started at n = 2 and never saw it; this assault's
   walk starts at n = 1 and certifies it dual-method (exact-ℚ map + direct quartic identity +
   factorization). The triple is **NOT pairwise coprime — and the infection law below is the
   exact reason** (p = 5 ∈ rad(D) meets x = 5, infects t⁴ = 15⁴). Erdős #939 stays open;
   the seam's first inhabitant is now certified and explained.
2. **THE MAP LAW (quartic ↔ E_D birational correspondence, identity-certified in Lean).**
   From a quartic point (t, y), y² = t⁴ + D, the point (X, Y) = (2·(y+t²), 4·t·(y+t²)) lies
   on E_D : Y² = X³ − 4·D·X — `sqw_map_oncurve` by `linear_combination` (the identity
   8(y+t²)·(y² − t⁴ − D) closes it). Inverse: t = Y/(2X), y = (X²+4D)/(4X). All five lane
   generators round-trip the map exactly (battery, dual-method: P and 2P per lane, 5×2
   round-trips GREEN, each row re-verified on the quartic by exact integer arithmetic).
3. **THE ORDER-BASED NON-TORSION CERTIFICATES re-derived and cross-checked.** Every lane's
   #E(F_p) computed two independent ways (per-x solution count vs quadratic-character
   trace formula — agreement asserted per prime); orders of P mod p by exact iteration;
   cross-check vs the banked S109 tables: **all five #E tables and all five ord tables match
   exactly — GREEN.** Dual-method finding: the banked S109 "G = gcd(N_p)" LINES are
   arithmetically wrong on all five lanes (true gcds {1, 2, 1, 1, 1}, banked printed
   {2, 4, 2, 2, 2}) — a slip in the receipt's G-line only; the non-torsion verdicts are
   UNAFFECTED and re-certified two ways: (1) Mazur route — torsion order m ≤ 12 divides G,
   kP ≠ O verified for every divisor k ≤ 12 of G; (2) coprime-reduction route — two good
   primes with coprime ord_p(P) cannot share a torsion order (TRUE on 4 lanes; 729 carries
   via the Mazur route, G = 2, 2P ≠ O).

## NEW LAWS (minted by composition, same-breath derivations)

All frozen in `Erdos939SqW.lean`, zero-sorry, universal in ALL parameters, each carried from
a closed decide/native_decide sieve to all of ℕ by the **RESIDUE-LIFT WORKHORSE**
`pow_residue_lift : n^k % m = (n % m)^k % m` (new Arsenal-grade lemma — the k-th power
residue of n mod m depends only on the residue of n; induction on k with `Nat.mul_mod`).

- **SQW-L1, THE 2-ADIC COLLAR:** D % 16 ∉ {0,1,15} ⟹ every solution of x⁴+Dz⁴=t⁴ has z
  EVEN. Breath: z odd ⟹ Dz⁴ ≡ D (mod 16) and fourth powers mod 16 are {0,1}; x⁴ + D ≡ t⁴
  forces D ∈ {0,1,15} (sieve: all 16⁴ residue cells; classification table in receipts).
  Lanes 243 ≡ 3, 729 ≡ 9, 3125 ≡ 5.
- **SQW-L2, THE SOPHIE–GERMAIN 13-COLLAR:** D % 13 ∈ {1,3,9} (the nonzero 4th-power
  residues mod 13 — a multiplicative subgroup H with H+H disjoint from H∪{0}) ⟹ 13 ∣ x or
  13 ∣ z. Breath: D·s⁴ stays in H when s ≠ 0, and H+H ∩ (H∪{0}) = ∅, so u⁴ ∉ H∪{0} unless
  r = 0 or s = 0. Lanes 243 ≡ 9, 729 ≡ 1, 3888 ≡ 1.
- **SQW-L3, THE MOD-5 COLLARS:** D ≡ 3 (mod 5) ⟹ 5 ∣ z (lanes 243, 3888, 23328); D ≡ 4
  (mod 5) ⟹ 5 ∣ z or 5 ∣ t (lane 729). Breath: nonzero 4th powers mod 5 are {1}; x⁴ + 3 ∉
  {0,1}; 1 + 4 ≡ 0 forces u⁴ ≡ 0.
- **SQW-L4, TRICHOTOMIES:** D ≡ 2 (mod 3) ⟹ 3 ∣ x·z·t (lane 3125); D % 17 ∈ {1,4,13,16}
  (4th-power residues mod 17; lane 23328 ≡ 4) ⟹ 17 ∣ x·z·t. Breath: same subgroup-sieve
  mechanism at ℓ = 3, 17 (H₁₇ = {1,4,13,16}, H+H ∩ (H∪{0}) = {0}).
- **SQW-L5, THE INFECTION LAW (the r = 4 collar, composed from the banked r = 3 COLLAR
  LAW):** p ∣ D ∧ p ∣ x ⟹ p ∣ t⁴ (`sqw_infect_t4`). Breath: t⁴ = x⁴ + Dz⁴ with p in x⁴
  and Dz⁴ lands p in t⁴. COPRIME KILL (`sqw_coprime_kill`): no pairwise-coprime square-w
  triple can have any prime of rad(D) dividing x — verified LIVE on the 3125 seam row
  (`seam3125_infection : 5 ∣ 15⁴`, derived, not decided).
- **THE BOARD (`board939_sqw`):** every square-w row on each of the five lanes carries its
  full collar stack (243: z even ∧ 13∣xz ∧ 5∣z; 729: z even ∧ 13∣xz ∧ (5∣z ∨ 5∣t);
  3125: z even ∧ 3∣xzt; 3888: 13∣xz ∧ 5∣z; 23328: 5∣z ∧ 17∣xzt).

## SEAMS (honest)

- The collars are NECESSARY structural laws, not a no-go theorem: absence of further
  square-w rows beyond the certified n = 1 inhabitant remains the Faltings-finite question
  under the banked DIMENSION LAW. The 3125 row passes all its collars (z = 2 even, 3 ∣ 15)
  and dies only at the coprime collar — the seam is thin but not empty.
- The membership law (rpow 4 of the seam triple members; identical math to the banked
  Theorem 1(i): exponents 4v ≥ 4) is battery-certified (factorization, dual-method), NOT
  Lean-frozen: the kernel's Bool-prime fold lacks a Euclid lemma (`prime e ∧ e ∣ x⁴ ⟹ e ∣ x`)
  — the one gap between the kernel idiom and the full collar-law freeze.
- The Lean file is CI-only (never compiled locally, campaign law); the 16- and 17-sieves
  (65536 / 83521 cells) run by native_decide per the 939-family S059 proof-route law
  (closed goals; `Lean.ofReduceBool` shows in `#print axioms` — the accepted trade-off);
  walk windows (n = 1..64) and quartic sweeps (≤ 300) are evidence, honestly labeled.
- S109 G-line slips on all five lanes (see KILL 3) — receipts corrected here, verdicts stand.

## FILES

- `Erdos939SqW.lean` — the square-w collar layer (Kernel 63): spine verbatim + seam laws +
  map law + anchors + seam inhabitation + residue lift + 6 sieves + 6 row lemmas + 6
  universal collars + infection/coprime kill + 5-lane board; receipts `#print axioms`.
- `battery_s110_939sqw.py` — dual-method battery ([A] sieves + classification table,
  [B] lane engine: map round-trips, non-torsion 2×certificates, banked cross-checks,
  square-w walk n = 1..64 with collar profiles, [C] Fermat-quartic seam sweeps).
- `receipts_s110_sqw.txt` — the run receipt (exit 0, DUAL-METHOD VERDICT GREEN).

## VERDICT

The square-w front is now a named classical equation with a certified inhabitant, a
Lean-frozen universal collar layer (2-adic, Sophie–Germain-13, mod-5, mod-3, mod-17,
infection/coprime), and a reusable residue-lift lemma — every square-w row on every lane is
pinned to a thin residue sub-lattice, and the one known row is killed exactly where the
collar says it must die. Erdős #939 (r = 4, coprime case) remains open; the next seam is
the Euclid lemma for the kernel's prime fold (membership freeze) and the descent question
on x⁴ + 3125·z⁴ = t⁴ beyond the n = 1 row.
