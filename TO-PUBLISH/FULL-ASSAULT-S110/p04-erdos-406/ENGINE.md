# ENGINE.md — E-04 consolidated sweep, Erdős #406 (FULL-ASSAULT-S110 / p04-erdos-406)

Engine-runner final consolidated computational sweep. Every battery executed
sequentially with `python3`, exact integer arithmetic, exit code recorded.

## Battery table

| name | checks (named gates) | verdict | wall |
|---|---|---|---|
| battery406_deficit.py | 12 (T1a–T8) | GREEN — `ERDOS406_DEFICITWINDOW_BATTERY_GREEN`, exit 0 | 13.58 s |
| doubter406_indep.py | 28 (C1–termwise rung) | GREEN — `DOUBTER_INDEPENDENT_GREEN`, exit 0 | 0.14 s |
| synth406_hybrid.py | 20 (H1a–H2b) | GREEN — `SYNTH406_HYBRID_BATTERY_GREEN`, exit 0 | 0.08 s |
| engine406_ext.py (engine extension) | 12 (E1a–E3) | GREEN — `ERDOS406_ENGINE_EXT_GREEN`, exit 0 | 0.05 s |
| **TOTAL** | **72 named gates** | **ALL GREEN** | **13.85 s** |

Named gates sit on top of ~1.5×10^4 atomic loop assertions (T3: 241 K ×
2 methods; T4a: 2000 windows; T6: 521 j × 2 methods; doubter D1: 601+400;
census 561; H2a: 2047 numbers × 2 laws; H2b: 393 K; H1b: 820 nesting pairs;
plus 700 randomized periodicity/occupancy trials).

## Verdicts consolidated

- **Deficit window (dual-method)**: rational certificates 17/27 < log₃2 < 53/84;
  D1/D2/D-window laws hold on riders {0,1,4}; D1 universal K ≤ 240 (battery)
  and K ≤ 600 (doubter); window width ≤ K//378 + 2 on [1,2000].
- **Kill set**: 56 of 120 K in [1,120] window-killed; every window-empty K
  owns a trit 2 in 4^K; kill list matches the 56-entry receipt exactly;
  survivors 64; census of 0/1-ternary powers of two is exactly {1,4,256} to
  j ≤ 560.
- **K0 collision**: D_min(250) = 185 (CAP(185) exactly borderline), D_min ≥ 186
  for K ∈ [251,400]; 7750 ≤ 7770 < 7781.
- **Period law**: 3^(2^j) ≡ 1 mod 2^(j+2) with exactness v₂ = j+2, j ≤ 16,
  periodicity lifts hold.
- **Hybrid H1 (Mahler stream kill)**: c-tower recurrence exact s ≤ 9;
  convergence/nesting to depth 40 (now 140); closed-form quotient law for
  heads a ∈ {1,4,7}; digit streams aperiodic and non-terminating.
- **Hybrid H2 (subspace mirror cap)**: min-cap + mirror-exactness over all
  2047 0/1-ternary n with top M ≤ 10; rider precondition 2K > L(i_max(4^K))
  on K ∈ [8,400]; riders K=0,1 LTE-exact.

## Engine extension (beyond the standing batteries)

- **E1** stream-limit digit scan extended 110 → **140** for heads a ∈ {1,4,7}:
  nesting PASS; aperiodicity (no period p ≤ 60 with two full cycles,
  preperiod r ≤ 60) PASS; non-termination PASS (highest nonzero digit
  positions 139/138/139 of 139). First-20 digit blocks stable with the
  depth-110 battery receipts.
- **E2** 56/120 kill list re-verified with fresh code: kill set == receipt
  (exactly 56), every window-killed K owns a trit 2.
- **E3** kill-consistency extended range K ∈ [121,240]: every window-empty K
  (20 in range) owns a trit 2 in 4^K — window kill rule holds past the
  original boundary.

## Files

10 pre-existing artifacts (4 role .md, 3 battery .py, 2 output .txt, 1 .lean) +
2 engine additions (`engine406_ext.py`, `ENGINE.md`) = **12 files**.
