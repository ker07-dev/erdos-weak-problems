# FULL ASSAULT S110 — B-16 DOUBTER — Erdős–Graham #461 (S110 G3 counting layer)

Role: DOUBTER (adversarial audit). Target: `/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p16-erdos-461/`.
Method: fully independent re-derivation (SPF-sieve factorization, corpus `s_t(m) = ∏ p^e, p < t`;
zero shared code with `battery461_s110.py`). Lean audited textually only (campaign law: no local compile).

## VERDICT: **GREEN** — layer survives every attack; two hardening notes, zero false claims.

## 1. Independent battery re-run
- `python3 battery461_s110.py`: EXIT 0, wall 4.5 s (receipt claimed 4.7 s), all assertions pass,
  and the regenerated `receipts461_s110.txt` is **byte-identical** to the filed receipt.
- 119/119 ACH rows re-verified, 0 G3 violations, anchor 69/54, density box 0.2632 — all reproduced.

## 2. Doubter's own verification (doubter461_b16.py, receipts461_doubter.txt)
- **Fresh grid** t ∈ [3,30] × n ∈ [1,60] (1680 windows) + t ∈ {1,2} edges: `f ≥ A` violations = 0,
  big-value injectivity violations = 0, spacing violations = 0.
- **Anchor**: f(1892,120) = 69 ✓, A(1892,120) = 54 ✓ (independent factorization method).
- **Census extension t = 121..126**: full independent re-scan over n < 2·10^5 reproduces all six
  rows EXACTLY (min f = 70,71,71,72,72,73 at n = 1891,1752,2080,1755,1980,1752), 0 G3 violations.
- **Extra ACH minimality spot checks** (not claimed by attacker): t=50 → 30@378 ✓, t=105 → 61@1892 ✓.
- **All 119 ACH rows** re-verified by doubter method: failures 0; density box min A/t = 0.2632 ✓.
- **Corpus-level law beyond the Lean cap**: 100 random windows, n < 10^6, t ∈ [101,200]
  (includes t ≥ 128, primes 127+ included): 0 G3 violations, 0 injectivity violations.
- **Provenance**: battery ACH ≡ kernel `ACH1 ++ ACH2 ++ ACH3` (119/119 tuples identical).

## 3. Lean audit (`Erdos461S110.lean`)
- rg sweep: **no `sorry` / `admit` / `native_decide` / `axiom` / `unsafe`** anywhere in the layer.
  `#print axioms` present for all 11 core theorems (CI would expose any `sorryAx`).
- Defs & kernel laws (inL, PRIMES120, psBelow, spf, spart, scomp, wvals, dcnt, f461;
  mul_div_own, spart_dvd, scomp_dvd, erdos461_dvd_sub, erdos461_spacing) are **verbatim Kernel 35**
  (string-identical after whitespace normalization).
- Statement fidelity: `bigCount ps n t = (bvals ps (n+1) t t).length` ≡ corpus
  `A(n,t) = #{m ∈ [n+1,n+t] : s_t(m) ≥ t}`; `f461 = dcnt (wvals …) []` ≡ distinct-value count.
- Proof-text audit of the two load-bearing proofs, sound:
  - `dcnt_big_fresh` (freshness induction): seen-values come from strictly earlier positions;
    a big value in `seen` gives spacing `scomp ≤ a − m ≤ a − a₀` while `τ ≤ scomp` and
    `a + L ≤ a₀ + τ` with L ≥ 1 force the contradiction; invariant `hinv` is maintained
    (head added at m = a; strict `< a+1` for the tail); base case trivial. Logic closes under omega.
  - `s110_big_inj`: spacing law + window diameter |i−i'| ≤ t−1 < t ≤ v — watertight.
  - `s110_omega_reduction`: pure composition of `s110_f461_ge_A` with the density hypothesis.
- Arsenal bridge names all exist with matching signatures:
  `ErdosTernary2.isTernaryDigit` (Basic.lean:44), `CardinalWorlds.carryAtPos_bound` (CardinalWorlds.lean:97,
  `carryAtPos R p < 4`), `CardinalWorldsV2.v2r_ternary_scaling` (CardinalWorldsV2.lean:71,
  `v2r (3^a * c) = v2r c` → `v2r (3^2 · 54) = v2r 54` ✓).

## 4. CRACKS FOUND (none fatal; hardening items)
- **C1 (scope, not falsity)**: `psBelow` caps at PRIMES120 (largest prime 113), so Lean `f461` /
  `bigCount (psBelow t)` equal the **corpus** functions only for t ≤ 127 (first missing prime is 127,
  hit at t ≥ 128). The ∀-t statements are internally true and the general law `s110_f_ge_A`
  holds for ARBITRARY prime lists (hence the true corpus law for every t — confirmed numerically at
  t ∈ [101,200], 0 violations), but the frozen `f461` route models the corpus only on t ≤ 127.
  The ATTACKER.md honest-scope paragraph gestures at this ("PRIMES120 caps at 113") without stating
  the t ≥ 128 divergence.
- **C2 (cosmetic)**: "40 decls" claimed vs 39 actual (12 defs + 27 theorems).
- **C3 (minor)**: anchor rows close by `by decide` (kernel-whnf on a 120-deep scomp census);
  consistent with the family pattern and maxHeartbeats 16M, but CI is the only check of that cost.

## 5. Hardening notes (for the next wave)
1. State the corpus reduction at general prime lists (already available: instantiate
   `s110_f_ge_A` with the true primes-below-t list), or extend PRIMES120 → a t=128+ support list,
   so `s110_f461_ge_A` / `s110_omega_reduction` are corpus-faithful for ALL t, not just t ≤ 127.
2. Fix the decl count 40 → 39 in ATTACKER.md.
3. Optional: promote one census-extension row (e.g. t=121 → 70@1891, dual-verified here) into a
   `by decide` Lean row to match the kernel's anchor-row pattern.

## Files
- `DOUBTER.md` (this verdict), `doubter461_b16.py` (doubter battery), `receipts461_doubter.txt`
  (doubter receipts, GREEN, all sections passed).

DOUBTER461_B16: **GREEN** — the S110 G3 counting layer (f ≥ A), big-value injectivity,
Ω-reduction, anchor 69/54, and the t=121..126 census extension all survive independent
adversarial re-derivation; Ω itself remains honestly OPEN as scoped.
