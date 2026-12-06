# DGENERIC_S108.md — THE ENGINE IDENTITY IS UNIVERSAL IN D + THE r=4 COLLAR LAW AT ALL PARAMETERS (Erdős #939)

**Round:** S108 (round-end T+10 continuation, 2026-12-06). **Lane:** lane-939-algebraic.
**Engine:** `scripts/engine939_S108.py`. **Receipt:** `S108_dgeneric_output.txt`
(lane + wave-s107 mirror). **Escalation executed:** the S107 pointer's
"fourth-power-compatible parameter sweep on the D-generic engine identity."

## THEOREM G1 — the D-generic engine identity (universal in D, proved symbolically)

For EVERY D ≥ 1 the quartic v² = u⁴ + D is birational to the Mordell form

  E_D : Y² = X³ − 4DX,   X = 2D/(v − u²),   Y = 4Du/(v − u²),

with inverse u = Y/(2X), v = u² + 2D/X.

**Proof (machine, one computation for all parameters):** with D a SYMBOL, sympy
reduces Y² − X³ + 4DX's numerator modulo (v² − u⁴ − D) to **0** (forward identity),
and the inverse residuals simplify to exactly 0 as rational-function identities
(ui_f − u = 0; vi_f = u² + (v − u²) = 0 + v). Receipt lines 1–5 of
`S108_dgeneric_output.txt`: forward remainder 0, inverse-u residual 0, inverse-v
residual 0, both universal flags True. This upgrades S107's V3 from the D = 15
instance to the universal law: every engine theorem that consumed the identity
(birational transport, multiple-generation, homogenization) now holds at ALL
parameters. ∎ (symbolic identity verified in the exact polynomial ring; the
calibration row re-lands the banked (7/4, 79/16) → (16, 56) on D = 15.)

## THEOREM G2 — the r=4 Collar Law, D-generic (universal in D)

Let u = x/z in lowest terms (gcd(x, z) = 1) and v = w/z² solve x⁴ + Dz⁴ = w².
Then:

  (a) **gcd(z, w) = 1 always.** If p | z and p | w then x⁴ = w² − Dz⁴ ≡ 0 (mod p),
      so p | x, contradicting gcd(x, z) = 1.
  (b) **gcd(x, w) = 1 ⟺ no prime of rad(D) divides x.** (⇒ direction of the
      converse) If p | x and p | w then Dz⁴ = w² − x⁴ ≡ 0 (mod p); p | z would
      break lowest terms, so p | D. (⇐) If p | D and p | x then w² = x⁴ + Dz⁴ ≡ 0
      (mod p), so p | w. Hence gcd(x, w) > 1 exactly when a rad(D) prime divides x.

**Machine verification:** every certified sweep solution satisfies
collar-pred-holds = True (e.g. D = 243: x = −3 → gcd(x,w) = 3 with 3 | x;
x = −11 → gcd = 1). This upgrades S107's D = 15 collar (gcd(x,w)=1 ⟺ 3,5 ∤ x)
to ALL parameters — the exact r=4 analogue of the r=3 Collar Law
(primitive ∧ rad(D) ∤ X). ∎ (elementary, complete as written)

## THEOREM G3 — fourth-power compatibility (the kernel carried by construction)

If D is 4-powerful (every prime exponent ≥ 4) then for EVERY engine solution,
a = x⁴ (exponents 4·v_p(x) ≥ 4) and b = Dz⁴ (p | z: exponent 4·v_p(z) ≥ 4;
p ∤ z: exponent v_p(D) ≥ 4) are 4-powerful **by construction** — no census, no
search. The r=4 kernel seam therefore reduces to c = w² alone (4-powerful ⟺ w a
perfect square). ∎ (two-line valuation argument, machine-certified per sweep row:
b_ok = True on every certified solution)

## G4 — the fourth-power-compatible parameter sweep (EVIDENCE, labeled)

16 four-powerful D ≤ 10⁵ enumerated: {32, 64, 243, 256, 729, 1296, 2592, 3125,
3888, 6561, 10000, 15625, 16807, 23328, 38416, 50625}. **5 lanes carry certified
engine solutions** (rational points found at small u; multiples 2P–5P homogenized
to EXACT integer solutions of x⁴ + Dz⁴ = w², every row re-verified by direct
bigint arithmetic):

- **D = 243** (3⁵): P = (54, 324); 2P–5P certified (x up to −39, w to 7 digits).
- **D = 729** (3⁶): P = (162, 1944); 5P lands w = 165859856675880907725 (21 digits).
- **D = 3125** (5⁵): P = (125, 625) from u = 5/2; 5P w = 2279682657974436345714249 (25 digits).
- **D = 3888** (2⁴3⁵): P = (144, 864); 5P w = 52477651594145365374591 (23 digits).
- **D = 23328** (2⁶3⁵): P = (324, 1944); 5P w = 86558527540194436079599924073241 (32 digits).

**Honest labels, per row:** (i) a = x⁴ 4-powerful TRUE by construction (G3);
(ii) b = Dz⁴ 4-powerful TRUE by construction (G3); (iii) **c = w² 4-powerful FALSE
on every certified row** — none of the found multiples has w a perfect square;
the c-seam is the open front; (iv) Lutz–Nagell non-torsion did NOT fire on these
engine points (y² | An is inconclusive-false in the tested variants — recorded,
not hidden) — **per-lane infinitude is NOT claimed**; the certified rows certify
existence of the 4-powerful-(a,b) families and nothing more. The per-lane
square-w sub-family is Faltings-finite per D (the banked dimension law), so the
seam can only be broken across parameters or by the D-generic non-torsion +
square-w subfamily instrument named next round.

## The named next instrument (no new names coined)

1. Non-torsion at the new D lanes by order computation (reduction mod primes:
   P torsion ⟹ nP ≡ O for the curve-order bound — a decidable certificate per D).
2. The square-w filter: among nP rows, search for w square (c-seam hits) — the
   sweep's row generator doubles as the filter's feed.
3. The 11 no-point lanes (32, 64, 256, 1296, 2592, 6561, 10000, 15625, 16807,
   38416, 50625): search-box miss (a ≤ 400, b ≤ 4) is NOT absence; widen or run
   the mwrank-style descent per lane.

## Artifacts

- Engine: `scripts/engine939_S108.py` (mirror: repo `wave-s107/`).
- Receipt: lane-939-algebraic `S108_dgeneric_output.txt` + wave-s107 mirror.
- Prior machinery: `WALL_ATTACK_S107_c.md` (IT-15, V1–V6), `battery939r4uni.py`
  (the universal-front battery), `COMPLETE_PROOF_ALGEBRAIC.md` (the r=3 1944-lane).
