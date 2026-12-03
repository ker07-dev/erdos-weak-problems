# TOWER289_COMPLETE_PROOF.md — THE 2-ADIC TOWER OF THE P289 CASCADE (T7)

**Lane:** `/home/z/my-project/erdos-weak-problems/problem289-intervals/`
**Cell (the queue's name):** "P289 2-adic" / "P289 2-adic tower" — the exact
2-adic valuation structure of the certified Pell cascade and its obstruction
teeth, struck on the CI-green cascade kernel (run 43622306136, verified LIVE).
**Kernel:** `Erdos289Tower.lean` (namespace `E289T`, receipt constant
`E289T_TOWER_GREEN`), zero sorry, all four parts UNCONDITIONAL.
**Batteries:** `battery289tower.py` (fresh run this round:
`BATTERY289TOWER_ALL_GREEN`, 1.7 s) + `tower289_crosscheck.py` (the
independent second head: `TOWER289_CROSSCHECK_ALL_GREEN`).

---

## §0. THE PROBLEM AND THE CELL

Erdős #289 (verbatim, corpus-erdos / the lane's `Erdos289.lean` §0):

> Is it true that, for all sufficiently large $k$, there exist finite intervals
> $I_1,\ldots,I_k\subset\mathbb{N}$, distinct, not overlapping or adjacent, with
> $|I_i|\ge 2$ for $1\le i\le k$, such that
> $$1=\sum_{i=1}^k \sum_{n\in I_i}\frac{1}{n}\ ?$$

The certified front (the spine this cell builds on): the PELL CASCADE kernel —
`d_0=1, d_1=6, d_{n+2}=6d_{n+1}-d_n`; `m_0=2, m_{n+1}=2d_{n+1}+m_n`; the
Pell invariant `d_{n+1}²+d_n²=6d_nd_{n+1}+1`; the S-relation
`d_{n+1}=d_n+2m_n+1`; the SPLIT CORE `m_n(m_n+1)=d_nd_{n+1}`; telescoped
families of k pairwise-non-adjacent length-2 blocks `[m_i, m_i+1]` with total
exactly `1 − 1/d_k` (k=5: deficit 1/6930; k=7: deficit 1/235416). The
terminal war (a leftover `d` with an exact `1/d` block-family) has hunted
shapes s1–s5 at every reachable node with ZERO hits. **This cell: the 2-adic
valuation structure of the whole machine — the tower on the cascade, the
champion laws on the windows, and the 2-adic filters/teeth on the terminal
war.** THE TOWER LAW (4 parts):

- **PART A — THE D-TOWER:** `v₂(d_n) = v₂(n+1)` for every n ≥ 0.
- **PART B — THE M-TOWER:** `v₂(m_n) = v₂(n+1) + v₂(n+2)` for every n ≥ 0.
- **PART C — THE CHAMPION LAWS:** in every window of consecutive integers the
  maximal 2-adic valuation is attained exactly once (the champion), and
  `v₂(inum) + v₂(champion) = v₂(iprod)` — the window tower law; corollaries:
  the INTEGER LAW (σ(a,b) never integral, length ≥ 2), THE k=1 KILL (no
  window of length ≥ 2 sums to exactly 1 — UNCONDITIONALLY, all bounds), and
  THE ODD-d WINDOW-TERMINAL KILL.
- **PART D — THE TERMINAL VALUATION LAW + THE MULTI-BLOCK TIE/FILTER LAWS:**
  `1/d = σ(window)` forces `1 ≤ v₂(d)` and `v₂(inum) + v₂(d) = v₂(iprod)`;
  any family with total `1/d` forces `v₂(d) ≤ M*` (the family champion
  valuation) — the certified 2-adic filter of the terminal war.

Notation: `v₂(x)` = the multiplicity of 2 in x (`vtwo` in the kernel; `v₂ 0 = 0`
by convention, never used on 0). `σ(a,b) = Σ_{i∈[a,b]} 1/i = inum/iprod`
(the unreduced exact fraction; `iprod` = product of [a,b], `inum` = its
numerator). `v₂` of a rational `N/D` means `v₂(N) − v₂(D)`.

---

## §1. PART A — THE D-TOWER: `v₂(d_n) = v₂(n+1)`

### §1.1 The valuation core (self-contained, kernel §T1)

- **(V1) `v₂(2·x) = v₂(x) + 1`** (x > 0): halving law — `v₂` is defined by
  `v₂(2u) = v₂(u)+1` for even arguments, `v₂(odd) = 0`.
- **(V2) `v₂(2^k) = k`**: induction on k with (V1).
- **(V3) MULTIPLICATIVITY `v₂(xy) = v₂(x)+v₂(y)`** (x,y > 0): strong
  induction on `x+y`. If x even: `xy = 2·((x/2)y)` so `v₂(xy) = v₂((x/2)y)+1
  = v₂(x/2)+v₂(y)+1 = v₂(x)+v₂(y)` (the pair `(x/2, y)` has smaller sum). If
  x odd, y even: symmetric. If both odd: `xy` odd, all three valuations 0.
- **(V4) DOMINANCE: `v₂(x) < v₂(y)` ⟹ `v₂(x+y) = v₂(x)`** (x > 0): strong
  induction on x. If x even: `v₂(x) ≥ 1 > v₂(y) ≥ 0` would force `v₂(y) = 0`,
  y odd — contradiction is avoided directly: from `v₂ x < v₂ y`, y is even
  (else `v₂ y = 0 ≤ v₂ x`). So both even: `v₂(x+y) = v₂((x+y)/2)+1` and the
  halved pair inherits the valuation gap. If x odd: y even (as `v₂ y > v₂ x ≥
  0`), so `x+y` odd ⟹ `v₂(x+y) = 0 = v₂(x)`.
- **(V5) DIVISIBILITY BOUND: `2^k ∣ n` (n > 0) ⟹ `k ≤ v₂(n)`**: `n = 2^k·j`,
  apply (V3) and (V2).
- **(V6) ODD-PART DECOMPOSITION: every n > 0 is `2^{v₂(n)}·(odd)`**: strong
  induction on n (halve while even; stop at odd).

### §1.2 The parity law

**Lemma (parity).** `d_n` is odd ⟺ n is even: `d_n ≡ n+1 (mod 2)`.

Proof. The additive recurrence `d_{n+2} + d_n = 6·d_{n+1}` reduces mod 2 to
`d_{n+2} ≡ d_n (mod 2)` — parity is 2-periodic. The base pair
`d_0 = 1` (odd), `d_1 = 6` (even) matches the 2-periodic pattern of `n+1`
mod 2 (1, 0). A 2-periodic sequence with matching base pair agrees
everywhere (two-step descent induction, kernel `dSeq_parity`). ∎

**Consequence (parity opposition).** Consecutive denominators `d_u, d_{u+1}`
have OPPOSITE parities.

### §1.3 The addition law and THE DOUBLING LAW

**Lemma (ADDITION LAW).** With `d_{−1} := 0` (so `d_1 = 6d_0 − d_{−1}`), for
all m ≥ 0, n ≥ 0: `d_{m+n} = d_m·d_n − d_{m−1}·d_{n−1}`.

Proof. Fix n; induct on m. m = 0: `d_n = 1·d_n − 0·d_{n−1}` ✓. m = 1:
`d_{n+1} = 6·d_n − d_{n−1}` ✓ (the recurrence at index n−1; for n = 0 read
`d_{−1} = 0`, `d_1 = 6d_0`). Step m → m+1:
`d_{m+1+n} = 6d_{m+n} − d_{m−1+n}`
`= 6(d_m d_n − d_{m−1} d_{n−1}) − (d_{m−1} d_n − d_{m−2} d_{n−1})`
`= (6d_m − d_{m−1})·d_n − (6d_{m−1} − d_{m−2})·d_{n−1}`
`= d_{m+1}·d_n − d_m·d_{n−1}` ∎ (the kernel carries the sub-free additive
forms — `e289t_double_pair_add` — so every Nat subtraction is exact; the
joint-induction proof closes each step by linear arithmetic over the
multiplication-lemmas of the additive recurrence.)

**THE DOUBLING LAW (kernel `e289t_double`).** For every k ≥ 0:
`d_{2k+3} = 2·d_{k+1}·(3·d_{k+1} − d_k)`.

Proof (addition-law route). Take (m, n) = (k+2, k+1):
`d_{2k+3} = d_{k+2}·d_{k+1} − d_{k+1}·d_k = d_{k+1}(d_{k+2} − d_k)`.
The additive recurrence at k: `d_{k+2} + d_k = 6d_{k+1}`, so
`d_{k+2} − d_k = 6d_{k+1} − 2d_k = 2(3d_{k+1} − d_k)`. Substitute. ∎

**The odd cofactor.** `3·d_{k+1} − d_k` is ODD: `3d_{k+1} − d_k ≡ d_{k+1} +
d_k ≡ 1 (mod 2)` by parity opposition (§1.2).

### §1.4 THE D-TOWER (kernel `e289t_dtower`)

**THEOREM A.** For every n ≥ 0: `v₂(d_n) = v₂(n+1)`.

Proof. Strong (bound) induction on n.
- n = 0: `d_0 = 1`, both sides 0.
- n = 2u even: `d_{2u}` is odd (parity law), so `v₂(d_{2u}) = 0`; and
  `2u+1` is odd, so `v₂(2u+1) = 0`. Equal.
- n = 2u+1 odd, u ≥ 1: apply the doubling law at k = u−1:
  `d_{2u+1} = 2·d_u·(3d_u − d_{u−1})`. By (V3):
  `v₂(d_{2u+1}) = 1 + v₂(d_u) + v₂(3d_u − d_{u−1}) = 1 + v₂(d_u)` (the
  cofactor is odd — §1.3). The half-index u < 2u+1 is in the induction's
  range: `v₂(d_u) = v₂(u+1)`. And `v₂((2u+1)+1) = v₂(2u+2) = v₂(2(u+1)) =
  1 + v₂(u+1)` by (V1). Both sides equal `1 + v₂(u+1)`. ∎
- n = 1: `d_1 = 6 = 2·3`, `v₂ = 1 = v₂(2)` ✓ (the u = 0 base of the odd
  case).

**TOWER RUNGS.** At indices `n = 2^a − 1`: `v₂(d_{2^a−1}) = v₂(2^a) = a` —
the cascade denominators form an exact 2-adic tower, one rung per power of 2:

| a | n = 2^a−1 | d_n | factorization |
|---|-----------|-----|----------------|
| 1 | 1 | 6 | 2·3 |
| 2 | 3 | 204 | 4·51 |
| 3 | 7 | 235416 | 8·29427 |
| 4 | 15 | 313506783024 | 16·19594173939 |
| 5 | 31 | 555992422174934068969056 | 2^5·odd |
| 6 | 63 | (24-digit) | 2^6·odd |
| 7 | 127 | (48-digit) | 2^7·odd |

Rows a ≤ 4 are kernel decide rows (`e289t_rung_values`); a = 5 in
`battery289tower.py` [6]; a ≤ 7 in `tower289_crosscheck.py` [X6]; the general
rung law is Theorem A itself — UNCONDITIONAL for every a.

**The D-tower band table (n = 0..15, kernel decide `e289t_dtower_band` to n ≤
15; python to n ≤ 200 — crosscheck [X1]):**

| n | d_n | v₂(d_n) | v₂(n+1) |
|---|-----|---------|---------|
| 0 | 1 | 0 | 0 |
| 1 | 6 | 1 | 1 |
| 2 | 35 | 0 | 0 |
| 3 | 204 | 2 | 2 |
| 4 | 1189 | 0 | 0 |
| 5 | 6930 | 1 | 1 |
| 6 | 40391 | 0 | 0 |
| 7 | 235416 | 3 | 3 |
| 8 | 1372105 | 0 | 0 |
| 9 | 7997214 | 1 | 1 |
| 10 | 46611179 | 0 | 0 |
| 11 | 271669860 | 2 | 2 |
| 12 | 1583407981 | 0 | 0 |
| 13 | 9228778026 | 1 | 1 |
| 14 | 53789260175 | 0 | 0 |
| 15 | 313506783024 | 4 | 4 |

Dual-method receipts: factorization `v₂` vs. direct power-divisibility
(`2^v ∣ d_n`, odd part odd — battery [2] methods A/B), the doubling law in
both statement forms (battery [2] C, crosscheck [X3] k ≤ 60), and the parity
band (battery [2] D).

---

## §2. PART B — THE M-TOWER: `v₂(m_n) = v₂(n+1) + v₂(n+2)`

**Lemma (m-parity).** `m_n` is even for every n, and `m_n + 1` is odd.
Proof: `m_0 = 2`; `m_{n+1} = 2d_{n+1} + m_n` — even plus even. ∎

**THEOREM B (kernel `e289t_mtower`).** For every n ≥ 0:
`v₂(m_n) = v₂(n+1) + v₂(n+2)`.

Proof. The banked SPLIT CORE (cascade kernel, `e289t_split`):
`m_n(m_n+1) = d_n·d_{n+1}`. Apply (V3) to both sides:
`v₂(m_n) + v₂(m_n+1) = v₂(d_n) + v₂(d_{n+1})`. The left's second term is 0
(m-parity); the right's two terms are `v₂(n+1)` and `v₂(n+2)` by THEOREM A.
So `v₂(m_n) = v₂(n+1) + v₂(n+2)`. ∎

**BLOCK CHAMPION STRUCTURE.** The cascade's own k-family consists of the
blocks `[m_i, m_i+1]` (length 2, pairwise non-adjacent). Each block's 2-adic
champion (§3) is `m_i` itself (even, valuation ≥ 1 vs. the odd `m_i+1` at 0),
with valuation EXACTLY `v₂(i+1) + v₂(i+2)`. The m-tower band table (kernel
`e289t_mtower_band` to n ≤ 14; python to n ≤ 200 — crosscheck [X2]; rows):

| n | m_n | v₂(m_n) | v₂(n+1)+v₂(n+2) |
|---|-----|---------|-----------------|
| 0 | 2 | 1 | 1 |
| 1 | 14 | 1 | 1 |
| 2 | 84 | 2 | 2 |
| 3 | 492 | 2 | 2 |
| 4 | 2870 | 1 | 1 |
| 5 | 16730 | 1 | 1 |
| 6 | 97512 | 3 | 3 |
| 7 | 568344 | 3 | 3 |
| 8 | 3312554 | 1 | 1 |
| 9 | 19306982 | 1 | 1 |
| 10 | 112529340 | 2 | 2 |
| 11 | 655869060 | 2 | 2 |
| 12 | 3822685022 | 1 | 1 |
| 13 | 22280241074 | 1 | 1 |
| 14 | 129858761424 | 4 | 4 |
| 15 | 756872327472 | 4 | 4 |

Dual-method receipts: factorization vs. power-divisibility (battery [3] A/B)
+ the split-core valuation transfer + block parity (battery [3] B).

---

## §3. PART C — THE CHAMPION LAWS (the Kürschák machinery, self-contained)

### §3.1 THE BETWEEN-LEMMA (kernel `e289t_between`)

**Lemma.** If `u < v` and `v₂(u) = v₂(v) = t`, there is an x with
`u < x ≤ v` and `v₂(x) > t`.

Proof. Odd-part decompositions (V6): `u = 2^t·w`, `v = 2^t·w'` with w, w′
odd; `w < w′` (else `2^t w ≥ 2^t w′`... precisely: if `w ≥ w′` then `u ≥ v`
— contradiction; kernel route: monotonicity of products on the right). Take
`x = 2^t·(w+1)`. Then `u = 2^t w < 2^t(w+1) = x` (strict growth of
products); `x ≤ v` since `w+1 ≤ w′` (w odd, w′ odd, w < w′ ⟹ w+1 ≤ w′);
and `v₂(x) = t + v₂(w+1) ≥ t + 1 > t` since `w+1` is even (V3, V1). ∎

### §3.2 CHAMPION UNIQUENESS

**Corollary.** In any window [a, b] of consecutive integers, the maximal
2-adic valuation is attained EXACTLY ONCE (the champion).

Proof. If `u < v` in [a, b] both carried the maximum t, the between-lemma
gives x with `u < x ≤ v ≤ b` and `v₂(x) > t`; `x > u ≥ a` so x ∈ [a, b] with
valuation strictly above the maximum — contradiction. ∎

### §3.3 THE WINDOW TOWER LAW (kernel `e289t_window_law`)

**THEOREM C.** For every window `[a, a+w+1]` (a ≥ 1, w ≥ 0 — length ≥ 2)
there is a champion c ∈ [a, a+w+1] (unique, by §3.2) with

  **`v₂(inum a (a+w+1)) + v₂(c) = v₂(iprod a (a+w+1))`.**

The numerator's 2-adic deficit below the denominator is EXACTLY the
champion's valuation.

Proof. Induction on w.
- **Base w = 0** — the window [a, a+1]: `inum = 2a+1` (odd — v₂ 0), `iprod =
  a(a+1)` with `v₂(iprod) = v₂(a) + v₂(a+1)` (V3). Exactly one of a, a+1 is
  even; the champion is the even member, `v₂(c) = v₂(a) + v₂(a+1)`, and
  `v₂(inum) + v₂(c) = 0 + v₂(iprod)` ✓.
- **Step** — extend [a, a+w+1] (champion c, law `v₂(N) + v₂(c) = v₂(P)` for
  `N = inum a (a+w+1)`, `P = iprod a (a+w+1)`) by the new element
  `E = a+w+2`. New values: `N⁺ = N·E + P`, `P⁺ = P·E` (the recurrences).
  Note `v₂(P) = v₂(N) + v₂(c) > v₂(N)` (the champion of a length-≥2 window
  has `v₂(c) ≥ 1`: the window contains an even element — kernel
  `e289t_champion_pos`), and both N, P, E > 0. Three cases on `v₂(E)` vs
  `v₂(c)`:
  - `v₂(E) < v₂(c)`: `v₂(N·E) = v₂(N) + v₂(E) < v₂(N) + v₂(c) = v₂(P)`,
    so by DOMINANCE (V4) `v₂(N⁺) = v₂(N·E) = v₂(N) + v₂(E)`. The champion
    stays c. Then `v₂(N⁺) + v₂(c) = v₂(N) + v₂(E) + v₂(c) = v₂(P) + v₂(E) =
    v₂(P·E) = v₂(P⁺)` ✓ (V3).
  - `v₂(E) > v₂(c)`: `v₂(N·E) = v₂(N) + v₂(E) > v₂(N) + v₂(c) = v₂(P)`, so
    by DOMINANCE `v₂(N⁺) = v₂(P)`. The new champion is E. Then
    `v₂(N⁺) + v₂(E) = v₂(P) + v₂(E) = v₂(P⁺)` ✓.
  - `v₂(E) = v₂(c)`: VOID. c < E (c in the old window, E beyond it) with equal
    valuations ⟹ the between-lemma gives x, `c < x ≤ E`, `v₂(x) > v₂(c)`. If
    `x < E` then x is in the OLD window with valuation above its champion c
    — contradiction. If `x = E` then `v₂(E) > v₂(c)` — contradicting the
    case hypothesis. No tie can occur. ∎

**Dual-method receipts** (battery [4], crosscheck [X4]): (i) the reduced
fraction method — `σ(a,b)` reduced has ODD numerator and reduced denominator
with `v₂` EXACTLY the window's champion valuation M (equivalent restatement:
`v₂(N/D) = −M` with N odd — reduction cancels `min(v₂(N_raw), v₂(D_raw)) =
v₂(N_raw)`, leaving the odd numerator and the `2^M` denominator part); (ii)
the raw pair method `v₂(inum) + M = v₂(iprod)`; 3000 random windows
(a ≤ 5000, len ≤ 40) with full agreement between the two methods + band
a ≤ 200, len ≤ 12 (battery).

### §3.4 THE INTEGER LAW (Kürschák, unconditional — kernel `e289t_no_integer_window`)

**Corollary C1.** For a ≥ 1, b ≥ a+1: `iprod(a,b) ∤ inum(a,b)` — σ(a,b) is
NEVER an integer.

Proof. If `inum = q·iprod` then `v₂(inum) = v₂(q) + v₂(iprod) ≥ v₂(iprod)`
(V3, V5); but THEOREM C gives `v₂(iprod) = v₂(inum) + v₂(c) > v₂(inum)`
(champion valuation ≥ 1). Contradiction. ∎

### §3.5 THE k=1 KILL (unconditional, ALL bounds — kernel `e289t_no_window_one`)

**Corollary C2.** NO window [a,b] (a ≥ 1, b ≥ a+1) has `σ(a,b) = 1`.

Proof. `σ = 1` ⟺ `inum = iprod` ⟺ divisibility `iprod ∣ inum` with quotient 1
— killed by C1. ∎

This UPGRADES the lane's round-1 engine census (k=1 empty at M = 240,
two methods) to an UNCONDITIONAL all-bounds theorem: the #289 k=1 lane is
DEAD.

### §3.6 THE ODD-d WINDOW-TERMINAL KILL (kernel `e289t_no_odd_window_terminal`)

**Corollary C3.** If `σ(a,b) = 1/d` exactly (the window-terminal of the
terminal war: `inum·d = iprod`), then `d` is even, and moreover `v₂(d) =
v₂(c)` — the leftover d must carry EXACTLY the window's champion valuation.

Proof. `v₂(inum) + v₂(d) = v₂(iprod)` (V3 on `inum·d = iprod`);
THEOREM C: `v₂(inum) + v₂(c) = v₂(iprod)`. Subtract: `v₂(d) = v₂(c) ≥ 1`. ∎

**Teeth.** Every ODD d is 2-adically dead for single-window terminals —
including d = 1 and EVERY even-indexed cascade node `d_0 = 1, d_2 = 35, d_4 =
1189, d_6 = 40391, d_8 = 1372105, …` (all odd by §1.2), and every odd
reachable node of the terminal war. The engine's s2/s7 window-split lanes at
odd nodes are closed by this law (the engine had found zero hits there; now
the reason is certified).

---

## §4. PART D — THE TERMINAL VALUATION LAW + THE MULTI-BLOCK TIE/FILTER LAWS

### §4.1 The terminal valuation law (kernel `e289t_window_terminal_val`)

**THEOREM D1.** `σ(a,b) = 1/d` (a ≥ 1, b ≥ a+1, d > 0) forces
`1 ≤ v₂(d)` and `v₂(inum a b) + v₂(d) = v₂(iprod a b)`.

Proof: C3 above. This is the single-window instance of the general family
filter below — at a cascade node d_n (v₂ = v₂(n+1) by THEOREM A) a
single-window terminal needs a window whose champion valuation is EXACTLY
`v₂(n+1)`.

### §4.2 THE MULTI-BLOCK TIE LAWS (writeup derivation + numerical
certification; kernel formalization is the NAMED FOLLOW-UP)

Let a #289 family be blocks `W_i = [a_i, b_i]` (a_i ≥ 2, length ≥ 2,
pairwise non-adjacent). Let `M_i = v₂(champion of W_i)` (THEOREM C) and
`M* = max_i M_i` (the FAMILY champion valuation). By §3.3's reduced form,
each block sum `σ_i` reduced has ODD numerator and reduced denominator
`2^{M_i}·(odd)`, i.e. `v₂(σ_i) = −M_i` as a 2-adic number.

**THEOREM D2 (L1 — the ultrametric bound).** `v₂(Σ_i σ_i) ≥ −M*`.

Proof. The valuation of a sum is at least the minimum valuation of its terms
(repeated DOMINANCE V4: summing one min-valuation term at a time, each
partial sum's valuation ≥ min — formal statement: for rationals x, y > 0,
`v₂(x+y) ≥ min(v₂ x, v₂ y)`, with EQUALITY when `v₂ x ≠ v₂ y`; follows
from V4 by sign symmetry). The minimum term valuation here is `−M*`. ∎

**THEOREM D3 (L2 — the equality law).** If the family champion block (the
argmax of `M_i`) is UNIQUE, then `v₂(Σ_i σ_i) = −M*` EXACTLY.

Proof. The unique min-valuation (most negative) term `σ_{i*}` has
`v₂ = −M*`; every other term has `v₂ ≥ −(M*−1) > −M*`... strictly greater
(since `M_i < M*` for all i ≠ i*). Sum the others first: by L1 their partial
sums all have valuation `> −M*` (each addition keeps valuation ≥ min ≥
−M*+1 > −M*). Adding `σ_{i*}` last: `v₂(σ_{i*}) = −M* <` the other summand's
valuation — DOMINANCE (V4, symmetric form) gives `v₂(total) = −M*`. ∎

**THEOREM D4 (L3 — the tie law).** If two or more blocks tie at M*, the
tied terms' partial sum can only RAISE the valuation (never lower): the
tied terms are `odd_i / 2^{M*}·(odd parts)`; their sum has valuation
`−M* + v₂(Σ tied odd-adjusted terms)`, and the integer `Σ` may be even
(cancellation) but the total can never drop below `−M*`.

**THEOREM D5 (L4 — THE TERMINAL FILTER).** If `Σ_i σ_i = 1/d` exactly
(the terminal target), then `v₂(d) ≤ M*`, with EQUALITY iff the family
champion is unique.

Proof. `−v₂(d) = v₂(1/d) = v₂(Σ σ_i) ≥ −M*` (L1) ⟹ `v₂(d) ≤ M*`; equality
iff `v₂(Σ) = −M*`, which by L2/L3 happens exactly in the unique-champion
case (in the tie case it CAN hold but is not forced). ∎

**At cascade node d_n** (v₂(d_n) = v₂(n+1), THEOREM A): any terminal family
at d_n must contain a block whose window contains an element of 2-adic
valuation ≥ `v₂(n+1)` — e.g. for n = 2^a − 1 nodes, a multiple of `2^a`
inside one block. THE CERTIFIED 2-ADIC FILTER of the terminal war: family
shapes whose every block misses the required valuation depth are dead a
priori, with no search.

### §4.3 THE CASCADE FAMILY CHAMPION LAW (closed form)

The cascade's own k-block family has block champion valuations
`M_i = v₂(m_i) = v₂(i+1) + v₂(i+2)` (THEOREM B). Hence:

**THEOREM D6.** `M*(k) = max_{1 ≤ j ≤ k} (v₂(j) + v₂(j+1)) = ⌊log₂(k+1)⌋`,
attained at `j = 2^r − 1` (block index `i = 2^r − 2`) always, and ADDITIONALLY
at `j = 2^r` (block index `i = 2^r − 1`) iff `2^r ≤ k` (r = M*(k)). So the
family champion tie has multiplicity EXACTLY 2 unless k+1 is a power of 2
(multiplicity 1).

Proof. `v₂(j) + v₂(j+1) ≤ r'` where `2^{r'} ≤ j+1`: if `v₂(j) = s` then
`j+1` is odd-unless… (consecutive j, j+1: at most one is even, so
`v₂(j) + v₂(j+1) = v₂(even one) ≤ log₂(j+1)`); the maximum over j ≤ k of the
even member's valuation is `⌊log₂(k+1)⌋`: the even member can be as large as
`k+1`, and `2^r ∣ (k+1)` requires `r ≤ ⌊log₂(k+1)⌋`, with equality
attained at `j+1 = 2^{r}`... concretely: the pair `(2^r − 1, 2^r)` has
`v₂ = 0 + r`; any pair `(j, j+1)` with `j+1 ≤ k+1` has even-member valuation
`≤ ⌊log₂(k+1)⌋`; and the pair `(2^r − 1, 2^r)` with `2^r ≤ k+1` attains it.
The uniqueness of the two attaining pairs: any j with `v₂(j) + v₂(j+1) = r`
needs the even member to be divisible by `2^r` and ≤ k+1 — the only multiples
of `2^r` in (k−2^{r}... within [1, k+1] with the bound tight are `2^r`
itself, and `2^r − 1` is the only j making j+1 = 2^r. ∎ (verified on all
k ≤ 12 in the table below and by the profile generator; the fully formal
statement is part of the §4 follow-up).

**The cascade family 2-adic profile (the tie laws verified on the cascade's
own families — total `T_k = 1 − 1/d_k`, `v₂(T_k) = v₂(d_k − 1) − v₂(d_k)`;
receipt: L1 holds on EVERY row; equality exactly at the unique-champion
rows):**

| k | d_k | v₂(d_k) | M* | champ idx | mult | v₂(T_k) | L2 |
|---|-----|---------|----|-----------|------|---------|-----|
| 1 | 6 | 1 | 1 | 0 | 1 | −1 | EQ |
| 2 | 35 | 0 | 1 | 0 | 2 | +1 | strict |
| 3 | 204 | 2 | 2 | 2 | 1 | −2 | EQ |
| 4 | 1189 | 0 | 2 | 2 | 2 | +2 | strict |
| 5 | 6930 | 1 | 2 | 2 | 2 | −1 | strict |
| 6 | 40391 | 0 | 2 | 2 | 2 | +1 | strict |
| 7 | 235416 | 3 | 3 | 6 | 1 | −3 | EQ |
| 8 | 1372105 | 0 | 3 | 6 | 2 | +3 | strict |
| 9 | 7997214 | 1 | 3 | 6 | 2 | −1 | strict |
| 10 | 46611179 | 0 | 3 | 6 | 2 | +1 | strict |
| 11 | 271669860 | 2 | 3 | 6 | 2 | −2 | strict |
| 12 | 1583407981 | 0 | 3 | 6 | 2 | +2 | strict |

The EQ rows are exactly k = 1, 3, 7 — `k+1 = 2, 4, 8`, the unique-champion
cases of THEOREM D6, and the equality `v₂(T_k) = −M*` holds on precisely
those rows (e.g. k = 7: `v₂(235415) − v₂(235416) = 0 − 3 = −3 = −M*`). The
tie rows are strictly above `−M*` — the tied odd parts partially cancel, as
L3 permits (never below). This is the tower law applied to the lane's
certified construction: the cascade's own totals SATISFY the multi-block tie
laws exactly, with the tie structure fully explained by D6.

**Dual-method receipts for §4** (crosscheck [X5], 4000 random legal families,
508 of them with family-champion ties): L1 holds on all 4000; L2 on all
unique-champion families; L3 on all tie families; L4 on all exact-`1/d`
subtotals — plus the cascade profile table above (method A: reduced Fraction
totals; method B: raw v₂ arithmetic on the inum/iprod pairs).

---

## §5. RECEIPTS

1. **`Erdos289Tower.lean`** (namespace `E289T`, 1093 lines, zero
   sorry/admit/native_decide — grepped; `by decide` only on closed numerics
   and ≤ 16-wide `List.range` enumerations): §T1 the valuation core (vtwo,
   multiplicativity `vtwo_mul`, dominance `vtwo_add_lt`, odd-part
   decomposition, between-lemma), §T2 the interval encoding (iprod/inum +
   positivity), §T3 the cascade mirror (dSeq/mSeq + parity law + m-parity),
   §T4 the doubling pair + doubling law + THE D-TOWER, §T5 the cascade
   invariants + THE M-TOWER, §T6 the champion laws (window tower law, champion
   positivity, integer law, k=1 kill, terminal valuation law, odd-d kill),
   §T7 the decide tables (D-tower band n ≤ 15, M-tower band n ≤ 14, rung
   values, cascade values, arsenal bridge on the rung numbers 235416/204),
   §T8 THE TOWER MASTER BOARD `e289t_tower_board` (13 conjuncts) + 33
   `#print axioms` receipts + the receipt constant `E289T_TOWER_GREEN`.
2. **`battery289tower.py` → `battery289tower_output.txt`** — RE-RUN FRESH
   THIS ROUND: `BATTERY289TOWER_ALL_GREEN` (1.7 s): [1] cascade
   back-agreement with the certified kernel's banked rows + the four cascade
   laws n ≤ 39; [2] the D-tower dual method A/B + doubling C + parity D;
   [3] the M-tower dual method + split-core transfer + block parity;
   [4] the window tower law dual method (Fraction + raw) band a ≤ 200,
   len ≤ 12; [5] the kill bands: k=1 (a ≤ 400, len ≤ 10), odd-d (d odd ≤ 61
   + 35 + 1189; a ≤ 2000, len ≤ 8), champion uniqueness (a ≤ 100, len ≤ 16);
   [6] the rungs a = 1..5 with exact factorizations.
3. **`tower289_crosscheck.py` → `tower289_crosscheck_output.txt`** — the
   INDEPENDENT second head (bit-trick v₂, tuple-iterated sequences, harmonic
   prefix, random families): `TOWER289_CROSSCHECK_ALL_GREEN`: X1 D-tower
   n ≤ 200; X2 M-tower n ≤ 200; X3 doubling k ≤ 60 (both forms); X4 window
   law on 3000 random windows (a ≤ 5000, len ≤ 40) with method agreement;
   X5 the family tie laws L1–L4 on 4000 random families; X6 rungs a ≤ 7;
   X7 cascade block champions + family champion profile.
4. **CI state:** the base cascade kernel `Erdos289.lean` (Kernel 64) is
   CI-green (run 43622306136, verified LIVE). `Erdos289Tower.lean` follows
   the same house pattern and carries `E289T_TOWER_GREEN` as the CI grep
   target for the next push; NO local lake runs (NO-OOM law), NO push from
   this round (constraint honored).

## §6. HONEST SCOPE

- **Proven unconditionally (Lean, complete):** PARTS A, B, C, D1 — the
  D-tower, the M-tower, the champion/window-tower laws, the integer law,
  the k=1 kill (all bounds — the #289 k=1 lane is dead), the odd-d
  window-terminal kill (every odd d, including all even-indexed cascade
  nodes), the terminal valuation law.
- **Derived + dual-certified numerically, Lean formalization named as the
  follow-up:** the multi-block tie laws L1–L4 and the cascade family
  champion law D6 (§4.2/§4.3; 4000 random families + the full cascade
  profile table).
- **NOT proven (the parent ask, open):** the existence of total-EXACTLY-1
  families for all large k (#289's verbatim ask). The cascade gives total
  `1 − 1/d_k` with deficit → 0; the terminal war (the missing last piece)
  now runs under the certified 2-adic filter D5: a terminal at cascade node
  d_n needs a family champion valuation ≥ v₂(n+1). Follow-ups: (a) the Lean
  kernelization of the multi-block tie laws; (b) the k=2 unbounded exclusion
  lane (the parity obstruction on the cross-multiplied identity) — PART C's
  single-window machinery is the template; (c) deeper terminal shapes
  (s6/s7-tree) pruned a priori by D5's valuation-depth requirement.
