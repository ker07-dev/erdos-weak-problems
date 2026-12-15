# ENGINE.md — FULL-ASSAULT-S110 / E-13 consolidated engine sweep — Erdős #282

Engine-runner final sweep: every battery `.py` in this directory executed
sequentially with `python3`, outputs captured, exit codes verified. All GREEN.
No math was modified; no script needed repair.

| battery | scope | checks | verdict | wall |
|---|---|---|---|---|
| battery282_S110.py | census q odd 3..41, 420 runs, dual-method (raw vs Fraction), 12 laws at every step | 11,830 | GREEN (exit 0; 0 anomalies; 420/420 terminated) | 0.04 s |
| doubter282_B13.py | independent census q odd 3..201 (10,100 runs), 20,000-state fuzz, L7 exhaustive two-3 sweep q≤1499 (187,250 states), algebraic exclusion sweep q≤9999 (8,330,000 pairs), crafted 1-phase starts, spot large q | 8,958,065 | GREEN (exit 0; 0 anomalies; all laws hold at every step) | 3.46 s |
| synth282_S110.py | H1 pin law (1,003 expansions × walk + sum) and H2 phantom ledger (1,756 steps × 6 asserts) over the full 420-band | 12,962 | GREEN (exit 0; 0 anomalies; H1+H2 confirmed) | 21.89 s |
| ext282_S110.py (E-13 extension) | band stretch q odd 43..61 (510 runs) + ledger deep fuzz (5,000 random runs, 51,440 ledger steps) | 326,137 | GREEN (exit 0; 0 anomalies; 510/510 terminated) | 178.3 s |

**Total checks: 9,308,994** (sum of per-assertion, per-run, and per-sweep-state
verifications across the four scripts).

## Extension (cheap, E-13)

`ext282_S110.py` + `ext_receipts282_S110.txt`:

1. **Odd-q census band stretch** — q odd 43..61, all 1 ≤ p < q (510 runs past
   the certified 3..41 band): every S110 law (L1, L2, L2′odd/even, L3, L3′, L3″,
   L5, L7, L8, L9, L10) verified at every step, termination asserted, raw-vs-
   Fraction dual method 510/510 identical. Deepest stretch trajectory: 12 steps
   at 2/43. Law counts: L1=L2=L8=L9=2471, L2o=1363, L2e=1108, L3=L3i=1454,
   L3f=197, L5=0, L7=507, L10=510.
2. **Ledger-law deep fuzz** — 5,000 random greedy runs (odd q ≤ 2·10⁶, reduced
   pairs): 51,440 steps, each carrying the full S110 law suite plus the H2
   phantom-parity ledger (divisibility, exact identity p₀·Lⱼ − q₀·Aⱼ = pⱼ·Gⱼ,
   Gⱼ odd, Aⱼ ≡ j mod 2, global parity pⱼ ≡ p₀+j mod 2) — 257,220 ledger
   assertions. All PASS; all runs terminated.

## Files (14)

ATTACKER.md, DOUBTER.md, STRATEGIST.md, SYNTHESIZER.md,
TerminationLayer282.lean, battery282_S110.py, doubter282_B13.py,
synth282_S110.py, ext282_S110.py, receipts282_S110.txt,
doubter_receipts282_B13.txt, L7_receipts282_S110.txt,
synth_receipts282_S110.txt, ext_receipts282_S110.txt.

**SWEEP VERDICT: 4/4 batteries GREEN, 9,308,994 checks, 0 anomalies, 0 exit failures.**
