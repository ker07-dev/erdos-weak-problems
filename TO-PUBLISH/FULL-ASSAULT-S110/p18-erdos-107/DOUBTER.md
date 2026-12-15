# DOUBTER — FULL ASSAULT S110 · Task B-18 · Erdős #107 (P18 universal layer)

**Role:** adversarial auditor, WAVE-1 target `p18-erdos-107/`. Budget law honored
(≤30 tool calls, each file read once, no local Lean compilation). Independent
verification artifacts: `doubter_p18.py` (22/22 GREEN, gift-wrap hull +
orientation-robust barycentric containment — methods disjoint from the
attacker's monotone-chain battery).

## VERDICT: [GREEN]

## 1. Independent re-run (Method A+B battery)
`python3 battery_p18.py` re-executed: **69/69 passed, exit 0, output byte-identical
to `receipts_p18.txt`** (deterministic seed 107). Receipt claim (law identities
n=3..16; 3000/3000 f(4)≤5 forcing; 3/3 GP 21-set n=5 forcing) — **no mismatch**.

## 2. Crack hunt — all six laws + witnesses, independent methods
- **LAW3** `C(2n−4,n−2) = 2·C(2n−5,n−2)`: recomputed for n=3..300 (attacker
  stopped at 16). Exact-integer identity holds throughout; derivation is
  Pascal `choose_succ_succ` + symmetry `choose_symm` (partner C(2n−5,n−3) =
  C(2n−5,n−2), also verified n=3..300). Lean proof audited branch-by-branch
  (n=3 edge: 2·3−5=1, n−3=0 — all rw/omega steps valid).
- **LAW4** `esu+1 = 2·TV`: verified n=3..300; algebraic corollary of LAW3, omega-closed.
- **LAW1** row bound `C(2n−4,n−2) ≤ 2^(2n−4)`: verified n=3..300; in-frame
  induction `P18_choose_le_two_pow` audited (base b=0; b+1≤a via Pascal + two
  IHs; b=a+1 via `choose_self`) — sound, zero unproven externals.
- **LAW5**: confirmed to be an *equivalence* with the banked bound (no
  "strict sharpening" residue — the battery kill stands).
- **LAW6 sandwich** vs known values: 3 ≤ f(3)=3, f(4)=5, f(5)=9, f(6)=17 ≤
  2^(2n−4)+1 — all hold; floor law math verified (any N ∈ cardSet n with N ≤ 2
  forces a convex n-gon inside a ≤2-point GP set — absurd for n ≥ 3).
- **E_5 witness**: it is an **8-point** set (outer ±100 square + off-center
  inner cluster of 4) — C(8,5)=56 subsets, C(8,3)=56 triples (both "56"s in
  the receipt are correct and distinct). GP confirmed; **all 56 five-subsets
  fail convex position, exhaustively, by BOTH my methods** (Jarvis gift-wrap
  hull-vertex count; per-point barycentric containment in hull-of-others);
  methods agree on all 56. Inner cluster genuinely off-center (Σx≠0, Σy≠0 —
  fat-ratio fix stands). Onion consistency: convex 4-subset present. ⟹ f(5) ≥ 9.
- **E_4**: triangle + interior (2,2) — GP, non-convex by both methods ⟹ f(4) ≥ 5.
- Forcing re-sampled with my own seed/method: 400/400 GP 5-sets contain convex-4;
  own-seed GP 21-set contains convex-5 (C(6,3)+1=21 instance of `ersz_upper`).

## 3. Lean audit
- **Smuggles:** rg over both `.lean` files for sorry/admit/native_decide/axiom/
  unsafe/implemented_by — **zero hits** (only the comment "Zero sorry, zero
  native_decide"). Both files end in `#print axioms` on every law.
- **Statement fidelity:** kernel `cardSet`/`f` (DM107_Proof_B.lean:100–105)
  byte-match the official vendored `DM107_Official.lean:42–46` (cardSet: ∀ pts
  Finset ℝ², card = N → NonTrilinear → HasConvexNGon n; f = sInf (cardSet n)).
  All six P18 laws quantify over this official `f` unconditionally.
- **P18_floor:** the "≤2-point-set idiom" is a faithful port of the OFFICIAL
  anchor mechanics (DM107_Official.lean:120–131 ≈ P18_floor:120–131; the same
  idiom is CI-green in DM107_Proof_C.lean:2440–2452). Name resolution traced:
  `Set.triplewise_of_encard_lt` = FC/Data/Set/Triplewise.lean:59 (namespace Set;
  transitively imported via FC.Geometry.TwoD:34), `Set.encard_coe_eq_coe_finsetCard`
  used by the pristine official comparator DM_107.lean:119 and five CI-green
  campaign lanes (Mathlib lemma). HasConvexNGon destructuring ⟨S, hScard,
  hSsub, _⟩ matches FC TwoD:88–89 (∃ S : Finset ℝ², S.card = n ∧ ↑S ⊆ P ∧
  ConvexIndep S) — the `Finset.card_le_card` cast is valid.
- **Banked kernel:** `ersz_upper` (DM107_Proof_B.lean:1445) and
  `nonempty_cardSet_all` (:1549) exist as complete in-file theorems over the
  ported ES-1935 cup/cap cone; no textual crack found; consumed by P18 exactly
  as claimed. Kernel lower-side honesty (`ersz_lower_scope_pos`) consistent.
- **P18_honest_scope:** truly honest — verified each NOT-claimed item (ES-1960
  doubling lower side, Tóth–Valtr halved threshold itself, su/hmpt asymptotics,
  f 5 = 9, open core erdos_107) is absent from the layer's claims; exactly the
  six laws + helpers are proven.

## 4. Hardening notes (no cracks — strengthen before publish)
1. ATTACKER.md's Mathlib-name checkpoint omits the FC-side names that are
   actually load-bearing in P18_floor: `Set.triplewise_of_encard_lt`,
   `Set.encard_coe_eq_coe_finsetCard`, `NonTrilinear`/`HasConvexNGon`
   (EuclideanGeometry namespace via FC.Geometry.TwoD). Extend the checkpoint
   list with their definition sites.
2. State explicitly in ATTACKER.md that the E_5 witness has **8 points**
   (C(8,5)=56) — "f(5) ≥ 9" is the conclusion, not the witness size; prevents
   reviewer miscounts (C(9,5)=126 trap).
3. CI pairing: DM107_Proof_B imports `FC.Geometry.TwoD` + `Arsenal.*` — the
   publish dir alone does not carry those packages; CI must resolve through the
   campaign repo root (same arrangement as sibling lanes — keep the mapping in
   the CI config).
4. Cosmetic: unused `open Filter` in the layer; `#eval "DM107B_ERSZ_GREEN"`
   string in the kernel is a debug artifact, not a receipt (the `#print axioms`
   block is the receipt).
5. Keep LAW5 labeled "equivalent restatement" forever — the identity (LAW3/4)
   is the content; any future "sharpening" phrasing re-triggers the battery kill.

## Files
- `doubter_p18.py` (NEW, this dir) — 22/22 GREEN independent battery.
- Receipts above: battery re-run 69/69 byte-identical; identities n=3..300;
  E_5/E_4 exhaustive dual-method; forcing re-sampled.
