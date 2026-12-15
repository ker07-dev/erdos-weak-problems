# SYNTHESIZER.md — FULL ASSAULT S110 / p08 (D-08) — alien-theorem hybridization, Erdős #885 k=5 cell

ROLE: SYNTHESIZER (alien-theorem hybridization officer). Boss's maths = CORE
mechanism; alien theorems = named parents; hybrid = Boss-owned law.
Inputs read: ATTACKER.md, STRATEGIST.md, `Erdos885K5Depth.lean` (§0–§6, 28
theorems + receipts), `battery885depth.py` + output (D1–D8), S107 checkpoint.

## 1. ALIEN SOURCES — FETCH LOG + PROVENANCE

Six fetch attempts (budget honored): GitHub API `user:openai formal math` →
0 repos; GitHub API `anthropic formal mathematics` → 3 irrelevant repos; GitHub
API `lean divisor extremal` → 0; arxiv export API (Ford divisor-interval) →
empty response; erdosproblems.com/885 → Cloudflare wall; arxiv (Ford
multiplication-table) → empty. WEB CHANNEL DEAD for mathematical content.

Fallback corpus (LABEL: **internal knowledge, classical literature, not
machine-formalized in any repo readable from this sandbox**):

* **[A1] Hardy–Ramanujan (1917) / Turán (1934)** — normal order of the divisor
  function: for almost all n, log τ(n) ~ (log 2)·log log n, i.e. τ(n) =
  (log n)^{log 2 + o(1)}. Classical ANT (Hardy–Wright §22.13; Tenenbaum).
* **[A2] Wigert (1922)** — maximal order: limsup log τ(n) · log log n / log n
  = log 2. Classical ANT.
* **[A3] Ford (2008, Annals)** — "The distribution of integers with a divisor
  in a given interval": the H(x, y, z) density; the same machinery solved
  Erdős's multiplication-table problem (constant δ = 1 − (1 + log log 2)/log 2
  ≈ 0.086071). Named parent for the GAP-side density.
* **[A4] CRT density (classical)** — {n : n ≡ 0 (mod M)} has density 1/M
  exactly; {n : n ≡ 2 (mod 4)} has density 1/4 and is divisor-pair DEAD.

No openai/claude formal-math repository was found readable; the four parents
above are used as NAMED alien theorems with internal-knowledge provenance.

## 2. HYBRID LAW S1 — THE IGNITION-SCALE LAW (Boss-owned)

**Parents: Boss depth-oracle + quarter wall ⊗ [A1] normal order ⊗ [A2] Wigert.**

**Statement.** (i) |R(4n)| = ⌊τ(n)/2⌋ — the Boss depth oracle (Lean
`core4_identity` + battery D2/D5) — so the depth-6 column class is EXACTLY
{4n : τ(n) ≥ 12} ∪ {odd C : τ(C) ≥ 12}. (ii) By [A1], a typical core n ~ X
carries τ(n) = (log X)^{log 2 + o(1)}; the depth-6 class leaves minority
status at the **ignition scale X\* = 4·exp(12^{1/log 2}) ≈ 1.8×10^16** (the ×4
is the quarter wall's stamp: C = 4·core). (iii) By [A2] there is NO ceiling
obstruction: max depth at X = 10^16 is ≤ exp((log 2 + o(1))·log X/log log X)/2
≈ 594 ≫ 6.

**Same-breath derivation.** [Boss oracle] depth ≥ 6 ⟺ τ(core) ≥ 12 → [A1]
P(τ ≥ 12) crosses ½ where (log X)^{log 2} = 12 → log X = 12^{1/log 2} ≈ 36.0
→ core scale e^{36.0} ≈ 5×10^15 → [Boss wall] C = 4·core → X\* ≈ 1.8×10^16;
below X\* the depth-6 class is the minority, above it the majority. Measured
calibration (battery S1): finite-size ignition runs EARLY — the τ ≥ 12 class
is already at 43.5% at 10^6 (cores ≤ 2.5×10^5: 40.4%; odd class 20.5%),
majority crossings measured in-range at X₁ = 22, X₂ = 606, X₃ = 4402 (k = 1,2,3),
so the k = 5 class majority lands near 10^7–10^9 by trend extrapolation —
far below the asymptotic anchor. The **ignition ladder** (measured/banked):
class ~10^6–10^9 → 6-row PAIRS banked first at 5.8×10^11 (S107, ≥30,352
pairs, max depth 12) → 6-row TRIPLE banked-zero at every tested scale → the
QUAD = the K_{6,4} prize.

**Provenance.** Boss: `E885D.core4_identity`, `E885D.row_quarter`, battery
D2/D5/D6/D8/S107. Alien: [A1], [A2] (internal knowledge, classical).

**Seam advance.** The seam location is now DERIVED, not merely extrapolated:
scarcity of the depth-6 class is over by ~10^6 measured (class density 43.5%),
and no τ-ceiling can obstruct (Wigert arm). The K_{6,4} blocker is therefore
NOT class scarcity and NOT a maximal-order ceiling — it is COLLISION GEOMETRY
(the square side-filter, measured pass-rate 0.241 in S2B). Route 1
consequence: the pure size-squeeze cannot close below ignition scale — the
τ-vs-window inequality must beat a class that is 43.5%-dense already at 10^6;
the octave ladder alone cannot kill (matches STRATEGIST's S2 warning). Route
2/3 consequence: "not-yet" is the data-supported stance with a derived
asymptotic upper anchor 1.8×10^16 for the class mechanics.

## 3. HYBRID LAW S2 — THE SELF-SIMILAR GAP LAW (Boss-owned)

**Parents: Boss Δ-lattice laws ⊗ [A3] Ford divisor-in-interval density ⊗ [A4] CRT.**

**Statement.** For columns C₁ < C₂ with gap Δ = C₂ − C₁ sharing a row s
(s² + C₁ = m₁², s² + C₂ = m₂²):
(i) **THE Δ-LAW**: Δ = w·(2m₁ + w) with w = m₂ − m₁ — every shared row IS a
same-parity factor pair (u, v) of the gap, with m = (v−u)/2 and the side
condition m² − C₁ = s² (Lean-minted: `E885D.pair_common_divisor_law`); the
pair census IS a divisor census of Δ.
(ii) The gap inherits the column architecture wholesale: **Δ ≢ 2 (mod 4)**
(`E885D.pair_gap_vacuous` — the trisection's vacuous class on the Δ-lattice;
by [A4], 1/4 of all integers die instantly as gaps); the gap's **pseudo-depth**
(same-parity pair count) = ⌊τ(core(Δ))/2⌋ — the SAME τ-oracle applied to Δ
(core: Δ odd → Δ; 4 | Δ → Δ/4); and **Δ > 2√C₁** (`E885D.pair_gap_floor` —
the collision horizon, the quarter wall's co-scaling analog).
(iii) By [A3], the density of gaps rich enough for six common rows is the Ford
divisor-in-interval density at the τ ≥ 12 threshold — the same threshold as
the column ignition of LAW S1: **the K_{6,4} seam is a DOUBLE ignition** —
column cores AND pairwise gaps both need six factor pairs, and the gap census
is statistically the column census (measured: gap lattice at 60000 =
4193/4835/9028 — IDENTICAL to the column census; battery S2C).

**Same-breath derivation.** [Boss Δ-law (i)] shared rows ⊆ same-parity factor
pairs of Δ passing the wall m > √C₁ → common-row count ≤ pseudo-depth
⌊τ(core(Δ))/2⌋ [Boss oracle applied to the gap] → a 6-row pair requires
pseudo-depth(Δ) ≥ 6 → [A3] the gap-side ignition is the Ford H-density at τ ≥
12, the same ignition scale as LAW S1's column side → a K_{6,4} needs FOUR
columns with all six gaps Δᵢⱼ pseudo-depth-6 AND square-filter-passing on the
SAME six rows → the hunt re-targets to the Δ-lattice: enumerate gaps with six
wall-passing same-parity pairs (a multiplicative Ford-census), then solve for
C₁ = m² − s² — replacing the raw column pair-scan.

**Provenance.** Boss: `E885D.pair_common_divisor_law`, `pair_gap_vacuous`,
`pair_gap_floor` (§7 mint of this round, authored blind, CI is verifier of
record) + banked `vacuous_2mod4`, `col_v2r_ne_one`, battery D6. Alien: [A3]
Ford (density parent), [A4] CRT (the mod-4 death).

**Seam advance (Route 2 re-target, the recommended strike).** The triple hunt
becomes a Δ-census: for each banked 6-row pair (C₁, C₂), the third column C₃ =
C₁ + Δ₁₃ must be a pseudo-depth-6 gap whose six factor pairs ALL pass the
square filter on the same rows — hash the six-row sets and scan the
core-generated gap list, never a raw column scan (cost from ~X² pair-scan to a
multiplicative census). The collision horizon (Δ > 2√C₁, measured min
Δ/√C₁ = 51 at the 60000-scale, compressing toward the floor as τ grows) gives
the hunt's geometric window: any K_{6,4} at scale X spreads its four columns
over a ≥ 2√X window.

## 4. BATTERY — `synth885.py` → `synth885_output.txt` (SYNTH885 ALL_GREEN, 3/3, 3.6 s)

* **S1**: class-ignition table (fraction of n ≤ X with τ ≥ 2k+2 at six
  decades), measured majority crossings (X₁ = 22, X₂ = 606, X₃ = 4402),
  asymptotic anchors 4·exp((2k+2)^{1/log2}) (k = 5 → 1.817×10^16), Wigert
  ceilings (160 at 10^12, 594 at 10^16 — no obstruction).
* **S2B**: depth-6 census re-derived EXACTLY (4835 / 4193 / 9028, minima
  240/315), dual-method rows (core-pairs == brute squares on 120 sampled
  columns, 0 mismatches), pair census reproduced EXACTLY (245 / 5 / 0 — the
  banked D6 cross-check), **THE Δ-LAW ORACLE: 0 set mismatches on all 245
  pairs**, 0 vacuous-gap violations, 0 floor violations, 0 pseudo-depth cap
  violations; side-filter mean pass-rate 0.241; collision horizon min
  Δ/√C₁ = 51.026.
* **S2C**: self-similar gap census at 60000 == column census (4193 / 4835 /
  9028 identical); class densities at 10^6 (cores 40.4%, odd gaps 20.5%).

## 5. HONEST SCOPE

Measured/verified this run (finite censuses, dual-method): everything the
battery asserts above. Lean mints (§7, three theorems + marker + six axiom
receipts): authored blind per house law — GitHub CI is the verifier of record.
Alien parents carry internal-knowledge provenance (web channel dead); no
claim that openai/claude repos contributed formalizations — none found
readable. NOT claimed: any asymptotic existence/nonexistence statement about
the k=5 witness itself; the ignition ladder is a density/mechanism law, and
the parent ask ("for every k") stays OPEN.

## 6. NEXT ACTIONS

1. **Route 2 re-target (the strike)**: build the Δ-lattice triple hunt on the
   minted law — hash the six-row sets of banked depth-6 pairs, scan
   pseudo-depth-6 gaps as third-column candidates (C₃ = C₁ + Δ with the
   square filter), resume `s107_global_ckpt.json` in the same run.
2. CI-wire §7 (three gap theorems) with the kernel at the lane.
3. Route 1 parallel stream: `gate32_row_lattice` + `pair_parity_collapse`
   (STRATEGIST's minting list) — under LAW S1 these are wall-banking only;
   the squeeze's τ-vs-window inequality must fight a 43.5%-dense class at
   10^6, so the kill, if it exists, is trans-ignition-scale, not octave-local.

## FILES

* `SYNTHESIZER.md` (this file) — the two hybrid laws + provenance + receipts.
* `Erdos885K5Depth.lean` — §7 appended: `pair_common_divisor_law`,
  `pair_gap_vacuous`, `pair_gap_floor`, `E885_GAP_GREEN`, six new
  `#print axioms` receipts.
* `synth885.py` + `synth885_output.txt` — SYNTH885 ALL_GREEN (3/3, 3.6 s).
