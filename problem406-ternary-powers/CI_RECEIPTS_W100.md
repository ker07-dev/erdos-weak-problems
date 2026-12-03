# CI RECEIPTS — W100 (T6 / ROUND-012, session of 2026-12-02)

**Provenance.** Read-only GitHub API, token identity `ker07-dev`
(`GET /user` → HTTP 200, `login: ker07-dev`; scopes `repo, workflow, …`).
API calls issued this session: `GET /user`; `GET /repos/ker07-dev/erdos-weak-problems/actions/runs?per_page=15`;
`GET /repos/kyo-oo/erdos-weak-problems/actions/runs?per_page=15`;
`GET /actions/runs/{46957078976,46947444985,46970230299}/jobs`; and the
failing-job LOGS (`GET /actions/jobs/{id}/logs`) — all HTTP 200. No writes,
no pushes. Every verdict below is copied EXACTLY from the API responses and
the downloaded job logs (archived under `CI_LOGS_W100/`); nothing is
fabricated. This file corrects an earlier draft of this receipt which
recorded run 46957078976 as having one failing job — the exact API record
shows **two** (job list `total_count = 44`, not 34).

---

## 1. FORK `ker07-dev/erdos-weak-problems` — the S098 repair front

### 1.1 Run **46957078976** @ `abea1db` (push — "S098 kernel-406sustain
repair pass 2: the WF-reader cure + the two-direction not_rider fix")

- **status: completed — conclusion: FAILURE.**
- 19:53:14Z → 20:46:53Z; **44 jobs; TWO failing**:

  **(a) `kernel-406sustain` (job id 143734290569)** — the receipts gap,
  NOT the math:
  1. `lake build Arsenal.ErdosTernary2.Basic / CardinalWorlds /
     CardinalWorldsV2` → GREEN.
  2. `lake env lean problem406-ternary-powers/SustainLaw406.lean` →
     **RC = 0, compile CLEAN** (no `SUSTAIN_BUILD_FAILED_RC`, no error
     lines in `kernel406sustain.log`; the uploaded log artifact is 156
     bytes = empty — the file emits NO stdout).
  3. `python3 problem406-ternary-powers/battery406k.py` → **ALL GREEN**
     (T1–T5 all green; witnesses 256/STAR4/MONSTER all
     `ALL GREEN`-certified; final line `S098-SUSTAIN-BATTERY: ALL GREEN`;
     the extremal sequence line prints `gap 3 (256) -> gap 4
     (711830699769856) -> gap 10 (667799382246031360). THE CAP FLOOR IS
     NOW 10.`).
  4. **THE KILL LINE** (exact): `SUSTAIN_RECEIPT_MISSING: witness256`
     → `##[error]Process completed with exit code 1.` The workflow greps
     the log for `'SustainLaw406.${SYM}' depends on axioms` over 14
     symbols (`witness256 gap256 witness_star4 gap_star4 v2r_two_pow
     v2r_four_pow star4_not_rider witness_monster gap_monster
     monster_not_rider cap_floor_ten cap_three_refuted
     deep_witness_gap_four rung_nesting`) and the compile-clean Lean file
     emits **zero** `#print axioms` receipt lines — the gate trips on the
     first symbol.
  → **Verdict: the repair LANDED (compile clean vs the hard errors at
  `22e2768`), the math is battery-certified green; the red is purely the
  missing `#print axioms` receipts block in `SustainLaw406.lean` at that
  commit.**

  **(b) `kernel-406stream` (job id 143734290609)** — the S096 stream
  kernel still RED at `abea1db`: `MonolithGate/MahlerStream406.lean`
  compile errors, exact locations (from the downloaded log):
  `125:64 unsolved goals`; `140:64, 142:70 unsolved goals`;
  `143:47, 177:12, 179:22, 190:6, 202:16, 232:16, 236:4 Application
  type mismatch`; `188:9, 235:9 Tactic rcases failed`;
  `199:8 (kernel) unknown constant 'MahlerStream406.relative_lock_to_riderGE'`;
  → `error: build failed` → **`STREAM406_BUILD_FAILED_OR_TIMEOUT_RC=1`**
  → `##[error]Process completed with exit code 1.` (Identical error set
  to the `22e2768` run: the stream kernel was NOT cured by this push.)
- All 42 other jobs SUCCESS (kernel-a/b/c, all 406 kernels incl.
  `kernel-406rider`, `kernel-406capk`, `kernel-406cites`,
  `kernel-406diagonal`, `kernel-406cascade`, `kernel-406breakthrough`,
  `kernel-406mahler`, `kernel-406tail2/3/4/5`, `kernel-406windowfire`,
  `kernel-406b/c/f/gate`, `gate-406-official`, `gate-61-official`,
  `gate-142-official`, `gate-107-official`, `kernel-dm-w82/84/85`,
  `kernel-monolith`, `kernel-hc-universe`, `kernel-fc`, `kernel-107*`,
  `kernel-142*`, `kernel-61*`, `kernel-s060`).

### 1.2 Run **46947444985** @ `22e2768` (workflow_dispatch)

- **status: completed — conclusion: FAILURE.**
- 19:06:31Z → 19:41:08Z; **44 jobs; TWO failing** (the pre-repair state):
  1. `kernel-406sustain` (job id 143699601786): **`SUSTAIN_BUILD_FAILED_RC=1`**
     — hard compile errors in `problem406-ternary-powers/SustainLaw406.lean`
     (log lines: `95:25/22/19/16/13/10 don't know how to synthesize
     placeholder for argument left/right`, `94:37 unsolved goals`,
     `99:2 Tactic decide failed for proposition`, …). The battery never
     ran (no ALL GREEN line in the log).
  2. `kernel-406stream` (job id 143699602091):
     **`STREAM406_BUILD_FAILED_OR_TIMEOUT_RC=1`** — the same
     `MonolithGate/MahlerStream406.lean` error set as §1.1(b).
- All 42 other jobs SUCCESS.

### 1.3 Fork context (the full wave in flight, same session — all verdicts exact)

| run id | sha | event | conclusion |
|---|---|---|---|
| 46947444985 | `22e2768` | workflow_dispatch | **failure** |
| 46948648895 | `37e8de4` | push | **failure** (stalled run, 0 s) |
| 46949192570 | `22e2768` | push | **failure** |
| 46949207220 | `e47c5d9` | push | **failure** |
| 46950975683 | `7c4289c` | push | **failure** |
| 46951014581 | `7c4289c` | workflow_dispatch | **failure** |
| **46957078976** | **`abea1db`** | push | **failure** (§1.1) |
| 46962921733 | `1fb0247` | push | **failure** |
| 46967824210 | `82bdd8e` | push | **failure** |
| **46970230299** | **`3155617`** | push | **failure** |

- **46970230299 @ `3155617` (the latest fork run, 21:03:54Z → 21:59:18Z,
  45 jobs): FOUR failing jobs** — `kernel-406sustain` (the same
  `SUSTAIN_RECEIPT_MISSING` receipts gap persists at this SHA),
  `kernel-1056k12` (the S099 #1056 k=12 front), `kernel-406stream`
  (the same MahlerStream406 compile errors), `kernel-406c`. 41 jobs
  SUCCESS. The fork lane is RED through `3155617` with the sustain
  receipts gap and the stream compile as the two #406 constants.

---

## 2. UPSTREAM `kyo-oo/erdos-weak-problems` — the kills-CI state

Latest runs on branch `campaign` (read-only API):

| run id | sha | workflow | conclusion |
|---|---|---|---|
| 46792941671 | `d753755` | engine406.yml (Erdos 406 Engine + Final Assembly) | **success** (updated 02:26:39Z) |
| 46792941588 | `d753755` | hcuniverse2.yml (HCUniverse2 full build) | **failure** (updated 02:47:11Z) |
| **46792941584** | **`d753755`** | **kills.yml (Erdos One-Shot Kills CI)** | **success** (updated 02:44:55Z) |
| 46711572587 | `5a5f932` | hcuniverse2.yml | failure |
| 46707012073 | `426d722` | engine406.yml | success |
| 46707012033 | `426d722` | kills.yml | failure |

- **THE LATEST KILLS-CI STATE (upstream, `campaign`): GREEN** — run
  **46792941584 @ `d753755`** (S097), conclusion **success**. The kills
  lane was red at `426d722` (46707012033, S096) and green again at
  `d753755`. The parallel hcuniverse2 lane at `d753755` is red
  (46792941588); engine406 is green (46792941671).

---

## 3. THE BOTTOM LINE (exact, no dressing)

1. **46957078976 @ `abea1db` = FAILURE** — two failing jobs:
   `kernel-406sustain` red ONLY on `SUSTAIN_RECEIPT_MISSING: witness256`
   (compile CLEAN, battery406k.py ALL GREEN — the red is the missing
   `#print axioms` receipts block for the 14 named symbols), and
   `kernel-406stream` red on the unchanged
   `MahlerStream406.lean` compile errors
   (`STREAM406_BUILD_FAILED_OR_TIMEOUT_RC=1`).
2. **46947444985 @ `22e2768` = FAILURE** — `kernel-406sustain` red on
   hard compile errors (`SUSTAIN_BUILD_FAILED_RC=1`) + `kernel-406stream`
   red on the same stream compile errors. The `abea1db` repair demonstrably
   cured the SustainLaw406 compile but not the receipts emission.
3. **Upstream kills-CI (kyo-oo, `campaign`) is GREEN at `d753755`**
   (run 46792941584, S097); the fork's lane is RED through `3155617`
   (sustain receipts gap + stream compile + the S099/S100 fronts).
4. **Local cure executed this round (W100, no push):** the missing receipts
   block — 14 `#print axioms SustainLaw406.*` lines — is now appended to
   `SustainLaw406.lean` (the exact lines the CI gate greps for); the new
   `CapWave406.lean` kernel carries its receipts block natively. The
   `MahlerStream406.lean` cure is NOT claimed (that compile repair is
   outside this round's cell).
