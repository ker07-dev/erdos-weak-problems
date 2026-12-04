#306 STATUS_F2 — R13-J round (lane: F2 sufficiency). English only.

## Verdict of the round

- **THE JUNCTURE CLOSED (prior, restated + generalized):** validity = squarefree-n.
  THEOREM A (COMPLETE_PROOF_F2.md §2) proves UNIVERSALLY: any sum of reciprocals of
  distinct squarefree semiprimes has squarefree reduced denominator — so the parent
  NO (1/4, 3/4, every non-squarefree-b fraction) holds at ANY term count. The F2
  cell (a/b reduced, 0 < a/b < 1, b squarefree) is exactly the maximal candidate class.
- **THE F2 SUFFICIENCY LAW (universal): NOT CLOSED.** No claim of the universal
  converse this round. What landed instead — the strongest provable package:
  THEOREM B (amicable prime-pair split, a=1), THEOREM B' (general-numerator split),
  THEOREM C (window pair e-ratio law), THEOREM D' (subset-e prime split law for
  squarefree composites — the composite-b cell), LEMMA E (disjoint-union closure).
  All proofs complete in COMPLETE_PROOF_F2.md §2–§7.
- **Witness bank: 903 F2 fractions** (181 banked prior + 722 NEW), every one
  dual-verified (representation search ∥ structural certificate). Theorem-B law:
  139/139; B': 67/67; D': 522/522; C: 56/56; banked-46 re-verified 46/46.
- **1/105 CRACKED BY LAW** (engine-capped, then Theorem D' delivered
  1/105 = 1/213 + 1/355 + 1/497). Engine-cracked: 1/13 (5 terms), 1/37, 1/61
  (5 terms each), 1/53, 1/67 (7 terms), 1/73 (5 terms), 15/31, 1/31, 2/37, 5/42.

## Triage table

| Front | State | Evidence |
|---|---|---|
| Necessity (validity = squarefree-n) | CLOSED (universal, Theorem A) | proof §2 |
| Prime-split cell (3-term, a=1) | CLOSED for 139 primes < 2000 (law B); residual map: 164 primes | battery Part 1 |
| Numerator-split cell (a≥2, prime m) | CLOSED for 67 instances < 1000 (law B') | Part 1b |
| Composite-b cell (squarefree m) | 522 law-instances ≤ 5000 (law D'); incl. 1/42, 1/105 | Part 1c |
| Window/pair structure | law C (e-ratio identity) | Part 2 |
| Residual primes ≥4-term | 1/13, 1/37, 1/53, 1/61, 1/67, 1/73 cracked (5–7 terms); rest OPEN | Part 3/3b |
| 2/105, 1/210, 29/31 | OPEN (engine-capped this round) | Part 3b |
| The UNIT 1 = Σ 1/n_i | OPEN (prior: DFS exhausted windows ≤ 53; outside F2 cell) | prior STATUS.md |

## Approach registry

| Family | Status | Note |
|---|---|---|
| Greedy + backtracking (Engine G) | works for numerator-2/small boards | 2/37, 5/42 |
| Pair-window remainder DFS (Engine W) | cracked 1/13, 1/31, 15/31, 1/53, 1/67, 1/73 | windows 11–29 |
| Micro-window exhaustive (3b) | cracked 1/37, 1/61 (5-of-6-pair pattern) | S={3,11,29,37}-type |
| Certificate laws B/B'/D' | the parametric families | universal proofs |
| Sylvester-style greedy for unit fractions | DEAD (numerators blow up) | hunt306 round 1 |
| 1/m = 1/(ma)+1/(mb)+1/(ab) with composite m | DEAD (ma not semiprime) | §3 scope note |

## Next actions (for the next round)

1. 2/105, 1/210, 29/31: MITM (meet-in-the-middle) over pair-windows 31–47 —
   the W56-documented round-2 path; 29/31 also via complement mode at window 41.
2. Residual primes (164 < 2000): classify the 5-of-6-pair pattern
   (1/37 with S={3,11,29,37} minus pair (3,11)) into a fourth universal law if
   the pattern persists — candidate: "the dropped-pair window law".
3. The UNIT: staged disjoint windows / LP (prior round-2 plan).
4. Formalization: Theorems A/B/B'/C/D' into Erdos306.lean (decide-certs for the
   139 B-instances are within kernel bounds; the algebraic proofs are
   `omega`-style one-liners).

Battery: battery306f2.py (GREEN, 7.3s), output battery306f2_out.txt.
Mirrors: /home/z/my-project/TO-PUBLISH/LAX/lane-306-F2/.
