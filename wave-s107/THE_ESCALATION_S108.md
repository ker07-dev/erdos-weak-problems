# THE_ESCALATION_S108.md — THE 65520-CLASS COLLAPSE (Erdős #203: every former alive tier dies under T16)

**Round:** S108 (round-end T+10 continuation, 2026-12-06). **Lane:** lane-203-cover.
**Engine:** `scripts/kill203room_S108.py` on the S107 exact-room base (byte-identical
machinery; the driver pre-computes the fine closure and injects the module-global
the S107 closure-display line resolves against — no committed-engine bytes touched).
**Receipt:** `S108_escalation_output.txt` (engine-printed constants, all runs).

## The theorem (T16, unchanged — this round is the escalation that was named)

**T16 (exact-room kill criterion, from WALL_ATTACK_S107_3.md — the six-step proof
stands):** on the workspace palette (primes q < 20000 with h_q | N, the campaign's
certified palette family), for a base core C0 with room R = im(ψ_{C0}), the exact
minimum M_min of room points missed by all fine walls (inclusion–exclusion over ALL
fine target tuples — no solver) versus the exact rational tail capacity
TC(M) = Σ_{coarse j} min(M, |R|·d_j/g_j)/κ_j with d_j = gcd(U_j, V_j, g_j) image-
hardened: **M_min > TC(M_min) ⟹ no covering family exists at tier N.** Universal
over all target assignments, unconditional over the stated palette scope.

## The verdicts (all six runs; every number engine-printed)

| Tier | Core C0 | Room | fine tuples | M_min | TC(M_min) | Verdict | Kill factor |
|---|---|---|---|---|---|---|---|
| **65520** | [5,7,11,13,17] | 2880 | 46,080 | **1351** | 555262/455 = 1220.356 | **KILLED** | 1.1071 |
| **65520** | [5,7,11,13,17,19] | 8640 | 829,440 | **3725** | 288034/91 = 3165.209 | **KILLED** | 1.1769 |
| **110880** | [5,7,11,23,13] | 7920 | 31,680 | 3670 | 26118/7 = 3731.143 | NOT killed (margin −1.7%) | — |
| **110880** | [5,7,11,23,13,17] | 31680 | 506,880 | **13510** | 90378/7 = 12911.143 | **KILLED** | 1.0464 |
| **138600** | [5,7,11,23,13] | 7920 | 31,680 | **3670** | 1190054/385 = 3091.049 | **KILLED** | 1.1873 |
| **138600** | [5,7,11,23,13,19] | 23760 | 112,907,520 (closure grew: +199) | — | — | skipped on the 6M-tuple guard | — |

- Image-hardening at every killed tier: **d_j = 1 for ALL coarse primes** (histograms
  {1: 46}, {1: 45}, {1: 51}, {1: 50}, {1: 50} in run order) — the capacity term is
  exact, not merely an upper bound; each inequality is a complete necessary-condition
  failure, universal over targets.
- Budgets (banked constants, engine-printed): 65520 → B = 6023/5460 = 1.103114;
  110880 → B = 8159/6930 = 1.177345; 138600 → B = 151981/138600 = 1.096544.
- **The larger core FLIPPED 110880:** C1 survives by 1.7% (3670 < 3731.14), the
  six-prime core C2 kills it (13510 > 12911.14). This is the designed escalation of
  the S107 pointer working exactly as intended: T16's inequality is exact PER CORE,
  and the tier dies if ANY core's exact minimum exceeds that core's exact capacity.
- 138600-C2's closure grew (palette prime 199 joined the fine set, 112.9M tuples) —
  skipped on the guard, and redundant: 138600 is already dead on C1.

## COROLLARY (T16-CLASS, S108). The alive set is EMPTY on the workspace palette.

The dead-tier register, complete (every kill carries its instrument):
{720, 1440, 2880, 11088 (budget B < 1, T2)} ∪ {5040, 10080 (T10a/T10b)} ∪
{27720 (T11; re-verified by T16 at 1.3237)} ∪ {83160 (T15)} ∪ {55440 (T16, 1.0149)}
∪ **{65520 (T16, 1.1071 AND 1.1769), 110880 (T16, 1.0464), 138600 (T16, 1.1873)}**.
The S107 "65520/110880/138600-class" — the last alive set of the covering front —
is dead in full. **Within the workspace-palette scope, the covering front has NO
alive tier.**

## Scope, labeled exactly (unchanged doctrine)

- The kills are relative to the WORKSPACE PALETTE (primes < 20000, h | N) — the
  standing scope of every banked tier kill (T10a/T10b/T11/T13/T15/T16). A covering
  family using palette primes ≥ 20000 escapes the corollary; the large-prime
  extension remains the named scope seam.
- Both sides of every killed inequality are exact (M_min by complete inclusion–
  exclusion enumeration; TC by d_j = 1 image-hardening + exact rational arithmetic):
  the verdicts are proofs, not numerics. The two NOT-killed cells (110880-C1, and
  the unrun 138600-C2) are recorded verbatim — the criterion's verdicts are reported
  in both directions.
- The next instrument if the large-prime seam is attacked: extend `banked_tier`'s
  palette past q < 20000 (the pal_dlog_full.json bank is the certified source; new
  rows need the same structural verification before entering a kill).

## Artifacts

- Engine: `scripts/kill203room_S108.py` (+ probe: `scripts/probe65520.py`); mirrors
  in repo `wave-s107/`.
- Receipt: lane-203-cover `S108_escalation_output.txt` (full stdout, six runs) +
  wave-s107 mirror.
- Prior machinery: `WALL_ATTACK_S107_3.md`, `wave-s107/kill203room_S107_3.py`
  (committed engine), `wave-s107/kill203room_output.txt`.
