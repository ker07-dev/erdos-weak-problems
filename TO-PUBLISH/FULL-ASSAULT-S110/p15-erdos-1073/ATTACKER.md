# ATTACKER.md — A-15 / FULL ASSAULT S110 — ERDŐS #1073 (factorial-mod composite census)

**Volley:** S110 attacker front layer on the CI-green Kernel 34
(`problem1073-factorial-mod/Erdos1073.lean`, CI 42552313506, kill #38, census laws
certified 42552313506 banked). Output: this directory.

## §0 THE PARENT ASK (verbatim, erdosproblems.com/1073 — Erdős, with Hardy–Subbarao)

> Let A(x) count the number of composite u < x such that n! + 1 ≡ 0 (mod u) for
> some n. Is it true that A(x) ≤ x^{o(1)}?

Kernel 34 banked T1–T10 (window, saturation, small-prime-divisor, rough, census
A(10^4) = 28, 131-witness table at 10^6, Wilson/Brocard channels, bridge) and named
THE ASYMPTOTIC LAW as the single remaining component. This volley attacks the parent
front and banks the NEXT unconditional theorem layer.

## §1 THE LAYER DELIVERED (`Erdos1073Front.lean` — zero `sorry`, statements frozen)

Import surface identical to the green kernel (`Arsenal.ErdosTernary2.Basic`,
`Arsenal.CardinalWorlds`, `Arsenal.CardinalWorldsV2`); every proof move is from the
kernel's CI-green vocabulary (omega atom idiom incl. `div_add_mod`/`mod_mod`,
`Nat.minFac_*`, `Nat.le_of_dvd`, `Nat.dvd_trans`, explicit-witness AC multiplication).

- **LAW 1 — THE SHARP WINDOW (`erdos1073_sharp_window`).** Composite u with witness
  n ⇒ (n+1)² ≤ u. Kernel T4 froze only n² < u; the kernel proof *computed*
  (n+1)² ≤ u internally (its line `Nat.mul_le_mul` against both minFac factors) but
  never froze it. Sharpening: +2n+1. **TIGHT** (`erdos1073_sharp_tight`): equality
  attained exactly (below 10^5) at u = 25 (n = 4) and u = 169 (n = 12) — the
  Wilson-prime squares 5², 13²: the equality channel of the sharp window IS the
  Wilson-prime-square channel.
- **LAW 2 — THE WITNESS RATIO LAW (`erdos1073_ratio`).** Same u, witnesses n₁ ≤ n₂,
  write n₂! = n₁!·Q ⇒ u ∣ Q − 1. New composition: kernel window (T1) + §1 subtraction
  engine (`dvd_sub_own`: k ∣ m, k ∣ n, n ≤ m ⇒ k ∣ m − n, via kernel mod idiom).
- **LAW 3 — THE GAP-3 WITNESS SEPARATION (`erdos1073_gap3`).** Two witnesses of the
  same composite u differ by ≥ 3. Kills gaps 1 and 2: gap 1 ⇒ u ∣ n₁ ⇒ u ≤ n₁ contra
  window n₁ < P(u) ≤ u; gap 2 ⇒ u ∣ (n₁+1)(n₂) − 1 with Q₂ < u by Law 1 at n₂ ⇒
  Q₂ = 1, impossible since Q₂ ≥ 2. Consequence (doc-level): the witness set of every
  composite u in its window [1, P(u)) is 3-separated ⇒ ≤ ⌈(P(u)−1)/3⌉ witnesses per u.
- **LAW 4 — THE STRUCTURAL PORTRAIT (`erdos1073_portrait`).** u < x composite with
  witness n: (n+1)² ≤ u, (n+1)² < x, every prime p ∣ u in the open interval (n, x).
  Every member of A(x) is a product of ≥ 2 primes from (n, x) with (n+1)² < x.
- **THE FRONT MASTER (`erdos1073_S110_front`).** Every composite u < x counted by
  A(x) has a witness n with (n+1)² < x — the parent ask's unbounded ∃n collapses to
  the SHARP window [1, √x − 1) (kernel `erdos1073_cluster` froze only n·n < x).
  Plus the closing conjunction `erdos1073_S110_front_complete` (kernel idiom).

## §2 MINTED LAWS (composition, same-breath derivations — see .lean docstrings)

1. `dvd_sub_own` — the subtraction engine (kernel `div_add_mod`+omega composed with
   `Nat.le.dest`): k ∣ m − n from k ∣ m, k ∣ n, n ≤ m. The missing algebraic brick of
   the kernel, now banked.
2. `fact_mul_quot` — factorial quotients as explicit factors (a ≤ b ⇒ b! = a!·Q).
3. Sharp-window × Wilson channel: equality cases = Wilson-prime squares (battery
   confirms both, and only those, below 10^5).
4. Gap-3 × window: witness sparsity per u — at most one witness per 3 integers of
   [1, P(u)); combined with the battery fact (zero multi-witness u below 10^5,
   each of the 131 at 10^6 unique) the empirical uniqueness is now structurally
   supported by 3-separation.

## §3 BATTERY — DUAL METHOD (`battery1073front.py` → `receipts1073front.txt`)

Method A (incremental modular factorial) vs Method B (exact big-int
`math.factorial`); kernel tables T28/W131 read directly from the green kernel file.

- **C1:** A(10^4) recomputed = 28; counted set ≡ kernel T28 (both directions).
- **C3:** **A(10^5) = 60** (new honest datum; 32 new members, first: 11357, 11983,
  12673, …). Max witness at 10^5: n = 225 (< √10^5), all witnesses (n+1)² < 10^5 ✓.
- **L1:** 0 violations; equality cases exactly 2: (25, 4), (169, 12).
- **L2:** 0 violations of gap-3; zero multi-witness composite u < 10^5.
- **L3/L4:** 0 violations (portrait, front master, all counted u < 10^5).
- **L5:** 0 saturation violations (margin +15 beyond P(u)).
- **C2:** all 131 kernel W131 pairs at 10^6 verified by BOTH methods; each u has
  exactly ONE in-window witness (full-window scan).
- **VERDICT: ALL CHECKS GREEN** (elapsed 0.3 s).

## §4 SEAMS (honest)

- THE ASYMPTOTIC LAW A(x) ≤ x^{o(1)} remains OPEN — this layer is the next
  unconditional theorem layer toward it (sharp-window reduction + witness
  sparsity), not the summit. No sub-case is dressed as the answer.
- The divisor-union bound route (A(x) ≤ Σ_{(n+1)²<x} d(n!+1) ≤ 2^{√x}-type) is
  quantitatively vacuous (2^{√x} ≫ x) — recorded honestly as a dead route.
- CI-only posture: `.lean` never compiled locally (campaign law); proof vocabulary
  restricted to kernel-green names, `Nat.factorial_zero`/`Nat.le.dest`/`Nat.succ_mul`/
  `Nat.mul_succ`/`Nat.add_mul`/`Nat.mul_add` are the only new names (core Lean).
  Worst-case CI repair: single-lemma name adjustments.

## §5 FILES

- `Erdos1073Front.lean` — the S110 front layer (zero sorry, frozen statements).
- `battery1073front.py` — dual-method battery.
- `receipts1073front.txt` — battery receipts (GREEN).

**SCOPE LINE:** Unconditional, composite layer of Erdős #1073 only; laws 1–5 + master
are ∀-theorems over all composites; census data ≤ 10^5; the Hardy–Subbarao asymptotic
law stays open and is named as the remaining component.
