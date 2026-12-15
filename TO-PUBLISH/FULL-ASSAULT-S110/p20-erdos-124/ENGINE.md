# ENGINE.md — S110 / E-20 — Erdős #124 CONSOLIDATED ENGINE SWEEP (final)

ROLE: ENGINE-RUNNER. Sequential execution of every battery .py in the assault dir,
python3, outputs captured to `receipts/`, exit codes recorded. Zero script fixes
required — both batteries GREEN on first fire. One cheap extension executed
(tail-completeness at one more m AND one more spine depth), also GREEN.

## 1. BATTERY RUN TABLE (consolidated sweep, 2025-12-15)

| name            | checks | verdict | wall   | exit |
|-----------------|--------|---------|--------|------|
| battery124p.py  | 285    | GREEN   | 0.03 s | 0    |
| battery124s.py  | 22     | GREEN   | 1.28 s | 0    |
| engine124x (extension, inline) | 2 | GREEN | 0.02 s | 0    |

TOTAL CHECKS: **309** (307 battery + 2 extension). FAILURES: **0**.

Coverage recap of the GREEN mass:
- `battery124p.py` — parent layer, dual-method (Fraction ⊗ integer cross-multiplied
  with exact divisions, methods locked in agreement): <100 census (dual enumeration,
  17-list), quotient table s·q = 252, cblock/csum mass conservation 252·63^j,
  deep-split for j ∈ [0,5) × n ∈ {1,5,7,63,252} (leaf count 7j+8, pairwise distinct,
  min leaf 3n, max leaf 63^(j+1)·n, per-leaf quotient 63^(j-i)·(252/s), spine term 4),
  tail-completeness quantifier layer N = 10^6, unboundedness laws (7k+8, 63-powers,
  ternary carriers).
- `battery124s.py` — SYNTHESIZER hybrids: H1 Boss–Kakeya zero-slack carrier-interval
  law (1/u = Σ_{s∈T8} 1/(su) with equality at all 17-list + 63-spine targets,
  box-mass climb toward 7/3 monotone + dual integer identity, achievement-set gap
  ≤ 1/42 and interior 1/84-net); H2 Boss–Graham localized integer-spectrum law
  (subset-sum integer spectrum = {0,1,2} by BOTH Fraction and pure-integer D17
  enumeration over all 2^17 masks, {2,3,7}-smooth denominators, foreign primes 5/11/13
  unreachable, carrier ceiling ≤ 7/3 < 3, 2/m nine-carrier identity for m ∈ {1,5,97,
  10^3,10^6}, 1/m depth-2 15-carrier spine, 9-element Graham witness 1 + Σ 1/s = 2).

## 2. CHEAP EXTENSION (tail-completeness pushed one m + one spine depth)

Parent battery §5 stopped at (N, m, j) = (10^6, 10^6, 3). Extension executed both
cheap increments (receipt: `receipts/engine124x_output.txt`):

```
PASS tail-complete EXT m=5e6 j=3: leaves>=N, 1/m exact, count 29
PASS tail-complete EXT m=1e6 j=4 (one more spine depth): leaves>=N, 1/m exact, count 36
```

- One more m: m = 5·10^6, j = 3, N = 10^6 — all 29 = 7j+8 leaves ≥ N,
  Σ 1/leaf = 1/m exactly (Fraction-exact).
- One more spine depth: j = 4, m = 10^6, N = 10^6 — all 36 = 7j+8 leaves ≥ N,
  Σ 1/leaf = 1/m exactly. The 63-spine descent law `e124p_tail_complete` holds one
  level deeper than the battery froze it.

## 3. FILE CENSUS (post-sweep)

Top level (8): ATTACKER.md, DOUBTER.md, STRATEGIST.md, SYNTHESIZER.md,
Erdos124ParentLayer.lean, battery124p.py, battery124s.py, ENGINE.md.
Receipts (4): battery124p_output.txt, battery124s_output.txt,
engine124x_output.txt, lean_receipt.txt.

TOTAL FILES: **12** (8 top-level + 4 receipts).

## 4. VERDICT

Every battery GREEN on first fire, dual-method locks intact, zero failures across
309 checks, tail-completeness extended one m and one spine depth without decay.
Erdős #124 assault sweep: CONSOLIDATED GREEN.
