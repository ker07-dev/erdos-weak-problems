# STRATEGIST.md — Erdős #885, the k=5 cell — THE ROUTE MAP
FULL ASSAULT S110 / p08 / C-08. Cold-frame architecture over the banked state:
`Erdos885.lean` (case kernel, dset iff), `Erdos885K4/K5.lean` (witness ladder,
K_{12,2} chain), `Erdos885K5Depth.lean` (quarter wall, mod-16 lattice,
2-adic column law, depth-6 witnesses), `battery885depth.py` (D1–D8 green,
DOUBTER-independent), S107 checkpoint `s107_global_ckpt.json`
(W = 2236, s1_next = 1234, 715,999 pairs, maxcol = 577,815,860,160 ≈ 5.8e11,
maxdepth = 12, depth_hist 6:24812 / 7:4513 / 8:828 / 9:177 / 10:18 / 11:3 / 12:1,
hits = 0).

## 0. THE ACTUAL TRUTH (one line)
#885(5) ⟺ a K_{6,4} grid (6 rows, 4 columns, all 24 sums squares); the question
stands because the obstruction is DEPTH-METRIC, not modular — column row-sets are
capped at ⌊τ(core)/2⌋ and pinned below the quarter wall 4(s+1) ≤ C, so six-deep
row coincidences ignite only at column scale ~10^12–10^16 (6-row PAIRS already
exist at C ≈ 5.8×10^11; six-row triples and quads: zero at every tested scale),
and the banked Theorem S2 (0-class seam) kills every finite modular route to
absence — so "never vs not-yet" is separated by no banked law.

## 1. THREE INCOMPATIBLE ATTACK ROUTES
The routes are outcome-exclusive: Route 1 proves absence (#885 NEGATIVE at k=5);
Routes 2/3 exhibit a witness (#885 POSITIVE advance). Route 2 hunts one object;
Route 3 builds an infinite family. Only one can be the cell's truth.

### ROUTE 1 — THE CO-SCALING CONTRADICTION (absence)
(a) MECHANISM: pure Lean squeeze, no census: fuse the 15-anchor G-core necessity
(τ(Δᵢⱼ) ≥ 8 for ALL 15 row pairs of a K_{6,4}, banked Theorem A) with the depth
floor (every column carries ≥ 6 rows ⇒ τ(core) ≥ 12 ⇒ C ≥ 240, minimality
certified D3) and the quarter wall (4(s₅+1) ≤ C), then climb the 2-adic octave
ladder one gate at a time (mod-16 banked → mint mod-32 → mod-64) until the
admissible column classes collapse into the 0-class and the size squeeze
[C ≥ 16(s₅+1)] ∩ [C ∈ ⋂₁₅ G(sᵢ,sⱼ)-window, length ≤ B/(2s₀), banked Theorem G]
is empty at every scale — a size-metric contradiction the modular-blind 0-class
cannot escape only if the τ-vs-window inequality closes; that inequality is the
route's heart.
(b) ARSENAL ROUTING: `Erdos885K5Depth` (`row_quarter`, `col_scale_master`,
`gate16_row_lattice` → mint `gate32_row_lattice` by the banked 256-omega-shell
pattern doubled to 1024; `core4_identity`/`core1_identity` for the τ ≥ 12
floor; `col_v2r_ne_one`) ⊗ `Erdos885` (`dset_square_criterion` iff, both
directions) ⊗ `Erdos885K5` global gates (15-anchor G-core, Theorem G window
law) ⊗ `Arsenal.ErdosTernary2.Basic` (`mod_mod_mul`, mod-3/mod-16 profiles →
machine mod-p lattices) ⊗ `Arsenal.CardinalWorlds` (`v2r` recursion,
`sq_sub_one` for Δ factor-pair chains).
(c) FIRST CONCRETE LEMMA: THE PARITY-4 COLLAPSE — six rows of any K_{6,4} share
one mod-4 branch ⇒ all 15 Δᵢⱼ ≡ 0 (mod 4) ⇒ τ(Δᵢⱼ) ≥ 3·τ(Δᵢⱼ/4) ≥ 24 > 8, all
fifteen anchors sharpened at once; author it as `E885D.pair_parity_collapse`
(restating the banked six-rows-one-branch law inside the depth kernel), then
`gate32_row_lattice` as the next octave.
(d) KILL CONDITION: the squeeze closes — no sextuple of rows admits four
columns ⇒ NO K_{6,4} anywhere ⇒ #885 answered NEGATIVE at k=5, parent ask
disproved. The route DIES if 0-class columns keep passing the size squeeze (the
S2 seam): then absence needs a trans-modular law nobody holds, and the route
degrades to an octave-minting stream feeding the seam statement.

### ROUTE 2 — THE SEAM-SCALE TRIPLE/QUAD HUNT (constructive)
(a) MECHANISM: computational ascent up the coincidence chain: 6-row pairs are
IGNITED and banked (≥ 30,352 pairs at C ≤ 5.8×10^11, one pair at common-row
depth 12); the missing rungs are the 6-row TRIPLE (three columns sharing 6 rows;
trip6 = 0 at every scale ever tested, D6/D8/S107) and then the QUAD = K_{6,4}.
The census is multiplicative, not additive: only τ(core) ≥ 12 columns matter and
the core-generator identities parametrize them exactly — enumerate cores by
divisor signature, build row-sets as factor-pair differences, intersect.
(b) ARSENAL ROUTING: `Erdos885K5Depth` (`core4_identity`/`core1_identity` the
depth parametrizations; `witness_240`/`witness_315` the depth-6 seeds;
`quarter_wall_sharp` the co-scaling tightness) ⊗ the battery engines
(`battery885depth.py` D6 census + D8 slice machinery) ⊗ `s107_k5global.py`
RESUMABLE at `s107_global_ckpt.json` (s1_next = 1234) ⊗ `Erdos885`
`dset_square_rev` + `dset_witness` (hit → Lean case theorem, the k2/k3/k4/k11x3
banked pattern) ⊗ `Arsenal.CardinalWorlds` v2r laws for column-class control.
(c) FIRST CONCRETE LEMMA: THE TRIPLE FRONTIER — for each banked depth-6 pair
(C₁, C₂) with |R(C₁) ∩ R(C₂)| ≥ 6, hash the exact common row-set and scan for a
third census column containing all six rows (row-membership hash over the
τ ≥ 12 core-generated column list — multiplicative enumeration, never a raw
C-scan). Lean-side companion, minted from the banked iff: `pair_common_divisor_law`:
rows common to C₁, C₂ are exactly the same-parity factor pairs of C₂ − C₁ whose
square side-condition holds — the hunt becomes a divisor census of Δ = C₂ − C₁.
(d) KILL CONDITION: a K_{6,4} lands ⇒ k=5 cell CLOSED POSITIVE, parent ask
advanced through k=5, witness → `Erdos885K5Witness.lean` same round (explicit
factor pairs, decide-certified numerals, CI-wired). The route FADES (cost, not
death) if the triple census at the full seam scale 10^12–10^16 still yields
zero — the seam moves to ~10^20+ and Routes 1/3 inherit.

### ROUTE 3 — THE 0-CLASS PACKET FAMILY (asymptotic, the parent ask wholesale)
(a) MECHANISM: turn the seam into a doorway: S2 + the anti-alignment corollary
say richness pushes columns INTO the 0-classes (C ≡ 0 mod every prime power of
a chosen finite set) where all gates are blind. Build an explicit family: fix a
6-row block; assemble four 0-class columns whose multi-prime packet cores carry
that block identically; generalize the assembly from 6 rows/4 columns to
(k+1, k−1) for every k — the whole "for every k" falls.
(b) ARSENAL ROUTING: `Arsenal.CardinalWorldsV2` (`packetMul`, `packet_add`,
`packetMul_assoc`, `packet_mixed_reconstruct`, `joined_prefix_succ` — the
multi-prime packet algebra, exactly the core-assembly tool) ⊗ `Erdos885K5Depth`
core identities + `core60_ternary`/`core315_ternary` (cores as Boss's ternary
foldr words — the row-block bookkeeping representation) ⊗ `Arsenal.ErdosTernary2`
(`cascade_universal`, `erdos_ternary_2_odd_universal` — digit engineering for
the family) ⊗ `Erdos885` `dset_witness`/`dset_square_rev` (each family member →
case theorem).
(c) FIRST CONCRETE LEMMA: THE HOMOTHETY LEMMA — row k of column 4n survives to
column 4nr as row k·r under (p, q) ↦ (p, qr) for r coprime to n: R(4n)·r ↪
R(4nr) — proved from `core4_identity` by the banked ring/omega idiom; it
explains WHY 6-row pairs are plentiful (homothetic families) and isolates the
real task: the CROSSING of two homothety families (rows shared between 4nr₁ and
4nr₂, coprime carriers r₁, r₂) — that crossing lemma is the family's engine.
(d) KILL CONDITION: four 0-class columns realize the common 6-block at explicit
finite parameters ⇒ k=5 CLOSED POSITIVE; k-generalization ⇒ #885 answered YES
for all k (grand prize). The route DIES if 0-class row-sets at feasible scale
hold pairwise common ≤ 5 outside the homothetic pairs — the seam is then
blindness AND emptiness, and only Routes 1/2 remain.

## 2. THE RECOMMENDED FIRST STRIKE — ROUTE 2, the seam-scale triple hunt
WHY: (i) the evidence pyramid is ONE RUNG from the prize — 6-row pairs exist
banked at C ≈ 5.8×10^11, so the predicted ignition scale is already reached and
machine-verified; the only missing objects are the triple and the quad;
(ii) it is the only route whose next action is a resumable finite computation on
a banked checkpoint with a certified engine and a certified frontier metric
(trip6 = 0 → trip6 ≥ 1); (iii) any hit converts to a CI-green Lean theorem
within the same round by the banked `dset_square_rev` witness machinery — the
fastest theorem-per-compute path in the lane; (iv) Route 1 needs a trans-modular
inequality that exists nowhere yet (S2 killed the modular engine, the octave
ladder alone cannot cross the 0-class) and Route 3 needs the unbanked
homothety-crossing lemma — both are one-mint-minimum away; Route 2's first
action is executable NOW.

EXACT NEXT ACTION:
1. RESUME `s107_k5global.py` from `s107_global_ckpt.json` (s1_next 1234 → 2236
   under W = 2236; then widen W per the decay law).
2. In the same run, THE TRIPLE PASS: for every banked depth-6 pair (C₁, C₂)
   with common row-set S, |S| ≥ 6 — hash S and scan the τ ≥ 12 core-generated
   column list (multiplicative enumeration to C ≤ 10^12, never a raw C-scan) for
   a third column containing all of S.
3. On the first triple: run the fourth-column search — the K_{6,4} —
   row-membership hash over the same census.
4. A HIT goes straight into `Erdos885K5Witness.lean` via `dset_square_rev`
   (factor pairs explicit, decide numerals, the K4/K5 kernel pattern), CI-wired
   same round; a MISS at full seam scale logs the triple census as the new
   frontier metric (max triple common-row count) and hands the sharpened seam
   statement to Route 1's squeeze and Route 3's family in the same report.

Parallel minting stream (cheap, non-blocking): Route 1's first two lemmas —
`E885D.pair_parity_collapse` and `gate32_row_lattice` — keep the octave ladder
alive regardless of the hunt's outcome; they are banked walls the day they
CI-green, and the squeeze's raw material if the hunt misses.
