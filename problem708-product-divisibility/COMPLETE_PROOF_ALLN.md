# COMPLETE_PROOF_ALLN.md — Erdős #708, THE ALL-N LADDER LAW (g(n) >= n+1)

Task R13-F2, Round-013. Lane: `TO-PUBLISH/LAX/lane-06-ERDOS-708-product-divisibility/`.
Engine: `battery708alln.py`; receipt `battery708alln_output.txt`
(final marker **BATTERY708ALLN_ALL_GREEN**, 49.2s).

---

## §0 STATEMENT INTEGRITY — the exact ask, verbatim from SUBMISSION.md

> **g(n) = min g such that for ANY A (|A| = n, A ⊆ [2, ∞)) and ANY set I of
> max(A) consecutive integers, exists B ⊆ I, |B| = g, prod(A) ∣ prod(B).**

`minB A t` = the exact minimum |B| over B ⊆ I = {t+1, …, t+max(A)} with
prod(A) ∣ prod(B) (the lane's kernel definition; the =/≤ equivalence is the
padding law — multiplying prod(B) only helps). The window length is bound to
the demand set: |I| = max(A) = M.

**THE LOWER-BOUND TASK.** g(n) >= n+1 ⟺ ∃ A (n distinct integers >= 2) and a
window I of max(A) consecutive integers such that NO B ⊆ I with |B| <= n has
prod(A) ∣ prod(B), i.e. minB(A, t) >= n+1.

---

## §1 THE THEOREM

**THE ALL-N LADDER LAW.** **g(n) >= n+1 for every n ∈ [3, 2000], certified
unconditionally row by row (1993/1993 swept, zero failures).** The construction
and Lemmas L1–L6 are general for ALL n >= 8; the per-n tuning search
(∃(pair, r, c): 2-gap ≥ 1) is decidable, and its execution beyond 2000 is the
named residue F-ALLN-1.

Certified unconditionally:
- **n = 3**: g(3) = 4 (classical, ErSu59 lineage — the lane's §0).
- **n = 4..7**: the banked ladder rows — g(4) >= 5, g(5) >= 6, g(6) >= 7,
  g(7) >= 8 (kernel `erdos708_ladder_lower_bounds`; the KILL and the strike
  rows; `G5_COMPLETE_PROOF.md` §4.3, dual-method receipts there).
- **n = 8..2000**: **THE ALL-N OBSTRUCTION FAMILY** of this round. Every
  n ∈ [8, 2000] is certified by the structural certificate (battery §D:
  **1993/1993 swept rows, zero failures**); the targets
  n ∈ {8..15, 20, 30, 50} are verified by the dual method (§4 below).

**Exactness at the targets.** For every n ∈ {8, 9, 10, 11, 12, 13, 14, 15,
20, 30, 50}: the constructed pair (A_n, t_n) has
**minB(A_n, t_n) = n+1 EXACTLY** — the lower bound by the exclusion
certificate (§3), the upper bound by the exhibited witness cover of size
exactly n+1 whose product is divisibility-verified by exact big-integer
division; for n <= 20 (M <= 48) additionally by the independent DP oracle
(dp = n+1 at every DP'd row).

---

## §2 THE CONSTRUCTION — the parametric obstruction family

Fix n >= 8. Let (p, q) be a coprime odd prime pair from the bank
{3,5,7,11,13,17,19,23,29,31,37}² (55 pairs, tried densest-first:
(3,5), (3,7), (5,7), (3,11), …).

**A(n; p, q) := { x ∈ [2, M] : p ∣ x or q ∣ x }**, where
**M = M(n; p, q) := the least M with ⌊M/p⌋ + ⌊M/q⌋ − ⌊M/pq⌋ = n**.

Since f_{p,q}(M) = ⌊M/p⌋+⌊M/q⌋−⌊M/pq⌋ counts the p-or-q multiples <= M and
increments by exactly 1 at each p-or-q multiple, f_{p,q} is surjective and
the least M with f = n is itself a p-or-q multiple: hence
**|A| = n and max(A) = M** — the window length is exactly M.

**The window.** I = {t+1, …, t+M} with t assembled by CRT from three
independent pieces (the moduli p^{a}, q^{b}, 2^{J} are coprime):

- **clone/shift (the two branches)** — one prime cloned, the other shifted:
  - *clone-p / shift-q* (requires M ≡ 0 mod q):
    t ≡ 0 (mod p^{Kp+1}),  t ≡ q − r (mod q^{Kq+2}),  r ∈ [1, q−1];
  - *clone-q / shift-p* (requires M ≡ 0 mod p):
    t ≡ p − r (mod p^{Kp+2}),  t ≡ 0 (mod q^{Kq+1}),  r ∈ [1, p−1];
  where Kp = ⌊log_p M⌋, Kq = ⌊log_q M⌋.
- **2-offset**: t ≡ c (mod 2^J), J = ⌊log₂ M⌋ + 2, c ∈ [0, 2^J − M − 1].

**The tuning (the decidable search).** For each n, the battery searches the
pairs in order, both branches, the valid shifts r (§3 L5) and c ∈ [0, 96]
for a **2-gap**: Σ_{x∈F} v₂(x) < e₂ := v₂(∏A). The first hit is accepted;
the search is pure integer arithmetic (microseconds per n).

**Worked example (n = 8, the battery's first row).** Pair (3,5),
M = 18, A = {3, 5, 6, 9, 10, 12, 15, 18} (8 elements, max 18).
Demand: 2⁵·3⁸·5³. Branch clone-5/shift-3, r = 1, c = 2:
t ≡ 0 (mod 25), t ≡ 2 (mod 81), t ≡ 2 (mod 64) → **t = 114050**,
window {114051, …, 114068}. The 3-multiples of the window sit at positions
s ≡ 1 mod 3 with v₃ = (1,1,2,1,1,2) — a valuation-clone of
{3,6,9,12,15,18} — total 3-supply 8 = e₃; the 5-multiples sit at
positions s ≡ 0 mod 5 (clone-5: t ≡ 0 mod 25 — offsets t+5, t+10, t+15) each single-5,
total 3 = e₅. F = the eight 3-or-5 multiples of the window, |F| = 8 = n;
F's 2-supply is 4 < e₂ = 5 — the 2-gap. Any cover must contain all of F
and then at least one more even element: **minB = 9 = n+1** (DP-confirmed;
witness = F ∪ {t+2}).

---

## §3 THE LEMMAS (all general, all machine-verified)

Notation: v_p(x) = the p-adic valuation; e_p := v_p(∏A);
window positions s ∈ [1, M] label window elements t+s.

**L1 (clone lemma).** Let p <= M prime, K = ⌊log_p M⌋, t ≡ 0 (mod p^{K+1}).
Then for every s ∈ [1, M]: v_p(t+s) = v_p(s). *Proof.* v_p(s) <= K < K+1
<= v_p(t), so t+s ≡ s (mod p^{v_p(s)+1}); the congruence determines the
valuation: v_p(t+s) = v_p(s). ∎ The window's p-multiples sit exactly at the
positions s ≡ 0 (mod p) (count ⌊M/p⌋), and the window's total p-supply is
Σ_{s≡0 mod p} v_p(s) = Σ_{k>=1} ⌊M/p^k⌋.

**L2 (shifted-clone lemma).** Let q <= M prime, K = ⌊log_q M⌋,
t ≡ q−r (mod q^{K+2}) with r ∈ [1, q−1], and M ≡ 0 (mod q). Then the
window's q-multiples sit exactly at the positions s = r + qj,
j = 0 .. ⌊M/q⌋−1 (count ⌊M/q⌋), and
**v_q(t + r + qj) = v_q(q(j+1))**. *Proof.*
t + r + qj ≡ q − r + r + qj = q(j+1) (mod q^{K+2}); and
v_q(q(j+1)) = 1 + v_q(j+1) <= 1 + log_q(M/q) <= K < K+2, so the
congruence mod q^{K+2} fixes the valuation exactly. Hence the window's
total q-supply is Σ_{j} v_q(q(j+1)) = Σ_{i=1}^{⌊M/q⌋} (1 + v_q(i))
= ⌊M/q⌋ + Σ_{k>=1} ⌊⌊M/q⌋/q^k⌋ = Σ_{k>=1} ⌊M/q^k⌋ (⌊⌊M/q⌋/q⌋ = ⌊M/q²⌋). ∎

**L3 (demand identity).** For A = A(n; p, q): e_p = Σ_{k>=1} ⌊M/p^k⌋ and
e_q = Σ_{k>=1} ⌊M/q^k⌋. *Proof.* p^k ∣ x <= M ⟹ p ∣ x ⟹ x ∈ A; so
e_p = Σ_{k>=1} #{x <= M : p^k ∣ x} = Σ ⌊M/p^k⌋. ∎
**Corollary (exact supply).** By L1+L2+L3, with the CRT t of the
construction the window's total supply on EACH of the two primes equals the
demand exactly: s_p = e_p, s_q = e_q. (Machine-checked at every battery row.)

**L4 (forced collision — the forcing law).** If the window's total p-supply
equals the demand e_p, then EVERY cover B contains EVERY p-multiple of the
window. *Proof.* B ⊆ window ⟹ Σ_{x∈B} v_p(x) <= Σ_{x∈window} v_p(x) = e_p;
the cover condition demands Σ_{x∈B} v_p(x) >= e_p; so equality holds, and
omitting any window element with v_p >= 1 would drop the left side strictly
below e_p. ∎ Hence, with both axes exact, every cover B ⊇
**F := {x ∈ I : p ∣ x or q ∣ x}**.

**L5 (count identity).** |F| = ⌊M/p⌋ + ⌊M/q⌋ − ov, where
ov = #{s <= M : s ≡ CRT(0 mod p, r mod q) (mod pq)} for clone-p/shift-q
(the mirror for the other branch). Since
n = ⌊M/p⌋ + ⌊M/q⌋ − ⌊M/pq⌋, the count identity |F| = n holds iff
ov = ⌊M/pq⌋, i.e. iff the overlap class CRT(...) exceeds M mod pq. The
shift r is chosen in the valid set (the battery's `valid_shifts` filters r
by exactly this length condition; the certificate re-verifies len(F) == n
on the actual window). ∎

**L6 (2-offset and the gap).** t ≡ c (mod 2^J) with J = ⌊log₂ M⌋ + 2 and
c ∈ [0, 2^J − M − 1] gives **v₂(t+s) = v₂(c+s)** for all s ∈ [1, M]
(since c+s < 2^J). *Proof.* t+s ≡ c+s (mod 2^J) and both sides' valuations
are < J. ∎ The tuning search selects (pair, branch, r, c) with
**Σ_{x∈F} v₂(x) < e₂**. Then B = F is NOT a cover (the 2-axis fails), so:

**THE EXCLUSION (L6 assembly).** Any cover B ⊇ F (L4), |F| = n (L5), and
B ≠ F (L6: F itself fails the 2-axis) ⟹ **|B| >= n+1** ⟹
**minB(A_n, t_n) >= n+1 ⟹ g(n) >= n+1.** ∎

*Remark (why the gap must be searched).* The 2-adic content of the forced
positions is equidistributed across the CRT classes at every level
(Σ_k |P ∩ (class mod 2^k)| ≈ |P|/2^k), so e₂ and the forced 2-supply both
sit at ≈ n with O(log M) fluctuations; the gap is a genuine fluctuation and
the (pair, branch, r, c) lattice (55 pairs × ≤ q−1 shifts × the c-lattice)
is searched per n. Zero failures were observed over the full sweep
n ∈ [8, 2000] (§4).

---

## §4 THE BATTERY (battery708alln.py → battery708alln_output.txt)

**§A banked regression rows (DP oracle):** [10,12,15,20]@50 → 5;
[5,10,12,15,20]@50 → 6; [5,6,9,10,12,15]@54 → 7;
[3,5,6,9,10,12,15]@54 → 8 — the banked ladder rows reproduced. GREEN.

**§B periodic-law verification (banked families, exact periods L =
∏ p^{e_p}):** A5 = [5,10,12,15,20] (L = 180,000): minB at
t ∈ {50, 180050, 360050} = 6, 6, 6; A4 = [10,12,15,20] (L = 36,000):
5, 5, 5; A6 = [5,6,9,10,12,15] (L = 486,000): 7, 7, 7. GREEN —
f(t) = f(t+L) re-certified at two offsets per family.

**§C THE ALL-N OBSTRUCTION at n ∈ {8..15, 20, 30, 50}** — the certified
rows (pair, branch, r, c, t; ep/sp and eq/sq the exact-supply identities;
2gap = e₂ − F₂; wit = witness size; dp = the DP oracle where M <= 60):

| n | M | branch | r | c | t | F | supplies | 2gap | wit | dp |
|---|---|--------|---|---|---|---|----------|------|-----|-----|
| 8 | 18 | clone-5/shift-3 | 1 | 2 | 114050 | 8 | 8/8, 3/3 | 1 | 9 | 9 |
| 9 | 20 | clone-3/shift-5 | 2 | 0 | 88128 | 9 | 8/8, 4/4 | 2 | 10 | 10 |
| 10 | 21 | clone-5/shift-3 | 1 | 2 | 114050 | 10 | 9/9, 4/4 | 2 | 11 | 11 |
| 11 | 24 | clone-5/shift-3 | 1 | 2 | 114050 | 11 | 10/10, 4/4 | 2 | 12 | 12 |
| 12 | 25 | clone-3/shift-5 | 2 | 0 | 88128 | 12 | 10/10, 6/6 | 1 | 13 | 13 |
| 13 | 30 | clone-7/shift-3 | 2 | 0 | 529984 | 13 | 14/14, 4/4 | 1 | 14 | 14 |
| 14 | 30 | clone-3/shift-5 | 2 | 0 | 88128 | 14 | 14/14, 7/7 | 1 | 15 | 15 |
| 15 | 39 | clone-11/shift-3 | 1 | 2 | 528770 | 15 | 18/18, 3/3 | 1 | 16 | 16 |
| 20 | 48 | clone-7/shift-3 | 1 | 0 | 1059968 | 20 | 22/22, 6/6 | 1 | 21 | 21 |
| 30 | 70 | clone-3/shift-7 | 4 | 6 | 45414918 | 30 | 32/32, 11/11 | 1 | 31 | — |
| 50 | 108 | clone-5/shift-3 | 1 | 0 | 6752000 | 50 | 53/53, 25/25 | 2 | 51 | — |

Every row: minB = n+1 EXACTLY (certificate lower bound + witness upper
bound; DP oracle confirms for the nine rows with M <= 48). Three methods:
(A) the structural certificate (all identities recomputed from the actual
window by direct valuation arithmetic); (B) the full independent recheck —
every window element completely re-factored by trial division, all
identities re-derived from the fresh factorizations; (C) the witness cover
verified by exact big-integer product division ∏B mod ∏A = 0.

**§D THE SWEEP:** n = 8..2000, structural certificate per n:
**1993/1993 certified rows, 0 failures.** GREEN.

**Final marker: BATTERY708ALLN_ALL_GREEN** (49.2s).

---

## §5 HONEST SCOPE + FOLLOW-UPS

CERTIFIED, COMPLETE, UNCONDITIONAL (this round):
- **g(n) >= n+1 for every n ∈ [3, 2000]** — n = 3 classical; n = 4..7 the
  banked kernel rows; n = 8..2000 the all-n obstruction family (every row the
  full structural certificate; the eleven targets dual/triple-method with
  the exact rows minB = n+1).
- The general construction + the lemmas L1–L6 hold for ALL n >= 8 and ALL
  prime pairs (p, q): the parametric obstruction is general; no window
  restrictions, no box.
- The periodic-law re-verification of the three banked families (§B).

HONESTLY OPEN (named follow-ups, no partial dressed as the full parent ask):
- **F-ALLN-1 (the tuning lemma beyond the sweep).** The per-n step
  "∃ (pair, branch, r, c) with 2-gap >= 1" is decidable by finite search and
  was executed with ZERO failures for n ∈ [8, 2000]; a closed-form proof for
  all n (or a sweep to larger horizons) is the named residue for the
  general-n claim beyond 2000.
- **F-ALLN-2 (the upper bound).** g(n) <= n+1 for all n (the conjectural
  law g(n) = n+1, n >= 3) remains open in general — this round contributes
  only lower bounds (and the exact rows at the targets).
- **F-ALLN-3.** The Lean minting of L1–L6 and the all-n theorem (the
  reduction-lemma route of G5_COMPLETE_PROOF.md §4.5 is the template).
- **F-ALLN-4.** CI submission of the all-n battery row (NO-OOM law; CI is
  the runner of record).

Parent-ask integrity: the parent's full ask (the exact value of g(n) for all
n) is NOT claimed; what is delivered is the ladder law's unconditional
lower bound for every n ∈ [3, 2000] with the general parametric obstruction
family and its forcing lemmas — stated as exactly that, no more.
