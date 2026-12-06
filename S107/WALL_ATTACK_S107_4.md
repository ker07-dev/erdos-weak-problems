# WALL ATTACK S107-4 — THE D-CLASS COMPLETION (command layer's own hands; agent channel dead x4)

ROUND S107 of the Erdős weak-problems campaign. BOSS order: complete the
proofs. Lane: Erdős #939 algebraic (the 4-powerful splice program). Prior
state (S106, W2-h): IT-15 — x⁴ + 15y⁴ = z² infinitely many integer solutions,
via the splice landing (16,56) on E: Y² = X³−60X, Nagell–Lutz non-torsion.

## THE D-CLASS THEOREM (PROVED this round; universal unconditional)

**P1 (splice identity, universal).** For every integer D ≥ 1, the rational map
X = 2D/(v−u²), Y = 4Du/(v−u²) carries every point of the quartic
Q_D: v² = u⁴ + D to the cubic E_D: Y² = X³ − 4DX. The residual's numerator is
exactly 8D²(v² − u⁴ − D) — machine-verified symbolically (SymPy), and the
identity is a one-line hand derivation: 8D²·(v²−u⁴−D) = 0 on Q_D.

**P2 (inverse splice, universal).** u = Y/(2X), v = Y²/(4X²) + 2D/X — the
residual vanishes on E_D (machine-verified symbolically). The splice is a
birational equivalence Q_D ↔ E_D.

**P3 (ignition certificate).** If D = z² − x⁴ for integers x ≥ 1, z ≥ x²+1,
then Q_D carries the integer point (u,v) = (x,z) and its splice image is
AUTOMATICALLY INTEGRAL: X = 2(z+x²), Y = 4x(z+x²) — because
(z−x²)(z+x²) = D makes the denominators divide exactly. Nagell–Lutz on E_D
(A = −4D, B = 0; torsion ⟹ Y = 0 or Y² | 256D³): screen the ladder
P, 2P, 4P, 8P (exact rational arithmetic). ANY screen pass ⟹ P non-torsion ⟹
rank(E_D) ≥ 1 ⟹ infinitely many rational points on E_D ⟹ (splice) on Q_D ⟹
(denominator clearing — machine-asserted in the solution tower) infinitely
many INTEGER solutions of a⁴ + D·b⁴ = c².

**P4 (class table, D ≤ 200, dual-verified).** 32 D's IGNITED — each with the
certificate (x, z, integral P, screen point, doubling depth), on-curve receipt
by integer arithmetic and independent N-L screen:
D ∈ {3, 8, 15, 19, 20, 24, 35, 40, 48, 51, 63, 73, 80, 84, 88, 99, 104,
105, 115, 120, 128, 129, 143, 144, 148, 159, 163, 168, 175, 180, 195, 200}.
6 D's SCREEN-UNKNOWN (representation exists, screen silent at P..8P):
{9, 33, 65, 68, 153, 185} — may still be ignitable by other rational points;
NOT claimed either way. 162 D's have NO y=1-representation: D = z² − x⁴ forces
D mod 16 ∈ {0,1,3,4,8,9,12,15} (x⁴ ≡ 0,1; squares ≡ 0,1,4,9 mod 16) — the
residue-class law, confirmed exactly by the table's residue census.

**IT-15 REPRODUCTION (consistency receipt).** D=15: x=1, z=4 (1+15=16);
P = (10,20); 2P = (16, −56) — the sign-sibling of the banked IT-15 point
(16,56) — same x-line, curve-verified; the S106 strike sits inside the
D-class theorem as its D=15 member.

**THE SOLUTION TOWER (mechanism receipt, D=15).** 1⁴+15·1⁴=4²; 7⁴+15·4⁴=79²;
191⁴+15·33⁴=36724²; 1439⁴+15·4424⁴=75829441²; 1526209⁴+15·530335⁴ =
2571433591444²; 656537273⁴+15·231471372⁴ = 478390155076490959² — every line
machine-checked true; denominators clear at every rung (the theorem's
clearing lemma asserted in code).

## HONEST SCOPE (exact)

PROVED: the D-class theorem as stated — for every ignited D, INFINITELY many
integer solutions of x⁴ + Dy⁴ = z², by rank ≥ 1 (the class is unconditional:
no unproven hypothesis, the certificate is per-D machine-verified).
NOT PROVED: (a) ignition for the 162 no-representation D's and the 6
screen-unknown D's (the y=1 family is one ignition family among possible
others — e.g. rational points with y ≥ 2; the residue-class obstruction
mod 16 is PROVED for the y=1 family only); (b) the #939 YES-pole itself —
the pairwise-coprime 4-powerful triple seam (the collar + squarefull-z
filters) remains the named next object; the D-class theorem supplies the
infinite-solution banks the collar filter must feed on, for every ignited D.

## FILES
- dclass_S107.py — the engine (P1/P2 symbolic identities; P3/P4 table with
  dual receipts; the solution tower with clearing assertions).
- dclass_S107_output.txt — ALL GREEN receipt.

The engine never stops; it never lies. In English, always.
