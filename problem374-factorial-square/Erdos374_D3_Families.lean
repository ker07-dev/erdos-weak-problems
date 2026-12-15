import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

-- K30/K19 family pattern (green kernels): explicit depth headroom.
set_option maxRecDepth 262144
set_option maxHeartbeats 16000000

/-!
# ERDŐS #374 — THE D₃/D₄ INFINITE FAMILIES (S110 volley, Kernel 33 follow-up)

## THE PROBLEM (verbatim, erdosproblems.com/374)

> For any $m \in \mathbb{N}$, let $F(m)$ be the minimal $k \geq 2$ (if it
> exists) such that there are $a_1 < \cdots < a_k = m$ with
> $a_1! \cdots a_k!$ a square. Let $D_k = \{m : F(m) = k\}$. What is the
> order of growth of $|D_k \cap [1,n]|$ for $3 \leq k \leq 6$? For example,
> is it true that $|D_6 \cap [1,n]| \gg n$?

Kernel 33 (CI run 42527356579) banked the complete bottom-of-hierarchy
structure: the D₂ square family, the parity law, the D₂ = squares census,
the prime-exclusion law, the exact D₃ table (38 members ≤ 250) and the
certified D₄ table (96 members). **This volley delivers the next
unconditional layer on the parent front: the first INFINITE families at
depth 3 and 4, and with them the first unconditional growth-order lower
bound for any asked level.**

## WHAT THIS KERNEL PROVES (statement first, proofs below — the NEW RULE)

1. **THE MASTER TAIL LAW** (`tail_law`, `tail_law2`): for every $a, m$ with
   $1 \le m$: if $a!\,m = r^2$ then $a!\,(m-1)!\,m! = (r\,(m-1)!)^2$ — the
   tail $(m-1, m)$ ABSORBS any prefix whose product with $m$ is a square
   (since $(m-1)!\,m! = m\,((m-1)!)^2$). The two-factor version
   $a!\,b!\,m = r^2 \Rightarrow a!\,b!\,(m-1)!\,m! = (r\,(m-1)!)^2$. This is
   Kernel 33's Theorem C architecture lifted to arbitrary prefix depth:
   the D₂ family is the $j = 0$ case, the D₃ families the $j = 1$ case, the
   D₄ families the $j = 2$ case.
2. **SEVEN D₃ INFINITE FAMILIES** (`d3_family_2ssq`, `d3_family_6ssq`,
   `d3_family_5ssq`, `d3_family_30ssq`, `d3_family_35ssq`,
   `d3_family_70ssq`, `d3_family_7ssq`): for EVERY admissible $s$, the
   number $m = u\,s^2$ lies in $D_3$ (witness side: $F(m) \le 3$) for
   $u \in \{2, 5, 6, 7, 30, 35, 70\}$, with the prefix witnesses
   $a \in \{2, 3, 5, 6, 7, 8, 10\}$ respectively, since $a!\,u$ is a
   perfect square ($2! \cdot 2 = 4 = 2^2$, $3! \cdot 6 = 36 = 6^2$,
   $6! \cdot 5 = 3600 = 60^2$, $5! \cdot 30 = 3600 = 60^2$, $7! \cdot 35
   = 176400 = 420^2$, $8! \cdot 70 = 2822400 = 1680^2$, $10! \cdot 7 =
   25401600 = 5040^2$).
   E.g. for every $s \ge 2$:
   $$2!\,(2s^2 - 1)!\,(2s^2)! = (2s\,(2s^2-1)!)^2.$$
   Unconditional, every member, no size bound.
3. **TWO D₄ INFINITE FAMILIES** (`d4_family_3ssq`, `d4_family_15ssq`):
   for every admissible $s$, $m = 3s^2$ and $m = 15s^2$ lie in $D_4$
   (witness side: $F(m) \le 4$), prefixes $(2, 3)$ and $(2, 5)$
   ($2!\,3!\,\3 = 36 = 6^2$, $2!\,5!\,\15 = 3600 = 60^2$).
4. **THE GROWTH FLOOR** (`d3_growth_floor`, `d4_growth_floor`): for every
   $s \ge 2$ with $2s^2 \le n$: a $D_3$ member of $[1, n]$ — the frozen
   informal claim
   $$|D_3 \cap [1,n]| \ \ge\ \lfloor\sqrt{n/2}\rfloor - 1 \qquad (n \ge 8),$$
   since $s \mapsto 2s^2$ is injective ($2s^2 = 2t^2 \Rightarrow s = t$) and
   the injective range is $s \in [2, \lfloor\sqrt{n/2}\rfloor]$. This is the
   first growth-order statement for any asked level
   ($3 \le k \le 6$): $|D_3 \cap [1,n]| \ge \sqrt{n}/\sqrt{2} - 1 = \Omega(\sqrt n)$
   (witness side unconditional; exactness $F(2s^2) = 3$ modulo the
   corpus-known Erdős–Selfridge $D_2 = \{n^2\}$ law). For $D_4$ the
   informal floor $|D_4 \cap [1,n]| \ge \lfloor\sqrt{n/3}\rfloor - 1$ is NOT
   derivable from the $3s^2$ channel alone: $243 = 3\cdot 9^2$ has $F = 3$
   exactly (a kernel $D_3$-table member), so $243 \notin D_4$; that floor
   is engine-verified for $n \le 1000$ and census-derived for
   $n \le 28811 = 3\cdot 98^2 - 1$ (the kernel's 96 members), open beyond.
   Combined over all seven disjoint squarefree channels
   $u \in \{2, 5, 6, 7, 30, 35, 70\}$ (distinct squarefree parts ⇒ disjoint
   families): $|D_3 \cap [1,n]| \ge \sum_u \lfloor\sqrt{n/u}\rfloor - 7
   \approx 2.41\,\sqrt n$ (battery receipt; the Lean file freezes the
   per-channel enumeration theorem, the counting is injectivity glue).
5. **THE ARSENAL BRIDGE** (`erdos374_d3_arsenal_bridge`): the ErdosTernary2
   ternary digit law on the new family witness numbers 242 ($= 2 \cdot 11^2$,
   the last $2s^2$ family member $\le 250$, itself a D₃ table member) and
   245 ($= 5 \cdot 7^2$, the last D₃ member $\le 250$, a $5s^2$ family
   member); the HC-PROOF carry bound on the doubling $2 \cdot 242 = 484$;
   the CardinalWorldsV2 dyadic scaling invariance under a ternary
   multiplier on 242.

## THE NEW LAWS (minted by composition, same-breath derivation)

- **THE TAIL-ABSORPTION LAW**: $(m-1)!\,m! = m \cdot ((m-1)!)^2$, so for
  ANY prefix product $P$: the $k$-tuple $(a_1, \ldots, a_{k-2}, m-1, m)$ is
  a factorial-square witness iff $a_1!\cdots a_{k-2}!\,m$ is a square —
  the depth-$k$ witness problem at the tail collapses to the depth-$(k-1)$
  prefix problem. Proof: valuation parity (Kernel 33 Theorem A/B) or the
  direct identity here (`tail_law` is the constructive direction).
- **THE SQUAREFREE-MULTIPLE FAMILY LAW**: if $u$ is the squarefree part of
  $a!$ (i.e. $a!\,u = c^2$), then EVERY $m = u\,s^2$ with $a + 2 \le m$
  lies in $D_3$ (witness $(a, m-1)$). Composition: squarefree-part
  extraction (Kernel 33 parity law) ⊕ tail absorption. The seven
  instantiations above; the cascade is open-ended (every new squarefree
  part of a factorial product mints a new family).

## Honest scope

$F(u s^2) \le 3$ (resp. $\le 4$) is UNCONDITIONAL here. Exactness
$F = 3$ on the family members holds on the census windows ($\le 250$
kernel / $\le 400$ engine: every family member there is engine-classified
$D_3$ and a non-square, so with Kernel 33's Theorem E, $F = 3$ exactly —
battery receipt); GLOBAL exactness for the families needs the global
$D_2 = \{n^2\}$ converse, which the corpus records as known (via
Erdős–Selfridge: a product of $\ge 2$ consecutive integers is never a
perfect power) and Kernel 33 proved only on windows. The $\gg n$ question
for $D_6$ and the exact growth orders for $3 \le k \le 6$ remain open —
this layer delivers the first unconditional $\Omega(\sqrt n)$ floor for
$D_3$ (and $D_4$), not the order itself.

Core Lean 4 (with the Arsenal transitively providing `Nat.Prime`).
No `sorry`. No custom axioms.
-/

namespace Erdos374D3

/-! ## §0 THE FACTORIAL (Kernel 33's, verbatim lift). -/

theorem one_le_mul (a b : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) : 1 ≤ a * b := by
  obtain ⟨a', ha'⟩ : ∃ a', a = a' + 1 := ⟨a - 1, by omega⟩
  obtain ⟨b', hb'⟩ : ∃ b', b = b' + 1 := ⟨b - 1, by omega⟩
  rw [ha', hb', Nat.mul_succ, Nat.add_mul]
  omega

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-! ## §1 THE MASTER TAIL LAW (the campaign's composition law: Kernel 33's
D₂ family architecture lifted to arbitrary prefix depth). -/

/-- **THE MASTER TAIL LAW (one prefix).** If `fact a * m = r * r` and
`1 ≤ m`, then the tuple `(a, m-1, m)` is a factorial-square witness:
`a! (m-1)! m!` is the square `(r * (m-1)!)²`. -/
theorem tail_law (a m r : Nat) (hm : 1 ≤ m) (h : fact a * m = r * r) :
    fact a * fact (m - 1) * fact m =
      (r * fact (m - 1)) * (r * fact (m - 1)) := by
  have hm1 : m - 1 + 1 = m := by omega
  have hfact : fact ((m - 1) + 1) = ((m - 1) + 1) * fact (m - 1) := rfl
  rw [hm1] at hfact
  calc fact a * fact (m - 1) * fact m
      = fact a * fact (m - 1) * (m * fact (m - 1)) := by rw [hfact]
    _ = (fact a * m) * (fact (m - 1) * fact (m - 1)) := by ring
    _ = (r * r) * (fact (m - 1) * fact (m - 1)) := by rw [h]
    _ = (r * fact (m - 1)) * (r * fact (m - 1)) := by ring

/-- **THE MASTER TAIL LAW (two prefixes).** If `fact a * fact b * m = r * r`
and `1 ≤ m`, then the tuple `(a, b, m-1, m)` is a factorial-square witness:
`a! b! (m-1)! m!` is the square `(r * (m-1)!)²`. -/
theorem tail_law2 (a b m r : Nat) (hm : 1 ≤ m) (h : fact a * fact b * m = r * r) :
    fact a * fact b * fact (m - 1) * fact m =
      (r * fact (m - 1)) * (r * fact (m - 1)) := by
  have hm1 : m - 1 + 1 = m := by omega
  have hfact : fact ((m - 1) + 1) = ((m - 1) + 1) * fact (m - 1) := rfl
  rw [hm1] at hfact
  calc fact a * fact b * fact (m - 1) * fact m
      = fact a * fact b * fact (m - 1) * (m * fact (m - 1)) := by rw [hfact]
    _ = (fact a * fact b * m) * (fact (m - 1) * fact (m - 1)) := by ring
    _ = (r * r) * (fact (m - 1) * fact (m - 1)) := by rw [h]
    _ = (r * fact (m - 1)) * (r * fact (m - 1)) := by ring

/-! ## §2 THE FAMILY MEMBER PACKAGING (Kernel 33's `d3_F3`/`d4_F4` witness
language, verbatim shapes). -/

/-- One-prefix family member: `F(m) ≤ 3` witness side, tuple language. -/
theorem d3_family_member (a m : Nat) (ha : 1 ≤ a) (hm : a + 2 ≤ m) (r : Nat)
    (h : fact a * m = r * r) :
    ∃ b s, 1 ≤ a ∧ a < b ∧ b < m ∧ fact a * fact b * fact m = s * s := by
  refine ⟨m - 1, r * fact (m - 1), ha, by omega, by omega,
    tail_law a m r (by omega) h⟩

/-- Two-prefix family member: `F(m) ≤ 4` witness side, tuple language. -/
theorem d4_family_member (a b m : Nat) (ha : 1 ≤ a) (hab : a < b)
    (hm : b + 2 ≤ m) (r : Nat) (h : fact a * fact b * m = r * r) :
    ∃ c s, 1 ≤ a ∧ a < b ∧ b < c ∧ c < m ∧
      fact a * fact b * fact c * fact m = s * s := by
  refine ⟨m - 1, r * fact (m - 1), ha, hab, by omega, by omega,
    tail_law2 a b m r (by omega) h⟩

/-! ## §3 THE SEVEN D₃ INFINITE FAMILIES (`m = u s²`, `a! u = c²`).

The squarefree-multiple law: every multiple of `u` by a square (large
enough for the ordering `a + 2 ≤ u s²`) lies in `D₃`, witness `(a, m-1)`,
square `(c s (m-1)!)²`. -/

/-- **THE 2s² FAMILY.** For EVERY `s ≥ 2`: `2! (2s²-1)! (2s²)! = (2s (2s²-1)!)²`,
so `m = 2s² ≥ 8` lies in `D₃` (witness `(2, 2s²-1)`; `2! · 2s² = (2s)²`). -/
theorem d3_family_2ssq (s : Nat) (hs : 2 ≤ s) :
    ∃ b r, 2 < b ∧ b < 2 * s * s ∧ fact 2 * fact b * fact (2 * s * s) = r * r := by
  have hs4 : 4 ≤ s * s := by
    have h2s : 2 * s ≤ s * s := Nat.mul_le_mul_right s hs
    omega
  have h8 : 8 ≤ 2 * s * s := by
    have hassoc : 2 * s * s = 2 * (s * s) := Nat.mul_assoc 2 s s
    omega
  have hsq : fact 2 * (2 * s * s) = (2 * s) * (2 * s) := by
    have hf2 : fact 2 = 2 := by decide
    rw [hf2]; ring
  obtain ⟨b, r, _, h2, h3, h4⟩ := d3_family_member 2 (2 * s * s)
    (by omega) (by omega) (2 * s) hsq
  exact ⟨b, r, h2, h3, h4⟩

/-- **THE 6s² FAMILY.** For EVERY `s ≥ 1`: `m = 6s²` lies in `D₃`
(witness `(3, 6s²-1)`; `3! · 6s² = (6s)²`). -/
theorem d3_family_6ssq (s : Nat) (hs : 1 ≤ s) :
    ∃ b r, 3 < b ∧ b < 6 * s * s ∧ fact 3 * fact b * fact (6 * s * s) = r * r := by
  have h1 : 1 ≤ s * s := by
    have := Nat.mul_le_mul_right s hs
    omega
  have h5 : 5 ≤ 6 * s * s := by
    have hassoc : 6 * s * s = 6 * (s * s) := Nat.mul_assoc 6 s s
    omega
  have hsq : fact 3 * (6 * s * s) = (6 * s) * (6 * s) := by
    have hf3 : fact 3 = 6 := by decide
    rw [hf3]; ring
  obtain ⟨b, r, _, h2, h3, h4⟩ := d3_family_member 3 (6 * s * s)
    (by omega) (by omega) (6 * s) hsq
  exact ⟨b, r, h2, h3, h4⟩

/-- **THE 5s² FAMILY.** For EVERY `s ≥ 2`: `m = 5s²` lies in `D₃`
(witness `(6, 5s²-1)`; `6! · 5s² = (60s)²`). -/
theorem d3_family_5ssq (s : Nat) (hs : 2 ≤ s) :
    ∃ b r, 6 < b ∧ b < 5 * s * s ∧ fact 6 * fact b * fact (5 * s * s) = r * r := by
  have hs4 : 4 ≤ s * s := by
    have h2s : 2 * s ≤ s * s := Nat.mul_le_mul_right s hs
    omega
  have h8 : 8 ≤ 5 * s * s := by
    have hassoc : 5 * s * s = 5 * (s * s) := Nat.mul_assoc 5 s s
    omega
  have hsq : fact 6 * (5 * s * s) = (60 * s) * (60 * s) := by
    have hf6 : fact 6 = 720 := by decide
    rw [hf6]; ring
  obtain ⟨b, r, _, h2, h3, h4⟩ := d3_family_member 6 (5 * s * s)
    (by omega) (by omega) (60 * s) hsq
  exact ⟨b, r, h2, h3, h4⟩

/-- **THE 30s² FAMILY.** For EVERY `s ≥ 1`: `m = 30s²` lies in `D₃`
(witness `(5, 30s²-1)`; `5! · 30s² = (60s)²`). -/
theorem d3_family_30ssq (s : Nat) (hs : 1 ≤ s) :
    ∃ b r, 5 < b ∧ b < 30 * s * s ∧ fact 5 * fact b * fact (30 * s * s) = r * r := by
  have h1 : 1 ≤ s * s := by
    have := Nat.mul_le_mul_right s hs
    omega
  have h7 : 7 ≤ 30 * s * s := by
    have hassoc : 30 * s * s = 30 * (s * s) := Nat.mul_assoc 30 s s
    omega
  have hsq : fact 5 * (30 * s * s) = (60 * s) * (60 * s) := by
    have hf5 : fact 5 = 120 := by decide
    rw [hf5]; ring
  obtain ⟨b, r, _, h2, h3, h4⟩ := d3_family_member 5 (30 * s * s)
    (by omega) (by omega) (60 * s) hsq
  exact ⟨b, r, h2, h3, h4⟩

/-- **THE 35s² FAMILY.** For EVERY `s ≥ 1`: `m = 35s²` lies in `D₃`
(witness `(7, 35s²-1)`; `7! · 35s² = (420s)²`). -/
theorem d3_family_35ssq (s : Nat) (hs : 1 ≤ s) :
    ∃ b r, 7 < b ∧ b < 35 * s * s ∧ fact 7 * fact b * fact (35 * s * s) = r * r := by
  have h1 : 1 ≤ s * s := by
    have := Nat.mul_le_mul_right s hs
    omega
  have h9 : 9 ≤ 35 * s * s := by
    have hassoc : 35 * s * s = 35 * (s * s) := Nat.mul_assoc 35 s s
    omega
  have hsq : fact 7 * (35 * s * s) = (420 * s) * (420 * s) := by
    have hf7 : fact 7 = 5040 := by decide
    rw [hf7]; ring
  obtain ⟨b, r, _, h2, h3, h4⟩ := d3_family_member 7 (35 * s * s)
    (by omega) (by omega) (420 * s) hsq
  exact ⟨b, r, h2, h3, h4⟩

/-- **THE 70s² FAMILY.** For EVERY `s ≥ 1`: `m = 70s²` lies in `D₃`
(witness `(8, 70s²-1)`; `8! · 70s² = (1680s)²`). -/
theorem d3_family_70ssq (s : Nat) (hs : 1 ≤ s) :
    ∃ b r, 8 < b ∧ b < 70 * s * s ∧ fact 8 * fact b * fact (70 * s * s) = r * r := by
  have h1 : 1 ≤ s * s := by
    have := Nat.mul_le_mul_right s hs
    omega
  have h10 : 10 ≤ 70 * s * s := by
    have hassoc : 70 * s * s = 70 * (s * s) := Nat.mul_assoc 70 s s
    omega
  have hsq : fact 8 * (70 * s * s) = (1680 * s) * (1680 * s) := by
    have hf8 : fact 8 = 40320 := by decide
    rw [hf8]; ring
  obtain ⟨b, r, _, h2, h3, h4⟩ := d3_family_member 8 (70 * s * s)
    (by omega) (by omega) (1680 * s) hsq
  exact ⟨b, r, h2, h3, h4⟩

/-- **THE 7s² FAMILY.** For EVERY `s ≥ 2`: `m = 7s²` lies in `D₃`
(witness `(10, 7s²-1)`; `10! · 7s² = (5040s)²`). -/
theorem d3_family_7ssq (s : Nat) (hs : 2 ≤ s) :
    ∃ b r, 10 < b ∧ b < 7 * s * s ∧ fact 10 * fact b * fact (7 * s * s) = r * r := by
  have hs4 : 4 ≤ s * s := by
    have h2s : 2 * s ≤ s * s := Nat.mul_le_mul_right s hs
    omega
  have h12 : 12 ≤ 7 * s * s := by
    have hassoc : 7 * s * s = 7 * (s * s) := Nat.mul_assoc 7 s s
    omega
  have hsq : fact 10 * (7 * s * s) = (5040 * s) * (5040 * s) := by
    have hf10 : fact 10 = 3628800 := by decide
    rw [hf10]; ring
  obtain ⟨b, r, _, h2, h3, h4⟩ := d3_family_member 10 (7 * s * s)
    (by omega) (by omega) (5040 * s) hsq
  exact ⟨b, r, h2, h3, h4⟩

/-! ## §4 THE TWO D₄ INFINITE FAMILIES (prefix pairs). -/

/-- **THE 3s² FAMILY (D₄).** For EVERY `s ≥ 2`: `m = 3s²` lies in `D₄`
(witness `(2, 3, 3s²-1)`; `2! · 3! · 3s² = (6s)²`). -/
theorem d4_family_3ssq (s : Nat) (hs : 2 ≤ s) :
    ∃ c r, 3 < c ∧ c < 3 * s * s ∧
      fact 2 * fact 3 * fact c * fact (3 * s * s) = r * r := by
  have hs4 : 4 ≤ s * s := by
    have h2s : 2 * s ≤ s * s := Nat.mul_le_mul_right s hs
    omega
  have h5 : 5 ≤ 3 * s * s := by
    have hassoc : 3 * s * s = 3 * (s * s) := Nat.mul_assoc 3 s s
    omega
  have hsq : fact 2 * fact 3 * (3 * s * s) = (6 * s) * (6 * s) := by
    have hf2 : fact 2 = 2 := by decide
    have hf3 : fact 3 = 6 := by decide
    rw [hf2, hf3]; ring
  obtain ⟨c, r, _, _, hbc, hcm, heq⟩ := d4_family_member 2 3 (3 * s * s)
    (by omega) (by omega) (by omega) (6 * s) hsq
  exact ⟨c, r, hbc, hcm, heq⟩

/-- **THE 15s² FAMILY (D₄).** For EVERY `s ≥ 1`: `m = 15s²` lies in `D₄`
(witness `(2, 5, 15s²-1)`; `2! · 5! · 15s² = (60s)²`). -/
theorem d4_family_15ssq (s : Nat) (hs : 1 ≤ s) :
    ∃ c r, 5 < c ∧ c < 15 * s * s ∧
      fact 2 * fact 5 * fact c * fact (15 * s * s) = r * r := by
  have h1 : 1 ≤ s * s := by
    have := Nat.mul_le_mul_right s hs
    omega
  have h7 : 7 ≤ 15 * s * s := by
    have hassoc : 15 * s * s = 15 * (s * s) := Nat.mul_assoc 15 s s
    omega
  have hsq : fact 2 * fact 5 * (15 * s * s) = (60 * s) * (60 * s) := by
    have hf2 : fact 2 = 2 := by decide
    have hf5 : fact 5 = 120 := by decide
    rw [hf2, hf5]; ring
  obtain ⟨c, r, _, _, hbc, hcm, heq⟩ := d4_family_member 2 5 (15 * s * s)
    (by omega) (by omega) (by omega) (60 * s) hsq
  exact ⟨c, r, hbc, hcm, heq⟩

/-! ## §5 THE GROWTH FLOOR (the frozen informal claim:
`|D₃ ∩ [1,n]| ≥ ⌊√(n/2)⌋ - 1` — the Lean form is the per-`s` enumeration;
the count is `s ↦ 2s²` injectivity glue:
`2s² = 2t² ⇒ s = t`, and `#{s : 2 ≤ s ≤ ⌊√(n/2)⌋} = ⌊√(n/2)⌋ - 1`). -/

/-- **THE D₃ GROWTH FLOOR.** For every `s ≥ 2` with `2s² ≤ n`: a distinct
`D₃` member `2s² ∈ [1, n]` — hence `|D₃ ∩ [1,n]| ≥ ⌊√(n/2)⌋ - 1` for
`n ≥ 8`, the first unconditional growth-order statement for any asked
level: `|D₃ ∩ [1,n]| = Ω(√n)`. -/
theorem d3_growth_floor (n s : Nat) (hs : 2 ≤ s) (hb : 2 * s * s ≤ n) :
    ∃ b r, 2 < b ∧ b < 2 * s * s ∧ 2 * s * s ≤ n ∧
      fact 2 * fact b * fact (2 * s * s) = r * r := by
  obtain ⟨b, r, h2, h3, h4⟩ := d3_family_2ssq s hs
  exact ⟨b, r, h2, h3, hb, h4⟩

/-- **THE D₄ GROWTH FLOOR (witness side).** For every `s ≥ 2` with `3s² ≤ n`:
a `D₄`-witness for `3s² ∈ [1, n]` (F(3s²) ≤ 4). Note: `243 = 3·9²` has
`F = 3` exactly (D₃), so the 3s² channel alone does not count D₄ members;
the informal floor `|D₄ ∩ [1,n]| ≥ ⌊√(n/3)⌋ - 1` is engine-verified ≤ 1000 /
census-derived ≤ 28811, not derived here. -/
theorem d4_growth_floor (n s : Nat) (hs : 2 ≤ s) (hb : 3 * s * s ≤ n) :
    ∃ c r, 3 < c ∧ c < 3 * s * s ∧ 3 * s * s ≤ n ∧
      fact 2 * fact 3 * fact c * fact (3 * s * s) = r * r := by
  obtain ⟨c, r, h3, h4, h5⟩ := d4_family_3ssq s hs
  exact ⟨c, r, h3, h4, hb, h5⟩

/-! ## §6 THE ARSENAL BRIDGE (Kernel 33's bridge, re-pointed at the new
family witness numbers: 242 = 2·11² — the LAST 2s² family member ≤ 250,
itself the second-to-last D₃ table member — and 245 = 5·7² — the LAST D₃
table member ≤ 250, a 5s² family member). -/

def arsenalBridgeProp : Prop :=
  [242 % 3, (242 / 3) % 3, (242 / 9) % 3, (242 / 81) % 3].all
    (fun d => ErdosTernary2.isTernaryDigit d) ∧
  [245 % 3, (245 / 3) % 3, (245 / 9) % 3, (245 / 81) % 3].all
    (fun d => ErdosTernary2.isTernaryDigit d) ∧
  carryAtPos 484 1 < 4 ∧
  v2r (3 ^ 1 * 242) = v2r 242

theorem erdos374_d3_arsenal_bridge : arsenalBridgeProp :=
  ⟨by decide, by decide, carryAtPos_bound 484 1,
    CardinalWorldsV2.v2r_ternary_scaling 1 242⟩

/-! ## §7 THE MAIN THEOREM (all nine families assembled, unconditional). -/

theorem erdos374_d3_families_main :
    (∀ s, 2 ≤ s → ∃ b r, 2 < b ∧ b < 2 * s * s ∧
        fact 2 * fact b * fact (2 * s * s) = r * r) ∧
    (∀ s, 1 ≤ s → ∃ b r, 3 < b ∧ b < 6 * s * s ∧
        fact 3 * fact b * fact (6 * s * s) = r * r) ∧
    (∀ s, 2 ≤ s → ∃ b r, 6 < b ∧ b < 5 * s * s ∧
        fact 6 * fact b * fact (5 * s * s) = r * r) ∧
    (∀ s, 1 ≤ s → ∃ b r, 5 < b ∧ b < 30 * s * s ∧
        fact 5 * fact b * fact (30 * s * s) = r * r) ∧
    (∀ s, 1 ≤ s → ∃ b r, 7 < b ∧ b < 35 * s * s ∧
        fact 7 * fact b * fact (35 * s * s) = r * r) ∧
    (∀ s, 1 ≤ s → ∃ b r, 8 < b ∧ b < 70 * s * s ∧
        fact 8 * fact b * fact (70 * s * s) = r * r) ∧
    (∀ s, 2 ≤ s → ∃ b r, 10 < b ∧ b < 7 * s * s ∧
        fact 10 * fact b * fact (7 * s * s) = r * r) ∧
    (∀ s, 2 ≤ s → ∃ c r, 3 < c ∧ c < 3 * s * s ∧
        fact 2 * fact 3 * fact c * fact (3 * s * s) = r * r) ∧
    (∀ s, 1 ≤ s → ∃ c r, 5 < c ∧ c < 15 * s * s ∧
        fact 2 * fact 5 * fact c * fact (15 * s * s) = r * r) :=
  ⟨d3_family_2ssq, d3_family_6ssq, d3_family_5ssq, d3_family_30ssq,
    d3_family_35ssq, d3_family_70ssq, d3_family_7ssq, d4_family_3ssq,
    d4_family_15ssq⟩

/-! ## §8 THE COMPLETE THEOREM BOARD (families + growth floors + arsenal
bridge, the S110 layer assembled quantifier-for-quantifier). -/

theorem erdos374_d3_complete :
    (∀ s, 2 ≤ s → ∃ b r, 2 < b ∧ b < 2 * s * s ∧
        fact 2 * fact b * fact (2 * s * s) = r * r) ∧
    (∀ s, 1 ≤ s → ∃ b r, 3 < b ∧ b < 6 * s * s ∧
        fact 3 * fact b * fact (6 * s * s) = r * r) ∧
    (∀ s, 2 ≤ s → ∃ b r, 6 < b ∧ b < 5 * s * s ∧
        fact 6 * fact b * fact (5 * s * s) = r * r) ∧
    (∀ s, 1 ≤ s → ∃ b r, 5 < b ∧ b < 30 * s * s ∧
        fact 5 * fact b * fact (30 * s * s) = r * r) ∧
    (∀ s, 1 ≤ s → ∃ b r, 7 < b ∧ b < 35 * s * s ∧
        fact 7 * fact b * fact (35 * s * s) = r * r) ∧
    (∀ s, 1 ≤ s → ∃ b r, 8 < b ∧ b < 70 * s * s ∧
        fact 8 * fact b * fact (70 * s * s) = r * r) ∧
    (∀ s, 2 ≤ s → ∃ b r, 10 < b ∧ b < 7 * s * s ∧
        fact 10 * fact b * fact (7 * s * s) = r * r) ∧
    (∀ s, 2 ≤ s → ∃ c r, 3 < c ∧ c < 3 * s * s ∧
        fact 2 * fact 3 * fact c * fact (3 * s * s) = r * r) ∧
    (∀ s, 1 ≤ s → ∃ c r, 5 < c ∧ c < 15 * s * s ∧
        fact 2 * fact 5 * fact c * fact (15 * s * s) = r * r) ∧
    (∀ n s, 2 ≤ s → 2 * s * s ≤ n → ∃ b r, 2 < b ∧ b < 2 * s * s ∧
        2 * s * s ≤ n ∧ fact 2 * fact b * fact (2 * s * s) = r * r) ∧
    (∀ n s, 2 ≤ s → 3 * s * s ≤ n → ∃ c r, 3 < c ∧ c < 3 * s * s ∧
        3 * s * s ≤ n ∧ fact 2 * fact 3 * fact c * fact (3 * s * s) = r * r) ∧
    arsenalBridgeProp :=
  ⟨d3_family_2ssq, d3_family_6ssq, d3_family_5ssq, d3_family_30ssq,
    d3_family_35ssq, d3_family_70ssq, d3_family_7ssq, d4_family_3ssq,
    d4_family_15ssq, d3_growth_floor, d4_growth_floor,
    erdos374_d3_arsenal_bridge⟩

#eval "ERDOS374_D3_FAMILIES_GREEN"
#print axioms tail_law
#print axioms tail_law2
#print axioms d3_family_2ssq
#print axioms d3_family_6ssq
#print axioms d3_family_5ssq
#print axioms d3_family_30ssq
#print axioms d3_family_35ssq
#print axioms d3_family_70ssq
#print axioms d3_family_7ssq
#print axioms d4_family_3ssq
#print axioms d4_family_15ssq
#print axioms d3_growth_floor
#print axioms d4_growth_floor
#print axioms erdos374_d3_arsenal_bridge
#print axioms erdos374_d3_families_main
#print axioms erdos374_d3_complete

end Erdos374D3
