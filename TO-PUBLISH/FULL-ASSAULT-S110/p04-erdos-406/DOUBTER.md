# DOUBTER REPORT — FULL-ASSAULT-S110 / p04-erdos-406 (B-04, adversarial audit)

**VERDICT: GREEN.** Zero mathematical cracks. One reporting-level crack
(CRACK-R1: phantom "banked prior-round" file citation) found and repaired
inline. Independent battery re-run byte-identical; every deficit-window law
re-derived by a disjoint-method script; Lean kernel clean of smuggles with
statement fidelity and honestly-labeled D5 hypotheses.

## 1. Independent re-run

`python3 battery406_deficit.py` → exit 0; stdout **byte-identical** to
`battery406_deficit_output.txt` (diff empty). Receipt not rigged.

## 2. Crack hunt — `doubter406_indep.py` (fresh code, methods disjoint from the battery: digit-length i_max, exact-power bisection, `Fraction` width identities, literal receipt-list comparison, census margin to 2^560, independent v2 exactness). Result: `DOUBTER_INDEPENDENT_GREEN`, all 28 checks.

* **Certificates**: `2^84 < 3^53`, `3^17 < 2^27` — exact big-int ✓.
* **D1 (42·i_max ≤ 53·K)**: universal for **all K ≤ 600** (battery: ≤240),
  dual-method i_max agreement ✓.
* **D2 (34·K ≤ 27·i_max + 9)**: verified at the three riders
  (K=0/1/4: 0≤9, 34≤36, 136≤144) ✓.
* **D3 (window)**: `53/42 − 34/27 = 1/378` and `20/27 − 31/42 = 1/378`
  exactly; integer slack ≤ 1 on both window forms for K ∈ [1,2000] ⟹ real
  width `< K/378 + 1` ✓ (exact width is `K/378 + 10/27`; battery's `+2`
  bound is slack-1 conservative).
* **D4 (K₀ = 251 collision)**: `D_min(250) = 185` exactly (CAP(185)
  borderline), `D_min(251) = 186`, `D_min ≥ 186` for all K ∈ [251,400];
  face `31·250 = 7750 ≤ 42·185 = 7770 < 31·251 = 7781` exact ✓.
* **D6 (window kill set)**: window-empty ⟹ trit 2 in `4^K` for all
  K ∈ [1,120], zero counterexamples; kill list **identical elementwise** to
  the receipt's list, exactly **56 of 120** (64 survivors) ✓. `4^2 = 16 =
  121₃` dead (M ≥ 3 vs M ≤ 2) ✓.
* **Boundary cases**: K=120 window `[151,151]` with i_max=151 (boxed, not
  dead) ✓; K=119 `[150,150]` ✓.
* **Census**: `2^j` for j ≤ **560** (margin over the 520 D5 consumes):
  0/1-ternary exactly `{1, 4, 256}` ✓; `62K ≤ 15540 ⟺ K ≤ 250` ✓.
* **P1/P2/P3**: `3^(2^j) ≡ 1 (mod 2^(j+2))` for j ≤ 16 **with exactness**
  `v2(3^(2^j)−1) = j+2` (independent v2, LTE-predicted) ✓; periodicity lift
  ✓; rung lifted sums 8/16/256 ≡ 0 mod 8/16/32 + termwise congruence spots ✓.

## 3. Lean audit (`DeficitWindow406.lean`)

* **Smuggles**: rg for `sorry|admit|native_decide|axiom|unsafe|trust` —
  zero hits (only `#print axioms` receipt lines). `decide` census: 22
  occurrences = the two rational certificates (`2^84+1 ≤ 3^53`,
  `3^17+1 ≤ 2^27`) + microscopic literals (`2^2=4`, `2^4=16`, `2^3=8`,
  `2^1=2`, `0<2/0<3` pow_pos bases, `9%4=1`, `1%3=1`) — exactly as
  ATTACKER.md discloses.
* **Statement fidelity**: Lean D1–D6, P1–P3 match ATTACKER.md verbatim;
  30 theorems counted vs the claimed 30; 30 `#check` + 10
  `#print axioms` + 1 `#eval` marker receipt.
* **D5 hypotheses honestly labeled**: `hCAP` (CAP(185) over all 0/1-ternary
  Finset sums with `%3 = 1`) and `hCensus` (j ≤ 520 ⟹ j ∈ {0,2,8}) are
  explicit named hypotheses — no hidden input. Finset-sum form is
  semantically identical to the 0/1-ternary number form (ternary
  representation is a bijection); the census input is additionally
  battery-verified exhaustively below 2^520 (my margin: 2^560).
* **Engine vs repo ground truth**: `ternaryLog3`
  (Arsenal/CardinalWorlds.lean:653) = `if n < 3 then 0 else 1 +
  ternaryLog3 (n/3)` — exactly the unfolding the floor-law proofs use;
  `v2r` (line 646) matches the `v2r.eq_def`/`if_neg`/`if_pos` idiom with
  green precedent (CapLaw406.lean:116). Imports
  `Arsenal.ErdosTernary2.Basic`, `Arsenal.CardinalWorlds`,
  `Arsenal.CardinalWorldsV2` all exist in the repo ✓.

## 4. CRACKS

* **CRACK-R1 (reporting-level, REPAIRED inline)**: ATTACKER.md FILES section
  cites "banked from prior round, untouched: CapTower406.lean,
  battery406_captower.py, battery406_captower_output.txt" — **none of these
  exist** in the target dir or anywhere in the repo (project-wide grep finds
  only self-references). Provenance narrative about the "prior round
  multiplicative block" is unlocatable. Mathematics unaffected: the kernel
  imports nothing from them, no theorem depends on them, and every law of
  this round was independently re-verified. Fixed: doubter annotation added
  at the ATTACKER.md citation site.

## 5. Hardening notes

* **CI-pending watch list**: two omega finales require Presburger integer
  rounding beyond the rational relaxation — `cantorian_needs_cap_186`
  (42M ≤ 53K ∧ M < 2K ∧ K ≥ 251 ⊢ 186 ≤ 2K−M) and `cap185_census_imply_act`'s
  `K ≤ 250` (31K ≤ 7770). Both are valid over ℤ (max admissible M at K=251
  is 316 ⟹ D=186; 31·251 = 7781 > 7770) and Lean's `omega` is a complete
  integer decision procedure — expected green; these are the two spots to
  read first if CI objects.
* Battery T4a's `width ≤ K//378 + 2` is slack-1 conservative (true bound
  `≤ K//378 + 1`); harmless.
* Unused imports (`ErdosTernary2.Basic`, `CardinalWorldsV2` appear unused by
  the theorem bodies) — trim at next touch, cosmetic only.
* `#eval` marker string is a cosmetic receipt, proves nothing (by design).
* ATTACKER's window width loses the sharper constant (`K/378 + 10/27`);
  cosmetic.

## FILES

* `doubter406_indep.py` — NEW, independent dual-method audit,
  `DOUBTER_INDEPENDENT_GREEN`.
* `DOUBTER.md` — this report.
* `ATTACKER.md` — annotated at the CRACK-R1 citation site.
