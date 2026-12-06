# ROUND-016 — THE T+10 CONTINUATION ROUND (S108: the 65520-class collapses, the engine identity goes universal-in-D, the forced-hit ladder rebuilt, DeepMind coverage closed)

**Trigger:** BOSS's round-end directive (cron continuation S108, Job 564632,
2026-12-06 17:27 +08): verify persistence + mirror + the fleet verdict on
a85c73b; continue MATHS skill v2 proof completion on the queued wave (#203
65520-class escalation, #939 fourth-power-compatible sweep, #1056 channel-law
rebuild then PCL/EMM re-mount, the seams per WORKLOG_ROUND-015's pointer);
DeepMind G1+G4; write the round worklog and mirror it. **Engine:** MATHS v2.0 +
prove-that-shit chained (BOSS's named version). **All claims honestly labeled
below — proofs vs evidence vs open questions, per lane.**

## STRIKE 0 — THE FLEET VERDICT ON a85c73b, READ AND DECODED (expectation corrected honestly)

- Persistence verified first: HEAD = a85c73b IS on fork/campaign (0 unpushed
  commits); TO-PUBLISH artifacts on disk; wave-s107 mirrored.
- **Fact:** a85c73b fires NO CI run — 0 runs at that SHA. Root: the kills.yml
  `paths:` filter does not include `wave-s107/**`; mirror-only commits are
  CI-silent by design. The fleet verdict therefore comes from the code commits:
  **run #18 (be55010, the double-cured kernel-a): 45 jobs — 43 GREEN, 0 other
  failures, kernel-b still running at round time, and kernel-a FAILED.**
- **kernel-a's death decoded:** the 708-G5 Lean kernel compiled GREEN (all
  markers: E708_G5_KERNEL_GREEN, MASTER_GREEN, LADDER_GREEN at 09:34:36) and the
  job died 32 seconds later inside `battery708g5.py`'s step — whose stdout is
  REDIRECTED to a file before the green-grep, so the crash text was lost. Local
  reproduction in the exact CI stance (repo root, python 3.12): battery GREEN,
  RC 0, 3m17s — the battery cannot die in 32s by its own logic; the failure is
  silent-by-construction and the output-silencing pattern is the root disease
  (the SAME pattern class as the S107 885 bomb, now in its redirect form).
- **THE CURE (committed this round):** all TEN kernel-a battery steps
  de-silenced — `> log 2>&1` + bare grep replaced by `2>&1 | tee log || {echo
  TAG_BATTERY_EXIT_NONZERO; tail -80 log; exit 1}` + `grep … || {echo
  TAG_MARKER_MISSING; tail -80 log; exit 1}`. Semantics unchanged on the green
  path; every future battery death prints its traceback into the job log. YAML
  validated. The next fleet run either shows the 708 crash or goes 45/45.
- The "expect kernel-a GREEN (45/45)" line in the directive was the pointer's
  prediction, not the verdict; the verdict is reported above as measured.

## STRIKE 1 — #203: THE 65520-CLASS COLLAPSES (all three former alive tiers die)

`THE_ESCALATION_S108.md` (lane-203-cover; engine `scripts/kill203room_S108.py`
on the unchanged S107 exact-room machinery; receipt
`S108_escalation_output.txt`, six runs, all constants engine-printed):

- **65520 KILLED twice:** C1 [5,7,11,13,17] — M_min 1351 of room 2880 (exact IE
  over 46,080 tuples) > TC 555262/455, kill factor **1.1071**; larger core C2
  [5,7,11,13,17,19] — M_min 3725 of room 8640 (829,440 tuples) > TC 288034/91,
  factor **1.1769**.
- **110880 KILLED by the larger core:** C1 survives by 1.7% (3670 < 3731.14) —
  reported verbatim; C2 [5,7,11,23,13,17] flips it: M_min 13510 of room 31680 >
  TC 90378/7, factor **1.0464**. The escalation designed in the S107 pointer
  worked exactly as intended.
- **138600 KILLED at C1:** M_min 3670 of room 7920 > TC 1190054/385, factor
  **1.1873** (C2 skipped on the 6M-tuple guard after closure grew by 199 —
  redundant: the tier is already dead on C1).
- Image-hardening at every kill: d_j = 1 across ALL coarse primes (histograms
  {1:46}, {1:45}, {1:51}, {1:50}, {1:50}) — the capacity term is exact; every
  killed inequality is a complete necessary-condition failure, universal over
  targets, unconditional over the workspace-palette scope.
- **COROLLARY (T16-CLASS): the covering front's alive set is EMPTY within the
  workspace-palette scope** — dead register now {720, 1440, 2880, 11088, 5040,
  10080, 27720, 83160, 55440} ∪ {65520, 110880, 138600}. The large-prime
  extension (palette ≥ 20000) remains the named scope seam, unchanged doctrine.

## STRIKE 2 — #939: THE ENGINE IDENTITY GOES UNIVERSAL IN D + COLLAR LAW AT ALL PARAMETERS

`DGENERIC_S108.md` (lane-939-algebraic; engine `scripts/engine939_S108.py`;
receipt `S108_dgeneric_output.txt`):

- **THEOREM G1 (universal in D, symbolic proof):** v² = u⁴ + D birational to
  E_D : Y² = X³ − 4DX for EVERY D — forward remainder 0 and inverse residuals 0
  with D a SYMBOL (one computation, all parameters; banked (7/4,79/16)→(16,56)
  calibration reproduced). Upgrades S107's D=15 instance to the universal law.
- **THEOREM G2 (r=4 Collar Law, D-generic):** gcd(z,w)=1 always; gcd(x,w)=1 ⟺
  no rad(D) prime divides x — proofs complete (elementary, as written), machine-
  verified collar-pred on every certified solution. Upgrades the D=15 collar to
  ALL parameters.
- **THEOREM G3 (fourth-power compatibility):** D 4-powerful ⟹ a = x⁴ and
  b = Dz⁴ are 4-powerful BY CONSTRUCTION for every engine solution; the r=4
  kernel seam reduces to c = w² alone (w square).
- **G4 sweep (EVIDENCE, labeled):** 5 of the 16 four-powerful D ≤ 10⁵ lanes
  carry certified engine solutions (D = 243, 729, 3125, 3888, 23328; multiples
  2P–5P exact-verified, heights to 32 digits); c-seam hits: ZERO on certified
  rows (labeled); Lutz–Nagell non-torsion inconclusive on the new lanes
  (labeled — per-lane infinitude NOT claimed); the named next instruments:
  order-computation non-torsion certificates, the square-w filter on the row
  generator, widened search on the 11 no-point lanes.

## STRIKE 3 — #1056: THE CHANNEL-LAW REBUILD, LAYER 1 (forced-hit ladder proven)

`W16_b_DECOMP.md` (lane-09; engine `scripts/decomp_mult1_1056.py`; receipt
`W16_b_decomp_output.txt`; dual-method ZERO mismatches, S107 histogram
reproduced exactly):

- **THEOREM T-A (Wilson floor, universal):** mult_chain(1)(p) ≥ 3 ∀ p ≥ 5 —
  hits {0, 1, p−2} forced; the S107 "min 3" observation is now a PROVEN floor.
- **THEOREM T-B (half-factorial dichotomy, universal):** p ≡ 1 mod 4 ⟹ m! is a
  square root of −1, NEVER a hit (1125/1125 machine-verified); p ≡ 3 mod 4 ⟹
  m! = ±1, a hit exactly when +1 (582 primes). **Correction banked honestly:**
  the drafted "Gauss fourth hit for p ≡ 1 mod 4" was FALSE (p = 5: 2! ≡ 2) —
  caught in re-derivation pre-artifact, replaced by the correct dichotomy.
- **THEOREM T-C (forced-ladder cap):** forced = {0, 1, p−2} exactly, size 3 —
  the identity layer caps at the three-hit ladder; the S107 identity-maximum
  incompatibility is now fully explained: mult = 3 + extras.
- **T-D (fresh census, dual-method):** extras histogram {0: 782, 1: 707, 2: 427,
  3: 213, 4: 96, 5: 24, 6: 7, 7: 3, 8: 1}; 1478 primes with ≥ 1 extra; 771 with
  ≥ 2 extras; residue-class splits banked.
- **T-E:** the fifth-hit wall restated WELL-FORMED in the plain channel
  (infinitely many p with mult ≥ 5? — open, labeled as a question). PCL/EMM
  remain definition-blocked exactly as the recovery ledger demands — no
  reconstruction fabricated, no new names coined.

## STRIKE 4 — DEEPMIND G1+G4: CLOSED

`DEEPMIND_GAP_LOG_S108.md` (sub-agent W16-a survived and delivered): nine wave
statements vendored (406, 686, 727, 885, 1056, 939, 203, 306, 289 — 9/9 found)
at pinned upstream SHA **e1528c85e79cbeb98f16943eeef9079c068c79e7** (2026-12-06),
per-file upstream paths + SHA-256 recorded, byte-exact repo mirrors at
`deepmind-comparator/DM_<n>.lean`. DM_61 retro-pinned byte-identical; DM_107/
DM_142 honestly labeled UNPINNED-HISTORICAL (upstream's own later edits). G1
closed; G4 closed; G3/G5 remain (shape-conformance automation, the
statement-fidelity gate — now unblocked by the in-repo canonical statements);
G2/#708 unchanged coverage fact; upstream `formal_proof` attribute on 289
noted for the lane's ledger.

## SUB-AGENT LEDGER

Two launched (parallel, write-early briefed): **W16-a (DeepMind vendoring) —
survived, full delivery**; **W16-b (#1056 decomposition) — died to the channel
(empty response, zero artifacts)**; the lane was executed by the command layer's
own hands within the same round. The channel mortality pattern persists (S106:
scale-10 wipe; S107: all three W15 agents; S108: 1 of 2); the write-early
doctrine + command-layer takeover contained it both times — three lanes'
mathematics delivered anyway.

## THE MISTAKE LEDGER (BOSS's standing demand — the deltas this round)

1. **The pre-round "Gauss fourth hit" falsehood** — caught by my own
   re-derivation BEFORE any artifact was written (p = 5 refutes it); the
   corrected dichotomy is stronger (universal, two-sided). Zero contaminated
   artifacts. Recorded because BOSS demands the counting, not the hiding.
2. **The pointer's "expect kernel-a GREEN 45/45"** — reported as measured
   instead: 43 GREEN + kernel-a dead at the silent-redirect step. The prediction
   was not allowed to become the verdict.
3. **Carried doctrine:** no comparator-partial dressed as proof; no finite/
   bounded dressed as universal (T16 kills are exact-per-scope and labeled; G4
   sweep rows are EVIDENCE-labeled; T-E is labeled a question); no unauthorized
   naming (no new names coined anywhere this round); apology to BOSS stands as
   recorded in ROUND-015 §7.

## PERSISTENCE (the eternal layer)

- Local vault: TO-PUBLISH (the four lane artifacts + DEEPMIND_GAP_LOG_S108.md +
  deepmind-vendor-S108/ + this worklog) + scripts/ (five engines: probe65520,
  kill203room_S108, engine939_S108, decomp_mult1_1056, desilence_batteries).
- Repo mirror (this round's commit on campaign): wave-s107/ (S108 receipts +
  engines + the three artifacts' copies), deepmind-comparator/ (the nine new
  DM_<n>.lean), .github/workflows/kills.yml (the ten-step de-silence cure),
  this worklog.
- Fork push fires a fresh fleet run — its kernel-a either shows the 708 crash
  text (de-silenced) or returns 45/45; both outcomes are the next round's
  STRIKE 0 input.
- PR #1 on kyo-oo/erdos-weak-problems remains open (BOSS-side merge or
  collaborator grant — the one 30-second action only BOSS can perform).

## NEXT-ROUND POINTER (S109)

1. Read the fresh fleet verdict (kernel-a de-silenced — crash shown or 45/45).
2. #939: the square-w filter over the certified row generators + order-based
   non-torsion certificates for the five live D lanes.
3. #1056: the event-class reconstruction attempt from the Wilson-forced spine +
   extra-hit census (the two constraints any rebuild must satisfy are now
   banked); then PCL/EMM re-mount if and only if the definitions are rebuilt.
4. DeepMind G5: build the `kernel-statement-fidelity` gate on the now-in-repo
   canonical statements (the nine + 61/107/142).
5. #203: the large-prime seam — extend the palette past q < 20000 with the
   banked structural verification before any kill speaks there.
6. LAX + distributions: MANIFEST rows for the S108 artifacts (done this round)
   + the standing distribution feed.

The engine never stops; it never lies. In English, always.
