# B-12 DOUBTER — Erdős #348 parent layer (FULL ASSAULT S110)

Adversarial audit of the WAVE-1 attack dir
`/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p12-erdos-348/`
(ATTACKER.md, Erdos348ParentLayer.lean, battery348parent.py, receipts348parent.txt).
Repo Arsenal: `/home/z/my-project/erdos-weak-problems/problem348-redundant-complete/`.
Verdict standard: independent re-run, crack hunt by own brute force, Lean
smuggle scan, statement fidelity vs the frozen parent ask.

## VERDICT: [GREEN] — zero cracks found. Four audit legs all pass.

## 1. Independent re-run (receipt authenticity)

Battery re-executed in an isolated scratch dir (`/tmp/doubter348`, original
receipt untouched — the battery writes its receipt into CWD). Result:

| field | receipt | re-run | match |
|---|---|---|---|
| verdict | PASS | PASS | ✓ |
| U_trials | 900 | 900 | ✓ |
| R_trials | 8562 | 8562 | ✓ |
| R_max_c | 12 | 12 | ✓ |
| C_trials | 121 | 121 | ✓ |
| S_trials | 6 | 6 | ✓ |
| failures | [] | [] | ✓ |
| python | 3.12.16 | 3.12.16 | ✓ |
| elapsed_s | 41.25 | 40.61 | machine noise |

Counts are structurally forced by the code (fixed seed 348348348; loop
arithmetic re-derived by hand: U = 300×3 = 900; R part1 = 1816 + 6500,
part2 = 246 → 8562; C = 121; S = 1+5 = 6) — the receipt is authentic,
deterministic, and reproducible. Exit code 0.

## 2. Crack hunt — both kills attacked with an independent method

Own brute force (`/home/z/doubter348_brute.py`): shares ZERO code with the
battery. Subset sums by literal powerset enumeration (itertools.combinations)
and a plain pruned recursive search (no memo, no set DP); deletion-survival
exhaustive over ALL 2^L deletion masks (not sampled). FAILS: 0.

- **Kill A (`no_finite_prefix_UNIVERSAL`)** — exhaustive universe of 521
  lists (all lists over {1,2,3} of length ≤ 4, + 400 random lists over
  {1..9}, length ≤ 8), every prefix: subset-sum set ground truth has
  max = lsum and lsum+1, +2, +3 unreachable. The Lean proof
  (reach_of_reachable → sumSet_le_sum → omega at n = N + lsum + 1) was
  ALSO hand-traced line-by-line: sound. A finite prefix has finite total
  sum; all subset sums bounded; one n = N + lsum + 1 ≥ N kills mSuffices.
  Airtight. M1 holds.
- **Kill B (the graded redundancy layer)** — exhaustive over ALL deletion
  masks for J = 1..5 (4 + 32 + 512 + 16384 + 1,048,576 masks): every k
  with c ≤ k ≤ J survives as a TERM of the survivor (M2 exactly);
  coverage of every n ∈ [c, J] verified by full powerset enumeration for
  J ≤ 3 and by pruned recursive search for J = 4 (all masks) and J = 5
  (all C(20,c) deletion sets, c ≤ 5) — M4a/M4 hold; boundedness
  (survivor sums ≤ survivor lsum) holds; `wG_inf_complete` (M-family +
  M3 `mem3_sumSet`) verified for n ≤ 5 by enumeration. wG_survive's Lean
  proof hand-traced: SubN_append split + SubN_replicate uniformity +
  c2 ≤ j+1 via omega — sound.
- **The "distinct indices, not distinct values" honesty note** — checked
  and ACCURATE: wG = 1,1,2,2,2,3,3,3,3,… satisfies a_1 = 1 but VIOLATES
  the frozen side-condition 1 = a_1 < a_2 < … (strictly increasing
  values). The graded witness is NOT a valid instance of the frozen
  statement's hypothesis — it is a witness for the relaxed
  distinct-indices reading only. This is disclosed in ATTACKER.md's
  honest scope line and in the Lean header; the theorems themselves never
  assert the side-condition. No overclaim. Under the frozen statement
  minus strict increase, the pair (wG_inf_complete + the universal law)
  IS a complete affirmative witness (the infinite graded sequence is
  complete — each n is a term — and has m = ∞). The strictly-increasing
  ∞-redundant sparse seam remains open, exactly as declared.
- Seed regression: powerset([2,3]) = {0,2,3,5} — matches r1's
  `sumSet_2_3_iff` classification; 1 unreachable.

## 3. Lean audit (Erdos348ParentLayer.lean)

- Line count: 394 (wc -l) — matches claim.
- Smuggle scan (grep): `sorry|admit|native_decide|unsafe|opaque|extern|axiom`
  — zero tactic-level hits; all matches are docstring text ("zero sorry",
  headers) and the `#print axioms` receipt block (7 theorems). No smuggles.
- No `import` lines — self-contained as claimed; `#print axioms` block for
  no_finite_prefix_UNIVERSAL, wG_survive, wG_redundant_general,
  wG_inf_redundant, wG_inf_complete, mem3_sumSet, e348_parent_board.
- Full hand-trace of every proof (leB/eq0 base, reach_of_reachable,
  sumSet_le_sum, no_finite_prefix_UNIVERSAL, SubN_replicate, SubN_append,
  mem3_sumSet, Mem3_append_l/r, Mem3_replicate_self, wG_survive,
  wG_redundant_general, wG_inf_redundant, wG_inf_complete, board):
  no gaps, no vacuous branches, case analyses complete (ltOrGe
  dichotomy; Bool splits via noConfusion).
- **Statement fidelity vs the frozen ask**: the r2 header quotes the
  frozen statement VERBATIM (matches the repo r1 header, erdosproblems
  348 text); `pref`/`mSuffices`/`reachable`/`sumSet`/`SubN` are
  statement-identical to the banked r1 definitions (grep receipts: r1
  lines 289, 293-294, 74-76, 190-193). `reach_of_reachable` (r1 line
  199) and `sumSet_le_sum` (r1 line 346) re-proved with identical
  statements. Fidelity ✓.
- r1-inventory claims verified: `no_finite_prefix_seed` is [2,3]-only
  (r1 line 534) — r2's "strictly generalizes" is TRUE; `w23_two_removal`
  stops at c ≤ 2 (r1 line 859) — the unbounded-c claim (c ∈ ℕ) is a
  genuine advance. r1 itself is zero-sorry (grep).

## 4. Hardening notes (non-blocking)

1. **CI is the remaining verifier**: r2 is not yet compile-verified
   (campaign law: no local compile). The no-import idiom DIVERGES from r1
   (r1 imports Arsenal.ErdosTernary2.Basic / CardinalWorlds[V2] and uses
   obtain/rcases-style tactics 139×; r2 has none). `obtain`/`rcases`
   resolution from the bare prelude of the CI toolchain is the single
   compile risk; fallback if CI rejects: `have`/`match`-style
   destructuring instead of obtain⟨⟩. Append the banked CI run id to
   ATTACKER.md when it lands.
2. The literal-ask closure is a ∀-law (every A has m(A) = ∞); the ∃-side
   (exhibit one complete A) is classical-trivial but not formalized in
   the r2 board — under the relaxed reading it is supplied by
   wG_inf_complete + term-membership. Optionally mint the ∃-witness
   conjunct in r3 for a closed board.
3. Keep the honest-scope line verbatim in any publish: the graded witness
   is the relaxed (distinct-indices) reading; the frozen
   strictly-increasing ∞-redundant sparse witness is the open seam (r2's
   own next-actions list — strict-reading slack ladder, #124 BEGL96
   transfer — is the correct continuation).

## Files

- `/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p12-erdos-348/DOUBTER.md` — this audit.
- `/home/z/doubter348_brute.py` — doubter brute force (exhaustive, independent method), FAILS: 0, exit 0.
- `/tmp/doubter348/` — isolated battery re-run (receipt preserved at source).

B-12 DOUBTER — audit closed: [GREEN].
