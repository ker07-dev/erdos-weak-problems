# ENGINE.md — FULL-ASSAULT-S110 p10 Erdős #306 — consolidated engine sweep

Engine-runner final sweep: every battery `.py` in this directory executed
sequentially with `python3`, exit codes captured, verdicts re-read from the
fresh `_out.txt` receipts. A **check** = one dual-verified witness (exact
Fraction summation || integer-certificate cross-multiplication + distinctness +
semiprime audit), one exact law confirmation, or one exhaustive
sweep-verdict. GREEN = exit 0 + every assertion passed.

| name | checks | verdict | wall |
|---|---|---|---|
| battery_s110_wdrop.py (ATTACKER, THEOREM W) | 560 | GREEN (exit 0; 110 + 260 + 50 cells + 114 family members dual-verified; 18 frontier kills; 806,904 D2 certificate tests → 0 t=2 hits; 6/6 Lean cross-checks PASS) | 11.9 s |
| doubter_b10_wdrop.py (DOUBTER B-10 audit) | 3,078 | GREEN (exit 0; 3000/3000 exact identity checks; 1/337 breach exact; 29/30 spot-kills; 1/35 frontier at own bounds) | 2.7 s |
| frontier_probe_b10.py (DOUBTER deep probe) | 35 | GREEN (exit 0; 20/35 frontier kills exact-verified incl. 661, 797, 1453, 1999; 15 no-kill bounded) | 11.2 s |
| battery_s110_synth.py (SYNTHESIZER, TP-1/TP-2) | 6,478 | GREEN (exit 0; 5,360 internal reps dual-verified; 348 blind-law + 563 base confirmations; 173 D' kills; 31/44 TP-2 kills over a 223,446-pair table; 0 audit failures) | 4.4 s |
| engine_ext_s110.py (ENGINE extension) | 37 | GREEN (exit 0; 2 new frontier kills dual-verified; 35 stage-target exhaustive sweeps) | 30.6 s |

**TOTAL CHECKS: 10,188.** All five batteries exit 0 — GREEN everywhere.
No script fixes were needed (zero failures on the consolidated run).

## Extension: two more frontier primes killed with the W-laws

The attacker battery's 17-open frontier list had 12 primes still open after
all S110 batteries (661, 797, 1453, 1999 fell to the doubter probe; 1459 to
synth TP-2b). `engine_ext_s110.py` swept five deeper stages (p4-linear at
drop pairs < 300–500, c < 6000, p4 ≤ 1e13–1e15; W.alpha residue-class law
Dg | t+1 with u,v < 50000; W.beta with u,v < 12000, both drop orientations;
W-inf 5-window reserve). **W.beta deep killed 2 of the 12 (17-open → 15):**

- **1/1447** = 1/2181 + 1/4341 + 1/453639 + 1/109931851 + 1/218805211
  [window (3, 727, 1447, 151213), drop (1447, 727)]
- **1/1741** = 1/1969 + 1/19151 + 1/74701 + 1/1215589 + 1/11823131
  [window (11, 179, 1741, 6791), drop (1741, 179)]

Each kill dual-method verified: certificate t·A = e4 cross-multiplication +
exact Fraction summation = 1/t + window-prime primality + distinctness.

Remaining open frontier primes after the full sweep (10):
[397, 457, 773, 787, 1213, 1327, 1663, 1753, 1777, 1933] — plus prime 2,
impossible as a Theorem W cell by law W-2 (Lean `no_W_cell_two_odd`).

## File inventory (16 files)

ATTACKER.md, DOUBTER.md, STRATEGIST.md, SYNTHESIZER.md,
Erdos306WDropS110.lean, battery_s110_wdrop.py + _out.txt,
doubter_b10_wdrop.py + _out.txt, frontier_probe_b10.py + _out.txt,
battery_s110_synth.py + _out.txt, engine_ext_s110.py + _out.txt, ENGINE.md.
