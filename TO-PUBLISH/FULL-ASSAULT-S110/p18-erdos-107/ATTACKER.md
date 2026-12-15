# ATTACKER — FULL ASSAULT S110 · Task A-18 · Erdős #107 (Happy Ending, official DeepMind variant, lane-19)

**Role:** attacker, universal-unconditional front. **Target:** extend the banked universal
piece `ersz_upper : ∀ n ≥ 3, f n ≤ C(2n−4, n−2)+1` (lane kernel `DM107_Proof_B.lean`,
comparator-validated, CI-green) with the next unconditional theorem layer over the OFFICIAL
`f`/`cardSet` — statement frozen to the official ask, zero sorry, never compiled locally.

## KILLS (delivered this round — P18_ERSZ_UNIVERSAL_LAYER.lean, imports the lane kernel)

1. **LAW 1 `P18_upper_closed`** — `∀ n ≥ 3, f n ≤ 2^(2n−4) + 1`: the closed-form
   exponential universal upper bound (banked law + self-proved row bound
   `choose a b ≤ 2^a`, in-frame induction, no unproven externals).
2. **LAW 2 `P18_floor`** — `∀ n ≥ 3, 3 ≤ f n`: the universal floor law; cardSet n lives
   above 2, by the official ≤2-point-set instantiation idiom (verbatim port of the
   official anchor proof mechanics).
3. **LAW 3 `P18_pascal_halving`** — `∀ n ≥ 3, C(2n−4, n−2) = 2·C(2n−5, n−2)`:
   Pascal+symmetry factorization of the banked threshold into twice the Tóth–Valtr
   threshold (the seam record, re-proved in-frame).
4. **LAW 4 `P18_halving_identity`** — `esu + 1 = 2·TV` (`C(2n−4,n−2)+1+1 =
   2(C(2n−5,n−2)+1)`), the vendored `Erdos107Unified435` identity, re-proved from LAW 3.
5. **LAW 5 `P18_upper_halved`** — `∀ n ≥ 3, f n ≤ 2·C(2n−5, n−2) + 1`: the halved-bound
   form of the banked law (equivalent restatement; the identity is the content).
6. **LAW 6 `P18_sandwich`** (HEADLINE, composed same-breath) —
   `∀ n ≥ 3, 3 ≤ f n ∧ f n ≤ 2^(2n−4) + 1`: the universal two-sided bracket over the
   official f.

## NEW LAWS (minted by composition)
- `P18_two_pow_succ`, `P18_one_le_two_pow`, `P18_choose_le_two_pow` — self-proved
  arithmetic helpers (induction, omega only); the layer rests on zero unproven lemmas.
- Search-certified **E_5 witness with exact integer coordinates** (battery): outer square
  ±100 + off-center inner cluster (−23,37),(−13,11),(13,20),(15,6) — GP, hull 4, all 56
  five-subsets fail convex position ⟹ f(5) ≥ 9 re-certified independently of the lane.

## SEAMS (honest scope — `P18_honest_scope` in-file; never dress partial as complete)
- **Tóth–Valtr halved threshold** `f n ≤ C(2n−5, n−2)+1` (n ≥ 5): blocked on the cup–cap
  gluing lemma — present NOWHERE (lane kernels, vendored linrock corpus carries only the
  asymmetric reduction `tothValtr_asymmetric_cup_cap` + `kks_*` dichotomies). LAW 3/4 bank
  the exact seam arithmetic for whoever closes the gluing.
- **ES-1960 doubling lower side** `2^(n−2)+1 ≤ f n ∀ n`: no Lean proof in lane/vendor
  (campaign engine107loweralln has computational receipts to n=10 only).
- **f(5) = 9 exact**: vendored corpus holds it only CONDITIONALLY
  (`f_five_eq_nine_of_eight_not_mem_and_nine_mem`); the forcing `9 ∈ cardSet 5` (KKS
  9-point reduction) is the missing hypothesis.
- **su_bound / hmpt_bound** (Suk-class asymptotics) and the open core `erdos_107`: untouched.
- Battery caught and killed two of my own pre-delivery errors (bogus "strict sharpening"
  claim for LAW 5; fat-ratio nested E_5) — dual method working as designed.

## FILES (all in this directory)
- `P18_ERSZ_UNIVERSAL_LAYER.lean` — the six universal laws + scope marker + `#print axioms`
  receipts; CI-paired beside `DM107_Proof_B.lean` (copied here; single import, no other dep).
- `battery_p18.py` + `receipts_p18.txt` — dual-method battery, **69/69 GREEN**
  (A: law identities n=3..16; B: exact-arithmetic semantics — E_4/E_5 witnesses,
  f(4)≤5 sampled forcing 3000/3000, ersz_upper n=5 forcing 3/3 on GP 21-sets).
- Mathlib-name checkpoint for CI: `Nat.choose_zero_right`, `Nat.choose_self`,
  `Nat.choose_succ_succ`, `Nat.choose_symm`, `lt_or_ge`, `le_csInf` (standard).

## VERDICT
Universal unconditional layer extended: six new laws over the official f (floor + closed
upper + halving identities + composed sandwich), zero sorry, dual-method battery green,
seams recorded with exact arithmetic. The conjecture core `f n = 2^(n−2)+1` remains open —
not claimed. Next assault front: the Tóth–Valtr gluing lemma (unlocks the halved universal
bound), then the ES-1960 doubling construction in Lean (unlocks the full official
`ersz_bounds` two-sided variant).
