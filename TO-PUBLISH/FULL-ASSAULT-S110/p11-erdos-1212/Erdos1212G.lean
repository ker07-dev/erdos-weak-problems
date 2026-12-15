import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

/-!
# Erdos1212G — THE GENERAL-MODULUS COLUMN-OBSTRUCTION LAYER (S110 / p11)

PARENT ASK (Erdős #1212, verbatim, frozen from the banked kernel
43623762873 / DERIVATION.md): "Let G be the graph with vertex set those
pairs (x,y) ∈ ℕ² with gcd(x,y)=1, in which we join two vertices if they
differ in only one coordinate, and thereby by ±1. Is there a path going to
infinity on G, say P, such that for all (x,y) ∈ P both min(x,y)>1 and at
least one of x or y is composite?" — OPEN.

BANKED LAYER (problem1212-coprime-composite/Erdos1212.lean, Kernel 65 +
W64-J/W65-C): the structural habitat laws, deg ≤ 4, the component
censuses + the (9,25) no-exit closure, the phase-law instances, the
103/105-vertex two-phase witnesses, the directed-death census, and the
PERIODIC CARRIER-CERTIFIED KILL for exactly THREE moduli
M ∈ {210, 2310, 30030} (e1212_periodic_kill_210/_2310/_30030), each proven
with a numeral-literal crossing witness (X0+Y0)/2M + 1 fed to the
discrete IVT.

THIS LAYER (the S110 next-theorem step toward the parent resolution): the
column obstruction is promoted from three moduli to EVERY modulus — the
M-periodic carrier-certified design lane for #1212 is dead for ALL M > 0,
unconditionally:

- e1212g_cross_mult (THE CROSSING-MULTIPLE SELECTION LAW): for every a and
  M > 0 a multiple of 2M lies in [a, a + 2M] — proven by fuel induction
  (division-free, omega-linear only: the variable-modulus replacement for
  the banked numeral-literal witness (X0+Y0)/4620 + 1).
- e1212g_periodic_kill (THE GENERAL KILL): no hub walk with net
  translation (M, M) — for ANY M > 0 — has all hubs coprime and all hubs
  carrier-certified (∃ q ≥ 3, q ∣ M dividing a coordinate of every hub).
  Mechanism: IVT crossing + the selection law + anti-diagonal sharing.
- e1212g_kill_210/_2310/_30030 (THE SUBSUMPTION LAW): the three banked
  kills are one-line instances of the general kill.
- e1212g_even_column_law (THE EVEN-M COLUMN LAW): the M = 2u form — the
  W64-E column verdict is modulus-universal, not a three-modulus artifact.
- e1212g_board: the laws assembled in one conjunction.

§G0–§G2 are banked-green verbatim bodies (dvd_sub_local from the CI-green
Erdos411 pattern; antidiag and IVT from the banked Kernel 65); the general
layer composes them with the new selection law. Campaign law honored:
Arsenal mathematics as the core mechanism, classical glue only (core Nat
lemmas + linear omega). Zero sorry / admit / sorryAx. CI-only elaboration.

HONEST SCOPE: this closes the PERIODIC CARRIER-CERTIFIED design lane for
EVERY modulus — a strictly stronger unconditional negative layer than the
banked three-modulus kill (which it subsumes, in-Lean, as corollaries).
The #1212 parent question itself remains open: a NON-periodic path, or a
periodic path whose compositeness carriers do NOT divide the modulus, is
not excluded. Next constructive lane: the phase-calculus rough-composite
selection lemma (STATUS_W64J.md next-round paths).
-/

namespace E1212G

/-! ## §G0 The dvd-sub engine (banked-green verbatim). -/

/-- The manual dvd-sub (the W65-C repair pattern, verbatim from the green
Erdos411 kernel's `dvd_sub_local`; `Nat.dvd_sub'` does not resolve on the
campaign toolchain). -/
private theorem dvd_sub_local {k m n : Nat} (h1 : k ∣ m) (h2 : k ∣ n) :
    k ∣ m - n := by
  rcases h1 with ⟨a, rfl⟩
  rcases h2 with ⟨b, rfl⟩
  rcases Nat.lt_or_ge a b with hlt | hge
  · have hmono : k * a ≤ k * b := Nat.mul_le_mul_left k (Nat.le_of_lt hlt)
    refine Dvd.intro 0 ?_
    omega
  · have hmono : k * b ≤ k * a := Nat.mul_le_mul_left k hge
    have hdist : k * a = k * (a - b) + k * b := by
      calc k * a = k * (a - b + b) := by rw [Nat.sub_add_cancel hge]
        _ = k * (a - b) + k * b := by rw [Nat.mul_add]
    refine Dvd.intro (a - b) ?_
    omega

/-! ## §G1 The anti-diagonal carrier-sharing law (banked verbatim). -/

/-- THE ANTI-DIAGONAL LAW (moduli-free core): q ∣ X + Y and q ∣ X forces
q ∣ Y — on the crossing class a carrier of one coordinate is shared by
both coordinates, so the hub is not coprime. -/
theorem e1212g_antidiag (X Y q : Nat) (hsum : q ∣ X + Y) (hx : q ∣ X) :
    q ∣ Y := by
  have hsub : q ∣ (X + Y) - X := dvd_sub_local hsum hx
  have hsimp : (X + Y) - X = Y := by omega
  rw [hsimp] at hsub
  exact hsub

/-! ## §G2 The discrete IVT (banked verbatim, W65-C-fixed base point). -/

/-- THE DISCRETE IVT (the crossing engine, all-Nat): a walk of ±2 steps
from a to b attains every value v with a ≤ v ≤ b of the step parity
(v % 2 = a % 2). Induction on the walk length; the tail walk starts at
a ± 2 and still ends at b. -/
theorem e1212g_ivt (n : Nat) : ∀ (f : Nat → Nat) (a b : Nat),
    a ≤ b → f 0 = a → f n = b →
    (∀ k < n, f (k + 1) = f k + 2 ∨ f k = f (k + 1) + 2) →
    ∀ v : Nat, a ≤ v → v ≤ b → v % 2 = a % 2 →
    ∃ k, k ≤ n ∧ f k = v := by
  induction n with
  | zero =>
      intro f a b _ hfa hfb _ v hva hvb _
      exact ⟨0, by omega, by omega⟩
  | succ n ih =>
      intro f a b hab hfa hfb hstep v hva hvb hpar
      by_cases habb : a = b
      · exact ⟨0, by omega, by omega⟩
      · have hablt : a < b := by omega
        by_cases hva0 : v = a
        · exact ⟨0, by omega, by omega⟩
        by_cases hvbn : v = b
        · exact ⟨n + 1, by omega, by omega⟩
        · have hs0 := hstep 0 (by omega)
          have hgstep : ∀ k < n, f (k + 1 + 1) = f (k + 1) + 2 ∨
              f (k + 1) = f (k + 1 + 1) + 2 := by
            intro k hk
            exact hstep (k + 1) (by omega)
          rcases hs0 with h1 | h1
          · obtain ⟨k, hk, hgk⟩ := ih (fun k => f (k + 1)) (a + 2) b
              (by omega) (by omega) (by omega) hgstep v
              (by omega) (by omega) (by omega)
            exact ⟨k + 1, by omega, hgk⟩
          · obtain ⟨k, hk, hgk⟩ := ih (fun k => f (k + 1)) (f (0 + 1)) b
              (by omega) (by omega) (by omega) hgstep v
              (by omega) (by omega) (by omega)
            exact ⟨k + 1, by omega, hgk⟩

/-! ## §G3 The crossing-multiple selection law (NEW — the division-free
fuel engine replacing the numeral-literal crossing witness). -/

/-- THE CROSSING-MULTIPLE SELECTION LAW: for every start a and every
modulus M > 0 there is a multiple of 2M in the window [a, a + 2M]. Proven
by fuel induction on a — no division, no modulo of a nonconstant modulus,
every step linear: the variable-modulus replacement for the banked
(X0 + Y0)/4620 + 1 witness form (which omega cannot reproduce once the
modulus is a variable). -/
theorem e1212g_cross_mult (a M : Nat) (hM : 0 < M) :
    ∃ v, a ≤ v ∧ v ≤ a + 2 * M ∧ (2 * M) ∣ v := by
  induction a with
  | zero =>
      refine ⟨0, by omega, by omega, ?_⟩
      exact ⟨0, (Nat.mul_zero (2 * M)).symm⟩
  | succ a ih =>
      by_cases hd : (2 * M) ∣ (a + 1)
      · exact ⟨a + 1, by omega, by omega, hd⟩
      · obtain ⟨v, hv1, hv2, hv3⟩ := ih
        by_cases hva : v = a
        · refine ⟨v + 2 * M, by omega, by omega, ?_⟩
          obtain ⟨c, hc⟩ := hv3
          refine ⟨c + 1, ?_⟩
          have hm : 2 * M * (c + 1) = 2 * M * c + 2 * M := by
            rw [Nat.mul_add, Nat.mul_one]
          rw [hc, hm]
        · exact ⟨v, by omega, by omega, hv3⟩

/-! ## §G4 THE GENERAL-MODULUS PERIODIC CARRIER-CERTIFIED KILL. -/

/-- THE GENERAL KILL (the W64-E column obstruction, promoted from the
three certified moduli to EVERY modulus): no hub walk with net translation
(M, M), for ANY M > 0, has all hubs coprime AND all hubs
carrier-certified (a factor q ≥ 3 with q ∣ M dividing a coordinate of
every hub). The coordinate sum S walks in ±2 steps from X0 + Y0 to
X0 + Y0 + 2M, so it attains a multiple of 2M (selection law + IVT); at
that crossed hub the carrier of either coordinate is shared by both
coordinates (anti-diagonal law), so the gcd is at least q ≥ 3 — coprimality
dies. COROLLARY (the design-lane reading): the M-periodic
carrier-certified block design for Erdős #1212 is dead for EVERY modulus
M — no box, band, monotonicity, or shape assumption beyond the carrier
law itself. -/
theorem e1212g_periodic_kill (M n X0 Y0 : Nat) (X Y : Nat → Nat)
    (hM : 0 < M)
    (hst : X 0 = X0 ∧ Y 0 = Y0 ∧ X n = X0 + M ∧ Y n = Y0 + M)
    (hS0 : (X0 + Y0) % 2 = 0)
    (hstep : ∀ k < n,
      (X (k + 1) = X k + 2 ∧ Y (k + 1) = Y k) ∨
      (X k = X (k + 1) + 2 ∧ Y (k + 1) = Y k) ∨
      (X (k + 1) = X k ∧ Y (k + 1) = Y k + 2) ∨
      (X (k + 1) = X k ∧ Y k = Y (k + 1) + 2))
    (hcop : ∀ k ≤ n, Nat.gcd (X k) (Y k) = 1)
    (hcar : ∀ k ≤ n, ∃ q, 3 ≤ q ∧ q ∣ M ∧ (q ∣ X k ∨ q ∣ Y k)) : False := by
  have hf0 : X 0 + Y 0 = X0 + Y0 := by omega
  have hfn : X n + Y n = X0 + Y0 + 2 * M := by omega
  have hfstep : ∀ k < n,
      (X (k + 1) + Y (k + 1) = X k + Y k + 2) ∨
      (X k + Y k = X (k + 1) + Y (k + 1) + 2) := by
    intro k hk
    rcases hstep k hk with ⟨hx, hy⟩ | ⟨hx, hy⟩ | ⟨hx, hy⟩ | ⟨hx, hy⟩ <;> omega
  obtain ⟨v, hv1, hv2, hdv⟩ := e1212g_cross_mult (X0 + Y0) M hM
  have hve : v % 2 = 0 := by
    obtain ⟨c, hc⟩ := hdv
    omega
  have hpar : v % 2 = (X0 + Y0) % 2 := by omega
  obtain ⟨k, hkn, hfk⟩ := e1212g_ivt n (fun k => X k + Y k) (X0 + Y0)
      (X0 + Y0 + 2 * M) (by omega) hf0 hfn hfstep v hv1 hv2 hpar
  have hd2M : (2 * M) ∣ X k + Y k := by
    obtain ⟨c, hc⟩ := hdv
    have hfk' : X k + Y k = v := hfk
    exact ⟨c, by rw [hfk']; exact hc⟩
  obtain ⟨q, hq3, hqm, hqc⟩ := hcar k hkn
  have hqM : q ∣ 2 * M := Nat.dvd_trans hqm ⟨2, by omega⟩
  have hsum : q ∣ X k + Y k := Nat.dvd_trans hqM hd2M
  rcases hqc with hqx | hqy
  · have hqy' : q ∣ Y k := e1212g_antidiag _ _ _ hsum hqx
    have hgd : q ∣ Nat.gcd (X k) (Y k) := Nat.dvd_gcd hqx hqy'
    rw [hcop k hkn] at hgd
    have hq1 : q = 1 := Nat.dvd_one.mp hgd
    omega
  · have hsumY : q ∣ Y k + X k := by
      obtain ⟨c, hc⟩ := hsum
      exact ⟨c, by omega⟩
    have hqx' : q ∣ X k := e1212g_antidiag (Y k) (X k) q hsumY hqy
    have hgd : q ∣ Nat.gcd (X k) (Y k) := Nat.dvd_gcd hqx' hqy
    rw [hcop k hkn] at hgd
    have hq1 : q = 1 := Nat.dvd_one.mp hgd
    omega

/-! ## §G5 THE SUBSUMPTION LAW — the three banked kills as one-line
instances of the general kill. -/

/-- THE M = 210 INSTANCE: the banked round-3 lane kill is the general kill
at M = 210. -/
theorem e1212g_kill_210 (n X0 Y0 : Nat) (X Y : Nat → Nat)
    (hst : X 0 = X0 ∧ Y 0 = Y0 ∧ X n = X0 + 210 ∧ Y n = Y0 + 210)
    (hS0 : (X0 + Y0) % 2 = 0)
    (hstep : ∀ k < n,
      (X (k + 1) = X k + 2 ∧ Y (k + 1) = Y k) ∨
      (X k = X (k + 1) + 2 ∧ Y (k + 1) = Y k) ∨
      (X (k + 1) = X k ∧ Y (k + 1) = Y k + 2) ∨
      (X (k + 1) = X k ∧ Y k = Y (k + 1) + 2))
    (hcop : ∀ k ≤ n, Nat.gcd (X k) (Y k) = 1)
    (hcar : ∀ k ≤ n, ∃ q, 3 ≤ q ∧ q ∣ 210 ∧ (q ∣ X k ∨ q ∣ Y k)) : False :=
  e1212g_periodic_kill 210 n X0 Y0 X Y (by decide) hst hS0 hstep hcop hcar

/-- THE M = 2310 INSTANCE: the banked round-4 lane kill is the general
kill at M = 2310. -/
theorem e1212g_kill_2310 (n X0 Y0 : Nat) (X Y : Nat → Nat)
    (hst : X 0 = X0 ∧ Y 0 = Y0 ∧ X n = X0 + 2310 ∧ Y n = Y0 + 2310)
    (hS0 : (X0 + Y0) % 2 = 0)
    (hstep : ∀ k < n,
      (X (k + 1) = X k + 2 ∧ Y (k + 1) = Y k) ∨
      (X k = X (k + 1) + 2 ∧ Y (k + 1) = Y k) ∨
      (X (k + 1) = X k ∧ Y (k + 1) = Y k + 2) ∨
      (X (k + 1) = X k ∧ Y k = Y (k + 1) + 2))
    (hcop : ∀ k ≤ n, Nat.gcd (X k) (Y k) = 1)
    (hcar : ∀ k ≤ n, ∃ q, 3 ≤ q ∧ q ∣ 2310 ∧ (q ∣ X k ∨ q ∣ Y k)) : False :=
  e1212g_periodic_kill 2310 n X0 Y0 X Y (by decide) hst hS0 hstep hcop hcar

/-- THE M = 30030 INSTANCE: the banked round-6 verdict lane kill is the
general kill at M = 30030. -/
theorem e1212g_kill_30030 (n X0 Y0 : Nat) (X Y : Nat → Nat)
    (hst : X 0 = X0 ∧ Y 0 = Y0 ∧ X n = X0 + 30030 ∧ Y n = Y0 + 30030)
    (hS0 : (X0 + Y0) % 2 = 0)
    (hstep : ∀ k < n,
      (X (k + 1) = X k + 2 ∧ Y (k + 1) = Y k) ∨
      (X k = X (k + 1) + 2 ∧ Y (k + 1) = Y k) ∨
      (X (k + 1) = X k ∧ Y (k + 1) = Y k + 2) ∨
      (X (k + 1) = X k ∧ Y k = Y (k + 1) + 2))
    (hcop : ∀ k ≤ n, Nat.gcd (X k) (Y k) = 1)
    (hcar : ∀ k ≤ n, ∃ q, 3 ≤ q ∧ q ∣ 30030 ∧ (q ∣ X k ∨ q ∣ Y k)) : False :=
  e1212g_periodic_kill 30030 n X0 Y0 X Y (by decide) hst hS0 hstep hcop hcar

/-! ## §G6 THE EVEN-M COLUMN LAW + THE BOARD. -/

/-- THE EVEN-M COLUMN LAW (the STATUS_W64J next-round path "the column
obstruction generalization: any even M"): the W64-E/round-6 column verdict
holds for EVERY even modulus M = 2u, u > 0 — the column obstruction is
modulus-universal, not a three-modulus artifact. -/
theorem e1212g_even_column_law (u n X0 Y0 : Nat) (X Y : Nat → Nat)
    (hu : 0 < u)
    (hst : X 0 = X0 ∧ Y 0 = Y0 ∧ X n = X0 + 2 * u ∧ Y n = Y0 + 2 * u)
    (hS0 : (X0 + Y0) % 2 = 0)
    (hstep : ∀ k < n,
      (X (k + 1) = X k + 2 ∧ Y (k + 1) = Y k) ∨
      (X k = X (k + 1) + 2 ∧ Y (k + 1) = Y k) ∨
      (X (k + 1) = X k ∧ Y (k + 1) = Y k + 2) ∨
      (X (k + 1) = X k ∧ Y k = Y (k + 1) + 2))
    (hcop : ∀ k ≤ n, Nat.gcd (X k) (Y k) = 1)
    (hcar : ∀ k ≤ n, ∃ q, 3 ≤ q ∧ q ∣ 2 * u ∧ (q ∣ X k ∨ q ∣ Y k)) : False :=
  e1212g_periodic_kill (2 * u) n X0 Y0 X Y (by omega) hst hS0 hstep hcop hcar

/-- THE BOARD: the general layer in one conjunction — the selection law,
the anti-diagonal law, and the general kill (each conjunct is the frozen
statement of its theorem). -/
theorem e1212g_board :
    (∀ M a : Nat, 0 < M → ∃ v, a ≤ v ∧ v ≤ a + 2 * M ∧ (2 * M) ∣ v) ∧
    (∀ X Y q : Nat, q ∣ X + Y → q ∣ X → q ∣ Y) ∧
    (∀ M n X0 Y0 : Nat, ∀ X Y : Nat → Nat, 0 < M →
      (X 0 = X0 ∧ Y 0 = Y0 ∧ X n = X0 + M ∧ Y n = Y0 + M) →
      (X0 + Y0) % 2 = 0 →
      (∀ k < n,
        (X (k + 1) = X k + 2 ∧ Y (k + 1) = Y k) ∨
        (X k = X (k + 1) + 2 ∧ Y (k + 1) = Y k) ∨
        (X (k + 1) = X k ∧ Y (k + 1) = Y k + 2) ∨
        (X (k + 1) = X k ∧ Y k = Y (k + 1) + 2)) →
      (∀ k ≤ n, Nat.gcd (X k) (Y k) = 1) →
      (∀ k ≤ n, ∃ q, 3 ≤ q ∧ q ∣ M ∧ (q ∣ X k ∨ q ∣ Y k)) → False) :=
  ⟨fun M a hM => e1212g_cross_mult a M hM,
   fun X Y q hsum hx => e1212g_antidiag X Y q hsum hx,
   fun M n X0 Y0 X Y => e1212g_periodic_kill M n X0 Y0 X Y⟩

end E1212G

/-!
RECEIPTS (same-breath dual-method battery): battery1212g.py +
battery1212g_output.txt (LAW C dual: ceil-formula vs Euclid-step vs literal
scan; LAW A: 1500 random net-(M,M) walks — IVT window completeness,
crossing attainment, anti-diagonal set-equality, kill bites; targeted
k = 0 family; LAW B: the three banked moduli reproduced). ATTACKER.md —
the round report. CI-only: this file is drop-in for
problem1212-coprime-composite/ (same import header as the green Kernel 65);
zero sorry / admit / sorryAx by construction.
-/
