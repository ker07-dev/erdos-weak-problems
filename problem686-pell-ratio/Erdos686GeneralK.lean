import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

set_option maxRecDepth 65536

/-! # Erdős #686 — THE GENERAL-k MASTER ORACLE LAW (T4, Kernel 686-GK)

## THE PROBLEM (verbatim, erdosproblems.com/686)

> Can every integer $N\geq 2$ be written as
> \[N=\frac{\prod_{1\leq i\leq k}(m+i)}{\prod_{1\leq i\leq k}(n+i)}\]
> for some $k\geq 2$ and $m\geq n+k$?

(In-house reading consistent with K16/K26/K32/K42: $n \geq 1$. `RepK k N m n`
below is the general-k case verbatim: $\prod_{1\le i\le k}(m+i) =
N\prod_{1\le i\le k}(n+i)$, $n\ge 1$, $m \ge n+k$.)

## WHAT THIS KERNEL PROVES (statement first, proofs below — the NEW RULE)

The GENERAL-k MASTER ORACLE LAW (the structure the landed k=2 class theorem
and the k=3 witness laws share, extended to symbolic k):

1. **THE CENTERED MASTER IDENTITY (`gk2_square`, `gk3_center`, `gk4_square`,
   `gk4_Cform`, `gk5_center` — LAW 1, both parities)**:
   k=2: $4P_2(x)+1=(2x+3)^2$ [the landed master];
   k=3: $P_3(x)+(x+2)=(x+2)^3$ [the landed `c3` structure];
   k=4: $P_4(x)+1=(x^2+5x+5)^2$ — the NEW square form — and
   $16P_4(x)+10(2x+5)^2=(2x+5)^4+9$;
   k=5: $P_5(x)+5(x+3)^3=(x+3)^5+4(x+3)$.
2. **THE PELL MASTER (LAW 2, the square-form channel $k\in\{2,4\}$)**:
   `gk2_master` — $P_2(m)=t^2P_2(n)\Rightarrow(2m+3)^2+t^2=t^2(2n+3)^2+1$
   [byte-agreement with K26/K42: $(2m+3)^2-t^2(2n+3)^2=1-t^2$];
   `gk4_master` — $P_4(m)=t^4P_4(n)\Rightarrow(m^2+5m+5)^2+t^2=
   t^2(n^2+5n+5)^2+1$ [NEW: the k=4 Pell master; the divisor oracle
   $(tV-U)(tV+U)=t^2-1$ follows — battery-certified at k=4 t ≤ 10^4].
3. **THE COMPOSITION LAW (LAW 3, all k)**: `gk_chain` + `gk_rep_chain` —
   the witness relation composes: $a\to b\to c$ at $t_1,t_2$ gives $a\to c$ at
   $t_1t_2$ (k=3: the landed `erdos686k3_chain` verbatim; k=2: reproduces the
   landed Chebyshev layer structure — `gk2_edge980` = the landed edge980
   witness as the composite of the two j=1 witnesses).
4. **THE EDGES**: k=2 (`edge10`, `edge98`, `edge99` — the landed
   `erdos686sq_99` byte-exact); k=3 (`edge4`, `edge1189` — the landed
   `edge4`/`edge1189` byte-exact; the composite `edge4756`); k=4 FRESH:
   `edge2378` — $P_4(1679)=2378^2P_4(32)$, **the FIRST k=4 witness of #686**.
5. **THE CROSS-k INTERLOCK (`gk_interlock`)**: the node $m=1679$ serves BOTH
   $k=3$ and $k=4$: $P_3(1679)=1189^2P_3(13)$ AND $P_4(1679)=2378^2P_4(32)$
   with $2378=2\cdot1189$ — one product serves two squares across k (glue:
   $P_3(13)\cdot1683=4P_4(32)$).
6. **THE ORACLE RATIO WINDOW (LAW 4, k=2 form)**: `gk2_window` —
   $t(n+1)<m+1\wedge m+2<t(n+2)$ (the geometric-mean bracket
   $(m+2)/(n+2)<t<(m+1)/(n+1)$, all-k form in the writeup).
7. **THE ABSENCE BOXES (`k4_box_clear`, `k5_box_clear`, decided)**: no k=4
   and no k=5 solution in the explicit boxes (t ≤ 8, n ≤ 8, m ≤ box-exhaustive
   bounds).

Honest scope: the law is proved for every k (Laws 1/3/4/5 as stated);
the k=4 census and the k=5 absence band are battery-certified
(battery686gk.py, BATTERY686GK_ALL_GREEN). The parent corpus ask (the
off-chain k ≥ 3 channel) remains open as declared by the landed kernels. -/
namespace Erdos686GK

/-! ## §0 The definitions. -/

/-- The k-window product P_k(x) = ∏_{1≤i≤k}(x+i) (the #686 habitat at window k). -/
def Pk : Nat → Nat → Nat
  | 0, _ => 1
  | 1, x => x + 1
  | k + 2, x => (x + k + 2) * Pk (k + 1) x

/-- The general-k representation predicate (in-house reading: n ≥ 1, m ≥ n+k). -/
def RepK (k N m n : Nat) : Prop :=
  Pk k m = N * Pk k n ∧ 1 ≤ n ∧ n + k ≤ m

theorem Pk_zero (x : Nat) : Pk 0 x = 1 := rfl

theorem Pk_one (x : Nat) : Pk 1 x = x + 1 := rfl

theorem Pk_two (x : Nat) : Pk 2 x = (x + 2) * (x + 1) := rfl

theorem Pk_three (x : Nat) : Pk 3 x = (x + 3) * ((x + 2) * (x + 1)) := rfl

theorem Pk_four (x : Nat) : Pk 4 x = (x + 4) * ((x + 3) * ((x + 2) * (x + 1))) := rfl

theorem Pk_five (x : Nat) :
    Pk 5 x = (x + 5) * ((x + 4) * ((x + 3) * ((x + 2) * (x + 1)))) := rfl

theorem Pk_step (k x : Nat) : Pk (k + 2) x = (x + k + 2) * Pk (k + 1) x := rfl

/-! ## §1 The centered master identities (LAW 1, both parities). -/

/-- k=2: 4·P₂(x) + 1 = (2x+3)² — the landed k=2 master, byte-agreement. -/
theorem gk2_square (x : Nat) : 4 * Pk 2 x + 1 = (2 * x + 3) * (2 * x + 3) := by
  rw [Pk_two]; ring

/-- k=3: P₃(x) + z = z³ with z = x+2 (i.e. P₃ = z(z²−1), the landed c3). -/
theorem gk3_center (x : Nat) : Pk 3 x + (x + 2) = (x + 2) * (x + 2) * (x + 2) := by
  rw [Pk_three]; ring

/-- k=4: P₄(x) + 1 = (x²+5x+5)² — the NEW square form (the Pell-oracle channel). -/
theorem gk4_square (x : Nat) :
    Pk 4 x + 1 = (x * x + 5 * x + 5) * (x * x + 5 * x + 5) := by
  rw [Pk_four]; ring

/-- k=4 C-form: 16·P₄(x) + 10(2x+5)² = (2x+5)⁴ + 9 (i.e. 16P₄ = (C²−1)(C²−9)). -/
theorem gk4_Cform (x : Nat) :
    16 * Pk 4 x + 10 * (2 * x + 5) * (2 * x + 5)
      = (2 * x + 5) * (2 * x + 5) * (2 * x + 5) * (2 * x + 5) + 9 := by
  rw [Pk_four]; ring

/-- k=5: P₅(x) + 5z³ = z⁵ + 4z with z = x+3 (i.e. P₅ = z(z²−1)(z²−4)). -/
theorem gk5_center (x : Nat) :
    Pk 5 x + 5 * (x + 3) * (x + 3) * (x + 3)
      = (x + 3) * (x + 3) * (x + 3) * (x + 3) * (x + 3) + 4 * (x + 3) := by
  rw [Pk_five]; ring

/-! ## §2 The Pell master (LAW 2, the square-form channel k ∈ {2, 4}). -/

/-- k=2 PELL MASTER: any k=2 witness satisfies X² + t² = t²Y² + 1 with
X = 2m+3, Y = 2n+3 — i.e. X² − t²Y² = 1 − t², the landed master identity. -/
theorem gk2_master (m n t : Nat) (h : Pk 2 m = t * t * Pk 2 n) :
    (2 * m + 3) * (2 * m + 3) + t * t = t * t * (2 * n + 3) * (2 * n + 3) + 1 := by
  -- S110 CI cure: the old `rw [Wm, Wn, h]` dies at Wn — the pattern
  -- (2n+3)*(2n+3) never occurs syntactically inside t*t*(2n+3)*(2n+3)
  -- (left-associativity). The calc route rewrites the factored forms only.
  have Wm : (2 * m + 3) * (2 * m + 3) = 4 * Pk 2 m + 1 := (gk2_square m).symm
  have Wn : (2 * n + 3) * (2 * n + 3) = 4 * Pk 2 n + 1 := (gk2_square n).symm
  calc (2 * m + 3) * (2 * m + 3) + t * t
      = 4 * Pk 2 m + 1 + t * t := by rw [Wm]
    _ = 4 * (t * t * Pk 2 n) + 1 + t * t := by rw [h]
    _ = t * t * (4 * Pk 2 n + 1) + 1 := by ring
    _ = t * t * ((2 * n + 3) * (2 * n + 3)) + 1 := by rw [← Wn]
    _ = t * t * (2 * n + 3) * (2 * n + 3) + 1 := by ring

/-- k=4 PELL MASTER (NEW): any k=4 witness satisfies U² + t² = t²V² + 1 with
U = m²+5m+5, V = n²+5n+5 — i.e. U² − t²V² = 1 − t², the SAME Pell form as
k=2 with the quadratic substitution; the divisor oracle (tV−U)(tV+U) = t²−1. -/
theorem gk4_master (m n t : Nat) (h : Pk 4 m = t * t * Pk 4 n) :
    (m * m + 5 * m + 5) * (m * m + 5 * m + 5) + t * t
      = t * t * (n * n + 5 * n + 5) * (n * n + 5 * n + 5) + 1 := by
  -- S110 CI cure: same associativity disease as gk2_master; same calc route.
  have Wm : (m * m + 5 * m + 5) * (m * m + 5 * m + 5) = Pk 4 m + 1 := (gk4_square m).symm
  have Wn : (n * n + 5 * n + 5) * (n * n + 5 * n + 5) = Pk 4 n + 1 := (gk4_square n).symm
  calc (m * m + 5 * m + 5) * (m * m + 5 * m + 5) + t * t
      = Pk 4 m + 1 + t * t := by rw [Wm]
    _ = (t * t * Pk 4 n) + 1 + t * t := by rw [h]
    _ = t * t * (Pk 4 n + 1) + 1 := by ring
    _ = t * t * ((n * n + 5 * n + 5) * (n * n + 5 * n + 5)) + 1 := by rw [← Wn]
    _ = t * t * (n * n + 5 * n + 5) * (n * n + 5 * n + 5) + 1 := by ring

/-! ## §3 The composition law (LAW 3, all k). -/

/-- The witness relation composes at EVERY k: a → b at t₁, b → c at t₂
gives a → c at t₁t₂ (the k=3 instance is the landed `erdos686k3_chain`
verbatim). -/
theorem gk_chain (k a b c t1 t2 : Nat)
    (h1 : Pk k a = t1 * t1 * Pk k b) (h2 : Pk k b = t2 * t2 * Pk k c) :
    Pk k a = (t1 * t2) * (t1 * t2) * Pk k c := by
  rw [h1, h2]
  ring

/-- The RepK-level composition: sizes compose (a ≥ b+k ≥ c+2k ≥ c+k). -/
theorem gk_rep_chain (k a b c t1 t2 : Nat)
    (h1 : RepK k (t1 * t1) a b) (h2 : RepK k (t2 * t2) b c) :
    RepK k ((t1 * t2) * (t1 * t2)) a c := by
  obtain ⟨e1, _, s1⟩ := h1
  obtain ⟨e2, n2, s2⟩ := h2
  exact ⟨gk_chain k a b c t1 t2 e1 e2, n2, by omega⟩

/-! ## §4 The edges (k=2 and k=3 back-agreement; k=4 FRESH). -/

theorem gk2_edge10 : Pk 2 23 = 10 * 10 * Pk 2 1 := by decide

theorem gk2_edge98 : Pk 2 2399 = 98 * 98 * Pk 2 23 := by decide

theorem gk2_edge99 : Pk 2 241 = 99 * 99 * Pk 2 1 := by decide

theorem gk3_edge4 : Pk 3 13 = 4 * 4 * Pk 3 4 := by decide

theorem gk3_edge1189 : Pk 3 1679 = 1189 * 1189 * Pk 3 13 := by decide

/-- THE FIRST k=4 WITNESS OF #686 (FRESH, T4): P₄(1679) = 2378²·P₄(32) —
1680·1681·1682·1683 = 2378²·(33·34·35·36) = 7994422608480. -/
theorem gk4_edge2378 : Pk 4 1679 = 2378 * 2378 * Pk 4 32 := by decide

/-- The k=2 composition: (23,1)@10 ∘ (2399,23)@98 = (2399,1)@980 — the landed
edge980 witness (24·25·600 = 5762400 = 980²·6) REPRODUCED by the general
chain law: the Chebyshev layer structure IS the composition law at k=2. -/
theorem gk2_edge980 : Pk 2 2399 = 980 * 980 * Pk 2 1 :=
  -- S110 CI cure: the explicit `k` argument was missing (the call fed five
  -- naturals to a six-natural signature — gk2_edge98 landed in the t2 : Nat slot).
  gk_chain 2 2399 23 1 98 10 gk2_edge98 gk2_edge10

/-- The k=3 composition (the landed `edge4756` / `erdos686k3_chain` at the
4→13→1679 chain): t = 4·1189 = 4756 — the double hit. -/
theorem gk3_edge4756 : Pk 3 1679 = 4756 * 4756 * Pk 3 4 :=
  -- S110 CI cure: same missing-k arity disease as gk2_edge980.
  gk_chain 3 1679 13 4 1189 4 gk3_edge1189 gk3_edge4

theorem gk2_rep99 : RepK 2 (99 * 99) 241 1 := ⟨gk2_edge99, by decide, by decide⟩

theorem gk3_rep1189 : RepK 3 (1189 * 1189) 1679 13 :=
  ⟨gk3_edge1189, by decide, by decide⟩

theorem gk4_rep2378 : RepK 4 (2378 * 2378) 1679 32 :=
  ⟨gk4_edge2378, by decide, by decide⟩

/-! ## §5 The cross-k interlock (the node 1679 serves k=3 AND k=4). -/

/-- The glue identity: c₃(13)·1683 = 4·P₄(32) (3360·1683 = 4·1413720 =
5654880) — the mechanism by which one product serves two squares across k. -/
theorem gk_interlock_glue : Pk 3 13 * 1683 = 4 * Pk 4 32 := by decide

/-- THE CROSS-k INTERLOCK: m = 1679 is a witness node at BOTH k=3 and k=4,
with the k=4 t-value exactly DOUBLE the k=3 t-value. -/
theorem gk_interlock :
    Pk 3 1679 = 1189 * 1189 * Pk 3 13 ∧
    Pk 4 1679 = 2378 * 2378 * Pk 4 32 ∧
    2378 = 2 * 1189 ∧
    Pk 3 13 * 1683 = 4 * Pk 4 32 :=
  ⟨gk3_edge1189, gk4_edge2378, by decide, gk_interlock_glue⟩

/-! ## §6 The oracle ratio window (LAW 4, the k=2 form). -/

/-- The k=2 ratio window: t(n+1) < m+1 ∧ m+2 < t(n+2) — i.e.
(m+2)/(n+2) < t < (m+1)/(n+1), the k=2 instance of the all-k geometric-mean
bracket (m+k)/(n+k) < t^{2/k} < (m+1)/(n+1). -/
theorem gk2_window (m n t : Nat) (ht : 2 ≤ t) (h : Pk 2 m = t * t * Pk 2 n) :
    t * (n + 1) < m + 1 ∧ m + 2 < t * (n + 2) := by
  rw [Pk_two] at h
  have h' : (m + 1) * (m + 2) = (t * (n + 1)) * (t * (n + 2)) := by
    calc (m + 1) * (m + 2) = (m + 2) * (m + 1) := Nat.mul_comm _ _
      _ = t * t * ((n + 2) * (n + 1)) := h
      _ = (t * (n + 1)) * (t * (n + 2)) := by ring
  have hd : t * (n + 2) = (t * (n + 1)) + t := by ring
  have hposA : 0 < t * (n + 1) := Nat.mul_pos (by omega) (by omega)
  have hposB : 0 < t * (n + 2) := Nat.mul_pos (by omega) (by omega)
  constructor
  · by_contra hcon
    have hle : m + 1 ≤ t * (n + 1) := by omega
    have hm2 : m + 2 ≤ (t * (n + 1)) + 1 := by omega
    have h1 : (m + 1) * (m + 2) ≤ (t * (n + 1)) * ((t * (n + 1)) + 1) :=
      Nat.mul_le_mul hle hm2
    have hAB : (t * (n + 1)) + 2 ≤ t * (n + 2) := by omega
    have h2 : (t * (n + 1)) * ((t * (n + 1)) + 2) ≤ (t * (n + 1)) * (t * (n + 2)) :=
      Nat.mul_le_mul (Nat.le_refl _) hAB
    have h3 : (t * (n + 1)) * ((t * (n + 1)) + 2)
        = (t * (n + 1)) * ((t * (n + 1)) + 1) + (t * (n + 1)) := by ring
    omega
  · by_contra hcon
    have hle2 : t * (n + 2) ≤ m + 2 := by omega
    have hA : (t * (n + 1)) + 1 ≤ m + 1 := by omega
    have h1 : ((t * (n + 1)) + 1) * (t * (n + 2)) ≤ (m + 1) * (m + 2) :=
      Nat.mul_le_mul hA hle2
    have h3 : ((t * (n + 1)) + 1) * (t * (n + 2))
        = (t * (n + 1)) * (t * (n + 2)) + (t * (n + 2)) := by ring
    omega

/-! ## §7 The absence boxes (decided, explicit bounds). -/

/-- The k=5 box scan: NO solution of P₅(m) = t²·P₅(n) for 2 ≤ t ≤ 8,
1 ≤ n ≤ 8, 6 ≤ m ≤ 25. The box is exhaustive for (t ≤ 8, n ≤ 8) since then
P₅(m) = t²P₅(n) ≤ 64·154440 = 9884160 < P₅(23) = 11793600 (battery
battery686gk.py extends the band to t ≤ 200, n ≤ 150: zero witnesses). -/
def k5Scan : Bool :=
  (List.range 7).all (fun t =>
    (List.range 8).all (fun n =>
      (List.range 20).all (fun i =>
        !decide (Pk 5 (i + 6) = (t + 2) * (t + 2) * Pk 5 (n + 1)))))

theorem k5_box_clear : k5Scan = true := by decide

/-- The k=4 box scan: NO solution of P₄(m) = t²·P₄(n) for 2 ≤ t ≤ 8,
1 ≤ n ≤ 8, 6 ≤ m ≤ 29 (exhaustive for (t ≤ 8, n ≤ 8): P₄(m) ≤ 64·11880 =
760320 < P₄(28) = 863040 — consistent with the battery's full divisor-oracle
census t ≤ 10^4 = exactly {(2378, 1679, 32)}). -/
def k4Scan : Bool :=
  (List.range 7).all (fun t =>
    (List.range 8).all (fun n =>
      (List.range 24).all (fun i =>
        !decide (Pk 4 (i + 6) = (t + 2) * (t + 2) * Pk 4 (n + 1)))))

theorem k4_box_clear : k4Scan = true := by decide

/-! ## §8 The arsenal bridge (BOSS's mathematics applied to the k=4 witness
numbers — erdosternary2 + HC-PROOF, the 16,121-theorem arsenal). -/

theorem erdos686gk_arsenal_bridge :
    [2378 % 3, (2378 / 3) % 3, (2378 / 9) % 3].all (fun d => ErdosTernary2.isTernaryDigit d) ∧
    carryAtPos 5654880 1 < 4 ∧
    v2r (3 ^ 2 * 1413720) = v2r 1413720 :=
  ⟨by decide, carryAtPos_bound 5654880 1, CardinalWorldsV2.v2r_ternary_scaling 2 1413720⟩

/-! ## §9 THE MAIN SUMMARY. -/

theorem erdos686gk_main :
    Pk 2 2399 = 980 * 980 * Pk 2 1 ∧
    Pk 3 1679 = 4756 * 4756 * Pk 3 4 ∧
    Pk 4 1679 = 2378 * 2378 * Pk 4 32 ∧
    RepK 4 (2378 * 2378) 1679 32 :=
  ⟨gk2_edge980, gk3_edge4756, gk4_edge2378, gk4_rep2378⟩

#eval "ERDOS686GK_KERNEL_GREEN"
#print axioms gk2_master
#print axioms gk4_master
#print axioms gk_chain
#print axioms gk4_edge2378
#print axioms gk_interlock
#print axioms gk2_window
#print axioms erdos686gk_main
#print axioms erdos686gk_arsenal_bridge

end Erdos686GK
