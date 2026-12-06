# WORKLOG_ROUND-017 — S109, the round-end T+10 continuation (Job ID 564667)

**Fired:** 2026-12-06 19:45:00 +08:00. **Round:** S109. **Engine of record:**
MATHS v2.0 + prove-that-shit (both links loaded at round start; §3 chain held).

## 1. Subtask 1 — persistence/mirror verification + the fleet verdict on 2d61551

- `TO-PUBLISH/` verified persisted (gap logs S107/S108, WORKLOGs, WAVE
  consolidation, MANIFEST, TOKEN_VAULT, LAX lanes, deepmind-vendor-S108 with
  14 files). Fork mirror verified: local `campaign` == `fork/campaign` at
  `2d61551`, 0 commits ahead.
- **The fleet verdict, READ LIVE (run 47636844733 on 2d61551): 44/45 GREEN,
  kernel-a FAILED** — and because the S108 cure de-silenced all ten kernel-a
  battery steps, the failure printed its face for the first time:
  `BATTERY708G5_BATTERY_EXIT_NONZERO` with the REAL traceback:
  `NameError: name 'factorint' is not defined` at battery708g5.py:70 via :264
  — phase (F) census recount calls `minB_sympy` UNGUARDED and `factorint` is
  a bare undefined name in the sympy-less CI stance. The S107 masked-bomb
  audit scanned IMPORTS; a bare undefined name slips past that net. Third
  instance of the class.
- **THE ROOT CURE (commit 8f24fe3, pushed):** route 2 renamed `minB_exact` —
  pure-Python sieved trial division (primes ≤ 1000, exact for n < 1001² =
  1,002,001 by the sqrt argument, bound-checked defensively, call range
  n ≤ 486,015); ZERO third-party imports in the whole kernel-a battery chain
  — the CLASS is dead. New phase (J): all 29,204 distinct integers factored
  this run cross-checked against sympy.factorint where sympy exists — 0
  mismatches. Every route-2 phase that was sympy-gated now RUNS in CI (the
  CI battery is STRONGER than pre-crash). Battery step timeout 900 → 1800.
  VERDICTS both stances: CI-stance (sympy blocked) BATTERY708G5_ALL_GREEN
  exit 0 in 185.2s; sympy stance GREEN with the (J) certification. 45/45 is
  one CI run away, on a battery that cannot repeat the disease.

## 2. Subtask 2 — the wave, four strikes, all receipts banked

### #939 — the order-based non-torsion certificates + the square-w filter

- **ALL FIVE live lane generators certified NON-TORSION — unconditional
  certificates** (engine `wave-s107/engine939_S109.py`, receipt
  `S109_sqw_output.txt`): for each D ∈ {243, 729, 3125, 3888, 23328}, G =
  gcd(#E(F_p) over 8 good primes p > 12) collapsed to 2 (243/3125/3888/23328)
  or 4 (729); exact-Q arithmetic killed every allowed divisor (Mazur torsion
  bound 12 + injective reduction at good primes > 12, each verified
  p ∤ 2D). **Consequence (theorem-level): each of the five lanes carries an
  INFINITE family of exact solutions of x⁴ + Dz⁴ = w² with a = x⁴ and
  b = Dz⁴ 4-powerful by construction (S108 G1 identity + G3 law)** — the
  S108 honest label "per-lane infinitude is NOT claimed" is now UPGRADED at
  the point-family level, by exactly the instrument S108 named.
- **The square-w filter:** n = 2..120 per lane, exact big-int walk, 119 exact
  rows per lane, heights to 22,350 digits: **0 square-w hits per lane** —
  FINITE-RANGE negative evidence, labeled as such (Faltings-finite per D;
  absence in a finite window settles nothing at infinity). The c-seam stays
  the open front, now with 595 certified negative rows behind it.

### #203 — the large-prime seam, closed bounded-exact for q < 10⁷

- Engine `wave-s107/engine203_S109.py`, receipt `S109_palette_ext_output.txt`
  + verified bank `pal_dlog_ext_S109.json` (13 rows).
- Exact scan: G_N = gcd(2^N−1, 3^N−1) trial-divided by EVERY prime in
  [20000, 10⁷): **13 palette-eligible primes** (65520: 21841, 24571, 26209,
  65521, 131041; 110880: 20161, 55441, 110881, 332641; 138600: 34651, 55441,
  92401, 110251), ALL structurally verified (v1–v5: prime; h = lcm(ord2,ord3)
  recomputed, h | N; generator round-trip via the exists-g certificate —
  (α,β) in the image of x ↦ (xU, xV) mod h, which forces ord(g) = h given
  v2; bank integrity re-read PASS 13/13).
- **T16 re-fired on the EXTENDED palette: every tier stays DEAD.** 65520:
  killed both cores (1.1061 / 1.1757); 110880: killed via C2 (1.0459), C1's
  not-killed cell recorded verbatim (3670 < 3732.79); 138600: killed via C1
  (1.1871), C2 guard-skip (112.9M tuples) recorded verbatim. B_ext deltas ≤
  0.0009. **The S108 corollary survives the extension: the covering front's
  alive set is EMPTY on the palette extended to q < 10⁷** — bounded-exact
  scope (the 10⁷ bound is a search bound, stated as exactly that).
- Doctrine held: verification FIRST, kills only on verified rows.

### #1056 — the event-class reconstruction (the named layer-2 rebuild)

- Engine `wave-s107/engine1056_S109.py`, receipt `S109_eventclass_output.txt`.
- **THE RECONSTRUCTION THEOREM (plain channel, universal, machine-exact
  2260/2260):** mult_chain(1)(p) = 3 + 2·A⁺(p) + B⁺(p) + B⁻(p) + c(p), where
  the classes are well-defined off the Wilson-pairing identity
  j!·(p−1−j)!·(−1)^j ≡ −1: A⁺ = odd pairs (mirror also a hit), B⁺ = even +1
  singles (mirror −1), **B⁻ = even −1-carriers (mirror +1 — the class the
  first draft missed; 487 mismatches caught it PRE-artifact, the pairing
  identity FORCES it)**, c = the midpoint event. Mirror law: 0 violations;
  dual-method walk: 0 violations.
- Every banked constraint reproduced BYTE-EXACT: extras histogram, both
  per-residue tables, the 582 midpoint events, p=17 (extras {5,11} = ONE
  odd pair, A⁺=1), p=3011 (8 extras = FOUR odd pairs: 611↔2399, 723↔2287,
  749↔2261, 805↔2205 — every mirror sum = p−1).
- **The PCL/EMM gate, honored:** the register's channel mult(1) = 2+2a+b+c
  with identity max 4 (A′ PROVEN) is incompatible with the plain chain under
  EVERY reading (extras ≥ 3 on 344 primes; 2A⁺+B⁺+B⁻+c reaches 8) — the
  register's definitions are NOT rebuilt by this reconstruction, so **PCL/EMM
  stay UN-MOUNTED** (the directive's own condition; attacking un-recovered
  definitions is fabrication). Disjunction A.1 stands untouched.

### DeepMind G5 — the kernel-statement-fidelity gate (BUILT, GREEN, CI)

- Commit 062c69e: `deepmind-comparator/fidelity_gate.py` + CI job
  `kernel-dm-fidelity` + paths filter. 12/12 canonicals parse; mounts
  61/107/142 IDENTICAL, zero drift; nine open mounts honestly listed;
  **formal_proof attributes: 107, 289, AND 306** (306 is the new fact).
  See `DEEPMIND_GAP_LOG_S109.md`.

## 3. The mistake ledger (where, how many, why — the standing debt)

1. **The generator-dependence bug (#203 v3/v4):** my first verification
   tested uv_of's (U,V) against a FRESH generator — meaningless (dlogs are
   generator-dependent); 13/13 false REJECTED rows. Caught by refusing to
   accept a systematic rejection as data; killed PRE-artifact with the
   exists-g certificate ((α,β) ∈ image, which forces ord(g)=h via v2).
   Root cause: verifying an instrument without restating what its outputs
   MEAN. Count this round: 1. Standing total across rounds: the pattern is
   "verify the check, not just the claim" — now a named trap.
2. **The missing B⁻ class (#1056):** first draft's decomposition had 487
   mismatches (a third of primes). Caught by the engine before any artifact
   shipped; the pairing identity derived the missing class. Root cause: the
   mirror identity has a −1 side I did not enumerate. Count: 1.
3. **The stale-variable comprehension bug (G5 gate):** `[n for r in rows if
   r[3]]` prints the leftover loop variable n three times. Caught by
   cross-reading the receipt against the byte inspection. Count: 1.
4. **The false "ZERO hits" verdict text (#203):** the consequence-run verdict
   logic printed "ZERO palette-eligible primes" while the scan had found 13 —
   a wording path that ran before the verification gate was fixed; the final
   receipt is clean (rows VERIFIED first, verdicts computed from the verified
   bank), and the intermediate stdout was never persisted as an artifact.
   Root cause: verdict text keyed off a variable mutated by a bug. Count: 1.
5. **What did NOT happen this round (the discipline holding):** no
   unauthorized names coined (the reconstruction uses only "odd pairs",
   "even singles", "-1 carriers", "midpoint event"); no finite/bounded check
   presented as a universal proof (the square-w negatives, the 10⁷ palette
   bound, and the n ≤ 120 filter are labeled exactly); no comparator-partial
   validation claimed as completion; PCL/EMM left un-mounted per the honest
   gate; every receipt engine-printed and dual-method where applicable.

## 4. State of the board (honest, post-S109)

- Fleet: 44/45 GREEN on 2d61551; kernel-a cured at root (8f24fe3) — next CI
  run reads 45/45 or prints the next real traceback, either way readable.
- #939: five unconditional non-torsion certificates (NEW); infinite certified
  (a,b)-4-powerful families per lane (NEW, theorem-level); c-seam open
  (595 negative rows, finite-range, labeled).
- #203: large-prime seam CLOSED bounded-exact q < 10⁷ (NEW); alive set empty
  on the extended palette; the unbounded statement remains out of reach by
  this instrument (search bound labeled).
- #1056: event classes reconstructed and machine-exact (NEW, plain channel);
  register channel + PCL/EMM definition-blocked (unchanged, honestly).
- DeepMind: G5 CLOSED (gate live in CI); G3 open; G2/G6 unchanged;
  formal_proof fact upgraded to {107, 289, 306}.

## 5. Next-round pointer (the standing order of work)

1. Read the next CI verdict on the cure commit — if 45/45, record it; if
   kernel-a prints a NEW real traceback, read it and cure at root (the
   de-silence makes every future failure readable).
2. #939: the c-seam — extend the square-w filter's window adaptively per lane
   (the 120-walk is the certified feed); consider the D-generic non-torsion +
   square-w subfamily instrument across parameters (Faltings-finite per D
   means the seam can only break across parameters); the 11 no-point lanes
   still owe their mwrank-style descent.
3. #203: extend the palette scan past 10⁷ (the bound is the labeled seam);
   re-run T16 on any newly verified rows; the 138600-C2 112.9M-tuple cell
   waits on either the guard or a smarter inclusion–exclusion.
4. #1056: the register channel's definitions stay the blocker; the
   reconstructed plain-channel classes (A⁺/A⁻/B⁺/B⁻/c) are now the certified
   vocabulary — any future PCL/EMM work must first rebuild the REGISTER's
   channel from its own surviving lines, not identify it with the plain chain.
5. DeepMind: G3 (type-level shape conformance) is the named next build;
   read the upstream 289/306 formal proofs as comparator context for those
   lanes' next strikes.

## Artifacts (this round)

- Fleet cure: 8f24fe3 (battery708g5.py + receipt + G5 doc note + kills.yml
  timeout). G5: 062c69e (fidelity_gate.py + kernel-dm-fidelity + paths).
- Wave engines + receipts: `wave-s107/engine939_S109.py` +
  `S109_sqw_output.txt`; `engine203_S109.py` + `S109_palette_ext_output.txt`
  + `pal_dlog_ext_S109.json`; `engine1056_S109.py` +
  `S109_eventclass_output.txt` (all mirrored lane-side + repo-side).
- Gap log: `DEEPMIND_GAP_LOG_S109.md`; gate receipt: `FIDELITY_S109.txt`.
- This worklog: `TO-PUBLISH/WORKLOG/ROUND-017.md` + repo mirror
  `wave-s107/WORKLOG_ROUND-017.md`, pushed to `fork/campaign` in the S109
  mirror commit.
