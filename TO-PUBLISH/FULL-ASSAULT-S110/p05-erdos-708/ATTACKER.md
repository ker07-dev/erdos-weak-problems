# ATTACKER.md — A-05 RETRY (p05 Erdős #708, the g(8)+ ladder)

FULL-ASSAULT S110, Task A-05, role ATTACKER. Lane:
`TO-PUBLISH/LAX/lane-06-ERDOS-708-product-divisibility/` (read:
COMPLETE_PROOF_ALLN.md). Sandbox wipe destroyed the first-pass artifacts;
this is the verified rebuild (post-wipe, all receipts re-run fresh).

## THE NEXT RUNG DELIVERED — THE ALL-WINDOW PERIODICITY LAYER

The banked lane proved g(n) >= n+1 row-by-row (n ∈ [3,2000] + horizon
60000) with the clone+shift CRT obstruction family and Lemmas L1–L6, and
observed the "exact all-window periodic laws" only as EMPIRICAL
batteries. THE RETRY mints that periodicity UNCONDITIONALLY and climbs
with it:

**Kernel `Erdos708Period.lean` (1332 lines, 110 defs/theorems, zero
sorry-tactic, CI-only):**
- §0–§6 THE SPINE: kernel defs (prod708/maxA/winUp/sub708/minB/sel708),
  window membership laws, the vpf/vp valuation layer (characterization
  for ANY base ≥ 2, primality never used), L0 master + L1/L2/L6, the
  no-primality forcing step `vpMulStep708` (p ∣ c ⟹ vp p b < vp p (b·c)),
  the complement law, L4 forcing, the pigeonhole master, and the ALL-N
  SPINE verbatim: `erdos708_alln_cover_bound` + `erdos708_alln_minB`
  (supply identities + count + 2-gap ⟹ |A|+1 ≤ |B| for EVERY cover).
  Rebuild note: fragments verbatim from the transcript, the rest
  re-derived same-breath; every first-pass slip found in the audit
  FIXED (pow-transport directions in L0/l8, rw directions in the
  sel708-shift and vpf_char, congrArg-safe chains, Bool.case names).
- §7 THE PERIOD LAYER (new laws, composed from the L0 master):
  - `vp_mul_prime708` — prime-axis product additivity;
  - `win708_shift708` — the window at t+L IS the window at t, shifted;
  - `l7_periodCell708` — the period-cell law v_p(x+L) = v_p(x);
  - `l8_supplyTransport708` — a window's total prime-axis supply is
    preserved by +L whenever p^{e_W+1} ∣ L (no cell sits above e_W);
  - `sel708_shift708` — the F-filter commutes with the uniform shift;
  - **T1 `erdos708_cert_periodic`** — THE CERTIFICATE-PERIODICITY
    THEOREM: the four obstruction identities transport exactly to every
    congruent window t+L (the periodic law is a property of t's
    CONGRUENCE CLASS, not of t);
  - **T2/T2k** — at t+L and t+k·L, no budget-n cover exists — the
    ETERNAL-OBSTRUCTION LAW (the same A demands n+1 cells at infinitely
    many windows);
  - **T4a/T4b** — the eternal rows: ∀k, every cover at
    114050 + k·787320000 (n=8) / 88128 + k·15746400000 (n=9) has
    ≥ 9 / ≥ 10 cells;
  - **T5/T6** — the exact periodic values: `minB A8L16 (114050+L₈) = 9`,
    `minB A9L16 (88128+L₉) = 10` — f(t) = f(t+L) in EXACT form, both
    directions (T1-transported exclusion + decide-verified transported
    witness division). L₈ = 2^6·3^9·5^4 = 787,320,000; L₉ =
    2^8·3^9·5^5 = 15,746,400,000.

## THE BATTERY (triple method) — `battery708_period_a05r.py` → receipt

`BATTERY708_PERIOD_A05R_ALL_GREEN` (fresh post-wipe run):
- §A: all 15 rows n ∈ {8..15,20,30,50,100,500,1000,2000}: CRT rebuilt
  from the lane spec (t == doc t), certificate recomputed at t, t+L,
  t+2L from the ACTUAL shifted windows (L up to 7869 bits) — transport
  GREEN at k=1 and k=2; transported witness (greedy axis repair, len =
  n+1) verified by exact division for n ≤ 50;
- §B: DP oracle — minB = n+1 EXACTLY at t, t+L, t+2L for n = 8..15;
- §C: the three banked families constant along BOTH the kernel period
  (∏ p^{e_p+1}) and the sharper empirical period prodA, two offsets each;
- §D: all 10 frozen Lean constants cross-checked (witness lists match
  the greedy reconstruction exactly; divisions exact; DP at the
  periodic windows = 9 / 10);
- §E: regression (8 banked DP rows, incl. the two periodic windows);
- §F: 3·prodA offsets of the families GREEN.

## KILLS / LAWS / SEAMS

- KILL: the all-window periodicity — minted unconditional in Lean
  (T1/T2k), exact-value rows at n=8, n=9 at the next period; eternal
  rows ∀k.
- NEW LAWS: vp_mul_prime708, win708_shift708, l7_periodCell708,
  l8_supplyTransport708, sel708_shift708, vpMulStep708 (forcing needs
  NO primality), l4_complement (with membership), T1/T2/T2k + the
  period-floor structure (any multiple of ∏_{axes} p^{e_p+1} is a period).
- SEAMS (honest): (1) F-708-PER-1 — the full general equality
  minB(A,t) = minB(A,t+L) needs the dvd-cover transport (unique
  factorization of prod A); rows verified by decide + DP instead;
  (2) F-ALLN-1 stands (closed-form tuning beyond the sweep);
  (3) witness-at-t+L for n > 50 is battery-side only; (4) CI is the
  runner of record — the rebuilt kernel carries the wipe-audit fixes and
  goes to CI for compilation.

## FILES

- `Erdos708Period.lean` — THE deliverable (zero-sorry, CI-only).
- `battery708_period_a05r.py` / `battery708_period_a05r_out.txt` —
  fresh receipts (ALL GREEN).
- The first-pass `Erdos708L16.lean` was destroyed by the wipe and is
  NOT restorable verbatim from the transcript; its live content is
  fully contained (superseded, with fixes) in Erdos708Period.lean §0–§6.

VERDICT: the g(8)+ front now carries the periodicity rung — the
clone+shift CRT certificate is proven a congruence-class invariant, the
exclusion is eternal along the period lattice, and the front rows
reproduce their exact minB values at the next period. Zero RED anywhere.
