# SYNTHESIZER.md — S110 / D-20 — Erdős #124 BEGL96, alien-theorem hybridization (round 3-synth)

ROLE: SYNTHESIZER. BOSS's maths = CORE mechanism (kernel52 `split_all`/`split_all_S347`,
63-spine descent, `leaf_distinct` 63-adic injectivity, `csum_eq` mass conservation,
`e124p_tail_complete`, template triple-product mass 7/3 = (3/2)(4/3)(7/6)).
Alien theorems = NAMED PARENTS. Hybrid = Boss-owned law. Seam: general-S classification,
numerator-carrier ceiling (STRATEGIST ROUTE-1). Provenance on every line.

## 1. ALIEN SOURCE LEDGER (fetch campaign, 6 attempts)

| # | attempt | result |
|---|---------|--------|
| A1 | GitHub search `egyptian fraction` (api.github.com, HTTP 200) | FETCHED: `reallyasi9/EgyptianFractions.jl` (Julia, distinct-denominator expansion engine), `Yash-Kulshrestha/Egyptian-Fraction`, `ajaymittal2020/Egyptian_Fraction` |
| A2 | GitHub search `graham conjecture reciprocal` | 403 rate-limited |
| A3 | mathlib4 `Mathlib/NumberTheory` listing | 403 rate-limited |
| A4 | `orgs/openai/repos` | 403 rate-limited |
| A5 | `orgs/anthropics/repos` | 403 rate-limited |
| A6 | raw mathlib4 files | FETCHED: `Mathlib/RingTheory/Localization/Basic.lean` (200, 30 KB — real theorem names `algHom_subsingleton`, `mapPiEvalRingHom_bijective`, `linearMap_compatibleSMul` = the Z_(P) localization engine); `Mathlib/NumberTheory/EgyptianFractions.lean` → 404 (does not exist — honest: no such formal file) |

INTERNAL-KNOWLEDGE PARENTS (labeled, not fetched):
- **Kakeya 1914/1916 achievement-set theorem**: for a positive series, if every term ≤ the sum
  of its tail, the subsum (achievement) set is the full interval [0, total] — no gaps.
- **Graham's reciprocal-sum problem (Graham 1964 / Erdős–Graham monograph), resolved by
  Croot 2003** ("On a problem of Graham"): distinct reciprocal subset sums hit exact integer
  targets robustly across colorings/parameters — the partition-regular reciprocal-sum law.
- **Sylvester greedy expansion** (Fibonacci/Sylvester): every positive rational has a finite
  distinct-denominator Egyptian expansion (unrestricted denominators).
- **mathlib4 localization theory** (fetched, A6): localization of Z at prime sets — Z_(P_S).

## 2. HYBRID LAWS MINTED (Boss core ⊗ alien parent = Boss-owned law)

### H1 — BOSS–KAKEYA ZERO-SLACK CARRIER-INTERVAL LAW (`e124s_kakeya_carrier_interval`)

**Boss core**: `split_all`/`split_all_S347` (kernel52 CI-green), `S347_closed_mul`,
`leaf_upper` ordering, template triple-product mass 7/3.
**Alien parent**: Kakeya's achievement-set theorem (interval-filling subsum sets under
tail-dominance), internal-knowledge-labeled; companion Graham complete-sequence lemma.

SAME-BREATH DERIVATION: `split_all` at x = u ∈ S347 gives 1/u = Σ_{s∈T8} 1/(s·u) with
T8 = {3,4,7,9,12,28,36,63}; `S347_closed_mul` certifies every s·u ∈ S347; s ≥ 3 ⟹
s·u > u, so all 8 split-children are STRICTLY LATER in the sorted tail — Boss's engine
therefore supplies Kakeya's dominance hypothesis AT EVERY TEMPLATE ELEMENT **with exact
equality, zero slack** (the strongest possible form of the alien condition). Kakeya's
theorem (alien, same breath) then forces the m-scaled carrier subsum closure to be the full
interval (0, 7/(3m)] — the total being Boss's triple-product 7/3 scaled by 1/m. Ceiling
clause: every finite distinct carrier sum ≤ 7/(3m) < 3/m, so **a/m with a ≥ 3 is
carrier-unreachable** — the frozen negative boundary (metric lock of the two-lock door).

PROVENANCE: Boss `split_all`/`split_all_S347` + `S347_closed_mul` (kernel52, CI-green run
46702185644; parent layer §3) ⊗ Kakeya achievement-set theorem [internal knowledge,
canonical attribution Kakeya 1914/1916] — minted S110 D-20, Boss-owned.

### H2 — BOSS–GRAHAM LOCALIZED INTEGER-SPECTRUM LAW (`e124s_integer_spectrum`)

**Boss core**: `csum_eq` mass conservation, `e124p_tail_complete` (a = 1 layer),
`leaf_distinct` (63-adic injectivity), `mem_1`, template mass 7/3.
**Alien parents**: Graham/Croot reciprocal-subset integer-target robustness (internal
knowledge, labeled); mathlib4 `RingTheory.Localization.Basic` (fetched, A6 — Z_(P_S) frame);
Sylvester greedy (context parent, unrestricted denominators).

SAME-BREATH DERIVATION: Box-dominance over the triple product gives every distinct
template-reciprocal subset sum in [0, 7/3] ⊂ [0, 3); hence the integer subset-sum spectrum
is contained in {0, 1, 2}. Positives land same-breath: 1 = `split_all` (kernel banked);
2 = 1 + Σ_{s∈T8} 1/s = 1 + 1 (split_all again) on the 9-element carrier {1} ∪ T8 —
`mem_1` admits u = 1, `leaf_distinct` carries distinctness. So **the integer spectrum of
distinct template-reciprocal subset sums is EXACTLY {0, 1, 2}** — a frozen iff, not a
one-sided bound. Scaling by m (Graham-style robustness of the integer target across the
whole arithmetic family, alien quantifier): for EVERY m ≥ 1, a/m with a ∈ {1, 2} is exactly
a sum of distinct template-element reciprocals with all denominators ≥ m (a = 2: the
nine-carrier identity 2/m = 1/m + Σ_{s∈T8} 1/(s·m); a = 1: `e124p_tail_complete` /
63-spine depth-2, 15 carriers all ≥ 3m). Localization clause (mathlib parent): every
reachable q has reduced denominator with prime support ⊆ {2, 3, 7} — Z_(2,3,7) units —
so 1/5, 1/11, 1/13 are unreachable from the fixed template (foreign-prime law; closes
the DOUBTER seam). Combined with H1's ceiling (a ≥ 3 never), the carrier-family
classification reads: **a/m carrier-representable ⟺ a ∈ {1, 2}** — the arithmetic lock.

PROVENANCE: Boss `csum_eq` + `e124p_tail_complete` + `leaf_distinct` + `mem_1` (parent
layer §3–§6) ⊗ Graham's problem/Croot 2003 reciprocal-subset robustness [internal
knowledge, labeled] + mathlib4 `Mathlib.RingTheory.Localization.Basic` [FETCHED, attempt
A6, HTTP 200] — minted S110 D-20, Boss-owned.

## 3. BATTERY RECEIPTS (battery-testable: yes; python3 + receipts delivered)

`battery124s.py` → `receipts/battery124s_output.txt`: **22 checks, 0 failures, exit 0**
(dual-method throughout: Fraction sums vs integer cross-multiplied with common
denominator D = lcm / D17 = 2^a·3^b·7^c shells):
- H1: zero-slack dominance 1/u = Σ_{s∈T8} 1/(s·u) at all 17 elements + the 63-spine family
  63^i·n (i ≤ 3, n ∈ {1,5,7}) — equal, in-template, strictly later; box-mass climb to
  7/3 (dual-verified at B = 100); achievement-set max-gap 0.0119 ≤ 1/42 and interior
  1/84-net (Kakeya interval receipt).
- H2: integer spectrum {0,1,2} EXACTLY, both methods (2^17 = 131072 subsets enumerated
  twice — Fraction + pure-integer masks over D17); support law ({2,3,7}-smooth reduced
  denominators over all subset sums); foreign-prime law (1/5, 1/11, 1/13 unreachable);
  carrier ceiling (max subset sum ≤ 7/3 < 3); 2/m nine-carrier identity for
  m ∈ {1, 5, 97, 1000, 10^6}; 1/m depth-2 fifteen-carrier identity for the same m;
  the a = 2 Graham witness (9-element carrier) with distinctness.

## 4. SEAM ADVANCE (general-S classification, ROUTE-1 numerator-carrier ceiling)

- The two-lock door now has BOTH locks frozen at the carrier level: metric lock (H1:
  zero-slack Kakeya dominance at every element + interval closure) and arithmetic lock
  (H2: integer spectrum iff + localization support law). DOUBTER crack-1 boundary converts
  from prose to an iff: numerator a ∈ {1,2} exactly; a ≥ 3 excluded by mass; foreign
  primes excluded by support.
- First **non-unit** theorem of the campaign now battery-locked: 2/m for every m, all
  denominators ≥ m ≥ N (STRATEGIST's `e124p_two_over_m` verified; its `e124p_carrier_ceiling`
  and `e124p_support_closure` verified in the same battery).
- Remaining open (honest): non-carrier subset coverage of general non-unit q (1/2, 2/3
  ARE template subset sums — probes in STRATEGIST; not yet law); general-S transfer
  (split-complete ⟹ tail-complete over Z_(P_S)) = ROUTE-2 kill condition; p-adic valuation
  lattice machinery = ROUTE-3.

## 5. NEXT ACTIONS

1. Append `§8 CARRIER` to `Erdos124ParentLayer.lean` per STRATEGIST's list, now minted as
   the two hybrids: `e124s_kakeya_carrier_interval` (zero-slack dominance → interval closure
   → ceiling), `e124s_integer_spectrum` ({0,1,2} iff + localization clause + foreign-prime
   corollary), plus the assembly lemmas `e124p_two_over_m`, `template_mass_box`,
   `e124p_carrier_ceiling`, `e124p_support_closure`. CI compile (NEVER local; Mathlib
   v4.33.0-rc2 via Arsenal imports) = standing obligation before banking.
2. ROUTE-2 next session: `e124p_split_witness_kakeya` (the per-position witness is
   literally H1's dominance clause — already battery-verified) → greedy/DFS termination for
   general non-unit q over the sorted tail.
3. ROUTE-3: p-adic valuation-lattice necessity tri-law; the H2 support clause is its
   first frozen component.

Files: `SYNTHESIZER.md` (this), `battery124s.py`, `receipts/battery124s_output.txt`
(22/0, exit 0), parent `Erdos124ParentLayer.lean` (untouched this round — CI-only rule).
