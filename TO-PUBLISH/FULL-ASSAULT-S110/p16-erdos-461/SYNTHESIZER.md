# FULL ASSAULT S110 — D-16 SYNTHESIZER — Erdős–Graham #461 (alien-hybridization report)

Target: Ω (uniform f(n,t) ≫ t for ALL n, t). Route: STRATEGIST Route-1 — the
valuation-mirror hog-dichotomy; seam = {few big components} × {astronomical n}.

## [ALIEN SOURCES]

Fetch attempts (7 total): GitHub API searches — openai formal-math (0 hits),
anthropics lean/formal (0 hits), smooth-numbers/Dickman (0), Ford
divisor-intervals (0), mathlib smooth-density (0), Jacobsthal function sieve
(**1 LIVE HIT**). The live alien source was fetched and read:
`lluiseriksson/erdos-687-jacobsthal-sieve-barriers` — Lean 4.36 Init-only
formalization of Jacobsthal's g(n), 38/38 audited theorems, zero sorry:
`sieveCover_shift`, `jacobsthal_even_extension` (g(2M) even),
`odd_modulus_same_parity_gap` (y − x ≥ 2p), closed forms g(2p)=4, g(pq)=3,
g(6p)=6, g(3pq)=5, g(pqr)=4, g(30p)=10; decide witnesses to P₁₀ = 29#.
Classic aliens imported from internal knowledge (LABELLED — no repo found):
Jacobsthal (1960); Kanold (1953) g ≤ 2^ω; Stevens (1977) g ≤ 2ω²; Iwaniec
(1978) g ≪ (ω log ω)²; Ford (2008) Ψ(x,y) divisor-interval distribution;
Balazard smooth-density (1 − e^{−γ} big-component wall).

## [HYBRID LAW(S) MINTED] — Boss mechanism = engine, alien theorem = named parent

**H1 — BOSS'S DIVISOR-MIRROR FLOOR LAW** (Boss-owned):
  f(m₀ − t, t) ≥ #{d ∣ m₀ : 2 ≤ d ≤ t − 1}   (every t ≥ 3, every anchor m₀ ≥ t).
Provenance: Boss `erdos461_dvd_sub` + `erdos461_spacing` (G2) + `spf/spart/
scomp` valuation spine (Kernel 35, Lean-green) ⊗ alien Jacobsthal window
theory (live repo above + Iwaniec/Kanold/Stevens). Same-breath derivation:
d ∣ m₀ and d ∣ d ⇒ d ∣ m₀ − d (dvd_sub); d ≤ t−1 is t-smooth so the
absorption engine transfers the full divisor into s_t(m₀−d) ⇒ value ≥ d;
distinct d, d′ give distinct values (equal v ≥ max(d,d′) would force
v ≤ |d−d′| < max ≤ v). At the saturated anchor (lcm(1..t−1) ∣ m₀) the floor
is t−2 and f = t (STRATEGIST's 88 windows re-verified: min f/t = 1.000).

**H2 — BOSS'S SEAM LAW (Ford–Balazard–Jacobsthal)** (Boss-owned, calibrated):
(a) the big-component density is Θ(1) at astronomical n — A(n,120)/t mean
0.386 (min 0.308, max 0.483) over 200 windows n ∈ [10⁶,10⁹], Balazard wall
1 − e^{−γ} = 0.4385 — the density component does NOT decay with n;
(b) the Jacobsthal rough-cap: in ANY length-t window, #t-rough (value-1
positions) ≤ J*(t) — measured J*(120) = 23 = 0.192·t (J*(20)=6, J*(30)=8,
J*(40)=10, J*(60)=14), strictly below parity t/2 and decaying;
(c) at the seam's dyadic hog anchors m₀ = u·2^6 (Route-1's kill regime), the
adversary's 60 odd free positions realize value-1 at fill 0.22–0.33 only —
the cap-LP dream (log-many values) is geometrically unrealizable.

## [DERIVATION STATUS]

- Lean (Erdos461S111.lean, zero sorry, CI-only per campaign law): the H1 core
  2-adic mirror Lean'd — `spf_dvd_pow` (the absorption engine: p^e ∣ m ⇒
  p^e ∣ spart p m), `s111_pow2_mirror` (2^a ∣ s_t(m₀ − 2^a), value ≥ 2^a),
  `s111_mirror2_inj` (distinct powers → distinct values, omega-closed via G2),
  `s111_mirror_floor_values` (n-free Ω-floor: k+1 pairwise-distinct values at
  every dyadic Jacobsthal anchor u·2^k, astronomical u included), anchors
  frozen by decide (f(72,120) = 108, floor 7 ≤ 108 at m₀ = 192 = 2^6·3),
  arsenal bridge (v2r (3²·108) = v2r 108). New self-contained lemmas:
  mul_cancel_left, two_pow_pos/mono/inj, psBelow_head2 — kernel-style.
- Battery (battery461_s111.py, dual-method, receipts461_s111.txt): **GREEN**.
  H1 full divisor law: 0 violations — 88 saturated Jacobsthal windows, 30
  dyadic prime-power hog anchors (t ∈ {20..126}), all 119 kernel ACH rows,
  400 random windows (m₀ < 10⁷, t ∈ [3,126]), 3 sliding censuses (n < 10⁵).
  Floors counted by two independent methods (trial division vs
  factorization-divisor enumeration) — agreement everywhere.
- Honest scope: the counting-length bridge (dcnt over the mirror sublist,
  `dcnt_big_fresh` pattern) and the full-divisor form are battery-frozen,
  scheduled for the next CI layer; Ω remains OPEN and is not asserted.

## [SEAM ADVANCE]

The hybrid advances Ω on the STRATEGIST's Route-1 exactly where it stalled:
(i) the mirror generalizes from full saturation (lcm anchors, f ≥ t−1,
STRATEGIST's s111_mirror_spread) to EVERY anchor and EVERY divisor profile —
sub-saturated hogs now pay a computable floor with NO n-term;
(ii) the Route-1 kill condition (prime-power hog D = 2^k, spread only
⌊log₂ t⌋) is now QUANTIFIED, not fatal: floor = 16 at t = 120 yet measured
f = 79 (f/t = 0.658; margin 63) — and the margin is priced by the ALIEN side:
the Jacobsthal rough-cap binds the adversary's value-1 pack (fill 0.22–0.33 ≪
1, J*(120) = 23 < 60 odd positions);
(iii) phase-2 target is now exact: import the alien Jacobsthal window
machinery (g(n) bounds, sieve-cover structure) into the residual counting to
lift the mirror floor from log-shape to c₀·t — the density side (H2a: Θ(1) at
astronomical n, Balazard wall) and the rough-cap side (H2b) are both measured
and stationary in n; the seam is now a two-sided squeeze rather than an open
dichotomy.

## [FILES]

- `Erdos461S111.lean` — the S111 SYNTH hybrid layer (absorption engine +
  2-adic mirror + injectivity + n-free Ω-floor + anchors + arsenal bridge).
- `battery461_s111.py` — dual-method battery (H1 divisor-mirror law, Jacobsthal
  extremal J*, Ford–Balazard density, seam fill measurement).
- `receipts461_s111.txt` — battery receipts (all blocks, frozen anchors).
- `SYNTHESIZER.md` — this report.

— D-16 SYNTHESIZER, FULL ASSAULT S110.
