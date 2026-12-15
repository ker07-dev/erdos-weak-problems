# ENGINE.md — ERDŐS #374 CONSOLIDATED ENGINE SWEEP (E-17, FULL ASSAULT S110)

Engine-runner sweep: every battery `.py` in the assault dir executed sequentially with
`python3`, outputs tee'd to `receipts/engine374_run_*.txt`, exit codes captured, wall
clocks measured. All verdicts GREEN; zero math changes.

## Battery table

| # | script | checks | verdict | wall |
|---|--------|--------|---------|------|
| 1 | `battery374_families.py`    | 21 | GREEN — `D3-FAMILIES BATTERY: 21/21 PASS`, exit 0 | 0.02 s |
| 2 | `doubter374_engine.py`      | 20 | GREEN — `DOUBTER ENGINE: ALL_GREEN`, exit 0      | 0.59 s |
| 3 | `battery374_synthesizer.py` | 12 | GREEN — `SYNTHESIZER BATTERY: 12/12 PASS`, exit 0 | 0.80 s |
| 4 | `engine374_extension.py`    |  7 | GREEN — `ENGINE EXTENSION BATTERY: 7/7 PASS`, exit 0 | 0.81 s |

**Total checks: 60 / 60 PASS.** Combined wall: 2.22 s.

Layer map: #1 dual-method D₃/D₄ infinite-family volley (big-int + Legendre rows,
cross-checked against the Kernel 33 banked 38/96-member tables); #2 independent doubter
audit engine N=1000 (direct Legendre masks + position tables; D₂=squares, D₃/D₄ census
equality, floors, family exactness F=3/F=4); #3 synthesizer hybrid laws SSL + PTC
(saturation band at N=1200, Pell chain, exhaustive 5e5 scan, big-int certificates at
m=243 and m=23763, exception censuses E3={9}, E15=∅); #4 the sweep extension below.

## Extension: the NEXT Pell-family member beyond 23763

`engine374_extension.py` — 7 checks, one notch past the synthesizer horizon:

- **EXT1–EXT3**: Pell chain x²−6s²=−2 re-derived to 10 members; exhaustive scan doubled
  5e5 → 1e6 (source set exactly {1, 9, 89, 881, 8721, 86329, **854569**}); reduced
  certificate identity 6(m−1)m = (3sx)² verified for all seven sources (m up to 2.19e12).
- **EXT4**: full Legendre-valuation perfect-square certificate for 3!·(m−2)!·m! at
  **m = 3·881² = 2,328,483** — the 4th D₃ family member, 2,328× beyond the doubter
  census window, 98× beyond the battery's 23763 — every prime valuation even (pure
  parity, no factorials); independent cross-checks of the same method against the
  big-int certificates at m=243 and m=23763 both agree.
- **EXT5**: SSL laws verified at the new member: SSL-1 top-band pinning (81,076 primes in
  (m/2, m], max 2,328,479 ≤ m−2) and SSL-2 odd-band parity rung clean for witness (3, m−2).

One script fix during the sweep (script, not math): EXT4 originally passed n=6 to the
Legendre valuation of the first factor (v_p(6!) instead of v_p(3!)); corrected to
n=3, re-run, GREEN.

## Receipts

Run outputs captured verbatim in `receipts/`:
`engine374_run_battery374_families_output.txt`,
`engine374_run_doubter374_engine_output.txt`,
`engine374_run_battery374_synthesizer_output.txt`,
`engine374_run_extension_output.txt`.

## Verdict

ERDŐS #374 assault package: 60/60 checks GREEN across 4 batteries, independent engines
concurring (big-int factorial arithmetic ≡ Legendre parity rows ≡ position-table
classification), infinite families certified, next Pell member 2,328,483 banked.
