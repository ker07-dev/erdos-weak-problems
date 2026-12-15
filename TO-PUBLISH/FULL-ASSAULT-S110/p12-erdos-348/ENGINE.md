# ENGINE.md — E-12 ERDŐS #348 CONSOLIDATED ENGINE SWEEP (FULL ASSAULT S110)

Engine-runner final sweep: every battery `.py` executed sequentially with
`python3` (3.12.16), exit codes captured, all GREEN. No script fixes were
required — zero failures on first run across the entire sweep.

| battery | checks | verdict | wall |
|---|---|---|---|
| battery348parent.py | 9,589 (U 900 / R 8,562, max c=12 / C 121 / S 6) | PASS (exit 0) | 49.0 s |
| battery348hybrid.py | 62,924 (T1 13,207 + cap 9,207 / T2 20,510 / T3 12,000 / T4 8,000) | PASS (exit 0) | 34.1 s |
| doubter348_brute.py | 5,491,141 (exhaustive prefix universe; all 2^L masks J<=5; J=4 all masks; J=5 per-cardinality c<=5) | PASS (exit 0, FAILS: 0) | 2.1 s |
| ext348masks.py (extension) | 383,097 (EXT-A 153,402 / EXT-B 229,695) | PASS (exit 0) | 2.6 s |

**TOTAL CHECKS: 5,946,751** (extension's EXT-C figure of 5,491,141 is an exact
loop-structure *recount* of doubter348_brute.py's check count, not a new check
pool, and is excluded from the total to avoid double counting).

## Receipts
- `receipts348parent.txt` — dual-method (engine mirror + forward set DP) parent
  layer laws: universal prefix law (U), unbounded graded redundancy (R),
  omega-completeness (C), r1 seed regression (S).
- `receipts348hybrid.txt` — hybrid seam laws: H1 prefix-deletion counting
  kill, H2 cover entropy floor, deletion-budget entropy cap, gap-hole.
- `receipts348ext.txt` — this sweep's fresh extension.
- doubter348_brute.py prints its receipt to stdout (FAILS: 0); source at
  `/home/z/doubter348_brute.py`.

## Extension (fresh, this sweep)
`ext348masks.py` — deletion-mask survival at LARGER J than any prior battery:
- **EXT-A** (exhaustive): J=6 (L=27), every deletion mask of cardinality
  c=0..4 — all 20,854 masks — survivor keeps every n in [c,6] both as a
  surviving TERM and as a bitset-DP subset sum; sum+1 tail unreachable.
  Doubter's exhaustive coverage stopped at J=5; parent's random sampling at
  J<=22, c<=12.
- **EXT-B** (large-J): J=25 (L=350) and J=30 (L=495), random masks with
  deletion counts c up to 22, bitset coverage + term survival + tail law;
  at J=25 the bitset DP is cross-checked against an independent forward set
  DP over the full sum range (dual-method agreement, 0 mismatches).
- **EXT-C**: exact recount of doubter348_brute.py's performed check count
  (5,491,141) by mirroring its loop structure — feeding the total above.

## Verdict
ENGINE SWEEP: **ALL GREEN — 4/4 batteries, 5,946,751 checks, 0 failures.**
Erdős #348 assault stands: parent layer (wG witness laws U/R/C/S) and hybrid
seam (H1/H2/budget/gap-hole) verified by mutually independent methods with
exhaustive deletion-mask coverage now extended to J=6 exhaustive plus J=30
random, c<=22.
