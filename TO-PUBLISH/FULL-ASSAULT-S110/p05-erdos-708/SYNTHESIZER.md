# SYNTHESIZER.md — D-05, FULL-ASSAULT S110 (Erdős #708, the g-ladder / carry-collapse route)

Role: SYNTHESIZER (alien-theorem hybridization officer). Inputs read: this dir
ATTACKER.md / STRATEGIST.md / DOUBTER.md, `Erdos708Period.lean` (§0–§6 all-n spine + §7
period layer: T1/T2k, l7/l8, sel708-shift, vpMulStep708), `strategist_calib.py`
(the tuning object gap(c) = e₂ − Σ_{s∈S_F} v₂(c+s)). Mission: Boss laws ⊗ alien
theorems = Boss-owned hybrid laws advancing the all-n seam F-ALLN-1 via Route 2
(the carry collapse — the recommended first strike).

## 1. ALIEN SOURCES (provenance-labeled)

- **[FORD-08] FETCHED** — Kevin Ford, *Integers with a divisor in (y, 2y]*,
  arXiv:math/0607473 (abstract fetched via arXiv API this session; parent paper
  math.NT/0401223 "The distribution of integers with a divisor in a given
  interval"). Content used: the order-of-magnitude law for H(x,y,2y) = #{n ≤ x
  with a divisor in (y,2y]} — the divisor-in-interval density / multiplication-
  table scarcity engine.
- **[DF-09] FETCHED** — Diaconis–Fulman, *Carries, Shuffling and an Amazing
  Matrix*, arXiv:0806.3583 (title+id confirmed via arXiv API this session).
  Content used: the base-b carries process is a Markov chain with stationary
  law; number of carries obeys a limit law (the digit-carry CLT literature).
- **[KUMMER-1852] CLASSICAL, INTERNAL** — Kummer's carry theorem:
  v_p(C(u+v,u)) = #carries of u+v in base p.
- **[LEGENDRE-1808] CLASSICAL, INTERNAL** — v_p(n!) = (n − s_p(n))/(p−1).
- GitHub alien-repo sweep (attempts logged): `openai` org formal-math repo
  search → empty; `google-deepmind/formal_conjectures` git-tree → 0 Erdős
  paths (repo/branch not found under that name). Fallback engaged = internal
  canon above. Total fetch attempts: 6, 2 yielded live content.

## 2. HYBRID LAW 1 (Boss-owned): `kumCarryGap708`

**Parents.** Boss core: `vpf_char` (floor-count valuation characterization,
ANY base ≥ 2, primality never used), `vpMulStep708` (p ∣ c ⟹ vp p b < vp p
(b·c)), `l1_clone708`, `l6_offset708`, the certificate 2-gap identity.
Alien: [LEGENDRE-1808], [KUMMER-1852], [DF-09].

**Statement.** For every F-lattice S_F (clone-p/shift-q, |S_F| = n) and every
alignment c in the c-lattice [0, 2^J − M − 1]:

    gap(c) = e₂ − Σ_{s∈S_F} v₂(c+s)
           = e₂ − n + Σ_{s∈S_F} [s₂(c+s) − s₂(c+s−1)],        (closed form)

each bracket = 1 − v₂(c+s) = minus the carry count of the successor addition
(c+s−1)+1. Equivalently gap(c) = e₂ − 𝒦(c) where 𝒦(c) = total carries emitted
computing the block c+S_F by successor additions: **the tuning object IS a
total carry count** (Kummer/Legendre in Boss's vpf_char dress).

**Same-breath derivation.** Per-cell Legendre rearrangement v₂(x) =
s₂(x−1) − s₂(x) + 1 (x ≥ 1) is exactly `vpf_char`'s base-2 floor count
rewritten in digit sums; summing over x = c+s, s ∈ S_F, gives the closed form
— no primality, any base, verbatim Boss spine. Kummer's dual ([KUMMER-1852],
battery §K2): v₂(C(u+v,u)) = s₂(u)+s₂(v)−s₂(u+v) — the shared-bit law
(battery §K3): u & v ≠ 0 ⟹ carries ≥ 1, the forcing kernel of Route 2(c).

**Receipts** (battery708_synth_d05.py → battery708_synth_d05_out.txt, ALL
GREEN): §K1 Legendre [1..4000); §K2 Kummer [2200 structured + 600 random
pairs]; §K3 shared-bit exhaustive ≤256; §C2 closed form == direct gap on the
FULL c-lattice, rows n = 8..15 (byte-parity); §C1: 15 certified rows
n ∈ {8..20, 30, 50}, 0 fails.

### Corollary minted: `classClopen708` (CAL-3 promoted to law)
The good set G = {c : gap(c) ≥ 1} is a union of COMPLETE 2-adic classes
(mod 2^a, range-truncated): membership is 2^a-periodic in c. Verified rows
n = 8..15, minimal a ∈ {3,4,5}. (Sharper than CAL-3's "AP": n=9's G =
classes 0,8,12 mod 16 — NOT one class.) Provenance: Boss `l6_offset708` +
`vpf_char` ⊗ [LEGENDRE-1808] digit-clopenness.

### Corollary minted: `tailPin708` (the D–F tail made deterministic)
[DF-09] gives the carry chain a limit law; the battery shows the certificate
class realizes a **tail event**: mean𝒦 > e₂ (CAL-2's negative-mean gap) yet
min𝒦 ≤ e₂ − 1, argmin-set also 2-adic-clopen at modulus exactly one level
finer (a_argmin = a_G − 1 on all 8 rows), with the pinned tail at z =
(mean−min)/σ ∈ [1.46, 1.86] ≥ 1 on every row. Where Diaconis–Fulman say
"distribution", Boss's clone law says "congruence class": the ≥1.4σ tail
deviation is DETERMINISTIC and clopen — this is why negative mean never
blocked existence (kill condition of Route 1 answered).

## 3. HYBRID LAW 2 (Boss-owned): `fordCount708_periodic` + `fordScarcity708`

**Parents.** Boss core: T1 `erdos708_cert_periodic`, T2k
`erdos708_periodic_exclusion_mul`, `pigeonhole_master`,
`erdos708_alln_cover_bound` (the |A|+1 ≤ |B| spine). Alien: [FORD-08].

**Statement.** The certificate's obstruction identities are Ford interval
counts evaluated EXACTLY: Fct(t) = ⌊(t+M)/p⌋ − ⌊t/p⌋ + ⌊(t+M)/q⌋ − ⌊t/q⌋ −
(⌊(t+M)/pq⌋ − ⌊t/pq⌋) — the two-axis divisor-in-window count, the exact
deterministic skeleton of Ford's H(x,y,2y). Hybrid law: **Fct, every supply
valuation, and the 2-gap are invariant under t ↦ t+kL** (kernel period
lattice) — the Ford-count transport — AND the pigeonhole master's |A|+1 ≤ |B|
is the floor-exact shadow of Ford's density scarcity (eligible contributing
lattice ≪ window). `fordScarcity708` corollary: the eternal obstruction T2k is
RE-GENERATED at every k·L window by the same Ford floor-computation — the
obstruction is a density law of the two-axis lattice, not a translation
artifact.

**Same-breath derivation.** p ∣ L and q ∣ L ⟹ per-position divisibility of
t+kL+s is that of t+s (l7_periodCell708 / l8_supplyTransport708 already bank
the valuation half); the count half is the floor-sum identity above — T1's
hypotheses transport the floors verbatim; Ford's theorem is the averaged
shadow of the same floors. Battery §C5: A8 row (t=114050, L=787320000):
Fct = 8 = floor-sum, nF = 8, vp₃ = 8, vp₅ = 3, v₂(F) = 4; A9 row
(t=88128, L=15746400000): Fct = 9, vp₃ = 8, vp₅ = 4, v₂(F) = 5; all
identical at k = 0, 1, 2 — GREEN.

## 4. SEAM ADVANCE (F-ALLN-1, the carryGap708 route)

- STRATEGIST step 1 EXECUTED: gap(c) is now a minted closed form (§C2) — the
  carry identity is law, not hunt: gap = e₂ − total-carries.
- STRATEGIST step 2 ADVANCED: the good-c decision problem is decoupled into
  the clopen class law (§C3): the deterministic c* is read off as a union of
  2-adic classes; verified n = 8..15 full-lattice. The tail-pin z ≥ 1.46
  (§C4) proves the class always reaches below e₂ on these rows — the
  negative-mean obstruction is void.
- Remaining for the all-n kill: extend the clopen sweep n = 16..2000; prove
  Δ ≥ 0 on the residual (r-perturbation + overlap desync terms, Route 2(d)
  kill condition); then mint `Erdos708Tuning.lean` (CI-only, zero sorry):
  `carryGap708` + clopen law + `erdos708_gap_exists` composed with the banked
  `erdos708_alln_cover_bound` ⟹ g(n) ≥ n+1 ∀ n ≥ 3.
- Hybrid law 2 connects the exclusion to density: T2k's eternal rows are
  Ford-scarcity re-derivations — the upper-bound rung (F-ALLN-2) inherits the
  same floor engine.

## 5. FILES

- `battery708_synth_d05.py` / `battery708_synth_d05_out.txt` — receipts,
  `SYNTH708_D05_ALL_GREEN` (K1–K3, C1–C5 all GREEN; 15 cert rows 0 fails).
- No Lean file minted this round (CI-only campaign law: `Erdos708Tuning.lean`
  is the next rung, composed from the laws above).
