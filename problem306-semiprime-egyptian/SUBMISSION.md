# SUBMISSION — Erdős #306, the semiprime-Egyptian lane (juncture round, T10/W100)

**Lane:** `problem306-semiprime-egyptian/` · **Status:** JUNCTURE CELL COMPLETE.
**Artifacts:** `Erdos306Juncture.lean` (1067 lines, 214 theorems, receipt
`E306J_JUNCTURE_GREEN`, 122 `#print axioms` lines, zero `sorry`),
`JUNCTURE306_W100.md` (full derivation), `juncture306.py` (r2 engine),
`strike306juncture.py` (r3 strike), `battery306juncture.py` (6 groups, 20
gates, `BATTERY306JUNCTURE_ALL_GREEN`, live rerun 20.2 s this round),
`juncture306_complete.json` / `strike306_results.json` (records).

---

## PART I — THE PROBLEM (verbatim, statement integrity is law)

> Is it true that every rational number can be expressed as the sum of
> distinct reciprocals of semiprimes?

Campaign-fixed interpretation (round 1, `Erdos306.lean`): denominators
`n_i = p·q`, `p < q` DISTINCT primes, denominators pairwise distinct,
finite sums, targets `m/n` in lowest terms, `0 < m/n < 1` for the sweep
lane. All results below are under this fixed interpretation.

## PART II — THE JUNCTURE LAW (the 4-part statement)

**THE JUNCTURE THEOREM (the weak-(m,n) validity condition, complete at the
sweep window).**

1. **THE p-ADIC NECESSITY LAW (unconditional, any term count, any list).**
   For `P ∈ {2, 3, 5}`: if `P² | n` and `P ∤ m`, then `m/n` is NOT a
   finite sum of reciprocals of distinct-prime semiprimes — Lean-proven at
   arbitrary lists (`no_rep_two_adic` / `no_rep_three_adic` /
   `no_rep_five_adic`), via the canonical common multiple
   `M_P l = P·∏ stripP P x` carrying exactly one factor `P`: the left side
   of the cross-multiplied equation has `v_P = 1`, the right side `v_P ≥ 2`.
2. **THE UNCONDITIONAL PARENT NO.** `1/4` is not representable — at any
   term count, with any list (`quarter_kill_any`). The verbatim question
   ("every rational?") has answer **NO** under the fixed interpretation.
3. **THE SWEEP SUFFICIENCY CERTIFICATE.** Every reduced `0 < m/n < 1`
   with `n ≤ 30` squarefree IS representable: 181 exact witnesses
   (1–47 terms, denominators ≤ 1147 = 31·37), decide-certified in the
   kernel (`valid_n*` boards, 35+31 semiprime certificates) and
   re-verified by exact `Fraction` arithmetic + factorization +
   distinctness.
4. **THE COMPLETE PARTITION (the verdict).** The 277 reduced cells
   `0 < m/n < 1`, `n ≤ 30`, partition exactly:
   **277 = 181 REPRESENTED + 96 IMPOSSIBLE + 0 OPEN — representable ⟺ n
   squarefree at the sweep window.** The 96 impossible cells are the 11
   non-squarefree `n ≤ 30` (4, 8, 9, 12, 16, 18, 20, 24, 25, 27, 28),
   each board fully killed by part 1.

**THE JUNCTURE SEPARATION (the unit).** The window-mass flip lands exactly
at window 31 (`Σ(w) < 1` for all `w ≤ 29`, `Σ(31) = 201097530280 >
L = 200560490130`, Lean `mass_23/29/31` + bounds): the unit's weak
validity passes at 31 while the exact subset-sum FAILS there (exhaustive
`2^11` complement enumeration, dual-verified by an independent MITM hash
join) — weak validity ≠ exact validity at the first weak-valid window.

## PART III — THE PROOF (dual-method; full derivation in JUNCTURE306_W100.md)

- **Necessity** (part 1–2): §2 of the writeup — the cross-multiplication
  bridge (the equation at a common multiple is equivalent to the rational
  equality), the strip machinery (`stripP`, `M_P`), the strip lemma (a
  class member contributes its `P`-free cofactor; distinct primes are
  `mod P` nonzero), the Euclid residue grids at 2/3/5, the valuation
  kill (`v_P = 1` vs `v_P ≥ 2`). Kernel: §1–§4b of `Erdos306Juncture.lean`.
  Dual: the python mechanism census (lcm-squarefree on all 181 witnesses;
  bounded exhaustive negative scans, zero hits).
- **Sufficiency** (part 3): §3 of the writeup — the window subset-sum
  formulation (direct + complement/flip branches), the exhaustive MITM
  (a miss with `≤ 46` admissible items is a certified window-negative),
  the three-mode closure (direct / same-denominator decomposition /
  general split, disjointness by forbidden sets), every witness
  `verify`-gated (exact sum + distinctness + class). Engines:
  `juncture306.py` (r2) + `strike306juncture.py` (r3, 125 s, rerun this
  round byte-identical). Dual: engine A (greedy+backtrack) cross-agreement
  + independent MITM re-derivation + kernel-text back-agreement (battery
  T1/T2/T6).
- **The mass juncture** (the separation): §4 of the writeup — the
  `(S² − Q)/2` identity (dual-formula totals), the monotone ladder, the
  flip at 31, the exhaustive unit-cell negative. Kernel: §5; battery T4/T3.
- **Battery**: `battery306juncture.py` → `battery306juncture_output.txt`,
  6 groups / 20 gates ALL GREEN (live rerun this round), final marker
  `BATTERY306JUNCTURE_ALL_GREEN`.

## PART IV — THE SCOPE (honest; follow-ups labeled as follow-ups)

Unconditional in this submission: the p-adic necessity law at
`P ∈ {2,3,5}` for ALL lists and term counts; the `1/4` counterexample
(the parent NO); every one of the 181 witnesses (exact, decide-certified);
the partition of the full `n ≤ 30` sweep (finite, exhaustive, certified).
NOT claimed: the necessity law at arbitrary `P ≥ 7` (F1); any sufficiency
law beyond `n ≤ 30` (F2); the unit cell beyond window ≤ 31 (F3 — mass
passes at 31, the exact sum fails there; hunt at `w ≥ 37`); the
rational-form kernel statement of the bridge (F4); the descriptive front
beyond `0 < m/n < 1` (F5 — negatives never, integers follow the unit).
Full detail: `JUNCTURE306_W100.md` §7.

**Proposed KURO state change** (for the campaign ledger): #306's
juncture cell is COMPLETE — the weak-(m,n) validity condition is certified
exact at the sweep window with the unconditional parent NO (`1/4`,
Lean-proven any-list any-count) landed. The lane graduates from
"juncture open" to "juncture closed, follow-ups F1–F5 named"; the
campaign-level row moves to the same class as the other certified finite
sweep kills, with the general-sufficiency front (F2) the next strike.
