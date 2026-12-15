# ENGINE.md — E-05 consolidated engine sweep, Erdős #708 (FULL-ASSAULT S110)

Executor: ENGINE-RUNNER. Every battery `.py` in this directory was run
sequentially with `python3`; exit codes captured; receipts overwritten in
place (`*_out.txt`). No Lean compilation, no git ops, math untouched.

## Battery table

| # | script | checks | verdict | wall |
|---|--------|-------:|---------|-----:|
| 1 | battery708_period_a05r.py | 47 (A15+B8+C3+D10+E8+F3) | ALL GREEN | 79.7 s |
| 2 | doubter708_b05.py | 62 (D1..D8) | ALL GREEN | 6.9 s |
| 3 | strategist_calib.py | 147 rows swept (n=8..150 + 200/500/1000/2000), 0 fails | ALL GREEN | 10.1 s |
| 4 | battery708_synth_d05.py | 8 law verdicts (K1,K2,K3,C1..C5) | ALL GREEN | 4.9 s |
| 5 | ext_engine708_e05.py (E-05 extension, new) | 5 (size, cert@t/t+L/t+2L, DP triple, witness) | ALL GREEN | 241.1 s |

**TOTAL: 269 documented check verdicts, 0 RED.** Exit codes: 0/0/0/0/0.

## What the layers verified

1. **A-05r (periodicity layer)** — triple method on 15 obstruction rows
   (n=8..2000): structural certificate recomputed at t, t+L, t+2L
   (L = 2^(e2+1) p^(ep+1) q^(eq+1)); periodic DP oracle minB = n+1 along
   the whole period; exact witness division for n<=50. Frozen Lean
   constants (L8/L9, witness lists, 114050/88128 transports) re-derived.
2. **B-05 (doubter)** — fully independent re-audit: own factorizer, own CRT,
   exhaustive brute-force minB (no cover of size n), second DP oracle,
   certificate non-translation-invariance, minimal transporting exponents
   divide L8.
3. **strategist_calib.py** — first-hit (clone,shift,r,c) certificate sweep:
   147/147 rows certified with gap ≥ 1, stretch table over shared
   certificates, good-c density stats on front rows.
4. **D-05 (synthesizer)** — hybrid law battery: Legendre/Kummer carry laws
   (K1–K3), Boss certificate rows, kumCarryGap708 closed form == direct,
   2-adic clopen class law, Diaconis–Fulman tail pin, Ford floor-count
   transport over the frozen kernel rows (k=0,1,2 identical).

## E-05 extension (new)

`ext_engine708_e05.py` adds the **n=16 row** — the first row beyond the
A-05 DP band — through the same triple method: first-hit parameters
(clone-7/shift-5, r=3, c=12) transported from the strategist sweep;
M=50, |A|=16, axes {2,3,5,7}-closure; CRT t=10346252;
kernel period L = 2^13·7^9·5^13 = 403536070000000000000.
Results: certificate GREEN at t, t+L, t+2L; DP minB = 17/17/17 at
t/t+L/t+2L; witness at t+L of length 17 with exact division
prod(B) % prod(A) == 0. **EXT708_E05_ALL_GREEN.**

## Directory inventory (files: md docs, batteries, receipts, Lean stub)

Receipts: battery708_period_a05r_out.txt, doubter708_b05_out.txt,
strategist_calib_out.txt, battery708_synth_d05_out.txt,
ext_engine708_e05_out.txt.
