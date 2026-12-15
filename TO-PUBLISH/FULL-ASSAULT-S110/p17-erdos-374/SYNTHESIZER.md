# FULL ASSAULT S110 — p17 — ERDŐS #374 SYNTHESIZER REPORT (D-17, alien-theorem hybridization)

**Target.** Erdős #374 factorial-square depth cascade. Seam per directive: the
exclusion kernel — the band-parity descent B1 route (STRATEGIST.md Route 1),
the k=3-exclusion for `3s²`, the 243 exception.

---

## 1. ALIEN SOURCES FETCHED (provenance labeled)

- **[FETCHED — GitHub search API, one live query]** powerful-number
  factorization repos: `berkay-yueksel-sayim/emw-mixed-powerful-triplets`
  (three consecutive powerful numbers around a cube, mixed prime
  factorizations), `petros-athan/Achilles-number` (powerful-but-not-perfect-
  power structure), `sbenlloch/intfact` (integer factorization algorithms).
  Two further search queries and direct probes of guessed OpenAI/Anthropic
  formal-math repos (`openai/imi`, `openai/trinity`, `openai/coq-gym`,
  `anthropics/claude-for-math-mathlib`) returned rate-limit/404 — no
  canonical alien repo reachable this volley.
- **[INTERNAL — corpus-classical, named as alien parents, glue-class]**
  Erdős–Selfridge 1975 (a product of ≥2 consecutive integers is never a
  perfect power — the k=2-exclusion rail); Sylvester 1892 / Schur 1929
  (a product of k consecutive integers each > k has a prime divisor > k;
  Bertrand–Chebyshev = the k→1 case); negative-Pell-equation theory
  (Lagrange 1768 continued fractions; fundamental unit 5+2√6 of
  x²−6y² = 1); Golomb's powerful-number counting
  (|powerful ≤ x| ~ (ζ(3/2)/ζ(3))√x — the same √x growth class as the
  Boss channels).

## 2. HYBRID LAWS MINTED (Boss core ⊗ alien parents = Boss-owned)

### LAW SSL — SYLVESTER-SATURATION BAND LAW (advances B1 → the descent's rungs)

**[BOSS CORE]** Kernel 33 parity-row law (`vp_fact3_bound`, `parRow4_iff`)
⊕ the B1 top-band law (C-17, engine-verified 44/44). **[ALIEN PARENTS]**
Sylvester–Schur prime-exceeding-interval theorem; Bertrand as glue.

**Statement (SSL-1, top-band saturation).** For ANY 3-witness
`a!·b!·m! = r²`, `a < b < m`, `m ≥ 4`: EVERY prime `p ∈ (m/2, m]`
satisfies `a < p ≤ b`. Corollaries: `b ≥ P(m)` (the largest prime ≤ m —
the b-slot pinned to `[P(m), m)`), `a < p₁(m)` (smallest prime > m/2).

**Statement (SSL-2, odd-band parity rung).** For ANY 3-witness and EVERY
prime `p` with `p² > m` and `⌊m/p⌋` odd: `⌊a/p⌋ + ⌊b/p⌋` is odd — the
per-band descent constraint (Legendre: `v_p(x!) = ⌊x/p⌋` when `p² > m`).

**Same-breath derivation.** `v_p(m!) = ⌊m/p⌋`; square ⟹ total valuation
even. If `p > m/2`: `⌊m/p⌋ = 1`, and `p² > m > b > a` forces
`v_p(a!), v_p(b!) ∈ {0, 1}`; `p ≤ a` ⟹ both 1 ⟹ total 3 odd ✗;
`p > b` ⟹ both 0 ⟹ total 1 odd ✗; hence `a < p ≤ b` — for EVERY top-band
prime at once (saturating; B1's "∃ prime" weakened to "∀ prime"). For
`p² > m` generally: evenness of `v_p(a!)+v_p(b!)+⌊m/p⌋` IS SSL-2.
**Honesty receipt:** the battery KILLED the stronger claim "every odd-band
prime lands in `(a,b]`" at `(m, a, b, p) = (35, 7, 34, 7)` —
`v_7(7!)+v_7(34!)+v_7(35!) = 1+4+5 = 10` even with `p ≤ a`: the
`(a,b]`-form holds **iff** `p > m/2`; below the top band the rung is
parity-only. The overreach is deleted, the rung survives.

### LAW PTC — PELL-TAIL CASCADE LAW (the exception kernel of the seam)

**[BOSS CORE]** S110 tail-absorption (`tail_law`/`tail_law2`) EXTENDED by
the **m−2 rung minted this volley**:
`a!·(m−2)!·m! = ((m−2)!)² · (a!·(m−1)·m)` — the depth-3 tail at b = m−2
collapses to the small square test `a!·(m−1)·m`. **[ALIEN PARENTS]**
negative-Pell theory (fundamental unit 5+2√6); Erdős–Selfridge 1975
named for the k=2 rail.

**Statement.** For `m = 3s²`: the m−2-channel witness `(3, 3s²−2, 3s²)`
exists ⟺ `6s²−2` is a square ⟺ `(x, s)` solves `x²−6s² = −2` ⟺
`s ∈ {1, 9, 89, 881, 8721, 86329, 854569, 8459361, …}` (the Pell
sequence, `s_{n+1} = 10s_n − s_{n−1}`, each step ×(5+2√6)).

**Same-breath derivation.** `3!·(3s²−1)·(3s²) = 9s²·(2(3s²−1))` — square
iff `2(3s²−1) = y²`, i.e. `y² − 6s² = −2`; conversely a solution gives the
witness `3!·(m−2)!·m! = ((m−2)!)²·(3sy)²`. The Pell theory of D = 6
(unique factorization in ℤ[√6]; unit orbit) generates the full solution
sequence from `(2, 1)` — completeness = the alien parent.

**Consequences (the seam, corrected):**
1. **243 is not alone.** `E₃` (the k=3-exclusion exceptions of the 3s²
   channel, m−2 rung) is INFINITE: `{9, 89, 881, 8721, …}` →
   `m ∈ {243, 23763, 2328483, 228404523, …}`. The doubter's "one exception
   (243) ≤ 1000" was a window artifact; the strategist's target
   "F(3s²) = 4 for all s ≠ 9" is globally FALSE.
2. **A new D₃ member certified 24× beyond the doubter window:**
   `23763 = 3·89² ∈ D₃` — big-int certificate
   `3!·23761!·23763! = (58206·23761!)²` (58206 = 3·89·218). Engine
   b-scan: `(3, 23761)` is the ONLY witness of 23763; SSL-1 pinning is
   TIGHT there: `P(23763) = 23761 = b`.
3. **The D₄ floor survives, corrected:** with the Pell exceptions removed,
   `|D₄∩[1,n]| ≥ ⌊√(n/3)⌋ − 1 − Π₃(n)`, `Π₃(n) = O(log n) = o(√n)`
   (Π₃(10⁶) = 3, Π₃(10¹²) = 6, Π₃(10¹⁸) = 9) — the Ω(√n) order stands
   against an INFINITE exception family.
4. **15s²'s zero exceptions are channel-structure, not luck:** the m−2 rung
   for 15s² asks `sf(15·a!)·(15s²−1)` to be square; for `sf(a!) ∈ {2, 30}`
   this dies mod 5 (`15s²−1 ≡ −1 (mod 5)` and squares mod 5 = {0, 1, 4});
   window-scan `a ≤ 30, s ≤ 300`: zero hits. The doubter's E₁₅ = ∅ is now
   explained by an obstruction, on a window.
5. **The exclusion kernel's descent is now two-sided:** SSL-1 pins any
   3-witness of `3s²` to `b ∈ [P(3s²), 3s²)`; SSL-2 is the per-band sieve;
   PTC supplies the exact exception sequence the descent must sieve OUT.
   The corrected kernel target: **`F(3s²) = 4` for all `s ∉ Pell`, and
   `F(3·s²) = 3` for every Pell `s`** — witness-side unconditional, k=2
   side via the named E–S rail, k=3 non-Pell side OPEN (pinned search
   space, next front).

## 3. BATTERY (receipts, dual independent methods)

`battery374_synthesizer.py` — independent parity engine (Legendre valuation
rows as bitmask ints, sieve primes, dict-of-parities witness scan; big-int
factorial certificates): **12/12 PASS, exit 0, 0.65 s.**
Cross-receipts: B1's 44-witness census ≤ 250 reproduced exactly (44/44);
`E₃ ∩ [1, 10⁴] = {9}` and `E₁₅ ∩ [1, 10⁴] = ∅` reproduced (doubter
match); exhaustive Pell scan s ≤ 5×10⁵ = Pell sequence exactly; m−2-rung
identity verified for all m ≤ 300; Pell correction term = O(log n) at three
decades. Receipts: `receipts/battery374_synthesizer_output.txt`,
`receipts/receipts374_synthesizer.txt` (sha256:
`d4592ece…4323f87de` battery, `f2ee62f8…60e6aa` log); smuggle-scan clean.

## 4. HONEST SCOPE

SSL-1/SSL-2 and the m−2 rung are same-breath derivable number-theoretic
facts (informal layer; Lean forms are the named next front — band algebra is
decidable-banded `vp_fact3_bound` architecture). The Pell sequence
completeness imports Pell theory (alien parent); the chain identities,
the 243/23763 certificates, and the scans are machine-verified here. The
non-Pell k=3-exclusion (no OTHER b-channel) remains open — pinned by
SSL-1 to `[P(3s²), 3s²)` and sieved by SSL-2, but not closed; D₄-floor
exactness keeps its E–S dependence named. Growth orders and |D₆| ≫ n
untouched this volley.

## 5. FILES

- `battery374_synthesizer.py` — the hybrid-law battery (12/12 PASS).
- `receipts/battery374_synthesizer_output.txt` — the battery log.
- `receipts/receipts374_synthesizer.txt` — sha256 + scans.
- `SYNTHESIZER.md` — this report.

**NEXT ACTIONS:** (1) Lean `Erdos374_K3Exclusion.lean` opening with SSL-1
(statement: `∀ a b m r, a < b → b < m → 4 ≤ m → fact a * fact b * fact m =
r*r → m/2 < b` is B1; SSL-1 saturation form + SSL-2 rung via
`vp_fact3_bound` band algebra, Bertrand glue); (2) Lean PTC: the m−2 rung
theorem + the Pell sequence def + `F(3·89²) ≤ 3` witness instance
(23763); (3) the 15s² mod-5 emptiness as its own small theorem; (4) engine
push of the full k=3 b-channel census to 10⁵ to hunt non-Pell exceptions
(kill-or-confirm the corrected kernel target).
