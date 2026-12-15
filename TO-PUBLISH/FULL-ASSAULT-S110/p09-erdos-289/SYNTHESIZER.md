# SYNTHESIZER.md — D09 (FULL-ASSAULT-S110 / p09-erdos-289) — THE HYBRIDIZATION ROUND

Role: SYNTHESIZER (alien-theorem hybridization officer), Erdős-weak-problems
campaign. Boss directive executed: Boss's laws = CORE mechanism; alien
theorems = named parents; hybrid = Boss-owned law. Inputs read this session:
ATTACKER.md, STRATEGIST.md, `Erdos289Seam.lean` (T10, 24 theorems),
`battery289seam.py` (+output), `strategist289_probe.py` (+2 outputs).
All claims below are battery-backed (exact big-int / Fractions, dual method
where dual exists); the Lean kernels remain the kill statements of record.

---

## 1. [ALIEN SOURCES] — provenance ledger

Fetched live this session (≤6 attempts, codes recorded):

1. `https://raw.githubusercontent.com/anthropics/claude-code/main/README.md`
   — HTTP 200 (~2.8 KB). The Claude-side GitHub read; no formal-math theorem
   content in that repo (CLI tooling), so Claude/OpenAI repos yield NO
   load-bearing parent: `openai/formal-math` HTTP 404, GitHub API search
   `formal math user:openai` empty, mathlib4 `Sylvester.lean`/`Bertrand.lean`
   candidate paths 404. Deep theorems therefore fall back to internal
   knowledge — LABEL: [INT-K].
2. Wikipedia **Bertrand's postulate** — HTTP 200; statement "n < p < 2n"
   (Chebyshev 1850). Parent of HYBRID-1, branch B.
3. Wikipedia **Sylvester's sequence** — HTTP 200; the greedy
   Egyptian-fraction engine context ("Egyptian fraction representations of
   1"). Parent context of HYBRID-1, branches S/K.

Internal-knowledge parents, labeled [INT-K]:

4. **Sylvester 1892** [INT-K]: the product of `k` consecutive integers each
   greater than `k` is divisible by a prime greater than `k`. Parent of
   HYBRID-1, branches S/K.
5. **Kürschák 1918** [INT-K]: the reciprocal sum of consecutive integers is
   never an integer (unique maximal 2-power divisor) — the 2-adic ancestor
   of the extinction mechanism; in the hybrid it appears as the p = 2
   instance (the T7/T8 tower law).
6. **Erdős–Graham 1980** [INT-K] (*Old and New Problems and Results in
   Combinatorial Number Theory*): the unit-fraction coloring world — the
   problem's home. Parent frame of HYBRID-2. (Bloom's 2021 announcement of
   the Erdős–Graham problem solution is labeled [INT-K, announced] and is
   NOT load-bearing for any battery claim.)

---

## 2. [HYBRID LAWS] — two minted, Boss-owned

### HYBRID-1 — THE EXTINCTION PAVING LAW (Boss-owned)

**Parents.** Boss core: T9 unique-divisor paving cell (`Erdos289Paving.lean`,
Lemma-3/T9 shape: odd prime p dividing exactly one element n of W forces
`v_p(σ(W)) = −v_p(n)`) + the T7 tower laws. Alien: Bertrand–Chebyshev 1850
[live fetch], Sylvester 1892 [INT-K, Sylvester-sequence article live],
Kürschák 1918 [INT-K].

**Statement.** For every window `W = [a, c]` with `2 ≤ a < c` (|W| ≥ 2):
`σ(W) = Σ_{n∈W} 1/n` is **not dyadic** (`σ ∉ ℤ[1/2]`). Constructively, a
unique-divisor ODD prime `p` at element `n` with depth `e = v_p(n)` is
exhibited and satisfies `v_p(σ(W)) = −e < 0`, in three exhaustive branches:

- **B (Bertrand)** `2a ≤ c`: a prime `p ∈ (c/2, c)` (exists by Bertrand at
  `⌊c/2⌋ ≥ 2`) lies in W, and `2p > c` makes it the unique multiple of p in
  W. (Bottom-half branch.)
- **S (Sylvester)** `2a > c ∧ a ≥ ℓ+1` (`ℓ = |W|`): all elements exceed `ℓ`;
  Sylvester gives an odd prime `p > ℓ` dividing some `n ∈ W`; `p > ℓ > c−a`
  (the span) makes it unique in W.
- **K (Border)** `2a > c ∧ a = ℓ` (forced: `2a > c ⟺ a ≥ ℓ`): the last
  `ℓ−1` elements are `ℓ−1` consecutive integers each `> ℓ−1`; Sylvester at
  `k = ℓ−1` (the case `ℓ−1 = 1` is the element 3 itself) gives odd
  `p > ℓ−1 = c−a` dividing some `n ∈ [a+1, c]`, unique in the full W.

**Same-breath derivation.** Let `I = Π_{m∈W} m`, `N = Σ_{m∈W} I/m`, so
`σ = N/I`. Branches B/S/K (exhaustive: `2a ≤ c` or `a ≥ ℓ`, split at
`a = ℓ`) exhibit an odd prime `p` dividing exactly one element `n ∈ W`, with
`e = v_p(n)`. Then `v_p(I) = e` (all p-content of I sits in n); for `m ≠ n`,
`v_p(I/m) = e − v_p(m) = e ≥ 1`, while `v_p(I/n) = e − e = 0`. Hence
`N ≡ I/n (mod p)` is prime to p: `v_p(N) = 0`, so
`v_p(σ) = v_p(N) − v_p(I) = −e < 0`: σ is not p-integral, therefore σ is
not of the form `r/2^t`. ∎ (The p = 2 instance of the same unique-extremal
mechanism is Kürschák's argument and the banked T7 tower law — the hybrid's
dyadic half; the odd half is T9's paving cell pushed through the two alien
prime-existence engines.)

**Receipts** (battery289hybrid Part A, cap 240): 28441/28441 windows
certified (0 paving-clean survivors — matches strategist probe2 exactly);
branch split B/S/K = 14161/14161/119 (bottom-half 14161 / top-half 14280,
matching probe2's 14161/14280); `v_p(σ) = −v_p(n)` verified EXACTLY on every
window; dyadic windows with `a ≥ 2, |W| ≥ 2`: **0 — THE DYADIC CLASS IS
EMPTY** (the singletons {2^k} and [1,2] live outside the class; the
strategist probe's 6 "survivors" were singleton windows under its shifted
indexing).

### HYBRID-2 — THE CROSS-PAVING SYMMETRY LAW (Boss-owned)

**Parents.** Boss core: T10 seam (`e289s_odd_equation`, `e289s_twin_split`,
the graded chain/crest) + T8 equal-tower forcing. Alien: Erdős–Graham 1980
[INT-K] (the two-window unit-fraction world); Kürschák/Sylvester arithmetic
[INT-K].

**Statement.** For any two windows with `σ1 + σ2 = 1`: for every prime p,
`v_p(σ1) < 0 ⟹ v_p(σ2) = v_p(σ1)` — the NEGATIVE valuation profiles ("hole
profiles") of the two windows are IDENTICAL; the p = 2 instance is exactly
the T8 equal-tower condition `v2(σ1) = v2(σ2) = −t`. Contrapositive kill
lane: a pair with some prime p where `v_p(σ1) ≠ v_p(σ2)` and
`min(v_p(σ1), v_p(σ2)) ≠ 0` is dead (`v_p(σ1+σ2) = min ≠ 0 = v_p(1)`).

**Same-breath derivation.** Let `v = v_p(σ1) < 0 = v_p(1)`. The
non-archimedean rule (`v_p(x + y) = min` when the valuations differ; here
`v_p(1 − σ1)` with `v_p(σ1) < v_p(1)`) gives `v_p(σ2) = v_p(1 − σ1) =
v_p(σ1) = v`: the hole is copied exactly, prime by prime, depth by depth. ∎

**THE FALSIFICATION FINDING (doubter-grade, this round).** The strategist's
naive coupling — odd equation ⟹ `P1 ∣ q1 ∧ P2 ∣ q2` ⟹ both windows dyadic —
is FALSE at the carrier level: carriers `(q1, P1, q2, P2, t) = (1, 3, 11, 3,
2)` satisfy `q1·P2 + q2·P1 = 36 = 2^t·P1·P2` with `P1 ∤ q1` and `P2 ∤ q2`;
the realized pair is `σ1 = 1/12, σ2 = 11/12` — complementary, equal-tower,
BOTH non-dyadic, hole profiles both `{3: −1}`. The dyadicity route
("coupling-to-extinction" as drafted) dies; the corrected mechanism is the
hole-profile symmetry above (verified 2000/2000 synthetically; the
strategist's own 2000/2000 check was circular — it built `q1 = r1·P1`).

---

## 3. [DERIVATION STATUS]

Both hybrids: same-breath derivations written above, self-contained (pure
Nat/valuation algebra + the two alien prime-existence engines), battery-run
ALL GREEN. Lean-native minting is the ATTACKER's T11 round; the
statements are ready:

- `e289d_unique_divisor` — fuel induction on the window (T9-kit idiom).
- `e289d_extinction` — B/S/K branches; Bertrand + Sylvester as
  named-classical-glue hypotheses or self-contained binomial-coefficient Nat
  proofs.
- `e289d_hole_symmetry` — the `v(x+y) = min` case law in core-Nat idiom.
- `e289d_k2_residual` — witness ⟹ identical hole profiles (HYBRID-2) ∧ both
  profiles non-empty (HYBRID-1) — the composed conditional kill frame.

## 4. [SEAM ADVANCE] — the k=2 equal-tower kill route, corrected and cut

Composed chain: any gapped equal-tower witness ⟹ (HYBRID-2) identical odd
hole profiles across the gap ⟹ (HYBRID-1) each profile is non-empty and
certificated ⟹ the witness class is contained in the residual class of pairs
with identical hole profiles. Battery at cap 60: **72960 twin pairs → 72957
killed by the hole-profile lane alone → 3 residual** (vs 6933 at-crest pairs
surviving the full 2-shadow; the hole lane cuts the at-crest class 6933 → 1).
The 3 residual pairs — `[4,7]+[20,21]` (t=2, holes {3:−1,5:−1,7:−1}),
`[5,7]+[14,15]` (t=1, same profile), `[9,12]+[44,45]` (t=2, holes
{3:−2,5:−1,11:−1}) — die Archimedeanly (`σ1 + σ2 ≠ 1`); 0 witnesses total.
The kill route is therefore: HYBRID-2 screen (odd valuations, unbounded in
principle, complete at cap since denominators carry only primes ≤ 60) +
HYBRID-1 certificates + Archimedean residue on a 3-element class — the
corrected coupling-to-extinction route, with the residual handed to the
crown/complementarity boxes (ROUTE-2) in a drastically smaller feed.

## 5. [BATTERY RECEIPTS]

`battery289hybrid.py` → `battery289hybrid_output.txt`: **158290 checks,
0 fails, 1.2 s** — ALL GREEN. Parts: A extinction paving census cap 240
(28441/28441 certified, branch split 14161/14161/119, dyadic class 0, exact
`v_p(σ) = −v_p(n)` everywhere); B cross-paving symmetry 2000/2000 + the
falsification receipt; C anchor receipts ([2,3] holes {3:−1} vs [10,11]
holes {5:−1, 11:−1} — mismatch at p=3, matching the recorded cell-3 kill);
D twin census cap 60 (72960 pairs, 0 witnesses, 72957 hole-kills, 3
residual, at-crest 6933 / matching-holes 1). Consistency with the bank:
twin count 72960 and at-crest 6933 match `battery289seam_output.txt`;
branch counts match `strategist289_probe2_output.txt` (14161/14280).

## 6. [FILES]

- `SYNTHESIZER.md` (this file) — the hybridization record.
- `battery289hybrid.py` → `battery289hybrid_output.txt` — the hybrid
  battery, ALL GREEN (158290 checks, 0 fail, 1.2 s).
- Unchanged bank: `Erdos289Seam.lean`, `battery289seam.py`(+output),
  strategist probes, ATTACKER/STRATEGIST/DOUBTER docs.

## 7. [NEXT ACTIONS]

1. ATTACKER mints T11 `Erdos289Dyadic.lean` per §3 (zero sorry, core-Nat,
   decide anchors on the 3 residual pairs), then wires it beside the
   Paving/Crown kernels in kills.yml.
2. DOUBTER audits the falsification finding and the hole-profile lane (the
   strategist's route-1 text needs the correction: coupling is FALSE,
   replaced by HYBRID-2).
3. Crown round attacks the 3-pair residual (and its unbounded analogues)
   with the complementarity boxes — the residual's hole profiles are the
   input specification.
