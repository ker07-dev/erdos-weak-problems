# A-20 / S110 — Erdős #124 BEGL96 tail completeness — ATTACKER report (p20)

## WHAT WAS ATTACKED

The parent front beyond lane-21's kernel52 (CI-green run 46702185644):
the three round-2 fronts named in the kernel STATUS.md NEXT list —
(1) exclusion-of-omitted-tail / Størmer-side ordered universe,
(2) the iteration/descent engine on split_all_S347,
(3) the BEGL96 completeness quantifier layer.

## KEY MECHANISM (Boss's maths, {3,4,7}-template Arsenal frame)

THE 63-SPINE DESCENT ENGINE: the kernel's 8-way split set is
T = {3,4,7,9,12,28,36,63}; splitting the LARGEST leaf only
(63^i·n → {s·63^i·n : s ∈ T'} ∪ {63^{i+1}·n}, T' = T\{63}) is
COLLISION-FREE (the full symmetric depth-d refinement collides by
commutativity: 3·4·n = 4·3·n = 12·n — the seam that kills naive
iteration). Largest-leaf splitting never collides since every new leaf
is ≥ 3·(split leaf) > all surviving leaves, and the 63-adic valuation
gives injectivity. Result: at depth j, 1/n = sum of 7j+8 DISTINCT
template reciprocals, exact mass conservation at every depth
(csum j = 252·63^j), every leaf ≥ 3n, largest 63^{j+1}·n.

## DELIVERABLES

- `Erdos124ParentLayer.lean` — namespace E124P, 47 theorems + 4 defs,
  zero sorry/admit/native_decide (self-audited; tokens appear only in the
  module docstring). Statements frozen to the informal claims:
  - §2 ORDERED UNIVERSE TO 100: `S347_below100` (60-case exclusion),
    `S347_sorted_hundred` (iff, 17-list), `S347_nonmember_hundred`
    (11,13,24,32,54,72 outside).
  - §3 DESCENT ENGINE: `leaf_div` (per-leaf exact division
    252·63^j·n/(s·63^i·n) = 63^{j-i}·q), `spine_div` (spine leaf = 4),
    `cblock_eq` (block = 248·63^d), `csum_eq` (mass conservation,
    induction), `rhs_carrier`.
  - §4 LEAF LAWS: `leaf_lower`/`leaf_upper` (tail bounds),
    `leaf_distinct` (63-adic injectivity — the distinctness law),
    `pow63_unbounded`.
  - §5 MINTED COMPOSITION LAW: `e124p_spine_ternary` — Arsenal
    ErdosTernary2 digit carriers {0,1,2} composed with template closure
    drive spine carriers 63·3^d (same-breath derivation).
  - §6 FROZEN COMPOSITES: `e124p_deep_split` (8-conjunct: mass,
    per-leaf exactness, spine, bounds, template certification,
    distinctness, for every depth j and every n ≥ 1) and
    `e124p_tail_complete` — THE PARENT CROWN: ∀ N, ∀ m ≥ N, every unit
    fraction 1/m is exactly a sum of distinct template reciprocals ALL
    ≥ N, with unbounded count (7k+8) and unbounded depth (63^k).
  - §7 `e124p_parent_board` (6-conjunct master) + receipt block
    (12 `#print axioms` + `#eval "E124P_PARENT_GREEN"`).
  All banked atom spellings copied from kernel52's CI-green file;
  compile is CI-only (NEVER local), Mathlib pinned v4.33.0-rc2 via
  Arsenal imports, same import block as the kernel.
- `battery124p.py` + `receipts/battery124p_output.txt` — DUAL-METHOD
  battery, 285 checks, 0 failures, exit 0: exact Fractions sum vs
  cross-multiplied integer identity (both = 1/n, both exact divisions),
  dual census enumeration (valuation bounds vs brute scan = same
  17-list), cblock/csum recursion to depth 8, per-leaf quotient table,
  bounds, distinctness, tail-completeness at N = 10^6, unboundedness.
- `receipts/lean_receipt.txt` — this file.

## HONEST SCOPE

- Closed by this lane, 100%: the Størmer-side ordered universe to 100
  (17-element census + nonmember battery); the iteration/descent engine
  (63-spine, collision-free, distinct, exact at every depth, unbounded);
  the BEGL96 completeness quantifier layer AT THE UNIT-FRACTION KERNEL
  level (every 1/m, m ≥ N, exactly representable from the tail beyond N).
- Open residue (NOT claimed): non-unit rationals (every sufficiently
  small q = a/m, not just 1/m) from the tail; the multiplicity-collision
  barrier for the symmetric depth-d refinement (3·4 = 4·3 — handled here
  by largest-leaf descent, but the symmetric tree is a multiset); the
  general BEGL96 classification over arbitrary S beyond the {3,4,7}
  template; Lean-side List/Finset bookkeeping for arbitrary rational
  targets.
- Erdős #124 parent fully closed: NO — advanced one unconditional layer;
  exact boundary marked above.

## VERDICT

Parent front advanced: three named round-2 fronts delivered unconditional
and battery-locked; the descent engine is the completeness engine the
parent resolution needs; seams named for round 3.
