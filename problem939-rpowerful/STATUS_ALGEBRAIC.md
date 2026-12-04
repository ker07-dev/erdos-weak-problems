# STATUS_ALGEBRAIC.md — Erdős #939, R13-H: algebraic lane status (post-battery)

**Date:** this round (R13-H). **Battery:** `battery939alg.py` → `battery939alg_output.txt`
(exit 0, 104 lines, single Bash call, well under 90 s). **Proof document:**
`COMPLETE_PROOF_ALGEBRAIC.md`. **Mirror:** `/home/z/my-project/TO-PUBLISH/LAX/lane-939-algebraic/`.

## The verdict in one paragraph

The algebraic construction lane at the critical dimension r = 3 is **alive and proved
infinite**. The Nitaj lane C : X³ + D·Y³ = Z³ with the 3-powerful parameter D = 1944 = 2³·3⁵
is birational to the Mordell curve E : y² = x³ − 2239488 (explicit maps, exact round-trip
on the Lean witness (271:73:919) → P₀ = (292, −4760)); P₀ is **non-torsion by Lutz–Nagell**
(4760² = 2⁶5²7²17² does not divide 27·2239488² = 2²⁰3¹⁷ — the prime 5 is the witness), so
the multiples nP₀ yield **infinitely many distinct triples of positive 3-powerful numbers
(a, b, c) with a + b = c** — membership proved by construction (X³, 1944Y³ = 2³3⁵Y³, Z³),
no census involved. **THE COLLAR LAW** (proved, universal): pairwise coprimality of the
constructed triple ⟺ primitive ∧ rad(D) ∤ X (for D = 1944: 6 ∤ X). The battery verifies
the family at n = 1..10 (plus Lean witness2): 11 instances, dual-method (cube/1944 replay ∥
full factorization replay ∥ gcd coprimality), **all 10 family members pairwise coprime, collar
held 10/10**. **THE DIMENSION LAW** (proved): the diagonal lane Xʳ + DYʳ = Zʳ has genus
(r−1)(r−2)/2 — g = 1 exactly at r = 3 (the only elliptic, hence possibly infinite, lane);
r ≥ 4 gives genus ≥ 3 → Faltings-finite per parameter → the algebraic engine is structurally
dead at r = 4, matching the dual-validated zero box to 10^19 and the dead algebraic sweeps.

## Banked theorems (full proofs in COMPLETE_PROOF_ALGEBRAIC.md)

1. **Collar Law** — elementary, universal over all 3-powerful parameters D.
2. **Birational Law** — C ↔ E with explicit maps, algebra verified exactly.
3. **Non-torsion / Infinitude** — Lutz–Nagell + sign-relabel + distinctness lemmas.
4. **Verified coprime subfamily** — n = 1..10, all pairwise coprime, collar held.
5. **Dimension Law** — genus table + Faltings; r = 3 is the last live diagonal dimension.

## Honest scope / open fronts

- **Pairwise-coprime INFINITUDE** for the 1944-family: reduced by the Collar Law to the
  single 2,3-adic condition 6 ∤ Xₙ for all n; verified n ≤ 10; **not yet proved for all n**
  (additive reduction at 2, 3 gives no component-group protection inside this time-box).
- **Rank census over other 3-powerful D**: which lanes are alive (positive rank)? Unrun.
  (Forensic banked: D = 16's only visible point is 2-torsion — a dead lane.)
- **r = 4 parameter-uniform no-go**: Theorem 5 proves per-parameter Faltings finiteness;
  a uniform obstruction across all parameters is not currently a proof.
- **Lean formalization** of Theorems 1–3: candidate content for the next E939 kernel
  (the Collar Law is `omega`/`decide`-friendly gcd algebra; the infinitude theorem is a
  first-class Lean target via Lutz–Nagell).

## Position in the campaign

Prior state (from the files): r = 3 witnesses existed (2 instances, Lean-certified); r = 4
box zero to 10^19 (dual-validated); the density law declared the algebraic lane the only
live front. New state: the algebraic lane at r = 3 is **mined and minted** — an infinite
proved family with a universal coprimality law (the Collar), an exact growth/height receipt
(digits(c_n)/n² → 8.91: a √(log X)-density lane, consistent with the density law), and the
genus-law explanation of why r ≥ 4 is dead. The remaining prize on this front: the collar
for all n (the coprime infinitude of the family) and the rank census of other lanes.
