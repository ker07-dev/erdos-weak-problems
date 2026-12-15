# DOUBTER.md — FULL ASSAULT S110, p07 (B-07): adversarial audit of the A-07 attack

Doubter role, Erdős-weak-problems campaign, round FULL-ASSAULT-S110. Target:
`/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p07-erdos-686/` (ATTACKER.md,
Erdos686AllK.lean, battery686ak.py, battery686ak_output.txt). Independent
re-run + crack hunt + Lean audit. Budget law respected.

## 1. INDEPENDENT RE-RUN
`python3 battery686ak.py` re-executed: output byte-identical to the receipt
`battery686ak_output.txt` (only the elapsed-time line differs, 1.0s both runs).
BATTERY686AK_ALL_GREEN reproduced (26 checks). Artifact copies verified
byte-identical pre-audit: lane-05 (Erdos686AllK.lean, battery686ak.py,
battery686ak_output.txt) and the repo CI copy
erdos-weak-problems/problem686-pell-ratio/Erdos686AllK.lean.

## 2. INDEPENDENT VERIFICATION (`doubter686ak.py` → `doubter686ak_output.txt`, DOUBTER686AK_ALL_GREEN)
Disjoint grids and disjoint code paths (factorial-ratio ∥ loop products; fresh
(k,n,c) and (a,b,x) nodes the battery never touches):
- **All-K All-N law, both forms** (m = n + P_k(n) and m = n + lcm(n+1..n+k)):
  198 + 70 fresh cells, k ≤ 50 — every window factor divides L, quotient
  integral, closed form N = ∏(L/(n+i)+1) exact, m ≥ n+k, N ≥ 2^k. HOLDS.
- **Split identity** P_{a+b}(x) = P_a(x)P_b(x+a): 14 fixed large nodes
  (incl. (13,29,10^6), (20,31,999), (1,40,17)) + 600 randomized. HOLDS.
- **c-family** m = n + c·P_k(n): 126 fresh (k,n,c) cells. HOLDS.
- **k=8 tower**: 4-run quotients; 1060501·318655·151981·88796 =
  4560521631311492951780 = P₈(2521)/P₈(1) (factorial-ratio path) = 1102²·R,
  R = 5·13·79·97·101·281·421·631 non-square. HOLDS.
- **N16 99-digit literal** = P₁₆(12252241)/P₁₆(1), loop path ∥ split cross-path
  (P₁₆(x) = P₈(x)P₈(x+8)). HOLDS.
- **Power ladder**: Λ_a = lcm(1..2^a+1), a=1..6 table + closed recurrence
  Λ_{a+1} = lcm(Λ_a, 2^a+2..2^{a+1}+1) + witnesses (sizes, N ≥ 2^{2^a}). HOLDS.
- **k=5 square census t ≤ 600, n ≤ 600**: re-derived by exhaustive
  m-enumeration (independent method — no root-matching): m ≤ 7787 implied by
  the band cap 360000·P₅(600), all admissible n scanned: **0 witnesses**.
  The attacker's census is confirmed by a disjoint method.
- **N=4**: not representable in the box k ≤ 8, n ≤ 30, m < 1600 — consistent
  with the declared "smallest undetermined N = 4" seam.
- **Construction-N non-squareness**: product form k ≤ 48, lcm form k ≤ 40 —
  no squares (the ATTACKER's seam claim about the lcm form is accurate).
- Ladder rung witnesses (61,1)/(421,1)/(841,1) and composed k=4 receipts
  (241,1)/(47,2)/(74,18) re-verified verbatim.

## 3. LEAN AUDIT
rg smuggle scan (`sorry|admit|native_decide|axiom|unsafe|extern|implemented_by`):
**0 hits**. All numeric receipts are kernel `decide`, none `native_decide`.
Imports resolve: Arsenal.ErdosTernary2.Basic / Arsenal.CardinalWorlds /
Arsenal.CardinalWorldsV2 exist in the repo with the cited symbols
(carryAtPos_bound, carryAtPos_one_exact, v2r_ternary_scaling, packet_add,
gstThreeWorldExponentialPacketS, isTernaryDigit). Proof architecture sound:
dvd_window → Pk_shift → erdos686_allk/cfamily (pure induction + ring/omega);
Pk_split → Pk_compose → tower8_split (6 splits + decide run). Statement
fidelity of every THEOREM vs the writeup: exact (RepK is the GK predicate,
n ≥ 1 in-house reading declared, sizes and 2^k ≤ N as claimed). Never compiled
locally per campaign law (CI-only).

## 4. CRACK FOUND (one, exact)
**C1 — the "FIRST witness" superlatives are FALSE.** Under the front's own
k-witness definition (n ≥ 1, m ≥ n+k, P_k(m) = N·P_k(n)):
- k=5: **(m,n) = (6,1), N = 77** (7·8·9·10·11 = 77·2·3·4·5·6) — 31 n=1
  witnesses exist with m < 61; "THE FIRST k=5 WITNESS of any kind: (61,1)"
  (Lean edge5 docstring, battery T4 header, ATTACKER.md, writeup §2/§7) is false.
- k=6: (8,1), N = 429 — smaller than (421,1). "First k=6 witness" false.
- k=7: (9,1), N = 1430 — smaller than (841,1). "First k=7 witness" false.
- k=8: (10,1), N = 4862 (11·12·…·18 = 4862·2·3·…·9) — and **1860** n=1
  k=8 witnesses with m < 2521. "THE FIRST k=8 WITNESS OF #686 — (2521,1)"
  (writeup §5.1 heading, Lean ladder8/rep8 docstrings) is false.
The (61,1)/(421,1)/(841,1)/(2521,1) values are the LADDER rungs m = 1+Λ_k —
genuine witnesses, but not first. Every Lean THEOREM remains TRUE (edge5/6/7,
ladder8, tower8_split, rep5/6/7/8 all re-verified); the falsity lives in the
prose superlatives only. Root cause: the banked R13-D writeup minted the
superlative ("first witness of any kind ON THIS FRONT" — a front-ledger
statement dressed as a mathematical minimality claim); WAVE-1 propagated it
into the battery header and the Lean docstrings.

## 5. REPAIRS APPLIED (in-round, this doubter)
- `Erdos686AllK.lean`: all "FIRST witness" docstrings corrected to "ladder
  rung (not the first)"; §5b added — the TRUE first witnesses as Lean decide
  receipts: `edge5t` (Pk 5 6 = 77·Pk 5 1), `edge6t` (429), `edge7t` (1430),
  `edge8t` (4862) + `rep5t/6t/7t/8t` (RepK with sizes). Now 34 decide-receipts.
- `battery686ak.py`: T4 docstring corrected; **T4b added** (true first
  witnesses (6,77),(8,429),(9,1430),(10,4862), dual + sizes) and **T4c added**
  (n=1 witness counts strictly below each rung — all > 0). Re-run:
  **BATTERY686AK_ALL_GREEN, 28 checks** (was 26); receipt regenerated.
- `ATTACKER.md`: NEW-LAWS wording fixed ("ladder rungs … NOT the first
  witnesses"); SEAMS bullet added documenting the crack and repair; FILES and
  VERDICT updated with the doubter line.
- Lane + repo copies re-synced byte-identical (verified by diff).
- The banked R13-D writeup `COMPLETE_PROOF_ALLK.md` (lane-05) §5.1 heading and
  §7 table still carry the false superlatives — flagged here for the lane
  owner; not edited by the doubter (prior-round banked artifact).

## 6. VERDICT
**RED → repaired in-round.** Crack C1 (false "FIRST witness" prose,
mathematically refuted by (6,1)N=77 etc.) is the only crack found; the
entire mathematical content of the attack — All-K All-N law (both forms),
k-composition law, c-family, k=8 tower, power ladder, k=5 square-census band,
construction-N non-squareness — is TRUE and independently re-verified with
disjoint methods (DOUBTER686AK_ALL_GREEN), and the Lean kernel carries zero
smuggles. Post-repair state: GREEN (record corrected; true first witnesses
now Lean- and battery-certified; copies synced; CI compile remains the one
outstanding gate, as designed by the campaign).

## 7. HARDENING NOTES (for the next round)
1. Patch the banked COMPLETE_PROOF_ALLK.md §5.1/§7 superlatives at the lane.
2. Promote the true-first-witness minimality to Lean (for k=5: ∀ m < 6 … or
   the n=1 minimality statement) instead of relying on prose; `decide` scans
   can close k=5/6/7 minimality in one line each.
3. The All-K law's closed form N = ∏(P_k(n)/(n+i)+1) is battery-verified but
   not stated in Lean (Pk_shift produces an existential Q); mint the explicit
   closed-form variant next round.
4. The k=5 square-classification emptiness (t ≤ 600, n ≤ 600 band) is now
   confirmed by two disjoint methods — a natural target for a Lean absence
   proof over a finite boxed band.
