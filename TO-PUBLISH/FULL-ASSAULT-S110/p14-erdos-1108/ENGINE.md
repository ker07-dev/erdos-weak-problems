# ENGINE.md — E-14 / ERDŐS #1108 — CONSOLIDATED ENGINE SWEEP (FULL ASSAULT S110)

Runner: `engine_run.py` — executes each battery .py unmodified (a pure
invocation counter `__C__[0] += 1` is injected as the first statement of the
check/ck function body at run time; zero math/logic change). Full outputs
banked under `receipts/engine_run_<name>.txt`. Extension: `engine_ext_p14.py`.

| battery | role | checks | verdict | wall |
|---|---|---|---|---|
| battery_p14.py | ATTACKER — spine laws L1–L5, dual-method, gray-code census 24/25/26 | 892,695 | PASS — ZERO FAILURES | 74.8 s |
| doubter_p14.py | DOUBTER — independent MITM census N=20..28, adversarial lists 0..80 | 232,240 | PASS — ZERO FAILURES | 2.0 s |
| battery_p14syn.py | SYNTHESIZER — WEM-gate, LD-channel, Erdős–Selfridge tail atoms | 54,822 | PASS — ZERO FAILURES | 0.5 s |
| engine_ext_p14.py | ENGINE EXTENSION — MITM census N=29 and N=30 | 220 | PASS — ZERO FAILURES | 0.4 s |

**TOTAL CHECKS: 1,179,977 — ALL GREEN (zero failures, zero non-zero exits).**

## Extension (cheap): MITM census at N=29 and N=30

Meet-in-the-middle (bottom {1..13} × top {14..N}, value→mask dicts with
collision asserts, isqrt stepping) pushed two seams beyond the banked
gray-code census (≤26) and the doubter range (≤28):

- exactly **15 squares** at N=29 and at N=30 — no new square up to max element 30;
- new-vs-banked: `[]` at both N; max-element set `[1,3,4,5,6,7,8,9,10,15]`;
- zero duplicate representations (global factorial subset-sum uniqueness);
- every hit re-verified: reconstruction, full cascade v2(Σ)=Lam(j0)+v2(C),
  L1 spine s2(j0)+2·v2(r)=2·j0+v2(C), L3 classification content, L5 occupancy.

## Banked facts reproduced this sweep

- 200,000 random factorial lists, dual-method (direct isqrt vs cascade):
  cascade, classification iff, occupancy parity — 1,910 random squares all
  satisfying the spine law; adversarial 0..80 lists: 72 squares, all green.
- Exhaustive subset families {1..13} and {0..12} (12,286 subsets) with
  k=2..5 kth-power classification and k-spine laws.
- CENSUS-24/25/26 (gray-code): exactly 15 squares, max-element set
  [1,3,4,5,6,7,8,9,10,15], no new max in [16,24].
- Doubter MITM N=20..28: exactly the banked 15 squares with exact subsets;
  occupancy-gate claim (144, 5184 the only j0>0 squares, both j0=2 full pair).
- Synthesizer: Wilson + Euler-criterion + Legendre-1808 parents verified;
  min-prime channel exact pin on 20,000 lists; WEM forbidden minima
  (b=p−1, p≡3 mod 4) kill 4,600 constructed lists; LD parity channel on all
  exhaustive subsets and random squares; prime-tower corollary (120 towers,
  all even); Erdős–Selfridge tail atoms power-free for k=2..5 (3,600 atoms);
  bracket classification (3,072 instances); full-pair channel dead/live
  j0 census (40 dead / 160 live, j0≤200).

Verdict: consolidated engine sweep fully GREEN — spine layer (Erdos1108Spine.lean
companion) empirically holds across every battery, method pair, and the two
new MITM seams at N=29/30.
