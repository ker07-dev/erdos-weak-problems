# ENGINE.md — E-15 consolidated engine sweep, Erdős #1073 (FULL-ASSAULT-S110)

Every battery in this directory executed sequentially with `python3`; exit codes captured.
All receipts regenerated this sweep: `receipts1073front.txt`, `doubter1073receipt.txt`,
`receipts1073synth.txt`, `ext1073receipt.txt`.

| name | checks | verdict | wall |
|---|---|---|---|
| battery1073front.py (A-15 front layer, dual-method, X=10^5, W131@10^6) | 10 | GREEN | 0.3 s |
| doubter1073.py (B-15 independent audit: Methods I/II + brute, X=10^5) | 24 | GREEN | 2.2 s |
| battery1073synth.py (D-15 hybrid laws S1/S2/S3, census X=10^6, strata) | 16 | GREEN | 3.1 s |
| ext1073.py (E-15 cheap extension) | 8 | GREEN | 0.5 s |

**Total checks: 58.** Total engine wall: 6.1 s. Exit codes: 0 / 0 / 0 / 0.

Check inventory:
- front: T28 set identity, T28 ordered equality, L1 sharp window, L2 gap-3, L3 portrait,
  L4 front master, L5 saturation, Method A/B cross-check (0 mismatches), C2 W131
  (131 pairs, 0 failures, unique in-window witness), witness-histogram master.
- doubter: Method I == Method II, saturation 0, A(10^4)=28, A(10^5)=60, new-member
  list exact, L1, L2+uniqueness, L3, L4, TIGHT 25|4!+1, TIGHT 169|12!+1, 4! mod 25,
  12! mod 169, 563²|562!+1, BRUTE window 0, BRUTE agreement, RATIO 0/734, T28 set,
  T28 ordered, W131 0 failures, Wilson squares (25,4)/(169,12)/(316969,562) ∈ W131,
  histogram match.
- synth: H2 Brown channel {4,5,7}, H1 Wilson primes {5,13,563}, gap-3 in strata,
  Wilson dual, stratum flat 10^6→10^8, census A(10^6)=131, max-witness master,
  multi-witness 0, Method B dual (all 131), window n<p, Wilson witness = p−1,
  census==walk cross-check, off-wall 2209 dual, off-wall 375769 dual, A(10^4)=28,
  A(10^5)=60.
- ext: A(2·10^5) consistency, L1, L4, uniqueness, gap-3, Method B dual, Wilson-square
  2209=47² (exact+incremental), Wilson-square 375769=613² (exact+incremental).

## Extension (cheap, new honest data)

- **Partial A(2·10^5) census = 76** (A(10^5)=60 + 16 new members, first
  106507, 107519, 107587, 118523, …, 194107). All window laws (L1/L4, uniqueness,
  gap-3) hold on the new stratum; Method B dual: 0 mismatches.
- Wilson squares re-verified dual-method: 47² = 2209 | 23!+1 and
  613² = 375769 | 229!+1 (exact big-int AND incremental modular, both True).

Engine status: **ALL GREEN.**
