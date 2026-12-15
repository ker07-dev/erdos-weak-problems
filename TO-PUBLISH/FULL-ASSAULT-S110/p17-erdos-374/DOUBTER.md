# FULL ASSAULT S110 — p17 — ERDŐS #374 DOUBTER REPORT (B-17, adversarial audit)

**Target audited.** WAVE-1 attack on Erdős #374 (`p17-erdos-374/`): the
D₃/D₄ infinite-family layer (7 D₃ channels u ∈ {2,5,6,7,30,35,70}, 2 D₄
channels 3s²/15s²), the tail-absorption law, the growth floors, the Lean
kernel `Erdos374_D3_Families.lean` (21 theorems/defs), the dual-method
battery (21 checks), the receipts.

## VERDICT

**RED on arrival → repaired in-place → GREEN after repair.**

Exactly one crack, in the informal/doc layer (no Lean theorem, no battery
check, no identity was wrong). Everything else survived a fully
independent re-derivation.

## THE CRACK (exact)

**Theorem K, D₄ half — the "likewise" derivation is FALSE.**
ATTACKER.md Theorem K derived `|D₄ ∩ [1,n]| ≥ ⌊√(n/3)⌋ − 1` "likewise"
from the 3s² channel ("every s ≥ 2 with 3s² ≤ n yields a distinct D₄
member"). That is false at `s = 9`: `243 = 3·9²` has `F = 3` exactly
(243 is a member of the kernel's own 38-member D₃ table), so
`243 ∉ D₄` — F is single-valued. The volley contradicted itself: the
cross-fire section explicitly says "243 = 3·9² is D₃ (F = 3)" while
Theorem K silently counts it as a D₄ member. Root cause: D₄-family
exactness `F(3s²) = 4` needs not only the k=2-exclusion (Erdős–Selfridge:
3s² is never a square) but ALSO the **k=3-exclusion** (no pair a < b < m
with a!·b!·3s² a square) — which the volley's honest scope never names for
the D₄ side and which fails exactly at 243. The same overclaim sat in the
Lean `d4_growth_floor` **docstring** ("a distinct D₄ member 3s² ∈ [1,n] —
hence |D₄∩[1,n]| ≥ ⌊√(n/3)⌋ − 1"); the Lean **theorem statement** was
always witness-side (`F(3s²) ≤ 4`) and was never cracked.

Independent engine quantification (N = 1000): 3s² exactness exceptions =
**{(9, 243, F=3)} only**; 15s² channel: **zero** exceptions (15, 60, 135,
240, 375, 540, 735, 960 all F = 4 exactly).

## INDEPENDENT RE-RUN (all clean)

- Battery re-run: **21/21 PASS, exit 0, 19 ms, output byte-identical** to
  `receipts/battery374_families_output.txt`.
- sha256 pre-audit `7b088997…d55c01` matched on BOTH copies (volley +
  repo `erdos-weak-problems/problem374-factorial-square/`) — sync claim TRUE.
- Smuggle scan (`sorry|admit|native_decide|unsafe|implemented_by|axiom`):
  zero hits; theorem census 21; 16 `#print axioms` lines present.
  Arsenal bridge symbols exist (`ErdosTernary2.isTernaryDigit`,
  `carryAtPos_bound`, `CardinalWorldsV2.v2r_ternary_scaling`).
- Lean never compiled locally (campaign law); statement fidelity: every Lean
  family theorem is the witness-side `∃ b r, a < b ∧ b < m ∧ a!·b!·m! = r²`
  form — faithful to Kernel 33's definition of F/D₃ (level sets of minimal
  k), and honestly labeled "witness side" in the headers.

## CRACK HUNT — independent engine (`doubter374_engine.py`, zero shared code)

Masks by direct per-m Legendre parity (battery used incremental
sigma-XOR); classification by position tables + binary search (battery used
O(m²) scans); validated against big-integer factorial arithmetic on 400
random triples. Results, all PASS:

1. **Tail-absorption law** — `(m−1)!·m! = m·((m−1)!)²` verified big-int to
   m = 2000; Theorem H instances (a!·(m−1)!·m! = (r·(m−1)!)²) certified
   big-int for **all 69 D₃ + all 24 D₄ family members ≤ 1000**.
2. **Squarefree-multiple family law** — all nine prefix identities
   a!·u = c² re-verified; `2!·3!·3s² = (6s)²`, `2!·5!·15s² = (60s)²`
   for all s ∈ [1,50]; headline `2!·(2s²−1)!·(2s²)! = (2s·(2s²−1)!)²`
   for all s ∈ [2,30].
3. **Kernel table reproduction (the strong check)** — my independent census
   reproduces the kernel's D₃ table (38/38, exact set equality ≤ 250) and
   D₄ table (96/96, exact set equality ≤ 250); D₂ ∩ [2,1000] = squares
   exactly; every prime ≤ 1000 has F ≥ 5 (prime-exclusion shape).
4. **Family exactness ≤ 1000** — all 69 seven-channel members have
   **F = 3 exactly** (69 = 21+13+12+10+5+5+3 across u = 2,5,6,7,30,35,70,
   pairwise disjoint). The D₃ growth floor holds for **every** n ∈ [8,1000]
   (not samples): |D₃∩[1,500]| = 59, |D₃∩[1,1000]| = 84 (floor needs 21).
5. **D₄ floors** — |D₄∩[1,500]| = 203, |D₄∩[1,1000]| = 427; the floor
   inequality |D₄∩[1,n]| ≥ ⌊√(n/3)⌋ − 1 holds for every n ∈ [3,1000] —
   the INEQUALITY is true on the window; only the volley's derivation of it
   was broken (the crack above).
6. Count arithmetic `#{s ≥ 2 : us² ≤ n} = ⌊√(n/u)⌋ − 1` exhaustive for ALL
   n ∈ [8,2000] (battery sampled 7 points); asymptotic constant
   Σ 1/√u = 2.4117 ✓ "≈ 2.41√n".
7. Spot certificates incl. `6!·7!·10! = (10!)²` (the unexplained kernel
   member 10); the 7 non-family kernel D₃ members all F = 3 in my engine.

## REPAIRS APPLIED (B-17, docstring/informal layer only — no theorem touched)

1. `ATTACKER.md` Theorem K: the "likewise" D₄-floor derivation replaced by
   the true statement — 3s²-channel invalid at s = 9 (243 ∈ D₃); floor is
   doubter-census-verified for every n ≤ 1000, census-derived for every
   n ≤ 28811 = 3·98² − 1 from the kernel's 96 members alone (96 ≥
   ⌊√(n/3)⌋ − 1), open beyond (needs k=3-exclusion for 3s²).
2. `ATTACKER.md` honest scope: added the D₄-side k=3-exclusion caveat
   (exception 243), and re-labeled the D₃ floors as exactness-conditional
   (modulo the corpus-known Erdős–Selfridge D₂ = {n²} law), not
   witness-side unconditional.
3. `Erdos374_D3_Families.lean` (two docstrings only): header item 4 and the
   `d4_growth_floor` docstring now carry the 243 exception and the
   witness-side labeling. Comment-only — zero compile risk; repo copy
   re-synced; new sha `921de023…5c44f7` on both copies;
   `receipts/receipts374_families.txt` regenerated with the new sha,
   scans, census, and the doubter-pass block. Battery re-run after repair:
   21/21 PASS, output identical.

## HARDENING NOTES (next fronts)

- Bank the D₄ k=3-exclusion as its own named front: `F(3s²) = 4` for all
  s ≠ 3k-excepted — one exception (243) ≤ 1000; a valuation-structure proof
  would upgrade the D₄ floor from census-scoped to unconditional.
- The D₅/D₆ cascade (`sf(a!·b!·c!)·s²` channels) will inherit the same
  trap: a k=4-exclusion is needed for D₅ exactness — scope it BEFORE
  stating floors.
- Engine extension: F-classification to N = 10⁴ (k=4 via pair-XOR hash,
  k=5 via triple-XOR) would widen the exactness window cheaply.
- Watch the D₂-exclusion dependence: every exactness claim routes through
  Erdős–Selfridge (corpus-known); keep it named in every honest scope.
- Receipt hygiene: ATTACKER said "15 main results" while the file has 16
  `#print axioms` lines — cosmetic, now moot in the regenerated receipt.

## FILES

- `doubter374_engine.py` — the independent audit engine (ALL_GREEN, 0.4 s).
- `DOUBTER.md` — this report.
- `ATTACKER.md`, `Erdos374_D3_Families.lean`,
  `receipts/receipts374_families.txt` — repaired as above; repo copy
  re-synced.
- `battery374_families.py`, `receipts/battery374_families_output.txt` —
  untouched, re-verified GREEN.
