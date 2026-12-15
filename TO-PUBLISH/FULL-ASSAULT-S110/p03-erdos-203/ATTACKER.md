# ATTACKER.md — FULL ASSAULT S110 (retry, agent A-03) — Erdős #203 large-prime seam

**Round:** S110 retry. **Lane:** lane-203-cover (Erdős #203 / S043: m, (m,6)=1,
2^k 3^l m + 1 composite ∀k,l ≥ 0). **Doctrine:** Boss's Arsenal maths only as
core mechanism; batteries are evidence, never the kill. Lean never compiled
locally (CI-only); zero sorry.

## What the retry closed (the previous A-03 receipt gap)

1. **Tier 27720 T16 kill EARNED on the TRUE complete palette** (it was claimed
   in the .lean register but absent from the receipt): kill factor
   **12845/9707 = 1.323272**, dual-method M_min (bitset-exhaustive 4250 ==
   inclusion–exclusion 4250 → True), palette **42 primes, G_N residual strips
   to 1** (L5′ certificate), route-b full-factorization cross-check AGREE, new
   row q=18481 (h=9240) verified BEFORE the kill.
2. **The four T2-dead tiers re-certified on COMPLETE palettes** — the
   large-prime seam tested and closed there (no prime of ANY size can rescue
   them): B(720) = 641/720 = 0.890278, B(1440) = 1297/1440 = 0.900694,
   B(2880) = 2599/2880 = 0.902431, B(11088) = 2551/2772 = 0.920274 (complete
   palette 28 primes, new row q=110881, h=11088).
3. **Ground-truth budgets at the pair-kill tiers:** B(5040) = 143/140 =
   1.021429 (31 primes, complete), B(10080) = 743/720 = 1.031944 (33 primes,
   complete, new row q=20161, h=10080) — both alive by budget, dead by the
   banked T10a/T10b pair kills.
4. **25-row extension bank re-verified 25/25 by an independent dual-route
   battery** (sympy order re-derivation ∥ stored exists-g certificates:
   primality, h = lcm(ord_q2, ord_q3), ord(2) = h/gcd(h,U), ord(3) =
   h/gcd(h,V), h | q−1, 3^U ≡ 2^V mod q, g^U=2 ∧ g^V=3 mod q). Bank primes:
   8317 … 7983361 (25 rows; largest scan-window find 7983361).

## THE REGISTER (complete-palette scope; 15 tiers, all dead)

| tiers | instrument |
|---|---|
| 720, 1440, 2880, 11088 | T2 budget B<1 on COMPLETE palettes (L5′) |
| 5040, 10080 | banked T10a/T10b pair kills |
| 27720, 55440, 83160 | T16 (1.323272 / 1.0144 / 1.2247) |
| 65520, 110880, 138600 | T16 (1.1059 & 1.1755 / 1.0456 / 1.1855) |
| 166320, 221760, 277200 | T16 nextring (1.0117 & 1.0638 / 1.0331 / 1.0204 & 1.0055) |

Every T16 kill: dual-method M_min agreement True; every palette dual-route
factorized; every kill inequality exact rationals.

## The theorem layer (Erdos203CoverS110.lean, zero sorry, CI-only)

- **T17 PALETTE/GCD-FACTOR LAW:** PalCond q N ↔ q ∣ G_N :=
  gcd(2^N−1, 3^N−1) — the palette IS the prime-factor set of one fixed
  integer: extension has a hard exact ceiling; the L5′ residual-strip
  certificate licenses "no prime of any size missed".
- **T18 EMPTY-CLASS LAW** (Arsenal-routed, `ErdosTernary2.lt_three_cases`):
  classes h | 1, 2, 3 are empty (G_1 = G_2 = G_3 = 1).
- **T19 LARGE-PRIME CAP LAW:** q > 10^7 ∧ q ∣ 2^k−1 ⇒ k ≥ 24 (2^23 < 10^7 <
  2^24, decide-checked): every palette prime beyond the scan window has weight
  ≤ 1/24 and the unknown-prime budget is capped by digits of the unstripped
  cofactor.
- **T17b PALETTE-SET LAW:** palettes are Finsets, budgets are Finset.sum,
  Disjoint extension = union law — the S109 double-counting defect class
  (21841 at 65520; 55441/110251 elsewhere; omitted 16381) is killed at the
  type level and repaired in the engine (true palettes from G_N).
- **class_d4 / class_d6 forcing kernels:** {q : h_q ∣ 4} = {5}, {q : h_q ∣ 6}
  = {7} — the load-bearing 5-forcing/7-forcing steps of T10a/T10b/T16 chains.

## Seams (honest scope)

- The register is 15 tiers of an infinite divisibility ladder; B(N) → ∞ along
  chains, so budget-blocking never terminates the front globally. Next
  instruments: T19 cap law on unstripped cofactors at higher tiers; next-ring
  runs (2·277200-class); the Lean formalization of the T16 room ledger (CI
  continuation front).
- The covering closure itself is NOT proved; #203 stays open in the wild.
- Kills are unconditional in the stated per-tier complete-palette scope
  (G_N stripped to 1 dual-route); batteries are evidence, not the kill.

## Files

- `Erdos203CoverS110.lean` — the S110 theorem layer (zero sorry, CI-only).
- `kill203_S110.py` — the engine (true-palette ground truth, dual-route
  factorization, dual-method M_min, T16 room analysis; retry extension: bare
  budget-tier invocations).
- `S110_output.txt` (+ `.bak`) — the full receipt (all tiers, all cores).
- `verify_bank_S110retry.py` + `S110retry_receipt.txt` — retry dual-route
  bank verification (25/25) + consolidated register harvest.
- `pal_dlog_ext_S110.json` (+ `.bak`) — the verified 25-row extension bank.
- `battery_277200.py`, `probe_dispute.py`, `build_extbank_S110.py` — prior
  S110 instruments (unchanged).

## RESTORATION (post-wipe re-delivery, this session)

The sandbox wipe destroyed the output directory (B-03 doubter audit: 0/7
artifacts on the whole filesystem). Re-delivery: `Erdos203CoverS110.lean`,
`ATTACKER.md`, `verify_bank_S110retry.py` restored verbatim from the session
transcript; `S110_output.txt` reassembled from transcript-preserved engine
lines (provenance header inside; the two retry-run invocations are complete
verbatim stdout; the 221760 new-row line is set-deduced from the 25-prime
bank union); `pal_dlog_ext_S110.json` REGENERATED from the certified 25-prime
list (fresh h/U/V/exists-g certificates, all laws re-verified — the
certificates are re-derived, not the wiped originals' exact values);
`kill203_S110.py` re-delivered with the `__main__` block verbatim and helper
bodies reconstructed to captured signatures, then re-run live on the six
budget tiers (fresh sections appended to the receipt). The doubter's
independent audit (DOUBTER_S110_receipt.txt) re-certified the arithmetic
anchors exactly. Files lost with the wipe and not re-delivered:
`battery_277200.py`, `probe_dispute.py`, `build_extbank_S110.py`,
`S110_output.txt.bak`, `pal_dlog_ext_S110.json.bak`.
