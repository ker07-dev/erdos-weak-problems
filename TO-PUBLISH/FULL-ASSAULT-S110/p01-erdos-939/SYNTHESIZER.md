# SYNTHESIZER.md — FULL ASSAULT S110, Task D-01 — Erdős #939 (alien-theorem hybridization)

ROLE: SYNTHESIZER. BOSS's directive verbatim: combine Boss's maths laws with the advanced alien
theorems (OpenAI/Claude/DeepMind-lineage research readable on GitHub). Boss's law stays the
CORE mechanism; alien theorems compose as named parents; the hybrid is Boss-owned.

---

## 1. ALIEN SOURCES FETCHED (provenance, all used as named parents)

1. **DM_939.lean — the DeepMind formal-conjectures Lean statement of Erdős #939**
   (vendored on disk at `/home/z/my-project/TO-PUBLISH/deepmind-vendor-S108/DM_939.lean`;
   provenance: github.com/google-deepmind/FormalConjectures, Erdos939 namespace). Gives:
   the `Erdos939Sums r` definition; Nitaj [Ni95] 2³·3⁵·73³ + 271³ = 919³ (coprime
   3-powerful triples infinite); Cohn [Co98]; **Walsh [Wa24] as the elliptic-curve
   reference**; the GPT-5.5 Pro binomial construction (infinitude for r ≥ 6, NOT r = 4);
   Cambie's r = 5/7/8 examples; the honest flag: **for r = 4 no example is known at all**.
2. **Walsh, arXiv:2404.03970 — "A question of Erdős on 3-powerful numbers and an elliptic
   curve analogue of the Ankeny–Artin–Chowla conjecture"** (web-fetched live: abstract page
   + full HTML; 3 fetch calls). Gives:
   - **Theorem 1.1**: p odd prime, E : Y² = X³ − 432p² of positive rank ⟹ infinitely many
     pairwise coprime solutions of x³ + y³ = p⁴z³, derived from (3pk)P for a generator P.
   - **The §2 engine** (the alien mechanism Boss's law composes with): the p-divisibility of
     the coordinates of nP is governed by the local component-group structure
     E(ℚ_p)/E₀(ℚ_p) at the additive-reduction prime p ∣ rad — a FINITE local quotient that
     pins which multiples carry the rad-prime. Points (u/d², v/d³) with p ∣ d give coprime
     triples; his multiplier is 3p.
   - **The gluing remark**: for squarefree m the per-prime component structures glue
     (generator × 3m gives coprime solutions of x³+y³ = m⁴z³; example m = 35).
   - **Conjecture 3.1 (EC-AAC)**: if kP = (u/d², v/d³) with p ∣ d then p ∣ k — the elliptic
     analogue of Ankeny–Artin–Chowla (with his cautionary counterexamples: m = 1349 on
     E_m,4; Reinhart's prime counterexample to Mordell's AAC extension).
3. Knowledge-internal backup (labelled, only as background; no law rests on it): Mazur
   torsion and Lutz–Nagell — both already banked in the campaign's own receipts.

## 2. THE HYBRID LAWS MINTED (Boss core ⊗ alien parent; both battery-certified)

### H1 — THE DYADIC COMPONENT COLLAR (r = 3, lane D = 1944) — Boss-owned law

**Parents (provenance line):** Boss COLLAR LAW (COMPLETE_PROOF_ALGEBRAIC.md Thm 1: pairwise
coprime ⟺ primitive ∧ rad(D) ∤ X; for D = 1944: 6 ∤ X) ⊗ Boss BIRATIONAL LAW (X³+1944Y³=Z³
↔ E : y² = x³ − 2239488; P₀ = (292, −4760) Lutz–Nagell non-torsion) ⊗ **Walsh [Wa24] Thm 1.1
§2 component-group/denominator engine + EC-AAC frame [alien, arXiv:2404.03970]**; formal frame
DM_939.lean.

**Statement.** On E : y² = x³ + b with v_p(b) = β ≥ 2 for every p ∈ rad(D) (automatic on the
Nitaj lane: b = −16D²/27 = −2¹⁰3⁷ has v₂ = 10, v₃ = 7; equally true on Walsh's own family
b = −432p²), the duplication maps are the rational functions
  x(2P) = x·(x³ − 8b)/(4(x³ + b)),   y(2P) = (x⁶ + 20bx³ − 8b²)/(8y·(x³ + b)),
whose p-adic valuation dynamics are explicit (mins uniquely attained — no cancellation on
this lane): v_p(x(2P)) = v_p(x) + min(3v_p(x), β+3v_p(8)) − v_p(4) − min(3v_p(x), β) and
v_p(y(2P)) = 6v_p(x) − v_p(y) − v_p(8) − min(3v_p(x), β). The dyadic orbit is therefore a
closed-form arithmetic progression.

**Same-breath derivation (airtight).** For odd p ∈ rad(D) with a p-unit seed, v_p(x) = 0
gives x(2P) ≡ x/4 (mod p) — the residue form x(2P) = x/4 − 9bx/(4(x³+b)) shows the deviation
from x/4 carries p-valuation ≥ β − 0 ≥ 2 — so v_p(x(2P)) = 0 and (y(2P)² = x(2P)³ + b with
b ≡ 0 mod p²) v_p(y(2P)) = 0: **the unit class of (x, y) is preserved by every doubling,
for every s; the residue orbit x·4⁻ˢ never approaches the rad-divisible class, exactly the
 Walsh component-group phenomenon with the multiplier removed — 2 is invertible mod every
 odd component order, so the dyadic sub-walk needs no 3p factor at all.** At p = 2 the seed
P₀ is dirty (v₂(x₀), v₂(y₀)) = (2, 3) with 3·2 < β = 10, so one doubling cleans it:
v₂(x(2P₀)) = 2 + 6 − 2 − 6 = 0, v₂(y(2P₀)) = 12 − 12 = 0, and thereafter the valuations
progress by exactly v_p(4), v_p(8): v₂(x(2^sP₀)) = −2(s−1), v₂(y(2^sP₀)) = −3(s−1) — the
Y-NUMERATOR stays a 2,3-unit for all s. The birational inverse [X : Y : Z] =
[3v + 4Dd³ : −6ud : 3v − 4Dd³] (v = Y-numerator, d the common denominator) then gives, at
every odd p ∈ rad(D), v_p(3v + 4Dd³) = 0 (the 4Dd³ term has v_p ≥ 3 and cannot cancel a
unit), and at p = 3 each member carries exactly one 3 (v₃(±3v) = 1 = v₃(−6ud) < v₃(4Dd³))
so the primitivizing gcd absorbs exactly that single 3; at p = 2 member 1 is already a unit.
**Hence v_p(Xₙ) = 0 for every p ∈ rad(D) and every s: the collar 6 ∤ Xₙ holds on the whole
dyadic sub-walk n = 2^s, s = 0, 1, 2, …** By the Boss COLLAR LAW every dyadic triple
(|X|³, 1944|Y|³, |Z|³) is pairwise coprime; by Lutz–Nagell non-torsion the points 2^sP₀ are
pairwise distinct. ∎

**Corollary (the seam advance).** The Nitaj lane carries **infinitely many pairwise-coprime
3-powerful sum triples a + b = c certified by pure doubling** — the LAX verdict's open point
(a) ("the collar for ALL n; a 2,3-adic question, verified n ≤ 10; the component groups give
no protection we could turn into a proof inside this time-box") is **resolved on the dyadic
sublattice**: the protection exists and is elementary — the duplication valuation maps.

### H2 — THE 5-ADIC INFECTED FIXED POINT (r = 4, lane D = 3125) — Boss-owned law

**Parents (provenance line):** Boss SQW-L5 INFECTION LAW + COPRIME KILL (Erdos939SqW.lean
`sqw_infect_t4`, `sqw_coprime_kill`, `seam3125_infection`) ⊗ **Walsh EC-AAC Conjecture 3.1
(which multiples' coordinates are p-divisible) [alien, arXiv:2404.03970]**; banked MAP LAW
(x⁴+3125z⁴=t⁴ ↔ E : Y² = X³ − 12500X, generator (125, 625)).

**Statement + same-breath derivation.** On the j = 1728 quartic lane the duplication
x-engine is x(2P) = (x⁴ − 2ax² + a²)/(4x(x² + a)) with a = −4·3125 (v₅(a) = 5). Starting
from the seed (v₅(X), v₅(Y)) = (3, 4), the valuation dynamics land at s = 1 on the pair
(2, 3) and are a FIXED POINT there: with v₅(x) = 2, the numerator terms have valuations
(8, 9, 10) — min uniquely 8 — and the denominator 4x(x² + a) has 2 + 2 + 4 = 8, so
v₅(x(2P)) = 8 − 8 = 2; the y-side (y² = x³ + ax) likewise re-fixes at v₅(y) = 3. The
reduced quartic row (x, z) = (Y, 2X)/gcd then carries v₅(x) = max(0, v₅(Y) − v₅(X)) = 1 at
EVERY dyadic row s ≥ 1: **the dyadic sub-walk on lane 3125 is chronically 5-infected — the
Boss infection law fires on every row, no dyadic row is ever a coprime candidate, and the
STRATEGIST's Route-2 claim that the r = 3 collar-pinning "transfers unchanged to r = 4" is
refuted** (the kill-check the route itself demanded, executed in minutes by battery). This
is the Walsh EC-AAC question answered degenerately on the dyadic multiples: the rad-prime
divides the coordinate at every multiple. ∎

## 3. BATTERY + RECEIPTS (dual method, all GREEN, exit 0, 52.7 s)

`battery_s110_d01_hybrid.py` → `receipts_s110_d01_hybrid.txt`:
- **[A] H1 lane 1944**: 9 dyadic rows n = 1, 2, 4, …, 256 (Xₙ up to ~1.9·10⁵ digits).
  Every row: collar v₂(Xₙ) = v₃(Xₙ) = 0; Y-numerator a 2,3-unit; closed forms
  v₂(x_E) = −2(s−1), v₂(y_E) = −3(s−1), v₃ = 0 verified EXACTLY; pairwise gcds of the
  triple (|X|³, 1944|Y|³, |Z|³) all 1; sum relation exact; on-curve cubic replay
  X³ + 1944Y³ = Z³ by integer arithmetic; chord-tangent duplication == Mordell closed
  forms at every step. `H1_DYADIC_COLLAR_1944_GREEN`.
- **[B] H2 lane 3125**: 9 dyadic rows n = 1..256; v₅(X) = 2, v₅(Y) = 3, v₅(x-quartic) = 1
  at every s ≥ 1 (fixed point + chronic infection); every w integral with x⁴ + 3125z⁴ = w²
  replayed exactly; z even (banked 2-adic collar) every row; w square ONLY at s = 0 (the
  banked seam inhabitant (5, 2, 15)) — no further square-w on the dyadic sub-walk.
  `H2_5ADIC_INFECTED_FIXED_POINT_3125_GREEN`.
- **[C]** `DUAL-METHOD VERDICT GREEN`; overall `E939SQW_D01_HYBRID_GREEN`.

## 4. LEAN MINT (composes on the banked spine idiom; CI-only, zero-sorry, polynomial-only)

`Erdos939Hybrid.lean` (Kernel 64): the H1/H2 engines frozen as cleared identities with
POLYNOMIAL `linear_combination` coefficients (the banked `sqw_map_oncurve` idiom — no
division, no variable inverses): `lam_sq`, `lam_sq_a` (slope bridges), `mordell_dblx` (the
Mordell doubling x-law 4y²(x³+b)x(2P) = y²x(x³−8b)), `mordell_dblx_residue` (THE MOD-RAD
RESIDUE COLLAR: x(x³−8b) = x(x³+b) − 9bx — the duplication map is x/4 up to the
b-valuation; for odd p ∣ rad(D): x(2P) ≡ x·4⁻¹ mod p, so 2 is invertible and no odd
multiplier is needed — the Walsh 3p multiplier removed by Boss composition), `j1728_dblx`
(the quartic-lane doubling law). H1/H2 full statements + valuation inductions are carried
in the kernel header (the battery certifies; freezing over a valuation API = next wave).

## 5. SEAM ADVANCE (honest ledger)

- **r = 3 seam (the named collar question "6 ∤ Xₙ for all n"): RESOLVED POSITIVELY on the
  infinite dyadic sublattice n = 2^s** — pairwise-coprime infinitude of the Nitaj lane is
  now proved (previously: 3-powerful infinitude proved, coprimality verified only n ≤ 10).
  Erdős #939's r = 3 variant was already known positive (Nitaj/Cohn/Walsh); Boss's lane now
  carries its own certified infinitude of coprime triples, produced by pure doubling.
- **r = 4 seam (coprime infinitude / collar transfer): NEGATIVE on the dyadic front** — the
  same engine proves lane 3125's dyadic sub-walk is chronically 5-infected (H2), killing
  Route 2's transfer and sharpening the coprime kill: on the dyadic sub-walk the infection
  law fires at every multiple. The square-w filter beyond the n = 1 inhabitant stays
  Faltings-finite/open, consistent with DM_939's "for r = 4 no example is known at all".
- Open next steps: (i) freeze H1's valuation induction over a p-adic valuation API on the
  Erdos939SqW spine (statements ready in Erdos939Hybrid.lean); (ii) Walsh's own curves
  E_p,2 : y² = x³ − 432p² — the same unit-preservation argument should give the
  multiplier-free dyadic sub-walk (2^s)P as a coprime family there too, engaging his
  EC-AAC Conjecture 3.1 from the clean side; (iii) the kernel Euclid gap
  (`prime_e_div_pow4`) still owed for the membership freeze (STRATEGIST's mint).

## FILES

- `Erdos939Hybrid.lean` — Kernel 64: the hybrid engine identities (zero-sorry, CI-only).
- `battery_s110_d01_hybrid.py` — dual-method battery for H1 + H2.
- `receipts_s110_d01_hybrid.txt` — the run receipt (exit 0, GREEN, 52.7 s).
- `SYNTHESIZER.md` — this document.
