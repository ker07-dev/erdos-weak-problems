# DEEPMIND_GAP_LOG_S109.md — the comparison ledger vs Google DeepMind challenge/solution files (update)

**Round:** S109 (round-end T+10 continuation, 2026-12-06). **Directive item 3:**
compare progress against the Google DeepMind challenge/solution files and log
gaps — G3 shape-conformance and G5 statement-fidelity were the named open
items; #708 coverage fact unchanged; upstream `formal_proof` attribute on 289
noted. Prior ledgers: `DEEPMIND_GAP_LOG_S107.md` (G1–G6 itemized),
`DEEPMIND_GAP_LOG_S108.md` (G1+G4 closed).

## G5 — CLOSED (statement-direction protocol gate: BUILT, GREEN, live in CI)

The `kernel-statement-fidelity` gate exists and runs: repo
`deepmind-comparator/fidelity_gate.py` (pure stdlib, zero third-party imports —
the kernel-a class law holds for the new job), CI job `kernel-dm-fidelity` in
`kills.yml` gated on the machine marker
`G5_KERNEL_STATEMENT_FIDELITY_GATE_GREEN`, paths filter extended with
`deepmind-comparator/**`.

Gate verdict on the twelve canonical files (`deepmind-comparator/DM_*.lean`):
12/12 canonicals parse (header + typed `theorem erdos_<n>`); provenance
classes: 10 PINNED (the nine S108-vendored + DM_61 retro-pinned at upstream
SHA `e1528c85e79cbeb98f16943eeef9079c068c79e7`), 2 UNPINNED-HISTORICAL
(107/142 — upstream's own later edits, honestly kept); lane mounts
byte-compared: 61/107/142 IDENTICAL, ZERO drift; nine open mounts
(203/289/306/406/686/727/885/939/1056) honestly listed as the mount TODO.

**FIDELITY-S109 GREEN.** One gate bug caught and killed pre-artifact (the
summary list comprehension reused the stale outer loop variable — fixed,
re-run, receipt `FIDELITY_S109.txt` in the lane tree).

## The `formal_proof` fact, upgraded (the 289 note, now with 306)

Direct byte inspection of the pinned canonicals:
- `formal_proof` attributes present upstream on **107, 289, AND 306** (S108
  recorded only 107/289; the 306 attribute is the S109 discovery —
  `@[category research solved, ..., formal_proof using ...]` on all three).
- Meaning, stated exactly: upstream self-reports 107/289/306 as SOLVED with a
  formal proof cited. Our lanes hold independent machinery: lane-107 has the
  official-form port (kernel-107dm: `Erdos107.nonempty_cardSet` GREEN in CI,
  ported from the linrock/math-proofs proof upstream cites); lane-289's next
  seam attack should read the upstream 289 formal proof as the comparator
  context (queued); lane-306's S106 two-term cell classification and the
  twin-prime tie now sit against an upstream SOLVED mark — the lane ledger
  must record that comparison before its next strike (queued).
- All other nine wave numbers carry `sorry`-typed statements upstream (open on
  their side).

## G3 — still OPEN (shape conformance), unchanged scope

The per-lane type-conformance check (our witness functions vs their
sorry-typed statement SHAPES, at Lean level) remains the named next build.
The G5 gate covers statement-file fidelity and mount drift; G3 is the deeper
type-level instrument and stays queued.

## G2 — UNCHANGED (coverage fact on their side)

#708 is still not upstream (no `FormalConjectures/ErdosProblems/708.lean`).
Our #708 front: the g(5)/g(6)/g(7) lower-bound ladder (certified n = 3..7),
the exact periodic laws of the three ladder families, the master battery now
dependency-free (S109 root cure) — strictly deeper than a statement file; the
coverage fact is recorded, no action possible on our side.

## G6 — UNCHANGED (depth)

On 61/107/142 we hold universal-layer proofs + Lean kernels + axiom receipts
+ CI, strictly deeper than upstream's statement files. G1+G4 remain CLOSED
(S108): twelve canonical statements vendored/in-repo, SHA-pinned.

## Receipts

- Gate: `deepmind-comparator/fidelity_gate.py`; CI job `kernel-dm-fidelity`.
- Gate receipt: `TO-PUBLISH/LAX/FIDELITY_S109.txt` (12-row table + verdict).
- Upstream pin: SHA `e1528c85e79cbeb98f16943eeef9079c068c79e7` (unchanged).
