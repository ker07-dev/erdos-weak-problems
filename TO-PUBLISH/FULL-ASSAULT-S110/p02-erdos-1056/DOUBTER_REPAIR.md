# DOUBTER_REPAIR — B-02 — FULL ASSAULT S110 — ERDŐS #1056

## The crack (what was repaired)

The WAVE-1 attack on #1056 was **UNDELIVERED**: the target directory
`TO-PUBLISH/FULL-ASSAULT-S110/p02-erdos-1056/` did not exist, and none of the
five named attacker artifacts (ATTACKER.md, `FI_EventClass*.lean` ×3,
`battery_eventclass.py`, `receipts_eventclass.txt`) existed anywhere in the
workspace (verified by exhaustive Glob + content Grep, both repo sides; the
only event-class artifact anywhere is the S109 receipt
`LAX/lane-09-.../S109_eventclass_output.txt`). Nothing to re-run, nothing to
Lean-audit. Doubter verdict: RED.

## The repair (files built — the certified floor)

1. `doubter_eventclass.py` — the doubter-built independent verification
   battery. Method distinct from the S109 engine: direct forward
   factorial-chain walk per prime; full value table `val[j] = j! mod p`;
   classes by sign × parity over the lower half `2 ≤ j < m`, each event
   projected by DIRECT LOOKUP of the mirror value (the Wilson pairing
   identity used only as an emergent cross-check, never to classify);
   direct counts vs class formulas is the law test. Pure python3, zero
   third-party imports.
2. `receipts_eventclass_doubter.txt` — engine-printed receipt, exit 0,
   2.7 s, 670 primes (ALL primes ≥ 5 below 5000 + witnesses 11, 17, 23, 71,
   109, 599, 673, 3011, 27901, 52163, 2374649).

**Certified by the repair run:**
- Reconstruction Law (1-band, B = B₊+B₋): `mult(1) = 2+c+2A₊+B`,
  `mult(−1) = 1+c′+2A₋+B` — 0 mismatches / 670 primes; 0-band dual
  (`mult(1) = 3+2A₊+B₊+B₋+c`) — 0 mismatches (the band seam is the `0!` hit).
- All six register duality read-outs CONFIRMED with exact class vectors:
  17 = A₊+spine; 23 = c+2B; 71 = 3A₋ (mult(−1)=7); 3011 = 4A₊;
  52163 = 4A₊+B+c (mult(1)₁b=12); 2374649 = 5A₋+3B (mult(−1)=14).
- k-witness table (THE_LIST §S030) fully reproduced, including 2374649's
  banked k=13 = max-visit 14, realized on the −1 channel.
- p=5 minimal band holds; p=3 correctly excluded; p ≥ 5 band exact.
- PCL/EMM: still un-mounted; the register's own channel definitions remain
  definition-blocked (S109 R6 stands — nothing here rebuilds them, nothing
  fabricated).

## Deliberately NOT fabricated

- No `FI_EventClass*.lean` written by the doubter: Lean authored without any
  compile path here would be an unverifiable statement layer — exactly the
  class of wound this audit hunts. The attacker owes those three files, with
  the channel/band conventions fixed by DOUBTER.md's hardening notes
  (0-band base 3 vs 1-band base 2; B = B₊+B₋ merged or split — stated;
  k=13 witness names its channel/value; the 71/3011 midpoint events on the
  opposite channels are real and must not be silently implied empty).
- No ATTACKER.md written: the attacker's claim ledger is the attacker's debt.

## Standing debt (for the wave ledger)

- B-02 attacker delivery: ATTACKER.md + `FI_EventClass*.lean` ×3 +
  `battery_eventclass.py` + `receipts_eventclass.txt`, now buildable on this
  certified floor.
- Any future register-channel work must FIRST rebuild the register's own
  definitions from its surviving lines (ROUND-017 pointer #4) — identifying
  them with the plain chain is the falsified route (S109 R6).
