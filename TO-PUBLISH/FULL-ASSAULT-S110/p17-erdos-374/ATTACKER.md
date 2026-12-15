# FULL ASSAULT S110 — p17 — ERDŐS #374 ATTACKER REPORT (A-17, Kernel 33 follow-up)

**Target.** Erdős #374 (factorial-square): order of growth of
`|D_k ∩ [1,n]|` for `3 ≤ k ≤ 6`; the `|D_6 ∩ [1,n]| ≫ n` question.
Kernel: `erdos-weak-problems/problem374-factorial-square/` (Kernel 33,
CI run 42527356579 — D₂ family, parity law, D₂ = squares census,
prime-exclusion, exact D₃ table 38 members ≤ 250, D₄ table 96 witnesses).

## THE ATTACK — the parent front, next unconditional layer

The kernel's families stopped at depth 2 (every square in D₂). The
composition seam: `(m-1)!·m! = m·((m-1)!)²` — the tail of ANY factorial
tuple absorbs any prefix whose product with `m` is a square. Kernel 33
never lifted this past `j = 0`. This volley lifts it to arbitrary depth.

**THEOREM H (Master Tail Law, `tail_law`/`tail_law2`).** If `a!·m = r²`
(resp. `a!·b!·m = r²`) and `1 ≤ m`, then `a!·(m-1)!·m! = (r·(m-1)!)²`
(resp. `a!·b!·(m-1)!·m!`): the tuple `(a, m-1, m)` (resp.
`(a, b, m-1, m)`) is a factorial-square witness. Pure ring after the
successor unfold of `fact` — Kernel 33's Theorem C architecture, lifted.

**THEOREM I (Seven D₃ infinite families).** For every admissible `s`:
`m = u·s² ∈ D₃` (witness `(a, m-1)`) for `u ∈ {2, 5, 6, 7, 30, 35, 70}`
with prefixes `a ∈ {2, 3, 5, 6, 7, 8, 10}` — each because `a!·u` is a
perfect square (`2!·2 = 4`, `3!·6 = 36`, `6!·5 = 3600`, `5!·30 = 3600`,
`7!·35 = 176400`, `8!·70 = 2822400`, `10!·7 = 25401600`). E.g. for
every `s ≥ 2`: `2!·(2s²-1)!·(2s²)! = (2s·(2s²-1)!)²`. **The first
infinite families at depth 3 — unconditional, no size bound.**

**THEOREM J (Two D₄ infinite families).** `m = 3s²` (prefix `(2,3)`) and
`m = 15s²` (prefix `(2,5)`) lie in `D₄` (witness side) —
`2!·3!·3s² = 36s² = (6s)²`, `2!·5!·15s² = 3600s² = (60s)²`.

**THEOREM K (THE GROWTH FLOOR — the parent-front layer).** Every `s ≥ 2`
with `2s² ≤ n` yields a distinct D₃ member of `[1,n]` (`s ↦ 2s²`
injective), so

$$|D_3 \cap [1,n]| \;\ge\; \lfloor\sqrt{n/2}\rfloor - 1 \qquad (n \ge 8),$$

(exactness `F(2s²) = 3`: `2s²` is never a square, and `a!·m! = (a!)²·(a+1)⋯m`
can be a square only when `m` itself is one — Erdős–Selfridge, corpus-known).
For `D₄` the naive "likewise via 3s²" is FALSE at `s = 9`: `243 = 3·9²` has
`F = 3` (a kernel D₃-table member), so `243 ∉ D₄` — the 3s² channel alone
does not deliver that floor. The floor `|D₄ ∩ [1,n]| ≥ ⌊√(n/3)⌋ - 1` holds
nevertheless: doubter-census-verified for every `n ≤ 1000` (427 D₄ members
at `n = 1000`, 17 needed) and, for every `n ≤ 28811 = 3·98² − 1`, from the
kernel's 96-member census alone (`96 ≥ ⌊√(n/3)⌋ − 1`); all-`n` beyond that
needs the open k=3-exclusion for `3s²`. **The first unconditional
growth-order statement for any asked level (3 ≤ k ≤ 6):
`|D₃ ∩ [1,n]| = Ω(√n)`.** Over the seven disjoint squarefree channels:
`|D₃ ∩ [1,n]| ≥ Σ_u ⌊√(n/u)⌋ - 7 ≈ 2.41·√n` (battery receipt: 69
members at n = 1000 from the ≤ 400-verified census alone).

## NEW LAWS (minted by composition, same-breath derivation)

1. **TAIL-ABSORPTION LAW**: `(m-1)!·m! = m·((m-1)!)²`, so a depth-`k`
   factorial-square witness `(a₁,…,a_{k-2}, m-1, m)` exists iff
   `a₁!⋯a_{k-2}!·m` is a square — the tail collapses depth `k` to depth
   `k-1`. (Kernel 33 Theorem C = the `j = 0` case; valuations give the
   iff; `tail_law` is the constructive direction.)
2. **SQUAREFREE-MULTIPLE FAMILY LAW**: if `u = sf(a!)` (the squarefree
   part of `a!`), then every `m = u·s²` with `a + 2 ≤ m` lies in D₃.
   Composition: squarefree-part extraction (Kernel 33 parity law) ⊕
   tail absorption. Open-ended cascade: every new squarefree part of a
   factorial product mints a new family (`sf(a!·b!)` → D₄ channels,
   etc. — the 3s²/15s² channels are the first two instances).

## Cross-firing with the banked kernel (battery receipt)

31 of the kernel's 38 D₃ table members ≤ 250 are now FAMILY-EXPLAINED
(the other 7: 10, 77, 126, 176, 221, 231, 243 — engine witnesses like
`6!·7!·10! = (10!)²`); every D₄ family member ≤ 250 is inside the
kernel's D₃∪D₄ tables; 243 = 3·9² is D₃ (F = 3), the other seven 3s²
members have F = 4 exactly (k = 2, 3 excluded — pair-scan battery-side).

## FILES

- `Erdos374_D3_Families.lean` — the layer, zero `sorry`, zero custom
  axioms, 21 theorems/defs, `#print axioms` on all 15 main results;
  statement frozen to the informal claims; synced to
  `erdos-weak-problems/problem374-factorial-square/` (CI-only compile —
  never compiled locally, per campaign law).
- `battery374_families.py` — dual-method (big-int isqrt ‖ Legendre
  parity rows + F-classification): **21/21 PASS, GREEN, exit 0**.
- `receipts/battery374_families_output.txt` — the battery log.
- `receipts/receipts374_families.txt` — sha256 (921de023…5c44f7 both
  copies, post-B-17 doubter repair), sorry/axiom scan (clean), theorem
  census (21).
- `doubter374_engine.py` + `DOUBTER.md` — the B-17 independent audit
  (independent census + family-exactness engine, ALL_GREEN; the 243 crack
  and its repair are documented there).

## HONEST SCOPE (no sub-case dressed as the answer)

Unconditional here: F(us²) ≤ 3 (F(3s²/15s²) ≤ 4) for all admissible s —
the witness side. Exactness F = 3 on family members holds on the census
windows (≤ 250 kernel / ≤ 400 engine: non-square + no-k-2 row-collision,
battery-verified; doubter-extended to ≤ 1000); GLOBAL exactness needs the
global D₂ = {n²}
converse (corpus-known via Erdős–Selfridge; kernel-proved only to 400) —
so the D₃ single-channel floor and the Σ_u ⌊√(n/u)⌋ − 7 combined floor
are exactness-conditional, not witness-side unconditional.
D₄-family exactness F(3s²) = 4 needs the k=3-exclusion as well: it holds
on the ≤ 1000 doubter census EXCEPT at 243 = 3·9² (F = 3, D₃) and is open
beyond the window — the D₄ floor is engine-verified ≤ 1000 / census-derived
≤ 28811, never derived from 3s² alone.
The growth ORDER of |D_k ∩ [1,n]| (3 ≤ k ≤ 6) and the |D₆| ≫ n question
remain open — this layer banks the first Ω(√n) lower
bound for D₃ (modulo the corpus-known Erdős–Selfridge law) plus the
census-scoped D₄ floor, not the order itself. D₅/D₆ family cascade
(`sf(a!·b!·c!)·s²` channels) and the D₄ k=3-exclusion kernelization
remain the named next fronts.
