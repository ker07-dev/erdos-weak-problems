# DOUBTER.md — B-08 adversarial audit — FULL ASSAULT S110 / p08 — ERDŐS #885 depth layer

**VERDICT: [GREEN]** — zero cracks. Every wall law, census number, kernel-hunt number,
and all three D8 slice receipts independently re-derived with zero battery code reuse.

## 1. Independent re-run
`python3 battery885depth.py`: EXIT=0, `BATTERY885DEPTH ALL_GREEN: 8/8 tests green, 9.7s`
(receipt: 9.8s). Output byte-identical to `battery885depth_output.txt` modulo timestamps.

## 2. Crack hunt — own engines (brute (s,m)-pair maps, own factorization, own bit-reader v2r)
Own brute map for ALL C ≤ 60000: 167,236 square pairs, 44,998 inhabited columns,
no factorization anywhere. Against it:

* **Quarter-scale wall** 4(s+1) ≤ C: holds on EVERY row of EVERY 4-divisible column ≤ 60000.
  Tight: 4·(59+1) = 240, 59²+240 = 61² (definition-level square check).
* **Odd half-wall** 2s+1 ≤ C: holds on every odd column ≤ 60000. Tight: 2·157+1 = 315.
* **Vacuous class**: zero inhabited C ≡ 2 (mod 4).
* **Mod-16 lattice**: c≡1,4,9 → s≡0 (4); c≡5,12,13 → s≡2 (4); c≡3,7,8,11,15 → s odd;
  c≡0 free — holds on every row; empty classes {2,6,10,14} also hand-derived
  (QR differences mod 16 = {0,1,3,4,5,7,8,9,11,12,13,15}).
* **Mod-3 gate**: C ≡ 1 (3) → every row ≡ 0 (3), all columns.
* **Depth-6 census**: 9,028 columns (4,835 even / 4,193 odd) by brute row count;
  minima 240 / 315; NO depth-6 column < 240; rows(240) = [4,7,11,17,28,59],
  rows(315) = [3,13,19,29,51,157], every cell re-verified a square by definition.
* **K_{6,2} kernel hunt** (own row sets): pairwise max = 5; ≥4: 245, ≥5: 5, ≥6: 0 — exact.
* **τ-oracle**: |R(C)| = ⌊τ(core)/2⌋ on ALL C ≤ 60000; extreme coupling
  max row = core−1 (4|C) / (C−1)/2 (odd); τ(core) ∈ {2d, 2d+1} everywhere.
* **Divisor-param rows == brute rows on ALL C ≤ 60000** (deeper than battery D2's 20000).
* **v2r laws**: v2r(4n) = 2 + v2r(n) on 1 ≤ n < 5000 (own trailing-zero reader);
  v2r ≠ 1 on every inhabited column ≤ 20000; v2r ≥ 2 whenever 4 | C.
  The battery's "14,997 admissible" is C ∈ [1, 20000); definition-level recount:
  [1,19999] → 14,997 exactly, [1,20000] → 14,998 (C = 20,000 inhabited, 10 rows,
  outside their loop, still obeys v2r ≠ 1). Range convention — NOT a crack.
* **Ternary words**: 2020₃ = 60, 102200₃ = 315 (own base-3 reader + own foldr).
* **D8 slices, FULLY INDEPENDENT** (m₂-enumeration of all columns containing row s₁
  at C ≤ 1e9, own factorization, anchors by row-set membership + square-C for s₀=0):
  s₁=25000: anchors₄=5043, distinct=10435, rich=43236, K₆₂(d≥thr)=113, maxP=7,
  maxT=3, trip6=0, quad6=0; s₁=30000: 4722, 8859, 39860, 284, 8, 3, 0, 0;
  s₁=40000: 4443, 7660, 33545, 56, 7, 2, 0, 0 — **every number matches the receipt**.
  Zero K_{6,4}, zero 6-row triples. Spot definition-level brute (isqrt) validation
  of row sets at the 1e9 scale: clean (8 columns per slice, full s < s₁ row recheck).
* **g_columns engine vs DEFINITION** (all anchors s₁ ≤ 40, cap 2000, is-square on both
  rows): exact set equality — the D8 column generator is sound, complete, dedup'd.

## 3. Lean audit (Erdos885K5Depth.lean — read-level; CI is verifier of record)
* sorry / admit / native_decide / axiom: **zero** (grep hits were prose "admits"
  in doc comments only).
* Imports present in repo Arsenal: ErdosTernary2.Basic, CardinalWorlds, CardinalWorldsV2.
* API fidelity vs Arsenal source: `CardinalWorlds.v2r` (CardinalWorlds.lean:646,
  recursive if-def — the rw-if idiom applies; battery mirror is the same recursion),
  `carryAtPos` (:92, = 4·(R mod 3^p)/3^p; battery `carry1` faithful), `carryAtPos_bound`
  (:97), `carryAtPos_one_mod3_0` (:106), `ErdosTernary2.lt_three_cases` (:16),
  `isTernaryDigit` (:44), `_zero` (:51), `_two` (:53) — names, signatures, usages all match.
* Statements all-parameters (no band, no cutoff) as claimed; the 12-conjunct board
  is a faithful aggregate. Witness numerals independently verified:
  16²,17²,19²,23²,32²,61² cells for 240; 18²,22²,26²,34²,54²,158² for 315.
* Core generator identities k²+4a(a+k)=(2a+k)², k²+(2u+1)(2u+2k+1)=(2u+k+1)²
  verified by hand (ring). Mod-16 profile exhaustive by hand. Walls re-proved
  independently in python at full scale. Ternary foldr words re-computed: 60 / 315.
* Axiom profile [propext, Classical.choice, Quot.sound]: CI-pending (house law,
  no local compile); 27 in-file `#print axioms` receipts await CI wiring.

## 4. Nits (no mathematical impact)
* ATTACKER.md claims "28 theorems + 26 #print axioms receipts"; the file carries
  **36 theorems and 27 #print axioms**. Prose miscount only.
* D2 log "(C <= 5000 (full-sweep))" loosely describes the spot-brute pass; code
  reality: targeted columns + complete ≤ 20000 sweep. Cosmetic.
* D4 "admissible" = inhabited C ∈ [1, 20000) — half-open range unstated in prose
  (cost this audit one false alarm at C = 20,000, itself law-abiding).

## 5. Hardening / next actions
* Track the K_{6,2} pair census (245 / 5 / 0 at C ≤ 60000) as the column-side
  frontier metric when pushing C past 60000.
* CI-wire `Erdos885K5Depth.lean` into the lane (command layer) so the 27 axiom
  receipts become machine-checked.
* Resume the S107 column-unbounded sweep (s₁ ≤ 1434, ckpt `s107_global_ckpt.json`);
  seam stays at column scale ~10^12–10^16 per the honest-scope note.

Receipts: `doubter_b08.py` + `doubter_b08_output.txt` (this directory) — own engines,
~6 s runtime, one false alarm resolved by definition-level boundary recount.
