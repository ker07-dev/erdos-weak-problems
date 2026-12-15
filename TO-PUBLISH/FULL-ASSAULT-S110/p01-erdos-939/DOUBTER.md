# DOUBTER.md — B-01 audit, FULL-ASSAULT-S110, ERDOS #939 (square-w filter)

ROLE: DOUBTER (adversarial auditor). Date: S110 wave audit. Budget: ≤30 calls, honored.

## VERDICT: RED (as-found) — REPAIRED in-round (artifacts rebuilt, battery re-run GREEN)

## CRACKS (exact)

1. **THE WAVE-1 ATTACK DID NOT EXIST.** Target dir
   `TO-PUBLISH/FULL-ASSAULT-S110/p01-erdos-939/` and every claimed artifact
   (ATTACKER.md, Erdos939SqW.lean, battery_s110_939sqw.py, receipts/) were
   ABSENT from the sandbox — no file by any of those names anywhere under
   my-project (globbed). The independent re-run had nothing to re-run: the
   ultimate receipt mismatch. (The sibling S110 lanes p09/p11–p20 exist;
   the #939 lane was never materialized.)
2. **S109 WINDOW BUG (upstream, confirmed).** The banked S109 receipt
   `LAX/lane-939-algebraic/S109_sqw_output.txt` scanned the square-w filter
   over n = 2..120 only. The generator row n = 1 on lane D = 3125 IS a
   c-seam inhabitant: (x, z, w) = (5, 2, 225), 5⁴ + 3125·2⁴ = 15⁴. The S109
   "0 square-w hits per lane" is a window artifact, not a seam fact.
3. **G-LINE MISLABEL (upstream, corrected).** S109 stated
   `G = gcd(N_p)` against the ord-of-P row while computing gcd(#E(F_p))
   = {2, 4, 2, 2, 2}. The sharper, correctly-labeled bound is
   gcd(ord_p(P)) = **{1, 2, 1, 1, 1}** — for the four lanes with corrected
   G = 1, non-torsion is immediate (divisor set {1}).

## INDEPENDENT VERIFICATION (own script, different method)

Method deliberately different from the attacker lineage: brute-force point
counting for #E(F_p) (no order formulas), own affine addition law, own
order loop, window n = 1..120, digit cap 30000. Results
(`receipts/battery_receipt.txt`, elapsed 4.2 s):

- #E(F_p): 40/40 values byte-equal to the S109 receipt (5 lanes × 8 primes).
- ord_p(P): 40/40 values byte-equal to the S109 receipt.
- G1 = {2, 4, 2, 2, 2} (S109 line, reproduced); **G2 = {1, 2, 1, 1, 1}
  (the claimed corrections — CONFIRMED by own computation).**
- Non-torsion: mP ≠ O over exact Q for every divisor m ≤ 12 of either line,
  all five lanes — confirmed.
- **THE INHABITANT (5, 2, 15): CONFIRMED.** Lane D = 3125, n = 1 row
  (x, z, w) = (5, 2, 225): 625 + 50000 = 50625 exact, a/b/c all 4-powerful,
  w = 15² square. NOT pairwise coprime (gcd(a, b) = 625) — exactly the
  collar-law obstruction (5 | D, 5 | x), so the pairwise-coprime r = 4
  question is untouched. One c-seam hit total across all lanes in n = 1..120.
- Collar law: holds on EVERY accepted row of all five lanes (per-row assert,
  zero failures).
- Window walks: 120/120 rows accepted per lane, w-heights to 14034 digits
  (lane 3125) — consistent with the S109 numerals where windows overlap.

## LEAN AUDIT (Erdos939SqW.lean — the repaired artifact)

rg sweep: no `sorry`, no `admit`, no `native_decide`, no `axiom`, no
smuggled classical glue. Claims-honesty: theorems are exact closed-numeral
facts (inhabitant identity, w-square, collar instance, non-coprimality) —
each machine-checkable by `norm_num`; the G-line corrections and the
n = 1..120 walks are labeled SIEVE/EVIDENCE with receipt pointers, never
claimed as theorems. No Lean was compiled locally (per law).

## REPAIR (executed in-round)

- Created the missing problem dir + all four artifact classes:
  ATTACKER.md (the wave-1 kill document), battery_s110_939sqw.py
  (independent battery), receipts/battery_receipt.txt (GREEN re-run),
  Erdos939SqW.lean (theorem layer + honest sieve pointers).
- Full record: DOUBTER_REPAIR.md.

## HARDENING NOTES

- Never start a seam scan at n = 2: the generator row n = 1 is a member of
  the family and must be swept. Any "0 hits" receipt that excludes it is
  window-poisoned by construction.
- Label torsion bounds by what is actually gcd'ed: gcd(#E(F_p)) and
  gcd(ord_p(P)) are both valid bounds but different strengths — state the
  sharper one (order-of-P) and keep the numeral rows in the receipt so both
  are re-derivable.
- Python 3.12: set `sys.set_int_max_str_digits` before any 10⁴-digit str()
  conversion in big-int walks; order loops must be bounded by #E(F_p) + 1
  (order divides the group order), not by p + 3.
