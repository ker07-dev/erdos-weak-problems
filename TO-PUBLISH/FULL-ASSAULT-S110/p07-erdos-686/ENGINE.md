# ENGINE.md — S110 / E-07 consolidated engine sweep, p07 (Erdős #686)

Round FULL-ASSAULT-S110, engine-runner final sweep. Every battery `.py` in the
assault dir executed sequentially with `python3` (3.12.16); exit codes and
markers captured to `*_output.txt`. No failures anywhere; no math changed.

## Battery table

| name              | checks (named verdicts) | verdict                  | wall  |
|-------------------|-------------------------|--------------------------|-------|
| battery686ak.py   | 28                      | BATTERY686AK_ALL_GREEN   | 1.1 s |
| doubter686ak.py   | 22                      | DOUBTER686AK_ALL_GREEN   | 0.9 s |
| battery686syn.py   | 16                      | BATTERY686SYN_ALL_GREEN  | 0.9 s |
| engine686ext.py   |  4                      | ENGINE686EXT_ALL_GREEN   | 1.9 s |

**TOTAL: 70 checks, 70 green, 0 red.** All exit codes 0. Beyond the named
verdicts the sweep enumerates ~1.17M raw cells: the k=5 square census bands
(360,000 cells t,n<=600 in the attacker battery; 810,000 cells t,n<=900 in the
extension; plus the doubter's independent m-enumeration of the same band), the
all-k all-n law grids (234+234+198+70 dual cells), the split-identity grids
(1024 + 614 nodes), the c-family (64+126 cells), and the syn combined lattice
(12,179 cells, collapse x2435.8, 0 witnesses).

## Theorems held green

- **All-k all-n law** (product form m = n + P_k(n) and lcm form m = n +
  lcm(n+1..n+k)): every k, n, c tested yields a genuine k-witness, N >= 2^k,
  dual-method (construction || direct replay) everywhere.
- **Power ladder** k=2^a, a=1..6: Lambda_a table, closed recurrence, Lean
  literals N8 (22 digits) and N16 (99 digits) byte-verified.
- **Doubter correction stands**: true first n=1 witnesses are (6,77),(8,429),
  (9,1430),(10,4862); the ladder rungs (61,1)/(421,1)/(841,1)/(2521,1) are
  genuine but NOT first.
- **Composition law**: split identity P_{a+b}(x)=P_a(x)P_b(x+a) on all grids;
  the k=8 tower three ways; composed k=4 receipts (241,1)/(47,2)/(74,18).
- **Hybrid laws (syn)**: ES'75 kernel nontriviality, H1 bridge on every known
  square witness, Weil receipt |S_p| <= 4sqrt(p), genus-2 disc sieve with
  positive controls, combined lattice: 0 k=5 square witnesses.
- **No k=5 square witness exists** in any scanned band (attacker, doubter,
  syn, extension) — consistent with the Pell-ratio obstruction lane.

## Extension (this sweep)

1. **E1 — k=5 square census band extended** from t<=600, n<=600 to
   **t<=900, n<=900**: root-matched exhaustive t-enumeration, 810,000 cells,
   **0 witnesses**.
2. **E2 — one more composition instance**: the composed **k=6** witness at
   (2521,1), N6 = 1060501 * 318655 * 151981 = 51359539070583055, verified
   three ways (direct quotient || triple split replay P_6(x)=P_2(x)P_2(x+2)
   P_2(x+4) || the three k=2 runs), sizes N6 >= 2^6, m >= 1+6. Plus the
   triple-split identity on 9 fresh nodes.
3. **E3 — non-squareness band extended**: product-form construction
   N(k,1) non-square for **k=49..60** (extends T1b's k=2..48 by 12 values).

## Files (15)

ATTACKER.md, DOUBTER.md, STRATEGIST.md, SYNTHESIZER.md, Erdos686Syn.lean,
Erdos686AllK.lean, battery686ak.py, doubter686ak.py, battery686syn.py,
battery686ak_output.txt, doubter686ak_output.txt, battery686syn_output.txt,
engine686ext.py, engine686ext_output.txt, ENGINE.md.
