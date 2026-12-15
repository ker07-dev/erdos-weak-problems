# ENGINE.md — E16 Consolidated Engine Sweep — Erdős–Graham #461

Directory: `TO-PUBLISH/FULL-ASSAULT-S110/p16-erdos-461/` — final consolidated
computational sweep of the S110 assault layer for Erdős–Graham #461
(covering systems: distinct `s_t`-values in windows of length `t`).
Engine: python3 3.12.16. Sweep executed sequentially; every battery exited 0.

## Battery table

| name               | checks | verdict | wall  |
|--------------------|-------:|---------|-------|
| battery461_s110.py |    445 | GREEN   | 4.9 s |
| doubter461_b16.py  |   1923 | GREEN   | 1.9 s |
| battery461_s111.py |    625 | GREEN   | 1.7 s |
| **TOTAL**          | **2993** | **3/3 GREEN** | ~8.5 s |

Counting convention: a check = one window / ACH row / census row / Lean decl
carrying at least one law verdict (assert or counted failure). Totals by
battery:

- **battery461_s110.py — 445.** Anchor f(1892,120)=69 and K=A(1892,120)=54
  with A<=f (2); all 119 kernel ACH rows re-verified by independent Method B,
  value + G3 (119); density box min A/t = 0.2632 >= 0.263 over 107 rows (1);
  anchor spacing pairs |m-m'| >= v (1); G4 weighted census on 4 windows (4);
  300 random windows, G3 + big-injectivity (300); 6 large-n windows
  (10^6..2^31) (6); Method-A sliding census t in {14,20,30,40,120} with
  dual Method-B recompute + ACH match (5); census extension t in [121,127]
  (7). Dual-method A/B agreement asserted throughout.
- **doubter461_b16.py — 1923.** Grid t in [3,30] x n in [1,60], 1680
  windows, three laws (1680); doubter-method anchor (1); independent
  extension scan t in [121,126] (6); ACH minimality spot checks t=50,105
  (2); 100 random corpus windows t in [101,200] (100); provenance: 119 ACH
  rows, t-coverage {2..120} (2); Lean fidelity: 12 S110 defs/theorems
  verbatim vs kernel Erdos461.lean (12); all 119 ACH rows + density box
  re-verified by doubter method (120).
- **battery461_s111.py — 625.** H1 divisor-mirror floor anchor m0=192
  (f=108 >= floor=12, dual floor agreement) (1); H1 saturated
  lcm-windows, 22 t x 4 u (88); H1 dyadic prime-power hogs t in
  {20,40,60,80,120,126} (6); H1 on 119 ACH rows, min (f-floor)=2 (119);
  H1 on 400 random (m0,t) (400); H1 sliding census t in {20,40,120}, each
  over 10^5 windows with dual recompute (3); H2 Jacobsthal J*(t) < t/2 for
  t in {20,30,40,60,120} (5); H2 seam anchors u in {3,5,7}, f >= floor
  (3). Plus 200 Ford–Balazard calibration windows (informational, mean
  A/t = 0.3860 vs Balazard wall 0.4385 — not counted as law checks).

## Verdicts (verbatim banners)

- `BATTERY461_S110 GREEN — all assertions passed, dual-method agreement`
  (frozen for Lean: K = A(1892,120) = 54)
- `DOUBTER461_B16 GREEN — all independent checks passed`
- `BATTERY461_S111 GREEN — H1 dual-method verified, H2 calibrated`

No failures, no script fixes required; zero non-GREEN exits across the sweep.

## Extension (E16, battery-level)

One new census t-row appended to battery461_s110.py (CENSUS-EXT
t in [121,127]):

```
t=127: min f = 73 at n=1752   min A = 0 at n=0
       min f/t = 0.5748   min A/t = 0.0000   G3 violations = 0
```

Dual Method-B recompute confirms min f and min A; G3 violations = 0 over all
200000 windows. The extension row lives in the battery receipts only (not in
the kernel ACH / Lean layer). Full re-run of the edited battery: GREEN, exit 0.

## Key frozen quantities

- f(1892,120) = 69; A(1892,120) = K = 54; A/t = 0.45; density-box floor
  min A(n_t,t)/t = 0.2632 (t in [14,120]).
- Kernel ACH: 119 rows, t-coverage {2..120}, all re-verified by three
  independent code paths (battery Method B, doubter, S111 H1).
- H1 (divisor-mirror floor, Boss ⊗ Jacobsthal): min (f − floor) = 2 across
  saturated/dyadic/ACH/random/sliding censuses — never violated.
- H2 seam: odd free positions cannot all carry value 1 (Jacobsthal
  rough-cap); residual gap f − floor is phase-2's target.

## Files

See directory listing; artifacts: ATTACKER.md, DOUBTER.md, STRATEGIST.md,
SYNTHESIZER.md, Erdos461S110.lean, Erdos461S111.lean, battery461_s110.py,
battery461_s111.py, doubter461_b16.py, receipts461_s110.txt,
receipts461_s111.txt, receipts461_doubter.txt, ENGINE.md — 13 files.
