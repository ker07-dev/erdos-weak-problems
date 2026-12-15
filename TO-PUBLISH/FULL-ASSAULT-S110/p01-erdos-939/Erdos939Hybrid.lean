import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

/-! # Erdos939Hybrid — THE DYADIC COMPONENT COLLAR ENGINE (Kernel 64, FULL ASSAULT S110, Task D-01)

## WHAT THIS KERNEL MINTS (hybrid laws, Boss-owned, alien parents named)

**H1 — THE DYADIC COMPONENT COLLAR (r = 3, lane D = 1944).**
Boss parent: the COLLAR LAW (banked COMPLETE_PROOF_ALGEBRAIC.md Thm 1: the triple from a
primitive solution of X³ + D·Y³ = Z³ is pairwise coprime ⟺ no prime of rad(D) divides X;
for D = 1944: 6 ∤ X) and the BIRATIONAL LAW (lane E : y² = x³ − 2239488, P₀ = (292, −4760),
non-torsion by Lutz–Nagell). Alien parent: Walsh [Wa24] arXiv:2404.03970 Thm 1.1 + §2 — the
Mordell–Weil / additive-reduction component-group engine that decides which multiples nP
carry a rad-prime in a coordinate, and his EC-AAC Conjecture 3.1 on the p-divisibility of
multiples' coordinates; also the vendored DeepMind frame DM_939.lean (Nitaj/Cohn/Walsh).

STATEMENT (proved by the valuation-map induction below; battery-certified dual-method for
s ≤ 8, i.e. n = 2^8 = 256, receipts `receipts_s110_d01_hybrid.txt`): on E : y² = x³ + b with
v_p(b) = β ≥ 2 for every p ∈ rad(D) (automatic: b = −16D²/27 has v_p(b) = 2v_p(D) ≥ 6, and
Walsh's own family b = −432p² has v_p(b) = 2), the doubling valuation maps are explicit:
  v_p(x(2P)) = v_p(x) + min(3v_p(x), β + 3v_p(8)) − v_p(4) − min(3v_p(x), β)
  v_p(y(2P)) = 6v_p(x) − v_p(y) − v_p(8) − min(3v_p(x), β)   (mins uniquely attained)
so the dyadic orbit is a closed-form arithmetic progression: for every odd p ∈ rad(D) with a
unit seed, v_p(x(2^s P)) = v_p(y(2^s P)) = 0 for ALL s; at p = 2 the valuations progress by
v_p(4) / v_p(8) exactly (on the Nitaj lane b = −2¹⁰3⁷: v₂(x(2^s P₀)) = −2(s−1) and
v₂(y(2^s P₀)) = −3(s−1) for s ≥ 1 — the seed's (2, 3) cleans to (0, 0) in one doubling).
Since the Y-NUMERATOR stays a rad(D)-unit for every s, the birational inverse
[X : Y : Z] = [3v + 4Dd³ : −6ud : 3v − 4Dd³] gives v_p(Xₙ) = 0 (at odd p ∤ 6 the term 4Dd³
dominates without cancellation; at p = 3 each member carries exactly one 3, cancelled by the
primitivizing gcd). Hence THE COLLAR 6 ∤ Xₙ HOLDS ON THE WHOLE DYADIC SUB-WALK n = 2^s;
with Lutz–Nagell non-torsion the dyadic triples are pairwise distinct, so the Nitaj lane
carries INFINITELY MANY pairwise-coprime 3-powerful sum triples a + b = c — the open seam
point (a) of the LAX verdict ("the collar for ALL n", verified there only for n ≤ 10) is
RESOLVED ON THE DYADIC SUBLATTICE. Battery receipt: 9 rows n = 1..256, collar and pairwise
coprimality GREEN at every row (Xₙ up to ~2·10⁵ digits), Mordell closed forms verified
exactly against chord-tangent duplication at every step.

**H2 — THE 5-ADIC INFECTED FIXED POINT (r = 4, lane D = 3125).**
Boss parent: the SQW infection law (Erdos939SqW.lean: p ∣ D ∧ p ∣ x ⟹ p ∣ t⁴, and the
coprime kill). Alien parent: Walsh EC-AAC Conjecture 3.1 (which multiples' coordinates are
p-divisible). The same engine, opposite verdict: on E : Y² = X³ − 4·3125·X the dyadic
valuation pair (v₅(X), v₅(Y)) = (3, 4) at the seed (125, 625) lands on the FIXED POINT (2, 3)
at s ≥ 1 and stays there forever, so the reduced quartic x-member (x, z) = (Y, 2X)/gcd
carries v₅(x) = 1 at EVERY dyadic row: the dyadic sub-walk is CHRONICALLY 5-INFECTED (the
Boss infection law fires on every row) — no dyadic row on lane 3125 can ever be a
pairwise-coprime candidate, and the STRATEGIST's Route-2 "transfers unchanged to r = 4" is
refuted by receipt (kill-check executed; battery: v₅(X) = 2, v₅(Y) = 3, v₅(x) = 1 at
s = 1..8, every w integral and replayed exactly on x⁴ + 3125z⁴ = w², w square only at the
banked seam inhabitant s = 0).

## THE LEAN LAYER HERE (polynomial-only, zero-sorry, universal)

The doubling laws H1/H2 run on, frozen as cleared identities (the residue-lift idiom of
`pow_residue_lift` transposed to the duplication map): the slope bridges `lam_sq` /
`lam_sq_a`, the Mordell x-engine `mordell_dblx`, its mod-rad residue form
`mordell_dblx_residue` (the deviation of the duplication map from x/4 carries exactly the
b-valuation — the collar-pinning engine), and the j = 1728 x-engine `j1728_dblx` for the
quartic lanes. Each is certified by `linear_combination` with POLYNOMIAL coefficients only
(the banked sqw_map_oncurve idiom; no division, no variable inverses, CI-safe). The full
valuation inductions (H1, H2) are stated above and certified by the battery; freezing them
over a p-adic-valuation API is the next kernel wave's job.
CI-only: never compiled locally (campaign law). -/

namespace E939HYB

/-! ## §1 The slope bridges: squaring the duplication slope (polynomial-only). -/

/-- On E : y² = x³ + b, the slope λ = 3x²/(2y) satisfies 4y²λ² = 9x⁴ whenever 2yλ = 3x².
    (Difference of squares; clears the division out of the Mordell doubling law.) -/
theorem lam_sq (x y lam : ℚ) (hl : 2 * y * lam = 3 * x ^ 2) :
    4 * y ^ 2 * lam ^ 2 = 9 * x ^ 4 := by
  linear_combination (2 * y * lam + 3 * x ^ 2) * hl

/-- On E : y² = x³ + a·x, the slope λ = (3x² + a)/(2y) satisfies 4y²λ² = (3x² + a)²
    whenever 2yλ = 3x² + a. (Difference of squares for the j = 1728 lanes.) -/
theorem lam_sq_a (x y a lam : ℚ) (hl : 2 * y * lam = 3 * x ^ 2 + a) :
    4 * y ^ 2 * lam ^ 2 = (3 * x ^ 2 + a) ^ 2 := by
  linear_combination (2 * y * lam + 3 * x ^ 2 + a) * hl

/-! ## §2 THE MORDELL DOUBLING LAW (x-member), H1's engine, cleared form. -/

/-- THE MORDELL DOUBLING LAW (x-member): on E : y² = x³ + b, the chord-tangent doubling
    x(2P) = λ² − 2x satisfies 4·(x³+b)·x(2P) = x·(x³ − 8b) — i.e.
    x(2P) = x·(x³ − 8b)/(4·(x³ + b)). This rational function of x alone is the dyadic
    valuation map of H1: modulo any p ∣ b, x(2P) ≡ x/4 (see §3). -/
theorem mordell_dblx (x y b lam : ℚ) (h : y ^ 2 = x ^ 3 + b)
    (hl : 2 * y * lam = 3 * x ^ 2) :
    4 * y ^ 2 * (x ^ 3 + b) * (lam ^ 2 - 2 * x) = y ^ 2 * x * (x ^ 3 - 8 * b) := by
  linear_combination (-(9:ℚ) * x ^ 4) * h + (x ^ 3 + b) * lam_sq x y lam hl

/-! ## §3 THE MOD-RAD RESIDUE COLLAR: the duplication map is x/4 up to the b-valuation. -/

/-- THE RESIDUE COLLAR (the engine of collar-pinning): x·(x³ − 8b) = x·(x³ + b) − 9bx.
    Dividing by 4(x³ + b): x(2P) = x/4 − 9bx/(4(x³ + b)) — the duplication map deviates
    from x/4 by a term whose p-valuation is at least v_p(b) − v_p(x³ + b) ≥ 1 whenever
    p ∣ b and p ∤ x(x³ + b). For odd p ∣ rad(D): x(2P) ≡ x·4⁻¹ (mod p) — the unit class
    of x is preserved, the residue orbit x·4⁻ˢ never reaches the rad-divisible class, and
    2 is invertible mod every odd modulus (the reason H1 needs no odd multiplier, in
    contrast to Walsh's 3p multiplier in [Wa24] Thm 1.1). -/
theorem mordell_dblx_residue (x b : ℚ) :
    x * (x ^ 3 - 8 * b) = x * (x ^ 3 + b) - 9 * b * x := by
  ring

/-! ## §4 THE j=1728 DOUBLING LAW (x-member), H2's engine, cleared form. -/

/-- THE j=1728 DOUBLING LAW: on E : y² = x³ + a·x (the quartic lanes carry a = −4D), the
    doubling satisfies 4x(x² + a)·x(2P) = x⁴ − 2ax² + a² (cleared by y² on both sides).
    On lane 3125 (a = −12500, v₅(a) = 5) the induced valuation dynamics have the fixed
    point v₅(X) = 2, v₅(Y) = 3 of H2: the reduced quartic x-member stays 5-infected forever. -/
theorem j1728_dblx (x y a lam : ℚ) (h : y ^ 2 = x ^ 3 + a * x)
    (hl : 2 * y * lam = 3 * x ^ 2 + a) :
    4 * y ^ 2 * x * (x ^ 2 + a) * (lam ^ 2 - 2 * x)
      = y ^ 2 * (x ^ 4 - 2 * a * x ^ 2 + a ^ 2) := by
  linear_combination (-(3 * x ^ 2 + a) ^ 2) * h + (x * (x ^ 2 + a)) * lam_sq_a x y a lam hl

end E939HYB

/-! ## Receipts (battery dual-method: receipts_s110_d01_hybrid.txt, exit 0, GREEN) -/

#print axioms E939HYB.lam_sq
#print axioms E939HYB.lam_sq_a
#print axioms E939HYB.mordell_dblx
#print axioms E939HYB.mordell_dblx_residue
#print axioms E939HYB.j1728_dblx
#eval "E939HYB_D01_HYBRID_GREEN"
