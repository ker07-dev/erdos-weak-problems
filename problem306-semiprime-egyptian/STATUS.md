#306 STATUS — round-3 JUNCTURE COMPLETE (T10/W100), branch campaign.

- LANDED (round 3, T10 — THE JUNCTURE CELL): Erdos306Juncture.lean — 1067
  lines, namespace E306J, 214 theorems, receipt `E306J_JUNCTURE_GREEN` +
  122 `#print axioms` lines, zero sorry (core Lean 4 + vendored Arsenal,
  no local lake run per NO-OOM).
- THE JUNCTURE VERDICT: 277 reduced cells 0 < m/n < 1, n <= 30, partition
  EXACTLY 181 REPRESENTED + 96 IMPOSSIBLE + 0 OPEN — representable <=> n
  squarefree at the sweep window (e306j_sweep_complete: valid board ∧
  invalid board). Invalid side: the p-adic kill laws at P ∈ {2,3,5} for
  ARBITRARY lists and term counts (no_rep_two/three/five_adic) + the 11
  invalid boards (invalid_n4..n28, 96 kills) + 12 seed corollaries.
- THE PARENT NO: quarter_kill_any — 1/4 is not representable at ANY term
  count (unconditional counterexample under the fixed interpretation).
- THE JUNCTURE SEPARATION: mass flip at window exactly 31 (mass_23/29/31
  decide literals: 6166988769 < 6469693230, then 201097530280 >
  200560490130); the <=31 unit cell exhaustively negative (2^11 complement
  enumeration, dual MITM hash join).
- ENGINES: juncture306.py (r2: J1-J3 + 128-cell board, 53 open) ->
  strike306juncture.py (r3: three-mode closure — direct / decomposition /
  general split, exhaustive MITM; 125s, rerun this round byte-identical;
  STRIKE306_DONE, 0 open). Records: juncture306_results.json,
  strike306_results.json, juncture306_complete.json (181 witnesses).
- BATTERY: battery306juncture.py — 6 groups / 20 gates ALL GREEN (live
  20.2s this round), marker BATTERY306JUNCTURE_ALL_GREEN.
- WRITEUP: JUNCTURE306_W100.md (full derivation, complete tables, dual
  receipts); SUBMISSION.md (4-part law structure).
- FOLLOW-UPS (labeled): F1 p-adic law at arbitrary P >= 7; F2 general
  sufficiency beyond n <= 30; F3 the unit cell beyond window <= 31 (mass
  passes at 31, exact fails); F4 the bridge as a named kernel lemma; F5
  the descriptive front beyond 0 < m/n < 1.

#306 STATUS — round-1 kernel (W56-2), branch campaign.

- LANDED: problem306-semiprime-egyptian/Erdos306.lean — 747 lines, namespace
  E306, header per spec (Arsenal 3-import, maxRecDepth 65536, maxHeartbeats
  4M), zero unproved obligations, receipt `E306_SEMIPRIME_GREEN` + 56
  `#print axioms` lines.
- DEFINITIONS: isPrimeSmall (trial division), isSemiprime (p ≤ q general),
  isSemiprimeD (p < q campaign class) + imp; 9 prime certs (2..23) via
  isPrimeSmall.of_bound (house omega/Nat.mul_le_mul pattern); 66 semiprime
  certificates (33 denominators × both forms) + e306_semiprime_law.
- REPRESENTATIONS LANDED (19 decide-certified identities, python-verified
  via Fraction arithmetic in hunt_w56*.py): 1/2 (9 terms, D=2730), 2/3 (21,
  D=9699690), 3/5 (13, D=510510), 4/5 (23, D=223092870), 5/6 (28, D=223092870),
  3/10 (8, D=30030), 2/5 (8, D=2730), 3/7 (7), 4/7 (10), 1/3, 1/5, 1/7, 2/7
  (3 each), 3/13, 3/11, 8/21, 3/14, 2/21 (2), 1/6 (1) + 18 distinctness laws
  (strict chains) + e306_rep_board / e306_distinct_board / e306_witness_board.
- STRUCTURE: semiprime_even (4 ≤ n), semiprimeD_six (6 ≤ n), split_lemma +
  4 amicable-triple decide certs (2,3,5 / 2,5,7 / 3,5,7 / 2,3,7), Arsenal
  bridge (isTernaryDigit_* + v2r_mul_three at anchor 21 = 3·7).
- OBSTRUCTION: no_rep_quarter_two — 1/4 has NO two-term distinct-semiprime
  representation (1/4 and 3/4 are structurally impossible under the campaign
  squarefree-b law, not engine misses).
- NOT LANDED this round: the UNIT 1 = Σ 1/n_i (DFS exhausted over windows
  ≤ 53; pair-reciprocal totals only ~0.90L up to ≤ 23, exact complement
  subset-sums hard) — round-2 path: MITM/LP or staged disjoint windows.
- Semiprime_density_floor SKIPPED per mission (needs Bertrand, round 2).
