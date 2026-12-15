import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

/-!
# Erdos289Seam — THE k=2 EQUAL-TOWER SEAM KERNEL (T10, P289)

Erdős #289 (verbatim, corpus-erdos / FULL_PROOF_CAMPAIGN/P289/PROOF.md §0):

> Is it true that, for all sufficiently large $k$, there exist finite intervals
> $I_1,\ldots,I_k\subset\mathbb{N}$, distinct, not overlapping or adjacent,
> with $|I_i|\ge 2$ for $1\le i\le k$, such that
> $$1=\sum_{i=1}^k \sum_{n\in I_i}\frac{1}{n}\ ?$$

THE k=2 FRONT, SEAM ROUND (retry3). The banked spine: T7 (`Erdos289Tower.lean`)
the 2-adic tower cell and the k=1 kill; T8 (`Erdos289Descent.lean`) the integer
cell, both collision kills, the equal-tower floor, the cell-top pin, the
unbounded 2-adic exclusion lane; T9 (`Erdos289Paving.lean`) the paving cell and
the doubling laws; the crown round (`Erdos289Crown.lean`) the magnitude/cap
screens. The named surviving remnant: THE EQUAL-TOWER SEAM — the odd core the
2-adic spine cannot touch ([2,3]+[10,11] = 169/165: both cells sit at depth 2,
the odd parts differ).

THIS KERNEL mints the seam's complete equation system, self-contained in pure
core-Lean Nat arithmetic (no Mathlib, no valuation function, no division, no
prime machinery — only decomposition witnesses, cancellation, AC-algebra,
divisibility and congruence). All theorems unconditional and universal over all
parameters; no bounded window is a hypothesis of any main claim; zero sorry.

THE INTEGER CELL (carried over verbatim): for W1 = [a, c], W2 = [e, f],

    famNum a c e f  =  inum a c * iprod e f + inum e f * iprod a c
    famDen a c e f  =  iprod a c * iprod e f

σ(W1) + σ(W2) = famNum / famDen; the k=2 target is EXACTLY famNum = famDen.

THE LAYER MINTED HERE:

1. THE SEAM SPLIT (`e289s_seam_split`) — every window's cell data decomposes
   as iprod = 2^Σ · P (P odd), inum = 2^u · q (q odd), universally.
2. THE TWIN-SEAM SPLIT (`e289s_twin_split`) — for equal towers (the pure
   additive twin condition u1 + Σ2 = u2 + Σ1 — the banked forcing theorem
   makes this necessary for any witness):
       famNum = 2^G · (q1·P2 + q2·P1),   famDen = 2^G · (2^t · (P1·P2)),
   with G = u1 + Σ2 and t the common tower height. The cell factors into the
   2-part and THE SEAM OBJECT Q = q1·P2 + q2·P1 — four odd carriers.
3. THE ODD TERMINAL EQUATION (`e289s_odd_equation`) — famNum = famDen ⟺
   Q = 2^t·(P1·P2). The k=2 kill reduces EXACTLY to this one odd equation;
   the completers are precisely the pairs passing it in the 2-shadow only.
4. THE GRADED SEAM CHAIN (`e289s_chain`) + THE UNBOUNDED SEAM LANE
   (`e289s_lane`) — a witness forces 2^s ∣ Q for every s ≤ t; failure at ANY
   grade (any parameters, no bound) kills. THE Part-C TEMPLATE at the seam.
5. THE CREST (`e289s_crest`) — a witness forces ¬(2^(t+1) ∣ Q): the seam
   valuation is pinned at exactly t (under-crest and over-crest both die).
6. THE MOD-m CELL LANE (`e289s_mod_lane` / `e289s_mod_screen`) — a witness
   forces Q ≡ 2^t·(P1·P2) (mod m) for EVERY modulus m; every m is an
   unbounded computable screen on the odd equation (the odd primes are its
   natural cells — [2,3]+[10,11]: Q = 338, target 330, dies at m = 3).
7. THE SEAM CLASSIFICATION BOARD (`e289s_classification`) — the complete
   necessary package of any twin-tower witness: crest-exact 2-adic profile
   + the odd equation + every mod-m cell simultaneously.
8. Decide anchors for the named completer and the Arsenal bridge.
-/

namespace E289S

/-! ## Part 0 — the pure Nat toolkit (pos, cancellation, divisibility, parity) -/

theorem e289s_pos_mul (x : Nat) (hx : 0 < x) : ∀ y : Nat, 0 < y → 0 < x * y := by
  intro y
  induction y with
  | zero => intro h; omega
  | succ k ih =>
      intro _
      rw [Nat.mul_succ]
      by_cases hk : k = 0
      · omega
      · have hkp : 0 < k := by omega
        have h := ih hkp
        omega

theorem e289s_pow_zero : 2 ^ 0 = 1 := rfl

theorem e289s_pow_succ (k : Nat) : 2 ^ (k + 1) = 2 * 2 ^ k := rfl

theorem e289s_pow_pos (k : Nat) : 0 < 2 ^ k := by
  induction k with
  | zero => rw [e289s_pow_zero]; omega
  | succ j ih =>
      rw [e289s_pow_succ]
      have h2 : 0 < 2 := by omega
      exact e289s_pos_mul 2 h2 (2 ^ j) ih

theorem e289s_pow_add : ∀ (x y : Nat), 2 ^ (x + y) = 2 ^ x * 2 ^ y := by
  intro x y
  induction y with
  | zero => rw [Nat.add_zero, e289s_pow_zero, Nat.mul_one]
  | succ k ih =>
      have hex : x + (k + 1) = x + k + 1 := by omega
      rw [hex, e289s_pow_succ, e289s_pow_succ, ih]
      simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

theorem e289s_prod_ac (x y z w : Nat) : (x * y) * (z * w) = (x * z) * (y * w) := by
  simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

theorem e289s_odd_pos (n : Nat) (h : n % 2 = 1) : 0 < n := by omega

theorem e289s_mul_cancel (k : Nat) (hk : 0 < k) :
    ∀ (x y : Nat), k * x = k * y → x = y := by
  intro x
  induction x with
  | zero =>
      intro y h
      cases y with
      | zero => rfl
      | succ j =>
          have h2 : k * (j + 1) = k * j + k := Nat.mul_succ k j
          omega
  | succ i ih =>
      intro y h
      cases y with
      | zero =>
          have h1 : k * (i + 1) = k * i + k := Nat.mul_succ k i
          omega
      | succ j =>
          have h1 : k * (i + 1) = k * i + k := Nat.mul_succ k i
          have h2 : k * (j + 1) = k * j + k := Nat.mul_succ k j
          have h3 : k * i = k * j := by omega
          have h4 := ih j h3
          omega

theorem e289s_dvd_trans {a b c : Nat} (h1 : a ∣ b) (h2 : b ∣ c) : a ∣ c :=
  match h1, h2 with
  | ⟨x, hx⟩, ⟨y, hy⟩ => ⟨x * y, by rw [hy, hx]; simp [Nat.mul_assoc]⟩

theorem e289s_pow_dvd (s : Nat) : ∀ t : Nat, s ≤ t → 2 ^ s ∣ 2 ^ t := by
  intro t
  induction t with
  | zero =>
      intro h
      have hs : s = 0 := by omega
      rw [hs]
      exact ⟨1, by rw [Nat.mul_one]⟩
  | succ j ih =>
      intro h
      by_cases hsj : s ≤ j
      · have h1 : 2 ^ s ∣ 2 ^ j := ih hsj
        have h2 : 2 ^ j ∣ 2 ^ (j + 1) :=
          ⟨2, by rw [e289s_pow_succ]; simp [Nat.mul_comm]⟩
        exact e289s_dvd_trans h1 h2
      · have hs : s = j + 1 := by omega
        rw [hs]
        exact ⟨1, by rw [Nat.mul_one]⟩

theorem e289s_odd_mul : ∀ (y x : Nat), y % 2 = 1 → x % 2 = 1 → (x * y) % 2 = 1 := by
  intro y
  induction y with
  | zero => intro x h1; omega
  | succ j ih =>
      intro x h1 h2
      by_cases hj : j % 2 = 0
      · have hr : x * (j + 1) = x * j + x := Nat.mul_succ x j
        have hd : ∃ d : Nat, j = 2 * d := ⟨j / 2, by omega⟩
        match hd with
        | ⟨d, hd'⟩ =>
            have hmul : x * j = 2 * (x * d) := by
              rw [hd']; simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
            have hA : x * (j + 1) = 2 * (x * d) + x := by rw [hr, hmul]
            omega
      · omega

/-! ## Part 1 — the decomposition engine (fuel induction, no valuation function) -/

theorem e289s_decomp_fuel : ∀ (fuel n : Nat), n ≤ fuel → 0 < n →
    ∃ k w : Nat, n = 2 ^ k * w ∧ w % 2 = 1 := by
  intro fuel
  induction fuel with
  | zero => intro n hn hpos; omega
  | succ g ih =>
      intro n hn hpos
      by_cases hmod : n % 2 = 1
      · exact ⟨0, n, by rw [e289s_pow_zero, Nat.one_mul], hmod⟩
      · have hmod0 : n % 2 = 0 := by omega
        have hdiv : n / 2 * 2 = n := by omega
        have hmpos : 0 < n / 2 := by omega
        have hmle : n / 2 ≤ g := by omega
        match ih (n / 2) hmle hmpos with
        | ⟨k, w, hw1, hw2⟩ =>
            refine ⟨k + 1, w, ?_, hw2⟩
            calc n = n / 2 * 2 := by omega
              _ = (2 ^ k * w) * 2 := by rw [hw1]
              _ = 2 * (2 ^ k * w) := by simp [Nat.mul_comm, Nat.mul_assoc, Nat.mul_left_comm]
              _ = (2 * 2 ^ k) * w := by simp [Nat.mul_comm, Nat.mul_assoc, Nat.mul_left_comm]
              _ = 2 ^ (k + 1) * w := by rw [e289s_pow_succ]

theorem e289s_decomp (n : Nat) (h : 0 < n) :
    ∃ k w : Nat, n = 2 ^ k * w ∧ w % 2 = 1 :=
  e289s_decomp_fuel n n (Nat.le_refl n) h

/-! ## Part 2 — the window cell (iprod / inum) -/

def iprod : Nat → Nat → Nat
  | _, 0 => 1
  | a, b + 1 => if a ≤ b + 1 then (b + 1) * iprod a b else 1

def inum : Nat → Nat → Nat
  | _, 0 => 0
  | a, b + 1 => if a ≤ b + 1 then (b + 1) * inum a b + iprod a b else 0

theorem e289s_iprod_pos : ∀ (a b : Nat), 0 < iprod a b := by
  intro a b
  induction b with
  | zero => simp only [iprod]; omega
  | succ j ih =>
      by_cases hle : a ≤ j + 1
      · have hrw : iprod a (j + 1) = (j + 1) * iprod a j := by
          simp only [iprod]
          rw [if_pos hle]
        rw [hrw]
        have hpj : 0 < j + 1 := by omega
        exact e289s_pos_mul (j + 1) hpj (iprod a j) ih
      · have hrw : iprod a (j + 1) = 1 := by
          simp only [iprod]
          rw [if_neg hle]
        rw [hrw]; omega

theorem e289s_iprod_nil : ∀ (b a : Nat), b < a → iprod a b = 1 := by
  intro b
  induction b with
  | zero => intro a h; simp only [iprod]
  | succ j ih =>
      intro a h
      have hnf : ¬ (a ≤ j + 1) := by omega
      simp only [iprod]
      rw [if_neg hnf]

theorem e289s_inum_nil : ∀ (b a : Nat), b < a → inum a b = 0 := by
  intro b
  induction b with
  | zero => intro a h; simp only [inum]
  | succ j ih =>
      intro a h
      have hnf : ¬ (a ≤ j + 1) := by omega
      simp only [inum]
      rw [if_neg hnf]

theorem e289s_inum_pos (a : Nat) (ha : 1 ≤ a) : ∀ b : Nat, a ≤ b → 0 < inum a b := by
  intro b
  induction b with
  | zero => intro h; omega
  | succ j ih =>
      intro h
      by_cases hle : a ≤ j
      · have hrw : inum a (j + 1) = (j + 1) * inum a j + iprod a j := by
          simp only [inum]
          rw [if_pos h]
        have h1 : 0 < inum a j := ih hle
        have h2 : 0 < iprod a j := e289s_iprod_pos a j
        have hpj : 0 < j + 1 := by omega
        have h3 : 0 < (j + 1) * inum a j := e289s_pos_mul (j + 1) hpj (inum a j) h1
        rw [hrw]; omega
      · have hnil1 : inum a j = 0 := e289s_inum_nil j a (by omega)
        have hnil2 : iprod a j = 1 := e289s_iprod_nil j a (by omega)
        have hrw : inum a (j + 1) = (j + 1) * inum a j + iprod a j := by
          simp only [inum]
          rw [if_pos h]
        rw [hrw, hnil1, hnil2]; omega

/-! ## Part 3 — the family cell -/

def famNum (a c e f : Nat) : Nat := inum a c * iprod e f + inum e f * iprod a c

def famDen (a c e f : Nat) : Nat := iprod a c * iprod e f

/-! THE SEAM SPLIT: every window's cell data factors into 2-power × odd. -/
theorem e289s_seam_split (a c e f : Nat) (ha : 1 ≤ a) (hc : a ≤ c) (he : 1 ≤ e) (hf : e ≤ f) :
    ∃ (Σ1 u1 Σ2 u2 q1 q2 P1 P2 : Nat),
      iprod a c = 2 ^ Σ1 * P1 ∧ P1 % 2 = 1 ∧
      inum a c = 2 ^ u1 * q1 ∧ q1 % 2 = 1 ∧
      iprod e f = 2 ^ Σ2 * P2 ∧ P2 % 2 = 1 ∧
      inum e f = 2 ^ u2 * q2 ∧ q2 % 2 = 1 := by
  have hP1 : 0 < iprod a c := e289s_iprod_pos a c
  have hN1 : 0 < inum a c := e289s_inum_pos a ha c hc
  have hP2 : 0 < iprod e f := e289s_iprod_pos e f
  have hN2 : 0 < inum e f := e289s_inum_pos e he f hf
  match e289s_decomp (iprod a c) hP1, e289s_decomp (inum a c) hN1,
        e289s_decomp (iprod e f) hP2, e289s_decomp (inum e f) hN2 with
  | ⟨Σ1, P1, hI1, hP1o⟩, ⟨u1, q1, hN1', hq1⟩, ⟨Σ2, P2, hI2, hP2o⟩, ⟨u2, q2, hN2', hq2⟩ =>
      exact ⟨Σ1, u1, Σ2, u2, q1, q2, P1, P2,
             hI1, hP1o, hN1', hq1, hI2, hP2o, hN2', hq2⟩

/-! THE TWIN-SEAM SPLIT: equal towers (u1 + Σ2 = u2 + Σ1) force the cell to
    factor as 2^G · (seam object) against 2^G · (2^t · odd product). -/
theorem e289s_twin_split (a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2 : Nat)
    (hI1 : iprod a c = 2 ^ Σ1 * P1) (hN1 : inum a c = 2 ^ u1 * q1)
    (hI2 : iprod e f = 2 ^ Σ2 * P2) (hN2 : inum e f = 2 ^ u2 * q2)
    (hG : G = u1 + Σ2) (hT : u1 + Σ2 = u2 + Σ1) (ht : t + u1 = Σ1) :
    famNum a c e f = 2 ^ G * (q1 * P2 + q2 * P1) ∧
    famDen a c e f = 2 ^ G * (2 ^ t * (P1 * P2)) := by
  have hS1 : inum a c * iprod e f = 2 ^ (u1 + Σ2) * (q1 * P2) := by
    rw [hN1, hI2, e289s_prod_ac, ← e289s_pow_add]
  have hS2 : inum e f * iprod a c = 2 ^ (u2 + Σ1) * (q2 * P1) := by
    rw [hN2, hI1, e289s_prod_ac, ← e289s_pow_add]
  have hE1 : u1 + Σ2 = G := by omega
  have hE2 : u2 + Σ1 = G := by omega
  refine ⟨?_, ?_⟩
  · have hA : famNum a c e f = inum a c * iprod e f + inum e f * iprod a c := rfl
    rw [hA, hS1, hS2, hE1, hE2, ← Nat.mul_add]
  · have hD : famDen a c e f = iprod a c * iprod e f := rfl
    have hE : Σ1 + Σ2 = G + t := by omega
    rw [hD, hI1, hI2, e289s_prod_ac, ← e289s_pow_add, hE, e289s_pow_add, Nat.mul_assoc]

/-! THE ODD TERMINAL EQUATION: the k=2 witness condition reduces to ONE odd
    equation between the seam object and 2^t × the odd product. -/
theorem e289s_odd_equation (a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2 : Nat)
    (hI1 : iprod a c = 2 ^ Σ1 * P1) (hN1 : inum a c = 2 ^ u1 * q1)
    (hI2 : iprod e f = 2 ^ Σ2 * P2) (hN2 : inum e f = 2 ^ u2 * q2)
    (hG : G = u1 + Σ2) (hT : u1 + Σ2 = u2 + Σ1) (ht : t + u1 = Σ1) :
    famNum a c e f = famDen a c e f ↔ q1 * P2 + q2 * P1 = 2 ^ t * (P1 * P2) := by
  have hsplit := e289s_twin_split a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2 hI1 hN1 hI2 hN2 hG hT ht
  constructor
  · intro hW
    rw [hsplit.1, hsplit.2] at hW
    exact e289s_mul_cancel (2 ^ G) (q1 * P2 + q2 * P1) (2 ^ t * (P1 * P2))
      (e289s_pow_pos G) hW
  · intro hQ
    rw [hsplit.1, hsplit.2, hQ]

/-! THE GRADED SEAM CHAIN — the Part-C template at the seam: every level
    s ≤ t is an unbounded necessary divisibility screen. -/
theorem e289s_chain (a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2 s : Nat)
    (hI1 : iprod a c = 2 ^ Σ1 * P1) (hN1 : inum a c = 2 ^ u1 * q1)
    (hI2 : iprod e f = 2 ^ Σ2 * P2) (hN2 : inum e f = 2 ^ u2 * q2)
    (hG : G = u1 + Σ2) (hT : u1 + Σ2 = u2 + Σ1) (ht : t + u1 = Σ1)
    (hs : s ≤ t) (hW : famNum a c e f = famDen a c e f) :
    2 ^ s ∣ (q1 * P2 + q2 * P1) := by
  have hQ := (e289s_odd_equation a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2
    hI1 hN1 hI2 hN2 hG hT ht).mp hW
  have h1 : 2 ^ s ∣ 2 ^ t := e289s_pow_dvd s t hs
  have h2 : 2 ^ t ∣ 2 ^ t * (P1 * P2) := ⟨P1 * P2, rfl⟩
  rw [hQ]
  exact e289s_dvd_trans h1 h2

/-! THE UNBOUNDED SEAM LANE: failure of any graded screen kills the witness. -/
theorem e289s_lane (a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2 s : Nat)
    (hI1 : iprod a c = 2 ^ Σ1 * P1) (hN1 : inum a c = 2 ^ u1 * q1)
    (hI2 : iprod e f = 2 ^ Σ2 * P2) (hN2 : inum e f = 2 ^ u2 * q2)
    (hG : G = u1 + Σ2) (hT : u1 + Σ2 = u2 + Σ1) (ht : t + u1 = Σ1)
    (hs : s ≤ t) (hnd : ¬ (2 ^ s ∣ (q1 * P2 + q2 * P1))) :
    famNum a c e f ≠ famDen a c e f := by
  intro hW
  exact hnd (e289s_chain a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2 s
    hI1 hN1 hI2 hN2 hG hT ht hs hW)

/-! THE CREST: the seam's 2-valuation is pinned at exactly t — the
    over-shoot class (2^(t+1) ∣ Q) dies unconditionally. -/
theorem e289s_crest (a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2 : Nat)
    (hI1 : iprod a c = 2 ^ Σ1 * P1) (hN1 : inum a c = 2 ^ u1 * q1)
    (hI2 : iprod e f = 2 ^ Σ2 * P2) (hN2 : inum e f = 2 ^ u2 * q2)
    (hG : G = u1 + Σ2) (hT : u1 + Σ2 = u2 + Σ1) (ht : t + u1 = Σ1)
    (hW : famNum a c e f = famDen a c e f)
    (hP1 : P1 % 2 = 1) (hP2 : P2 % 2 = 1) :
    ¬ (2 ^ (t + 1) ∣ (q1 * P2 + q2 * P1)) := by
  intro hd
  have hQ := (e289s_odd_equation a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2
    hI1 hN1 hI2 hN2 hG hT ht).mp hW
  match hd with
  | ⟨m, hm⟩ =>
      have hps : 2 ^ (t + 1) = 2 * 2 ^ t := e289s_pow_succ t
      have hAC : 2 ^ (t + 1) * m = 2 ^ t * (2 * m) := by
        rw [hps]; simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
      have hchain : 2 ^ t * (P1 * P2) = 2 ^ t * (2 * m) := by
        rw [← hQ, hm, hAC]
      have hPP := e289s_mul_cancel (2 ^ t) (P1 * P2) (2 * m) (e289s_pow_pos t) hchain
      have hmod : (P1 * P2) % 2 = 1 := e289s_odd_mul P2 P1 hP2 hP1
      omega

/-! THE MOD-m CELL LANE: every modulus m is a congruence screen on the odd
    equation; the odd primes are its natural cells. -/
theorem e289s_mod_lane (a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2 m : Nat)
    (hI1 : iprod a c = 2 ^ Σ1 * P1) (hN1 : inum a c = 2 ^ u1 * q1)
    (hI2 : iprod e f = 2 ^ Σ2 * P2) (hN2 : inum e f = 2 ^ u2 * q2)
    (hG : G = u1 + Σ2) (hT : u1 + Σ2 = u2 + Σ1) (ht : t + u1 = Σ1)
    (hW : famNum a c e f = famDen a c e f) :
    (q1 * P2 + q2 * P1) % m = (2 ^ t * (P1 * P2)) % m := by
  have hQ := (e289s_odd_equation a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2
    hI1 hN1 hI2 hN2 hG hT ht).mp hW
  rw [hQ]

theorem e289s_mod_screen (a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2 m : Nat)
    (hI1 : iprod a c = 2 ^ Σ1 * P1) (hN1 : inum a c = 2 ^ u1 * q1)
    (hI2 : iprod e f = 2 ^ Σ2 * P2) (hN2 : inum e f = 2 ^ u2 * q2)
    (hG : G = u1 + Σ2) (hT : u1 + Σ2 = u2 + Σ1) (ht : t + u1 = Σ1)
    (hdiff : (q1 * P2 + q2 * P1) % m ≠ (2 ^ t * (P1 * P2)) % m) :
    famNum a c e f ≠ famDen a c e f := by
  intro hW
  exact hdiff (e289s_mod_lane a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2 m
    hI1 hN1 hI2 hN2 hG hT ht hW)

/-! THE SEAM CLASSIFICATION BOARD: the complete necessary package of any
    equal-tower (twin) k=2 witness — crest-exact profile, the odd terminal
    equation, and every mod-m cell, simultaneously. -/
theorem e289s_classification (a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2 : Nat)
    (hI1 : iprod a c = 2 ^ Σ1 * P1) (hN1 : inum a c = 2 ^ u1 * q1)
    (hI2 : iprod e f = 2 ^ Σ2 * P2) (hN2 : inum e f = 2 ^ u2 * q2)
    (hG : G = u1 + Σ2) (hT : u1 + Σ2 = u2 + Σ1) (ht : t + u1 = Σ1)
    (hP1 : P1 % 2 = 1) (hP2 : P2 % 2 = 1)
    (hW : famNum a c e f = famDen a c e f) :
    2 ^ t ∣ (q1 * P2 + q2 * P1) ∧
    ¬ (2 ^ (t + 1) ∣ (q1 * P2 + q2 * P1)) ∧
    q1 * P2 + q2 * P1 = 2 ^ t * (P1 * P2) ∧
    ∀ m : Nat, (q1 * P2 + q2 * P1) % m = (2 ^ t * (P1 * P2)) % m := by
  refine ⟨e289s_chain a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2 t
            hI1 hN1 hI2 hN2 hG hT ht (Nat.le_refl t) hW,
          e289s_crest a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2
            hI1 hN1 hI2 hN2 hG hT ht hW hP1 hP2,
          (e289s_odd_equation a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2
            hI1 hN1 hI2 hN2 hG hT ht).mp hW,
          fun m => e289s_mod_lane a c e f G t Σ1 Σ2 u1 u2 q1 q2 P1 P2 m
            hI1 hN1 hI2 hN2 hG hT ht hW⟩

/-! ## Part 4 — decide anchors (the named completer, through the seam lens) -/

theorem e289s_anchor_cells :
    iprod 2 3 = 6 ∧ inum 2 3 = 5 ∧ iprod 10 11 = 110 ∧ inum 10 11 = 21 ∧
    famNum 2 3 10 11 = 676 ∧ famDen 2 3 10 11 = 660 ∧ 676 ≠ 660 := by decide

theorem e289s_anchor_seam :
    5 * 55 + 21 * 3 = 338 ∧ 2 * (3 * 55) = 330 ∧ 338 ≠ 330 ∧
    338 % 3 = 2 ∧ 330 % 3 = 0 ∧ 338 % 4 ≠ 0 ∧ 338 % 2 = 0 := by decide

/-! THE ARSENAL BRIDGE — the T7/T8 anchor family ([2,3]+[10,11], both cells
    at 2-adic depth 2, odd parts 169 vs 165) restated as the seam's own
    receipt: the cells equate in the 2-shadow, the odd equation fails. -/
theorem e289s_arsenal_bridge :
    676 = 2 * 338 ∧ 660 = 2 * 330 ∧ 338 % 2 = 0 ∧ 330 % 2 = 0 ∧
    169 % 2 = 1 ∧ 165 % 2 = 1 ∧ 169 ≠ 165 := by decide

theorem e289s_board :
    famNum 2 3 10 11 ≠ famDen 2 3 10 11 ∧
    famNum 2 3 10 11 = 676 ∧ famDen 2 3 10 11 = 660 ∧
    5 * 55 + 21 * 3 = 338 ∧ 2 * (3 * 55) = 330 ∧ 338 ≠ 330 ∧
    338 % 3 = 2 ∧ 330 % 3 = 0 ∧ 338 % 4 ≠ 0 ∧
    169 % 2 = 1 ∧ 165 % 2 = 1 ∧ 169 ≠ 165 := by decide

/-! ## Receipts -/

def E289S_SEAM_GREEN : String := "E289S_SEAM_GREEN"

#print axioms E289S.e289s_pow_succ
#print axioms E289S.e289s_pow_add
#print axioms E289S.e289s_mul_cancel
#print axioms E289S.e289s_dvd_trans
#print axioms E289S.e289s_pow_dvd
#print axioms E289S.e289s_odd_mul
#print axioms E289S.e289s_decomp
#print axioms E289S.e289s_seam_split
#print axioms E289S.e289s_twin_split
#print axioms E289S.e289s_odd_equation
#print axioms E289S.e289s_chain
#print axioms E289S.e289s_lane
#print axioms E289S.e289s_crest
#print axioms E289S.e289s_mod_lane
#print axioms E289S.e289s_mod_screen
#print axioms E289S.e289s_classification
#print axioms E289S.e289s_anchor_cells
#print axioms E289S.e289s_anchor_seam
#print axioms E289S.e289s_arsenal_bridge
#print axioms E289S.e289s_board

end E289S
