# DOUBTER — B-02 — FULL ASSAULT S110 — ERDŐS #1056 (event-class reconstruction)

Role: adversarial auditor. Date: this session. Target:
`TO-PUBLISH/FULL-ASSAULT-S110/p02-erdos-1056/` (expected contents: ATTACKER.md,
`FI_EventClass*.lean` ×3, `battery_eventclass.py`, `receipts_eventclass.txt`).

## THE PRIMARY FINDING — the attack is UNDELIVERED

The target directory did not exist until this audit created it. Exhaustive
workspace sweep (Glob + content Grep over `/home/z/my-project`, both sides,
including `erdos-weak-problems/`):

- `FULL-ASSAULT-S110/` contains only p09, p11–p20 — **no p02**.
- No file named `FI_EventClass*`, `battery_eventclass.py`,
  `receipts_eventclass.txt` exists anywhere.
- The only event-class artifact in the entire workspace is the S109 receipt
  `LAX/lane-09-ERDOS-1056-factorial-intervals/S109_eventclass_output.txt`
  (banked in ROUND-017), which the S110 wave was to rebuild upon.

**Exact crack: zero of the five named attacker artifacts shipped. No ATTACKER.md,
no battery, no receipt, no Lean. VERDICT on the B-02 WAVE-1 assault: RED —
UNDELIVERED.** The mathematical floor beneath it I then certified myself
(GREEN, below); the repair ledger is `DOUBTER_REPAIR.md`.

## 1. Independent re-run

IMPOSSIBLE as specified: `battery_eventclass.py` and `receipts_eventclass.txt`
do not exist — there is nothing to re-run and no receipt to compare against.
RED on delivery. In its place I ran my own battery (different method, below):
`doubter_eventclass.py`, receipt `receipts_eventclass_doubter.txt`, exit 0,
2.7 s, 670 primes.

## 2. Crack hunt — the Reconstruction Law and the register duality read-outs

**Method (independent of the S109 engine and of any unseen attacker battery):**
one direct forward factorial-chain walk per prime builds the FULL value table
`val[j] = j! mod p`, `0 ≤ j ≤ p−1`; classes are read off by SIGN × PARITY over
the lower half `2 ≤ j < m` (`m = (p−1)/2`) and every event is projected to the
full chain by DIRECT LOOKUP of the mirror value `val[p−1−j]`; the Wilson
pairing identity `val[j]·val[p−1−j] = (−1)^{j+1}` is used only as an emergent
cross-check, never to classify. Scope: ALL primes ≥ 5 below 5000 (669 primes)
plus the named witnesses 11, 17, 23, 71, 109, 599, 673, 3011, 27901, 52163,
2374649 (all primality-checked PRIME) — 670 primes total.

Results (receipt, engine-printed):

- **Reconstruction Law as relayed — TRUE on the plain channel, 1-band:**
  `mult(1) = 2 + c + 2A₊ + B` (B = B₊+B₋): **0 mismatches / 670 primes**;
  `mult(−1) = 1 + c′ + 2A₋ + B`: **0 mismatches**.
- **BAND SEAM (hardening note #1):** in the 0-band (j from 0, since 0! ≡ 1)
  the same law reads `mult(1) = 3 + 2A₊ + B₊ + B₋ + c` — 0 mismatches; the
  base-2 form is exactly the 1-band (j from 1). Both bands verified; the
  difference is precisely the `0!` hit.
- Wilson pairing identity over ALL j: 0 violations. Mirror lookups of every
  classified event: 0 violations. Class projections vs direct extra counts:
  0/0. Forced floor {0,1,p−2} ⊆ hits, midpoint dichotomy, band consistency:
  0/0/0.
- **Boundary p = 5 (minimal band): laws hold** (0-band mult(1)=3, 1-band=2,
  mult(−1)=1; m=2 gives √−1, c=c′=0). p=3 correctly excluded: the forced
  triple collapses (p−2 = 1). The p ≥ 5 band is exact.
- **The six register duality read-outs — ALL CONFIRMED on ground truth:**

  | p | claim | ground truth (A₊, A₋, B₊, B₋, c, c′) | check |
  |---|-------|--------------------------------------|-------|
  | 17 | A₊+spine | 1,0,0,0,0,0 → mult(1)₁b=4 | ✓ |
  | 23 | c+2B | 0,0,2,0,1,0 → mult(1)₁b=5 | ✓ |
  | 71 | 3A₋ | 0,3,0,0,c=1 → mult(−1)=7 | ✓ |
  | 3011 | 4A₊ | 4,0,0,0,0,c′=1 → mult(1)₁b=10 | ✓ |
  | 52163 | 4A₊+B+c | 4,0,1,0,1,0 → mult(1)₁b=12 | ✓ |
  | 2374649 | 5A₋+3B | 0,5,1,2,0,0 → mult(−1)=14 | ✓ |

  (At 71 the c=1 midpoint event sits on the +1 channel; at 3011 a c′=1 sits
  on the −1 channel — invisible to the respective read-outs, noted so no
  future statement over-claims an "empty" opposite channel.)
- **k-witness table cross-check (THE_LIST §S030):** all ten banked
  smallest-witness max-visit counts reproduced (11→3, 17→4, 23→5, 109→6,
  71→7, 673→8, 599→9, 3011→10, 27901→11, 52163→12), and 2374649's banked
  k=13 witness CONFIRMED: max residue visit = 14, realized ON THE −1 CHANNEL
  (`mult(−1) = 14 = 1 + 2·5 + 3`, exactly the `5A₋+3B` read-out; its +1
  channel is only 5). Hardening note #2: any future Lean statement of the
  k=13 witness must name the channel/value — at 2374649 the 14-visit value
  is −1, not +1.

## 3. Lean audit

No `FI_EventClass*.lean` files exist — the sorry/admit/native_decide sweep
ran on the problem dir and returned NO_LEAN_FILES_PRESENT. There are no
attacker statements to check for fidelity against the informal claims.
The "PCL/EMM un-mounted" honesty claim: the only surviving statements of it
are ROUND-017 §2/#1056 and the S109 receipt R6 (register channel
definition-blocked; PCL/EMM stay un-mounted). My battery rebuilds nothing
register-side either, so the claim is consistent with the record and with
this floor — but it is UNVERIFIABLE at the S110 layer because the attacker
shipped nothing. Hardening note #3: the read-outs' "register duality" label
is structural decomposition on the PLAIN channels; calling it "register"
without rebuilding the register's own definitions would over-claim — the
S109 R6 falsification of any plain/register identification stands.

## 4. VERDICT

- **B-02 WAVE-1 assault: RED — UNDELIVERED.** Exact crack: target directory
  and all five named artifacts absent from the entire workspace.
- **Mathematical floor (laws, read-outs, k-table): independently GREEN**
  — `B02_DOUBTER_INDEPENDENT_GREEN_ATTACKER_ARTIFACTS_ABSENT`, receipt
  `receipts_eventclass_doubter.txt`, 670 primes, 0 violations anywhere.
- Repair executed: see `DOUBTER_REPAIR.md`. The attacker still owes
  ATTACKER.md, `FI_EventClass*.lean` ×3, `battery_eventclass.py`,
  `receipts_eventclass.txt` — now buildable on a certified floor, with the
  band/channel conventions fixed by the hardening notes above.
