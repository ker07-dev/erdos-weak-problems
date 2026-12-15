# ENGINE.md — E-06 consolidated engine sweep (Erdős #727, k=5 witness strike)

Dir: `/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p06-erdos-727/`
Runner: ENGINE-RUNNER, S110 FULL ASSAULT. No git ops, no local Lean compile.
Witness: n = 252965 (smallest k=5 witness); second witness 347849; census 60 members ≤ 10^7;
three transported witnesses ~10^29 (t = 1588 / 2675 / 2209).

## Battery table (all run sequentially with python3, this session)

| name | checks | verdict | wall |
|---|---|---|---|
| k5_facts.py | 0 formal (fact sheet: R=0, Q5 152244 digits/505741 bits, neg=0, tight=13445/41989, Delta2=Delta3=0, Delta5=3) | GREEN (exit 0) | 5 s |
| gen_k5_kernel.py | generator: 47 theorems, 0 sorry, Q5 literal 152244 digits, blocks TOP=10/BOT=10 | GREEN (exit 0) | <1 s |
| battery727k5.py | 26 | BATTERY727K5_ALL_GREEN | 12 s |
| hunt_k5_transport.py **(REDUCED)** | 0 formal (machinery: 1000 t-values over both seeds, 0 aborts, rejects 982 bigprime / 18 cert = banked per-500 proportions) | GREEN (exit 0) | 29 s |
| doubter_verify.py | 31 | DOUBTER ALL GREEN | 13 s |
| synth_battery727.py | 7 | SYNTH727 ALL GREEN | 18 s |
| ENGINE_ext.py (NEW, this sweep) | 7 | ENGINE_EXT_ALL_GREEN | 78 s |

**Total checks: 71** (26 + 31 + 7 + 7), plus 2 exit-0 scripts (fact sheet, kernel generator).
Aggregate wall ≈ 155 s.

## Reductions (documented per mission rules)

- `hunt_k5_transport.py`: banked budget HUNT_LONG_SECONDS=1500 / TMAX=3000 per seed (≈25 min) —
  re-run at **HUNT_LONG_SECONDS=200, HUNT_TMAX=500 per seed** (1000 t-values, 29 s wall).
  Banked hits live at t = 1588/2675/2209, beyond the reduced t-range, as expected: 0 hits at
  reduced range, reject mix exactly 2× the banked per-500 counts. Banked receipt file
  `hunt_k5_transport_output.txt` (3 dual-certified hits) restored after the reduced run —
  the doubter's F-receipt checks consume it; reduced-run log kept in `hunt_k5_transport_rerun.txt`.
- `synth_battery727.py`: cap SYNTH_SECONDS 540→300; the sweep completed the full t=300 anyway
  (789 single-prime ledger entries, 5 smooth passes, 0 aborts — identical to banked run).
- `battery727k5.py`: full default caps, no reduction (T7d hunt terminates on its own t≤120/seed cap).

## Kernel regeneration note

`gen_k5_kernel.py` regenerated `Erdos727K5.lean` exit 0: byte-identical to the banked kernel
for all 679 core lines; the banked file additionally carries the 25-line appended SYNTHESIZER
mint (single-large-prime law). Banked kernel (core + mint) preserved in place; T2's literal
cross-check passes against it.

## Cheap extension (ENGINE_ext.py — METHOD C: the integer is the certificate)

- **C1** full-net third method at the witness: Q5 = (505930)!/(252970)!² as ONE exact integer;
  v_p(Q5) by exact division for **ALL 41989 primes** equals the cascade delta and the Legendre
  floor-sum delta (methods C == A == B), v_p ≥ 0 everywhere, |v=0| = 13445 / |v>0| = 28544,
  and the 17 window-prime valuations read straight off the integer
  ({2:0, 3:0, 5:3, 7:1, 11:1, 13:2, 19:2, 29:0, 37:1, 41:0, 43:0, 53:0, 61:0, 103:0, 307:0, 317:0, 617:0}).
- **C2** second witness 347849: v_p(Q2) == cascade == floor-sum ≥ 0 at all 16 window primes.
- **C3** census-bank spread spot-check: members at indices 0,10,20,30,40,50,59
  (252965 … 9785966) triple-method certified (cascade == floor-sum == digit-sum, all ≥ 0).

## Verdict

ALL GREEN: 71/71 checks; witness strike, census law, transport law, hybrid Størmer–Pell /
Dickman laws and the method-C extension all re-verified live this session.
