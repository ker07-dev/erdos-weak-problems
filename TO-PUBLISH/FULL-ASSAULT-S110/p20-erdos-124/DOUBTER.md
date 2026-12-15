# DOUBTER.md — B-20 adversarial audit of the WAVE-1 attack on Erdős #124 (p20-erdos-124)

Auditor: DOUBTER, S110, task B-20. Independent re-run + own-method crack hunt + Lean audit.

## VERDICT: GREEN

All three kills are mathematically sound; the battery reproduces bit-exact; the Lean
layer is smuggle-free and every frozen statement is true as frozen. Two claim-precision
cracks logged below as mandatory round-3 hardening (prose overreach, not false theorems).

## 1. INDEPENDENT RE-RUN (battery)

`python3 battery124p.py` → EXIT=0, **285 PASS / 0 FAIL**; `diff` vs
`receipts/battery124p_output.txt` = **0 lines**. Receipt claim (285/285 dual-method)
reproduced exactly. No mismatch → no RED on this criterion.

## 2. CRACK HUNT — own methods, NOT the battery's code

- **KILL-1 (Størmer universe to 100)**: my own method = prime factorization
  (n < 100 with primes ⊆ {2,3,7} and even 2-adic exponent), cross-checked against
  direct 3^a·2^{2b}·7^c enumeration. Both give EXACTLY the 17-list
  1,3,4,7,9,12,16,21,27,28,36,48,49,63,64,81,84; 11,13,24,32,54,72 all excluded
  (odd 2-exponent or foreign prime). CONFIRMED. The Lean `S347_below100` 60-case
  (5×4×3 exponent bounds a≤4,b≤3,c≤2, 60 bullets = 60 goals) is the correct case
  split; all 60 closed constants verified by my enumeration.
- **KILL-2 (63-spine split)**: my own Fraction engine, depths 0–6 × 9 n-values:
  mass EXACT at every depth (Σ 1/leaf = 1/n), 7j+8 leaves pairwise distinct
  (INCLUDING the spine leaf — checked separately), min leaf 3n, max 63^{j+1}·n.
  One-step law 1/x = Σ_s 1/(sx) + 1/(63x) (s ∈ {3,4,7,9,12,28,36}) confirmed —
  this is the telescoping heart, and 84+63+36+28+21+9+7+4 = 252 is the whole story.
  Bridge: leaf-quotient sum == csum recursion == 252·63^j (my own integer method).
  Collision-freedom is real; the symmetric-tree seam is real too (depth-2 symmetric
  multiset 64 vs 30 distinct; 3·4 = 12 ∈ T) — largest-leaf descent is the correct
  escape and the attacker's mechanism claim is accurate.
- **KILL-3 (e124p_tail_complete)**: instances m = 5, 10, 100, 1000 with N ∈ {m, m−1, 1},
  j = 0..3, my own construction: every denominator ≥ N, all distinct, Σ = 1/m EXACT
  in Fractions. CONFIRMED.

## 3. LEAN AUDIT (Erdos124ParentLayer.lean, 697 lines)

- Smuggle scan (`sorry|admit|native_decide|axiom|unsafe|implemented_by|partial|...`):
  **zero hits in code**; the only token occurrence is line 46, inside the module
  docstring's discipline statement — prose, not a proof. No direct Mathlib import.
- Structure count: 47 `theorem` + 4 `def` = 51 declarations — matches the claim.
- Imports real: `Arsenal.ErdosTernary2.Basic` contains `lt_three_cases` (Basic.lean:16)
  and `isTernaryDigit` (Basic.lean:44) — the minted composition law
  `e124p_spine_ternary` references live Arsenal content; `CardinalWorlds(V2)` imports
  are unused-but-harmless passengers.
- Proof-spot audit (all cores checked by hand): `S347_below100` bound derivation
  (3^5=243, 4^4=256, 7^3=343 vs n<100) valid; `leaf_div` via `Nat.mul_div_cancel_left`
  after the key rewrite s·63^i·n·(63^d·q) = 252·63^{i+d}·n — algebra checks;
  `cblock_eq`/`csum_eq` induction sound (248·63+252 = 252·63); `leaf_distinct(_aux)`
  63-adic argument (s = s'·63^d ≥ 189 > 63 ≥ s) closes by omega; `pow63_unbounded`
  induction valid; `e124p_deep_split` 8 conjuncts assemble the §3/§4 laws correctly;
  `e124p_tail_complete` = deep_split + tail bounds (N ≤ m ≤ 3m ≤ leaf) + unboundedness.
- "Descent engine IS the completeness engine": holds structurally — `e124p_tail_complete`
  literally conjuncts `e124p_deep_split` verbatim; the same split laws serve both.
  The rational-identity assembly (Σ 1/leaf = 1/m from the cross-multiplied pieces) is
  the declared-open List/Finset bookkeeping glue; I verified the glue numerically at
  depths to 6 (bridge check above) — it holds; formalizing it is round-3 work.
- Receipt honesty: lean_receipt.txt claims NO CI run for this file yet — it anchors
  only spellings to kernel52's green run 46702185644. Honest; CI compile of THIS file
  is still pending → noted as the one outstanding verification obligation.

## 4. CRACKS (both prose-level; no frozen theorem is false)

1. **CROWN WORDING OVERREACHES the frozen statement**. ATTACKER.md's crown bullet and
   the Lean docstring for `e124p_tail_complete` say "1/m is exactly a sum of distinct
   **{3,4,7}-template reciprocals** ALL ≥ N, ∀ m ≥ N". My probe: for m = 5, 10, 100,
   1000 (none are template elements) the construction's denominators are m·{3,4,7,9,
   12,28,36,63} — e.g. m=5 → {15,20,35,45,60,140,180,315} — NONE are template
   elements. The FROZEN theorem is honest (template-cert conjunct is conditional on
   `inS347 m` and never asserted for general m), but the informal claim, read
   literally, is unsupported for non-template m. Exact delivered content:
   (a) m ∈ template ⟹ 1/m = distinct template reciprocals all ≥ N (fully certified
   by deep_split conjunct 6 + tail bounds); (b) arbitrary m ⟹ exact distinct tail
   representation over the m-SCALED template family. Whether 1/5 is reachable from
   the FIXED template tail by some other decomposition is open — not claimed, not
   proven. REPAIR: reword the crown bullet + docstring to the two-case boundary
   statement; add the trivial frozen corollary `inS347 m → (leaves ∈ template ∧ ≥ N)`
   (already implied by conjuncts 6 + 1; one-line assembly).
2. **`e124p_deep_split` distinctness conjunct omits spine-vs-T'**. Conjunct 8
   quantifies only over T'-vs-T' pairs; "7j+8 DISTINCT" needs spine-vs-T' too.
   Numerically true everywhere I probed (63-adic: spine has valuation j+1, T'-leaves
   valuation ≤ j with 63∤s); provable by the same `leaf_distinct_aux` route.
   REPAIR: add the spine-vs-T' distinctness clause (or a standalone
   `spine_leaf_distinct`) in round 3.

## 5. HARDENING NOTES (round 3)

- CI compile of Erdos124ParentLayer.lean is the outstanding obligation — do not let
  the receipt's kernel-anchored spellings stand in for a green run of THIS file.
- Formalize the csum ↔ leaf-quotient-sum bridge (BigSum over the family) so the
  rational identity Σ 1/leaf = 1/n is Lean-frozen, closing the declared bookkeeping gap.
- The honest-scope list should explicitly own the non-template-m boundary from crack 1.
- Battery is fine as-is; my re-run and own-method suite agree with it everywhere.

## BOTTOM LINE

Three kills verified by independent methods — sound. Battery 285/285 reproduced
bit-exact. Lean layer clean of smuggles, 47+4 declarations, all frozen statements
true. Two claim-precision cracks and the pending CI compile are the entire residue.
GREEN.
