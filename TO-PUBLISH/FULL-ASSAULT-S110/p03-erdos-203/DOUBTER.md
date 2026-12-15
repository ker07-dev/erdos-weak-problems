# DOUBTER.md — B-03 adversarial audit, Erdős #203 (large-prime seam), FULL-ASSAULT-S110
Auditor: DOUBTER (B-03), independent engine, own arithmetic. Date: S110 round.

## VERDICT: [RED] — the S110 wave attack on #203 is UNDELIVERED

`FULL-ASSAULT-S110/p03-erdos-203/` did not exist before this audit. ALL SEVEN specified
artifacts are absent on the whole filesystem (verified by directory listing + global
glob: `ATTACKER.md`, `Erdos203CoverS110.lean`, `kill203_S110.py`, `S110_output.txt`,
`verify_bank_S110retry.py`, `S110retry_receipt.txt`, `pal_dlog_ext_S110.json`).
The wave dir contains p01-erdos-939, p09-erdos-289, p11–p20 only. Nothing to re-run,
nothing to Lean-audit: the audit of the S110 attack is vacuous-by-absence.

## 1. INDEPENDENT RE-RUN (own engine: `verify_bank_S110_doubter.py`, receipt `DOUBTER_S110_receipt.txt`)

The bank-verify script of the S110 wave is missing, so the doubter built its own and ran it.

* [A] **T17 PALETTE/GCD-FACTOR LAW** — palette(N) := prime divisors of gcd(2^N−1, 3^N−1);
  verified exactly for N ∈ {1,2,3,6,12,60,120,360,2520,5040,10080}, each with a
  **completeness certificate** (strip all scan primes from G; cofactor = 1).
  Cross-check [D]: p ∈ palette(N) ⇔ lcm(ord_p 2, ord_p 3) | N — two independent routes
  agree for N ∈ {6,12,60,2520,27720}. LAW HOLDS.
* [B] **T16 kill tiers (spot-check, direct big-int arithmetic)** — using the banked
  S107_3 lineage receipts (S110 numbers absent): N=27720: M_min=3670 > TC=19414/7,
  kill factor **12845/9707 = 1.323272 EXACT MATCH** (this is the exact ratio
  M_min/TC = 3670·7/19414 reduced); N=83160: 3670 > 8990/3, factor 1101/899 MATCH;
  N=55440: 13510 > 12458, factor 6755/6229 MATCH. M_min = room − maxfine verified
  (7920−4250=3670; 31680−18170=13510). All three tiers KILLED, arithmetic exact.
* [C] **Complete palettes, six banked kill tiers** (gcd factor-out, cofactor=1, scan<1e7):
  27720: 42 (claimed 42 ✓, max prime 55441; 18481 = beyond-bank prime, lcm 9240);
  83160: 57 (claimed 57 ✓); 55440: 55 (claimed 55 ✓, max 332641 = receipt's 332641 ✓);
  65520: 56; 110880: 60; 138600: 62 (the last three are new certified anchors).
* **Boundary tiers N=1,2**: G=1, palette EMPTY — degenerate tiers behave; no seam crack.
* **T19 large-prime cap**: no S110 statement exists to audit (T19 vocabulary appears in
  no on-disk artifact). Certified truth: max palette prime across all six kill tiers =
  **332641** (27720 palette max = 55441). Any S110 cap must not exceed this, with certificate.

## 2. CRACK HUNTED

No mathematical crack in the 203 seam arithmetic: every checkable claim from the lineage
(kill factors, palette counts, palettes' completeness, boundary tiers) reproduces exactly.
The crack is **delivery**: the S110 attack on #203 is 0-for-7 on artifacts, so every
S110-specific claim (T16 S110 bank, T19 cap statement, pal_dlog ext JSON, Lean cover
statement fidelity) is UNVERIFIABLE. The #203 seam currently rests on the S107/S108/S109
lineage only (`TO-PUBLISH/LAX/lane-203-cover/`: WALL_ATTACK_S107_3.md, THE_ESCALATION_S108.md,
S109_palette_ext_output.txt — all numbers re-verified above where arithmetic-level).

## 3. LEAN AUDIT

`Erdos203CoverS110.lean` does not exist → statement fidelity check = N/A (nothing on disk).
Wave-wide smuggle sweep of the 11 existing S110 `.lean` files (rg `sorry|admit|native_decide|axiom`):
zero actual occurrences — all hits are self-declaring comments ("no sorry", "zero sorry").

## 4. REPAIRS (this round) — see DOUBTER_REPAIR.md

Created `p03-erdos-203/` with: `verify_bank_S110_doubter.py` (independent bank-verify,
replaces the absent `verify_bank_S110retry.py`), `DOUBTER_S110_receipt.txt` (all checks
pass), `DOUBTER_REPAIR.md` (delivery requirements for the attacker + certified anchors).

## 5. HARDENING NOTES

* "COMPLETE palette" claims must ship the cofactor-strip certificate (G stripped of all
  found primes leaves 1), not a bare scan — scan-only completeness is unfalsifiable glue.
* Kill factors must be printed as exact rationals (12845/9707), matched fractionally.
* Boundary tiers N=1,2 must be excluded from any bank (empty palette, no cover exists).
* T19 large-prime cap: certified bound = 332641 over the six banked tiers.
* The 27720-tier palette contains 55441 (lcm 27720) — any S110 bank must carry it, not
  only 18481, or the room/TC engine is fed a wrong palette.
