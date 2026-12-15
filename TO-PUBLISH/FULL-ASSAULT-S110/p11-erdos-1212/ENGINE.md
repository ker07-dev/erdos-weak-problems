# ENGINE.md — E11 Engine-Runner consolidated sweep (Erdős #1212, FULL ASSAULT S110 / p11)

Every battery in `/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p11-erdos-1212/`
executed sequentially with `python3`; exit codes and outputs captured to
`*_output.txt`. One script-side defect surfaced in the fresh extension (an
over-strong `and`-certification assertion; the hybrid law certifies a hub when
the carrier divides SOME coordinate) — fixed in `ext1212.py`, re-run, GREEN.
No mathematics was touched; all minted laws held on first contact.

## Battery table

| name | checks | verdict | wall |
|---|---|---|---|
| battery1212g.py (general-modulus column obstruction: LAW C ×3 methods, LAW A IVT/crossing/anti-diagonal, k=0 targeted bite, LAW B subsumption) | 4,898 | GREEN (exit 0) | 1.6 s |
| doubter_crack1212.py (independent crack hunt: LAW C to M≤1e12, LAW A at 11 NEW moduli, LAW B at the banked three, odd-M vacuity, kill-bite unit tests, 104-moduli region BFS crack probe ×2 parity classes) | 12,678 | GREEN (exit 0) | 11.5 s |
| battery1212h.py (hybrid laws: lcm ladder, scaled selection, CRT splice, kill mechanism at M·L, 12 flood-fill probes, Jacobsthal census C=3..20, seam demo, T2 non-divisor family) | 3,477 | GREEN (exit 0) | 3.5 s |
| ext1212.py (this sweep's cheap extension, below) | 5 | GREEN (exit 0) | 24.9 s |

**TOTAL CHECKS: 21,058.** Zero failures anywhere; every VERDICT line reads GREEN.

Check accounting: g = 3000 (LAW C) + 1500 (LAW A walks) + 278 (targeted starts)
+ 120 (LAW B walks); doubter = 8000 + 233 + 10 + 1 (vacuity) + 4226 + 208
(104 moduli × 2 parity probes); h = 741 + 2000 + 400 + 300 + 12 + 18 + 1 + 5;
ext = 3 probes (incl. control) + 2 walks.

## Cheap extension (ext1212.py — fresh kill territory, no banked modulus re-run)

1. **Ladder-scale modulus kills, FRESH scales.** Flood fill (same engine as
   battery1212h probe E) at M' = 2520 = 1·lcm(1..9) and M' = 5040 =
   2·lcm(1..9), C = 9: **0 witnesses at both** — the certified region
   {gcd=1 ∧ carrier 3≤q≤9 on a coordinate} admits no net-(M',M') ±2 walk
   survivor at either fresh ladder scale (179,490 and 708,728 components
   labeled; in-region targets 62 and 52). Positive control re-asserted LIVE
   at base M'=2 (12 witnesses — the S110 seam is real below ladder scale).
2. **Fresh non-divisor carrier walks.** T2-style all-certified families at
   (M=7, C=6, carrier q=3, 3∤7 → M'=420, 421 hubs) and (M=4, C=10, carrier
   q=5, 5∤4 → M'=10,080, 10,081 hubs) — carrier q=5 is walked by NO prior
   battery. Both: ±2 step law GREEN, net (M',M') exact, every hub certified
   by the non-divisor carrier, exactly one crossed hub (2M' | X+Y), gcd ≥ q at
   the crossed hub, walk not all-coprime — **the kill bites inside the
   non-divisor seam class at aggregate scale, 2/2.**

## Consolidated verdict

The dual-method empirical layer for `Erdos1212G.lean` (python batteries as the
independent second method) is fully GREEN: 21,058 checks, 0 failures, exit 0 on
all four scripts. The doubter's crack hunt found no witness in 104 moduli
(even-sum class) and none in the odd-sum seam probe; the hybrid laws add the
ladder-scale kills at fresh moduli 2520 and 5040 plus fresh non-divisor
carriers 3 and 5. Engine layer for Erdős #1212: **verified, extended, closed.**
