# DOUBTER — B-19 / FULL ASSAULT S110 — audit of WAVE-1 E243R2 (Erdős #243, round 2)

Role: adversarial auditor. Budget law honored: each file read once, ≤30 calls.
Target: /home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p19-erdos-243/.
Method: independent re-run + independent exact-Fraction re-derivation (shares
no code with the battery) + Lean smuggle/statement audit + hand proof audit.

## 1. INDEPENDENT RE-RUN — PASS

`python3 battery243r2.py` exit 0; receipt reproduced BYTE-IDENTICAL (diff
clean vs pre-run backup). 1088 families (4·4⁴ wide + 2⁶ deep = 1088, arithmetic
re-derived), 0 positive-law failures, canonical saturates every depth, 7
saturating prefixes all Sylvester, negative controls as logged. No mismatch.

## 2. INDEPENDENT MATH ATTACK — NO CRACKS FOUND

My own verifier (`receipts/doubter243_independent.py` →
`receipts/doubter243_independent_output.txt`): pure `fractions.Fraction`
arithmetic, own Sylvester generator (product recursion, not the battery's
pairwise form — agreement of the two forms itself verified to depth 8), wider
space (d0 ∈ 2..7, slacks {0,1,2,3,5,8,40}, depth 5; deep d0=2 depth 6; 400
random big-jump families depth 5–7, slack up to 10⁶; full tight chain depth 7):
**15831 families, 0 failures.** Verified per family and per prefix:

- `window_surpass` P(k)+1 ≤ d_k — holds everywhere; induction proof
  hand-verified (base d0 ≥ 2, step P(n) ≤ d_n − 1 feeds d_{n+1} edge). SOUND.
- `window_deficit` Σ 1/d_i + 1/P(k) ≤ 1 in EXACT rationals — holds
  everywhere; proof hand-verified as the two-slack composition
  (deficit ∘ surpass). SOUND.
- `window_unit_unreachable` — no enumerated window prefix ever sums to 1.
  SOUND.
- `window_sat_forces` — saturation at k forces sub-saturation AND new-term
  tightness (both slacks vanish); checked at every saturating k. SOUND.
- `window_saturation_rigid` — saturation ⟺ term-by-term product recursion
  d_i = P(i)+1, verified in BOTH directions on every family/prefix. SOUND.
- `sylv_coincidence` — every saturating prefix in the whole space is a
  Sylvester prefix (found exactly 7, lengths 1..7, all canonical).
  SOUND: the tight recursion forces d0=2, d_{n+1}=P(n)·d_n+1 — unique.
- `sv_telescope` — canonical saturates every k ≤ 8; deficit ≤ everywhere,
  = exactly at Sylvester. SHARP as claimed.
- Encoding fidelity: Lean's dNum/dProd ratio equals the exact rational sum
  on every prefix of all 15831 families (validates the division-free reading).
- Honest-exclusion probe: 1/2+1/3+1/7+1/42 = 1 EXACTLY, window=False
  (42 < 43 breaks the growth edge), deficit fails — the window hypothesis is
  load-bearing and the round-2 claims (all hypothesis-conditional) honestly
  exclude it; ATTACKER.md SEAMS names it verbatim. Same for [2,3,6],
  [2,3,7,43,1806], [2,3,7,43,1807,3263442] (all exact unit representations
  OUTSIDE the window). Seed edge [1,2] also breaks the laws (d0 ≥ 2
  load-bearing). [3,4]: window-False with laws holding — window is sufficient,
  not necessary; the claims are one-directional, so NO crack.

## 3. LEAN AUDIT — CLEAN

- Smuggles: rg over Erdos243R2.lean for
  sorry/admit/native_decide/axiom-declaration/unsafe — ZERO. Only matches:
  prose ("zero sorry") and the 16 `#print axioms` receipt lines.
- Structure: 16 theorems + 3 defs counted (matches claim). `e243r2_board`
  has exactly 26 conjuncts in statement and 26 proof components.
  16 `#print axioms` entries. `#eval "E243R2_TAKENOUCHI_GREEN"` present.
  The 3 mandated Arsenal imports exist and resolve
  (Arsenal/ErdosTernary2/Basic.lean, Arsenal/CardinalWorlds.lean,
  Arsenal/CardinalWorldsV2.lean); `ErdosTernary2.lt_three_cases` and
  `isTernaryDigit` exist in the imported file.
- Tactic discipline: induction/rcases/refine/rw/simp only/omega/decide/exact/
  intro/have — all within the banked set; decide usages are kernel decisions
  on small closed numerals (sv 5 = 3263443 verified by my independent
  generator; certificates 41/42, 1805/1806, 43 = 1121₃ verified by hand).
- Statement fidelity: every theorem statement matches the informal claim it
  names (window_surpass / window_deficit / window_unit_unreachable /
  window_pos / window_sat_forces / window_saturation_rigid / sylv_coincidence
  / sv_telescope / sv_window_family / certificates). Nat truncated `−` in
  the growth hypothesis is harmless: hd+hg force all terms ≥ 2, and the
  omega steps model truncated subtraction exactly. Proof scripts
  hand-verified step-by-step (each omega goal is linear in its atoms;
  the mul_le_mul_right chains are the two-slack composition) — structurally
  sound; CI (lane-20) is the compile gate per campaign law.

## 4. CRACKS FOUND (all minor; none RED)

1. `receipts/battery243r2_run.log` was CLAIMED in ATTACKER.md FILES but
   ABSENT. REPAIRED: written from this audit's re-run stdout.
2. Battery dead code: `neg_ok = (… or True)` is vacuous and unused; negative
   controls are logged, not asserted. Harmless (log lines themselves are
   honest); remove next round.
3. ATTACKER.md prose "depth-7 chains to 3263443" understates: the tight
   depth-7 chain reaches 10650056950807; 3263443 is the depth-6 term.
   Receipt table is exact.
4. Battery negative controls never probe the seed edge d0 < 2; my verifier
   probed [1,2] (laws break — seed hypothesis load-bearing).
5. The rational reading "dNum/dProd = Σ 1/d_i" lives in docstrings + battery;
   no ℚ-valued bridge lemma in this kernel. Validated numerically here
   (15831 families); formal bridge is a hardening item.
6. `window_ternary_digit` is content-free glue (any Nat mod 3 < 3) — true,
   non-load-bearing, present for the Arsenal import mandate. Do not oversell.

## VERDICT: GREEN

Battery reproduced byte-identical; independent Fraction attack on 15831
families found zero counterexamples to any round-2 law; saturation ⟺ product
recursion confirmed both directions; Sylvester is the unique saturator in a
15× wider space than the battery's; the out-of-window unit representations
are honestly excluded; the Lean kernel is smuggle-free, faithful, and
structurally sound. Hardening items 1–6 above are cosmetic or next-round.

— DOUBTER B-19, receipts: doubter243_independent.py,
doubter243_independent_output.txt, battery243r2_run.log (repaired).
