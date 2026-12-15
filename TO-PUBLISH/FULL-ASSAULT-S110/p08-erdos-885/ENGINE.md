# ENGINE.md — E-08 Consolidated Engine Sweep (FULL-ASSAULT-S110 / p08 / Erdős #885)

Executor: ENGINE-RUNNER (final consolidated computational sweep). All batteries run
sequentially with `python3` (3.12.16) from this directory; fresh outputs captured in
`*_output.txt`; exit codes recorded; no git ops; no local Lean compile.

| battery | checks | verdict | wall |
|---|---|---|---|
| `battery885depth.py` | 8 blocks D1–D8 (44 assert statements) | GREEN — `BATTERY885DEPTH ALL_GREEN: 8/8 tests green, 11.0s` | 11.1 s |
| `doubter_b08.py` | 23 executed checks, 0 FAIL (`FAILS: NONE`) | GREEN — `DOUBTER_VERDICT: GREEN` | 7.9 s |
| `synth885.py` | 4 assert gates across S0/S1/S2B/S2C (3/3 sections GREEN) | GREEN — `SYNTH885 ALL_GREEN` | 3.8 s |
| `engine885_ext.py` | 2 blocks EXT1–EXT2 (4 assert statements) | GREEN — `ENGINE885EXT ALL_GREEN: 2/2 extensions green, 4.9s` | 5.4 s |

**TOTAL CHECKS: 37 top-level check units, backed by 55 assertion statements.**
Exit code 0 on every battery. Zero RED, zero FAIL, zero Traceback anywhere.

## Script fix applied (script, not math)
`doubter_b08.py`, check "admissible columns": domain realigned to the battery D4 domain
`range(1, 20000)` (i.e. C ≤ 19999). The old boundary `C <= 20000` wrongly included
C = 20000 — itself an inhabited column (20000 = 4·5000, τ(5000) = 20) — yielding 14998
against the receipted 14997. With the aligned domain the doubter's own brute census
returns exactly 14997. No mathematics touched; all other 22 checks were already OK.

## Cheap extension (executed, `engine885_ext.py`)
- **EXT1 — one more s₁ slice:** exhaustive second-row slice s₁ = 50000 at C ≤ 1e9,
  every anchor s₀ < 50000, full R(C) row sets, pair/triple/quad intersections:
  anchors≥4col = 3864, distinct columns = 6320, rich (depth ≥ 6) = 27626,
  K_{6,2} pairs (d ≥ 6) = 44, maxP = 7, maxT = 4, triples ≥ 6 = 0, maxQ = 0,
  **K_{6,4} hits = 0** — beyond-band frontier pushed 40000 → 50000; no K_{6,4},
  no 6-row triple; kill-point persists.
- **EXT2 — gap-lattice spot-check:** on the re-derived depth-6 census (C ≤ 60000),
  all 245 column pairs with common rows ≥ 4 (banked 245 reproduced): Δ-law oracle
  0 set mismatches, 0 vacuous Δ, 0 collision-horizon violations (every colliding pair
  past 2√C₁), 0 pseudo-depth cap violations — the gap lattice IS the column lattice.

## Files (14)
ATTACKER.md, DOUBTER.md, STRATEGIST.md, SYNTHESIZER.md, Erdos885K5Depth.lean,
battery885depth.py, battery885depth_output.txt, doubter_b08.py, doubter_b08_output.txt,
synth885.py, synth885_output.txt, engine885_ext.py, engine885_ext_output.txt, ENGINE.md.
