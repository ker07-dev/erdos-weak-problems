# ATTACKER.md — FULL ASSAULT S110, p07 (A-07): ERDŐS #686 — THE ALL-K LAW IN LEAN

Task A-07, WAVE A (attacker). Front: THE ALL-K CHANNEL + k=5 CLASSIFICATION.
Banked: R13-D (COMPLETE_PROOF_ALLK.md) — the All-K/Pell-ratio law in prose + battery,
with NO Lean form of its four theorems. This cell delivers the missing Lean layer.

## [KILLS] (this round)
- **K-AK1 — THE ALL-K ALL-N LAW IS NOW A ZERO-SORRY LEAN THEOREM** (`erdos686_allk`):
  for EVERY k ≥ 2 and EVERY n ≥ 1, ∃ m N, RepK k N m n ∧ 2^k ≤ N — explicit
  m := n + P_k(n) (window product = common multiple), N = ∏(P_k(n)/(n+i)+1),
  proved by `dvd_window` + `Pk_shift` (pure induction + ring/omega; no lcm machinery).
  Before: the front's headline theorem existed only as writeup prose + 27 battery checks.
- **K-AK2 — THE k-COMPOSITION LAW IN LEAN** (`Pk_split` + `Pk_compose` + `repk_compose`):
  the split identity P_{a+b}(x)=P_a(x)P_b(x+a) by pure ring induction; the
  double-witness composition with per-instance size honesty (writeup Thm 3).
- **K-AK3 — THE INFINITE c-FAMILY LAW IN LEAN** (`erdos686_allk_cfamily`): every c ≥ 1
  at fixed (k,n) gives m := n + c·P_k(n) — infinitely many witnesses per (k,n), all N ≥ 2^k.
- **K-AK4 — THE k=8 TOWER COMPUTED BY THE COMPOSITION LAW** (`tower8_split`): 6 × `Pk_split`
  + the 4-run ⇒ P₈(2521) = (1060501·318655·151981·88796)·P₈(1) — NOT by decide;
  `tower8_agree` ties it to the 22-digit integer; `ladder8` re-proves by decide.

## [NEW LAWS] (minted, same-breath)
- **THE COMPOSITION MIRROR** (`ak_composition_mirror`): window-split law (∀a,b,x) ⊗
  CardinalWorldsV2 packet-depth composition (∀j,k) — ONE composition law in two worlds
  (the #686 seam mirrored by the Arsenal's packet seam).
- **Ladder rung edges in Lean** (decide): ladder2/4/8/16 (k=16 N = 99-digit
  literal); the ladder rungs k=5/6/7 (61,1) N=1489488, (421,1), (841,1) — NOT
  the first witnesses (doubter B07: true m-minimal n=1 firsts (6,1)N=77,
  (8,1)N=429, (9,1)N=1430, (10,1)N=4862 — Lean `edge5t/6t/7t/8t` +
  `rep5t/6t/7t/8t`, battery T4b/T4c); rep5/6/7/8/16.
- **Arsenal bridge on fresh objects** (`erdos686ak_arsenal_bridge`): ErdosTernary2 ternary
  digits of node 61; CardinalWorlds carryAtPos bound + exact law at N5;
  CardinalWorldsV2 v2r ternary-scaling invariance at N5 and N8.

## [SEAMS] (open, named honestly)
- Parent corpus ask NOT closed: off-chain squares at k ≥ 3 (smallest undetermined N=4).
- k=5 SQUARE classification OPEN: extended certified absence band t ≤ 600, n ≤ 600
  (root-matched exhaustive, 0 witnesses — banked was t ≤ 200, n ≤ 150); no emptiness proof.
- Square window ladder beyond k=4 open (unchanged). Non-squareness of construction N:
  verified k ≤ 48 (product form) + k ≤ 40 (lcm form) — unproved for all k.
- The Lean All-K uses the product multiple m = n + P_k(n); the writeup's minimal
  lcm form is battery-verified side-by-side (T2) — same unconditional statement.
- WITNESS-MINIMALITY PROSE (doubter B07, fixed in-round): the inherited R13-D
  "FIRST k=5/6/7/8 witness" superlatives were FALSE — true m-minimal n=1 firsts:
  (6,1)N=77, (8,1)N=429, (9,1)N=1430, (10,1)N=4862 (7·8·9·10·11 = 77·2·3·4·5·6;
  1860 k=8 witnesses with m < 2521). All S110 artifacts corrected + true firsts
  added as Lean decide-receipts and battery checks (T4b/T4c); the banked
  COMPLETE_PROOF_ALLK.md §5.1/§7 still carries the old superlative — flagged
  for the lane owner (not edited by the doubter).

## [FILES]
- `Erdos686AllK.lean` — Kernel 686-AK (namespace Erdos686AK, 0 sorry, 0 native_decide,
  34 decide-receipts (22 + the doubter-added true-first edges `edge*t`/`rep*t`),
  8 #print axioms, imports Arsenal.ErdosTernary2.Basic/CardinalWorlds/
  CardinalWorldsV2 — the GK import spine). CI-only compile (never compiled locally).
- `battery686ak.py` → `battery686ak_output.txt` — 28 checks (26 + doubter T4b/T4c),
  dual-method (construction ∥ replay), **BATTERY686AK_ALL_GREEN**.
- `doubter686ak.py` → `doubter686ak_output.txt` + `DOUBTER.md` — the B07 doubter
  audit battery and verdict (**DOUBTER686AK_ALL_GREEN**; grids/methods disjoint
  from the attacker's).
- Lane copies: TO-PUBLISH/LAX/lane-05-ERDOS-686-pell-ratio/ (Erdos686AllK.lean,
  battery686ak.py, battery686ak_output.txt) + STATUS.md addendum.
- Repo copy for CI wiring: erdos-weak-problems/problem686-pell-ratio/Erdos686AllK.lean.

## [VERDICT]
STRIKE LANDED — the R13-D All-K theorem layer now exists as a zero-sorry Arsenal-routed
Lean kernel (the missing layer of lane-05's banked kills); the all-k channel is closed in
Lean for every k, every n; the k=5 non-square channel carries its first Lean witness
(61,1); the k=5 square channel keeps its honest open classification with an extended
boxed absence band. BATTERY686AK_ALL_GREEN. Nothing partial is dressed as the parent's ask.

Doubter B07 (same round): independent re-run matched the receipt; the full math
(All-K law both forms, split identity, c-family, k=8 tower, N16 literal, ladder,
k=5 square census by disjoint m-scan, construction-N non-squareness) re-verified
DOUBTER686AK_ALL_GREEN; one prose crack found and repaired in-round — the false
"FIRST witness" superlatives — with the true first witnesses now Lean- and
battery-certified (edge5t/6t/7t/8t, T4b/T4c, 28 checks ALL_GREEN).
