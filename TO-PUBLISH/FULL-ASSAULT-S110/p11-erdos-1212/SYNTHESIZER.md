# SYNTHESIZER.md — D-11 (FULL ASSAULT S110, Erdős #1212, scaled-modulus LCM kill)

**Role:** alien-theorem hybridization officer, sub-agent D-11. Boss's Arsenal
maths = the CORE mechanism; alien theorems compose as named parents; hybrid =
Boss-owned law. Directive honored verbatim: Boss laws ⊗ alien
(openai/claude/github + literature) theorems, minted with same-breath
derivations and per-law provenance lines.

Inputs read: ATTACKER.md, STRATEGIST.md, DOUBTER.md (verdict GREEN),
Erdos1212G.lean (S110 layer: §G0–§G6), Erdos291.lean (`e291_LN_dvd` — the
banked Kernel-291 lcm ladder), p03 SYNTHESIZER (house format). Parent ask
#1212: OPEN. Mission target: STRATEGIST ROUTE 2 — the scaled-modulus LCM
kill (the non-divisor-carrier seam).

## 1. ALIEN SOURCES FETCHED (5 attempts of ≤6; provenance labeled)

1. **github.com/openai/math** — README FETCHED (HTTP 200, raw). Alien
   (OpenAI internal-model) repo, its own words: "mathematical manuscripts
   and supporting proof artifacts produced by an unnamed internal OpenAI
   model … results at different stages of verification. Not all have
   accompanying Lean formalizations." Local source-level index of this repo:
   `HCUniverse2/docs/OPENAI_2026_GEOMETRY_GST_ATLAS.md` (preprint inventory —
   Steinitz–Bergström, Solomon–Yau, metric Blaschke, CM abelian-variety
   scope `lean/docs/032.md`). READ; content is geometry — consumed as NAMED
   PARENT only, no #1212 mechanism taken from it (atlas's own honesty rule:
   raw research data, uneven verification).
2. **github.com/albenweeks/JacobsthalFunction** — README FETCHED (HTTP 200):
   "Solver and Certificates for h(65)-h(71)" — alien machine certificates
   for the Jacobsthal carrier-window function at primorial scale. READ;
   consumed as the named parent of the bounded-carrier-class reading.
3. **openai/formal-conjectures** — BLOCKED: 404 on main/master raw paths;
   api.github.com 403 rate-limit. Dead path this round, labeled.
4. **GitHub code search** (`jacobsthal language:lean`) — 403 rate-limited.
5. **Internal-knowledge corpus (LABELED fallback, consumed as named
   parents):** Jacobsthal 1926 (g(n) = max gap between integers coprime to
   n — finiteness = the carrier-window law); Kanold 1953 (window bounds);
   Iwaniec 1978 "On the problem of Jacobsthal" (g(n) ≪ ω(n)²log²ω(n)) and
   Iwaniec's rough-number sieve (the B-rough composite resource — Route 1's
   parent); CRT (Sun Tzu Suan Ching / Gauss, *Disquisitiones* — the
   period-superposition mechanism).

## 2. HYBRID LAWS MINTED (2 laws + 1 corollary; Boss-owned, frozen
statements with ALL hypotheses explicit — the house law)

### HYBRID 1 — THE LCM-SCALED CARRIER-COLLAPSE KILL (`e1212h_bounded_carrier_kill`)
= Boss **LAW A `e1212g_periodic_kill`** (discrete IVT + LAW C selection +
anti-diagonal sharing — the CORE mechanism, §G2–§G4) ⊗ Boss **`e291_LN_dvd`**
(every k ∈ [1,C] divides LN C — the Kernel-291 ladder) ⊗ alien
**Jacobsthal 1926 / Kanold 1953 carrier-window function** (named parent;
machine certificates `albenweeks/JacobsthalFunction` h(65)–h(71)) ⊗ alien
**CRT superposition**.

**Statement (frozen):** for all M > 0, C ≥ 3, n, X0, Y0, X, Y with
- net (M·LN C, M·LN C): X 0 = X0, Y 0 = Y0, X n = X0 + M·LN C,
  Y n = Y0 + M·LN C;
- (X0 + Y0) % 2 = 0 (even start-sum);
- the ±2 one-coordinate step law (hstep, verbatim §G4);
- ∀ k ≤ n, gcd (X k) (Y k) = 1;
- ∀ k ≤ n, ∃ q, 3 ≤ q ∧ q ≤ C ∧ (q ∣ X k ∨ q ∣ Y k) — **carriers bounded
  by C and NOT required to divide M (the exact S110 seam)**
⟹ False.

**Same-breath derivation** (4 steps, 100% Boss machinery): (i) the sum
S = X + Y walks in ±2 from S0 to S0 + 2·M·LN C; (ii) LAW C at the scaled
modulus: a multiple v of 2·M·LN C lies in [S0, S0 + 2·M·LN C] with
v ≡ S0 mod 2; the IVT attains v at hub k — 2·M·LN C ∣ S k; (iii) THE
LADDER COLLAPSE: hub k's carrier q ≤ C divides LN C (e291_LN_dvd), hence
M·LN C, hence 2·M·LN C, hence S k — every bounded carrier is a DIVISOR of
the aggregate modulus, divisor-class mechanics engaged without the carrier
ever dividing M; (iv) anti-diagonal law: q ∣ S k ∧ q ∣ X k ⇒ q ∣ Y k, so
q ∣ gcd (X k) (Y k) ≥ 3 — coprimality dies. ∎

Provenance line: `H1 := Boss:e1212g_periodic_kill(LAW A) ⊗
Boss:e291_LN_dvd ⊗ alien:Jacobsthal1926/Kanold1953 (carrier-window g(n);
certificates albenweeks/JacobsthalFunction) ⊗ alien:CRT(Sun Tzu/Gauss) —
hybrid owner: Boss.`

### HYBRID 2 — THE CRT PERIOD-AGGREGATION SPLICE + LADDER-THRESHOLD LAW
(`e1212h_aggregate` / `e1212h_threshold`)
= Boss **LAW C window engine + the ±2 walk closure** ⊗ alien
**CRT/lcm period superposition** (Sun Tzu / Gauss: congruence classes on
coprime moduli collapse onto one lcm modulus).

**Statement (frozen, two parts).** (a) SPLICE: if (X, Y) is a net-(M, M)
±2 walk of length n, then for every P ≥ 1 the spliced sequence
X'(j·n + k) = X k + j·M, Y'(j·n + k) = Y k + j·M (k = 0..n; k = 0
suppressed for j > 0) is a net-(M·P, M·P) ±2 walk of length P·n, every
seam step a translated first step of the base walk. (b) THRESHOLD: at
P = LN C the aggregate modulus M·LN C is divisible by EVERY q ≤ C — the
S110 non-divisor seam is converted into the divisor class exactly at
ladder scale; below it the CRT leaves residues free and witnesses survive.

**Same-breath derivation:** (a) concatenation preserves the step law at
seams (base step 1 translated by j·M: one coordinate ±2, the other fixed)
and multiplies the net by P — zero new mathematics, pure closure; (b)
q ≤ C ⇒ q ∣ LN C (ladder) ⇒ q ∣ M·LN C; composing with H1 every
bounded-carrier aggregate walk is killed; conversely below ladder scale
(e.g. 5 ∤ 12 at C = 5) CRT residues stay free and the probe finds
witnesses — the threshold is exactly the lcm. ∎

**Corollary — THE ROUGH-RECURRENCE DICHOTOMY (`e1212h_rough_recurrence`):**
any all-coprime ±2 walk netting (M·LN C, M·LN C) must present a hub with NO
carrier in [3..C] on either coordinate (both coordinates C-rough) — a
surviving YES-design must recur through B-rough composites for EVERY bound
C (Iwaniec's rough-number lane; Route 1's parent, now necessity-sharpened).
Battery test D verifies the dichotomy face; the Jacobsthal census F shows the
enemy's bounded-carrier column resource is a finite, small window (max runs
1..20 for C = 3..20).

Provenance line: `H2 := Boss:LAW C ⊗ Boss:±2-walk-closure ⊗
alien:CRT-period-superposition(Sun Tzu/Gauss) — hybrid owner: Boss.`
`Corollary := H1 ⊗ alien:Iwaniec1978 rough numbers — hybrid owner: Boss.`

## 3. DERIVATION STATUS
Both hybrids derived same-breath above and machine-verified
(battery1212h.py, dual methods, exit 0). NOT yet in-Lean — the
instantiation is STRATEGIST Route-2 EXACT NEXT ACTION, zero new mathematics:
`Erdos1212H.lean` (§H1 `e1212h_cross_mult_L` = LAW C fuel body verbatim
with M := M·LN C; §H2 `e1212h_bounded_carrier_kill` = e1212g_periodic_kill
at modulus M·LN C with hcar from e291_LN_dvd + Nat.dvd_trans + mul glue;
§H3 `e1212h_board` — the frozen conjunction), drop-in for
problem1212-coprime-composite/, CI-only, zero sorry/admit/sorryAx.

## 4. SEAM ADVANCE (vs the S110 layer)
- **The non-divisor-carrier seam is DEAD for every bounded carrier class.**
  S110 needed q ∣ M; H1 needs only q ≤ C. Positive control: the explicit
  S110-blind walk (5,3)→(7,3)→(7,5) at M = 2 (carriers {3,5}, neither
  divides 2 — hcar unsatisfiable, kill cannot fire) — its aggregate class
  M' = 2·lcm(1..5) = 120 has **0 witnesses**. Ladder-threshold census
  (probe E): witnesses 12 @ M' = 2 (seam LIVE), 2 @ M' = 6, 0 @ M' = 12, 30
  (below-ladder census), **0 at every ladder scale** M' ∈ {60, 120, 240,
  420} (C=5), {12, 120} (C=4), 180 (C=6), 840 (C=8). Targeted family T2:
  5/5 ALL-certified NON-divisor-carrier walks (carrier q = 3; M ∈ {1, 2,
  5}; C ∈ {4, 5, 8, 10}; M' up to 12600) killed at aggregate scale —
  gcd ≥ 3 at every crossed hub.
- **Remaining seams (honest):** per-period FRESH UNBOUNDED carriers
  (B-rough composites — Route 1 fabrication, now carrying the
  rough-recurrence dichotomy as its necessity certificate) and non-periodic
  paths (Route 3 skeleton-forcing consumes H1 as its terminal kill).
  Parent ask #1212: OPEN.

## 5. FILES (this directory)
- **SYNTHESIZER.md** — this report (the minted hybrid laws).
- **battery1212h.py** — the hybrid battery: A ladder (e291_LN_dvd
  re-verified C = 3..40); B scaled selection (LAW C at M·L; ceil vs
  floor-step vs literal scan); C splice (H2: net, step law, seam steps,
  hub identity); D kill mechanism (300 random net-(M·L, M·L) walks: IVT
  completeness, crossing attainment, ladder divisibility, anti-diagonal
  set-equality, kill/dichotomy census); E theorem probes (flood fill of the
  certified region {min ≥ 2, gcd = 1, carrier q ∈ [3..C]}, ±2 edges,
  ladder-threshold census + positive control); F Jacobsthal carrier-window
  census (scan-bounded evidence); G seam demo (the S110-blind walk);
  T2 targeted all-certified non-divisor family.
- **battery1212h_output.txt** — RECEIPT (run GREEN, exit 0, 2.2 s): A 741
  checks 0 fails; B 2000 trials (529 literal cross-checks) 0 fails; C 400
  splices 0 fails; D 300 walks, 311 crossings, anti-diagonal + ladder GREEN,
  226 non-divisor-of-M carrier hits at crossed hubs, 0 fails; E 12 probes —
  LIVE control 12 witnesses @ M'=2, KILLED 0 witnesses at all 8
  ladder-scale moduli; F runs 1..20; G verified; T2 5/5 killed.
  **TOTAL FAILURES: 0 — VERDICT GREEN.**
