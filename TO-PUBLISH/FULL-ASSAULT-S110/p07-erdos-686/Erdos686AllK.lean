import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

set_option maxRecDepth 65536

/-! # Erdős #686 — THE ALL-K LAW KERNEL (T5, Kernel 686-AK)

## THE PROBLEM (verbatim, erdosproblems.com/686)

> Can every integer $N \geq 2$ be written as
> \[N=\frac{\prod_{1\leq i\leq k}(m+i)}{\prod_{1\leq i\leq k}(n+i)}\]
> for some $k\geq 2$ and $m\geq n+k$?

(In-house reading consistent with K16/K26/K32/K42/GK: $n \geq 1$. `RepK k N m n`
below is verbatim the GK predicate: $\prod_{1\le i\le k}(m+i) = N\prod_{1\le i\le
k}(n+i)$, $n\ge 1$, $m \ge n+k$.)

## WHAT THIS KERNEL PROVES (statement first, proofs below — the NEW RULE)

This kernel is the LEAN FORM of the R13-D writeup's four theorems
(`COMPLETE_PROOF_ALLK.md`) — the layer the writeup had in prose + battery only —
plus the S110 attack layer:

1. **THE ALL-K ALL-N LAW (`erdos686_allk`)** — for EVERY $k\ge2$ and EVERY
   $n\ge1$ a $k$-witness of an integer $N \ge 2^k \ge 4$ exists, explicit and
   closed: $m := n + P_k(n)$ (the window product itself as the common multiple
   of every window factor), $N = \prod_{i=1}^{k}\bigl(P_k(n)/(n+i)+1\bigr)$.
   Unconditional: no hypotheses beyond $k\ge2$, $n\ge1$. (The writeup's
   minimal form $m = n + \mathrm{lcm}(n{+}1..n{+}k)$ is the same law with the
   least multiple; battery T2 verifies both constructions side by side.)
2. **THE INFINITE c-FAMILY LAW (`erdos686_allk_cfamily`)** — at fixed $(k,n)$,
   $m := n + c\cdot P_k(n)$ is a $k$-witness for EVERY $c\ge1$ — infinitely
   many witnesses per fixed $(k,n)$, all with $N \ge 2^k$.
3. **THE k-COMPOSITION LAW (`Pk_split`, `Pk_compose`, `repk_compose`)** — the
   split identity $P_{a+b}(x) = P_a(x)P_b(x+a)$ (the seam, pure ring
   induction) and the double-witness composition: $a$-witness of $N_1$ at
   $(m,n)$ + $b$-witness of $N_2$ at $(m+a, n+a)$ $\Rightarrow$ $(a{+}b)$-
   witness of $N_1N_2$ at $(m,n)$ (sizes supplied per instance — the
   writeup's honesty: the size law is NOT automatic).
4. **THE POWER-LADDER RECEIPTS (`ladder2/4/8/16`)** — $k=2$: $(7,1)$, $N=12$;
   $k=4$: $(61,1)$, $N=135408$; $k=8$: $(2521,1)$, $N=4560521631311492951780$;
   $k=16$: $(12252241,1)$, $N$ of 99 digits (the literal, decide-verified).
5. **THE LADDER k=5/6/7 RUNGS (`edge5/6/7`, `rep5/6/7`)** — $(61,1)$,
   $N=1489488$; $(421,1)$, $N=1160952744810$; $(841,1)$, $N=7629005427909294$ —
   genuine witnesses, but NOT the first ones (doubter audit S110/B07: the
   m-minimal $n=1$ witnesses are $(6,1)$, $N=77$; $(8,1)$, $N=429$; $(9,1)$,
   $N=1430$; $(10,1)$, $N=4862$ — see §5b `edge5t/6t/7t/8t`, battery T4b).
6. **THE k=8 TOWER (`tower_run`, `tower8_split`, `tower8_agree`, `rep8`)** —
   the 4-run of $k=2$-witnesses under $\Lambda_3 = 2520$, composed through the
   split law to the ladder $k=8$ rung witness — NOT by decide: the split chain
   (`Pk_split` × 6 + the run) computes it; `tower8_agree` ties the composed
   product to the 22-digit integer, `ladder8` re-proves it by decide.
7. **THE ARSENAL BRIDGE (`erdos686ak_arsenal_bridge`)** — ErdosTernary2 (the
   ternary digits of the k=5 witness node 61), CardinalWorlds (the carry bound
   + the exact carry law at the k=5 N-value), CardinalWorldsV2 (the
   ternary-scaling invariance of the 2-adic depth reader at the k=5 and k=8
   N-values) — Boss's mathematics on the fresh witness objects.
8. **THE COMPOSITION MIRROR (`ak_composition_mirror` — minted law)** — the
   window-split law ($\forall a,b,x$) AND the CardinalWorldsV2 packet-depth
   composition ($\forall j,k$) in one theorem: ONE composition law in two
   worlds, derived in the same breath (the #686 seam ⊗ the Arsenal seam).

Honest scope: Laws 1–8 hold unconditionally for all parameters (zero
hypotheses beyond $k\ge2$, $n\ge1$ where the reading demands them). The parent
corpus ask (the off-chain squares at $k\ge3$; smallest undetermined $N=4$)
and the SQUARE window ladder beyond $k=4$ remain open exactly as declared by
COMPLETE_PROOF_ALLK.md §9; the k=5 square channel has an extended certified
absence band (battery T8: $t\le600$, $n\le600$, root-matched exhaustive, 0)
but no proof of emptiness — the k=5 SQUARE classification is open. The
non-squareness of the construction values $N$ is verified $k\le48$ (battery
T1b), not proved for all $k$. -/
namespace Erdos686AK

/-! ## §0 The definitions (byte-agreement with 686-GK). -/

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

theorem Pk_step (k x : Nat) : Pk (k + 2) x = (x + k + 2) * Pk (k + 1) x := rfl

/-- **The window recurrence, ALL j**: P_{j+1}(x) = (x+j+1)·P_j(x) — the spine
of the All-K construction and of the split law (covers both defining bases). -/
theorem Pk_succ (j x : Nat) : Pk (j + 1) x = (x + j + 1) * Pk j x := by
  cases j with
  | zero => rfl
  | succ j => rfl

/-! ## §1 The window divisibility and size spine. -/

/-- Every window factor divides the window product: (n+i+1) ∣ P_k(n) for i < k. -/
theorem dvd_window (k n i : Nat) (hi : i < k) : (n + i + 1) ∣ Pk k n := by
  induction k with
  | zero => omega
  | succ k ih =>
    have hik : i < k ∨ i = k := by omega
    rcases hik with hlt | heq
    · obtain ⟨c, hc⟩ := ih hlt
      refine ⟨(n + k + 1) * c, ?_⟩
      rw [Pk_succ, hc]
      ring
    · refine ⟨Pk i n, ?_⟩
      rw [← heq, Pk_succ]

/-- The window product is positive. -/
theorem pk_pos (k n : Nat) : 0 < Pk k n := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [Pk_succ]
    exact Nat.mul_pos (by omega) ih

/-- The last-factor bound: the outermost window factor is the largest one,
n + j + 1 ≤ P_{j+1}(n). -/
theorem pk_ge_last (j n : Nat) : n + j + 1 ≤ Pk (j + 1) n := by
  rw [Pk_succ]
  have h1 : 1 ≤ Pk j n := by have := pk_pos j n; omega
  have h := Nat.mul_le_mul_left (n + j + 1) h1
  omega

/-- The window size bound: for k ≥ 1, n + k ≤ P_k(n). -/
theorem pk_ge (k n : Nat) (hk : 1 ≤ k) : n + k ≤ Pk k n := by
  cases k with
  | zero => omega
  | succ k' => exact pk_ge_last k' n

/-! ## §2 THE SHIFT LEMMA (the All-K engine).

If L is a common multiple of the whole window n+1..n+k (that is, (n+i+1) ∣ L
for every i < k), then the shifted window at m = n+L factors through the
original: P_k(n+L) = Q · P_k(n) with Q := ∏ (L/(n+i+1)+1) ≥ 2^k. This is the
complete arithmetic content of the All-K law (Theorem 1 of the writeup). -/

theorem Pk_shift (k n L : Nat) (hL : ∀ i, i < k → (n + i + 1) ∣ L) (hpos : 0 < L) :
    ∃ Q, Pk k (n + L) = Q * Pk k n ∧ 2 ^ k ≤ Q := by
  induction k with
  | zero =>
    refine ⟨1, ?_, ?_⟩
    · rfl
    · decide
  | succ k ih =>
    obtain ⟨c, hc⟩ := hL k (by omega)
    have hLk : ∀ i, i < k → (n + i + 1) ∣ L := fun i hi => hL i (by omega)
    obtain ⟨Q, hQ, hQ2⟩ := ih hLk
    have key : n + L + k + 1 = (n + k + 1) * (c + 1) := by rw [hc]; ring
    have c1 : 1 ≤ c := by
      cases c with
      | zero => omega
      | succ c' => omega
    refine ⟨(c + 1) * Q, ?_, ?_⟩
    · rw [Pk_succ, Pk_succ, key, hQ]
      ring
    · rw [Nat.pow_succ, Nat.mul_comm (c + 1) Q]
      exact Nat.mul_le_mul hQ2 (by omega)

/-! ## §3 THE ALL-K ALL-N LAW (the main theorem) + the infinite c-family. -/

/-- **THE ALL-K ALL-N LAW (the R13-D Theorem 1 in Lean).** For EVERY window
length k ≥ 2 and EVERY base n ≥ 1 there is a k-witness of an integer N ≥ 2^k
≥ 4 — explicitly m := n + P_k(n) (the window product itself is a common
multiple of all its factors) and N the product of the term-wise quotients.
A k-window representation of an integer N ≥ 2 exists for every k ≥ 2,
uniformly above every base n ≥ 1, in closed form. -/
theorem erdos686_allk (k n : Nat) (hk : 2 ≤ k) (hn : 1 ≤ n) :
    ∃ m N, RepK k N m n ∧ 2 ^ k ≤ N := by
  have hL : ∀ i, i < k → (n + i + 1) ∣ Pk k n := dvd_window k n
  have hpos : 0 < Pk k n := pk_pos k n
  obtain ⟨Q, hQ, hQ2⟩ := Pk_shift k n (Pk k n) hL hpos
  have hge : n + k ≤ Pk k n := pk_ge k n (by omega)
  refine ⟨n + Pk k n, Q, ⟨hQ, hn, ?_⟩, hQ2⟩
  omega

/-- **THE INFINITE c-FAMILY LAW.** At FIXED (k, n) there are infinitely many
witnesses: for every c ≥ 1, m := n + c·P_k(n) is again a k-witness of an
integer N ≥ 2^k (the c-multiple of the window product is again a common
multiple of every window factor). -/
theorem erdos686_allk_cfamily (k n c : Nat) (hk : 2 ≤ k) (hn : 1 ≤ n) (hc : 1 ≤ c) :
    ∃ m N, RepK k N m n ∧ 2 ^ k ≤ N := by
  have hL : ∀ i, i < k → (n + i + 1) ∣ c * Pk k n := by
    intro i hi
    obtain ⟨d, hd⟩ := dvd_window k n i hi
    exact ⟨c * d, by rw [hd]; ring⟩
  obtain ⟨Q, hQ, hQ2⟩ :=
    Pk_shift k n (c * Pk k n) hL (Nat.mul_pos (by omega) (pk_pos k n))
  have hge : n + k ≤ Pk k n := pk_ge k n (by omega)
  have hcm : 1 * Pk k n ≤ c * Pk k n := Nat.mul_le_mul (by omega) (Nat.le_refl _)
  refine ⟨n + c * Pk k n, Q, ⟨hQ, hn, ?_⟩, hQ2⟩
  omega

/-! ## §4 THE k-COMPOSITION LAW (the split identity + the composition). -/

/-- **THE SPLIT IDENTITY (the seam).** P_{a+b}(x) = P_a(x) · P_b(x+a) for all
a, b, x — the writeup's Theorem 3, proved here by pure ring induction. -/
theorem Pk_split (a b x : Nat) : Pk (a + b) x = Pk a x * Pk b (x + a) := by
  induction b with
  | zero => rw [Nat.add_zero, Pk_zero, Nat.mul_one]
  | succ b ih =>
    rw [← Nat.add_assoc, Pk_succ, Pk_succ, ih]
    ring

/-- **THE COMPOSITION LAW.** If (m, n) is an a-witness of N₁ and the shifted
pair (m+a, n+a) is a b-witness of N₂, then (m, n) is an (a+b)-witness of
N₁·N₂. -/
theorem Pk_compose (a b m n N1 N2 : Nat)
    (h1 : Pk a m = N1 * Pk a n) (h2 : Pk b (m + a) = N2 * Pk b (n + a)) :
    Pk (a + b) m = (N1 * N2) * Pk (a + b) n := by
  rw [Pk_split a b m, Pk_split a b n, h1, h2]
  ring

/-- RepK-level composition: the sizes compose when supplied per instance (the
writeup's honesty — the size law m ≥ n+a+b is NOT automatic from the two
witness relations; here it is a hypothesis, verified per instantiation). -/
theorem repk_compose (a b m n N1 N2 : Nat)
    (hn : 1 ≤ n) (hs : n + a + b ≤ m)
    (h1 : Pk a m = N1 * Pk a n) (h2 : Pk b (m + a) = N2 * Pk b (n + a)) :
    RepK (a + b) (N1 * N2) m n :=
  ⟨Pk_compose a b m n N1 N2 h1 h2, hn, hs⟩

/-! ## §5 THE POWER-LADDER RECEIPTS + THE LADDER k=5, k=6, k=7 RUNGS. -/

/-- k=2 rung: (7,1), N = 12 (8·9 = 12·2·3). -/
theorem ladder2 : Pk 2 7 = 12 * Pk 2 1 := by decide

/-- k=4 rung: (61,1), N = 135408. -/
theorem ladder4 : Pk 4 61 = 135408 * Pk 4 1 := by decide

/-- k=8 rung: (2521,1), N = 4560521631311492951780 — the ladder k=8 rung (the
tower over the 4-run of k=2-witnesses under Λ₃ = 2520). NOT the first k=8
witness — the m-minimal n=1 one is (10,1), N = 4862 (see `edge8t`). -/
theorem ladder8 : Pk 8 2521 = 4560521631311492951780 * Pk 8 1 := by decide

/-- k=16 rung: (12252241,1), N of 99 digits — the power ladder's a=4 receipt
(the literal is the exact quotient P₁₆(12252241)/P₁₆(1), battery T3b). -/
theorem ladder16 :
    Pk 16 12252241 =
      725078115398750106741311818703348803968281898479520313550931927144968083356549957688136641831594050
        * Pk 16 1 := by
  decide

/-- The ladder k=5 rung: (61,1), N = 1489488
(62·63·64·65·66 = 1489488·2·3·4·5·6). NOT the first k=5 witness — see `edge5t`. -/
theorem edge5 : Pk 5 61 = 1489488 * Pk 5 1 := by decide

/-- The ladder k=6 rung: (421,1), N = 1160952744810 (not the first — see `edge6t`). -/
theorem edge6 : Pk 6 421 = 1160952744810 * Pk 6 1 := by decide

/-- The ladder k=7 rung: (841,1), N = 7629005427909294 (not the first — see `edge7t`). -/
theorem edge7 : Pk 7 841 = 7629005427909294 * Pk 7 1 := by decide

theorem rep5 : RepK 5 1489488 61 1 := ⟨edge5, by decide, by decide⟩
theorem rep6 : RepK 6 1160952744810 421 1 := ⟨edge6, by decide, by decide⟩
theorem rep7 : RepK 7 7629005427909294 841 1 := ⟨edge7, by decide, by decide⟩
theorem rep16 :
    RepK 16
      725078115398750106741311818703348803968281898479520313550931927144968083356549957688136641831594050
      12252241 1 :=
  ⟨ladder16, by decide, by decide⟩

/-! ## §5b THE TRUE-FIRST RECEIPTS (doubter audit S110/B07).

The ladder rungs (61,1)/(421,1)/(841,1)/(2521,1) are genuine witnesses but are
NOT the first k-witnesses: the m-minimal n=1 witnesses are (6,1) N=77,
(8,1) N=429, (9,1) N=1430, (10,1) N=4862 (e.g. 7·8·9·10·11 = 77·2·3·4·5·6) —
battery T4b/T4c, doubter686ak.py D9. The false "FIRST witness" prose inherited
from the R13-D writeup is corrected across this cell by this audit. -/

/-- The TRUE first k=5 witness (m-minimal at n=1): (6,1), N = 77. -/
theorem edge5t : Pk 5 6 = 77 * Pk 5 1 := by decide

/-- The TRUE first k=6 witness: (8,1), N = 429. -/
theorem edge6t : Pk 6 8 = 429 * Pk 6 1 := by decide

/-- The TRUE first k=7 witness: (9,1), N = 1430. -/
theorem edge7t : Pk 7 9 = 1430 * Pk 7 1 := by decide

/-- The TRUE first k=8 witness: (10,1), N = 4862 (11·12·…·18 = 4862·2·3·…·9). -/
theorem edge8t : Pk 8 10 = 4862 * Pk 8 1 := by decide

theorem rep5t : RepK 5 77 6 1 := ⟨edge5t, by decide, by decide⟩
theorem rep6t : RepK 6 429 8 1 := ⟨edge6t, by decide, by decide⟩
theorem rep7t : RepK 7 1430 9 1 := ⟨edge7t, by decide, by decide⟩
theorem rep8t : RepK 8 4862 10 1 := ⟨edge8t, by decide, by decide⟩

/-! ## §6 THE k=8 TOWER (the composition law firing at k=2→8). -/

/-- The 4-run of k=2 witnesses under Λ₃ = 2520 (each quotient
P₂(2521+2s)/P₂(1+2s) is an integer ≥ 2, s = 0..3). -/
theorem tower_run :
    Pk 2 2521 = 1060501 * Pk 2 1 ∧
    Pk 2 2523 = 318655 * Pk 2 3 ∧
    Pk 2 2525 = 151981 * Pk 2 5 ∧
    Pk 2 2527 = 88796 * Pk 2 7 := by
  decide

/-- **THE TOWER DECOMPOSITION** — the split law composes the 4-run into the
k=8 witness: P₈(2521) = (1060501·318655·151981·88796)·P₈(1). NOT by decide:
six applications of `Pk_split` (8→4+4, 4→2+2 twice, on both m- and n-nodes)
plus the run — the composition law doing the work. -/
theorem tower8_split :
    Pk 8 2521 = (1060501 * 318655 * 151981 * 88796) * Pk 8 1 := by
  have e8m : Pk 8 2521 = Pk 4 2521 * Pk 4 2525 := Pk_split 4 4 2521
  have e4a : Pk 4 2521 = Pk 2 2521 * Pk 2 2523 := Pk_split 2 2 2521
  have e4b : Pk 4 2525 = Pk 2 2525 * Pk 2 2527 := Pk_split 2 2 2525
  have e8n : Pk 8 1 = Pk 4 1 * Pk 4 5 := Pk_split 4 4 1
  have e4c : Pk 4 1 = Pk 2 1 * Pk 2 3 := Pk_split 2 2 1
  have e4d : Pk 4 5 = Pk 2 5 * Pk 2 7 := Pk_split 2 2 5
  obtain ⟨r0, r1, r2, r3⟩ := tower_run
  rw [e8m, e4a, e4b, r0, r1, r2, r3, e8n, e4c, e4d]
  ring

/-- The two forms of N8 agree (the split-composed product IS the 22-digit
integer): 4560521631311492951780 = 1060501·318655·151981·88796. -/
theorem tower8_agree :
    4560521631311492951780 = 1060501 * 318655 * 151981 * 88796 := by decide

/-- The ladder k=8 rung as a RepK (sizes: 2521 ≥ 1 + 8 ✓). -/
theorem rep8 : RepK 8 4560521631311492951780 2521 1 :=
  ⟨ladder8, by decide, by decide⟩

/-! ## §7 THE ARSENAL BRIDGE (Boss's mathematics on the fresh witness objects). -/

/-- ErdosTernary2 + CardinalWorlds + CardinalWorldsV2 applied to the fresh
k=5 / k=8 witness objects: the ternary digits of the k=5 witness node 61
(61 = 2·27 + 0·9 + 2·3 + 1 — every digit admissible); the carry bound and
the exact carry law at the k=5 N-value; the ternary-scaling invariance of the
2-adic depth reader at the k=5 and k=8 N-values. -/
theorem erdos686ak_arsenal_bridge :
    [61 % 3, (61 / 3) % 3, (61 / 9) % 3, (61 / 27) % 3].all
        (fun d => ErdosTernary2.isTernaryDigit d) = true ∧
    61 = 2 * 27 + 0 * 9 + 2 * 3 + 1 ∧
    carryAtPos 1489488 1 < 4 ∧
    carryAtPos 1489488 1 = 1489488 % 3 ∧
    v2r (3 ^ 2 * 1489488) = v2r 1489488 ∧
    v2r (3 ^ 2 * 4560521631311492951780) = v2r 4560521631311492951780 :=
  ⟨by decide, by decide, carryAtPos_bound 1489488 1,
    CardinalWorldsV2.carryAtPos_one_exact 1489488,
    CardinalWorldsV2.v2r_ternary_scaling 2 1489488,
    CardinalWorldsV2.v2r_ternary_scaling 2 4560521631311492951780⟩

/-! ## §8 THE COMPOSITION MIRROR (minted law: one composition law, two worlds). -/

/-- **THE COMPOSITION MIRROR** — the window-split identity (∀ a b x,
P_{a+b}(x) = P_a(x)·P_b(x+a) — the #686 seam) AND the CardinalWorldsV2
packet-depth composition (∀ j k, packet(j+k) = packetMul packet(j) packet(k)
— the Arsenal's information-depth seam): ONE composition law in two worlds,
derived in the same breath. Concatenating window lengths is multiplying
packets coordinatewise. -/
theorem ak_composition_mirror :
    (∀ a b x : Nat, Pk (a + b) x = Pk a x * Pk b (x + a)) ∧
    (∀ j k : Nat, gstThreeWorldExponentialPacketS (j + k)
      = CardinalWorldsV2.packetMul
          (gstThreeWorldExponentialPacketS j)
          (gstThreeWorldExponentialPacketS k)) :=
  ⟨Pk_split, CardinalWorldsV2.packet_add⟩

/-! ## §9 THE MAIN SUMMARY. -/

theorem erdos686ak_main :
    (∀ k n : Nat, 2 ≤ k → 1 ≤ n → ∃ m N, RepK k N m n ∧ 2 ^ k ≤ N) ∧
    RepK 5 1489488 61 1 ∧
    RepK 6 1160952744810 421 1 ∧
    RepK 7 7629005427909294 841 1 ∧
    RepK 8 4560521631311492951780 2521 1 ∧
    RepK 16
      725078115398750106741311818703348803968281898479520313550931927144968083356549957688136641831594050
      12252241 1 ∧
    Pk 8 2521 = (1060501 * 318655 * 151981 * 88796) * Pk 8 1 ∧
    (∀ a b x : Nat, Pk (a + b) x = Pk a x * Pk b (x + a)) ∧
    (∀ j k : Nat, gstThreeWorldExponentialPacketS (j + k)
      = CardinalWorldsV2.packetMul
          (gstThreeWorldExponentialPacketS j)
          (gstThreeWorldExponentialPacketS k)) :=
  ⟨erdos686_allk, rep5, rep6, rep7, rep8, rep16, tower8_split, Pk_split,
    fun j k => CardinalWorldsV2.packet_add j k⟩

#eval "ERDOS686AK_KERNEL_GREEN"
#print axioms erdos686_allk
#print axioms erdos686_allk_cfamily
#print axioms Pk_split
#print axioms Pk_compose
#print axioms tower8_split
#print axioms ak_composition_mirror
#print axioms erdos686ak_arsenal_bridge
#print axioms erdos686ak_main

end Erdos686AK
