# UNIVERSAL_PROOF.md — Erdős #708 (Lane 06) — Round-010 Wave W1-e
## THE UNIVERSAL/UNCONDITIONAL AUDIT AND THE CANONICAL-LATTICE REDUCTION

Task W1-e (research + writing only). This document: (i) the DEFECT LEDGER —
file-level inventory of every census / bounded region check / battery output /
g-value computation that stands in for a general argument; (ii) the UNIVERSAL
LAWS derived in full — statements valid for ALL parameters (all n, all pairs,
all windows, all residue classes), with complete multi-step derivations; (iii)
the canonical-lattice reduction of the all-n tuning problem (F-ALLN-1) to a
single sharply-stated open component; (iv) the adversarial audit; (v) the
honest status table. All Python in this round is EVIDENCE ONLY — the proof
spine below is general mathematics.

New evidence artifacts of this round (all in this lane directory):
`explore_universal.py`, `explore2.py`, `explore3.py`, `explore4.py`,
`explore5.py`, `explore6.py`, `verify_rstar.py`, `verify_final.py`.

---

## §0 THE PROBLEM — statement integrity (verbatim)

> **g(n) = min g such that for ANY A (|A| = n, A ⊆ [2, ∞)) and ANY set I of
> max(A) consecutive integers, exists B ⊆ I, |B| = g, prod(A) ∣ prod(B).**

(Erdős $100, ErSu59 lineage; g(2) = 2, g(3) = 4 classical.) The kernel
formulation (`Erdos708G5.lean`): `minB A t` = the exact minimum |B| over
sub-sequences `B ⊆ win708 t (maxA A)` = {t+1, …, t+max(A)} with
`prod708 A ∣ prod708 B` (`sub708`, `ascB`, `dvB`, `coverFrom`, `coverExact`;
`minB` at line 161 of `Erdos708G5.lean`). The window length is bound to the
demand set: |I| = max(A) = M.

**The lower-bound cell attacked here (the parent's ladder):**
g(n) ≥ n+1 for every n ≥ 3. Certified to date: n = 3..7 (kernel
`erdos708_ladder_lower_bounds`, `Erdos708G5.lean` line 129149 — the bundle of
`e708_exact_10_12_15_20`, `e708_exact_5_10_12_15_20`,
`e708_exact_5_6_9_10_12_15`, `e708_exact_3_5_6_9_10_12_15`) and n = 8..2000
(`battery708alln.py` §D, 1993/1993 structural certificates). The 2000 ceiling
is a bounded sweep standing in for a general tuning-existence lemma — the
central defect this round attacks (§3).

---

## §1 THE DEFECT LEDGER — file-level precision

Every artifact in this lane, classified under BOSS's standard (universal
spine vs. bounded verification standing in for a general argument). "Spine"
= a statement valid for all parameters; "Evidence" = computation informing,
not proving; "Witness row" = an explicit single-instance theorem (A, t
fixed, all B quantified) — the legitimate shape of a lower-bound proof at a
fixed n, backed by a structural derivation and a machine receipt.

| # | Artifact (file) | What it certifies | Class under the standard |
|---|---|---|---|
| D1 | `battery708alln.py` §D → `battery708alln_output.txt` ("1993/1993 certified rows, 0 failures", n ∈ [8,2000]) | per-n tuning search: pair (55-bank) × branch × r ∈ [1,q−1] × c ∈ [0,96]; first hit accepted | **DEFECT — the all-n claim beyond 2000 rests on this bounded sweep.** Each individual row is a complete structural certificate (general math on one instance); the aggregation to "every n ≥ 8" is the unproved lemma (F-ALLN-1). |
| D2 | `periodic708.py` → `periodic708_out.txt`, `periodic708_ckpt.json` (full-period sweeps L = 180,000 / 36,000 / 486,000 windows) | the exact hard-class laws (mod 1,800 / 1,800 / 5,400) and minB ≤ 6/5/7 ∀t for the three ladder families | **Split.** The periodicity reduction lemma (P1)–(P3) is a UNIVERSAL spine (restated as U8 below, full proof). The in-period class determination is an exhaustive census inside one period — a bounded verification component of the class-law statement. The all-t upper bounds (minB ≤ hard ∀t) inherit this defect. |
| D3 | `Erdos708G5.lean` box master (251 decide-chunks, 120,120 instances; `e708_g5_box_exact`, `erdos708_g5_master`, `erdos708_g5_box_max`) + `gen708_g5wit.py` → `g5_witgen_out.txt`, `g5_census_ckpt.json` | g(5) case-value 5 on the box {5-sets A ⊆ [2,16]} × {t ≤ 40} | Box-scoped census (honestly labeled a case-value, not the unboxed g(5)) — **bounded region check**; evidence for the unboxed front. |
| D4 | `Erdos708.lean` g(4) master (54,600 instances; `e708_g4_box_exact`, `erdos708_g4_master`, `erdos708_g4_box_max`) + `gen708_witab.py`, `verify708_g4.py`, `wit708_tables.txt` | g(4) case-value 4 on {4-sets ⊆ [2,16]} × {t ≤ 40}, CI DOUBLE-GREEN (runs 43602748433 + 43605017845) | Same class as D3 — box census, CI-certified. |
| D5 | `widet.py` → `g4_widet_ckpt.json` (6,085 rows, t ≤ 300) | wide census | Evidence. |
| D6 | `census2.py` → `g4_census2_ckpt.json` (10,626 rows, A ⊆ [2,25] × t ≤ 40) | census | Evidence. |
| D7 | `run_g5wide.py` / `verify708g5wide.py` → `g5_census_wide_ckpt.json` (12,501 rows, max(A) ∈ [17..21], t ≤ 60) | wide band census | Evidence. |
| D8 | `g5_deepscan_out.txt` (A5 family, t = 1..3600) | deepscan | Evidence. |
| D9 | `engine708_g7.py` → `g7_hunt_out.txt` (237 families, t ≤ 150) | hunt | Evidence. |
| D10 | DP/brute/sympy dual routes (`engine708_g5.py`, `engine708_g4.py`, `engine708.py`, `battery708g5.py` §A–I) | verification receipts for specific rows | Evidence (receipts for witness rows). |
| D11 | `Erdos708G5.lean` ladder rows: `erdos708_g5_lower` (129069), `erdos708_g4_lower_t50`, `erdos708_g6_lower`, `erdos708_g7_lower`, `erdos708_ladder_lower_bounds` (129149) | g(4) ≥ 5, g(5) ≥ 6, g(6) ≥ 7, g(7) ≥ 8 — each an exact row minB = n+1 both directions, decide-certified | **Witness rows — not defects.** Each is a single-instance unconditional theorem (fixed A, fixed t, ∀B quantified), with a complete structural derivation on record (G5_COMPLETE_PROOF.md §1.1 carrier-forcing case analysis; the g(7) ALL-FORCED composite). The `decide` is the machine receipt of the structural argument. |
| D12 | `battery708alln.py` §C (targets n ∈ {8..15, 20, 30, 50}) | the eleven explicit obstruction rows (triple-method: structural certificate + full trial-division recheck + big-int witness division + DP oracle for M ≤ 48) | Witness rows (same class as D11) — these ARE the certification for n = 8..15 within the sweep. |
| D13 | `battery708g5.py` §F/I recounts, §B/§E regressions | independent recount routes | Evidence. |

**Ledger verdict.** The genuine bounded-verification substitutes for general
arguments are exactly: **D1** (the all-n tuning sweep — the 2000 ceiling),
**D2-in-part** (the in-period class censuses behind the periodic-law class
determinations), and **D3/D4** (the box case-values, honestly scoped). The
kernels' witness rows (D11, D12) are explicit-instance theorems and are not
defects. The upper-bound sides (g(n) ≤ n+1, the unboxed g(5) ≤ 6) are OPEN
everywhere except the three ladder families' family-global bounds (which
inherit D2's in-period census).

---

## §2 THE UNIVERSAL LAWS (this round's derivations — valid for ALL parameters)

Notation: v_ℓ(x) = ℓ-adic valuation; v_ℓ(D!) via Legendre; for a prime pair
(p, q), p < q odd, write f(M) := ⌊M/p⌋ + ⌊M/q⌋ − ⌊M/pq⌋ (the count of
p-or-q multiples ≤ M) and M(n;p,q) := the least M with f(M) = n. D_p :=
⌊M/p⌋, D_q := ⌊M/q⌋, D_pq := ⌊M/pq⌋ (so D_pq = ⌊D_q/p⌋ by nested floors).
The two-prime family: **A = A(n;p,q) := {x ≤ M : p ∣ x or q ∣ x}** (|A| = n,
max(A) = M — since f jumps only at p-or-q multiples, the least M with f = n
is one, so it is in A and is the max).

### 2.1 U1 — THE AP–FACTORIAL LAW (the classical k! identity, extended to arithmetic progressions)

**Theorem U1.** Let ℓ be prime, d ≥ 1 with ℓ ∤ d, a ≥ 1, D ≥ 1. Then

  Σ_{j=0}^{D−1} v_ℓ(a + d·j) ≥ v_ℓ(D!),

and the excess has the exact indicator form

  **Φ_ℓ(a,d,D) := Σ_{j=0}^{D−1} v_ℓ(a+dj) − v_ℓ(D!) = Σ_{k≥1} [ j_k < D mod ℓ^k ],**

where j_k := (−a·d^{−1}) mod ℓ^k ∈ [0, ℓ^k) and each bracket is 0/1. In
particular Φ_ℓ ≥ 0 always, and Φ_ℓ = 0 iff j_k ≥ D mod ℓ^k for every k.

*Proof.* Σ_j v_ℓ(a+dj) = Σ_{k≥1} #{j ∈ [0,D−1] : ℓ^k ∣ a+dj}. Since ℓ ∤ d,
d is invertible mod ℓ^k, so ℓ^k ∣ a+dj ⟺ j ≡ j_k (mod ℓ^k). Write
D = Q_k ℓ^k + R_k (R_k = D mod ℓ^k). The integers of [0, D−1] in the class
j_k mod ℓ^k are j_k, j_k+ℓ^k, …, j_k+Q_k ℓ^k, plus j_k+Q_k ℓ^k iff
j_k+Q_k ℓ^k ≤ D−1, i.e. iff j_k ≤ R_k−1. Hence

  #{j ∈ [0,D−1] : j ≡ j_k (mod ℓ^k)} = Q_k + [j_k < R_k].

Summing over k ≥ 1 and using v_ℓ(D!) = Σ_k ⌊D/ℓ^k⌋ = Σ_k Q_k gives the
identity. Termination of the sum: for ℓ^k > a + (D−1)d the term vanishes
— [j_k < R_k] with R_k = D (once ℓ^k > D) requires a·d^{−1} ≡ −δ mod ℓ^k
for some δ ∈ [1, D−1], i.e. ℓ^k ∣ a + δd with 0 < a+δd ≤ a+(D−1)d < ℓ^k,
impossible. ∎

**Corollary U1.a (the classical law).** d = 1: any D consecutive integers
carry ℓ-content ≥ v_ℓ(D!) — equivalent to integrality of binomial
coefficients C(x+D, D) — the "k! ∣ product of k consecutive integers"
identity, here as the ℓ = any prime, D = any length, offset = any a case.

**Corollary U1.b (the no-go for one-axis families — why the two-prime overlap
is forced).** For the single-prime family A = {P·j : j ≤ D} (P prime, ℓ ≠ P)
under ANY window placement: the window P-multiples form one AP
{β+P, β+2P, …} (clone-offset β free by CRT, §2.2), whose ℓ-content is ≥
v_ℓ(D!) by U1 — the exact demand. **No single-AP window can ever
under-supply its own axis' factorial baseline.** The gap must come from the
difference between the demand's inclusion–exclusion structure and the
forced positions' structure — the two-prime overlap (U3 below).

*Verification (evidence).* `explore4.py` T1: 500 random (a,d,D) —
0 mismatches between the indicator formula and direct summation;
`verify_final.py` F2: 300 random odd-prime cases — 0 mismatches.

### 2.2 U2 — THE OFFSET-FREEDOM LAW AND THE NO-DODGE LEMMA (covering obstruction)

**Theorem U2 (offset freedom).** In the CRT construction of t, the moduli
p^{K_p+1}, q^{K_q+2}, 2^J involve only the primes p, q, 2. For any further
prime ℓ ∉ {p, q, 2} the residue t mod ℓ^k is FREE: adding the slot
t ≡ β (mod ℓ^{K'}) with K' := ⌊log_ℓ M⌋ + 2 and any β ∈ [0, ℓ−1] is
CRT-compatible, and it gives the exact law

  v_ℓ(t + s) = v_ℓ(β + s) for every position s ∈ [1, M].

*Proof.* β + s ≤ (ℓ−1) + M < ℓ^{K'} (since ℓ^{K'} > ℓ·M ≥ ℓ−1+M for
M ≥ 1), so v_ℓ(β+s) < K'; and t + s ≡ β + s (mod ℓ^{K'}) with
v_ℓ(β+s) = w < K' forces v_ℓ(t+s) = w (the residue mod 2^{w+1} ≤ ℓ^{K'}
determines the valuation). ∎

(The 2-offset c ∈ [0, 2^J − M − 1] of the banked construction is this law at
ℓ = 2 with the range restriction that keeps c+s < 2^J.)

**Lemma U2' (no-dodge — a universal covering fact).** Let ℓ be any prime with
e_ℓ := v_ℓ(∏A) ≥ 1. Then ℓ ≤ D_p, and consequently the p-positions
S_p = {jp : 1 ≤ j ≤ D_p} alone cover every residue class mod ℓ. Hence no
window placement can make the forced set F avoid all ℓ-multiples: σ_ℓ(F) ≥ 1
always.

*Proof.* e_ℓ ≥ 1 means some x ∈ A has ℓ ∣ x; x is a p-multiple or q-multiple
≤ M, so ℓ·p ≤ M or ℓ·q ≤ M, i.e. ℓ ≤ M/p, hence ℓ ≤ ⌊M/p⌋ = D_p. Then j
ranges over [1, D_p] ⊇ [1, ℓ], and jp mod ℓ (p invertible mod ℓ if ℓ ≠ p;
if ℓ = p the claim is vacuous) runs through all residues mod ℓ. So for every
class γ mod ℓ some p-position s ∈ S_p has s ≡ γ: choosing t ≡ −γ mod ℓ
(still free by U2) cannot remove all ℓ-multiples from F. ∎

**This kills the "covering-dodge" strategy for the two-prime family** (place
the window so that no forced element is divisible by a demand prime ℓ with
e_ℓ ≥ 1, forcing one extra element): the p-positions alone form a complete
residue covering mod every such ℓ. The gap must instead be quantitative —
U3.

### 2.3 U3 — THE GAP IDENTITY (the exact decomposition of the tuning problem)

**Theorem U3.** Consider the two-prime family at branch clone-P/shift-Q
(P, Q the primes in either order; the branch requires M ≡ 0 mod Q), shift
r ∈ [1, Q−1], 2-offset c ∈ [0, 2^J − M − 1], J = ⌊log₂ M⌋ + 2. Let
x := CRT(r mod Q, 0 mod P) ∈ [1, PQ−1] (the overlap position class). Then

  e₂ − σ₂(c) = **Φ₂(c+x, PQ, D_PQ) − Φ₂(c+r, Q, D_Q) − Φ₂(c+P, P, D_P)**,

where e₂ = v₂(∏A), σ₂(c) = Σ_{s ∈ F_pos} v₂(c+s), F_pos = {s ≤ M : P ∣ s or
s ≡ r (mod Q)} the forced positions, and Φ₂ is U1's excess at ℓ = 2.

*Proof.* Three computations.
(1) Demand (inclusion–exclusion over A = p-mult ∪ q-mult, P, Q odd):
e₂ = Σ_{j=1}^{D_P} v₂(jP) + Σ_{i=1}^{D_Q} v₂(iQ) − Σ_{u=1}^{D_PQ} v₂(uPQ)
= v₂(D_P!) + v₂(D_Q!) − v₂(D_PQ!).
(2) Supply (inclusion–exclusion over F_pos = S_p ∪ S_q, positions):
σ₂(c) = Σ_{j=1}^{D_P} v₂(c+jP) + Σ_{j=0}^{D_Q−1} v₂(c+r+Qj) −
Σ_{m=0}^{D_PQ−1} v₂(c+x+mPQ) — the overlap positions being exactly the class
x mod PQ.
(3) Each of the three sums is a U1-AP:
Σ_{j=1}^{D_P} v₂(c+jP) = v₂(D_P!) + Φ₂(c+P, P, D_P);
Σ_{j=0}^{D_Q−1} v₂(c+r+Qj) = v₂(D_Q!) + Φ₂(c+r, Q, D_Q);
Σ_{m=0}^{D_PQ−1} v₂(c+x+mPQ) = v₂(D_PQ!) + Φ₂(c+x, PQ, D_PQ).
Substitute; the factorial terms cancel pairwise. ∎

**Reading.** By U1 each Φ₂ ≥ 0. At c = 0 the p-axis is exactly tight —
Φ₂(P, P, D_P) = 0 identically (the clone: v₂(jP) = v₂(j)) — so

  **gap₀ = Φ₂(x, PQ, D_PQ) − Φ₂(r, Q, D_Q)**

and the tuning problem is EXACTLY: find a configuration where the overlap-AP
excess beats the shifted-axis excess. The banked per-n search (pair, branch,
r, c) is a search over this inequality — no more, no less.

*Verification (evidence).* `explore_universal.py` V: the identity matches
direct computation at 12 configurations (including all banked winner rows and
negative-gap controls); all coverage experiments below use the identity and
were spot-audited by the full battery-style certificate route
(`verify_final.py` F3: 46 rows GREEN — actual windows, exact-supply
identities, |F| = n, gap ≥ 1).

### 2.4 U4 — THE CANONICAL-SHIFT THEOREM (the count identity, universal)

**Theorem U4 (valid shift, always).** At branch clone-p/shift-q with p < q
and M ≡ 0 (mod q), the canonical shift

  **r* := q − p**

is valid for EVERY such M: the count identity |F| = D_p + D_q − D_pq = f(M) = n
holds. Moreover the overlap class is x* = pq − p and the forced positions take
the canonical form

  F_pos = { jp : 1 ≤ j ≤ D_p } ∪ { kq − p : 1 ≤ k ≤ D_q },
overlap = { p(kq − 1) : 1 ≤ k ≤ D_pq }.

*Proof.* The overlap class is x* = CRT(r* mod q, 0 mod p): pq − p satisfies
both congruences (≡ 0 mod p; ≡ −p ≡ q−p mod q) and lies in (0, pq), so by
CRT uniqueness x* = pq − p. The overlap count is ov = #{s ∈ [1,M] : s ≡ pq−p
(mod pq)}. Since M ≡ 0 (mod q), M mod pq is a multiple of q:
M mod pq ∈ {0, q, 2q, …, (p−1)q}, so M mod pq ≤ (p−1)q = pq − q < pq − p = x*
(because q > p). If M < pq then M ≤ (p−1)q < x* gives ov = 0 = ⌊M/pq⌋. If
M ≥ pq, writing M = a·pq + b (b = M mod pq ≤ pq − q < x*):
ov = ⌊(M − x*)/pq⌋ + 1 = a − 1 + 1 = a = ⌊M/pq⌋. Hence always
ov = D_pq and |F| = D_p + D_q − D_pq = f(M) = n. The position forms are
immediate: q-class positions are s ≡ q−p ≡ −p (mod q), i.e. s = kq − p;
overlap: kq − p ≡ 0 (mod p) ⟺ p ∣ k ⟺ k = pm, giving p(mq−1). ∎

**Mirror branch (statement).** At clone-q/shift-p (M ≡ 0 mod p), the
canonical shift r*' = (p − q) mod p has overlap class x*' = pq − q and is
valid iff M mod pq < pq − q (not always: M mod pq can be as large as pq − p,
and pq − q < pq − p). The general characterization: **valid shifts are
exactly {r : x(r) > M mod pq}.**

*Verification (evidence).* `verify_final.py` F1: all 55 pairs × all
M ≡ 0 mod q in [q, 2000) — 5,601 configurations, 0 count-identity failures.
Historical confirmation: 10 of the 11 battery §C target rows chose exactly
r = r* (the eleventh, n = 20 at (7,3), chose another valid shift).

**Consequence.** The r-search of the banked engine is unnecessary: r is
closed-form (r* on branch B, universally valid). The CRT conditions take the
canonical symmetric form t ≡ 0 (mod p^{K+1}), t ≡ p (mod q^{K'+2}).

### 2.5 U5 — THE LEVEL LAW (parity first level; the indicator decomposition)

**Theorem U5.** For odd d: the level-1 term of Φ₂(a,d,D) is [a even ∧ D odd].
Hence at c = 0 the gap's level-1 term is

  [r even ∧ D_PQ odd] − [r even ∧ D_Q odd]

(P odd kills the p-axis term), and at the canonical shift (r* = q−p even):

  **level-1(gap₀) = [D_pq odd] − [D_q odd].**

Higher levels k ≥ 2 compare (Q^{−1}−1) mod 2^k against D_pq mod 2^k
(overlap AP) minus (PQ^{−1}−1)·Q·… i.e. (r*Q^{−1}) mod 2^k against
D_Q mod 2^k (shifted axis). *Proof:* U1's indicator at k = 1:
j₁ = (−a·d^{−1}) mod 2 = a mod 2. ∎

This is the entry point for closed-form analysis of the canonical gap (the
level tables of §3.2 show the winners' hits concentrated at low levels on
the overlap side and high levels on the shifted side).

### 2.6 U6 — THE AVERAGING IDENTITY (why averaging cannot certify the tuning)

**Theorem U6.** Let ℓ ∉ {P, Q} be prime, β ranging over the full residue
system [0, ℓ−1] (free by U2). Then

  Σ_{β=0}^{ℓ−1} gap_ℓ(β) = ℓ·e_ℓ − n − Ξ,
Ξ := Σ_{s ∈ F_pos} v_ℓ(C(s+ℓ−1, ℓ)),

and for the 2-axis over the offset range c ∈ [0, W−1] (W = 2^J − M):

  Σ_{c=0}^{W−1} gap₂(c) = W·e₂ − n·v₂(W!) − Σ_{s ∈ F_pos} v₂(C(s+W−1, W)).

*Proof.* Σ_β v_ℓ(β+s) = v_ℓ(∏_{β=0}^{ℓ−1}(s+β)) = v_ℓ(ℓ!·C(s+ℓ−1, ℓ)) =
1 + v_ℓ(C(s+ℓ−1, ℓ)) (ℓ prime); sum over the n positions of F_pos. The
2-axis: Σ_c v₂(c+s) = v₂(W!·C(s+W−1, W)). ∎

**Consequence (the averaging wall).** e₂ = n − Δ₂ with
Δ₂ := s₂(D_p)+s₂(D_q)−s₂(D_pq) (Legendre digit correction; can be negative),
and the total is dominated by −W·Δ₂ ≈ −4M·Δ₂ (e.g. the certified n = 8 row:
total = 32 − 138 − Ξ' < 0). The ℓ-average is borderline by U1's tightness
(both sides sit at the factorial floor plus O(log) fluctuations). **No
averaging argument certifies ∃β: gap ≥ 1** — the positivity is a pointwise
extreme-value phenomenon, not a mean phenomenon (measured: per-pair gap₀
means −0.3 … −2.0, std ≈ 3.1–3.5, per-pair P(gap ≥ 1) ∈ [0.24, 0.41] —
`explore5.py` D5).

### 2.7 U7 — THE FORCING LEMMAS (the exclusion spine, re-derived in full)

These are the banked L1–L4 (COMPLETE_PROOF_ALLN.md §3), restated with
complete proofs — they are the general spine on which every row stands.

**L1 (clone).** t ≡ 0 (mod p^{K+1}), K = ⌊log_p M⌋ ⟹ for every s ∈ [1, M]:
v_p(t+s) = v_p(s). *Proof.* v_p(s) ≤ K < K+1 ≤ v_p(t); a sum of two terms
with distinct valuations has the smaller valuation. ∎

**L2 (shifted clone).** t ≡ q−r (mod q^{K'+2}), M ≡ 0 (mod q) ⟹ the window
q-multiples sit exactly at positions s = r + qj (j = 0..⌊M/q⌋−1) and
v_q(t + r + qj) = v_q(q(j+1)). *Proof.* q ∣ t+s ⟺ s ≡ r (mod q); the class
in [1, M] has exactly ⌊M/q⌋ elements as M ≡ 0 mod q. And
t + r + qj ≡ q(j+1) (mod q^{K'+2}) with v_q(q(j+1)) = 1 + v_q(j+1) ≤
1 + ⌊log_q(M/q)⌋ ≤ K' < K'+2, so the congruence fixes the valuation. ∎

**L3 (demand identity).** e_p = v_p(∏A) = D_p + v_p(D_p!) = the window's total
p-supply under L1 (and symmetrically for q under L2). *Proof.* Inclusion–
exclusion as in U3(1): e_p = [D_p + v_p(D_p!)] + v_p(D_q!) − [D_pq + v_p(D_pq!)];
then v_p(D_q!) = Σ_{k≥1} ⌊D_q/p^k⌋ = ⌊D_q/p⌋ + Σ_{k≥1} ⌊D_pq/p^k⌋ = D_pq +
v_p(D_pq!) by nested floors (⌊⌊x/p⌋/p^k⌋ = ⌊x/p^{k+1}⌋). The window's supply:
Σ_{s≡0 (p)} v_p(t+s) = (L1) Σ_{j=1}^{D_p} v_p(jP) = D_p + v_p(D_p!). ∎

**L4 (forced collision).** If the window's total p-supply equals e_p then
every cover B ⊆ window contains EVERY window p-multiple. *Proof.*
Σ_{x∈B} v_p(x) ≥ e_p = Σ_{x∈window} v_p(x) ≥ Σ_{x∈B} v_p(x) forces equality;
omitting any element with v_p ≥ 1 drops the left side strictly below e_p. ∎

**The exclusion assembly (fully general).** With both axes exact (L3), every
cover B ⊇ F := {window elements divisible by p or q}; with |F| = n (U4); with
the 2-gap e₂ − σ₂(F) ≥ 1 (U3): F is not a cover, so B ⊋ F and
**|B| ≥ n+1 — i.e. minB(A, t) ≥ n+1 — i.e. g(n) ≥ n+1.** Every step is
universal; the ONLY input that is not closed-form is the 2-gap ≥ 1.

### 2.8 U8 — PERIODICITY (the banked reduction lemma, restated)

**(P1)–(P3)** (G5_COMPLETE_PROOF.md §4.5, full proof there, machine-verified
`periodic708.py` + battery §B): with cap_{p_j}(x) = min(v_{p_j}(x), e_j),
(1) prod(A) ∣ prod(B) ⟺ ∀j: Σ_{x∈B} cap_{p_j}(x) ≥ e_j; (2) cap_{p_j}(x)
depends only on x mod p_j^{e_j}; (3) hence t ↦ minB(A, t) is exactly periodic
with period L = ∏_j p_j^{e_j}. This is the all-t extension mechanism — a
universal law (valid for every A and every t). The class determinations
inside a period (which t are hard) are the in-period censuses of ledger D2.

---

## §3 THE CANONICAL-LATTICE REDUCTION — the attack on F-ALLN-1

### 3.1 The reduction theorem (conditional, fully general spine)

**Theorem R (canonical reduction).** Fix n ≥ 8. Suppose there exists an odd
prime pair (p, q), p < q, such that, with M = M(n;p,q) and the canonical
configuration — branch clone-p/shift-q (applicable iff M ≡ 0 mod q, r* = q−p
by U4) or branch clone-q/shift-p (applicable iff M ≡ 0 mod p, r*' valid,
c ∈ {0, 2} in both cases) — the canonical gap

  gap₀ = Φ₂(x, pq, D_pq) − Φ₂(r*, Q, D_Q)  (c = 0),
gap₂(c) = Φ₂(c+x, pq, D_pq) − Φ₂(c+r*, Q, D_Q) − Φ₂(c+P, P, D_P)  (c = 2)

is ≥ 1 (U3; at c = 0 the p-axis Φ is identically 0). Then g(n) ≥ n+1,
unconditionally, by U7's assembly.

*Proof.* The construction A = A(n;p,q) (n elements, max M), the window placed
by CRT (L1/L2 + the 2-offset c with the range law c ≤ 2^J−M−1), the forcing
(L3/L4: both axes exact — |F| = n forced), and the gap ≥ 1 (F fails the
2-axis). Every component is now closed-form except the hypothesis. ∎

**What is eliminated.** The banked engine's tuning search — 55 pairs × 2
branches × (q−1) shifts × 97 c-values, validity-filtered — reduces to the
canonical lattice: **r is closed-form (U4), c ∈ {0, 2} suffices empirically
(§3.2), and only the pair varies.** The entire defect D1 collapses to a
single per-n existential over pairs.

### 3.2 The empirical law (EVIDENCE — not proof)

Battery-style full structural certificates on the canonical lattice
(actual windows, exact-supply identities sp = ep, sq = eq, |F| = n,
|A| = n, max = M, e₂ − σ₂(F) ≥ 1) — `verify_final.py` F3 (46 rows) and
`verify_rstar.py`:

- **n ∈ [8, 100000]: the canonical lattice (r = r*, c ∈ {0, 2}, validity
  enforced) covers every n — ZERO failures.** Exactly three values need
  c = 2: n ∈ {8, 11, 15}; **every other n is covered at c = 0** (pure
  clone, no 2-offset at all). Coverage engines: `explore6.py` (c = 0 only,
  n ∈ [8, 30000], failures exactly {8, 11, 15}) and
  `verify_final.py::canonical_search` (c ∈ {0, 2}, n ∈ [8, 100000], zero
  failures; the three c = 2 rows are n ∈ {8, 11, 15}). An earlier
  c = 0-only pass to n = 200,000 (`explore4.py` D2) did NOT enforce the
  shift-validity condition and is superseded by the corrected runs.
- Winning pairs (n ∈ [8, 100000], c = 0): (5,3): 19,850; (3,5): 17,944;
  (11,3): 10,711; (7,3): 9,403; (17,3): 6,427; (13,3): 5,383; (3,11): 4,449;
  (3,13): 3,440; (19,3): 3,257; (23,3): 2,735; (29,3): 2,055; (3,17): 1,927;
  … — no single pair covers all n (each pair's failure set has positive
  density; per-pair coverage fractions 0.2–0.4).
- Sample certificates (c = 0): n = 16: (11,5) r* = 4, t = 8,549,376, gap = 2;
  n = 50: (5,3) r* = 1, t = 6,752,000, gap = 2; n = 100: (7,3) r* = 2,
  t = 126,267,904, gap = 1; n = 500: (7,3), t = 8,447,832,064, gap = 3;
  n = 1000: (7,3), t = 331,068,473,344, gap = 4; n = 10,000: (7,3),
  t = 1,183,445,484,175,360, gap = 2; n = 243: (7,11) r* = 4,
  t = 64,651,976,704, gap = 3 (all: |F| = n, supplies exact).
- Level tables (`explore5.py` D3): the winners' overlap-AP hits concentrate
  at LOW levels (k = 1..7 for n = 1000 at (7,3): Φ₃ = 7) while the shifted-AP
  hits sit at HIGH levels (k = 9, 10, 11: Φ₂ = 3) — the mechanism is the
  2-adic digit comparison of Q^{−1}−1 vs D_pq against PQ^{−1}−1·r* vs D_q.
- Fluctuation statistics (D5, n ∈ [8, 4000]): pair (5,3): mean −0.50,
  std 3.14; (3,5): −0.33/3.10; (7,3): −1.97/3.48; (11,3): −1.03/3.27;
  P(gap ≥ 1) per pair ∈ [0.24, 0.41]. The all-n coverage is an extreme-value
  phenomenon across the ~55 pairwise-decorrelated pair-processes (the pairs
  induce different M(n;p,q), decorrelating the carry patterns).

### 3.3 The three explicit rows (n ∈ {8, 11, 15}) — complete witness theorems

These are the battery §C rows, triple-method certified there (structural
certificate + full trial-division recheck + big-integer witness division +
DP oracle; `battery708alln_output.txt`), and re-verified this round on the
canonical lattice (`verify_final.py` F3/F4, full certificates GREEN):

| n | pair/branch | r* | c | M | t | gap | witness | DP |
|---|---|---|---|---|---|---|---|---|
| 8 | clone-5/shift-3 | 1 | 2 | 18 | 114,050 | e₂−σ₂ = 1 (5−4), |F| = 8, supplies exact | 9 | 9 |
| 11 | clone-5/shift-3 | 1 | 2 | 24 | 114,050 | 2 (10−8), |F| = 11 | 12 | 12 |
| 15 | clone-11/shift-3 | 1 | 2 | 39 | 528,770 | 1 (11−10), |F| = 15 | 16 | 16 |

With the banked kernel rows n = 3..7 (`erdos708_ladder_lower_bounds`) and
the eleven §C targets, the ladder g(n) ≥ n+1 is COMPLETE (unconditionally,
per-instance) for n ∈ [3, 2000]; the canonical lattice extends the same
certificate structure to n = 100,000 in evidence.

### 3.4 THE WALL — the surviving obstruction, stated exactly

**The open component (F-ALLN-1, canonical form).** Prove:

> **(W)** For every integer n ≥ 8 with n ∉ {8, 11, 15}, there exists an odd
> prime pair (p, q), p < q, such that, with M = M(n; p, q):
>
> (a) [branch B] M ≡ 0 (mod q) and
> Φ₂(pq − p, pq, ⌊M/pq⌋) > Φ₂(q − p, q, ⌊M/q⌋); equivalently
> Σ_{k=1}^{⌊M/pq⌋} v₂(kq − 1) − v₂(⌊M/pq⌋!) > Σ_{k=1}^{⌊M/q⌋} v₂(kq − p) − v₂(⌊M/q⌋!);
> or (b) [branch A] M ≡ 0 (mod p), M mod pq < pq − q, and the mirrored
> inequality with (pq − q, q-cloned) in place of (pq − p, p-shifted).

By Theorem R, (W) implies **g(n) ≥ n+1 for EVERY n ≥ 3** (with the
eight explicit rows n ∈ {4..7} ∪ {8, 11, 15} and n = 3 classical).

**Why the wall is genuine (everything proved up to it).**
1. (W) is a pointwise positivity problem for a 2-adic carry functional: by
   U1 each Φ₂ is a digit-comparison count Σ_k [j_k < D mod 2^k]; the
   inequality compares two such counts whose typical sizes are both ≈ ½·log₂
   and whose fluctuations are O(√log) — the level-1 terms are governed by
   the parity law U5 ([D_pq odd] − [D_q odd]) and the rest by the binary
   expansions of q^{−1}−1 and pq^{−1}−r* against D_pq and D_q.
2. No fixed pair works: every pair's failure set has positive density
   (measured 0.6–0.8 over n ∈ [8, 30000]); the per-pair means are negative
   (−0.3 … −2.0) so the coverage is a maximum-over-pairs phenomenon.
3. Averaging cannot certify it (U6: the full-range totals are dominated by
   −W·Δ₂ / are borderline by U1's tightness).
4. The covering-dodge route is dead (U2': the p-positions alone cover all
   residue classes mod every demand prime).
5. The giant-gap-prime route (β = 0, ℓ > D_q) is level-1-neutral at the
   canonical shift: the overlap-hit implies the shifted-hit
   (m₁ < D_pq ⟹ y ≤ D_pq ⟹ Py−1 ≤ D_q−1 < D_q), so no level-1 advantage
   exists there either; the gap reduces to a comparison of ℓ-adic zero-run
   lengths — the same fluctuation problem at odd ℓ.

This is a **digit-function pointwise-extremal problem** of the type known to
be hard (the same difficulty class as pointwise control of Takagi/
Flatto–Lagarias–style carry sums): each Φ₂ is a sum of thresholded digit
comparisons, and (W) asks for a simultaneous sign control across a
55-element lattice of such functionals for all n. Everything below the wall
— the construction, the forcing, the count identity, the exact identity
for the gap, the canonical r, the c-reduction to {0, 2} — is proved
(§2); the wall itself is EVIDENCE-SUPPORTED to n = 100,000 with zero
failures, and is stated as exactly that: **open**.

---

## §4 ADVERSARIAL AUDIT (attacking this round's own claims)

**A1 — the indicator formula (U1).** Attacked by 800 random cross-checks
(500 at ℓ = 2, 300 at odd ℓ) against direct summation: 0 mismatches. Edge
cases: D = 1 (single-element AP: Φ = v_ℓ(a) − 0 — verified in
`explore_universal.py` E3); termination bound ℓ^k > a+(D−1)d proved; the
j_k = 0 boundary convention (residue 0 vs count ⌊D/ℓ^k⌋) re-derived and
tested.

**A2 — the gap identity (U3).** Verified against direct computation on 12
configurations including negative-gap controls; every coverage claim was
re-audited by the independent battery-style certificate route (actual
window elements, exact trial valuations — `verify_final.py` F3: 46/46
GREEN, extended spot certificates at n = 1000 and n = 10,000 GREEN).

**A3 — U4's edge cases.** M < pq (overlap empty: ov = 0 = D_pq — proved
and tested at small M); the M ≡ 0 mod q ⟹ M mod pq ≤ pq−q step (uses q > p
— hence the branch restriction: on the mirrored branch the canonical shift
is NOT always valid, and the earlier exploration pass that missed this
produced three spurious "wins" at n ∈ {27, 34, 36} — caught by the
|F| = n certificate, root-caused (validity), fixed, and re-verified; those
n are canonically covered by other pairs ((7,5), (31,3)). This is recorded
as the round's own caught-and-fixed defect.

**A4 — the c-range law.** c ∈ [0, 2^J−M−1] enforced in all certificates
(assert in `verify_final.py`); c = 2 at the three rows is within range
(2^J ≥ 4M).

**A5 — the three explicit rows.** Re-derived on the canonical lattice with
full certificates (t, |F|, exact supplies, gap, witness sizes 9/12/16, DP
9/12/16 — all matching the banked battery §C receipts exactly, including
the identical t = 114,050 for n = 8 and n = 11 — consistent, since the CRT
moduli 5², 3⁴, 2⁶ coincide for M ∈ [16, 24]).

**A6 — the periodic-law statements.** The all-t periodicity (U8) is
universal; the hard-class determinations inside the period remain censuses
(ledger D2) — NOT re-proved this round; the class-law rows are quoted as
banked with that defect intact.

**A7 — the upper-bound sides.** g(n) ≤ n+1 (F-ALLN-2) and the unboxed
g(5) ≤ 6 (F1) are untouched by this round — no partial progress is dressed
as progress on them.

**A8 — the (W) evidence horizon.** The canonical coverage was run with
validity enforced to n = 100,000 (c ∈ {0, 2}: zero failures; c = 0 only:
n ∈ [8, 30000], failures exactly {8, 11, 15}). The earlier 200,000 c = 0
pass (`explore4.py` D2) predates the validity correction and is not
cited as evidence; all §3.2 claims cite the corrected runs. All of §3.2 is
labelled EVIDENCE.

---

## §5 STATUS TABLE

| Statement | Status | Where |
|---|---|---|
| g(2) = 2, g(3) = 4 | classical (banked) | lane §0 |
| g(4) ≥ 5, g(5) ≥ 6, g(6) ≥ 7, g(7) ≥ 8 — exact rows, unconditional | PROVED (witness rows; kernel decide + structural derivations) | `erdos708_ladder_lower_bounds` et al. (Erdos708G5.lean 129149) |
| g(n) ≥ n+1, n = 8..2000 | PROVED per-instance (1993 structural certificates; three-method at the 11 targets) | `battery708alln_output.txt` |
| g(n) ≥ n+1, n = 2001..100000 | EVIDENCE (canonical lattice: r* closed-form, c ∈ {0,2}, zero failures) — the spine (Theorem R) is fully general; the per-n gap is certified but the all-n lemma (W) is unproved | this round, §3.2 |
| The AP–factorial law U1 (Φ_ℓ ≥ 0 + indicator formula) | PROVED, universal (all primes, all APs, all lengths) | §2.1 |
| The gap identity U3 | PROVED, universal (all configurations) | §2.3 |
| The canonical-shift theorem U4 (r* = q−p; |F| = n always on branch B) | PROVED, universal | §2.4 |
| The no-dodge lemma U2', offset freedom U2, level law U5, averaging identity U6, forcing L1–L4, periodicity U8 | PROVED, universal | §2.2–2.8 |
| The tuning lemma (W) | OPEN — the wall; evidence to n = 100,000 | §3.4 |
| Periodic-law class determinations (hard classes mod 1,800/5,400; minB ≤ 6/5/7 ∀t for the three ladder families) | banked with the in-period census defect (D2) | G5_COMPLETE_PROOF.md §4.5 |
| g(5) box case-value 5; g(4) box case-value 4 | box-scoped censuses (D3/D4), honestly labeled | box masters |
| g(n) ≤ n+1 (all n); unboxed g(5) ≤ 6 | OPEN (no progress dressed) | F-ALLN-2 / F1 |

---

## §6 FOLLOW-UPS (labeled exactly)

- **F-ALLN-1' (the wall (W)).** Prove the canonical-gap positivity for all
  n ∉ {8, 11, 15} over the prime-pair lattice — a pointwise 2-adic
  carry-functional extremal problem. Candidate attack lines: (i) explicit
  per-(n mod small modulus) pair-selection tables (the CRT-covering shape:
  finitely many residue classes, each with a closed-form derivation — the
  level law U5 gives the level-1 terms; levels 2–3 would need carry analysis
  per class); (ii) a quantitative anti-concentration bound for Φ₂(a,d,D)
  across the pair lattice (would close (W) by extreme values); (iii) a
  larger structural family (three odd axes with two overlaps) if a
  provable-gap shape exists.
- **F-ALLN-2.** g(n) ≤ n+1 — untouched.
- **F1.** The unboxed g(5) ≤ 6 — untouched.
- **F5'.** Lean minting of U1–U8 (all are core-only Nat/valuation lemmas;
  U4's proof is floor arithmetic; the Lean reduction-lemma template of
  G5 §4.5 extends directly).
- **F2'.** De-census the periodic class laws: derive the mod-1,800 class set
  {50, 51, 650, 651, 1128, 1129, 1728, 1729} from the carrier-forcing law
  by CRT (mod 25 × mod 9 × mod 8) as a general argument, replacing the
  in-period sweep of D2.

---

## §7 SUMMARY OF THIS ROUND'S DELIVERABLES

- The DEFECT LEDGER (§1) — file-level, distinguishing witness rows (legitimate)
  from genuine bounded-verification substitutes (D1, D2-in-part, D3/D4).
- Six universal laws proved in full (U1–U8 of §2) — including the
  AP–factorial law (the k!-consecutive-integers identity extended to all
  arithmetic progressions, with the exact indicator formula), the gap
  identity (the tuning problem written exactly as a Φ-inequality), the
  canonical-shift theorem (r closed-form, count identity universal), the
  no-dodge covering lemma, and the averaging identity (why averaging fails).
- The canonical-lattice reduction (§3): the banked tuning search collapses to
  (pair, r = q−p, c ∈ {0, 2}) with everything else closed-form; coverage
  evidence to n = 100,000 with zero failures and exactly three c = 2 rows
  (n = 8, 11, 15 — the battery's own certified winners).
- The wall (W) stated exactly, with the five routes to it closed and the
  obstruction named as a pointwise 2-adic digit-comparison positivity
  problem.

Nothing partial is dressed as complete: the all-n ladder law remains
n ≤ 2000 (proved) + n ≤ 100,000 (evidence); the wall is the named open
component; the upper bounds are untouched and stated as open.
