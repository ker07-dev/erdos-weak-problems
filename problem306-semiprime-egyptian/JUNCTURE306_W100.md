# JUNCTURE306_W100 — THE JUNCTURE LAW, DRIVEN TO ITS COMPLETE VERDICT

**Erdős #306 (semiprime-Egyptian cell), round 3 (T10), the W100 juncture writeup.**
Lane: `problem306-semiprime-egyptian/`. Engines: `juncture306.py` (r2),
`strike306juncture.py` (r3). Kernel: `Erdos306Juncture.lean` (1067 lines, 214
theorems, receipt `E306J_JUNCTURE_GREEN`). Battery: `battery306juncture.py`
(6 test groups, 20 gates, marker `BATTERY306JUNCTURE_ALL_GREEN`).

---

## 0. THE PROBLEM AND THE LANE'S FIXED INTERPRETATION

The problem, verbatim as the campaign records it (erdosproblems.com/306):

> Is it true that every rational number can be expressed as the sum of
> distinct reciprocals of semiprimes?

The interpretation was fixed by the campaign at round 1 (statement integrity
is law; STATUS.md and the round-1 kernel `Erdos306.lean` carry it):
denominators `n_i = p·q` with `p < q` DISTINCT primes (`isSemiprimeD`),
denominators pairwise distinct, FINITE sums, target rationals `m/n` in
lowest terms, `0 < m/n < 1` for the sweep lane. The unit `1` and the
integers are the round-1 "not landed" front (STATUS.md).

**The certified lane state at mission open (THE_CORE row, round-012 wave):**
"critical junctures = the weak-(m,n) validity condition" — the juncture
structure identified, the cell open. Round 2 (`juncture306.py`) minted the
juncture law (J1–J3 below) and left 53 engine-open cells; round 3
(`strike306juncture.py`, this round) closed all of them. This writeup is
the complete derivation of the verdict.

---

## 1. THE JUNCTURE DEFINED

**The window architecture.** For a prime window `w`, let `P(w) = {p prime,
p ≤ w}`, `L(w) = ∏_{p ≤ w} p`, and the pair set
`D(w) = {p·q : p < q ≤ w}` — every member is a distinct-prime semiprime and
every prime factor is ≤ w. The pair-reciprocal mass of the window is

    Σ(w) = Σ_{p<q≤w} 1/(p·q).

**The weak-(m,n) validity condition.** A cell `m/n` (lowest terms) is
*weakly valid at window w* if `n | L(w)` and `m/n ≤ Σ(w)` — the necessary
conditions for a representation supported inside the window (the common
multiple must carry `n`; the mass must reach the target). Weak validity is
NOT validity: the exact question is a subset-sum at `L(w)`.

**The juncture.** THE_CELL: drive the weak-(m,n) validity condition to its
complete verdict — which cells are exactly representable, which are
impossible, and where weak validity separates from exact validity.

---

## 2. THE NECESSITY LAW — THE p-ADIC KILL (full derivation)

This direction is UNCONDITIONAL: arbitrary term counts, arbitrary lists,
Lean-proven (`no_rep_two_adic`, `no_rep_three_adic`, `no_rep_five_adic`).

### 2.1 The cross-multiplication bridge

Let `l = [x_1, …, x_k]` be any list of class members and `M` any common
multiple of the `x_i` (i.e. `x_i | M` for every `i`). Then the rational
equality `m/n = Σ 1/x_i` holds **if and only if** the integer equation

    m · M = n · Σ_i (M / x_i)                       (E_M)

holds. Derivation, both directions:
(⇒) Multiply `m/n = Σ 1/x_i` by `M`: the left side is `m·M/n`, each right
term `M/x_i` is an integer by `x_i | M`, and the sum `Σ M/x_i = m·M/n` is
therefore an integer, so `n | m·M`; with `gcd(m, n) = 1` this forces
`n | M`, and clearing `n` gives (E_M) exactly.
(⇐) Divide (E_M) by `M`: `Σ (M/x_i)/M = Σ 1/x_i = m/n`.
So a representation exists iff (E_M) holds at every (equivalently: at any
one) common multiple. The kernel states the kills at the canonical common
multiple `M_P l` defined next; the bridge is this §2.1.

### 2.2 The canonical common multiple and the strip

For a prime `P` define `stripP P x = x/P` if `P | x`, else `x`, and

    M_P l := P · lprod (map (stripP P) l),   lprod [] = 1, lprod (a::t) = a·lprod t.

`M_P l` is a common multiple of `l`: if `P | x` then `x = P·stripP P x`
and `stripP P x` is one factor of `lprod (map (stripP P) l)`, so
`x | P·lprod`; if `P ∤ x` then `stripP P x = x` divides `lprod` directly.

### 2.3 The strip lemma (why the class forces `P ∤ stripP P x`)

Let `x = p·q` with `p < q` primes and let `P` be any prime.

*Case `P ∤ x`*: `stripP P x = x`. Since `p, q ≠ P` (as `P ∤ pq`), `p mod P ≠ 0`
and `q mod P ≠ 0`, and the Euclid grid at `P` (`mul2_split` / `mul3_split`
/ `mul5_split`, the residue-grid products each closed by `decide`) gives
`x mod P ≠ 0`.

*Case `P | pq`*: by the grid, `P | p` or `P | q`; by THE PRIME-DIVISOR LAW
(`prime_eq_of_dvd_mod`: a trial-division prime divisible by `P` IS `P` —
if `p = P·k` with `2 ≤ k ≤ P` then `k` is a forbidden divisor of `p`; if
`P < k` then `P` itself is), that factor equals `P`. Since `p < q` at most
one factor is `P`, so exactly one is: `x = P·r` with `r` prime, `r ≠ P`.
Then `stripP P x = r` and `r mod P ≠ 0` (distinct primes).

Both cases: `stripP P x mod P ≠ 0` (`stripP_two` / `stripP_three` /
`stripP_five` — at `P = 2` the strip is `> 1` and odd, so
`stripP 2 x mod 2 = 1` exactly).

### 2.4 The product lemma

`lprod (map (stripP P) l) mod P ≠ 0` (`lprod_strip_two/three/five`): each
factor is `mod P` nonzero, and the Euclid grid at `P` closes products of
nonzero residues (induction on the list; the grid lemmas are the inductive
step, `mul_mod3_ne_zero` / `mul_mod5_ne_zero` are the packaged forms).

### 2.5 THE KILL

Assume, for contradiction, that (E_M) holds at `M = M_P l`:

    m · (P · lprod(map (stripP P) l)) = n · Σ_i (M_P l / x_i).

Set `T := lprod (map (stripP P) l)`, so `M_P l = P·T` and (§2.4) `T mod P ≠ 0`.

**Left side valuation.** `m·P·T` with `m mod P ≠ 0` and `T mod P ≠ 0`:
at `P = 2`, both odd, so `m·T` is odd (`odd_mul`) and the left side is
`2·(odd)`, i.e. `≡ 2 (mod 4)` — exactly one factor `2` (`hlhs` of
`no_rep_two_adic`). At `P = 3`: `m·T mod 3 ≠ 0` (`mul_mod3_ne_zero`), so
`3·(m·T) mod 9 ≠ 0` (`mul3_mod9_ne`: `3·s mod 9 ∈ {3, 6}` when
`s mod 3 ≠ 0`). At `P = 5`: `m·T mod 5 ≠ 0` (`mul_mod5_ne_zero`), so
`5·(m·T) mod 25 ≠ 0` (`mul5_mod25_ne`: `5·s mod 25` over the five nonzero
residue classes of `s`, all closed by `decide`). In all three cases:

    v_P(left side) = 1   (exactly one factor P).

**Right side valuation.** `n·Σ(M_P l / x_i)`: if `P² | n` then the right
side is `≡ 0 (mod P²)` — `v_P(right side) ≥ 2` (`hrhs` of the three laws:
`Nat.mul_mod` + `Nat.mod_eq_zero_of_dvd`).

One side has exactly one factor `P`, the other at least two:
contradiction. **No list — any length, any members — satisfies (E_M) when
`P² | n` and `P ∤ m`.** By §2.1, no representation exists. ∎

### 2.6 The corollary: the invalid side of the sweep window, complete

For `n ≤ 30` not squarefree, `n` is divisible by `4`, `9`, or `25` (the
squares ≤ 30 are 4, 9, 16, 25; 16 ⟹ 4, and every composite square divisor
of n ≤ 30 carries one of `2², 3², 5²`). With `gcd(m, n) = 1`:

- `4 | n` ⟹ `m` odd ⟹ the 2-adic kill applies;
- else `9 | n` ⟹ `m mod 3 ≠ 0` ⟹ the 3-adic kill applies;
- else `25 | n` ⟹ `m mod 5 ≠ 0` ⟹ the 5-adic kill applies.

The kernel's invalid board instantiates all 11 non-squarefree `n ≤ 30`
(4, 8, 9, 12, 16, 18, 20, 24, 25, 27, 28) board-by-board, every coprime
`m` per board (`invalid_n4` … `invalid_n28`, 96 kills total) — plus the 12
named seed corollaries (`quarter_kill_any`, `no_cell_3_4`, `no_cell_3_8`,
`no_cell_2_9`, `no_cell_5_12`, `no_cell_1_16`, `no_cell_1_18`,
`no_cell_1_20`, `no_cell_5_24`, `no_cell_7_25`, `no_cell_1_27`,
`no_cell_3_28`).

### 2.7 THE PARENT NO (the unconditional counterexample)

**`1/4` is not a sum of reciprocals of distinct-prime semiprimes — at any
term count, with any list.** `quarter_kill_any`: `n = 4 = 2²`, `m = 1`
odd, the 2-adic kill fires. Under the lane's fixed interpretation this is
a complete, unconditional, Lean-proven NEGATIVE answer to the verbatim
question ("is EVERY rational representable?" — NO, `1/4` is not). The
engine agrees: the round-1 `no_rep_quarter_two` seed, the round-3 window
negatives, and battery T3's exhaustive ≤ 13-window scan (all `2^15`
subsets) all return zero hits on `1/4` and `3/4`.

---

## 3. THE SUFFICIENCY STRIKE — THE (m,n) SWEEP (round-3 engine)

The valid side within the sweep window is a **certified exhaustive finite
check with explicit bounds**: every one of the 181 squarefree-`n` cells
below carries an exact witness, decide-certified in the kernel
(`valid_n*`, 181 identities), and every witness is re-verified by exact
`Fraction` arithmetic + `factorint` + distinctness (battery T1/T2/T6).

### 3.1 The subset-sum formulation

Fix a window `w` with `L = L(w)`, pairs `(d, L/d)` for `d ∈ D(w)`. A cell
`m/n` with `n | L` is representable inside the window iff some subset
`S ⊆ D(w)` satisfies `Σ_{d ∈ S} L/d = m·(L/n)` (cross-multiplication at
`L`, §2.1 — the pair set's common multiple IS `L`). Equivalently by the
complement (flip) branch: `Σ_{d ∈ D∖S} L/d = total − m·(L/n)` where
`total = Σ_{d∈D} L/d`. So the cell is representable iff the target
`T = m·(L/n)` OR the co-target `total − T` is a subset sum of the pair
values.

### 3.2 The exhaustive MITM and why a miss is a certificate

`mitm(pairs, target)`: an item with value `> target` cannot participate in
a subset summing to `target` (all values positive), so the admissible set
`adm = {v ≤ target}` carries every candidate; the meet-in-the-middle
enumerates ALL `2^|adm|` subsets of `adm` (sumsets of the two halves,
sorted join) — a hit is a witness, a miss certifies that NO subset of the
full pair set hits the target (non-admissible items cannot help). The
engine skips only when `|adm| > 46` (feasibility gate); a window is
recorded NEGATIVE for the cell only when at least one branch (direct or
flip — they are equivalent by §3.1, so a miss on either is a miss on the
cell) ran its full MITM with `|adm| ≤ 46` and found nothing. The
reconstruction step re-derives the exact subset from the sumset hit and
asserts the sum, so every returned witness is exact by construction.

### 3.2' Closure modes (the round-3 architecture)

For the 54 round-3 cells (round 2 left 53 engine-open + 4/5 confirmed from
the round-1 board):

- **(D) DIRECT**: a window hit (direct or flip) closes the cell.
- **(X) SAME-DENOMINATOR DECOMPOSITION**: `m/n = a/n + (m−a)/n`, one side
  a board witness, the other side a fresh window search over
  `pairs(w) ∖ (used denominators)` — disjointness by exclusion, the union
  verified as a full witness.
- **(G) GENERAL SPLIT**: `m/n = c + r` with `c` any board cell and `r`
  the residual (squarefree denominator, primes ≤ 47), same forbidden-set
  window search on `r`.

Every accepted witness passes `verify`: exact `Fraction` sum equality +
pairwise distinctness + `factorint` class membership, before it can enter
the board.

### 3.3 The sweep verdict

277 reduced cells `0 < m/n < 1`, `n ≤ 30`: **181 REPRESENTED (every
witness certified), 96 IMPOSSIBLE (§2.6), 0 OPEN.** Live rerun this round:
engine total 125.0 s, `STRIKE306_DONE`, rerun byte-identical to the stored
records.

---

## 4. THE WINDOW-MASS JUNCTURE — THE UNIT'S WEAK-VALIDITY FLIP

### 4.1 The mass identity (dual formulas)

`Σ(w) = Σ_{p<q≤w} 1/(pq) = (S(w)² − Q(w))/2` with `S(w) = Σ_{p≤w} 1/p`,
`Q(w) = Σ_{p≤w} 1/p²` — because `S² = Q + 2Σ_{p<q} 1/(pq)` (the square
of a sum splits into diagonal and pair terms). Battery T4 recomputes every
window total by BOTH formulas (direct pair sum at `L(w)` vs the identity
in `Fraction` arithmetic) — agreement exact at all 7 checked windows.

### 4.2 The flip (exact totals, Lean decide literals `mass_23/29/31`)

| window w | L(w) | #pairs | total Σ(w) | Σ ≥ 1 ? |
|---|---|---|---|---|
| 2 | 2 | 0 | 0 | no |
| 3 | 6 | 1 | 1 | no (1/6) |
| 5 | 30 | 3 | 10 | no |
| 7 | 210 | 6 | 101 | no |
| 11 | 2310 | 10 | 1358 | no |
| 13 | 30030 | 15 | 20581 | no |
| 17 | 510510 | 21 | 390238 | no |
| 19 | 9699690 | 28 | 8130689 | no |
| 23 | 223092870 | 36 | 201123530 | no |
| 29 | 6469693230 | 45 | 6166988769 | no (margin 302704461) |
| **31** | **200560490130** | **55** | **201097530280** | **YES (margin 537040150)** |
| 37 | 7420738134810 | 66 | 7754625545261 | yes |
| 41 | 304250263527210 | 78 | 329758834067168 | yes |
| 43 | 13082761331670030 | 91 | 14671637258193181 | yes |
| 47 | 614889782588491410 | 105 | 711027519310719868 | yes |

**The unit's weak validity flips EXACTLY at window 31**: every window ≤ 29
is mass-excluded (total < L, so no subset can sum to L — a mass bound),
window 31 is the first with total > L. The mass is strictly monotone over
the ladder (battery T4 asserts `Σ(w)` increasing 2 → 47), so the flip is a
single juncture.

### 4.3 The unit cell at the flip: weak validity ≠ exact validity

At window 31 a unit representation `1 = Σ_{d∈S} 1/d` with all prime
factors ≤ 31 is equivalent (complement branch, §3.1) to a subset of the
pair values summing to `C = total − L = 537040150`. Items with value > C
cannot be in such a complement: exactly **11 admissible complement
items**, so the full space is `2^11 = 2048` subsets. Exhaustive enumeration
(`juncture306.py:unit_cell_31`): **no subset hits C — NO unit
representation over window ≤ 31.** Dual receipt: battery T3 re-verify by
an INDEPENDENT meet-in-the-middle hash join (`2^6 × 2^5` halves over the
same 11 items) — no hit. The weak-(m,n) validity condition therefore
SEPARATES from exact validity precisely at the first weak-valid window:
mass passes, the exact subset-sum fails. THE JUNCTURE SEPARATION. The unit
cell beyond window ≤ 31 is the honest follow-up (§7 F3).

---

## 5. THE COMPLETE VERDICT — THE JUNCTURE THEOREM

**THE JUNCTURE THEOREM (the weak-(m,n) validity condition, complete at the
sweep window).** *For every reduced rational `0 < m/n < 1` with `n ≤ 30`:*

    m/n = Σ 1/n_i   (finite sum, distinct denominators, each n_i = p·q,
                     p < q distinct primes)

*holds if and only if `n` is squarefree. Equivalently: 277 = 181 + 96 + 0 —
181 cells with exact certified witnesses, 96 cells impossible at ANY term
count (the p-adic kill), zero open.*

Kernel form: `e306j_sweep_complete : e306j_valid_board ∧
e306j_invalid_board` — the valid board (18 `valid_n*` theorems covering all
181 squarefree cells; each identity decide-certified with distinctness and
35+31 semiprime certificates for every denominator) conjoined with the
invalid board (11 `invalid_n*` theorems covering all 96 non-squarefree
cells, each kill the p-adic law at arbitrary lists).

### 5.1 The per-n verdict table

| n | class | cells | verdict |
|---|---|---|---|
| 2 | squarefree | 1 | REPRESENTED (`valid_n2`) |
| 3 | squarefree | 2 | REPRESENTED (`valid_n3`) |
| 4 | 2² | 2 | IMPOSSIBLE (2-adic) |
| 5 | squarefree | 4 | REPRESENTED (`valid_n5`) |
| 6 | squarefree | 2 | REPRESENTED (`valid_n6`) |
| 7 | squarefree | 6 | REPRESENTED (`valid_n7`) |
| 8 | 2³ | 4 | IMPOSSIBLE (2-adic) |
| 9 | 3² | 6 | IMPOSSIBLE (3-adic) |
| 10 | squarefree | 4 | REPRESENTED (`valid_n10`) |
| 11 | squarefree | 10 | REPRESENTED (`valid_n11`) |
| 12 | 2²·3 | 4 | IMPOSSIBLE (2-adic) |
| 13 | squarefree | 12 | REPRESENTED (`valid_n13`) |
| 14 | squarefree | 6 | REPRESENTED (`valid_n14`) |
| 15 | squarefree | 8 | REPRESENTED (`valid_n15`) |
| 16 | 2⁴ | 8 | IMPOSSIBLE (2-adic) |
| 17 | squarefree | 16 | REPRESENTED (`valid_n17`) |
| 18 | 2·3² | 6 | IMPOSSIBLE (3-adic) |
| 19 | squarefree | 18 | REPRESENTED (`valid_n19`) |
| 20 | 2²·5 | 8 | IMPOSSIBLE (2-adic) |
| 21 | squarefree | 12 | REPRESENTED (`valid_n21`) |
| 22 | squarefree | 10 | REPRESENTED (`valid_n22`) |
| 23 | squarefree | 22 | REPRESENTED (`valid_n23`) |
| 24 | 2³·3 | 8 | IMPOSSIBLE (2-adic) |
| 25 | 5² | 20 | IMPOSSIBLE (5-adic) |
| 26 | squarefree | 12 | REPRESENTED (`valid_n26`) |
| 27 | 3³ | 18 | IMPOSSIBLE (3-adic) |
| 28 | 2²·7 | 12 | IMPOSSIBLE (2-adic) |
| 29 | squarefree | 28 | REPRESENTED (`valid_n29`) |
| 30 | squarefree | 8 | REPRESENTED (`valid_n30`) |
| **Σ** | | **277** | **181 R + 96 I + 0 open** |

Witness profile: shortest = the four atomic singletons (1/10 = 1/10,
1/14, 1/15, 1/21 — the denominator is itself in the class); longest = 47
terms (21/22, 22/23, 28/29, 29/30); largest denominator = 1147 = 31·37
(cell 18/19); all 181 term counts between 1 and 47.

### 5.2 The round-3 closure table (54 cells, the strike modes)

| cell | mode | terms | | cell | mode | terms |
|---|---|---|---|---|---|---|
| 4/5 | board (r1) | 23 | | 17/23 | direct-flip @w23 | 27 |
| 6/7 | direct-flip @w29 | 33 | | 17/29 | direct-direct @w29 | 15 |
| 9/10 | general(1/2+2/5) @w31 | 39 | | 18/19 | general(2/3+16/57) @w37 | 45 |
| 10/11 | general(1/2+9/22) @w31 | 39 | | 18/23 | direct-flip @w23 | 23 |
| 10/13 | direct-flip @w23 | 25 | | 18/29 | direct-direct @w29 | 15 |
| 11/19 | direct-direct @w19 | 11 | | 19/21 | general(1/2+17/42) @w31 | 38 |
| 11/29 | direct-direct @w29 | 8 | | 19/22 | direct-flip @w29 | 35 |
| 12/13 | general(1/2+11/26) @w31 | 37 | | 19/23 | direct-flip @w29 | 33 |
| 12/23 | direct-direct @w23 | 10 | | 19/29 | direct-direct @w29 | 15 |
| 12/29 | direct-direct @w29 | 13 | | 20/21 | general(2/3+2/7) @w37 | 46 |
| 13/14 | general(1/2+3/7) @w31 | 41 | | 20/23 | direct-flip @w29 | 32 |
| 13/15 | general(1/2+11/30) @w31 | 34 | | 20/29 | direct-direct @w29 | 19 |
| 13/17 | direct-flip @w23 | 24 | | 21/22 | general(4/5+17/110) @w37 | 47 |
| 13/23 | direct-direct @w23 | 16 | | 21/23 | general(1/2+19/46) @w31 | 38 |
| 13/29 | direct-direct @w29 | 11 | | 21/29 | direct-direct @w29 | 22 |
| 14/15 | general(2/3+4/15) @w37 | 43 | | 22/23 | general(4/5+18/115) @w37 | 47 |
| 14/19 | direct-flip @w23 | 26 | | 22/29 | direct-direct @w29 | 26 |
| 14/23 | direct-direct @w23 | 15 | | 23/26 | direct-flip @w29 | 31 |
| 14/29 | direct-direct @w29 | 9 | | 23/29 | direct-flip @w29 | 33 |
| 15/17 | direct-flip @w29 | 34 | | 23/30 | direct-flip @w23 | 22 |
| 15/19 | direct-flip @w23 | 26 | | 24/29 | direct-flip @w29 | 33 |
| 16/17 | general(1/2+15/34) @w31 | 45 | | 25/26 | general(2/3+23/78) @w37 | 46 |
| 16/19 | direct-flip @w29 | 30 | | 25/29 | direct-flip @w29 | 34 |
| 16/23 | direct-direct @w23 | 19 | | 26/29 | general(1/2+23/58) @w31 | 35 |
| 16/29 | direct-direct @w29 | 14 | | 27/29 | general(1/2+25/58) @w31 | 44 |
| 17/19 | general(1/2+15/38) @w31 | 34 | | 28/29 | general(8/11+76/319) @w37 | 47 |
| 17/21 | direct-flip @w23 | 26 | | 29/30 | general(8/11+79/330) @w37 | 47 |

(The full 181-witness table — every denominator of every witness — lives
in `juncture306_complete.json` and, decide-certified, in the kernel's
`valid_n*` boards; battery T2 re-parses and re-verifies all 181 identities
from the kernel TEXT.)

---

## 6. DUAL-METHOD RECEIPTS (all green, live this round)

1. **The necessity side is dual by construction**: the Lean p-adic laws
   (arbitrary lists, arbitrary term counts) + the python mechanism census
   (every witness: `lcm(denominators)` squarefree + reduced denominator
   squarefree, 181/181; bounded exhaustive negative scans — window ≤ 13,
   all `2^15` subsets — zero hits on non-squarefree cells).
2. **The sufficiency side is dual-engined**: engine A (greedy + backtrack
   over the global ≤ 4·10⁶ semiprime table) vs engine B (window MITM) vs
   the strike engine (three-mode closure) — battery T1 cross-agreement
   (10/19 board cells re-solved independently + 10/10 round-3 cells
   re-derived by an independent MITM re-run); all 181 stored witnesses
   verified by exact `Fraction` + `factorint` + distinctness.
3. **Kernel-text back-agreement**: 19 round-1 + 34 round-2 Lean identities
   + all 181 valid-board identities re-parsed from the kernel TEXT and
   re-verified by independent Fraction arithmetic (T2); the kernel and the
   python witness table agree cell-for-cell 181/181.
4. **Window-mass duals**: totals recomputed by two independent formulas
   (direct pair sums vs `(S²−Q)/2`), 7 windows; the Lean decide literals
   (`mass_23/29/31` + bounds) cross-checked; monotonicity + the flip at 31.
5. **The unit-cell ≤ 31 negative is dual**: full `2^11` enumeration vs
   independent MITM hash join (`2^6 × 2^5`).
6. **The kill's arithmetic core randomized**: 300 random semiprime lists ×
   {2,3,5}: the strip/product invariant (`P² ∤ M_P`) holds in all 1800
   trials; the new certificates (161 = 7·23, 253 = 11·23, 1147 = 31·37)
   confirmed.
7. **Live reruns this round**: strike engine 125.0 s, byte-identical
   verdict; battery 20.2 s, `BATTERY306JUNCTURE_ALL_GREEN (20 gates)`.

Kernel receipts: `E306J_JUNCTURE_GREEN` (`#eval`), 122 `#print axioms`
lines over the law theorems — every one of them reports only the standard
axiom set `[propext, Classical.choice, Quot.sound]` (the decide-certified
boards are axiom-free by kernel evaluation). No `sorry`, no
`native_decide`, core Lean 4 + the vendored Arsenal only, per the
NO-OOM law no local lake run.

---

## 7. HONEST SCOPE AND THE FOLLOW-UPS (labeled as follow-ups)

What is NOT claimed here:

- **F1 (follow-up, the general-P necessity).** The p-adic kill laws are
  minted at `P ∈ {2, 3, 5}`. For `n ≤ 30` this is complete (every
  non-squarefree `n` carries `2², 3²` or `5²`), and the unconditional
  counterexample `1/4` needs only `P = 2`; but the necessity direction
  "non-squarefree `n` ⟹ unrepresentable" for arbitrary `n` (e.g.
  `n = 49`) needs the law at arbitrary `P` — the strip/grid machinery
  generalizes (the residue grids grow), the minting is the follow-up.
- **F2 (follow-up, the sufficiency direction is a finite certificate).**
  The "⟸" side (squarefree `n` ⟹ representable) is certified ONLY at the
  sweep window `n ≤ 30` (explicit witnesses, decide-certified). No
  general sufficiency law is claimed. Note the mass evidence: the window
  masses grow without bound (Σ(w) ~ (log log w)²/2 per the classical
  divergence, not used here), so the honest conjecture is "squarefree ⟹
  representable" — open.
- **F3 (follow-up, the unit cell).** `1 = Σ 1/(pq)` has NO representation
  over window ≤ 31 (exhaustive, §4.3). The hunt at windows ≥ 37 (mass
  margins grow: +3.3·10¹¹ at 37) is the next cell; the round-2 STATUS
  path (MITM/LP over disjoint windows) stands.
- **F4 (follow-up, the bridge as a named kernel lemma).** §2.1's
  cross-multiplication bridge is carried here and is standard
  multiplication/division by the common multiple; the kernel states the
  kills in the M_P-form (`¬ m·M_P l = n·sumDiv l (M_P l)`). Minting the
  rational-form statement (`m/n ≠ Σ 1/x_i` as a `Prop` over the list) with
  the bridge as a named lemma is a mechanical follow-up.
- **F5 (follow-up, beyond `0 < m/n < 1`).** The parent question's full
  domain (rationals > 1, negatives) is outside the sweep lane; the parent
  NO is already unconditional via `1/4` (§2.7). Representability of
  integers/negatives under the fixed interpretation is the remaining
  descriptive front, with the trivial reductions (negatives never, since
  all terms positive; integers follow the unit cell).

**The lane state after this round:** the juncture cell is COMPLETE — the
weak-(m,n) validity condition has its exact verdict at the sweep window
(squarefree ⟺ representable, 277/277/0), the invalid side is
unconditionally killed at any term count, and the parent problem carries
an unconditional Lean-proven counterexample. Follow-ups F1–F5 are labeled
and unstarted.
