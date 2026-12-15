# ENGINE.md — E-09 CONSOLIDATED ENGINE SWEEP (FULL-ASSAULT-S110 / p09-erdos-289)

Engine-runner round, Erdős #289 (k=2 equal-tower seam). Every battery `.py` in
the assault dir executed sequentially with `python3` (exact big-int /
`Fraction` arithmetic, no Lean compile, no git). Receipts: `engine_*.out`.

## SWEEP TABLE

| battery | checks | verdict | wall |
|---|---|---|---|
| `battery289seam.py` | 312,918 | ALL GREEN (0 fail; exit 0) | 1.9 s |
| `doubter289.py` | 3,273,487 | DOUBTER ALL GREEN (0 fail; exit 0) | 1.8 s |
| `battery289hybrid.py` | 158,290 | ALL GREEN (0 fails; exit 0) | 1.3 s |
| `strategist289_probe.py` (engine-fixed) | 2,003 (2,000 synthetic + 3 census gates) | NO-DYADIC-WINDOW (exit 0) | <1 s |
| `engine289_extension.py` (NEW) | 516,987 | ALL GREEN (0 fail; exit 0) | 1.2 s |

**TOTAL: 4,263,685 checks, 0 failures, 0 non-zero exits, ~6.6 s wall.**

Key receipts reproduced exactly: twins 72,960 / at-crest 6,933 (cap 60);
kill spectrum {3:233, 5:691, 7:825, 11:1262, 13:845, 17:962, 19:771, 23:534,
29:681, 31:126, 37:2, 41:1}; hybrid paving 28,441/28,441 certified, dyadic
class EMPTY; 3 residual hole-matched pairs, 0 witnesses anywhere.

## ENGINE FIXES (script-level, zero math change)

1. `strategist289_probe.py` Part A summed `[a+1, c]` (shifted indexing — its
   6 prior "survivors" were singleton windows; SYNTHESIZER §2 had already
   diagnosed this). Fixed to sum the actual window `[a, c]`
   (`s = Fraction(1, a)`); re-run: a≥2 dyadic class = **0**, a=1 reference =
   `[1,2]` (σ = 3/2) — now CONSISTENT with `battery289hybrid` Part A (class
   EMPTY) and STRATEGIST's receipt. Added hard exit code + checks line.
2. `battery289hybrid.py`: verdict-string typo `BATTERY289HYBRIB` →
   `BATTERY289HYBRID` (cosmetic; re-run identical, 158,290/0).

## THE EXTENSION (`engine289_extension.py`, new ground past the bank)

- **X1 — twin census cap 60 → 70** (a∈[2,70], |W|≥2): 2,346 windows;
  **91,580 twin (equal-tower) pairs**; classification under/at/over-crest
  **73,629 / 8,972 / 8,979**; at-crest class 100% killed by mod-m screens,
  spectrum {3:315, 5:969, 7:1166, 11:1566, 13:1061, 17:1099, 19:822, 23:828,
  29:900, 31:215, 37:30, 41:1} (all kills ≤ 41, backup band 127–541 unused);
  **0 witnesses**; collision identity holds on the 440-pair non-twin sample.
- **X2 — dyadic class emptiness re-verified at cap 250** (banked cap 240):
  30,876 windows scanned, **0 dyadic members** (a≥2, |W|≥2); a=1 reference
  class exactly `{[1,2]}`. Class EMPTY confirmed on new ground.

Both extension verdicts: ALL GREEN, exit 0. The seam laws and the extinction
paving law hold beyond every banked cap.

## FILES

20 files in the assault dir: 13 banked artifacts + `engine289_extension.py`
+ 5 engine receipts (`engine_battery289seam.out`, `engine_doubter289.out`,
`engine_battery289hybrid.out`, `engine_strategist289_probe.out`,
`engine_engine289_extension.out`) + this `ENGINE.md`.
