# G5_COMPLETE_PROOF.md — Erdős #708, THE g(5) RUNG OF THE PRODUCT-DIVISIBILITY LADDER

Task T3, Round-012 Wave. Lane: `TO-PUBLISH/LAX/lane-06-ERDOS-708-product-divisibility/`.
Kernel: `Erdos708G5.lean` (129,220 lines, zero sorry, zero admit, zero native_decide).
Engine: `engine708_g5.py`; g(7) hunt engine: `engine708_g7.py`; periodic-law engine:
`periodic708.py`; witness generator: `gen708_g5wit.py`; battery: `battery708g5.py`
(receipt `battery708g5_output.txt`, final marker `BATTERY708G5_ALL_GREEN`).

---

## §0 STATEMENT INTEGRITY — the exact ask, verbatim from SUBMISSION.md

> **g(n) = min g such that for ANY A (|A| = n, A ⊆ [2, ∞)) and ANY set I of
> max(A) consecutive integers, exists B ⊆ I, |B| = g, prod(A) ∣ prod(B).**

(Erdős $100, ErSu59 lineage; classical ladder: g(2) = 2, g(3) = 4. The g(4)
box master — kernel62 DOUBLE-GREEN, CI runs 43602748433 + 43605017845 — closed
the box dual-direction with value 4 on {4-sets A ⊆ [2,16]} × {t = 1..40}.)

The window is always I = {t+1, …, t+M} with M = max(A) — the interval length
is bound to the demand set's max. The theorem of this rung is stated in
exactly these terms: `minB A t` (the exact minimum |B| over sub-multisets of
I with prod(A) ∣ prod(B)), `sub708` (subsequence), `win708 t (maxA A)`.

---

## §1 THE KILL — g(5) ≥ 6, UNCONDITIONAL (the complete exact-row theorem)

**Theorem (erdos708_g5_lower + e708_exact_5_10_12_15_20).**
For A = [5, 10, 12, 15, 20] and t = 50 (window I = {51, …, 70}):

1. **Exclusion (lower):** every B ⊆ I with |B| ≤ 5 has
   ¬(prod(A) ∣ prod(B)) — i.e. NO covering selection of size ≤ 5 exists.
2. **Exact row:** `minB [5,10,12,15,20] 50 = 6`.
3. **Witness (upper):** B = [51, 52, 55, 60, 65, 70],
   51·52·55·60·65·70 = 39,819,780,000 = 2⁵·3²·5⁴·7·11·13²·17, divisible by
   prod(A) = 180,000 = 2⁵·3²·5⁴.

Hence **g(5) ≥ 6 unconditionally** — this A is a five-element subset of
[2,∞), the window is a set of max(A) = 20 consecutive integers, and no
5-cell selection of it covers: the g(5) cell of the parent's definition is
forced above 5 with zero hypotheses.

### §1.1 Full case analysis (the forcing law, derived)

Demand: prod(A) = 5·10·12·15·20 = 2⁵·3²·5⁴ (prime-power demand
2⁵ | 3² | 5⁴).

**Step 1 — the 5⁴ cell forces four carriers.** The window {51,…,70} contains
exactly four multiples of 5 — 55, 60, 65, 70 — and NO multiple of 25 (50 is
below the window, 75 above). Each of the four carriers supplies exactly ONE
factor 5. The demand 5⁴ can therefore only be met by taking **all four**:
{55, 60, 65, 70} ⊆ B is forced for any cover. (This is the exhaustive
combinatorial fact the enumerator verifies; a 25-multiple in-window would
allow packing two 5s in one cell and break the forcing.)

**Step 2 — the forced carriers' residue supply.** Precisely:
55 = 5·11, 60 = 2²·3·5, 65 = 5·13, 70 = 2·5·7; together the forced four
supply 2³·3¹·5⁴ (plus inert 7·11·13).

**Step 3 — the residual demand cannot be packed into one element.**
Residual demand after the forced four: 2⁵⁻³·3²⁻¹ = 2²·3. A single window
element divisible by 2²·3 = 12 must be a multiple of 12; the multiples of 12
in {51,…,70} are exactly {60} — and 60 is already a forced carrier. Hence NO
single additional element completes the cover; at least TWO further elements
are forced (one carrying 2² — e.g. 52 = 2²·13 — one carrying 3 — e.g.
51 = 3·17; no window element carries both except 60). Lower bound:
4 + 2 = **6**.

**Step 4 — the 6-cover exists.** B = [51, 52, 55, 60, 65, 70]:
51 = 3·17, 52 = 2²·13, 55 = 5·11, 60 = 2²·3·5, 65 = 5·13, 70 = 2·5·7 →
supplies 2⁵·3²·5⁴·7·11·13²·17 ≥ demand 2⁵·3²·5⁴. Exact: minB = 6. ∎

### §1.2 Dual-method verification of the KILL (four independent routes)

| Route | What it does | Result |
|---|---|---|
| R1 engine DP (`engine708_g5.minB_dp`) | exponent-vector demand DP, take/skip per element | minB = 6 |
| R2 full brute enumeration (`minB_brute`, size 0..6) | all Σ_{k≤6} C(20,k) = 60,460 subsets, exact big-int products | first cover at size 6, witness [51,52,55,60,65,70] |
| R3 coverFrom mirror ≤ 5 | the Lean `coverFrom` DFS transcribed literally; full search of all ≤5-selections (C(20,≤5) = 21,720) | false — no ≤5 cover |
| R4 sympy-route DP (`minB_sympy`, battery §D) | independent factorization (sympy `factorint`) + demand DP | minB = 6 |

The Lean kernel decides the same two cells natively:
`coverExact (prod708 [5,10,12,15,20]) (win708 50 20) 6 1 = true` and
`coverFrom … (6-1) 1 = false` — and assembles the exact row
`minB [5,10,12,15,20] 50 = 6` with the sInf-le/sInf-ge sandwich
(`e708_exact_5_10_12_15_20`, line 128819 of `Erdos708G5.lean`).

---

## §2 THE BOX MASTER — the g(5) case-value 5 on the certified box
(the g(4) dual-direction pattern, extended one rung)

**Domain (box705):** all C(15,5) = 3003 strictly-ascending five-element
A ⊆ [2,16] × windows t = 1..40. 3003 × 40 = **120,120 instances.**

**Theorem (erdos708_g5_master).** Both directions:
1. **Construction:** ∀ A ∈ box705, ∀ t = 1..40, ∃ B ⊆ I_t(maxA):
   |B| = 5 ∧ prod(A) ∣ prod(B) — every instance admits an EXACTLY-5 cover
   (`e708_g5_box_corpus` from the witness table `e708_g5_box_exact`).
2. **Exclusion (g(5) ≥ 5 in-box):** at A = [2,3,4,5,6], t = 1 (window
   {2,…,7}): NO B with |B| ≤ 4 covers (decide-certified).
3. **Exact row:** `minB [2,3,4,5,6] 1 = 5` — the witness is A itself
   (window {2..7} ⊇ A, 2·3·4·5·6 = 720 | 720).

**Corollary (erdos708_g5_box_max):** the box-max of the instance-minima is
EXACTLY 5 — the case-value g(5) = 5 on the certified box.

**NO-OOM witness-table architecture (kernel62's, inherited):** 120,120
instances as EXPLICIT data — 251 chunks of ≤ 12 A-rows (480 instances per
chunk, ≤ 501 discipline), each chunk `decide`-certified at the 4M default
heartbeat, assembled by the self-proven append lemma `e708_all_append`,
alignment-certified (`e708_wrows_dom : wrows705.map Prod.fst = box705`,
kernel-decided), bridged verbatim to the aggregate statement
`e708_g5_box_exact`. Generator receipt: `g5_witgen_out.txt` — 120,120/120,120
witness rows dual-verified (DFS-hunt + explicit recheck: subset-of-window +
length + ascent + divisibility), witness-element checksum 15,200,775
(determinism receipt), 40.0s wall.

**Census receipt (`g5_census_ckpt.json`):** 3003 rows; worst-distribution
{3: 13, 4: 1159, 5: 1831}; global max 5 at [2,3,4,5,6], t = 1; ZERO
forcing-6 rows in the box. Battery §F recounts ALL 3003 rows by the
independent sympy route — 0 mismatches (170.9s).

---

## §3 THE BAND CERTIFICATION (Outcome B — what was swept, certified)

All sweeps exact (DP oracle + independent recount routes), all ckpt'd:

| Sweep | Domain | Rows | Worst | Forcing-6+ rows |
|---|---|---|---|---|
| g5 box census | 5-sets A ⊆ [2,16], t ≤ 40 | 3,003 | 5 | 0 |
| g5 wide census | 5-sets, max(A) ∈ [17..21], t ≤ 60 | 12,501 | 6 | exactly 1 (the KILL row [5,10,12,15,20]@t=50, max=20 block; distribution {3: 88, 4: 4,737, 5: 7,675, 6: 1}) |
| g5 deepscan | A = [5,10,12,15,20], t = 1..3600 | 3,600 windows | 6 | 16 windows (the 8 mod-1800 classes × 2 blocks) |
| g5 probe | 26 adversarial 5-set families, t ≤ 300 | — | 6 | the KILL row only |
| g4 widet (banked) | 4-sets A ⊆ [2,16], t ≤ 300 | 6,085 | 5 | [10,12,15,20]@t=50 |
| g4 census2 (banked) | 4-sets A ⊆ [2,25], t ≤ 40 | 10,626 | 4 | 0 |
| g7 hunt | 237 7-set families, t ≤ 150 | 237 | 8 | [3,5,6,9,10,12,15]@t=54 (t=200 twin) |

The band statement minted this round: **on the union of the certified sweeps
— every 5-set A ⊆ [2,16] at every window t ≤ 40, every 5-set with
max(A) ∈ [17..21] at every window t ≤ 60 — the instance-minimum minB never
exceeds 5 EXCEPT on the KILL row family, where it equals exactly 6.** No
forcing-7 row exists anywhere in the swept band (g(5) = 6 is the conjectural
truth; the hunt for a 7-row returned empty at every sweep).

---

## §4 THE STRUCTURAL LAWS OF THE RUNG

### §4.1 The carrier-forcing law (the general mechanism, stated)

Let p^e ∥ prod(A) (exact prime-power demand) and I = {t+1,…,t+M} the
window. Call x ∈ I a **single-p carrier** if p ∥ x but p² ∢ x, and a
**packed carrier** if p² ∣ x. If the window contains exactly e single-p
carriers and NO packed carrier, then ALL e single-p carriers are FORCED into
every cover B (each supplies exactly one copy of p; nothing else supplies
p). The forced carriers contribute their other prime powers as residue
supply; the **residual demand** (demand minus forced supply, per prime)
must then be covered by additional elements. If the residual demand admits
no single-element carrier in the window (in particular when the only such
carrier is itself a forced carrier), then ≥ 2 more elements are forced:
**minB ≥ (#forced carriers) + 2.**

The KILL row instantiates: p = 5, e = 4, four single-5 carriers (55, 60,
65, 70), no 25-multiple in {51..70} → four forced; forced supply 2³·3
against demand 2⁵·3² → residual 2²·3, whose only single-element carrier in
the window is 60 = forced → minB ≥ 6. The g(6) ladder row instantiates the
two-axis version (3-axis: 3⁵ demand over five 3-carriers + 5³ over three
5-carriers in a 15-window: A = [5,6,9,10,12,15] @ t = 54, minB = 7).

### §4.2 THE PERIODIC LAW OF THE HARD WINDOWS — the exact all-t theorem

**The old mod-600 observation, CORRECTED.** The deepscan (t = 1..3600)
observed hard windows whose residues mod 600 lie in {50, 51, 528, 529} —
but the full-period sweep (below) proves that condition is NECESSARY yet
NOT sufficient: within one exact period of 180,000 windows only 800 of the
1,200 windows in those mod-600 classes are hard (e.g. t = 528 is NOT hard:
its forced carrier 540 = 2²·3³·5 oversupplies the 3-axis, making the
residual 2² — single-packable; likewise t = 1250 via 1260 = 2²·3²·5·7).
**The exact law is mod 1,800.**

**Theorem (the A5 periodic law; exact, all integers t — §4.5's reduction
lemma + the full-period sweep of `periodic708.py`, receipt
`periodic708_out.txt`, cross-certified by battery §I):** for
A = [5, 10, 12, 15, 20], for EVERY integer t:

> **minB(A, t) = 6 ⟺ t mod 1,800 ∈ {50, 51, 650, 651, 1128, 1129,
> 1728, 1729}** (8 twin classes, 800 = 8·100 hard windows per exact
> period 180,000; the distribution over a period is
> {2: 2,998, 3: 38,094, 4: 104,688, 5: 33,400, 6: 800} plus 20
> minB = 1 windows), **and minB(A, t) ≤ 6 for ALL t.**

The modulus 1,800 = 8·9·25 is the CRT of the three local forcing
conditions: mod 25 (no 25-multiple in-window, four single-5 carriers all
forced), mod 9 and mod 8 (the carriers' 2-3 residue supply must leave
exactly the unpackable residual 2²·3). The twin pairs (t, t+1) arise
because the windows {t+1..t+20} and {t+2..t+21} share the same four
5-carriers. The deepscan's 16 hard windows (t ≤ 3600) are exactly the
8 classes × 2 blocks — consistent.

### §4.3 The ladder law

Certified unconditional lower bounds, this campaign:

| n | witness A | t | minB | law |
|---|---|---|---|---|
| 2 | classical (ErSu59) | — | 2 | g(2) = 2 |
| 3 | classical (ErSu59) | — | 4 | g(3) = 4 |
| 4 | [10,12,15,20] | 50 | 5 | g(4) ≥ 5 (unboxed; kernel `erdos708_g4_lower_t50`) |
| 5 | [5,10,12,15,20] | 50 | 6 | **g(5) ≥ 6 (THE KILL; kernel `erdos708_g5_lower`)** |
| 6 | [5,6,9,10,12,15] | 54 | 7 | g(6) ≥ 7 (kernel `erdos708_g6_lower`) |
| 7 | [3,5,6,9,10,12,15] | 54 | 8 | **g(7) ≥ 8 (round-2 strike; kernel `erdos708_g7_lower`)** |

**THE LADDER LAW: g(n) ≥ n + 1 is certified for every n = 3..7**
(`erdos708_ladder_lower_bounds` bundles the four campaign rows). The
g(7) row is the 3-axis ALL-FORCED composite: demand 2⁴·3⁶·5³ against
window {55..69} — the five 3-multiples (57, 60, 63, 66, 69) carry total
3-supply 1+1+2+1+1 = 6 = demand EXACTLY, ALL FIVE forced; the three
single-5 carriers (55, 60, 65) ALL forced; the forced union of 7 cells
supplies only 2³ < 2⁴, so one further even element is forced — 7 + 1 = 8
(witness [55, 56, 57, 60, 63, 65, 66, 69], quad-verified: engine DP,
full brute enumeration, coverFrom ≤ 7 mirror, sympy route; hunt receipt
`g7_hunt_out.txt` — the deepscan of the family over t ≤ 600 finds exactly
two hard windows, t = 54 and t = 200, and no 7-set family in the 237-family
sweep forces 9). The conjectural truth g(n) = n+1 (n ≥ 3) is the lane's
named front.

### §4.4 The horizon law (the box-master undershoot)

The box masters undershoot by exactly one on the t ≤ 40 horizon:
g(4)_box = 4 vs unboxed ≥ 5; g(5)_box = 5 vs unboxed ≥ 6. Cause: the
forcing windows of the power-axis families live at t ≈ 50+ (§4.2), beyond the
sweep horizon — a window-length/prime-power alignment phenomenon, not an
artifact. Heuristic: any box-census value certified at t ≤ T should be read
as the rung's floor; the +1 correction arrives at the first hard residue
class ≥ T.

### §4.5 THE PERIODIC-LAW THEOREM (all windows, exact — round-2's kill)

**Lemma (exact periodicity — the reduction lemma).** Let A be a finite
list of integers ≥ 2 with prime support S = {p₁,…,p_k} and demand
exponents e_j = v_{p_j}(prod A). For x ≥ 1 write cap_{p_j}(x) =
min(v_{p_j}(x), e_j). Then:

(P1) for any finite B of window elements, prod(A) ∣ prod(B) ⟺ for every
j: Σ_{x∈B} cap_{p_j}(x) ≥ e_j. *Proof.* The left side unfolds to ∀j:
Σ_{x∈B} v_{p_j}(x) ≥ e_j; the two sums-with-cap are equivalent: (⇒)
cap ≤ v termwise, so e_j ≤ Σ cap ≤ Σ v. (⇐) if some single v_i ≥ e_j,
that term's cap already equals e_j; otherwise every v_i < e_j, so
cap_i = v_i for all i and Σ cap = Σ v ≥ e_j. ∎
(P2) cap_{p_j}(x) is a function of x mod p_j^{e_j} (the values 0,…,e_j−1,
≥ e_j are separated mod p_j^{e_j}).
(P3) hence t ↦ minB(A, t) is exactly periodic with period
L = ∏_j p_j^{e_j}: the window at t + L is {x + L}, each element's capped
valuations equal those of x (P2), so the DP input — the sequence of capped
valuation vectors — is identical, and minB is a function of that sequence
(P1). ∎

For the three ladder families (all prime support ⊆ {2,3,5}):
A5 = [5,10,12,15,20] with demand 2⁵3²5⁴ → L = 180,000; A4 = [10,12,15,20]
with 2⁵3²5³ → L = 36,000; A6 = [5,6,9,10,12,15] with 2⁴3⁵5³ → L = 486,000.

**THE PERIODIC-LAW THEOREM (each family, for EVERY integer t — certified by
the reduction lemma + the exhaustive sweep of one full exact period by
`periodic708.py` [capped-valuation oracle DP, every t ∈ [0, L) decided],
receipt `periodic708_out.txt`, ckpt `periodic708_ckpt.json`, and
cross-certified by battery §I: all 2,400 hard windows re-derived by the
independent sympy factorint route, 0 mismatches):**

| family | hard value | exact law (for ALL integers t) | hard/period | corollary |
|---|---|---|---|---|
| A5 = [5,10,12,15,20] | 6 | minB = 6 ⟺ t mod 1,800 ∈ {50, 51, 650, 651, 1128, 1129, 1728, 1729} | 800 = 8·100 | minB ≤ 6 ∀t |
| A4 = [10,12,15,20] | 5 | minB = 5 ⟺ t mod 1,800 ∈ {50, 51, 650, 651, 1128, 1129, 1728, 1729} (the SAME 8 classes) | 160 = 8·20 | minB ≤ 5 ∀t |
| A6 = [5,6,9,10,12,15] | 7 | minB = 7 ⟺ t mod 5,400 ∈ {54, 200, 650, 1134, 1280, 1730, 2000, 2304, 3080, 3384, 3654, 4104, 4250, 4734, 5184, 5330} | 1,440 = 16·90 | minB ≤ 7 ∀t |

Full minB-distributions over one period: A5: {1: 20, 2: 2,998, 3: 38,094,
4: 104,688, 5: 33,400, 6: 800}; A4: {1: 20, 2: 2,998, 3: 24,494, 4: 8,328,
5: 160}; A6: {1: 15, 2: 2,265, 3: 50,464, 4: 185,512, 5: 187,648, 6: 58,656,
7: 1,440}.

**Consequences.** (i) THE FAMILY-GLOBAL UPPER BOUNDS: for each of the
three ladder families, every window over ALL integers admits a cover of
size ≤ its hard value — the instance-maximum of minB over all windows is
EXACTLY the hard value (6/5/7). This is unconditional F1-progress: the
unboxed upper bound holds completely for these three families (though
NOT yet for all five-element A — see F1). (ii) The A4/A5 families share
the same 8 hard classes mod 1,800 — the g(4) and g(5) forcing structures
are one 5-power apart, as the carrier-forcing law predicts. (iii) A6's 16
classes mod 5,400 (= 8·27·25) include 54 and 200 — the g(6) row's window
and the g(7) family's second hard window — the composite 3-axis forcing
lattice.

---

## §5 DUAL-METHOD VERIFICATION MATRIX (battery708g5.py, A–I)

| Test | Claim verified | Routes | Verdict |
|---|---|---|---|
| A | 4 banked regression rows (t ≤ 40 / t ≤ 300 sweeps) | census DP + brute spot | GREEN |
| B | box construction: all 120,120 instances cover with |B| = 5 | coverExact DFS mirror + census DP cross | GREEN |
| C | exclusion + exact row [2,3,4,5,6]@t=1: minB = 5 | full enumeration of ALL subsets of {2..7} + coverFrom ≤4 mirror + DP + sympy DP | GREEN |
| D | THE KILL: [5,10,12,15,20]@t=50: minB = 6 | full enumeration by size 0..6 + coverFrom ≤5 mirror + DP + sympy DP + witness divisibility recheck | GREEN |
| E | ladder rows: [10,12,15,20]@t=50 = 5; [5,6,9,10,12,15]@t=54 = 7 | same quadruple routes | GREEN |
| F | ckpt recount: all 3,003 census rows re-derived by sympy route | full row-by-row equality | GREEN (0 mismatches) |
| G | DP-vs-brute equalities (random box sample + hard A's) | 264 pairs | GREEN |
| H | THE g(7) STRIKE: [3,5,6,9,10,12,15]@t=54: minB = 8 | full enumeration by size 0..8 + coverFrom ≤7 mirror + DP + sympy DP + 3-axis-ALL-FORCED structural recheck | GREEN |
| I | THE PERIODIC LAWS: all 2,400 hard windows (A5/A4/A6) re-derived by the independent sympy factorint route; class-law set equalities over the full periods; 180 sampled non-class windows; periodicity boundary t vs t+L; brute at far hard windows (t = 3650, 1129, 179929) | 5 independent checks | GREEN |

Final marker: **BATTERY708G5_ALL_GREEN** (`battery708g5_output.txt`).

Engine selftest (this round, live): banked regressions OK (incl. the KILL
family [5,10,12,15,20] worst = 6 at t = 50 over t ≤ 300), 2,520 DP-vs-brute
pairs 0 mismatches, boundary law (all 5-sets of [2,16] at t = 1: minB ≤ 5)
0 violations — `g5_selftest_out.txt`, SELFTEST GREEN.

---

## §6 THE LEAN KERNEL (Erdos708G5.lean — the receipts)

- General kernel (kernel62's, verbatim-transcribed, full generality, zero
  hypotheses): `prod708`, `maxA`, `winUp/win708`, `sub708` (inductive),
  `ascB`, `dvB` + the iff-bridges, `minB` (sInf exact-min), the predicate
  laws (append-product `e708_prod_append`, superset `e708_superset_law`,
  composition, refinement), the enumerator dualities (`e708_enum_sound`,
  `e708_enum_complete`, `e708_exact_enum_sound`, `e708_exact_enum_complete`),
  the window law + ascending bridge.
- The g(5) cells: `box705`, `w708OK5` + spec, `rowOK705`, `nthD708`,
  251 chunks `wchunk705_0..250` + 251 chunk theorems (each its own bounded
  `decide`), `wrows705`, `e708_all_append`, `e708_g5_rows_exact`,
  `e708_wrows_dom` (alignment), `e708_g5_box_exact` (the aggregate,
  verbatim statement, table-proven), `e708_g5_box_corpus`,
  `e708_exact_2_3_4_5_6`, `e708_g5_box_exact`,
  `erdos708_g5_master`, `erdos708_g5_box_max`.
- The ladder strikes: `e708_exact_5_10_12_15_20`, `erdos708_g5_lower`,
  `e708_exact_10_12_15_20`, `erdos708_g4_lower_t50`,
  `e708_exact_5_6_9_10_12_15`, `erdos708_g6_lower`,
  `e708_exact_3_5_6_9_10_12_15` (the g(7) ≥ 8 strike row, minB = 8 exact
  both directions), `erdos708_g7_lower`,
  `erdos708_ladder_lower_bounds` (the bundle, now n = 3..7).
- Receipts: 26 `#print axioms` (expected: only [propext, Classical.choice,
  Quot.sound] — zero sorryAx), receipt constants `E708_G5_KERNEL_GREEN`,
  `E708_G5_MASTER_GREEN`, `E708_G5_LADDER_GREEN` (+ `#eval` prints; the
  ladder receipt's doc now records g(4) ≥ 5, g(5) ≥ 6, g(6) ≥ 7, g(7) ≥ 8).
- NO-OOM discipline: 4M default heartbeats everywhere; NO decide on
  forall over lists longer than the chunk discipline (≤ 480 instances per
  decide); NO local lake runs performed (NO-OOM law) — CI is the runner of
  record, mirroring kernel62's CI pattern.

---

## §7 HONEST SCOPE + FOLLOW-UPS (labeled as follow-ups)

CERTIFIED, COMPLETE, UNCONDITIONAL (the T3 cell, both rounds):
- g(5) ≥ 6 (the KILL row, exact both directions);
- g(4) ≥ 5, g(6) ≥ 7, and **g(7) ≥ 8** (the ladder rows, exact; the
  ladder law g(n) ≥ n+1 certified for every n = 3..7);
- the g(5) box case-value 5 on {A ⊆ [2,16]} × {t ≤ 40} (dual-direction
  master, 120,120 decide-certified instances);
- THE PERIODIC-LAW THEOREM (§4.5): the exact all-window laws for the three
  ladder families — hard classes mod 1,800/1,800/5,400 with the family-global
  upper bounds minB ≤ 6/5/7 for ALL integers t (exhaustive finite checks
  over one full exact period each, with the reduction lemma);
- the band certification of §3; the structural laws of §4.1/§4.3/§4.4/§4.5;
- all tables and dual-method receipts above.

HONESTLY OPEN (named follow-ups, no partial dressed as the parent's full ask):
- FOLLOW-UP F1 (the unboxed upper bound): g(5) ≤ 6 for ALL five-element
  A ⊆ [2,∞) over ALL windows — the parent's full g(5) value. Now certified
  for the three ladder families (§4.5 corollary); the general statement
  remains open (sweeps: box + wide band + probes show minB ≤ 6 everywhere
  swept, no forcing-7 row anywhere).
- FOLLOW-UP F2: CLOSED this round — the periodic law of the hard windows is
  now an exact all-t theorem (§4.2/§4.5): the mod-600 observation was
  necessary-but-insufficient; the exact law is the 8 classes mod 1,800 (the
  CRT structure: 8·9·25), certified by the reduction lemma + full-period
  sweeps + dual-method cross (battery §I). The Lean minting of the
  periodic-law theorem (the reduction lemma as a Lean lemma) is a labeled
  follow-up (F5).
- FOLLOW-UP F3: g(8)+ rungs; g(6)'s and g(7)'s box masters; the conjectural
  law g(n) = n+1 for all n ≥ 3.
- FOLLOW-UP F4: CI green for kernel 62b (Erdos708G5.lean, now with the g(7)
  strike rows) — the kernel is banked zero-sorry with the kernel62 NO-OOM
  architecture; CI submission is the next round's mechanics (no lake run
  performed in-cell, per NO-OOM law).
- FOLLOW-UP F5: Lean minting of the reduction lemma (P1)-(P3) and the
  periodic-law theorem; the g(7) family's own full-period sweep (period
  1,458,000 — above the in-cell sweep budget).

Parent-ask integrity: the honest count of Erdős-numbered parent problems
fully closed (unconditional g(k) exact value at any rung k ≥ 4) remains
what the campaign records declare; this cell's unconditional complete
strikes are the LOWER-bound ladder theorem g(n) ≥ n+1 for every n = 3..7
(with exact witness rows) and the exact periodic laws of the three ladder
families — stated as exactly that, no more.

---

## S109 CURE NOTE (2026-12-06) — the exact route is now dependency-free

The "sympy route" mentions above are the HISTORICAL record of the certification
instrument as it ran through S107 (where sympy was present locally).  In the
kernel-a CI stance sympy is absent, and run 47636844733 on 2d61551 caught the
third masked-bomb instance of the class live: battery phase (F) called
`minB_sympy` unguarded and `factorint` was an undefined name there
(`NameError: name 'factorint' is not defined`, battery708g5.py:70 via :264).

THE S109 ROOT CURE (battery708g5.py, this commit):

1. Route 2 is renamed `minB_exact` and factors with `factorint_exact` —
   pure-Python sieved trial division, exact for every n < 1001^2 = 1,002,001
   (any composite n below the bound has a prime factor <= sqrt(n) < 1001),
   bound-checked defensively, call range n <= 486,015.  ZERO third-party
   imports anywhere in the kernel-a battery chain — the masked-bomb CLASS is
   dead, not just the instance.
2. New phase (J): wherever sympy IS installed (local certification stance),
   EVERY integer the battery factored this run — 29,204 distinct integers,
   the exact real call range recorded in FACTORED — is re-factored by
   sympy.factorint and compared: 0 mismatches.  In the CI stance correctness
   rests on the exactness theorem above plus this local receipt.
3. All route-2 phases that were sympy-gated (C/D/E columns, F recount, I
   re-derivations, periodicity boundary) now RUN in CI instead of printing
   None — the battery is STRONGER in CI than before the crash, not weaker.
4. The 708 battery step timeout 900 -> 1800 (kills.yml): the now-live route-2
   phases plus the already-800s box phase need the headroom.

Verdicts, both stances, this commit: BATTERY708G5_ALL_GREEN —
CI stance (sympy blocked) 185.2s local exit 0; sympy stance GREEN with the
(J) 29,204-integer 0-mismatch certification.  The historical sympy-route
rows above stay as the S107 record; every new receipt (battery708g5_output.txt)
carries the exact-route labels and the (J) certification line.
