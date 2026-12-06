# DEEPMIND_GAP_LOG_S108.md — the comparison ledger vs Google DeepMind challenge/solution files (update)

**Round:** S108 (round-end T+10 continuation, 2026-12-06). **Directive item 3:**
DeepMind gap-log items G1+G4 — vendor the nine remaining wave statements with
pinned upstream SHAs. **Executed by sub-agent W16-a** (the one agent of the two
launched that survived the channel; the other lane was taken by the command
layer). Prior ledger: `DEEPMIND_GAP_LOG_S107.md` (G1–G6 itemized there).

## G1 — CLOSED (statement-coverage symmetry)

All NINE remaining wave statements vendored from google-deepmind/formal-conjectures,
9/9 found, 0 not found. Upstream layout fact: canonical statement files are
`FormalConjectures/ErdosProblems/<n>.lean` (no "Erdos" filename prefix — the S107
assumption corrected by direct fetch). Vendored set: 406, 686, 727, 885, 1056,
939, 203, 306, 289 → `TO-PUBLISH/deepmind-vendor-S108/DM_<n>.lean`, byte-exact
copies mirrored into the repo at `deepmind-comparator/DM_<n>.lean` (cmp 9/9 OK).
Each file carries the "Erdős Problem <n>" header and a typed `theorem erdos_<n>`
statement. Coverage is now symmetric across all 13 wave numbers except the
standing fact **#708 (G2) is not upstream** — unchanged, a coverage fact on
their side.

## G4 — CLOSED (vendored-copy provenance, SHA pinning)

**Pinned upstream SHA: `e1528c85e79cbeb98f16943eeef9079c068c79e7`** (default
branch HEAD, commit dated 2026-12-06T05:21:07Z; confirmed twice — `git ls-remote`
and a shallow clone `rev-parse` match). Every vendored file is `cmp`-identical to
the pinned clone; PROVENANCE.md records the SHA, fetch timestamp (UTC), per-file
upstream paths, byte sizes, and full SHA-256 hashes; FETCH_RECEIPT.txt carries
one line per file. Retro-pinning of the historical three: repo `DM_61.lean` is
**byte-identical** to upstream at the pinned SHA (retro-pinned clean);
`DM_107.lean`/`DM_142.lean` map to the same upstream paths but differ from
current upstream by upstream's OWN later edits (107: new palomar `formal_proof`
tag; 142: `answer (k : ℕ)` arity change) — honestly labeled UNPINNED-HISTORICAL
with repo-copy hashes recorded; a re-vendor refresh for those two is a 30-second
follow-up if the round wants the pinned-current bytes.

## Standing gaps after this round (the honest residue)

- **G3 (answer-function shape conformance):** still not automated — the
  per-lane type-conformance check (our witness functions vs their sorry-typed
  statement SHAPES) remains the named next build.
- **G5 (statement-direction protocol gate):** the `kernel-statement-fidelity`
  CI job (diff each lane's formal statement against the vendored canonical one)
  is now UNBLOCKED — the nine canonical statements are in-repo at
  `deepmind-comparator/DM_<n>.lean`; building the diff gate is the natural
  next-round DeepMind item.
- **G2 (#708):** unchanged coverage fact.
- **G6 (depth):** unchanged — on 61/107/142 we hold universal-layer proofs +
  Lean kernels + axiom receipts + CI, strictly deeper than statement-level files.

## Fact observed from the vendored bytes

Upstream marks problems 107 and 289 as carrying `formal_proof` attributes —
i.e. 289's statement file self-reports a formal proof upstream. The lane-289
ledger should record this as the comparator context for its next seam attack
(what exactly is proven upstream vs what our lane holds) — queued for the next
DeepMind pass.

## Receipts

- Vendored tree: `TO-PUBLISH/deepmind-vendor-S108/` (9 DM files + 61/107/142
  pinned reference copies + PROVENANCE.md + FETCH_RECEIPT.txt).
- Repo mirror: `deepmind-comparator/DM_203.lean … DM_289.lean` (9 files, this
  round's mirror commit).
- Upstream pin: SHA `e1528c85e79cbeb98f16943eeef9079c068c79e7` (2026-12-06).
