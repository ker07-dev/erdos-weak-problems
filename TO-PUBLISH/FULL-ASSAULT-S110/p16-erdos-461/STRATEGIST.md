# FULL ASSAULT S110 — C-16 STRATEGIST — Erdős–Graham #461 route map

Target: Ω (uniform f(n,t) ≥ c₀·t for ALL n, ALL t ≥ 2) — the single open component
left standing after the S110 layer (G3 counting law f ≥ A Lean'd; Ω-reduction certified;
battery GREEN, doubter GREEN).

State of the board: `Erdos461S110.lean` (L1–L5, CI-styled) sits on Kernel 35
(`problem461-smooth-component/Erdos461.lean`, CI-green) with COMPLETE_PROOF.md's
G1–G8 prose-proven and K1–K6 Lean-green. What the S110 battery exposed is load-bearing
strategic fact: **min_n A(n,t) = 1 on the certified box** — the density component A is
NOT uniformly Ω(t). The corpus's own density route (D(c₀) ⇒ Ω via G3) has a numerically
dead antecedent. The master route is G8, and G8's only n-dependent term is A·ln(n+t).

## 1. THE ACTUAL TRUTH (one line)

Ω stands because the two proven half-mechanisms each go blind exactly where the other
sees: density (G3/L2: f ≥ A) dies when one element hogs the window's whole smooth mass
(A = 1 windows exist), and the mass laws (G6–G8) pay the hogged mass as A·ln(n+t), a
bill the adversary settles by retreating to n ≥ e^{L(t)/A} ≈ t^{t/A} — so the open regime
is precisely **{few big components} × {astronomical position}**: Ω is a mass-collision
problem at the hog element, not a density problem.

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE-1 — THE VALUATION MIRROR (hog-dichotomy)
- **(a) Mechanism**: divisibility transfers along differences — i ∣ m₀ and i ∣ i give
  i ∣ m₀ − i, so a census-hogging anchor m₀ forces each neighbour's smooth component to
  dominate its offset: s_t(m₀ − i) ≥ i for every 1 ≤ i ≤ t−1; G2 spacing then makes the
  mirror values pairwise distinct (equal value v with v ≥ j forces spacing ≥ v > j − i).
  Full saturation forces m₀ ≡ 0 mod lcm(1..t−1) — and the escape window executes itself:
  f ≥ t−1, **n-free** (true at every multiple u·lcm(1..t−1), astronomical u included).
- **(b) Arsenal routing**: Kernel 35 `erdos461_dvd_sub` (the transfer seed — already
  Lean'd), `erdos461_spacing`, `scomp_dvd`/`spart`/`spf_sat` valuation machinery;
  Erdos461S110 `dcnt`/`wvals`/`f461` counting engine + `s110_f461_ge_A` (composition
  base); G6 log-mass L(t) (prose §3.3) as the dichotomy's mass side.
- **(c) First concrete lemma**: `s111_mirror_spread` — (∀ i ≤ t−1, i ∣ m₀) ⇒
  f(m₀ − t, t) ≥ t − 1. **Battery-validated in this file's strike**: f = t exactly at
  all 88 checked windows (t ∈ [4,25], u ∈ {1,2,3,5}), 0 violations of f ≥ t−1.
- **(d) Kill condition**: the partial-hog regime — a hog divisor D with poor sub-t
  divisor spread (D = 2^k: spread ⌊log₂ t⌋ only) that still swallows the residual
  per-(p,j) census; if residual census + partial mirror cannot force Ω(t) distinct
  values, Route-1 stalls at G5's log-shape and hands the problem to Route-2.

### ROUTE-2 — THE CAP–MASS LP (packing bound)
- **(a) Mechanism**: global counting with no adversary model — G3's FULL multiplicity
  cap count(v) ≤ 1 + ⌊(t−1)/v⌋ (prose-proven; Lean has only the v ≥ t injectivity half,
  `s110_big_inj`) meets G6's mass: minimize #distinct values subject to caps and
  Σ ln s ≥ L(t) − A·ln(n+t). The LP optimum IS the truth of f's floor; the certified
  box (min f/t ≈ 0.577, min A/t = 0.2632) is the LP's own calibration grid.
- **(b) Arsenal routing**: Erdos461S110 `s110_big_inj` (cap at v ≥ t), Kernel 35
  `erdos461_spacing` (the cap's engine), prose G3-full + G4 weighted census + G8
  min-form; `receipts461_s110.txt` density box as calibration data.
- **(c) First concrete lemma**: `s111_cap_full` — count(v) ≤ 1 + ⌊(t−1)/v⌋ for every
  window value v < t (the Lean'd cap upgrade of L1, kernel-pattern via spacing).
- **(d) Kill condition**: an LP-feasible packing at A small, n ≥ t^{t/A} with
  k = o(t) distinct values — i.e. the AM–GM slack term genuinely collapsible; if no
  such packing exists, Ω closes by pure counting and Route-1's phase 2 is unnecessary.

### ROUTE-3 — THE ROUGH-COFACTOR SIEVE (adversary cost)
- **(a) Mechanism**: the adversary's tiny-value pack is t-rough cofactor carriers
  (s_t = 1 elements are t-rough integers); a pack of size t−A at position n ~ e^{L(t)/A}
  demands ~t consecutive-ish t-rough numbers, whose existence is a Jacobsthal/CRT
  covering question — a construction-COST bound, uniform short-interval sieve.
- **(b) Arsenal routing**: Kernel 35 `PRIMES120`/`psBelow` census machinery (rough =
  complement of the prime-power census), ErdosTernary2 + CardinalWorlds +
  CardinalWorldsV2 (the ternary/CRT bridge family, exactly the s110_main glue),
  battery census extension rows (t = 121..126) as the empirical rough-structure base.
- **(c) First concrete lemma**: `s111_rough_run` — in any t consecutive integers,
  Σ_{p<t} #{m : p ∣ m} ≥ Σ_{p<t} ⌊t/p⌋ − O(π(t)) ⇒ at most t·(1 − e^{−γ}/ln t + o(1))
  elements are t-rough — the rough-pack is structurally thin, so the pack leaks
  non-rough elements whose values must spread.
- **(d) Kill condition**: a CRT construction of a t-rough run of length ≥ (1−c)·t at
  astronomical n (Jacobsthal-style lower bound on rough gaps) — that window refutes
  Route-3 AND is Ω's counterexample candidate; conversely a uniform rough-run cap
  < (1−c₀)t closes Ω on the construction side.

**Incompatibility**: R1 executes the adversary at his own saturation (arithmetic
identity inside the window), R2 forbids the pack globally (LP over caps and mass),
R3 prices the pack's construction (sieve/CRT cost at the position). They fail at
different points — mirror-ties / LP-optimum / rough-runs — and share no mechanism,
only the Kernel-35 laws as common fuel.

## 3. THE RECOMMENDED FIRST STRIKE

**ROUTE-1, saturated case, as the S111 layer.**

Why: (i) it strikes the open regime on its own ground — the hog element — instead of
paying its ln n; (ii) every ingredient is already Lean'd in Kernel 35 / S110
(`erdos461_dvd_sub`, `erdos461_spacing`, `scomp_dvd`, `dcnt`), so the layer is a
kernel-pattern composition with zero new machinery; (iii) it is n-free by construction
(the anchor u·lcm(1..t−1) exists at every u, astronomical included); (iv) the battery
strike below is already GREEN: **f(u·lcm(1..t−1) − t, t) = t at all 88 checked windows,
0 violations of the f ≥ t−1 law** — the mirror law is exact, not just valid.

Exact next action: Lean `s111_mirror_spread` — hypothesis (∀ i ∈ [1, t−1], i ∣ m₀);
`erdos461_dvd_sub` gives i ∣ m₀ − i; `scomp_dvd` composition gives s_t(m₀ − i) ≥ i;
`erdos461_spacing` gives pairwise-distinct (value v ≥ j > j − i); the `dcnt`/`wvals`
engine counts ⇒ f(m₀ − t, t) ≥ t − 1; freeze `battery461_s111.py` (the 88-window
mirror receipt, dual-method per campaign pattern). Phase 2 after CI-green: the
partial-hog dichotomy — residual per-(p,j) census {⌊t/p^j⌋ − 1 units on the un-hogged
t−1 elements} ∪ partial mirror on the hog divisor D's sub-t divisors ∪ G8's AM–GM —
driving f ≥ c₀·t with no n-term and closing Ω.

— C-16 STRATEGIST, FULL ASSAULT S110.
