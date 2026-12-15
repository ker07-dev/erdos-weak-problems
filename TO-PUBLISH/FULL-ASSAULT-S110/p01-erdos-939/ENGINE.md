# ENGINE.md — FULL ASSAULT S110 / Task E-01 — Erdős #939 (r-powerful, r=4) — CONSOLIDATED ENGINE SWEEP

Engine-runner: final computational sweep of EVERY battery script in the assault dir, sequential
python3 execution, exit codes + wall times captured, plus one cheap extension past the banked
window. Evidence layer only — the kill layer lives in `Erdos939SqW.lean` / `Erdos939Hybrid.lean`
(zero-sorry). No git ops; no local Lean compile.

## Battery execution table

| # | Battery (script) | Scope of machine checks | Checks | Exit | Verdict | Wall |
|---|------------------|-------------------------|--------|------|---------|------|
| 1 | `battery_s110_939sqw.py` — SQUARE-W FRONT (A/B/C dual-method) | [A] 6 residue-sieve collar-law re-derivations: 178,949 enumerated cells (2-adic 65,536 · SG-13 28,561 · 5a/5b 1,250 · mod-3 81 · mod-17 83,521), 0 violations; [A2] 16-row 2-adic classification table; [B] 5 lanes D ∈ {243,729,3125,3888,23328}: 5 on-curve seeds, 10 quartic↔E map-law round-trips, 40 two-method #E(F_p) counts (forced agreement), 40 reduction orders, 10 non-torsion certificates (Mazur + coprime-orders), 5 banked-S109 cross-checks, 320 square-w walk rows n=1..64 (row equation asserted per row), 1 hit dissected (r-powerful ×3 + coprime + infection); [C] 450,000 Fermat-quartic seam-sweep pairs (x,z ≤ 300 × 5 lanes) | 629,396 | 0 | GREEN — `[DUAL-METHOD VERDICT] GREEN` | <1 s |
| 2 | `battery_s110_d01_hybrid.py` — SYNTHESIZER HYBRID (H1/H2) | H1 dyadic component collar, lane D=1944: 9 rows s=0..8 (n ≤ 256), each dual-method (exact cubic replay X³+1944Y³=Z³ ∥ Mordell closed forms), denominator shape u/d²,v/d³, valuation closed forms v2(x)=−2(s−1), v2(y)=−3(s−1), v3=0, Y-numerator 2,3-unit, COLLAR 6∤X, pairwise-coprime triple; H2 5-adic infected fixed point, lane D=3125: 9 rows, quartic replay x⁴+3125z⁴=w², fixed point v5(X)=2,v5(Y)=3, chronic v5(x)=1, 2-adic collar; 2 seed on-curve checks | 18 dyadic rows / ≈155 exact assertions | 0 | GREEN — `E939SQW_D01_HYBRID_GREEN` | 63 s |
| 3 | `engine_ext_s110.py` — ENGINE EXTENSION (this sweep) | EXT-1: square-w walk window extended n = 65..96 on all five lanes — 160 fresh rows, row equation asserted per row, collars re-checked on any square row (zero new hits; window now n = 1..96/lane; max coordinate 11,443 digits); EXT-2: inhabitant row (5,2,15) on D=3125 re-verified from scratch — equation 625+50,000=50,625=225², triple (625,50000,50625) all 4-powerful, pairwise gcds (625,625,625) = rad(D)|x infection, 2-adic collar, full E↔quartic map-law round-trip through P=(125,625) | 172 | 0 | GREEN — `[ENGINE EXTENSION VERDICT] GREEN` | 3 s |

All three batteries exited 0; no script repairs were needed (zero failures on first run).

## Totals

- **TOTAL CHECKS: ≈ 629,723 machine checks** (629,396 battery-1 enumerations/rows/certificates + ≈155 battery-2 dual-method dyadic assertions + 172 extension checks).
- Square-w walk window: banked n = 1..64 → **extended to n = 1..96 per lane** (480 rows total across the five lanes); one square-w hit stands — the inhabitant n = 1, lane 3125, row (5,2,15) — and it is chronically 5-infected (non-coprime by the collar), exactly as the SQW-L5 kill law demands.
- Non-torsion: re-certified unconditionally on every lane (two independent #E(F_p) methods agree; Mazur route + coprime-reduction route where available). S109 G-line arithmetic slip re-flagged (5 lanes) — ord/#E tables match exactly, verdicts unaffected.

## Extension findings (one cheap push)

1. **EXT-1 (window extension 64 → 96):** 160/160 fresh rows accepted, zero square-w hits beyond the inhabitant, theorem-forced non-square rate stable (243/729: 29/32, 3888/23328: 25/32, 3125: 0/32 — the infected lane is never collar-forced, it is infection-killed instead). No counterexample surface in the extended window.
2. **EXT-2 (inhabitant re-verification):** row (5,2,15) triple (625, 50000, 50625) — all three members 4-powerful, pairwise gcds all 625: NOT a coprime triple; rad(3125) = {5} divides x = 5. The sole square-w inhabitant of the five-lane front is rad(D)-infected, so the coprime-triple kill holds; the seam evidence is coherent end-to-end.

## Directory inventory (engine close-out)

**17 files** in `p01-erdos-939/` at engine close: 12 pre-existing assault artifacts (ATTACKER.md, DOUBTER.md, DOUBTER_REPAIR.md, STRATEGIST.md, SYNTHESIZER.md, Erdos939SqW.lean, Erdos939Hybrid.lean, battery_s110_939sqw.py, battery_s110_d01_hybrid.py, receipts_s110_sqw.txt, receipts_s110_d01_hybrid.txt, receipts/battery_receipt.txt) + 5 engine artifacts from this sweep (engine_ext_s110.py, engine_log_939sqw.txt, engine_log_d01_hybrid.txt, engine_log_ext.txt, ENGINE.md).

**ENGINE SWEEP CLOSED: 3/3 batteries GREEN, 0 failures, ≈629,723 checks, all exit 0.**
