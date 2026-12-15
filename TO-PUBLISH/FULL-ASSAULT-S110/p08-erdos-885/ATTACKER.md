# ATTACKER.md — FULL ASSAULT S110 / p08 (retry 2) — ERDŐS #885, the k=5 cell (Lane 08)

ROLE: Wave A (ATTACKER, kill-driver). NAMED FRONT: k=5 beyond-band — the
s₁ ≤ 1e4 window, attacked from BOTH sides this round: the row side (slices
pushed 20000 → 40000) and, new, the COLUMN side (the depth-6 frontier
census + the K_{6,2}-kernel hunt over all depth-6 columns C ≤ 60000).

## THE STRIKE — WHAT THIS ROUND DELIVERS

**1. THE DEPTH / CO-SCALING KERNEL (the opus): `Erdos885K5Depth.lean`** —
28 theorems + 26 `#print axioms` receipts, zero sorry, Arsenal-routed
(`Arsenal.ErdosTernary2.Basic`, `Arsenal.CardinalWorlds`,
`Arsenal.CardinalWorldsV2`), namespace `E885D`. The mechanism the beyond-band
census keeps hitting, formalized as the next unconditional theorem layer
(every statement all-parameters, no band, no cutoff):

* **THE QUARTER-SCALE WALL (`row_quarter`)** — the headline: for EVERY row s
  of a positive column with 4 | C: **4 (s + 1) ≤ C**. The s–B co-scaling
  regime of the first round's honest-scope note, made a theorem: rows of
  4-divisible columns sit strictly below a quarter of their column.
  `quarter_wall_sharp`: the wall is TIGHT (4·(59+1) = 240 — the extreme
  row 59 of column 240 sits exactly at C/4 − 1).
* **THE ODD HALF-WALL (`row_half`)** — C odd → 2s + 1 ≤ C, tight at 315
  (2·157+1 = 315, `half_wall_sharp`).
* **THE TRISECTION (`col_scale_master`, `k5cell_quarter_wall`)** — every
  column of every square configuration is vacuous (C ≡ 2 mod 4, restated
  `vacuous_2mod4`) / odd (half-scale) / 4-divisible (quarter-scale); the
  per-cell wall form s < C/4.
* **THE MOD-16 LATTICE (`gate16_row_lattice`)** — the 2-adic depth-4 gate,
  one octave past the banked mod-8 row lattice, complete residue-quotient
  reasoning (256 omega shells): c ≡ 1, 4, 9 (mod 16) → s ≡ 0 (mod 4);
  c ≡ 5, 12, 13 → s ≡ 2 (mod 4); c ≡ 3, 7, 8, 11, 15 → s odd; c ≡ 2
  (mod 4) classes EMPTY. Corollaries `gate16_col4/col8/col12`.
* **THE CORE GENERATORS (`core4_identity`, `core1_identity`)** — the depth
  parametrizations, subtraction-free, ring-proved: every factor pair
  (a, a+k) of a core n generates row k of column 4n; every odd pair (2u+1,
  2u+2k+1) generates row k of the odd column. The depth of a column IS the
  same-parity pair count of its 4-core — the τ-oracle of the battery.
* **THE DEPTH-6 WITNESS LAWS (`witness_240`, `witness_315`)** — the minimal
  depth-6 columns as theorems: C = 240 admits 4 < 7 < 11 < 17 < 28 < 59
  (six cells squares); C = 315 admits 3 < 13 < 19 < 29 < 51 < 157.
  Minimality (cores 60 / 315 least with six pairs, τ = 12) is the battery's
  finite certificate (D3).
* **MINTED LAWS (composition with Boss's Arsenal, same-breath derivation):**
  - **LAW 4 — wall ⊗ v2r**: `v2r_four_mul` (v2r(4·n) = 2 + v2r n, derived
    through Boss's recursive def with his rw-if idiom), `col_v2r_ge_two`
    (every admissible 4-divisible column reads 2-adic depth ≥ 2), and
    **`col_v2r_ne_one` — THE 2-ADIC COLUMN LAW: no admissible column
    anywhere reads v2r = 1** (the banked no-2-mod-4 gate restated in Boss's
    reader language).
  - **LAW 5 — gate ⊗ carry**: `gate3_col1` + `row_carry_zero` (column ≡ 1
    mod 3 → the row's first ternary carry is 0 — the A2 lattice IS Boss's
    carryAtPos classification on the 885 rows) + `row_carry_lt4` (Boss's
    bound on every row).
  - **LAW 6 — core ⊗ ternary words**: `core60_ternary` / `core315_ternary`
    — the depth-6 cores as Boss's foldr words (2020₃ = 60, 102200₃ = 315)
    under ErdosTernary2's exact representation machinery, digits admissible
    via `lt_three_cases` (`ternary_admissible`).
* The 12-conjunct master `e885_depth_board` + `E885_DEPTH_GREEN` marker.
  Proof spine: the K50/K5-certified idioms ONLY — residue-quotient profiles
  + omega shells (nonlinear terms opaque atoms, mod constraints linear),
  ring on subtraction-free polynomials, SELF-BUILT product monotonicity by
  induction (`mul_le_mul_right_aux` / `mul_le_mul_aux`, closed by omega over
  ring-linked atoms — zero classical mul lemmas), `decide` on closed
  numeral witnesses (the CardinalWorlds-certified pattern). Classical
  lemmas as glue only. GitHub CI is the verifier of record (house law: no
  local compile).

**2. THE BEYOND-BAND STRIKE, row side (the named front):** battery D8 —
three exhaustive second-row slices at C ≤ 1e9, **s₁ ∈ {25000, 30000,
40000}** — the banked 20000-edge pushed to double again:

| s₁ | s₀ covered | anchors ≥ 4 col | distinct cols | K_{6,2} pairs (d ≥ 6) | max pair depth | max triple depth | K_{6,4} hits |
|----|-----------|-----------------|---------------|----------------------|------------------|------------------|--------------|
| 25000 | [0,25000) | 5,043 | 10,435 | 113 | 7 | 3 | **0** |
| 30000 | [0,30000) | 4,722 | 8,859 | 284 | 8 | 3 | **0** |
| 40000 | [0,40000) | 4,443 | 7,660 | 56 | 7 | 2 | **0** |

Read: the kill-point (no K_{6,4}, no 6-row triple) persists at s₁ = 40000 —
with the banked band (≤ 2236) + eight banked slices + these three: no
#885(5) witness with second row ≤ 2236 or second row ∈ {2237, 3000, 5000,
8000, 10000, 12000, 15000, 20000, 25000, 30000, 40000}, columns ≤ 1e9.
The distinct-column census DECAYS with s₁ (10,435 → 7,660) — the co-scaling
decay law of the quarter wall, visible in the data.

**3. THE BEYOND-BAND STRIKE, COLUMN side (new this round):** battery D6 —
the depth-6 frontier census over ALL columns C ≤ 60000 (both classes,
9,028 columns: 4,835 even / 4,193 odd; minima 240 / 315 certified against
the cores) + the **K_{6,2}-kernel hunt: pairwise common-row maximum over all
9,028 depth-6 columns = 5** (245 pairs share 4 rows, exactly 5 pairs share
5 rows, ZERO share 6). THE NEAR-MISS FRONTIER IS PINNED: no two depth-6
columns ≤ 60000 assemble a K_{6,2} — the column-side obstruction sits at
common-row depth 5, one short of the kernel.

**4. BATTERY: `battery885depth.py` → `battery885depth_output.txt` —
BATTERY885DEPTH ALL_GREEN, 8/8 tests, 9.8 s, dual-method:**
D1 the walls + mod-16 lattice (119,950 brute square pairs + complete 16×16
quotient + 12 tight extreme pairs) · D2 THE DEPTH ORACLE triple-method
(factor-pair parametrization == brute (s,m)-generation on C ≤ 20000
complete; |R(C)| == ⌊τ(core)/2⌋ on C ≤ 100000 complete) · D3 witness
240/315 by brute + MINIMALITY certificates (no core < 60 even / no odd core
< 315 reaches six pairs — hence every depth-6 column C ≥ 240) · D4 minted
receipts (v2r(4n) = 2 + v2r n on 4,999 n's dual-checked against
factorization; v2r ≠ 1 on 14,997 admissible columns; the carry law on
12,350 rows; ternary words 2020₃ = 60, 102200₃ = 315) · D5 the frontier
coupling (max row = core−1 / (C−1)/2 exact on 74,998 inhabited columns;
τ(core) ∈ {2d, 2d+1} everywhere) · D6 the column-side census + kernel hunt
· D7 sympy cross-checks (16 agreements incl. the 11-chain top N) · D8 the
row-side slices above.

## HONEST SCOPE

**Claimed (unconditional, all parameters, kernel-certified pending CI):**
the quarter-scale wall 4(s+1) ≤ C (4 | C) and its tight form; the odd
half-wall 2s+1 ≤ C and its tight form; the vacuous class C ≢ 2 (mod 4);
the trisection master; the per-cell wall s < C/4; the mod-16 row lattice
with its three corollaries; the two core-generator identities; the depth-6
witness columns 240 and 315 with six rows each (existence as theorems); the
three minted composition laws (v2r-four-mul family incl. THE 2-ADIC COLUMN
LAW v2r ≠ 1; the carry correspondence; the ternary word representation).

**Claimed (computational, this run, C ≤ 1e9):** the three beyond-band
slices s₁ ∈ {25000, 30000, 40000} (with the banked band + eight banked
slices: no #885(5) witness with second row ≤ 2236 or in the eleven sliced
values); the column-side depth-6 census C ≤ 60000 with the K_{6,2}-kernel
absence (pairwise common-row max = 5) and the minimality certificates (every
depth-6 column ≥ 240; cores 60/315 minimal). Minimality claims are finite
divisor censuses, certified by the battery — the Lean layer carries the
witness EXISTENCE theorems, not the minimality.

**NOT claimed:** nonexistence of k=5 witnesses in general — the parent ask
("for every k") stays OPEN. The wall says 4-divisible columns outrun their
rows four-to-one; the depth-6 floor says no column below 240 carries six
rows; the kernel hunt says no two depth-6 columns below 60000 share six
rows. The seam stays depth-metric: first plausible K_{6,4} remains at
column scale ~10^12–10^16, where 4-divisible depth-6 columns are dense
enough for their row-sets to collide. The S107 column-unbounded sweep
(s₁ ≤ 1434, resumable at the lane's `s107_global_ckpt.json`) was NOT
resumed this round — next action. The Lean kernel is authored blind per
house law — GitHub CI is the verifier of record.

## FILES

* `Erdos885K5Depth.lean` — the depth/co-scaling kernel (also copied to the
  lane: `TO-PUBLISH/LAX/lane-08-ERDOS-885-factor-difference/Erdos885K5Depth.lean`,
  CI-wiring pending command layer, kernel pattern of Erdos885/K4/K5/K5Global).
* `battery885depth.py` + `battery885depth_output.txt` — the dual-method
  receipts (BATTERY885DEPTH ALL_GREEN, 8/8, 9.8 s).
* Banked from round 1 (same directory, prior sandbox state): `Erdos885K5Global.lean`
  (the global gates), `battery885s110.py` + output (9/9 green), `Erdos885K5Wall.lean`.
