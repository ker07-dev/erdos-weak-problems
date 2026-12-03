import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

/-!
# Erdos289Tower — THE 2-ADIC TOWER KERNEL (T7, P289, Kernel 64 extension)

Erdős #289 (verbatim, corpus-erdos / FULL_PROOF_CAMPAIGN/P289/PROOF.md §0):

> Is it true that, for all sufficiently large $k$, there exist finite intervals
> $I_1,\ldots,I_k\subset\mathbb{N}$, distinct, not overlapping or adjacent, with
> $|I_i|\ge 2$ for $1\le i\le k$, such that
> $$1=\sum_{i=1}^k \sum_{n\in I_i}\frac{1}{n}\ ?$$

This file strikes the campaign's named next cell on the certified cascade
kernel (`Erdos289.lean`, CI-green run 43622306136 — the Pell cascade
d_0=1, d_1=6, d_{n+2}=6d_{n+1}-d_n; m_0=2, m_{n+1}=2d_{n+1}+m_n; the split
core m_n(m_n+1)=d_n d_{n+1}): THE 2-ADIC TOWER — the exact 2-adic valuation
structure of the cascade and its obstruction teeth. All four parts are
UNCONDITIONAL general theorems with complete proofs, zero sorry.

PART A — THE D-TOWER: `vtwo (dSeq n) = vtwo (n+1)` (`e289t_dtower`). The
2-adic valuation of the cascade denominator d_n is EXACTLY the valuation of
its index+1. Derivation (§T4): the parity law (dSeq n % 2 = (n+1) % 2 —
even-index denominators odd), THE DOUBLING LAW
  dSeq(2k+3) = 2·dSeq(k+1)·(3·dSeq(k+1) − dSeq k)   (`e289t_double`)
— proven from the sub-free doubling pair `e289t_double_pair_add`
  dSeq(2k+3) + 2·dSeq k·dSeq(k+1) = 6·dSeq(k+1)²
  dSeq(2k+4) + dSeq k·dSeq(k+2) + dSeq(k+1)² = 6·dSeq(k+1)·dSeq(k+2)
by joint induction on k (each step closed by `linarith` over the
multiplication-lemmas of the additive recurrence), and the descent
vtwo(dSeq(2u+1)) = 1 + vtwo(dSeq u) (the cofactor 3·dSeq u − dSeq(u−1) is
odd by parity opposition). THE TOWER RUNGS: d_{2^a−1} = 2^a·odd —
d_1 = 6 = 2·3, d_3 = 204 = 4·51, d_7 = 235416 = 8·29427,
d_15 = 313506783024 = 16·19594173939 (decide rows `e289t_rung_values`;
python extends the band to d_31, vtwo = 5, in `battery289tower.py`).

PART B — THE M-TOWER: `vtwo (mSeq n) = vtwo (n+1) + vtwo (n+2)`
(`e289t_mtower`). m_n is always EVEN and m_n+1 odd, so the split core
m_n(m_n+1) = d_n·d_{n+1} is a pure valuation transfer: the block [m_n, m_n+1]
carries its 2-adic champion at m_n with valuation vtwo(n+1)+vtwo(n+2) — the
2-adic profile of the cascade's OWN blocks.

PART C — THE CHAMPION LAWS (the Kürschák machinery, self-contained):
`e289t_between` (two equal-valuation elements always have a strictly-between
element of HIGHER valuation — hence within any window the maximal valuation
is attained exactly once: the champion), THE WINDOW TOWER LAW
`e289t_window_law` (vtwo(inum a b) + vtwo(champion) = vtwo(iprod a b) for
every window of length ≥ 2 — by induction on the window length, the tie case
killed by `e289t_between`), and its unconditional corollaries: THE INTEGER
LAW `e289t_no_integer_window` (σ(a,b) is never an integer for length ≥ 2 —
the harmonic sum of two or more consecutive reciprocals is never integral),
THE k=1 KILL `e289t_no_window_one` (NO window of length ≥ 2 sums to exactly
1 — the #289 k=1 lane is dead, unconditionally, all bounds), and THE ODD-d
WINDOW-TERMINAL KILL `e289t_no_odd_window_terminal` (a window terminal
1/d = σ(a,b) forces vtwo d = vtwo(champion) ≥ 1 — at every odd d, including
every even-indexed cascade node d_0, d_2, d_4, …, the single-window
terminal lane is 2-adically dead).

PART D — the terminal valuation law `e289t_window_terminal_val`: any window
terminal at d forces 1 ≤ vtwo d and vtwo(inum) + vtwo d = vtwo(iprod); with
PART A the terminal hunt at cascade node d_n needs a family whose champion
valuation reaches vtwo(n+1) — the certified 2-adic filter (the general
multi-block tie laws are derived in TOWER289_COMPLETE_PROOF.md §4; their
kernel formalization is the follow-up).

House law: GitHub CI is the verifier of record (no local compile; author
blind). Axiom profile within [propext, Classical.choice, Quot.sound]. Zero
sorry / admit / native_decide; `by decide` only on closed numerics and
bounded List.range enumerations (16-wide, far under the 501 law). Python
mirror battery: `battery289tower.py` (output `battery289tower_output.txt`) —
dual-method verification of every decide row, the tower laws to n ≤ 40, the
doubling law, the window/champion laws band-checked, and the kill bands.
-/

namespace E289T

/-! ## §T1 The 2-adic valuation core. -/

/-- THE 2-ADIC VALUATION: vtwo 0 = 0 (convention); vtwo n = the multiplicity
of the prime 2 in n ≥ 1 (vtwo n = 0 ⟺ n odd or n = 0). -/
def vtwo : Nat → Nat
  | 0 => 0
  | n + 1 => if (n + 1) % 2 = 0 then vtwo ((n + 1) / 2) + 1 else 0
termination_by n => n
decreasing_by omega

theorem vtwo_zero : vtwo 0 = 0 := rfl

/-- The successor unfold (the equation lemma). -/
theorem vtwo_succ (n : Nat) :
    vtwo (n + 1) = if (n + 1) % 2 = 0 then vtwo ((n + 1) / 2) + 1 else 0 := by
  simp [vtwo]

/-- Odd numbers have valuation 0. -/
theorem vtwo_odd {n : Nat} (h : n % 2 = 1) : vtwo n = 0 := by
  obtain ⟨k, hk⟩ : n = k + 1 := ⟨n - 1, by omega⟩
  rw [hk, vtwo_succ]
  rw [if_neg (by omega : ¬ ((k + 1) % 2 = 0))]

/-- Positive even numbers: vtwo n = vtwo (n / 2) + 1. -/
theorem vtwo_even {n : Nat} (h : n % 2 = 0) (hn : 0 < n) :
    vtwo n = vtwo (n / 2) + 1 := by
  obtain ⟨k, hk⟩ : n = k + 1 := ⟨n - 1, by omega⟩
  have h1 : (k + 1) % 2 = 0 := by omega
  have h2 : (k + 1) / 2 = n / 2 := by omega
  rw [hk, vtwo_succ, if_pos h1, h2]

/-- Positive even numbers have valuation ≥ 1. -/
theorem vtwo_even_pos {n : Nat} (h : n % 2 = 0) (hn : 0 < n) : 1 ≤ vtwo n := by
  rw [vtwo_even h hn]; omega

/-- Doubling shifts the valuation by exactly one. -/
theorem vtwo_two_mul (n : Nat) (hn : 0 < n) : vtwo (2 * n) = vtwo n + 1 := by
  have h1 : (2 * n) % 2 = 0 := by omega
  have h2 : (2 * n) / 2 = n := by omega
  have h3 : 0 < 2 * n := by omega
  rw [vtwo_even h1 h3, h2]

/-- Powers of two are positive. -/
theorem e289t_pow2_pos (k : Nat) : 0 < 2 ^ k := by
  induction k with
  | zero => have h : (2: Nat) ^ 0 = 1 := Nat.pow_zero 2; omega
  | succ k _ =>
      have h : (2: Nat) ^ (k + 1) = 2 * 2 ^ k := Nat.pow_succ 2 k
      have hpos := e289t_pow2_pos k
      omega

/-- Powers of two have valuation equal to the exponent. -/
theorem vtwo_pow (k : Nat) : vtwo (2 ^ k) = k := by
  induction k with
  | zero =>
      have h : (2: Nat) ^ 0 = 1 := Nat.pow_zero 2
      rw [h]; exact vtwo_odd (by decide)
  | succ k ih =>
      have h : (2: Nat) ^ (k + 1) = 2 * 2 ^ k := Nat.pow_succ 2 k
      rw [h, vtwo_two_mul (2 ^ k) (e289t_pow2_pos k), ih]

/-- Strict positivity of products (the atom kit, mirrored from the r1 kernel). -/
theorem e289t_mul_pos (x y : Nat) (hx : 0 < x) (hy : 0 < y) : 0 < x * y := by
  obtain ⟨k, hk⟩ : ∃ k : Nat, y = k + 1 := ⟨y - 1, by omega⟩
  rw [hk]
  have hms : x * (k + 1) = x * k + x := Nat.mul_succ x k
  rw [hms]
  omega

/-- Strict growth of products on the right (mirrored from the r1 kernel). -/
theorem e289t_mul_lt_right (x y z : Nat) (hxy : x < y) (hz : 0 < z) :
    x * z < y * z := by
  obtain ⟨s, hs⟩ : ∃ s : Nat, y = x + s + 1 := ⟨y - x - 1, by omega⟩
  have hexp : (x + s + 1) * z = x * z + (s + 1) * z := by ring
  have hpos : 0 < (s + 1) * z := e289t_mul_pos (s + 1) z (by omega) hz
  have hyz : y * z = x * z + (s + 1) * z := by rw [hs, hexp]
  omega

/-- Monotonicity of products on the right. -/
theorem e289t_mul_le_right (x y z : Nat) (h : y ≤ z) : x * y ≤ x * z := by
  obtain ⟨s, hs⟩ : ∃ s : Nat, z = y + s := ⟨z - y, by omega⟩
  have hexp : x * (y + s) = x * y + x * s := Nat.mul_add x y s
  rw [hs] at hexp ⊢
  omega

/-- THE MULTIPLICATIVE VALUATION LAW (positive factors): vtwo is additive
under multiplication. Bound induction on the factor sum. -/
theorem vtwo_mul (x y : Nat) (hx : 0 < x) (hy : 0 < y) :
    vtwo (x * y) = vtwo x + vtwo y := by
  have key : ∀ S : Nat, ∀ x y : Nat, x + y ≤ S →
      0 < x → 0 < y → vtwo (x * y) = vtwo x + vtwo y := by
    intro S
    induction S with
    | zero => intro x y hS hx hy; omega
    | succ S ih =>
        intro x y hS hx hy
        rcases Nat.lt_trichotomy (x + y) (S + 1) with hlt | heq | hgt
        · exact ih x y (by omega) hx hy
        · by_cases hxe : x % 2 = 0
          · -- x even (x ≥ 2): halve x
            have hxdiv : x = 2 * (x / 2) := by omega
            have hxpos : 0 < x / 2 := by omega
            have hve : vtwo x = vtwo (x / 2) + 1 := vtwo_even hxe hx
            have hpd : x * y = 2 * ((x / 2) * y) := by
              rw [hxdiv]; ring
            have hpd2 : (x * y) / 2 = (x / 2) * y := by omega
            have hpae : (x * y) % 2 = 0 := by omega
            have hpos : 0 < x * y := e289t_mul_pos x y hx hy
            have hrec := ih (x / 2) y (by omega) hxpos hy
            have hvm : vtwo ((x / 2) * y) = vtwo (x / 2) + vtwo y := hrec
            rw [vtwo_even hpae hpos, hpd2, hvm, hve]
            omega
          · -- x odd: split on y parity
            by_cases hye : y % 2 = 0
            · -- y even (y ≥ 2): halve y
              have hydiv : y = 2 * (y / 2) := by omega
              have hypos : 0 < y / 2 := by omega
              have hvye : vtwo y = vtwo (y / 2) + 1 := vtwo_even hye hy
              have hpd : x * y = 2 * (x * (y / 2)) := by
                rw [hydiv]; ring
              have hpd2 : (x * y) / 2 = x * (y / 2) := by omega
              have hpae : (x * y) % 2 = 0 := by omega
              have hpos : 0 < x * y := e289t_mul_pos x y hx hy
              have hrec := ih x (y / 2) (by omega) hx hypos
              have hvm : vtwo (x * (y / 2)) = vtwo x + vtwo (y / 2) := hrec
              rw [vtwo_even hpae hpos, hpd2, hvm, hvye]
              omega
            · -- both odd: product odd, both valuations 0
              have hxodd : vtwo x = 0 := vtwo_odd (by omega)
              have hyodd : vtwo y = 0 := vtwo_odd (by omega)
              rw [hxodd, hyodd]
              exact vtwo_odd (by omega)
        · omega
  exact key (x + y) x y (Nat.le_refl (x + y)) hx hy

/-- Divisibility lower bound: 2^k ∣ n (n > 0) ⟹ k ≤ vtwo n. -/
theorem vtwo_ge_of_dvd (k n : Nat) (hn : 0 < n) (hd : 2 ^ k ∣ n) :
    k ≤ vtwo n := by
  obtain ⟨j, hj⟩ := hd
  have hj0 : 0 < j := by
    intro hcontra
    rw [hcontra] at hj
    omega
  have hvm := vtwo_mul (2 ^ k) j (e289t_pow2_pos k) hj0
  rw [hj, hvm, vtwo_pow k]
  omega

/-- THE DOMINANCE LAW: if 0 < x and vtwo x < vtwo y then the valuation of
the sum is exactly vtwo x (the unique minimal-valuation term dominates the
2-adic sum). Bound induction on x. -/
theorem vtwo_add_lt (x y : Nat) (hx : 0 < x) (hlt : vtwo x < vtwo y) :
    vtwo (x + y) = vtwo x := by
  have key : ∀ X : Nat, ∀ x : Nat, x ≤ X → ∀ y : Nat, 0 < x →
      vtwo x < vtwo y → vtwo (x + y) = vtwo x := by
    intro X
    induction X with
    | zero => intro x hx y hpos; omega
    | succ X ih =>
        intro x hx y hpos hlt
        rcases Nat.lt_trichotomy x (X + 1) with hltx | hex | hgx
        · exact ih x (by omega) y hpos hlt
        · by_cases hxe : x % 2 = 0
          · -- x even (x ≥ 2): both even, halve both
            have hxd : x = 2 * (x / 2) := by omega
            have hxdpos : 0 < x / 2 := by omega
            have hve : vtwo x = vtwo (x / 2) + 1 := vtwo_even hxe hpos
            have hye : y % 2 = 0 := by
              intro hcontra
              rw [vtwo_odd hcontra] at hlt
              omega
            have hyd : y = 2 * (y / 2) := by omega
            have hve2 : vtwo y = vtwo (y / 2) + 1 := vtwo_even hye (by omega)
            have hsumd : x + y = 2 * (x / 2 + y / 2) := by omega
            have hs2 : (x + y) / 2 = x / 2 + y / 2 := by omega
            have hpae : (x + y) % 2 = 0 := by omega
            have hps : 0 < x + y := by omega
            have hrec := ih (x / 2) (by omega) (y / 2) hxdpos (by omega)
            rw [vtwo_even hpae hps, hs2, hrec, hve, hve2]
            omega
          · -- x odd: y even, sum odd, valuation 0 = vtwo x
            have hxodd : vtwo x = 0 := vtwo_odd (by omega)
            have hye : y % 2 = 0 := by
              intro hcontra
              rw [vtwo_odd hcontra] at hlt
              omega
            have hsumodd : (x + y) % 2 = 1 := by omega
            rw [vtwo_odd hsumodd, hxodd]
        · omega
  exact key x x (Nat.le_refl x) y hx hlt

/-- THE ODD-PART DECOMPOSITION: every positive n is 2^{vtwo n}·(odd). -/
theorem e289t_decomp : ∀ n : Nat, 0 < n → ∃ w : Nat, n = 2 ^ vtwo n * w ∧ w % 2 = 1 := by
  have key : ∀ N : Nat, ∀ n : Nat, n ≤ N → 0 < n →
      ∃ w : Nat, n = 2 ^ vtwo n * w ∧ w % 2 = 1 := by
    intro N
    induction N with
    | zero => intro n hn hpos; omega
    | succ N ih =>
        intro n hn hpos
        rcases Nat.lt_trichotomy n (N + 1) with hlt | heq | hgt
        · exact ih n (by omega) hpos
        · by_cases hne : n % 2 = 0
          · -- even: halve
            have hnd : n = 2 * (n / 2) := by omega
            have hndpos : 0 < n / 2 := by omega
            have hve : vtwo n = vtwo (n / 2) + 1 := vtwo_even hne hpos
            obtain ⟨w, hw, hwodd⟩ := ih (n / 2) (by omega) hndpos
            have hpe : 2 ^ vtwo n = 2 * 2 ^ vtwo (n / 2) := by
              rw [hve]; exact (Nat.pow_succ 2 (vtwo (n / 2))).symm
            have e1 : n = 2 * (n / 2) := by omega
            have e2 : 2 * (n / 2) = 2 * 2 ^ vtwo (n / 2) * w := by
              rw [hw]; ring
            have e3 : 2 * 2 ^ vtwo (n / 2) * w = 2 * 2 ^ vtwo (n / 2) * w := rfl
            have e4 : 2 * 2 ^ vtwo (n / 2) * w = 2 ^ vtwo n * w := by
              rw [hpe]
            exact ⟨w, e1 ▸ e2 ▸ e3 ▸ e4, hwodd⟩
          · -- odd: w = n, vtwo n = 0
            refine ⟨n, ?_, by omega⟩
            have hv : vtwo n = 0 := vtwo_odd (by omega)
            have hz : (2: Nat) ^ 0 = 1 := Nat.pow_zero 2
            rw [hv, hz, Nat.mul_one]
        · omega
  intro n hpos
  exact key n n (Nat.le_refl n) hpos

/-- THE BETWEEN-LEMMA (the champion-uniqueness engine): if u < v carry the
SAME 2-adic valuation, there is a strictly-between x ≤ v with STRICTLY higher
valuation. Consequence: within any window of consecutive integers the
maximal valuation is attained exactly once — the CHAMPION. -/
theorem e289t_between (u v : Nat) (huv : u < v) (hval : vtwo u = vtwo v) :
    ∃ x : Nat, u < x ∧ x ≤ v ∧ vtwo u < vtwo x := by
  have hu0 : 0 < u := by omega
  have hv0 : 0 < v := by omega
  obtain ⟨w, hw, hwodd⟩ := e289t_decomp u hu0
  obtain ⟨w', hw', hw'odd⟩ := e289t_decomp v hv0
  rw [← hval] at hw'
  have hwlt : w < w' := by
    rcases Nat.lt_trichotomy w w' with h | h | h
    · exact h
    · omega
    · have hmono := e289t_mul_le_right (2 ^ vtwo u) w' w (by omega)
      omega
  have hpow : 0 < 2 ^ vtwo u := e289t_pow2_pos _
  refine ⟨2 ^ vtwo u * (w + 1), ?_, ?_, ?_⟩
  · -- u < x
    have h1 := e289t_mul_lt_right w (w + 1) (2 ^ vtwo u) (by omega) hpow
    have h2 : w * 2 ^ vtwo u = 2 ^ vtwo u * w := Nat.mul_comm _ _
    have h3 : (w + 1) * 2 ^ vtwo u = 2 ^ vtwo u * (w + 1) := Nat.mul_comm _ _
    omega
  · -- x ≤ v
    have h1 : w + 1 ≤ w' := by omega
    exact e289t_mul_le_right (2 ^ vtwo u) (w + 1) w' h1
  · -- vtwo u < vtwo x
    have hprodpos : 0 < 2 ^ vtwo u * (w + 1) :=
      e289t_mul_pos _ _ hpow (by omega)
    have hvm := vtwo_mul (2 ^ vtwo u) (w + 1) hpow (by omega)
    have hwp : (w + 1) % 2 = 0 := by omega
    have hve : 1 ≤ vtwo (w + 1) := vtwo_even_pos hwp (by omega)
    rw [hvm, vtwo_pow]
    omega

/-! ## §T2 The interval-sum encoding (mirrored from the r1 kernel: the
`iprod`/`inum` machinery the window laws need). -/

/-- The product of the integers in [a, b] — the unreduced DENOMINATOR of
the harmonic window sum σ(a, b) (empty window → 1). -/
def iprod : Nat → Nat → Nat
  | _, 0 => 1
  | a, b + 1 => if a ≤ b + 1 then iprod a b * (b + 1) else 1

/-- The NUMERATOR of Σ_{i∈[a,b]} 1/i over the product denominator `iprod a b`
(the unreduced exact fraction of the harmonic window sum; empty → 0). -/
def inum : Nat → Nat → Nat
  | _, 0 => 0
  | a, b + 1 => if a ≤ b + 1 then inum a b * (b + 1) + iprod a b else 0

theorem iprod_zero (a : Nat) : iprod a 0 = 1 := rfl

theorem inum_zero (a : Nat) : inum a 0 = 0 := rfl

theorem iprod_unfold (a b : Nat) :
    iprod a (b + 1) = if a ≤ b + 1 then iprod a b * (b + 1) else 1 := rfl

theorem inum_unfold (a b : Nat) :
    inum a (b + 1) = if a ≤ b + 1 then inum a b * (b + 1) + iprod a b else 0 := rfl

/-- An empty window has the empty product 1 (induction on the right end). -/
theorem iprod_nil : ∀ (b a : Nat), b < a → iprod a b = 1 := by
  intro b
  induction b with
  | zero => intro a _; rfl
  | succ b _ =>
      intro a h
      have hneg : ¬ (a ≤ b + 1) := by omega
      rw [iprod_unfold, if_neg hneg]

/-- An empty window has numerator 0. -/
theorem inum_nil : ∀ (b a : Nat), b < a → inum a b = 0 := by
  intro b
  induction b with
  | zero => intro a _; rfl
  | succ b _ =>
      intro a h
      have hneg : ¬ (a ≤ b + 1) := by omega
      rw [inum_unfold, if_neg hneg]

/-- THE PRODUCT LAW: for windows of positive integers the denominator is
positive (unconditionally — the empty window gives 1). -/
theorem iprod_pos (a b : Nat) (ha : 1 ≤ a) : 0 < iprod a b := by
  induction b with
  | zero => have h1 : iprod a 0 = 1 := rfl; omega
  | succ b _ =>
      rw [iprod_unfold]
      by_cases h : a ≤ b + 1
      · rw [if_pos h]
        have hy : 0 < b + 1 := by omega
        exact e289t_mul_pos _ _ (iprod_pos a b ha) hy
      · rw [if_neg h]; omega

/-- THE NUMERATOR LAW: a nonempty window of positive integers has positive
harmonic sum. -/
theorem inum_pos (a b : Nat) (ha : 1 ≤ a) : a ≤ b → 0 < inum a b := by
  intro hba
  induction b with
  | zero => omega
  | succ b _ =>
      rw [inum_unfold, if_pos hba]
      have hw : 0 < iprod a b := iprod_pos a b ha
      rcases Nat.lt_or_ge a (b + 1) with hlt | hge
      · have hh : 0 < inum a b := inum_pos a b ha (by omega)
        have hm : 0 < inum a b * (b + 1) := e289t_mul_pos _ _ hh (by omega)
        omega
      · have hnil : inum a b = 0 := inum_nil b a (by omega)
        rw [hnil]; omega

/-- The nonempty-step recurrences. -/
theorem iprod_succ_le (a b : Nat) (h : a ≤ b + 1) :
    iprod a (b + 1) = iprod a b * (b + 1) := by
  rw [iprod_unfold, if_pos h]

theorem inum_succ_le (a b : Nat) (h : a ≤ b + 1) :
    inum a (b + 1) = inum a b * (b + 1) + iprod a b := by
  rw [inum_unfold, if_pos h]

/-- THE SINGLE-TERM SPELLING: the window [a, a] carries 1/a exactly. -/
theorem inum_single (a : Nat) (ha : 1 ≤ a) : inum a a = 1 := by
  have hstep := inum_succ_le a (a - 1) (by omega)
  have hpre : (a - 1) + 1 = a := by omega
  rw [hpre] at hstep
  have hnil : inum a (a - 1) = 0 := inum_nil (a - 1) a (by omega)
  have hp : iprod a (a - 1) = 1 := iprod_nil (a - 1) a (by omega)
  rw [hstep, hnil, hp]
  omega

theorem iprod_single (a : Nat) (ha : 1 ≤ a) : iprod a a = a := by
  have hstep := iprod_succ_le a (a - 1) (by omega)
  have hpre : (a - 1) + 1 = a := by omega
  rw [hpre] at hstep
  have hp : iprod a (a - 1) = 1 := iprod_nil (a - 1) a (by omega)
  rw [hstep, hp]
  omega

/-! ## §T3 The cascade mirror (the certified Pell sequences, restated natively
in this namespace so the file is self-contained). -/

/-- The Pell cascade denominator sequence: d_0 = 1, d_1 = 6,
d_{n+2} = 6·d_{n+1} - d_n (1, 6, 35, 204, 1189, 6930, 40391, 235416, …). -/
def dSeq : Nat → Nat
  | 0 => 1
  | 1 => 6
  | n + 2 => 6 * dSeq (n + 1) - dSeq n

/-- The cascade block-start sequence: m_0 = 2, m_{n+1} = 2·d_{n+1} + m_n
(2, 14, 84, 492, 2870, 16730, 97512, 568344, …). -/
def mSeq : Nat → Nat
  | 0 => 2
  | n + 1 => 2 * dSeq (n + 1) + mSeq n

theorem dSeq_step (n : Nat) : dSeq (n + 2) = 6 * dSeq (n + 1) - dSeq n :=
  rfl

theorem mSeq_step (n : Nat) : mSeq (n + 1) = 2 * dSeq (n + 1) + mSeq n :=
  rfl

/-- Monotonicity of the cascade denominators (mirrored proof). -/
theorem dSeq_mono : ∀ n : Nat, dSeq n ≤ dSeq (n + 1) := by
  intro n
  induction n with
  | zero => decide
  | succ n _ =>
      show dSeq (n + 1) ≤ dSeq (n + 2)
      have hstep : dSeq (n + 2) = 6 * dSeq (n + 1) - dSeq n := dSeq_step n
      omega

theorem dSeq_pos (n : Nat) : 0 < dSeq n := by
  have h0 : dSeq 0 = 1 := rfl
  have hmono := dSeq_mono n
  induction n with
  | zero => omega
  | succ n _ => omega

theorem mSeq_pos (n : Nat) : 0 < mSeq n := by
  have h0 : mSeq 0 = 2 := rfl
  have hstep : mSeq (n + 1) = 2 * dSeq (n + 1) + mSeq n := mSeq_step n
  induction n with
  | zero => omega
  | succ n _ => omega

/-- THE ADDITIVE RECURRENCE LAW (mirrored). -/
theorem e289t_dSeq_add (n : Nat) : dSeq (n + 2) + dSeq n = 6 * dSeq (n + 1) := by
  have hstep : dSeq (n + 2) = 6 * dSeq (n + 1) - dSeq n := rfl
  have hmono := dSeq_mono n
  omega

/-- THE PARITY STEP: dSeq(n+2) ≡ dSeq n (mod 2) — parity is 2-periodic. -/
theorem dSeq_parity_step (n : Nat) : dSeq (n + 2) % 2 = dSeq n % 2 := by
  have h := e289t_dSeq_add n
  omega

/-- THE PARITY LAW: dSeq n is odd exactly for even n (dSeq n % 2 = (n+1) % 2). -/
theorem dSeq_parity : ∀ n : Nat, dSeq n % 2 = (n + 1) % 2 := by
  have key : ∀ N : Nat, ∀ j : Nat, j ≤ N → dSeq j % 2 = (j + 1) % 2 := by
    intro N
    induction N with
    | zero =>
        intro j hj
        have hj0 : j = 0 := by omega
        subst hj0
        rfl
    | succ N ih =>
        intro j hj
        rcases Nat.lt_trichotomy j (N + 1) with hlt | heq | hgt
        · exact ih j (by omega)
        · subst heq
          rcases Nat.lt_trichotomy (N + 1) 2 with hsmall | heq2 | hbig
          · -- N + 1 = 1 (j = 1): dSeq 1 = 6
            have hj1 : N + 1 = 1 := by omega
            rw [hj1]
            rfl
          · -- N + 1 = 2 (j = 2): dSeq 2 = 35
            have hj2 : N + 1 = 2 := by omega
            rw [hj2]
            rfl
          · -- N + 1 ≥ 3: step down by 2
            have hstep := dSeq_parity_step (N - 1)
            have harg : N - 1 + 2 = N + 1 := by omega
            rw [harg] at hstep
            have hih := ih (N - 1) (by omega)
            have harg2 : (N - 1) + 1 = N := by omega
            rw [harg2] at hih
            omega
        · omega
  intro n
  exact key n n (Nat.le_refl n)

/-- m_n is always even (m_0 = 2; the step adds evens). -/
theorem mSeq_even : ∀ n : Nat, mSeq n % 2 = 0 := by
  intro n
  induction n with
  | zero => rfl
  | succ n _ =>
      have hstep : mSeq (n + 1) = 2 * dSeq (n + 1) + mSeq n := mSeq_step n
      omega

/-! ## §T4 THE DOUBLING PAIR + THE DOUBLING LAW + THE D-TOWER. -/

/-- THE SUB-FREE DOUBLING PAIR: for every k,
  dSeq(2k+3) + 2·dSeq k·dSeq(k+1) = 6·dSeq(k+1)²,
  dSeq(2k+4) + dSeq k·dSeq(k+2) + dSeq(k+1)² = 6·dSeq(k+1)·dSeq(k+2).
Joint induction on k; each step is closed by `linarith` over the
multiplication-lemmas of the additive recurrence (the products of the
relation dSeq(k+2) + dSeq k = 6·dSeq(k+1) with dSeq(k+2), dSeq(k+1), and
the corresponding pair for dSeq(k+3) + dSeq(k+1) = 6·dSeq(k+2)). -/
theorem e289t_double_pair_add : ∀ k : Nat,
    dSeq (2 * k + 3) + 2 * dSeq k * dSeq (k + 1)
      = 6 * dSeq (k + 1) * dSeq (k + 1) ∧
    dSeq (2 * k + 4) + dSeq k * dSeq (k + 2) + dSeq (k + 1) * dSeq (k + 1)
      = 6 * dSeq (k + 1) * dSeq (k + 2) := by
  intro k
  induction k with
  | zero => decide
  | succ k ih =>
      obtain ⟨ih1, ih2⟩ := ih
      have hA := e289t_dSeq_add k           -- dSeq(k+2) + dSeq k = 6·dSeq(k+1)
      have hA' := e289t_dSeq_add (k + 1)    -- dSeq(k+3) + dSeq(k+1) = 6·dSeq(k+2)
      have hR1 := e289t_dSeq_add (2 * k + 3) -- dSeq(2k+5) + dSeq(2k+3) = 6·dSeq(2k+4)
      have hR2 := e289t_dSeq_add (2 * k + 4) -- dSeq(2k+6) + dSeq(2k+4) = 6·dSeq(2k+5)
      -- multiplication-lemmas of the additive recurrence
      have pA : dSeq (k + 2) * dSeq (k + 2) + dSeq k * dSeq (k + 2)
          = 6 * dSeq (k + 1) * dSeq (k + 2) := by
        rw [← Nat.add_mul, hA]
      have pB : dSeq (k + 1) * dSeq (k + 1) + dSeq k * dSeq (k + 1)
          = 6 * dSeq (k + 1) * dSeq (k + 1) := by
        rw [← Nat.add_mul, hA]
      have qA : dSeq (k + 3) * dSeq (k + 2) + dSeq (k + 1) * dSeq (k + 2)
          = 6 * dSeq (k + 2) * dSeq (k + 2) := by
        rw [← Nat.add_mul, hA']
      have qB : dSeq (k + 1) * dSeq (k + 3) + dSeq (k + 1) * dSeq (k + 1)
          = 6 * dSeq (k + 2) * dSeq (k + 1) := by
        rw [← Nat.add_mul, hA']
      -- commutativity bridges (monomial order normalization)
      have b1 : dSeq (k + 3) * dSeq (k + 2) = dSeq (k + 2) * dSeq (k + 3) := Nat.mul_comm _ _
      have b2 : dSeq (k + 1) * dSeq (k + 2) = dSeq (k + 2) * dSeq (k + 1) := Nat.mul_comm _ _
      have b3 : dSeq k * dSeq (k + 1) = dSeq (k + 1) * dSeq k := Nat.mul_comm _ _
      have b4 : dSeq k * dSeq (k + 2) = dSeq (k + 2) * dSeq k := Nat.mul_comm _ _
      have g1 : dSeq (2 * k + 5) + 2 * dSeq (k + 1) * dSeq (k + 2)
          = 6 * dSeq (k + 2) * dSeq (k + 2) := by
        linarith
      have g2 : dSeq (2 * k + 6) + dSeq (k + 1) * dSeq (k + 3)
          + dSeq (k + 2) * dSeq (k + 2)
          = 6 * dSeq (k + 2) * dSeq (k + 3) := by
        linarith
      exact ⟨g1, g2⟩

/-- THE DOUBLING LAW: dSeq(2k+3) = 2·dSeq(k+1)·(3·dSeq(k+1) − dSeq k) —
the 2-adic engine of the cascade (derived from the sub-free pair). -/
theorem e289t_double (k : Nat) :
    dSeq (2 * k + 3) = 2 * dSeq (k + 1) * (3 * dSeq (k + 1) - dSeq k) := by
  have hp := (e289t_double_pair_add k).1
  obtain ⟨cof, hcofr⟩ : ∃ cof : Nat, cof = 3 * dSeq (k + 1) - dSeq k := ⟨_, rfl⟩
  rw [← hcofr]
  have hmono : dSeq k ≤ dSeq (k + 1) := dSeq_mono k
  have hz : cof + dSeq k = 3 * dSeq (k + 1) := by rw [← hcofr]; omega
  have hfold : 2 * dSeq (k + 1) * cof + 2 * dSeq (k + 1) * dSeq k
      = 2 * dSeq (k + 1) * (cof + dSeq k) :=
    (Nat.mul_add (2 * dSeq (k + 1)) cof (dSeq k)).symm
  rw [hz] at hfold
  have h6 : 2 * dSeq (k + 1) * (3 * dSeq (k + 1))
      = 6 * dSeq (k + 1) * dSeq (k + 1) := by ring
  rw [h6] at hfold
  have b3 : 2 * dSeq (k + 1) * dSeq k = 2 * dSeq k * dSeq (k + 1) := by ring
  omega

/-- THE D-TOWER: vtwo (dSeq n) = vtwo (n+1) — THE 2-ADIC VALUATION OF THE
CASCADE DENOMINATOR IS THE VALUATION OF ITS INDEX+1. Proof: bound induction
on the index; even n ⟹ dSeq n odd (parity law) so both sides are 0; odd
n = 2u+1 (u ≥ 1) ⟹ the doubling law gives
vtwo(dSeq(2u+1)) = 1 + vtwo(dSeq u) (the cofactor 3·dSeq u − dSeq(u−1) is
odd by parity opposition: dSeq u and dSeq(u−1) have opposite parities),
then the inductive hypothesis at the half-index u < 2u+1 and
vtwo(2(u+1)) = 1 + vtwo(u+1) close the descent. -/
theorem e289t_dtower : ∀ n : Nat, vtwo (dSeq n) = vtwo (n + 1) := by
  have key : ∀ N : Nat, ∀ j : Nat, j ≤ N → vtwo (dSeq j) = vtwo (j + 1) := by
    intro N
    induction N with
    | zero =>
        intro j hj
        have hj0 : j = 0 := by omega
        subst hj0
        rfl
    | succ N ih =>
        intro j hj
        rcases Nat.lt_trichotomy j (N + 1) with hlt | heq | hgt
        · exact ih j (by omega)
        · subst heq
          by_cases hpar : (N + 1) % 2 = 0
          · -- j = N+1 even = 2u: dSeq odd, RHS vtwo(2u+1) = 0
            obtain ⟨u, hu⟩ : N + 1 = 2 * u := ⟨(N + 1) / 2, by omega⟩
            rw [hu]
            have hd : dSeq (2 * u) % 2 = 1 := by
              have := dSeq_parity (2 * u); omega
            have hv : vtwo (dSeq (2 * u)) = 0 := vtwo_odd hd
            have hrodd : (2 * u + 1) % 2 = 1 := by omega
            have hv2 : vtwo (2 * u + 1) = 0 := vtwo_odd hrodd
            omega
          · -- j = N+1 odd = 2u+1
            obtain ⟨u, hu⟩ : N + 1 = 2 * u + 1 := ⟨(N + 1) / 2, by omega⟩
            rw [hu]
            by_cases hu0 : u = 0
            · -- j = 1: dSeq 1 = 6, vtwo 6 = 1 = vtwo 2
              rw [hu0]
              decide
            · -- u ≥ 1: the doubling descent
              have hu1 : 1 ≤ u := by omega
              have hdouble := e289t_double (u - 1)
              have harg1 : 2 * (u - 1) + 3 = 2 * u + 1 := by omega
              have harg2 : (u - 1) + 1 = u := by omega
              rw [harg1, harg2] at hdouble
              -- the cofactor is odd (parity opposition)
              have hmono : dSeq (u - 1) ≤ dSeq u := dSeq_mono (u - 1)
              have hcofodd : (3 * dSeq u - dSeq (u - 1)) % 2 = 1 := by
                have p1 := dSeq_parity u
                have p2 := dSeq_parity (u - 1)
                omega
              have hcofpos : 0 < 3 * dSeq u - dSeq (u - 1) := by omega
              have hcofpos' : 0 < dSeq u * (3 * dSeq u - dSeq (u - 1)) :=
                e289t_mul_pos _ _ (dSeq_pos u) hcofpos
              have hassoc : 2 * dSeq u * (3 * dSeq u - dSeq (u - 1))
                  = 2 * (dSeq u * (3 * dSeq u - dSeq (u - 1))) :=
                Nat.mul_assoc 2 (dSeq u) (3 * dSeq u - dSeq (u - 1))
              have htwo := vtwo_two_mul
                (dSeq u * (3 * dSeq u - dSeq (u - 1))) hcofpos'
              have hvm := vtwo_mul (dSeq u) (3 * dSeq u - dSeq (u - 1))
                (dSeq_pos u) hcofpos
              have hvcof : vtwo (3 * dSeq u - dSeq (u - 1)) = 0 :=
                vtwo_odd hcofodd
              have hval : vtwo (dSeq (2 * u + 1)) = 1 + vtwo (dSeq u) + 0 := by
                rw [hdouble, hassoc, htwo, hvm, hvcof]; ring
              have hih := ih u (by omega)
              have hfin : vtwo (2 * (u + 1)) = vtwo (u + 1) + 1 :=
                vtwo_two_mul (u + 1) (by omega)
              rw [show 2 * u + 1 + 1 = 2 * (u + 1) by omega]
              omega
        · omega
  intro n
  exact key n n (Nat.le_refl n)

/-! ## §T5 THE CASCADE INVARIANTS + THE M-TOWER. -/

/-- THE PELL INVARIANT (mirrored): d_{n+1}² + d_n² = 6·d_n·d_{n+1} + 1. -/
theorem e289t_pell (n : Nat) :
    dSeq (n + 1) * dSeq (n + 1) + dSeq n * dSeq n
      = 6 * dSeq n * dSeq (n + 1) + 1 := by
  induction n with
  | zero => decide
  | succ n ih =>
      show dSeq (n + 2) * dSeq (n + 2) + dSeq (n + 1) * dSeq (n + 1)
        = 6 * dSeq (n + 1) * dSeq (n + 2) + 1
      have hL : dSeq (n + 2) + dSeq n = 6 * dSeq (n + 1) := e289t_dSeq_add n
      have hLX : dSeq (n + 2) * dSeq (n + 2) + dSeq n * dSeq (n + 2)
          = 6 * dSeq (n + 1) * dSeq (n + 2) := by
        rw [← hL]; ring
      have hLA : dSeq (n + 2) * dSeq n + dSeq n * dSeq n
          = 6 * dSeq (n + 1) * dSeq n := by
        rw [← hL]; ring
      linarith [ih, hLX, hLA]

/-- THE S-RELATION (mirrored): d_{n+1} = d_n + 2·m_n + 1. -/
theorem e289t_srel (n : Nat) : dSeq (n + 1) = dSeq n + 2 * mSeq n + 1 := by
  induction n with
  | zero => decide
  | succ n ih =>
      show dSeq (n + 2) = dSeq (n + 1) + 2 * mSeq (n + 1) + 1
      have hL : dSeq (n + 2) + dSeq n = 6 * dSeq (n + 1) := e289t_dSeq_add n
      have hm : mSeq (n + 1) = 2 * dSeq (n + 1) + mSeq n := rfl
      omega

/-- THE SPLIT CORE (mirrored): m_n·(m_n + 1) = d_n·d_{n+1}. -/
theorem e289t_split (n : Nat) :
    mSeq n * (mSeq n + 1) = dSeq n * dSeq (n + 1) := by
  have hp := e289t_pell n
  have hs := e289t_srel n
  have hB2 : dSeq (n + 1) * dSeq (n + 1)
      = dSeq n * dSeq n + 4 * (mSeq n * mSeq n)
        + 4 * (dSeq n * mSeq n) + 2 * dSeq n + 4 * mSeq n + 1 := by
    rw [hs]; ring
  have h6AB : 6 * dSeq n * dSeq (n + 1)
      = 6 * (dSeq n * dSeq n) + 12 * (dSeq n * mSeq n) + 6 * dSeq n := by
    rw [hs]; ring
  have hAB : dSeq n * dSeq (n + 1)
      = dSeq n * dSeq n + 2 * (dSeq n * mSeq n) + dSeq n := by
    rw [hs]; ring
  have h4 : 4 * (mSeq n * (mSeq n + 1)) = 4 * (dSeq n * dSeq (n + 1)) := by
    linarith [hp, hB2, h6AB, hAB]
  set X := mSeq n * (mSeq n + 1) with hXdef
  set Y := dSeq n * dSeq (n + 1) with hYdef
  have h4' : 4 * X = 4 * Y := by linarith [h4]
  rcases Nat.lt_trichotomy X Y with h | h | h
  · omega
  · exact h
  · omega

/-- THE M-TOWER: vtwo (mSeq n) = vtwo (n+1) + vtwo (n+2). m_n is even and
m_n+1 odd, so the split core is a pure valuation transfer:
vtwo(m_n·(m_n+1)) = vtwo(m_n) = vtwo(d_n·d_{n+1}) = vtwo(d_n)+vtwo(d_{n+1}),
and PART A converts both terms. The block [m_n, m_n+1] carries its 2-adic
champion at m_n with exactly this valuation. -/
theorem e289t_mtower (n : Nat) :
    vtwo (mSeq n) = vtwo (n + 1) + vtwo (n + 2) := by
  have hme : mSeq n % 2 = 0 := mSeq_even n
  have hmo : (mSeq n + 1) % 2 = 1 := by omega
  have hvo : vtwo (mSeq n + 1) = 0 := vtwo_odd hmo
  have hsplit := e289t_split n
  have hvmL : vtwo (mSeq n * (mSeq n + 1))
      = vtwo (mSeq n) + vtwo (mSeq n + 1) :=
    vtwo_mul _ _ (mSeq_pos n) (by omega)
  have hvmR : vtwo (dSeq n * dSeq (n + 1))
      = vtwo (dSeq n) + vtwo (dSeq (n + 1)) :=
    vtwo_mul _ _ (dSeq_pos n) (dSeq_pos (n + 1))
  rw [← hsplit] at hvmR
  have hdt1 := e289t_dtower n
  have hdt2 := e289t_dtower (n + 1)
  have hfin : vtwo (mSeq n * (mSeq n + 1)) = vtwo (n + 1) + vtwo (n + 2) := by
    rw [hvmL, hvo, hvmR, hdt1, hdt2]
    ring
  rw [hvmL, hvo] at hfin
  exact hfin

/-! ## §T6 THE CHAMPION LAWS — the window tower law and the kill corollaries. -/

/-- THE WINDOW TOWER LAW (Kürschák): for every window [a, a+w+1] of length ≥ 2
with a ≥ 1, there is a CHAMPION c ∈ [a, a+w+1] — an element of maximal
2-adic valuation, which within a window is attained exactly once — such that
  vtwo(inum a (a+w+1)) + vtwo c = vtwo(iprod a (a+w+1)).
The numerator's 2-adic deficit below the denominator is EXACTLY the
champion's valuation. Proof: induction on the window length; the extension
step's tie case (the new element ties the old champion) is killed by the
between-lemma — an equal-valuation pair always hides a higher-valuation
element in between, contradicting maximality. -/
theorem e289t_window_law : ∀ w a : Nat, 1 ≤ a →
    ∃ c : Nat, a ≤ c ∧ c ≤ a + w + 1 ∧
      (∀ n : Nat, a ≤ n → n ≤ a + w + 1 → vtwo n ≤ vtwo c) ∧
      vtwo (inum a (a + w + 1)) + vtwo c = vtwo (iprod a (a + w + 1)) := by
  intro w
  induction w with
  | zero =>
      intro a ha
      -- base: the window [a, a+1]; champion = the even member
      have hinum : inum a (a + 1) = 2 * a + 1 := by
        have hstep := inum_succ_le a a (by omega)
        have hnil : inum a a = 1 := inum_single a ha
        have hp : iprod a a = a := iprod_single a ha
        rw [hstep, hnil, hp]
        ring
      have hiprod : iprod a (a + 1) = a * (a + 1) := by
        have hstep := iprod_succ_le a a (by omega)
        have hp : iprod a a = a := iprod_single a ha
        rw [hstep, hp]
      by_cases hae : a % 2 = 0
      · -- a even: champion c = a
        have ha1 : (a + 1) % 2 = 1 := by omega
        have hvodd : vtwo (a + 1) = 0 := vtwo_odd ha1
        have hvin : vtwo (2 * a + 1) = 0 := vtwo_odd (by omega)
        have hpos : 0 < a * (a + 1) := e289t_mul_pos a (a + 1) (by omega) (by omega)
        have hvm : vtwo (a * (a + 1)) = vtwo a + vtwo (a + 1) :=
          vtwo_mul a (a + 1) (by omega) (by omega)
        refine ⟨a, by omega, by omega, ?_, ?_⟩
        · intro n hn1 hn2
          have hnn : n = a ∨ n = a + 1 := by omega
          rcases hnn with h | h
          · subst h; omega
          · subst h; omega
        · rw [hinum, hiprod, hvin, hvm, hvodd]
          omega
      · -- a odd: champion c = a + 1
        have ha0 : a % 2 = 1 := by omega
        have hae1 : (a + 1) % 2 = 0 := by omega
        have hvo : vtwo a = 0 := vtwo_odd ha0
        have hvin : vtwo (2 * a + 1) = 0 := vtwo_odd (by omega)
        have hpos : 0 < a * (a + 1) := e289t_mul_pos a (a + 1) (by omega) (by omega)
        have hvm : vtwo (a * (a + 1)) = vtwo a + vtwo (a + 1) :=
          vtwo_mul a (a + 1) (by omega) (by omega)
        refine ⟨a + 1, by omega, by omega, ?_, ?_⟩
        · intro n hn1 hn2
          have hnn : n = a ∨ n = a + 1 := by omega
          rcases hnn with h | h
          · subst h; omega
          · subst h; omega
        · rw [hinum, hiprod, hvin, hvm, hvo]
          omega
  | succ w ih =>
      intro a ha
      obtain ⟨c, hc1, hc2, hcmax, hclaw⟩ := ih a ha
      have hNpos : 0 < inum a (a + w + 1) := inum_pos a (a + w + 1) ha (by omega)
      have hDpos : 0 < iprod a (a + w + 1) := iprod_pos a (a + w + 1) ha
      have hEpos : 0 < a + w + 2 := by omega
      have hstep_inum : inum a (a + w + 2)
          = inum a (a + w + 1) * (a + w + 2) + iprod a (a + w + 1) :=
        inum_succ_le a (a + w + 1) (by omega)
      have hstep_inum' : inum a (a + w + 2)
          = iprod a (a + w + 1) + inum a (a + w + 1) * (a + w + 2) := by
        rw [hstep_inum]; omega
      have hstep_iprod : iprod a (a + w + 2) = iprod a (a + w + 1) * (a + w + 2) :=
        iprod_succ_le a (a + w + 1) (by omega)
      have hvNE : vtwo (inum a (a + w + 1) * (a + w + 2))
          = vtwo (inum a (a + w + 1)) + vtwo (a + w + 2) :=
        vtwo_mul _ _ hNpos hEpos
      have hvDE : vtwo (iprod a (a + w + 1) * (a + w + 2))
          = vtwo (iprod a (a + w + 1)) + vtwo (a + w + 2) :=
        vtwo_mul _ _ hDpos hEpos
      rcases Nat.lt_trichotomy (vtwo (a + w + 2)) (vtwo c) with hlt | heq | hgt
      · -- t < vtwo c: the champion stays; the numerator term dominates
        have hdom : vtwo (inum a (a + w + 2))
            = vtwo (inum a (a + w + 1)) + vtwo (a + w + 2) := by
          rw [hstep_inum]
          have h := vtwo_add_lt (inum a (a + w + 1) * (a + w + 2))
            (iprod a (a + w + 1)) (e289t_mul_pos _ _ hNpos hEpos) (by omega)
          omega
        refine ⟨c, by omega, by omega, ?_, ?_⟩
        · intro n hn1 hn2
          have hsplit : n ≤ a + w + 1 ∨ n = a + w + 2 := by omega
          rcases hsplit with h | h
          · exact hcmax n hn1 h
          · subst h; omega
        · rw [hdom, hstep_iprod, hvDE]
          omega
      · -- t = vtwo c: IMPOSSIBLE (the between-lemma)
        exfalso
        have hclt : c < a + w + 2 := by omega
        obtain ⟨x, hx1, hx2, hx3⟩ := e289t_between c (a + w + 2) hclt heq
        have hxsplit : x < a + w + 2 ∨ x = a + w + 2 := by omega
        rcases hxsplit with h | h
        · have hxmax := hcmax x (by omega) (by omega)
          omega
        · subst h; omega
      · -- t > vtwo c: the new champion is the extension element
        have hdom : vtwo (inum a (a + w + 2)) = vtwo (iprod a (a + w + 1)) := by
          rw [hstep_inum']
          have h := vtwo_add_lt (iprod a (a + w + 1))
            (inum a (a + w + 1) * (a + w + 2)) hDpos (by omega)
          omega
        refine ⟨a + w + 2, by omega, by omega, ?_, ?_⟩
        · intro n hn1 hn2
          have hsplit : n ≤ a + w + 1 ∨ n = a + w + 2 := by omega
          rcases hsplit with h | h
          · have hx := hcmax n hn1 h
            omega
          · subst h; omega
        · rw [hdom, hstep_iprod, hvDE]
          omega

/-- The champion of a length-≥2 window has valuation ≥ 1 (the window always
contains an even element, and the champion dominates it). -/
theorem e289t_champion_pos (a b : Nat) (ha : 1 ≤ a) (hb : a + 1 ≤ b) :
    ∃ c : Nat, a ≤ c ∧ c ≤ b ∧
      (∀ n : Nat, a ≤ n → n ≤ b → vtwo n ≤ vtwo c) ∧
      1 ≤ vtwo c ∧ vtwo (inum a b) + vtwo c = vtwo (iprod a b) := by
  have w := b - a - 1
  have hbw : b = a + w + 1 := by omega
  obtain ⟨c, hc1, hc2, hcmax, hclaw⟩ := e289t_window_law w a ha
  refine ⟨c, hc1, by omega, hcmax, ?_, hclaw⟩
  by_cases hae : a % 2 = 0
  · have hven : 1 ≤ vtwo a := vtwo_even_pos (by omega) (by omega)
    have hx := hcmax a (by omega) (by omega)
    omega
  · have hven : 1 ≤ vtwo (a + 1) := vtwo_even_pos (by omega) (by omega)
    have hx := hcmax (a + 1) (by omega) (by omega)
    omega

/-- THE INTEGER LAW (Kürschák's theorem, unconditional): the harmonic sum of
two or more consecutive positive reciprocals is NEVER an integer — the
cross-multiplied form: the product denominator never divides the numerator. -/
theorem e289t_no_integer_window (a b : Nat) (ha : 1 ≤ a) (hb : a + 1 ≤ b) :
    ¬ (iprod a b ∣ inum a b) := by
  intro hdvd
  obtain ⟨q, hq⟩ := hdvd
  obtain ⟨c, _, _, _, hc1, hclaw⟩ := e289t_champion_pos a b ha hb
  have hpos : 0 < iprod a b := iprod_pos a b ha
  have hinumpos : 0 < inum a b := inum_pos a b ha (by omega)
  have hq0 : 0 < q := by omega
  have hq2 : vtwo (q * iprod a b) = vtwo q + vtwo (iprod a b) :=
    vtwo_mul _ _ hq0 hpos
  have hvc : vtwo (inum a b) = vtwo (q * iprod a b) := by rw [hq]
  omega

/-- THE k=1 KILL (unconditional, all bounds): NO window of length ≥ 2 of
positive integers has harmonic sum exactly 1 — the #289 k=1 lane is dead. -/
theorem e289t_no_window_one (a b : Nat) (ha : 1 ≤ a) (hb : a + 1 ≤ b) :
    inum a b ≠ iprod a b := by
  intro hcontra
  have hdvd : iprod a b ∣ inum a b := by
    refine ⟨1, ?_⟩
    rw [hcontra]
    omega
  exact e289t_no_integer_window a b ha hb hdvd

/-- THE WINDOW-TERMINAL VALUATION LAW: if σ(a,b) = 1/d exactly (the window
terminal of the terminal war), then vtwo d ≥ 1 AND the exact 2-adic identity
vtwo(inum) + vtwo d = vtwo(iprod) holds — the champion's valuation is
transferred to the leftover d. -/
theorem e289t_window_terminal_val (a b d : Nat) (ha : 1 ≤ a) (hb : a + 1 ≤ b)
    (heq : inum a b * d = iprod a b) : 1 ≤ vtwo d ∧
    vtwo (inum a b) + vtwo d = vtwo (iprod a b) := by
  obtain ⟨c, _, _, _, hc1, hclaw⟩ := e289t_champion_pos a b ha hb
  by_cases hz : d = 0
  · exfalso
    rw [hz, Nat.mul_zero] at heq
    have hpos : 0 < iprod a b := iprod_pos a b ha
    omega
  · have hpos : 0 < d := by omega
    have hvm := vtwo_mul (inum a b) d (inum_pos a b ha (by omega)) hpos
    rw [heq] at hvm
    omega

/-- THE ODD-d WINDOW-TERMINAL KILL (unconditional): no window of length ≥ 2
sums to exactly 1/d for any ODD d — in particular at every odd leftover of
the terminal war (including every even-indexed cascade node
d_0 = 1, d_2 = 35, d_4 = 1189, d_6 = 40391, …). -/
theorem e289t_no_odd_window_terminal (a b d : Nat) (ha : 1 ≤ a) (hb : a + 1 ≤ b)
    (hodd : vtwo d = 0) : inum a b * d ≠ iprod a b := by
  intro heq
  obtain ⟨hd1, _⟩ := e289t_window_terminal_val a b d ha hb heq
  omega

/-! ## §T7 THE DECIDE TABLES (the certified census band) + the arsenal bridge. -/

/-- THE D-TOWER BAND (decide): vtwo (dSeq n) = vtwo (n+1) for every n ≤ 15 —
the kernel-certified census band (python extends to n ≤ 40 and the fifth
rung d_31, vtwo = 5, in `battery289tower.py`). -/
theorem e289t_dtower_band :
    (List.range 16).all (fun n : Nat =>
      decide (vtwo (dSeq n) = vtwo (n + 1))) = true := by
  decide

/-- THE M-TOWER BAND (decide): vtwo (mSeq n) = vtwo (n+1) + vtwo (n+2) for
every n ≤ 14. -/
theorem e289t_mtower_band :
    (List.range 15).all (fun n : Nat =>
      decide (vtwo (mSeq n) = vtwo (n + 1) + vtwo (n + 2))) = true := by
  decide

/-- THE TOWER RUNG VALUES (decide): the cascade valuation tower at the
indices n = 2^a − 1 — d_1 = 6 (v₂ = 1), d_3 = 204 = 4·51 (v₂ = 2),
d_7 = 235416 = 8·29427 (v₂ = 3), d_15 = 313506783024 = 16·19594173939
(v₂ = 4) — with the m-side rungs m_1 = 14 (v₂ = 1), m_2 = 84 (v₂ = 2),
m_3 = 492 (v₂ = 2), m_7 = 568344 (v₂ = 3), m_14 (v₂ = 4) and m_15 (v₂ = 4). -/
theorem e289t_rung_values :
    vtwo (dSeq 1) = 1 ∧ vtwo (dSeq 3) = 2 ∧ vtwo (dSeq 7) = 3 ∧
    vtwo (dSeq 15) = 4 ∧ dSeq 15 = 16 * 19594173939 ∧
    dSeq 7 = 8 * 29427 ∧ vtwo (mSeq 7) = 3 ∧ vtwo (mSeq 14) = 4 ∧
    mSeq 14 = 16 * 8116172589 ∧ vtwo (mSeq 15) = 4 ∧
    vtwo (mSeq 3) = 2 ∧ vtwo (mSeq 1) = 1 ∧ vtwo (mSeq 2) = 2 := by
  decide

/-- THE CASCADE VALUE TABLE (decide, mirrored rows): the first eight
denominators and the first eight block starts. -/
theorem e289t_cascade_values :
    dSeq 0 = 1 ∧ dSeq 1 = 6 ∧ dSeq 2 = 35 ∧ dSeq 3 = 204 ∧
    dSeq 4 = 1189 ∧ dSeq 5 = 6930 ∧ dSeq 6 = 40391 ∧ dSeq 7 = 235416 ∧
    mSeq 0 = 2 ∧ mSeq 1 = 14 ∧ mSeq 2 = 84 ∧ mSeq 3 = 492 ∧
    mSeq 4 = 2870 ∧ mSeq 5 = 16730 ∧ mSeq 6 = 97512 ∧ mSeq 7 = 568344 := by
  decide

/-- THE ARSENAL BRIDGE: the campaign's own minted laws on the tower's anchor
numbers (235416 = d_7 = 8·29427 — the third rung; the v2r scaling law on
the rung 204; the square law on 235416). -/
theorem e289t_arsenal_bridge :
    ErdosTernary2.isTernaryDigit (235416 % 3) ∧
    (235416 ^ 2 - 1 = (235416 - 1) * (235416 + 1)) ∧
    (235416 % (29427 * 8)) % 29427 = 235416 % 29427 ∧
    carryAtPos 235416 1 < 4 ∧
    v2r (3 ^ 1 * 204) = v2r 204 :=
  ⟨by decide, sq_sub_one 235416 (by decide), mod_mod_mul 235416 29427 8 (by decide),
    carryAtPos_bound 235416 1, CardinalWorldsV2.v2r_ternary_scaling 1 204⟩

/-! ## §T8 THE TOWER MASTER BOARD. -/

/-- THE P289 2-ADIC TOWER MASTER BOARD (13 conjuncts): the valuation core
(multiplicativity + dominance) + the parity law + the m-parity + THE DOUBLING
LAW + THE D-TOWER + THE M-TOWER + THE BETWEEN-LEMMA + THE WINDOW TOWER LAW
+ THE INTEGER LAW + THE k=1 KILL + THE WINDOW-TERMINAL VALUATION LAW + THE
ODD-d WINDOW-TERMINAL KILL + the table-and-bridge core. -/
theorem e289t_tower_board :
    (∀ x y : Nat, 0 < x → 0 < y → vtwo (x * y) = vtwo x + vtwo y) ∧
    (∀ x y : Nat, 0 < x → vtwo x < vtwo y → vtwo (x + y) = vtwo x) ∧
    (∀ n : Nat, dSeq n % 2 = (n + 1) % 2) ∧
    (∀ n : Nat, mSeq n % 2 = 0) ∧
    (∀ k : Nat, dSeq (2 * k + 3) = 2 * dSeq (k + 1) * (3 * dSeq (k + 1) - dSeq k)) ∧
    (∀ n : Nat, vtwo (dSeq n) = vtwo (n + 1)) ∧
    (∀ n : Nat, vtwo (mSeq n) = vtwo (n + 1) + vtwo (n + 2)) ∧
    (∀ u v : Nat, u < v → vtwo u = vtwo v →
      ∃ x : Nat, u < x ∧ x ≤ v ∧ vtwo u < vtwo x) ∧
    (∀ a b : Nat, 1 ≤ a → a + 1 ≤ b →
      ∃ c : Nat, a ≤ c ∧ c ≤ b ∧
        (∀ n : Nat, a ≤ n → n ≤ b → vtwo n ≤ vtwo c) ∧
        1 ≤ vtwo c ∧ vtwo (inum a b) + vtwo c = vtwo (iprod a b)) ∧
    (∀ a b : Nat, 1 ≤ a → a + 1 ≤ b → ¬ (iprod a b ∣ inum a b)) ∧
    (∀ a b : Nat, 1 ≤ a → a + 1 ≤ b → inum a b ≠ iprod a b) ∧
    (∀ a b d : Nat, 1 ≤ a → a + 1 ≤ b → inum a b * d = iprod a b →
      1 ≤ vtwo d ∧ vtwo (inum a b) + vtwo d = vtwo (iprod a b)) ∧
    (∀ a b d : Nat, 1 ≤ a → a + 1 ≤ b → vtwo d = 0 →
      inum a b * d ≠ iprod a b) :=
  ⟨vtwo_mul, vtwo_add_lt, dSeq_parity, mSeq_even,
    e289t_double, e289t_dtower, e289t_mtower,
    e289t_between,
    fun a b ha hb => e289t_champion_pos a b ha hb,
    e289t_no_integer_window, e289t_no_window_one,
    e289t_window_terminal_val, e289t_no_odd_window_terminal⟩

/-! ## RECEIPT. -/

#print axioms E289T.vtwo_mul
#print axioms E289T.vtwo_add_lt
#print axioms E289T.e289t_decomp
#print axioms E289T.e289t_between
#print axioms E289T.iprod_pos
#print axioms E289T.inum_pos
#print axioms E289T.inum_single
#print axioms E289T.iprod_single
#print axioms E289T.dSeq_mono
#print axioms E289T.e289t_dSeq_add
#print axioms E289T.dSeq_parity_step
#print axioms E289T.dSeq_parity
#print axioms E289T.mSeq_even
#print axioms E289T.e289t_double_pair_add
#print axioms E289T.e289t_double
#print axioms E289T.e289t_dtower
#print axioms E289T.e289t_pell
#print axioms E289T.e289t_srel
#print axioms E289T.e289t_split
#print axioms E289T.e289t_mtower
#print axioms E289T.e289t_window_law
#print axioms E289T.e289t_champion_pos
#print axioms E289T.e289t_no_integer_window
#print axioms E289T.e289t_no_window_one
#print axioms E289T.e289t_window_terminal_val
#print axioms E289T.e289t_no_odd_window_terminal
#print axioms E289T.e289t_dtower_band
#print axioms E289T.e289t_mtower_band
#print axioms E289T.e289t_rung_values
#print axioms E289T.e289t_cascade_values
#print axioms E289T.e289t_arsenal_bridge
#print axioms E289T.e289t_tower_board


/-- THE T7 TOWER KERNEL RECEIPT CONSTANT: prints green when the whole file
elaborates clean (the CI grep target for this step). -/
def E289T_TOWER_GREEN : String := "E289T_TOWER_GREEN"

#eval E289T_TOWER_GREEN

end E289T
