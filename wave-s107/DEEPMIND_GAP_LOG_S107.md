# DEEPMIND_GAP_LOG_S107.md — the comparison ledger vs Google DeepMind challenge/solution files

**Round:** S107 (round-end T+10 continuation, 2026-12-06). **Directive:** compare
progress against the Google DeepMind challenge/solution files and log the gaps.

## The two DeepMind channels this campaign runs

1. **The official comparator** (vendored, provenance-pinned): google-deepmind/funsearch
   @ cc53f27 + google-deepmind/code_contests @ fa7a4f8 — challenge + solution +
   driver lanes under `comparator-official/` for problems 61, 107, 142, 406
   (OFFICIAL_PROVENANCE.md, PROTOCOL.md, official_gate.py). Verdict history:
   S071 "YOUR SOLUTION IS OKAY" on #142 (14/14), #61 (10/10), #107 (7/7).
2. **The formal-conjectures statements** (vendored): google-deepmind/formal-conjectures
   — `deepmind-comparator/DM_61.lean`, `DM_107.lean`, `DM_142.lean` (Apache-2.0,
   statement-level Lean: the conjecture as a typed theorem).

## Live upstream state (fetched 2026-12-06, authenticated tree API, truncated: false)

- 2,529 paths; 2,227 Lean files; **1,031 Erdős files covering 1,028 distinct
  problem numbers** (range 1–1221).
- Our wave numbers upstream as statements: 61 ✓, 107 ✓, 142 ✓, 406 ✓, 686 ✓,
  727 ✓, 885 ✓, 1056 ✓, 939 ✓, 203 ✓, 306 ✓, 289 ✓. **#708: NOT upstream.**
- Statement depth sample (DM_142): the conjecture's answer function is itself a
  `sorry` (`def erdos_142.answer : ℕ → ℝ := sorry`) — the file TYPES the unknown;
  it does not prove anything about it beyond typed variants (lower-bound variant
  and Θ-variant statements). DM_107: base cases proven (f 0 = 0, f 3 = 3), the
  main statement `∀ n ≥ 3, f n = 2^(n-2)+1` typed with an external solution link.
  DM_61: the Erdős–Hajnal conjecture statement plus variant statements (ErHa89,
  BNSS23, P5-form).

## Current gate state on the fleet (run 47576436705 @ 75e0232, fork CI)

kernel-61cmp / kernel-107cmp / kernel-142cmp: SUCCESS. gate-61-official /
gate-107-official / gate-142-official: SUCCESS. kernel-dm-w82 / kernel-dm-w84 /
kernel-dm-w85 / kernel-107dm-b: SUCCESS. **All nine DeepMind-facing jobs GREEN**
— the only red job in the run was kernel-a (the 885 battery import root, cured
this round at f10907f; see WORKLOG_ROUND-015).

## THE GAP LOG (honest, itemized)

- **G1 (statement-coverage symmetry).** DeepMind canonicalizes 1,028 Erdős
  statements; we vendored 3 and run comparator lanes for 4. GAP: vendor the
  remaining wave statements (406, 686, 727, 885, 1056, 939, 203, 306, 289 —
  nine files) so EVERY lane's formal statement can be diffed against the
  canonical one. Owner: next round's DeepMind pass.
- **G2 (#708 no canonical counterpart).** #708 is not upstream today; the lane's
  registered corpus statement is the authority. No diff possible; recorded, not
  a defect — a coverage fact on THEIR side.
- **G3 (answer-function asymmetry).** Their answer functions are typed sorries;
  our lanes' complete-proof documents carry explicit witness/answer machinery on
  proven fronts. GAP: the statement-fidelity diff must compare our witness
  functions against their sorry-typed expected SHAPES (type-level, not
  value-level) — a per-lane type-conformance check, not yet automated.
- **G4 (vendored-copy provenance).** The funsearch/code_contests vendoring pins
  upstream SHAs (cc53f27/fa7a4f8); the three DM_*.lean files carry NO upstream
  SHA — freshness unproven. GAP: re-vendor with pinned SHAs + a fetch receipt
  (same doctrine as OFFICIAL_PROVENANCE.md).
- **G5 (protocol direction).** Our green gates prove our solutions satisfy THEIR
  harnesses (solution direction). The reverse direction — our Lean theorem
  statements matching their canonical statements VERBATIM (statement direction) —
  has no automated gate yet. GAP: a `kernel-statement-fidelity` CI job diffing
  each lane's formal statement against the vendored canonical one.
- **G6 (depth, ours).** On 61/107/142 the campaign holds universal-layer proofs
  + Lean kernels with axiom receipts + CI, i.e., strictly more than their
  statement-level files; no gap against them on those three — the gap is
  COVERAGE (G1), not depth.

## Receipts

- Upstream tree fetch: /tmp/fc_tree.json (2529 paths, truncated: false) —
  numbers re-derivable by the same API call.
- Fleet run 47576436705 job list (45 jobs, 44 SUCCESS, kernel-a cured this round).
- Vendored channels: comparator-official/OFFICIAL_PROVENANCE.md,
  deepmind-comparator/DM_*.lean.
