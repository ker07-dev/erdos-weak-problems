# WALL_ATTACK_S107_c.md — IT-15 VERIFIED END-TO-END + THE r=4 COLLAR LAW (Erdős #939)

**Round:** S107 (round-end T+10 continuation, 2026-12-06). **Lane:** lane-939-algebraic.
**Provenance:** war-council agent W15-c died to the channel (three empty responses);
the command layer executed the lane by its own hands. Verification engine:
`/home/z/my-project/scripts/verify_it15_939.py`, receipt:
`lane-939-algebraic/W15_it15_verify_output.txt`.

## 1. THE ENGINE VERIFIED (Theorem IT-15, every layer machine-checked)

**V1.** P0 = (7/4, 79/16) lies on v² = u⁴ + 15 (exact: 6241/256 = 6241/256).
**V2.** The quartic-to-cubic map X = 2D/(v − u²), Y = 4Du/(v − u²), D = 15, sends
P0 to (X, Y) = (16, 56), and 56² = 16³ − 60·16 = 3136 on E: Y² = X³ − 60X (j = 1728).
**V3.** THE MAP IS A REVERSIBLE POLYNOMIAL IDENTITY, verified symbolically: with
X = 2D/(v−u²), Y = 4Du/(v−u²), the numerator of Y² − X³ + 60X factors as
  −1800·(u⁴ − v² + 15),
which vanishes identically modulo v² = u⁴ + 15 (both direct substitution and
polynomial remainder: remainder 0). The inverse u = Y/(2X), v = u² + 2D/X
round-trips (16, 56) back to (7/4, 79/16) exactly. Birational, both directions.
**V4.** NON-TORSION, both classical Lutz–Nagell variants: Δ = −16(4a³ + 27b²) =
13,824,000 and 4a³ + 27b² = −864,000; y = 56 satisfies 3136 ∤ 13,824,000 AND
3136 ∤ 864,000, and y ≠ 0. Under either formulation of the theorem, (16, 56) is
non-torsion. (The banked constant "56² ∤ 864000" is confirmed; the artifact now
records both variants.)
**V5.** THE HOMOGENIZATION LEMMA (new, proved here, universal): let (u, v) ∈ Q²
satisfy v² = u⁴ + 15, written in lowest terms u = x/z, gcd(x, z) = 1. Then
gcd(x⁴ + 15z⁴, z⁴) = 1 — for any prime p | z: x⁴ + 15z⁴ ≡ x⁴ ≢ 0 (mod p) since
p ∤ x — so v² = (x⁴ + 15z⁴)/z⁴ in lowest terms forces v = w/z² with
  x⁴ + 15z⁴ = w²,  gcd(w, z) = 1.
The denominator of v is AUTOMATICALLY z²; no extra hypothesis. (Holds for every
squarefree-or-not D with gcd(x⁴ + Dz⁴, z⁴) = 1 by the same one-line argument.)
**V6.** Multiples 2P, 3P, …, 8P: every one lands back on the quartic (exact
rational arithmetic), every homogenization satisfies x⁴ + 15z⁴ = w² exactly
(13–90 digit integers, bigint-verified), every one PRIMITIVE (gcd(x, z, w) = 1
for all n = 2..8). Distinctness of the quadruples follows from distinctness of
the rational u-coordinates (lowest terms), which follows from non-torsion.

**THEOREM S107-c.1 (engine infinitude, complete).** There are infinitely many
DISTINCT primitive integer triples (x, z, w) with x⁴ + 15z⁴ = w². Proof: V4
(non-torsion, exact arithmetic) ⟹ infinitely many distinct multiples nP₀ ⟹ V3
(birational identity) ⟹ infinitely many distinct rational quartic points ⟹ V5
(homogenization lemma) ⟹ infinitely many distinct primitive integer solutions. ∎

## 2. THE r = 4 COLLAR LAW (new theorem, proved)

For a primitive solution (x, z, w) of x⁴ + 15z⁴ = w² with gcd(x, z) = 1:

**THEOREM S107-c.2 (collar).** (i) gcd(z, w) = 1. Proof: p | z, p | w ⟹
w² ≡ 0 ≡ x⁴ + 15z⁴ ≡ x⁴ (mod p) ⟹ p | x, contradicting gcd(x, z) = 1. ∎
(ii) gcd(x, w) = 1 ⟺ 3 ∤ x and 5 ∤ x. Proof: a prime p with p | x and p | w
satisfies 15z⁴ = w² − x⁴ ≡ 0 (mod p), so p | 15z⁴; if p ∤ 15 then p | z —
contradiction; so p ∈ {3, 5}. Conversely 3 | w ⟹ x⁴ ≡ w² − 15z⁴ ≡ 0 (mod 3)
(since 15z⁴ ≡ 0) ⟹ 3 | x; 5 | w ⟹ 5 | x by the same congruence. So no prime
divides both x and w unless it is 3 or 5 dividing x. ∎
(iii) Hence the triple (x⁴, 15z⁴, w²) is PAIRWISE COPRIME as an unordered
support structure (supports of x, z, w pairwise disjoint) ⟺ 3 ∤ x and 5 ∤ x —
the exact r = 4 analogue of the r = 3 Collar Law (6 ∤ X).

**EVIDENCE (labeled, not proof):** all multiples n = 2..8 satisfy 3 ∤ x, 5 ∤ x;
prime supports pairwise disjoint in every completed factorization (receipt V6).
The collar has held 7/7 with zero exceptions, consistent with the r = 3 family
where the collar held 10/10 before proof.

## 3. THE SEAM, NAMED EXACTLY (honest scope)

The #939 binding contract is pairwise-coprime 4-POWERFUL a + b = c. The engine
delivers a = x⁴ (4-powerful always) with the coprime structure proven, but:
- b = 15z⁴ is 4-powerful ⟺ 3 | z and 5 | z (exponents 1 + 4v ≥ 4);
- c = w² is 4-powerful ⟺ w is a perfect square.
Neither filter is automatic along the multiples (evidence: z = 2³·7·79 at 2P —
15 ∤ z; w = 75,829,441 at 2P is not a square). THE SEAM: construct/prove a
subfamily of multiples with 15 | z, or prove w squarefull on an infinite
subfamily, or route the engine through the kernel decomposition (Theorem U1) so
that the 15- and w-layers are absorbed into kernel fourth powers. The r = 3
strike succeeded because 1944 = 2³3⁵ made the middle term 3-powerful BY
CONSTRUCTION; the r = 4 engine's parameter D = 15 is squarefree — the exact
structural difference, now named. Candidate next move (recorded, not run):
replace D = 15 by D = 15·15⁴ = 3⁵5⁵·(1)⁴-compatible parameters via the quartic
v² = u⁴ + D with D carrying the fourth-power-compatible kernel, and check
non-torsion of the mapped point — the engine machinery (V3's identity) is
parameter-generic in D and re-runs unchanged.

## Artifacts
- Verification: `/home/z/my-project/scripts/verify_it15_939.py`
- Receipt: `lane-939-algebraic/W15_it15_verify_output.txt`
- Mirrors: repo `wave-s107/`, TO-PUBLISH (this file), fork push (campaign branch).
