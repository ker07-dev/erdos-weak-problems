# DOUBTER_REPAIR.md — B-01, FULL-ASSAULT-S110, ERDOS #939 square-w filter

Verdict was RED (the WAVE-1 attack artifacts did not exist — nothing to
re-run). Repair executed in-round; every file below is new and every claim
below was verified by the DOUBTER's own independent battery before writing.

## Claim-by-claim verification (method independent of the attacker lineage)

| Claim (S110 wave-1) | DOUBTER verification | Status |
|---|---|---|
| Inhabitant (5, 2, 15) on lane D = 3125 | n = 1 row (x, z, w) = (5, 2, 225); 5⁴ + 3125·2⁴ = 15⁴ = 50625 exact; a = 625, b = 50000, c = 50625 all 4-powerful; w = 15² square | TRUE |
| gcd corrections {1, 2, 1, 1, 1} | G2 = gcd(ord_p(P)) over p ∈ {13,17,19,23,29,31,37,41} per lane = [1, 2, 1, 1, 1]; ords 40/40 byte-equal to S109 receipt | TRUE |
| S109 G-line {2, 4, 2, 2, 2} | G1 = gcd(#E(F_p)) reproduced by brute-force point counting, 40/40 byte-equal | TRUE (relabeled: it is the group-order line, not the order-of-P line) |
| Collar laws on the seam | gcd(z, w) = 1 and the rad(D) ⟺ gcd(x, w) law asserted on every accepted row, all five lanes, n = 1..120 — zero failures | TRUE |
| Non-torsion certificates | mP ≠ O over exact Q for all divisors m ≤ 12 of G1 ∪ G2 per lane | TRUE |
| S109 "0 square-w hits per lane" | FALSE as a seam statement — window n = 2..120 excluded the n = 1 generator row; the corrected window finds exactly 1 hit (the inhabitant) | CRACK (window bug) |

## Files created (the repair)

- `ATTACKER.md` — the S110 wave-1 kill document (inhabitant, G-line
  corrections, collar laws, scope honesty).
- `battery_s110_939sqw.py` — independent battery: brute-force #E(F_p)
  counting, own affine addition laws (F_p and exact Q), own order loop
  (bounded by #E(F_p) + 1), square-w window n = 1..120, digit cap 30000,
  `sys.set_int_max_str_digits(1000000)`.
- `receipts/battery_receipt.txt` — GREEN run, elapsed 4.2 s.
- `Erdos939SqW.lean` — theorem layer: exact closed-numeral theorems only
  (norm_num-checkable); sieves labeled and receipt-pointed. No
  sorry/admit/native_decide/axiom. Not compiled locally (per law).
- `DOUBTER.md` — the audit report (RED-as-found → repaired; cracks,
  verification, hardening).

## Residual risk (honest)

- Erdos939SqW.lean is compile-unverified (local Lean compilation is
  forbidden by law); all its statements are closed-numeral identities whose
  truth is machine-confirmed by the Python battery, and whose proofs are the
  canonical `norm_num` — the lowest-risk Lean content class.
- The finite-window walks (n = 1..120) are evidence only; the per-D
  square-w sub-family's Faltings-finiteness is the banked dimension law and
  stays outside this lane's claims.
- The inhabitant does not touch #939's pairwise-coprime core (gcd(a, b) =
  625): the open question is unaffected; the r = 4 random-scale lane remains
  dead per the banked density law.
