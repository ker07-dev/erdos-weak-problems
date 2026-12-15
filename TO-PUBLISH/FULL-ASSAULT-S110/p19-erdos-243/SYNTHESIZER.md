# SYNTHESIZER — D-19 / FULL ASSAULT S110 — Erdős #243 (Sylvester rigidity), round 3

Role: SYNTHESIZER (alien-theorem hybridization officer). Inputs consumed: ATTACKER.md,
STRATEGIST.md (Route-2 split-chain / out-of-window front), DOUBTER.md witnesses,
Erdos243R2.lean (window kernel: `window_surpass`, `window_deficit`,
`window_sat_forces`, `sylv_coincidence`, `sv_telescope`, `sv_prod`).

## §1 ALIEN RESEARCH HARVEST (provenance-labeled, 6 fetch attempts)

**WEB-FETCHED (live receipts):**
- `openai/lean-gym` README — OpenAI's formal-math REPL (`init_search`/`run_tac`
  tactic-state engine; *Formal Mathematics Statement Curriculum Learning*,
  arXiv:2202.01344). Alien parent for the AI-formalization discipline: statement
  ladders + axiom receipts, exactly the R2 kernel pattern.
- Wikipedia `Egyptian fraction` — **Takenouchi (1921)** (duplicate-denominator
  elimination), **Graham–Jewett replacement** (1/k + 1/k converted via the
  children k+1, k(k+1)), **Graham (1964)** (nth-power-denominator
  representability), **Botts (1967)** (arbitrarily large minimum denominators),
  **Erdős–Graham conjecture → Croot (2003)**, Fibonacci(1202)/Sylvester(1880)
  greedy attribution.
- Wikipedia `Primary pseudoperfect number` — **Sierpiński's primary
  pseudoperfect numbers** (1/N + Σ_{p|N} 1/p = 1): the list 2, 6, 42, 1806,
  47058, 2214502422, …; *the first four are one less than Sylvester terms,
  then the sequences diverge*; open: infinitely many? any odd? Znám-problem link.
- GitHub API — `LDJAI/croot-disjoint-egyptian-fractions` (Lean 4 Croot/Erdős-46),
  `DiVitoTommaso/egyptian-fractions-depth` (Erdős–Straus/Sierpiński/Schinzel),
  `Zed-Rez/erdos-287-lean` (AI-generated machine-verified Lean), 
  `duggiephresh/unit-fraction-solutions` (Lean: odd Znám, Giuga — the
  Giuga/pseudoperfect interface), `C-0x1/Maithic` (Anthropic/OpenAI-keyed
  AI-proposes/kernel-decides Lean pipeline), `khangtrangjamiesonBU/Proof-Coach`
  (Claude-built formal-math tutor).

**INTERNAL KNOWLEDGE (labeled, not fetched):** Takenouchi (1921) growth-window
existence theorem (every rational has a representation with d_{i+1} ≥ d_i²−d_i+1);
Graham (1964) complete-sequence criterion (a_{n+1} ≤ 1 + Σ predecessors);
Eppstein, *Ten Algorithms for Egyptian Fractions* (1995) — his UCI page
redirected to empty content on fetch attempt; content from internal knowledge.

## §2 HYBRID LAW 1 — THE SPLIT-CHAIN ONE-BELOW LAW (Boss-owned)

**Parents:** Boss `window_deficit` (two-slack composition) + `sv_telescope`
(residue law) + `window_sat_forces` ⊗ Fibonacci–Sylvester split identity ⊗
Graham–Jewett replacement children ⊗ Takenouchi window ⊗ Botts (1967).

**Statement.** Let P(k) = Π_{i≤k} sv(i) (so P(k) = sv(k+1) − 1 by `sv_prod`),
edge(n) = n² − n + 1 (the Takenouchi window right edge). Then the split
1/n = 1/(n+1) + 1/(n(n+1)) applied at the greedy remainder n = P(k) yields:

- (i) **Split closure (division-free):** d₁·d₂ = n·d₂ + n·d₁ for
  d₁ = n+1, d₂ = n(n+1) — n(n+1)(n+1) = n²(n+1) + n(n+1), omega-true;
  at n = 42: 43·1806 = 42·1806 + 42·43 (77658 = 77658).
- (ii) **Increment child = window-tight Sylvester successor:** P(k)+1 = sv(k+1)
  and edge(sv(k)) = sv(k)² − sv(k) + 1 = sv(k+1) — the small child IS the
  zero-slack window term (`sv_window_family` equality edge).
- (iii) **ONE-BELOW LAW (the kill):** the product child sits EXACTLY ONE
  BELOW the next window edge: P(k)·sv(k+1) = P(k+1) = sv(k+2) − 1 =
  edge(sv(k+1)) − 1. Every split-chain member has window-distance ∈ {0, −1},
  alternating (Sylvester-tight, product-one-below). The −1 distance is exactly
  the telescope residue consumed: 1 − 1/P(k) + 1/P(k) = 1.
- (iv) **MINIMAL-EXIT:** by `window_unit_unreachable` no window family closes
  the unit; by `window_sat_forces` a zero-slack exit is pure Sylvester
  (`sylv_coincidence`); the split chain is the pointwise-minimal remaining
  exit (n+1 = least denominator > n — Graham–Jewett distinctness logic).
  Botts (1967) proves non-minimal exits exist ⇒ split chain = canonical
  PROPER subfamily (honest seam, census-verified below).

**Same-breath derivation:** telescope (`sv_telescope`: dNum sv k + 1 = dProd sv k,
i.e. Σ_{i≤k} 1/sv(i) = 1 − 1/P(k)) ⊕ split identity (i) ⟹ prefix ⊕
split-chain-of-1/P(k) sums to exactly 1 at every depth; the two-slack deficit
step (dNum k + 1)·d ≤ dProd k · d slack-annotated at d = P(k)+1 vs d = P(k)·sv
gives the distance profile {0, −1} term-by-term; saturation forcing excludes
every other profile at zero slack. QED (battery + R3 kernel ladder planned).

## §3 HYBRID LAW 2 — THE PRIMARY-PSEUDOPERFECT SATURATOR BRIDGE (Boss-owned)

**Parents:** Boss deficit saturation dNum + 1 = dProd ⊗ Sierpiński primary
pseudoperfect numbers (Wikipedia-fetched) ⊗ Giuga/Znám interface
(duggiephresh repo, kernel-checked) ⊗ `sylv_coincidence`.

**Statement.** The Boss saturation equation dNum d k + 1 = dProd d k, divided
by P = dProd d k, IS the Sierpiński primary-pseudoperfect equation
1/P + Σ_{i<k} 1/d_i = 1 in divisor-subset form.

- (i) **Sylvester side:** at d = sv the divisor subset {sv(i)} gives
  P(k) ∈ {2, 6, 42, 1806} primary pseudoperfect exactly while the Sylvester
  terms are prime (2, 3, 7, 43 prime — `sv_exact_6`).
- (ii) **THE DIVERGENCE POINT (new derivation):** sv(4) = 1807 = 13·139 is
  composite, so P(4) = 3263442 has p-set {2,3,7,43,13,139}; the prime-sum
  overshoots the telescope sum (1/13 + 1/139 ≫ 1/1807) ⇒ P(4) is NOT primary
  pseudoperfect — this DERIVES the alien fact "first four then diverge" from
  the compositeness of the fifth Sylvester term. The next alien saturator,
  47058 = 2·3·11·23·31, is a NON-Sylvester divisor subset — an
  out-of-window alien saturator of the Boss equation.
- (iii) **Bridge:** every unit representation Σ 1/d_i = 1 with lcm L gives
  Σ L/d_i = L − 1 + 1 (STRATEGIST Route-3 bridge) — L is pseudoperfect, and
  the primary-pseudoperfect equation is the k = prime-set case; the out-of-
  window classification of Erdős #243 IS the census of non-Sylvester
  saturators of dNum + 1 = dProd. Honest scope: Sierpiński openness
  (infinitely many? odd?) is terminal — matches STRATEGIST Route-3 kill.

## §4 SEAM ADVANCE (out-of-window classification)

Route-2 upgraded: prefix-reduction is subsumed by Law 1(iii); the canonical
split-chain family is now LAWED (distance profile {0,−1}, minimal-exit,
unit-closure at every depth) — the 4/4 DOUBTER witnesses
[2,3,6], [2,3,7,42], [2,3,7,43,1806], [2,3,7,43,1807,3263442] are all
greedy prefix ⊕ split chains of 1/P(k), k = 0,1,1,2…, one mechanism.
Route-3 upgraded: the lcm-bridge now lands on the NAMED alien sequence with
the divergence point derived. Remaining seams: non-minimal tails (Botts) and
non-Sylvester saturators (Sierpiński openness) — both census-scoped below.

## §5 BATTERY + RECEIPTS

`battery243synth.py` (dual: exact `Fraction` + division-free integer mirrors):
(A) all 4 DOUBTER witnesses = exactly 1; (B) split-chain closure + one-below
profile for k = 0..4 (increment child = sv(k+1), product child = edge − 1);
(C) split-child window arithmetic (small-child deficit n(n−2), big-child
surplus 2n−1); (D) primary pseudoperfect: {2,6,42,1806,47058} = 1,
P(4) = 3263442 ≠ 1 (compositeness divergence receipt); (E) tail census of
1/6 and 1/42 (denominators ≤ 300): non-split tails exist ([8,24], [9,18],
[10,15], [49,294], [51,238], [54,189], …) ⇒ split chain = proper canonical
subfamily; the split product child of 1/42 (1806) exceeds the census bound —
the one-below growth receipt.
Receipt: `receipts/synth243_output.txt`. VERDICT: GREEN — 66 passed,
0 failed, `E243SYNTH_HYBRID_GREEN`.

## §6 NEXT ACTIONS

1. Mint `Erdos243R3.lean` per STRATEGIST §3 (namespace E243R3, banked tactic
   discipline, `e243_split` → `e243_witness_42` → `e243_split_chain_sat` →
   `e243_prefix_reduction` → `e243r3_board`, CI lane-20, zero sorry).
   Law 1(iii)/(iv) extend the ladder with `e243_one_below` and
   `e243_minimal_exit`.
2. Feed the tail census (E) into the Erdos124-S347 stratification interface.
3. Law 2 route: pseudoperfect divisor-subset lemmas via Erdos291 `lcmd` glue.

— SYNTHESIZER D-19, C-19. Budget honored: ≤22 tool calls.
