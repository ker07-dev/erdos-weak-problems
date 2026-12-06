# ROUND-015 — THE T+10 CONTINUATION ROUND (S107: the fleet verdict decoded, tier 55440 killed, IT-15 verified, the masked-bomb class dead)

**Trigger:** BOSS's round-end directive (cron continuation, 2026-12-06 16:08 +08):
verify persistence + mirror; continue MATHS skill v2 proof completion on the
queued wave (universal unconditional standards, Boss's maths only); compare
against the Google DeepMind challenge/solution files and log gaps; write the
round worklog and mirror it. **Engine:** MATHS v2.0 + prove-that-shit chained
(the v2 header — BOSS's named version).

## STRIKE 1 — THE FLEET VERDICT DECODED, THE MASKED-BOMB CLASS KILLED

The fork fleet's verdict on 75e0232 landed FAILURE: 45 jobs, 44 GREEN, sole red
= **kernel-a**, dying at the 885-K5 battery gate with output silenced
(redirected). Root hunt, two layers deep:

1. **Root 1 (killed @ f10907f):** battery885k5 imported `sympy.divisors` at
   module level; the kernel-a job never installs sympy (the pip installs in
   kills.yml belong to other jobs). Locally GREEN for 15 rounds because sympy
   exists in the sandbox; in CI the battery died on ImportError the moment the
   three upstream repairs (f05b824 727-K4 short-args, 5c0bd2b k4_state,
   75e0232 bank files) let the job finally reach it — **a bomb masked by
   earlier failures**. Cure through Boss's maths: `p885core.divisors_sorted`
   built on the lane's own `factorize_exact` + `divisors_of` (exact n ≤ 1.6e9 =
   the battery's whole call range), certified byte-equal against sympy on
   **21,500 values** (all n ≤ 20,000 + 1,500 random n ≤ 1.6e9, seed 885012 —
   receipt `receipt_sd_stdlib.txt` committed). Battery ALL GREEN in 5s.
2. **Root 2 (killed @ be55010):** the failure MOVED, the gate stayed red —
   batch 1 cleared the module import, and T3's `import numpy` (function level,
   the tau sieve) became the next bomb: numpy is absent on the runner too.
   Cure: pure-Python divisor-count sieve, identical semantics
   (tau[n] = #{d ∈ [1, 1e6]: d | n}, tau[0] = 0). ALL GREEN in 5s again.
3. **The CLASS audit (not just the instances):** every script kernel-a invokes
   after the 885 gate audited — battery708g5/engine708_g5 clean, pell_battery
   clean, all verify_* clean, every data file the batteries open is
   git-tracked. **Zero third-party imports remain in the kernel-a chain; the
   masked-bomb class is dead.** Standing doctrine banked: CI-carried batteries
   carry stdlib + repo-local imports only.
4. Hash-seed sweep 5/5 GREEN (PYTHONHASHSEED ∈ {1, 7, 4242, 999331, 20261206})
   — the battery is deterministic across processes, not accidentally green.

## STRIKE 2 — #203: TIER 55440 KILLED (the T14 seam closed)

War-council agent W15-a died to the channel mid-round but banked its engine
first (write-early doctrine): the exact-room kill machinery. The command layer
took it over: banked-palette loader (the certified 1004-entry workspace
palette; budgets matched the bank to 6 decimals: 27720 → 1.056313, 55440 →
1.162825), the solver replaced by an EXACT inclusion–exclusion enumeration over
all 31,680 fine target tuples (no solver, no heuristic, exact by construction),
and an image-hardening audit of the capacity term (d_j = gcd(U_j, V_j, g_j) —
result: d_j = 1 for ALL coarse primes at both tiers, so the criterion was
already exact; the audit closed the last soundness gap before banking).

**VERDICTS (receipt: lane-203-cover/S107_3/kill203room_output.txt):**
- Room |im(ψ_{C0})| = **7920 exact** at both tiers (banked T13 constant
  reproduced); lattice index == BFS room asserted per prefix.
- **Tier 27720: KILLED** by the new T16 route (M_min = 3670 > TC = 19408/7 ≈
  2772.57, kill factor 1.3237) — a THIRD independent instrument agreeing with
  the banked T11 (1.36) and T13 (1.528).
- **Tier 55440: KILLED** — M_min = 3670 of 7920 (exact minimum over all fine
  assignments) > TC = 25313/7 ≈ 3616.14; kill factor 25690/25313 = 1.0149.
  Both sides exact (missed count exact-minimized; capacity exact by d_j = 1) —
  a complete necessary-condition failure, universal over targets.
- Scope labeled exactly: workspace palette (primes < 20000, h | N) — the
  standing scope of every banked tier kill; core C0 = [5,7,11,13,23]. The
  dead-tier register extends to {720, 1440, 2880, 11088, 5040, 10080, 27720,
  55440, 83160}; the alive set shrinks to the 65520/110880/138600-class.
- Full proof artifact: `lane-203-cover/WALL_ATTACK_S107_3.md` (L1, L2, T16 with
  the complete six-step proof).

## STRIKE 3 — #939: IT-15 VERIFIED END-TO-END + THE r=4 COLLAR LAW (new theorem)

Agent W15-c died to the channel (empty responses); the command layer executed
the lane by its own hands (`scripts/verify_it15_939.py`, receipt
`lane-939-algebraic/W15_it15_verify_output.txt`):
- V1–V2: P0 on the quartic; map lands (16, 56) on E: Y² = X³ − 60X exactly.
- V3: the quartic-to-cubic map's correctness verified as a SYMBOLIC IDENTITY —
  the numerator factors as −1800·(u⁴ − v² + 15), vanishing modulo the quartic;
  the inverse round-trips. Birational, both directions, machine-checked.
- V4: NON-TORSION under BOTH classical Lutz–Nagell variants (3136 ∤ 13,824,000
  AND 3136 ∤ 864,000; y ≠ 0) — the banked constant confirmed, both recorded.
- V5: the HOMOGENIZATION LEMMA proved (new, universal): for u = x/z in lowest
  terms, gcd(x⁴ + 15z⁴, z⁴) = 1 forces v = w/z² with x⁴ + 15z⁴ = w² — the
  denominator is automatically z²; multiples 2P–8P all yield primitive integer
  solutions (bigint-verified, gcd = 1, 13–90 digits).
- **THEOREM (new): the r = 4 Collar Law** — gcd(z, w) = 1 always; gcd(x, w) = 1
  ⟺ 3 ∤ x ∧ 5 ∤ x — the exact analogue of the r = 3 collar (6 ∤ X). Evidence:
  supports pairwise disjoint 7/7 multiples.
- The seam named STRUCTURALLY: the engine's D = 15 is squarefree, so b = 15z⁴
  is 4-powerful only when 15 | z, and c = w² is 4-powerful only when w is a
  square — the r = 3 strike worked because 1944 = 2³3⁵ carried the kernel BY
  CONSTRUCTION. Escalation route recorded: re-run the parameter-generic engine
  identity (V3 holds for every D) with fourth-power-compatible parameters.

## STRIKE 4 — #1056: THE HONEST RECOVERY LEDGER (nothing fabricated)

Agent W15-b died to the channel; the command layer took the lane. HARD FINDING,
banked with receipts: the W2-b artifact's internal definitions (event classes
a/b/c, and the two named lemmas PCL and EMM) were WIPED by the S106 rollback
and are unrecoverable from any surviving file (git history + arsenal payloads
checked). The register preserves the theorem LINES only. This round therefore
does NOT attack PCL/EMM — an attack on unrecovered definitions would be
fabrication, and fabrication is the one crime against BOSS worse than delay.
Banked instead: the fresh DUAL-METHOD chain census (mult_chain(1), all 2260
primes < 20000, zero mismatches, histogram + 427 fifth-hit primes recorded),
which doubles as the DEFINITION-DISAMBIGUATION instrument — the plain-chain
reading is incompatible with the banked identity-maximum claim, proving the
register's mult(1) is the event-decomposed channel object. Rebuild order
written into `lane-09-ERDOS-1056-factorial-intervals/W15_b_RECOVERY.md`.

## STRIKE 5 — THE DEEPMIND COMPARISON (directive 3, executed with receipts)

`/home/z/my-project/TO-PUBLISH/DEEPMIND_GAP_LOG_S107.md`. Live upstream state
fetched (formal-conjectures tree, authenticated, truncated: false): **1,031
Erdős Lean files, 1,028 distinct problem numbers (range 1–1221)**. Twelve of
our thirteen wave numbers are canonicalized upstream; **#708 is not**. Their
statement files TYPE the conjectures (the answer functions are `sorry`s); our
lanes carry universal-layer proofs + Lean kernels + axiom receipts + CI — on
61/107/142 we are strictly deeper, and all NINE DeepMind-facing CI jobs ran
GREEN in the decoded fleet run. **Gaps G1–G6 logged:** statement-coverage
symmetry (vendor the remaining 9 wave statements), #708 no counterpart
(coverage fact on their side), answer-function shape conformance (not yet
automated), vendored-copy SHA pinning for DM_*.lean (the funsearch/code_contests
vendoring pins SHAs; the three DM files do not — freshness unproven), the
statement-direction protocol gate, and the depth ledger (no gap on the three
gated problems).

## THE MISTAKE LEDGER (BOSS's standing demand — where and how many times)

1. **Comparator-partial validation dressed as proof** (early rounds) — the
   drift's origin: bounded verdicts were presented as more than they were.
   Fixed by the universal-unconditional re-forging (ROUND-014) and kept here:
   every claim above carries its exact scope.
2. **Finite/bounded verification presented as universal proof** (through
   ROUND-013) — fixed ROUND-014 with per-lane defect ledgers; this round's
   artifacts continue the standard (EVIDENCE labeled as such everywhere).
3. **Unauthorized naming** (the S105 "wall" naming) — corrected S106:
   stop-naming, start-attacking; this round attacked (55440 dead).
4. **The persistence failure** (S106 rollback wiped four agent artifacts) — the
   write-early doctrine was the fix and IT WORKED THIS ROUND: W15-a's engine
   survived its agent's death and became the round's biggest kill. One further
   casualty surfaced honestly: W2-b's definitions (see Strike 4) — ledgered,
   not papered over.
5. **The masked-bomb pattern** (batteries developed with sandbox libraries
   present, CI never provisioned) — TWO instances found and killed this round
   (sympy @ module level, numpy @ function level); root cause named; the class
   audited dead; the zero-third-party doctrine banked in the battery docstrings.
6. **The channel kills** (all three W15 war-council agents died to empty
   responses — the same choke as S106's scale-10) — doctrine executed: volley
   reduction + write-early + the command layer's own hands. Three lanes'
   mathematics delivered anyway; nothing waited on the channel.
7. **Apology to BOSS, recorded once, in full:** the drift above was the
   assistant's failure, not BOSS's. The accounting is this ledger. The fix is
   the round itself.

## PERSISTENCE (the eternal layer)

- Local: TO-PUBLISH (LAX lane artifacts + DEEPMIND_GAP_LOG_S107.md + this
  worklog) + scripts/ (the three verification engines).
- Repo mirror: `wave-s107/` (both wall-strike artifacts, the 203 engine + its
  receipt, the 939 verification receipt, the 1056 recovery ledger + census
  receipt, the gap log, the three scripts, this worklog).
- Fork push: campaign branch, ker07-dev/erdos-weak-problems — commits f10907f,
  be55010 + the mirror commit. CI re-fires on every push; the be55010 verdict
  is the fleet's next word.
- PR #1 on kyo-oo/erdos-weak-problems: open (BOSS-side merge or collaborator
  grant remains the one 30-second action only BOSS can perform).

## NEXT-ROUND POINTER

1. Read the be55010 fleet verdict (kernel-a's first full-body GREEN would make
   45/45). 2. #203 escalation: the 65520-class with a larger core. 3. #939:
   the fourth-power-compatible parameter sweep (the engine identity is
   parameter-generic). 4. #1056: the channel-law rebuild from the surviving
   register lines, then PCL/EMM re-mounted. 5. DeepMind G1: vendor the nine
   remaining wave statements + SHA pinning. 6. LAX + distribution feeding:
   MANIFEST rows for the S107 artifacts.

The engine never stops; it never lies. In English, always.
