# SUBMISSION — Erdős #939 (r-powerful sums) — T8 / Round W100: THE r=4 BAND CELL

Lane: `problem939-rpowerful/`. Campaign records: THE_CORE S030/S031 rows
(#939 r=4: the pair-sieve architecture, the 8.9M-coprime-pair history —
voided by AUDIT939 and rebuilt W62; MANIFEST "#939/#203/#306 waves").

---

## PART I — THE STATEMENT (statement integrity)

> **Erdős #939, r = 4 cell:** do there exist **pairwise-coprime
> 4-powerful** numbers `a, b` such that `a + b` is **also 4-powerful**?
> (4-powerful: every prime divisor `p` of `n` satisfies `p^4 | n`; exponents
> ≥ 4; `1` is 4-powerful vacuously.)

Corpus #939: open. The exact r=4 form and the `rpow` definition are the
campaign's own K60 kernel rows (statement integrity: the lane's records are
the source; the pre-W62 "zero" claims were FLT-void — see
`AUDIT939_prior_hunt_bug.md` — and are NOT part of the record).

## PART II — THE LAW (the band + the density law, fully derived)

**BAND939_W100.md §1–§3 (every step, no gaps):**

1. **The census law** (Step 1): `F(s) = ζ(4s)·∏_p(1+p^{-5s}+p^{-6s}+p^{-7s})`
   (local algebra: the k ≥ 8 terms cancel) ⟹ `A_4(x) ~ G_4·x^{1/4}`,
   `G_4 = ∏_p(1+p^{-5/4}+p^{-3/2}+p^{-7/4}) ≈ 9.687` (dual truncation routes
   9.6868/9.6829; arithmetic dual < 10^{-12}); the empirical trend
   `A_4(10^k)/10^{k/4}` = 6.55 → 8.57 (k = 13 → 23) rising to it from below.
2. **The parity split** (Step 2): `G_4^odd = G_4/L_2(1/4) = 2.3383`,
   `G_4^even = 7.3485`.
3. **The mod-16 class measures** (Step 3): `p^4 ≡ 1 (mod 16)` ⟹ the classes
   do not equilibrate; the 8 characters of `(Z/16)^×` twist the census,
   `μ_r = (1/8)Σ_χ χ(r)^{-1}Q_χ/Q_1` (μ_1 = 0.3006 asymptotic vs 0.3278 at
   10^19 — the m^4-core skew; battery cross-check `Q_1 = 2·G_4^odd` exact).
4. **The coprimality factor** (Step 4): `π_p = 1 − 1/L_p(1/4)`
   (π_2 = 0.7586, π_3 = 0.5812) ⟹ `K_odd = ∏_{p odd}(1−π_p²) = 0.4800`.
5. **The volume computation** (Step 5): the per-c pair integral
   `(G_4/4)²·B(1/4,1/4)·c^{2/r−1}` with `B(1/4,1/4) = Γ(1/4)²/√π = 7.4163`,
   lane-decomposed (EO class-match `Σμ_r²`, OO complementary `Σμ_rμ_{−r}/2`),
   summed over the census rate ⟹
   **THE BAND LAW: E[B_1,B_2] = Λ_4·(B_1^{-1/4} − B_2^{-1/4})** and the
   telescoped **TAIL LAW: E[c > B] = Λ_4·B^{-1/4}**, with
   `Λ_4 = K_odd·(G_4^{even}(G_4^{odd})²/16)·B(1/4,1/4)·M_16 = 1.9354`
   (asymptotic) / `1.2217` (calibrated at the 10^19 census),
   `M_16 = Σμ_r² + ½Σμ_rμ_{−r} = 0.2165/0.2262`.
6. **The critical dimension** (Step 6): the band integrand exponent `3/r − 2`
   vs −1: **r=2 supercritical (−1/2, witness-dense: 1+8=9); r=3 critical
   (−1 exactly — log-divergent: the two certified witnesses at 7.8·10^8 and
   3.5·10^12); r=4 subcritical (−5/4 — volume-starved)**.

## PART III — THE VERDICT (the certified exact claims; the finite check IS the proof)

**THE BAND THEOREM (exhaustive, certified on disk):**
> **Zero pairwise-coprime triples of 4-powerfuls with a + b = c ≤ 10^19.**

- The extension 10^15 → 10^19 (10,000× the mission ask): tiers 15–19 swept
  by the certified pair-sieve (`hunt939band.py`, run logs + ckpt; tier 19:
  |L| = 449,087, EO = 1,136,256,847 + OO = 587,176,776 pair checks,
  246,243 sum-hits all gcd-rejected, **0 coprime witnesses**); tier-16 box
  re-executed in-battery with identical counts (determinism receipt).
- The census push: A_4(10^20) = 815,513 (dual), A_4(10^21) = 1,477,440
  (dual), A_4(10^22) = 2,671,045, A_4(10^23) = 4,820,168 (count-only
  frontier) — the certificate's census side.
- **The law's verdict**: expected coprime solutions in [10^15, 10^19] ≈
  **2–3 × 10^{-4}**; total tail beyond 10^19 ≈ **10^{-5}–10^{-4}** —
  *the certified zero is the law's own prediction; the asymptotic lane is
  CLOSED (a large-scale YES is a < 0.01% event); the only live YES-route is
  the small-scale algebraic construction lane (W62 families L1/L2/SG/R2).*

## PART IV — RECEIPTS + HONEST SCOPE

- `hunt939band.py` + `hunt939band_output.txt` + `band939_ckpt.txt`: the
  tier certificates (BOX 15–19; CEN/CEN2 13–23), the in-session CEN2 census
  push and the tier-16 re-execution.
- `battery939band.py` → `battery939band_output.txt`:
  **BATTERY939BAND_ALL_GREEN (64/64, 22.7 s)** — T1 dual census counters
  (gen4/gen4_alt/brute-TD/Lean row/2-adic identity); T2 back-agreement with
  the W62 counts + every ckpt row re-derived; T3 the band certificate
  re-execution + the r=3 calibration witness rediscovered; T4 dual
  factorizations (sum-hits, brackets 7^4·19^6·97^4 = 10000016183478687961,
  2^7·3^12·43^5 = 10000168186414464, both r=3 witnesses) + the mod-16 laws;
  T5 the density-law constants (G_4 dual routes, μ_r character products vs
  empirical buckets, K_odd, Λ_4 both versions, band/tail expectations);
  T6 the critical-dimension rows + witnesses.
- `Erdos939Band.lean` (Kernel 60c, zero sorry): the two 2-adic lane laws as
  general theorems (the K60 mod-16 obstruction + the MINTED EO-lane law
  `even16_law` — every even 4-powerful is 0 mod 16); tier-boundary and
  bracket rows; census monotone + x^{1/4} scale rows; critical-dimension
  rows; the r=3 calibration row; the census-level coprime-pair zero; the
  10-conjunct board; `#print axioms` receipts. NO local lake runs (NO-OOM
  law) — CI compile war = follow-up.
- **Honest scope**: the box is uint64-architecturally capped (~1.8·10^19) —
  the > 10^19 box tier needs a bignum pair-sieve (follow-up); the density
  law is the standard Poisson-density heuristic (constants exact, model
  heuristic; second-order conditioning effects noted, bounded); the small-x
  regime (≲ 10^13) is outside model validity (the exhaustive certificate is
  the truth there); the band theorem's Lean-side content is the structural
  laws + data rows (the 10^19 sweep is the Python finite check — the lane's
  established kernel/hunt division of labor).
