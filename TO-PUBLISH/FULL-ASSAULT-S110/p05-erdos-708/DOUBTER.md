# DOUBTER.md — B-05 Adversarial Audit of the WAVE-1 / A-05 Retry (Erdős #708 periodicity rung)

Target: `TO-PUBLISH/FULL-ASSAULT-S110/p05-erdos-708/` (ATTACKER.md,
Erdos708Period.lean, battery708_period_a05r.py, battery708_period_a05r_out.txt).
Method: full independent re-implementation (own factorizer, own CRT, own raw
certificate scan, own EXHAUSTIVE-BRUTE-FORCE minB, own DP oracle as second
opinion). Zero reuse of battery code.

## VERDICT: [GREEN] — zero cracks found

## 1. INDEPENDENT RE-RUN

`python3 battery708_period_a05r.py` → byte-identical to
`battery708_period_a05r_out.txt` (diff empty, `RERUN_MATCHES_RECEIPT`).
Receipt `BATTERY708_PERIOD_A05R_ALL_GREEN` reproduced from scratch.

## 2. CRACK HUNT (own code — `doubter708_b05.py` → `doubter708_b05_out.txt`, ALL GREEN)

- **L8/L9 lcm-correct:** `factorize(787320000) = {2:6, 3:9, 5:4}`,
  `factorize(15746400000) = {2:8, 3:9, 5:5}` — EXACT equality with
  2^{e₂+1}·3^{e₃+1}·5^{e₅+1} of A8/A9; e-vectors (5,8,3)/(7,8,4) match
  the Lean §8 comment verbatim. Axes of A8/A9 are exactly {2,3,5}.
- **Obstruction windows real:** raw window-scan recomputes all four
  identities (supplies, F-count, 2-gap) at t=114050 (A8) and t=88128 (A9) —
  GREEN.
- **T1 transport attacked directly:** certificate GREEN at t+k·L for
  k = 1, 2, 3, 7 (odd k included) for both front rows.
- **Exact minB values by EXHAUSTIVE-BRUTE-FORCE (no DP, no T1):** full
  enumeration of ALL subsets of sizes ≤ 8 (A8) / ≤ 9 (A9) of the windows at
  t, t+L, t+2L, t+3L — NO cover exists at any of the 8 windows; the frozen
  Lean witnesses B8L16/B8P708/B9L16/B9P708 are true covers (exact big-int
  division ∏B % ∏A = 0, cells in window, len = 9/10). Hence
  minB(114050)=minB(114050+L₈)=9 and minB(88128)=minB(88128+L₉)=10 are
  BRUTE-FORCE facts. This empirically closes the admitted seam F-708-PER-1
  for the front rows.
- **T2k-style rows:** own CRT rebuild reproduces doc t (114050×3 rows,
  88128×2) for n=8..12; own DP: minB = n+1 at t, t+L, t+2L, t+3L for
  n = 8..12 (all GREEN); DP cross-validated against brute force on the
  front rows (agreement everywhere).
- **Discrimination (anti-vacuity):** the certificate is NOT
  translation-invariant — broken at offsets 114050+i for all i ∈ 2..12.
- **Sharpness probe:** minimal transporting period for the A8 row is
  L\* = 2³·3³·5² = 5400, and L\* | L8 (= 145800·L\*). The stated L is a
  SUFFICIENT period, not a minimal one — the theorem claims sufficiency
  only, so this is a hardening note, not a crack.

## 3. LEAN AUDIT (Erdos708Period.lean, 1333 lines)

- **Smuggles:** `rg 'sorry|admit|axiom|native_decide'` → zero hits in
  code (one prose comment only). No `Nat.decide`-cast traps, no axioms,
  no `unsafe`/`trust`.
- **Statement fidelity vs ATTACKER.md:** all advertised theorems present
  with the advertised content: T1 `erdos708_cert_periodic` (hypotheses
  p^{e_p+1}, q^{e_q+1}, 2^{e₂(F)+1} ∣ L — note the 2-exponent is on the
  F-filter's supply, SHARPER than the prose; the instantiation
  `hL2708_g8/g9` matches it exactly — no hypothesis mismatch, the classic
  reconstruction-drift trap, absent); T2/T2k
  `erdos708_periodic_exclusion(_mul)` (composes T1 with the banked
  `erdos708_alln_cover_bound`; `L ∣ k·L` via comm — sound, includes k=0
  harmlessly); T4a/T4b eternal rows (constants 114050+787320000 /
  88128+15746400000 match); T5/T6 exact values (sInf-antisymm structure:
  decide-witness ≤ + transported exclusion ≥ — sound); §8 frozen constants
  A8L16/A9L16/B8L16/B9L16/L8PER/L9PER/B8P708/B9P708 all arithmetically
  verified above.
- **Reconstruction-drift hunt:** kernel defs (prod708/maxA/winUp/win708/
  sub708/minB) faithful — `sub708` inductive = distinct-cell selection
  (= engine's `combinations` semantics), `minB` = sInf over cover sizes;
  L0/L1/L2/L6/L7/L8/sel708-shift statements match the prose one-for-one;
  `l8_supplyTransport708` correctly needs only `p^{vp p (prod W)+1} ∣ L`
  with the below-level argument via `mem_dvd_prod708` — no drift found.
- No claim of necessity/minimality for L anywhere in the kernel — matches
  the ATTACKER's sufficient-condition phrasing.

## 4. HARDENING NOTES (no action forced)

1. **Period minimality:** prose "period-floor structure" may be read as
   minimality; the true floor for the A8 row is 5400, not 787320000.
   Optional future rung: a cell-max-based period lemma
   (p^{max-cell-v+1} suffices), stated as strictly sharper.
2. **t+1 coincidence:** the certificate also holds at 114051 (dropped cell
   114051 and added 114069 are both 3-multiples with v₃ = 1) — a harmless
   local fluke; the eternal lattice is k·L only, unaffected.
3. **decide density in §8:** proofs run kernel `decide` on ~10^155-scale
   products (window at t+L). CI is the runner of record; if CI chokes,
   pre-freeze the vp-values as `Nat` literals and `decide` only the frozen
   atoms. Do not compile locally (per campaign law).
4. ATTACKER.md says "1332 lines"; file is 1333 — cosmetic.
5. Battery §A honestly marks witness verification "n/a" for n ≥ 100; the
   theorem-relevant certificate transport is still checked there.

## FILES

- `doubter708_b05.py` — the doubter battery (own implementation).
- `doubter708_b05_out.txt` — receipt: `DOUBTER_B05_ALL_GREEN` (9.7 s).
