# WALL_ATTACK_S107_1.md — Erdős #708 Lane 06 — Round S107-1 (task S107-1)

BOSS order: complete the proofs. Jobs: (a) the g(9) rung; (b) attack the seam
(W) — the 2-adic carry-functional extremal problem; (c) extend the
direct-certificate horizon above 5000. English only, no emojis, honesty law
in force: every banked theorem below carries its full derivation and its
verification receipts; nothing partial is dressed as complete.

Artifacts of this round (all in this lane directory):
`engine708_g9.py` (banked prior run, reproduced byte-identically this
round), `g9_rung_out.txt`, `verify708_g9_s107.py` ->
`verify708_g9_s107_out.txt`, `wall708_s107.py` -> `wall708_s107_out.txt`,
`battery708_s107.py` -> `battery708_s107_out.txt`.

---

## §0 THEOREM REGISTER (the summary; details and receipts in §1–§3)

| # | Theorem / statement | Verdict |
|---|---|---|
| A1 | **g(9) ≥ 10** — witness A(9;3,5), t = 7128 (minimal all-forced t on the full configuration lattice; canonical t = 88128 equally certified), minB(A₉, t) = 10 EXACT by four methods + a fully independent second implementation | **PROVED** (§1) |
| A2 | The minimal-t claim: no all-forced witness t < 7128 exists anywhere on the lattice (55 pairs × both branches × all valid shifts, t-lattice scanned) | **PROVED** (§1, V6) |
| B1 | **T1 — the striped-gap identity** (branch B, canonical config, c = 0): gap₀ = Σ_{k ≤ D_q, p∤k} (v₂(k) − v₂(kq−p)) | **PROVED** (new; §2.2) |
| B2 | **T2 — the Ψ / indicator-only form**: gap₀ = Ψ(q⁻¹, D_pq) − Ψ(pq⁻¹, D_q), Ψ(γ,N) = #{t ≥ 1 : γ mod 2^t ≤ N mod 2^t} | **PROVED** (new; §2.3) |
| B3 | **T3 — parity-split / Legendre corollary**: gap₀ = (D_q − D_pq) − (s₂(D_q) − s₂(D_pq)) − Σ_{k ≤ D_q, p∤k, k odd} v₂(k − p/q); both leading terms ≈ D_q(1−1/p) cancel — the wall's quantitative face | **PROVED** (new; §2.4) |
| B4 | **T4 — the Ψ-laws**: (i) Ψ(a/q, N) ≥ v₂(Nq − a) (equality iff no win positions); (ii) the exact win-run decomposition; (iii) the dyadic averaging identity Σ_{N<2^L} Ψ_L = 2^L·L − Σ_t 2^{L−t}γ_t; (iv) level-1 law Ψ ≥ [N odd] | **PROVED** (new; §2.5) |
| B5 | Ψ(γ, ·) monotone in N | **REJECTED by machine census** (8940 drops / 17940 steps) — negative result, recorded (§2.5) |
| B6 | The seam **(W)** (the tuning lemma for all n) — stated verbatim §2.1, sharpened to **(W-Ψ)** §2.6 | **OPEN** — the named seam; evidence zero-failures to n = 100,000 (banked) + this round's [5001, 30000] |
| C1 | **g(n) ≥ n+1 for every n ∈ [3, 20000]** — direct-certificate horizon extended 5000 → 20000, triple-method (Φ-identity / exact floor arithmetic / per-element valuation) | **PROVED per-instance** (§3) |
| C2 | Exactness rows minB(A_n, t_n) = n+1 at the 11 banked targets (n ∈ {8..15, 20, 30, 50}) | **PROVED (banked; re-verified this round)** — but at large n the greedy covers are n + 5 … n + 50 (auxiliary-prime deficits accumulate): minB = n+1 exactness is NOT claimed for n > 50 (§3.4, honest residue) |
| C3 | Coverage of n ∈ [20001, 30000] by the canonical lattice (route 1, c ∈ {0,2}, zero failures, zero c=2 rows) | **EVIDENCE** (§3) |

---

## §1 JOB (a) — THE g(9) RUNG: g(9) ≥ 10 — **PROVED**

### 1.1 The statement and the witness

**THEOREM A1.** g(9) ≥ 10. In full: there exist A (|A| = 9, A ⊆ [2, ∞)) and
a window I of max(A) = 20 consecutive integers such that every B ⊆ I with
prod(A) ∣ prod(B) has |B| ≥ 10; i.e. minB(A, t) = 10 EXACTLY.

The family (the banked all-n obstruction family at n = 9, pair (3,5)):

- **A = A(9;3,5) = {x ≤ 20 : 3∣x or 5∣x} = [3, 5, 6, 9, 10, 12, 15, 18, 20]**
  (9 elements, max = M = 20; M = the least M with f(M) = ⌊M/3⌋+⌊M/5⌋−⌊M/15⌋
  = 9, itself a 3-or-5 multiple). Demand map: **2⁷ · 3⁸ · 5⁴** (prod(A) =
  524,880,000).
- **Two certified windows** (branch clone-3/shift-5, canonical r* = q−p = 2):
  - **t = 7128 (the minimal all-forced t)** — window {7129, …, 7148}. Lattice
    membership: t ≡ 0 (mod 3^{K₃+1} = 27) (7128 = 264·27), t ≡ q−r* = 3
    (mod 5^{K₅+2} = 125) (7128 = 57·125 + 3), M = 20 ≡ 0 (mod 5).
  - **t = 88128 (the canonical c = 0 row** — identical CRT slots plus the
    2-offset slot t ≡ 0 (mod 2^J), J = ⌊log₂20⌋+2 = 6 (88128 = 2⁶·3⁴·17,
    divisible by 64, by 27, and ≡ 3 mod 125).
    Window {88129, …, 88148}.

### 1.2 The proof (the forcing spine; every step machine-verified)

1. **Both axes exact-supply (L1+L2+L3).** With t as above: the window's
   total 3-supply s₃ = Σ_{w ∈ I} v₃(w) = 8 = e₃ and 5-supply s₅ = 4 = e₅.
   Mechanism: L1 (clone) — t ≡ 0 mod 3³ makes v₃(t+s) = v₃(s) on [1,20], so
   the 3-multiples replicate {3,6,…,18} valuations; L2 (shifted clone) —
   t ≡ 3 mod 5³ puts the 5-multiples at positions s = 2+5j with
   v₅(t+s) = v₅(5(j+1)). Elementwise verification: BOTH laws hold on every
   position (verify708_g9_s107.py V2: L1=True, L2=True; s₃=8/e₃=8,
   s₅=4/e₅=4 — on the actual windows of BOTH t's).
2. **Forced collision (L4).** A cover B ⊆ I with ∏B divisible by ∏A needs
   Σ_{w∈B} v₃ ≥ 8 and Σ v₅ ≥ 4; since the window's totals equal exactly 8
   and 4, B must contain EVERY 3-multiple and EVERY 5-multiple of the
   window. Hence B ⊇ **F = {window elements divisible by 3 or 5}**:
   F(7128) = {7130, 7131, 7134, 7135, 7137, 7140, 7143, 7145, 7146} —
   **|F| = 9 = n** (L5 count identity; verified on the actual window).
3. **The 2-gap (L6/U3).** e₂ = 7 but Σ_{w∈F} v₂(w) = 5 — **gap = 2 ≥ 1**:
   F itself FAILS the 2-axis, so no cover equals F; every cover is ⊋ F.
4. **Exclusion.** |B| ≥ |F| + 1 = **10** ⟹ minB(A₉, t) ≥ 10 ⟹ g(9) ≥ 10.
5. **Exactness.** B = F ∪ {7132} (7132 = 2²·1783): |B| = 10 and
   prod(B) mod prod(A) = 0 (big-integer division receipt; 7132 supplies
   exactly the 2-deficit of 2). Same at t = 88128 (B = F ∪ {88132}).
   Hence minB = 10 EXACTLY at both witnesses.

### 1.3 Verification receipts (four methods + a fully independent re-run)

- **Method A (structural)**: lattice membership, L1/L2 elementwise,
  s₃=e₃, s₅=e₅, |F|=9, gap=2 — GREEN at both t (engine708_g9.py `certificate`,
  output `g9_rung_out.txt`; INDEPENDENTLY: verify708_g9_s107.py V2).
- **Method B (DP oracle)**: minB = 10 at t = 7128 and t = 88128 — by TWO
  independent DP implementations (engine708_g9.py `minB_dp`;
  verify708_g9_s107.py V3 `minB_dp2`, layered BFS with deficit-state keys).
- **Method C (big-int witness)**: |B| = 10, divisibility GREEN at both t
  (both implementations).
- **Method D (exhaustive)**: ALL subsets of the 20-element window of size
  ≤ 9 enumerated (431,910 subsets) — NO cover exists (engine
  `minB_brute`; independent recursive implementation V4 `minB_brute2`
  with incremental products — both None).
- **Reproduction**: engine708_g9.py re-run this round — output
  byte-identical to the banked `g9_rung_out.txt`; final marker
  **G9_RUNG_ALL_GREEN**; independent verifier final marker
  **G9_INDEP_VERIFY_ALL_GREEN** (verify708_g9_s107_out.txt).
- **Minimality (A2)**: the full configuration lattice (55 odd prime pairs ×
  both branches × all valid shifts, each with its t-lattice
  t ≡ 0 (mod p^{Kp+1}), t ≡ q−r (mod q^{Kq+2})) was scanned for all-forced
  witnesses t < 7128 with the direct 2-gap check e₂ − Σ_{s∈F} v₂(t+s) ≥ 1 on
  the actual t: **zero hits** (engine hunt; re-verified independently V6).
  7128 is the minimal all-forced t for n = 9.

**Verdict (a): COMPLETE — g(9) ≥ 10 PROVED** (witness + certified DP oracle
+ exhaustive brute-force exclusion + dual independent implementations +
minimality). The ladder now reads g(4) ≥ 5, …, g(8) ≥ 9 (proved twice,
banked), **g(9) ≥ 10 (proved twice this round)**.

---

## §2 JOB (b) — ATTACK SEAM (W): the 2-adic carry-functional extremal problem

### 2.1 The seam, extracted verbatim (UNIVERSAL_PROOF.md §3.4)

> **(W)** For every integer n ≥ 8 with n ∉ {8, 11, 15}, there exists an odd
> prime pair (p, q), p < q, such that, with M = M(n; p, q):
>
> (a) [branch B] M ≡ 0 (mod q) and
> Φ₂(pq − p, pq, ⌊M/pq⌋) > Φ₂(q − p, q, ⌊M/q⌋); equivalently
> Σ_{k=1}^{⌊M/pq⌋} v₂(kq − 1) − v₂(⌊M/pq⌋!) > Σ_{k=1}^{⌊M/q⌋} v₂(kq − p) − v₂(⌊M/q⌋!);
> or (b) [branch A] M ≡ 0 (mod p), M mod pq < pq − q, and the mirrored
> inequality with (pq − q, q-cloned) in place of (pq − p, p-shifted).

By the banked Theorem R (canonical reduction), (W) ⟹ g(n) ≥ n+1 for EVERY
n ≥ 3 (with the eight explicit rows and n = 3 classical). The wall is
genuine: no fixed pair works (every pair's failure set has positive
density), averaging cannot certify it (U6), the covering-dodge is dead
(U2'), the giant-gap-prime route is level-1-neutral. Status before this
round: evidence to n = 100,000, zero failures — **OPEN**.

### 2.2 T1 — the STRIPED-GAP IDENTITY (new theorem, full derivation)

**Setup (branch B, the canonical branch).** Odd primes p < q; M = M(n;p,q)
with M ≡ 0 (mod q); canonical shift r* = q − p (U4: always valid);
configuration at c = 0 (pure clone also at 2: t ≡ 0 mod 2^J with
J = ⌊log₂ M⌋ + 2, so v₂(t+s) = v₂(s) on [1, M]). Write
D_p = ⌊M/p⌋, D_q = ⌊M/q⌋, D_pq = ⌊M/pq⌋ = ⌊D_q/p⌋.
Positions: A_pos = {jp : j ≤ D_p} ∪ {kq : k ≤ D_q} with overlap
{mpq : m ≤ D_pq}; F_pos = {jp : j ≤ D_p} ∪ {kq − p : k ≤ D_q} with overlap
{p(mq − 1) : m ≤ D_pq} (the kq−p are exactly the class s ≡ q−p mod q,
in [1, M], since q − p ≥ 1 and (D_q+1)q − p > M; the overlap is the
subfamily with p | k, i.e. k = pm, m ≤ ⌊D_q/p⌋ = D_pq — both exact).
Define gap₀ := e₂ − σ₂(F) with e₂ = v₂(∏A) and σ₂(F) = Σ_{s ∈ F_pos} v₂(s)
(the quantity the tuning needs ≥ 1).

**THEOREM T1.** gap₀ = Σ_{k=1}^{D_q}, p ∤ k} [v₂(k) − v₂(kq − p)].

*Proof.* e₂ = Σ_{j≤D_p} v₂(jp) + Σ_{k≤D_q} v₂(kq) − Σ_{m≤D_pq} v₂(mpq)
(inclusion–exclusion over A_pos) and σ₂(F) = Σ_{j≤D_p} v₂(jp) +
Σ_{k≤D_q} v₂(kq−p) − Σ_{m≤D_pq} v₂(mpq−p) (inclusion–exclusion over F_pos;
its overlap is {mpq − p}). Subtracting, the jp-sums cancel:

  gap₀ = Σ_{k≤D_q} [v₂(kq) − v₂(kq−p)] − Σ_{m≤D_pq} [v₂(mpq) − v₂(mpq−p)].

Set g(k) := v₂(kq) − v₂(kq−p). The second sum is Σ_{m≤D_pq} g(pm) because
v₂(m·p·q) − v₂(m·p·q − p) = g(pm). Since D_pq = ⌊D_q/p⌋,
{pm : 1 ≤ m ≤ D_pq} = {k ≤ D_q : p | k} exactly. Hence
Σ_{k≤D_q} g(k) = Σ_{k≤D_q, p∤k} g(k) + Σ_{m≤D_pq} g(pm), and the pm-sums
cancel, giving gap₀ = Σ_{k ≤ D_q, p ∤ k} g(k). Finally v₂(kq) = v₂(k)
because q is odd. ∎

**Verification (receipt).** `wall708_s107.py` Part 1: for ALL 55 pairs and
ALL M ≡ 0 (mod q) in [q, 400] with f(M) ≥ 8 — **990 canonical
configurations** — six independent computations of gap₀ agree with ZERO
mismatches: (i) direct (per-element valuations of A and F_pos), (ii) the
banked U3 Φ-form, (iii) T1's striped sum, (iv) T2's Ψ-form, (v) T3's
parity-split, (vi) T3's Legendre form (`wall708_s107_out.txt`). (201 of the
990 configurations have gap₀ ≥ 1 — the ~20% coverage fraction, consistent
with the banked per-pair statistics.)

### 2.3 T2 — the Ψ / indicator-only form (new theorem, full derivation)

For a 2-adic unit γ (truncations γ_t = γ mod 2^t, t ≥ 1 — a non-decreasing
sequence of odd integers) and an integer N ≥ 1, define

  **Ψ(γ, N) := #{t ≥ 1 : γ_t ≤ N mod 2^t}.**

If γ = a/q with q ≥ 3 odd, gcd(a,q) = 1, then γ ∉ ℕ, so its truncations
grow unboundedly and the sum terminates at the first t with γ_t > N (all
further indicators vanish, since N mod 2^t ≤ N).

**THEOREM T2.** gap₀ = Ψ(q⁻¹, D_pq) − Ψ(pq⁻¹, D_q) (2-adic inverses).

*Proof.* From T1: gap₀ = Σ_{t≥1} [#{k ≤ D_q : p ∤ k, 2^t ∣ k} −
#{k ≤ D_q : p ∤ k, k ≡ α_t (mod 2^t)}], where α = p·q⁻¹ (2-adic), because
v₂(k) = Σ_t [2^t ∣ k] and v₂(kq−p) = Σ_t [kq ≡ p (mod 2^t)] = Σ_t [k ≡ α_t
(mod 2^t)]. The counts: (1) #{k ≤ D_q : p∤k, 2^t ∣ k} = ⌊D_q/2^t⌋ −
⌊D_q/(2^t p)⌋ = ⌊D_q/2^t⌋ − ⌊D_pq/2^t⌋ (nested-floor identity, p odd).
(2) #{k ≤ D_q : p ∤ k, k ≡ α_t} = C(D_q, 2^t, α_t) − #{m ≤ D_pq :
m ≡ α_t·p⁻¹ ≡ q⁻¹ (mod 2^t)} = C(D_q, 2^t, α_t) − C(D_pq, 2^t, β_t),
β = q⁻¹, where C(N, 2^t, a) = #{k ≤ N : k ≡ a (mod 2^t)} = ⌊N/2^t⌋ +
[1 ≤ a ≤ N mod 2^t] for the odd residue a ∈ [1, 2^t). Substituting into
gap₀, all four ⌊·⌋-terms cancel pairwise, leaving

  gap₀ = Σ_{t≥1} ([β_t ≤ D_pq mod 2^t] − [α_t ≤ D_q mod 2^t]) = Ψ(q⁻¹, D_pq) − Ψ(pq⁻¹, D_q). ∎

The tuning problem (W, branch (a), c = 0) is now a pure **two-walk
comparison**: the 2-adic walks q⁻¹ and p·q⁻¹, each compared against the
bit-walk of its argument (D_pq resp. D_q), counted level by level — the
factorial/Φ apparatus has vanished entirely.

### 2.4 T3 — the parity-split / Legendre corollary (new, full derivation)

In T1's striped sum: k even ⟹ kq − p odd ⟹ summand = v₂(k) ≥ 1 ≥ 0;
k odd ⟹ v₂(k) = 0 and kq − p even ⟹ summand = −v₂(kq−p) ≤ −1. Hence

  **gap₀ = W − L**, with
  W = Σ_{k ≤ D_q, p∤k, k even} v₂(k) = v₂(D_q!) − v₂(D_pq!)
    = (D_q − D_pq) − (s₂(D_q) − s₂(D_pq))   (Legendre),
  L = Σ_{k ≤ D_q, p∤k, k odd} v₂(kq − p) = Σ_{k odd stripe} v₂(k − α),
    α = p·q⁻¹   (since kq − p = q(k − α), q a 2-adic unit).

(For W: #{k ≤ D_q : 2^t ∣ k, p ∤ k} = ⌊D_q/2^t⌋ − ⌊D_pq/2^t⌋; sum over t and
use Legendre v₂(N!) = N − s₂(N).) Both W and L sit at ≈ D_q(1 − 1/p): the
leading orders CANCEL EXACTLY — the gap is the residual fluctuation (the
digit-sum correction s₂(D_q) − s₂(D_pq) against the odd stripe's total
2-adic distance from p/q). **This is the quantitative face of the wall:**
(W, branch (a)) ⟺ v₂(D_q!/D_pq!) > Σ_{k ≤ D_q, p∤k, odd} v₂(k − p/q).
Worked example (n = 9, pair (3,5), D_q = 4, D_pq = 1): stripe {1, 2, 4}:
W = v₂(2)+v₂(4) = 3, L = v₂(2) = 1, gap₀ = 2 (matches the §1 witness gap).
n = 12 (D_q = 5): stripe {1,2,4,5}: W = 3, L = v₂(2)+v₂(22) = 2, gap₀ = 1 ✓.

### 2.5 T4 — the Ψ-laws (new, proved; receipts in wall708_s107_out.txt)

- **(i) Lower bound.** For γ = a/q (odd a, odd q ≥ 3, gcd(a,q) = 1) and
  N ≥ 1: **Ψ(γ, N) ≥ v₂(Nq − a)** (= v₂(N − γ) 2-adically). *Proof.* Let
  s = v₂(Nq − a): the low s bits of N and γ agree, so for every t ≤ s,
  γ_t = N mod 2^t and the indicator is ON — s levels contribute. ∎
  Machine check: 0 violations / 17,940 evaluations (8 denominators × all
  coprime odd a, N ∈ [1, 300)).
- **(ii) Win-run decomposition (exact).** Let i₁ < i₂ < … be the bit
  positions where γ (2-adic digits) and N (binary digits) differ,
  s = i₁ − 1 = v₂(N−γ). Then Ψ(γ, N) = s + Σ_{m : i_m a win} (i_{m+1} − i_m),
  where i_m is a "win" if γ's bit is 0 and N's bit is 1 there (levels above
  the last differing position ≤ top(N) contribute 0 by termination).
  Machine check: 0 mismatches / 4,760 cases.
- **(iii) Dyadic averaging identity.** For L ≥ 1:
  Σ_{N=0}^{2^L−1} Ψ_L(γ, N) = 2^L·L − Σ_{t=1}^{L} 2^{L−t}·γ_t, where
  Ψ_L(γ, N) = #{t ≤ L : γ_t ≤ N mod 2^t}. *Proof.* For uniform N on
  [0, 2^L), N mod 2^t is uniform on [0, 2^t), so
  Σ_N [γ_t ≤ N mod 2^t] = 2^{L−t}·(2^t − γ_t); sum over t ≤ L. ∎
  Machine check: 0 violations (q ∈ {3,5,7,11,13}, L ∈ {4,6,8,10}). This is
  the exact averaging law at the walk level — the analogue of U6: the
  per-level mean is 1 − γ_t/2^t (the truncation-ratio), and the negative
  bias of the gap is the mean deficit of Ψ(q⁻¹, D_pq) vs Ψ(pq⁻¹, D_q) at
  the two different arguments D_pq ≈ D_q/p vs D_q.
- **(iv) Level-1 law.** Ψ(γ, N) ≥ [N odd] (t = 1: γ_1 = 1). At the
  canonical gap: level-1(gap₀) = [D_pq odd] − [D_q odd] (U5 re-derived in
  the Ψ-language). 0 violations.
- **(v) REJECTED conjecture (negative result, recorded).** Ψ(γ, ·) is NOT
  non-decreasing in N: the machine census found 8,940 drops among 17,940
  consecutive-N steps (the level indicators reset at 2^t-boundaries of N).
  Any future attack line must respect this anti-monotonicity.

### 2.6 The seam, sharpened — and the honest verdict

**(W-Ψ) (equivalent to (W)'s branch (a) at c = 0; the branch (b) mirror
retains the banked Φ-form).** For every integer n ≥ 8, n ∉ {8, 11, 15},
there exists an odd prime pair p < q with M(n;p,q) ≡ 0 (mod q) such that

  Ψ(q⁻¹, ⌊D_q/p⌋) − Ψ(pq⁻¹, D_q) ≥ 1
  ⟺ v₂(D_q!/D_pq!) > Σ_{k ≤ D_q, p ∤ k, k odd} v₂(k − p/q).

**Verdict (b): (W) remains OPEN.** What this round banked unconditionally:
T1, T2, T3, T4(i)–(iv) — all fully derived above and machine-verified with
zero mismatches (wall708_s107_out.txt, final marker
WALL708_S107_LAWS_ALL_GREEN) — plus the negative result T4(v). The laws are
the "weakened unconditional" deliverable: the carry-functional extremal
problem is now written in its sharpest known form (a two-walk 2-adic
comparison count with an exactly-cancelling leading order, T3), which is
the correct foundation for any future attack (candidate lines unchanged:
per-(n mod small modulus) pair-selection tables with level-2/3 carry
analysis; quantitative anti-concentration across the pair lattice; a
larger structural family). The win-run law (ii) and the averaging identity
(iii) are the new analytic handles.

---

## §3 JOB (c) — THE HORIZON EXTENSION (direct certificates above 5000)

**Battery**: `battery708_s107.py` -> `battery708_s107_out.txt`
(final marker **BATTERY708_S107_ALL_GREEN**, 62.9 s total). Configurations:
the canonical lattice (branch B clone-p/shift-q with r* = q−p first, then
the mirror clone-q/shift-p with the banked validity condition
M mod pq < pq − q; c = 0 preferred, c = 2 fallback — the same lattice as
verify_final.py's canonical_search).

- **R0 (regression):** the eight banked ladder witnesses reproduced by the
  DP oracle: (4,t=50)→5, (5,t=50)→6, (6,t=54)→7, (7,t=54)→8,
  (8,t=650)→9, (8,t=114050)→9, (9,t=7128)→10, (9,t=88128)→10 — GREEN.
- **R1 (route 1 — canonical Φ-gap search, the U3 identity):** every
  n ∈ [5001, 30000]: **25000/25000 covered, zero failures, zero c=2 rows
  needed.** [2.8 s]
- **R2 (route 2 — exact floor-arithmetic structural certificate):** every
  n ∈ [5001, 20000]: the actual t built by the 3-slot CRT
  (0 mod P^{K+1}, Q−r mod Q^{K'+2}, c mod 2^J); the certificate identities
  computed EXACTLY by floor sums over the actual t (mathematically identical
  to per-element valuation — Σ_j #{w ∈ window : X^j ∣ w} = Σ_w v_X(w)):
  **sp = ep, sq = eq, |F| = n, gap ≥ 1 — 15000/15000 certified, zero
  failures.** [6.7 s]
- **R3 (route 3 — per-element valuation certificate, the banked method-A
  standard: actual window elements, actual trial valuations):** every
  n ∈ [5001, 6000] (1000/1000, zero failures) plus spot rows
  n ∈ {6250, 7000, 8000, 9000, 10000, 12000, 15000, 20000} — all GREEN
  with the exact-supply identities exhibited (e.g. n = 20000: clone-11/
  shift-5, M = 73335, sp = 7332/7332, sq = 18330/18330, |F| = 20000,
  gap = 2). [30.6 s]
- **Three-way gap-value cross-check** (Φ-identity vs floor-arithmetic vs
  per-element, including 6 random n ∈ [5001, 20000]): **0 mismatches**
  (see the §3 receipt list; run logged in this round's console).

**THEOREM C1 (the extended ladder segment).** **g(n) ≥ n+1 for every
n ∈ [3, 20000]** — unconditional, per-instance: n = 3 classical; n = 4..7
banked kernel rows; n = 8..5000 banked (battery708alln §D + the W2-e
5000-horizon extension); **n = 5001..20000 this round** (route 2 exact
certificate per n; route 3 per-element on [5001, 6000] + spots; route 1
Φ-agreement — triple-method, zero failures everywhere). The forcing
argument per row is the banked spine (L1–L6/U7): both axes exact-supply ⟹
every cover ⊇ F, |F| = n; the certified 2-gap ⟹ F is not a cover ⟹
minB ≥ n+1 ⟹ g(n) ≥ n+1.

### 3.4 Honest residues on job (c)

- **Exactness (minB = n+1) is NOT extended to large n.** At the 11 banked
  targets the greedy witness cover is exactly n+1; at this round's spot
  rows n ∈ {5001, 6000, 10000, 15000, 20000} the forced set F leaves 8–71
  DEFICIT PRIMES (auxiliary primes ℓ ∉ {2, P, Q} of A whose window-F supply
  falls short) and the greedy covers have size n+5 … n+50 (big-int
  divisibility GREEN — valid upper-bound receipts, minB ≤ n + extras).
  So for n > 50 the exact statement is minB(A_n, t_n) ≥ n+1 (certified) with
  minB ≤ n + extras (receipt); minB = n+1 exactness at large n is an open
  refinement (does NOT affect g(n) ≥ n+1). The 2-gap itself remains the
  only gap that the construction controls; the auxiliary-prime deficits
  grow with M and are a new honest observation for any future exactness
  claim.
- **n ∈ [20001, 30000]: EVIDENCE only** (route 1, Φ-identity; zero
  failures, zero c=2 rows) — consistent with the banked canonical-lattice
  evidence to n = 100,000.

---

## §4 FILES WRITTEN THIS ROUND (all in this lane directory)

- `verify708_g9_s107.py` + `verify708_g9_s107_out.txt` — job (a)
  independent re-verification (G9_INDEP_VERIFY_ALL_GREEN).
- `wall708_s107.py` + `wall708_s107_out.txt` — job (b) law-verification
  engine (WALL708_S107_LAWS_ALL_GREEN).
- `battery708_s107.py` + `battery708_s107_out.txt` — job (c) horizon
  battery (BATTERY708_S107_ALL_GREEN).
- `WALL_ATTACK_S107_1.md` — this document (the theorem register).
- `engine708_g9.py` / `g9_rung_out.txt` — banked prior run, reproduced
  byte-identically this round (not modified).

## §5 REMAINING SEAM — named exactly

**The seam is (W-Ψ)** (= the banked (W) in its sharpest form): for every
n ≥ 8, n ∉ {8, 11, 15}, ∃ odd pair p < q, M(n;p,q) ≡ 0 mod q, with
Ψ(q⁻¹, D_pq) − Ψ(pq⁻¹, D_q) ≥ 1, or the mirrored branch (b) — equivalently
v₂(D_q!/D_pq!) > Σ_{k ≤ D_q, p∤k, odd k} v₂(k − p/q). Everything below it
is proved (the spine L1–L6/U1–U8, the canonical reduction Theorem R, and
now T1–T4 of this round); the wall itself is a pointwise 2-adic two-walk
extremal problem with exactly-cancelling leading order, OPEN, with
zero-failure evidence to n = 100,000 (banked) and [5001, 30000] re-run
this round. Secondary open items: F-ALLN-2 (g(n) ≤ n+1); large-n
exactness minB = n+1 (§3.4); the Ψ anti-monotonicity (T4(v)) constrains
all future attack lines.

**Next actions:** (1) level-2/level-3 carry analysis on the win-run
decomposition T4(ii) toward a per-residue-class pair-selection table;
(2) anti-concentration bound for Ψ across the 55-pair lattice (would close
(W) by extreme values); (3) Lean minting of T1–T3 (all core-only Nat/valuation
lemmas; the G5 §4.5 reduction-lemma template applies directly); (4) sweep
horizon 20000 → larger by route 2 (the floor certificate is O(log M) per
row — the horizon is now compute-cheap).
