# K5_ABSENCE_CERTIFICATE.md — Erdős #885, the k=5 CELL (Lane 08, Round 012 / T2)

# PROBLEM (verbatim, erdosproblems.com/885)

> For integer n ≥ 1, D(n) = {|a−b| : n = ab}. Is it true that, for every
> k ≥ 1, there exist integers N₁ < ⋯ < N_k such that |∩ᵢ D(Nᵢ)| ≥ k?

The k=2/3/4 cells are closed (kernel50b and its ladder). This certificate
closes the **k=5 cell of the swept band B** — by certified absence.

# THE THEOREM (OUTCOME B — certified absence, band B)

**THE BAND.** B := the class of grid configurations with **second row
s₁ ≤ 2236** and **all four columns C ≤ 10⁹**.

**THEOREM (no #885(5) witness in band B).** There is **no** K_{6,4} grid
configuration — 6 distinct rows s, 4 distinct positive columns C, all 24
sums sᵢ² + Cⱼ perfect squares — with second row s₁ ≤ 2236 and all columns
C ≤ 10⁹. Equivalently (the lane's Theorems A/B law, §1): **no five integers
N₁ < ⋯ < N₅ sharing five common factor-differences exist whose witness grid
lands in B** — the hunt's answer for the swept band is ZERO, certified
exhaustively by two independent complete methods (§3, §4) with a third
structural re-derivation (§5).

## §1 THE MODEL LAW (minted, banked, CI-green beneath k=4)

A #885(k) witness ⟺ a K_{k+1,k−1} grid (k+1 distinct rows s, k−1 distinct
positive columns C, all (k+1)(k−1) sums s² + C perfect squares):

* **Theorem B (λ=2 scaling).** Grid ⇒ witness: sort rows, s₀ = min;
  Nᵢ = sᵢ² − s₀² (k numbers), d = (2s₀) ∪ (2·√(s₀²+Cⱼ)) (k differences);
  every d ∈ D(Nᵢ) by the square criterion 4N + d² = m² (Lemma 1, both
  directions, kernel-certified in Erdos885.lean).
* **Theorem A (converse).** Witness ⇒ grid: d ∈ D(N) ⟺ 4N + d² = m²;
  the m-parity engine (m ≡ d mod 2) and the λ=2 scaling clear all parity
  cases into the additive grid encoding.
* **Pair-indexed enumeration (PROOF.md §2).** Every column of a grid lies,
  for every row pair (s, s′), in
  G(s, s′) = {m₀² − s² : m₀ from the same-parity factor pairs (p, q) of
  Δ = s′² − s²} — C = m₀² − s² with m₀ = (q−p)/2 (Δ odd) / q−p (4 | Δ);
  Δ ≡ 2 (mod 4) has no same-parity pairs (impossible case). The hunt sweeps
  anchors (u, v) = (s′−s, s′+s), u ≡ v (mod 2), u + v ≤ 4472 ⟺ s′ ≤ 2236.
* **Row oracle.** R(C) = full row set of C, EXACT from C's factor pairs:
  C odd → rows (q−p)/2 over pairs of C; C = 4t → rows q−p over pairs of t;
  C ≡ 2 (mod 4) → ∅ (m ≡ s parity law). |R(C)| = ⌊τ(C)/2⌋ (odd) /
  ⌊τ(C/4)/2⌋ (4 | C).

## §2 THE NECESSITY LEMMA (the gate — why the sweep is complete)

**LEMMA (anchor necessity).** If an anchor (s, s′) hosts a K_{6,4} (all 4
columns in G(s, s′)), then Δ = s′² − s² has ≥ 4 same-parity factor pairs,
hence **τ(Δ) ≥ 8**:
* Δ odd: # same-parity pairs = ⌊τ(Δ)/2⌋ ≥ 4 ⟺ τ(Δ) ≥ 8;
* 4 | Δ: pairs (2p′, 2q′), p′q′ = Δ/4 ⟹ ⌊τ(Δ/4)/2⌋ ≥ 4 ⟹ τ(Δ) ≥ 3τ(Δ/4)
  ≥ 24 > 8;
* Δ ≡ 2 (mod 4): 0 pairs — impossible anchor.

Exhaustive finite verification: every n ≤ 10⁶ (battery885k5.py T3 — direct
divisor-pair enumeration vs the τ-formula; plus the r012c LIVE receipt
Δ = 375 = 3·5³: exactly 4 pairs, |G| = 3 < 4 at its richest split).
Therefore **sweeping every anchor with τ(Δ) ≥ 8 covers every K_{6,4}
anchor** — the τ ≥ 8 gate is exactly the necessity bound; the τ_sieve ≥ 4
prefilter (τ_sieve[n] = ⌈τ(n)/2⌉) never skips a τ ≥ 8 anchor.

## §3 THE EXHAUSTIVE CERTIFICATE (method 1 — the direct clique sweep)

**PHASE E (k5_driver_r012e.py, COMPLETE — the uniform band sweep at
C ≤ 10⁹).** The full anchor window u = 1..2236 (s′ ≤ 2236), gate
τ(Δ) ≥ 8 EXACT (a superset of the necessity bound: it also sweeps
necessity-excluded 4 | Δ shapes with τ ∈ {8, 10} — swept anyway, sound),
cap-free 4-clique engine (pair-weight graph ≥ 6 → 4-cliques → 4-way
intersection ≥ 6 → 24-square verification):

| receipt | value |
|---|---|
| candidate pairs (τ_sieve ≥ 4) | 2,389,606 |
| anchors processed (τ ≥ 8 exact) | **2,382,227** |
| K_{6,4} hits | **0** |
| K_{6,2} pairs banked (new, C ≤ 10⁹) | 36,397 |
| max rich columns at one anchor | 100 |
| anchor compute | 1,394,860 s·ms (23 min, chunked ≤ 470 s) |

Banked phases beneath (colcap 10⁸, same window, same necessity bound —
superseded by E at 10⁹ but kept as the tiered receipt): W63/W64 harvests
(τ ≥ 16); r012 phases A/B (τ ≥ 9: 957,206 anchors); r012c phase C (τ ≥ 16
u = 1..820 re-swept cap-free after the row-degree-cap hole was found:
1,424,502 anchors), phase D (τ = 8 odd-exact supplement — the p⁷, p³q, pqr
4-pair shapes). Zero hits at every tier.

**Engine-equivalence receipts (LIVE, in-run):** banked combo engine ≡
clique engine (identical K_{6,2} banks and hit sets on live u-bands,
r012/r012c/r012e self-tests); big-column exactness at the 10⁹ boundary
(oracle rows ≡ sympy-divisor rows, dual method); k=4-witness oracle
regression at every startup.

## §4 THE BANK-LEVEL EXTENSION DUAL (method 2 — complete at C ≤ 10⁹)

**The K_{6,2} bank** (k5_pairs.jsonl, append-only, (A,B)-deduped):
**65,699 pairs** (A, B ≤ 10⁹, |R(A) ∩ R(B)| ≥ 6, second row ≤ 2236) =
29,302 pairs from the 10⁸-column sweeps + 36,397 phase-E pairs with a
column in (10⁸, 10⁹]. Bank completeness: every ≥ 6-row column pair of the
window is recorded at its smallest-two-rows anchor (pair loop cap-free,
τ ≥ 8 gate = necessity).

**The extension passes** — for every banked pair (A, B) with rows R
(|R| ≥ 6): enumerate EVERY candidate third column C ≤ 10⁹ from the
G-sets of all row pairs of R (exhaustive: a third column of a K_{6,3}
lies in G(rᵢ, rⱼ) for every row pair of the 6 rows ⊆ R), test
|R ∩ R(C)| ≥ 6, then 4-combo detection:

| pass | pairs | thirds found | K_{6,4} hits |
|---|---|---|---|
| k5ext_r012.py (bank lines 0..29,301) | 29,302 | **0** | **0** |
| k5_driver_r012f.py PHASE F (lines 29,302..65,698 — the phase-E tail) | 36,397 | **0** | **0** |
| **TOTAL (full bank)** | **65,699** | **0** | **0** |

Phase F receipts: 7,535,615 column queries, 5,873,117 full row-set
computations, 294 s. **Zero thirds over the complete bank ⟹ no K_{6,3} —
a fortiori no K_{6,4} — with columns ≤ 10⁹ and second row ≤ 2236.** Any
K_{6,4} in band contains a K_{6,3} whose column pairs are all in the
bank — the extension route re-derives the phase-E absence independently.

## §5 THE FRONTIER CENSUS (method 3 — the structural re-derivation)

k5_frontier_r012.py (COMPLETE): the full window (2,382,227 anchors —
**identical count to phase E's processed anchors**, an independent
cross-receipt) at C ≤ 10⁸, need-3-row engine, full pair/triple/quad
intersection census:

| structure | count | max depth (M) |
|---|---|---|
| pairs ≥ 3 rows | 8,678,138 (P3) + 1,296,844 (P4) + 237,241 (P5) + 56,164 (P6+) | **M2 = 10** |
| triples ≥ 3 rows | 907,269 (T3) + 3,739 (T4) + 10 (T5) | **M3 = 5**, T6+ = **0** |
| quads ≥ 3 rows | 97,331 (Q3) + 6 (Q4) | **M4 = 4**, Q5 = Q6+ = **0** |

**T6+ = 0 and Q5 = Q6+ = 0 are the absence theorem re-derived by the
census engine** (different row-engine: need-3 columns, census buckets,
no clique machinery). The bank-level pair depth at 10⁹: **max = 12**
(the K_{12,2} of §6).

## §6 THE STRUCTURAL DIAGNOSIS — which invariant blocks k=5 in-band

**THE DEPTH-DECAY LAW OF THE BAND (empirical, complete census).** At
C ≤ 10⁸: d_max(c) for c columns = 10 (c=2), 5 (c=3), 4 (c=4); at the
10⁹ pair level d_max(2) = 12. The k=5 ask needs d ≥ 6 at c = 4 —
**blocked twice**: at c = 3 the max is 5 (no triple ever reaches 6 rows:
T6+ = 0), and at c = 4 the max is 4. The kill point is the **third
column**: pairs are plentiful (56,164 occurrences ≥ 6 rows at 10⁸;
65,699 bank entries at 10⁹) but the funnel collapses to ZERO triples —
the multiplicative row-structure (rows of C are factor-pair differences
of C) never aligns to depth 6 across three columns in-band.

**The near-miss family (the exact frontier — all dual-certified in
k5certify_frontier.py + battery885k5.py T2):**

| grid | rows | columns | witness |
|---|---|---|---|
| **K_{12,2}** | 318, 1146, 2281, 4110, 5960, 8760, 11208, 14073, 15160, 19290, 20040, 83310 | 282744000, 70156800 | **ELEVEN numbers sharing THREE differences** (§6.1) |
| K_{10,2} (census M2) | 396, 1683, 1802, 3476, 4068, 4428, 7106, 19844, 21412, 125171 | 22538880, 32060160 | nine numbers sharing three differences |
| K_{5,3} × 5 (census T5_dist, incl. the k=4 witness grid 267, 1525, 3165, 5475, 27915 × 2514375, 15992775, 24135111) | depth 5 at c = 3 | — | the k=4 witness class |
| **K_{4,4}** (census M4_ex) | 216, 1116, 1656, 4724 | 274833, 1225728, 3368448, 30159360 | **THREE numbers sharing FIVE differences** (§6.2) |

**§6.1 THE 11-NUMBER CHAIN (the band's deepest structure — the phase-E
discovery, dual-certified):**
N = 1212192 < 5101837 < 16790976 < 35420476 < 76636476 < 125518140 <
197948205 < 229724476 < 372002976 < 401500476 < 6940454976, and
|∩ D(Nᵢ)| = **3 exactly** = {636, 16764, 33636} — the k = 3 case of #885
certified at chain length ELEVEN (surplus +8 in the N-direction).
Kernel theorem: E885K5.k11x3_witness.

**§6.2 THE 5-FOLD k=3 WITNESS (the k=5 near-miss certificate):**
N = 1198800 < 2695680 < 22269520 and |∩ D(Nᵢ)| = **5 exactly** =
{432, 1134, 2256, 3696, 10992} — THREE numbers at difference-depth 5
(surplus +2 in the d-direction; the deepest c = 4 structure in band —
4 common rows short of the k = 5 ask). Kernel theorem:
E885K5.k3x5_witness.

The two frontier witnesses are the exact shape of the block: in-band the
(d-count, N-count) trade-off curve runs (5, 3) and (3, 11) — every
grid's (rows × columns) budget stays ≤ ~24 with depth collapsing as
columns grow; the k = 5 diagonal point (5, 5) is never reached.

## §7 THE DENSITY HEURISTIC (why zero in-band is the expected behavior)

The banked PROOF.md §2 marginality law: the expected count of k-witness
grids with columns ≤ B grows like **B⁰·(log B)^{24}** — sub-polynomial in
B (each of the 24 grid conditions contributes a log-factor through the
divisor-pair parametrization; no power of B survives). Empirical in-band
calibration (this hunt): the c = 2 pair depth grows +2 per decade of B
(10 at 10⁸ → 12 at 10⁹); the c = 4 depth would need to climb 4 → 6,
which — extrapolating the depth-decay law of §6 — places the first
plausible (6, 4) grid at column scale B ~ 10^{12}–10^{16} (or an
s-window ~10³–10⁴ times wider). **The swept band B (s₁ ≤ 2236, C ≤ 10⁹)
sits 3–7 orders of magnitude below the predicted opening — the in-band
zero is the structurally expected outcome, not an engine failure.**

## §8 VERIFICATION REGISTER (exactness, all claims)

* factorize_exact: trial division by primes ≤ 40000 — EXACT for n ≤ 1.6·10⁹;
  sympy.factorint fallback above (exact, used for row-pair Δ up to 1.1·10¹²
  in the extension passes).
* tau_ge prefilter: sound for n ≤ 10⁹ (cofactor argument: p²q, pqr ≥
  1009³ > 10⁹ ⟹ τ ≤ 4).
* G_candidates / rows(C): exact factor-pair parametrizations, no range
  cuts beyond C ≤ cap and m₀ > s ⟺ C > 0.
* verify_config: isqrt square tests — exact.
* tau_sieve ≥ 4 prefilter: τ_sieve[n] = ⌈τ(n)/2⌉ ⟹ never skips τ ≥ 8.
* LIVE receipts: engine-equivalence (combo ≡ clique), big-column
  exactness at 10⁹ (oracle ≡ sympy), k = 4-witness oracle regression —
  re-run at every driver startup.
* BATTERY: battery885k5.py — 6 dual-method tests, BATTERY885K5_ALL_GREEN.

## §9 HONEST SCOPE

**Claimed (unconditional, exhaustive):** no #885(5) witness grid with
second row ≤ 2236 and columns ≤ 10⁹ — the k = 5 cell of the swept band,
closed by three complete methods. **Not claimed:** the parent ask
("for every k") — k = 5 existence beyond the band remains OPEN (the
heuristic of §7 predicts the opening at B ~ 10^{12+}; no bound on the
first witness is claimed). **Follow-ups (labeled as follow-ups):**
(i) widen the anchor window (s₁ ≤ 10⁴) at C ≤ 10⁹; (ii) raise colcap to
10¹⁰ (needs a bigger factorization box: sympy-first oracle); (iii) the
N-side direct search (witness-first enumeration) as an orthogonal fourth
method. State files: k5_ckpt_r012{,c,e}.json, k5ext_ckpt_r012{,f}.json,
k5_frontier_ckpt_r012.json (all COMPLETE), k5_hits.jsonl (empty),
k5_pairs.jsonl (65,699), k5ext_thirds_r012{,f}.jsonl (empty).
