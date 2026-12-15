# DOUBTER_REPAIR.md — B-03, Erdős #203, FULL-ASSAULT-S110
Verdict RED: the S110 WAVE-1 attack on #203 was never delivered (0/7 artifacts on disk).
The doubter repaired what an auditor can repair — the verification harness and the
certified mathematical anchors — and defines the attacker's mandatory re-delivery.

## Delivered by the doubter (fixed files, in `p03-erdos-203/`)

1. `verify_bank_S110_doubter.py` — independent bank-verify engine (replaces absent
   `verify_bank_S110retry.py`). Own route: exact gcd(2^N−1,3^N−1) big-int arithmetic,
   cofactor-strip completeness certificates, order-law cross-check, kill-tier
   budget arithmetic, boundary tiers.
2. `DOUBTER_S110_receipt.txt` — run receipt; ALL CHECKS PASS (exit 0).
3. `DOUBTER.md` — audit record.

## Certified anchors (the S110 wave MUST reproduce these exactly)

* T16 kill tiers (S107_3 lineage numbers, arithmetic certified): 27720: M_min 3670,
  TC 19414/7, kill factor 12845/9707; 83160: 3670, 8990/3, 1101/899; 55440: 13510,
  12458, 6755/6229.
* Complete palettes (cofactor=1 certificates): 27720→42 primes (max 55441, incl. 18481);
  83160→57; 55440→55 (max 332641); 65520→56 (max 131041); 110880→60; 138600→62 (max 110251).
* T17 law: palette(N) = prime divisors of gcd(2^N−1,3^N−1) ⇔ {p : lcm(ord_p2,ord_p3) | N}.
* Boundary: N=1,2 palettes empty; degenerate tiers excluded from any bank.
* T19 large-prime cap: certified max palette prime over all banked tiers = 332641.

## Mandatory attacker re-delivery (p03-erdos-203/)

1. `ATTACKER.md` — wave manifest, tier table, kill factors as exact rationals.
2. `kill203_S110.py` + `S110_output.txt` — the kill battery; must re-emit the six
   banked tiers with the anchors above and must strip gcds (completeness certificate),
   not scan-only.
3. `verify_bank_S110retry.py` + `S110retry_receipt.txt` — the bank-verify re-run
   (or adopt `verify_bank_S110_doubter.py` verbatim as the verifier).
4. `pal_dlog_ext_S110.json` — extended discrete-log palette; must contain 55441 in the
   27720 rows (not just 18481) and 332641 in the 55440/110880 rows.
5. `Erdos203CoverS110.lean` — statement fidelity: the cover statement must be the #203
   problem (m coprime to 6 such that 2^k 3^l m + 1 composite for all k,l ≥ 0), zero
   sorry/admit/native_decide/axiom, CI-only elaboration (never compiled locally).

## Standing order

Until the five artifacts above land and reproduce the anchors, the #203 seam of
FULL-ASSAULT-S110 is graded UNVERIFIED; its mathematical credit rests with the
S107–S109 lineage, which this doubter re-certified exactly.
