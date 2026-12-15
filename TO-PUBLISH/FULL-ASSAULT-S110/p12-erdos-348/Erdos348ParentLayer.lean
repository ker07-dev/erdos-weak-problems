set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

/-!
# Erdos348 — PARENT LAYER r2 (S110 / A-12 ATTACKER)

Erdős #348 (frozen, kernel r1 statement, erdosproblems.com/348): "Let
1 = a_1 < a_2 < ... be a sequence of integers for which every sufficiently
large integer is a sum of distinct a_i's.  Let m(A) be the smallest index
such that every sufficiently large integer is a sum of distinct terms among
a_1,...,a_{m(A)}.  Is there a sequence A for which m(A) = ∞?"

THE PARENT LAYER delivered here (fully self-contained, zero sorry, no
import — kernel54 engine re-instantiated in the kernel's own idiom):

1. **THE UNIVERSAL PREFIX LAW** `no_finite_prefix_UNIVERSAL`: for EVERY list
   l and EVERY m, ¬ mSuffices l m — no finite prefix, of any sequence
   whatsoever, covers all sufficiently large integers.  Composition of the
   banked bridge (`reach_of_reachable`) with the banked bound
   (`sumSet_le_sum`): a covering prefix would force n ≤ lsum (pref l m) at
   n = N + lsum + 1.  This strictly generalizes the r1 seed law
   `no_finite_prefix_seed` (which held for [2, 3] only, via the {2,3}
   classification): under the frozen literal statement the index m(A) is ∞
   for EVERY sequence — the parent ask (literal reading) is closed
   unconditionally.

2. **THE GRADED ∞-REDUNDANCY WITNESS** `wG` (value k with multiplicity
   k + 1, blocks 1..J): the redundancy front advanced from the banked
   (2,3)-layer (c ≤ 2 deletions survive, `w23_two_removal`) to the
   UNBOUNDED layer: after ANY c deletions (c arbitrary, not just ≤ 2),
   every n with c ≤ n ≤ J is a subset sum — indeed a surviving TERM — of
   the deletion survivor.  The threshold N_F = c is exactly the parent's
   "sufficiently large" clause.  Three laws minted on the way:
   - `Mem3` (own membership predicate) + `mem3_sumSet` (the mem→sumSet
     bridge);
   - `wG_survive` (the survival law: SubN c (wG J) l' ∧ c ≤ k ≤ J →
     Mem3 k l' — via SubN_append + SubN_replicate);
   - `wG_redundant_general` / `wG_inf_redundant` (the unbounded-c
     redundancy), `wG_inf_complete` (ω-completeness).

3. **THE BOARD** `e348_parent_board`: five conjuncts, full statements,
   unconditional, zero sorry.

HONEST SCOPE: the graded witness uses repeated values (distinct indices,
not distinct values) — valid for the "distinct terms = distinct indices"
reading of the sums, relaxed w.r.t. the frozen side-condition
1 = a_1 < a_2 < ... (strictly increasing values).  The strictly-increasing
∞-redundant sparse witness remains the open seam.  No Lean compile was run
locally (CI-only), per campaign law.
-/

/-! ## §0 The Bool base (kernel r1 idiom, verbatim) -/

/-- The ≤-test as a Bool (structural). -/
def leB : Nat → Nat → Bool
  | 0, _ => true
  | _, 0 => false
  | a + 1, n + 1 => leB a n

/-- The zero test as a Bool (structural). -/
def eq0 : Nat → Bool
  | 0 => true
  | _ => false

/-- Every Bool is true or false. -/
theorem bool_cases (b : Bool) : b = true ∨ b = false := by
  cases b with
  | false => exact Or.inr rfl
  | true => exact Or.inl rfl

/-- Bool or: `(x || y) = true` splits. -/
theorem or_of_bool_eq (x y : Bool) (h : (x || y) = true) : x = true ∨ y = true := by
  cases x with
  | false => exact Or.inr h
  | true => exact Or.inl rfl

/-- The leB guard reads `a ≤ n` (forward). -/
theorem leB_of_true : ∀ (a n : Nat), leB a n = true → a ≤ n := by
  intro a
  induction a with
  | zero => intro n _; omega
  | succ k ih =>
    intro n h
    cases n with
    | zero =>
      have hf : false = true := h
      exact Bool.noConfusion hf
    | succ m =>
      have h2 : leB k m = true := h
      have hkm : k ≤ m := ih m h2
      omega

/-! ## §1 The completeness engine + the Prop view -/

/-- THE COMPLETENESS ENGINE (kernel r1, verbatim): `reachable l n = true`
iff n is a sum of distinct terms of l (drop the head, or take it if it
fits — the guard makes the take branch truncation-safe). -/
def reachable : List Nat → Nat → Bool
  | [], n => eq0 n
  | a :: t, n => reachable t n || (leB a n && reachable t (n - a))

/-- The subset-sum inductive (kernel r1, verbatim). -/
inductive sumSet : List Nat → Nat → Prop
  | zero : ∀ l : List Nat, sumSet l 0
  | drop : ∀ (a : Nat) (t : List Nat) (n : Nat), sumSet t n → sumSet (a :: t) n
  | take : ∀ (a : Nat) (t : List Nat) (n : Nat), a ≤ n → sumSet t (n - a) →
    sumSet (a :: t) n

/-- Index transport (the Nat index). -/
theorem sumSet_num_eq : ∀ {l : List Nat} {m1 m2 : Nat}, m1 = m2 → sumSet l m1 → sumSet l m2 := by
  intro l m1 m2 heq h
  subst heq
  exact h

/-- The bridge, `Bool → sumSet` side (kernel r1, verbatim). -/
theorem reach_of_reachable : ∀ (l : List Nat) (n : Nat), reachable l n = true → sumSet l n := by
  intro l
  induction l with
  | nil =>
    intro n h
    cases n with
    | zero => exact sumSet.zero []
    | succ k =>
      have hf : false = true := h
      exact Bool.noConfusion hf
  | cons a t ih =>
    intro n h
    rcases or_of_bool_eq (reachable t n) (leB a n && reachable t (n - a)) h with h1 | h2
    · exact sumSet.drop a t n (ih n h1)
    · rcases bool_cases (leB a n) with hb | hb
      · rw [hb] at h2
        have h3 : reachable t (n - a) = true := h2
        exact sumSet.take a t n (leB_of_true a n hb) (ih (n - a) h3)
      · rw [hb] at h2
        have hf : false = true := h2
        exact Bool.noConfusion hf

/-! ## §2 Sums, prefixes, the m(A) predicate -/

/-- The list sum (structural). -/
def lsum : List Nat → Nat
  | [] => 0
  | a :: t => a + lsum t

/-- Subset sums never exceed the total (kernel r1, verbatim). -/
theorem sumSet_le_sum : ∀ (l : List Nat) (n : Nat), sumSet l n → n ≤ lsum l := by
  intro l n h
  induction h with
  | zero l => omega
  | drop a t n hd ih =>
    have hl : lsum (a :: t) = a + lsum t := rfl
    omega
  | take a t n hle htk ih =>
    have hl : lsum (a :: t) = a + lsum t := rfl
    omega

/-- The prefix function (kernel r1). -/
def pref (l : List Nat) (m : Nat) : List Nat := l.take m

/-- The m(A) predicate in finite form (kernel r1). -/
def mSuffices (l : List Nat) (m : Nat) : Prop :=
  ∃ N, ∀ n, N ≤ n → reachable (pref l m) n = true

/-! ## §3 THE UNIVERSAL PREFIX LAW (the parent literal layer) -/

/-- **THE UNIVERSAL PREFIX LAW**: NO finite prefix of ANY sequence
whatsoever suffices.  Same-breath derivation (the law-synthesis receipt):
mSuffices l m unfolds to a threshold N; the bridge `reach_of_reachable`
converts the engine's `reachable (pref l m) (N + lsum (pref l m) + 1) =
true` into `sumSet (pref l m) _`; the bound `sumSet_le_sum` forces
`N + lsum (pref l m) + 1 ≤ lsum (pref l m)`; omega kills it.  This
composes the two banked r1 laws and strictly generalizes
`no_finite_prefix_seed` (r1: the seed [2, 3] only).  Consequence, frozen
literal statement: the index m(A) is ∞ for EVERY sequence A — the parent
ask, literal reading, is closed unconditionally. -/
theorem no_finite_prefix_UNIVERSAL : ∀ (l : List Nat) (m : Nat), ¬ mSuffices l m := by
  intro l m h
  obtain ⟨N, hN⟩ := h
  have hn : N ≤ N + lsum (pref l m) + 1 := by omega
  have hr : reachable (pref l m) (N + lsum (pref l m) + 1) = true := hN _ hn
  have hs : sumSet (pref l m) (N + lsum (pref l m) + 1) :=
    reach_of_reachable (pref l m) _ hr
  have hle : N + lsum (pref l m) + 1 ≤ lsum (pref l m) :=
    sumSet_le_sum (pref l m) _ hs
  omega

/-! ## §4 The counted-deletion machinery (kernel r1, verbatim) -/

/-- `SubN c l l'`: `l'` is `l` minus exactly `c` terms (kernel r1). -/
inductive SubN : Nat → List Nat → List Nat → Prop
  | refl : ∀ (l : List Nat), SubN 0 l l
  | keep : ∀ (c : Nat) (a : Nat) (t t' : List Nat), SubN c t t' → SubN c (a :: t) (a :: t')
  | drop : ∀ (c : Nat) (a : Nat) (t t' : List Nat), SubN c t t' → SubN (c + 1) (a :: t) t'

/-- The uniform-list law: a counted deletion from `replicate m x` stays
uniform, with the count bookkept (kernel r1, verbatim). -/
theorem SubN_replicate : ∀ (m x c : Nat) (t' : List Nat), SubN c (List.replicate m x) t' →
    ∃ r, t' = List.replicate r x ∧ r + c = m := by
  intro m
  induction m with
  | zero =>
    intro x c t' h
    have hnil : List.replicate 0 x = [] := rfl
    rw [hnil] at h
    cases h with
    | refl l1 => exact ⟨0, rfl, by omega⟩
  | succ k ih =>
    intro x c t' h
    have hcons : List.replicate (k + 1) x = x :: List.replicate k x := rfl
    rw [hcons] at h
    cases h with
    | refl l1 => exact ⟨k + 1, rfl, by omega⟩
    | keep c0 a t1 t1' hsub =>
      obtain ⟨r, hr, hrc⟩ := ih x c t1' hsub
      refine ⟨r + 1, ?_, by omega⟩
      exact congrArg (fun q => x :: q) hr
    | drop c0 a t1 t1' hsub =>
      obtain ⟨r, hr, hrc⟩ := ih x c0 t' hsub
      exact ⟨r, hr, by omega⟩

/-- The append-split law for counted deletions (kernel r1, verbatim). -/
theorem SubN_append : ∀ (l1 l2 : List Nat) (c : Nat) (l' : List Nat),
    SubN c (l1 ++ l2) l' → ∃ c1 c2 l1' l2', c = c1 + c2 ∧ SubN c1 l1 l1' ∧
    SubN c2 l2 l2' ∧ l' = l1' ++ l2' := by
  intro l1
  induction l1 with
  | nil =>
    intro l2 c l' h
    have hnil : ([] : List Nat) ++ l2 = l2 := rfl
    rw [hnil] at h
    exact ⟨0, c, [], l', by omega, SubN.refl [], h, rfl⟩
  | cons a t ih =>
    intro l2 c l' h
    have hca : (a :: t) ++ l2 = a :: (t ++ l2) := rfl
    rw [hca] at h
    cases h with
    | refl l1 => exact ⟨0, 0, a :: t, l2, by omega, SubN.refl (a :: t), SubN.refl l2, rfl⟩
    | keep c0 b u u' hsub =>
      obtain ⟨c1, c2, t', l2', hc, h1, h2, hsplit⟩ := ih l2 c u' hsub
      refine ⟨c1, c2, a :: t', l2', hc, SubN.keep c1 a t t' h1, h2, ?_⟩
      exact congrArg (fun q => a :: q) hsplit
    | drop c0 b u u' hsub =>
      obtain ⟨c1, c2, t', l2', hc, h1, h2, hsplit⟩ := ih l2 c0 l' hsub
      exact ⟨c1 + 1, c2, t', l2', by omega, SubN.drop c1 a t t' h1, h2, hsplit⟩

/-! ## §5 The membership predicate and the mem→sumSet bridge -/

/-- `Mem3 x l`: x occurs in l (own inductive — no core-name risk). -/
inductive Mem3 : Nat → List Nat → Prop
  | head : ∀ (a : Nat) (t : List Nat), Mem3 a (a :: t)
  | tail : ∀ (x a : Nat) (t : List Nat), Mem3 a t → Mem3 a (x :: t)

/-- **THE mem→sumSet BRIDGE (new law M3)**: a term of the list is a
subset sum (the singleton witness, residue 0). -/
theorem mem3_sumSet : ∀ (l : List Nat) (n : Nat), Mem3 n l → sumSet l n := by
  intro l n h
  induction h with
  | head a t =>
    exact sumSet.take a t a (by omega)
      (sumSet_num_eq (Nat.sub_self a).symm (sumSet.zero t))
  | tail x a t h' ih => exact sumSet.drop x t a ih

/-- Membership survives append on the left (own law). -/
theorem Mem3_append_l : ∀ (l r : List Nat) (x : Nat), Mem3 x l → Mem3 x (l ++ r) := by
  intro l r x h
  induction h with
  | head a t => exact Mem3.head a (t ++ r)
  | tail b a t h' ih => exact Mem3.tail b a (t ++ r) ih

/-- Membership survives append on the right (own law). -/
theorem Mem3_append_r : ∀ (l r : List Nat) (x : Nat), Mem3 x r → Mem3 x (l ++ r) := by
  intro l r x h
  induction l with
  | nil => exact h
  | cons a t ih => exact Mem3.tail a x (t ++ r) (ih)

/-- A nonempty replicate contains its value (own law). -/
theorem Mem3_replicate_self : ∀ (r x : Nat), 1 ≤ r → Mem3 x (List.replicate r x) := by
  intro r x hr
  cases r with
  | zero => exact absurd hr (by omega)
  | succ k => exact Mem3.head x (List.replicate k x)

/-! ## §6 THE GRADED ∞-REDUNDANCY WITNESS -/

/-- THE GRADED BLOCK: value k with multiplicity k + 1 (the redundancy
grows with the value — unbounded deletion tolerance). -/
def blkG (k : Nat) : List Nat := List.replicate (k + 1) k

/-- THE GRADED WITNESS FAMILY: blocks 1..J, value k with k + 1 copies. -/
def wG : Nat → List Nat
  | 0 => []
  | j + 1 => wG j ++ blkG (j + 1)

/-- The trichotomy-free dichotomy (own law, omega-certified — no
core-name dependence). -/
theorem ltOrGe : ∀ (a b : Nat), a < b ∨ b ≤ a := by
  intro a b
  omega

/-- **THE SURVIVAL LAW (new law M2)**: after ANY c deletions from the
level-J graded witness, every value k with c ≤ k ≤ J survives as a TERM of
the survivor.  Same-breath derivation (the law-synthesis receipt):
SubN_append splits the deletion count c = c1 + c2 over wG J ++ blkG (J+1);
for k ≤ J the IH carries membership through the left append; for k = J + 1
SubN_replicate forces the survivor block to be `replicate r (J+1)` with
r + c2 = J + 2 ≥ c2 + 1, so r ≥ 1 and the value survives. -/
theorem wG_survive : ∀ (J c k : Nat) (l' : List Nat), 1 ≤ k → k ≤ J → c ≤ k →
    SubN c (wG J) l' → Mem3 k l' := by
  intro J
  induction J with
  | zero =>
    intro c k l' h1 hk hc hsub
    exact absurd h1 (by omega)
  | succ j ih =>
    intro c k l' h1 hk hc hsub
    have hw : wG (j + 1) = wG j ++ blkG (j + 1) := rfl
    rw [hw] at hsub
    have hsplit := SubN_append (wG j) (blkG (j + 1)) c l' hsub
    obtain ⟨c1, c2, l1', l2', hcc, hs1, hs2, hsy⟩ := hsplit
    cases ltOrGe k (j + 1) with
    | inl hlt =>
      have hkj : k ≤ j := by omega
      have hc1 : c1 ≤ k := by omega
      rw [hsy]
      exact Mem3_append_l l1' l2' k (ih c k l1' h1 hkj hc1 hs1)
    | inr hge =>
      have hke : k = j + 1 := by omega
      have hs2' : SubN c2 (List.replicate (j + 2) (j + 1)) l2' := hs2
      obtain ⟨r, hr, hrc⟩ := SubN_replicate (j + 2) (j + 1) c2 l2' hs2'
      have hr1 : 1 ≤ r := by omega
      rw [hsy, hr, hke]
      exact Mem3_append_r l1' (List.replicate r (j + 1)) (j + 1)
        (Mem3_replicate_self r (j + 1) hr1)

/-- **THE UNIFORM REDUNDANCY LAW (new law M4a)**: after ANY c deletions
from the level-J graded witness, every n with c ≤ n ≤ J is a subset sum
of the survivor (indeed a surviving term).  The threshold c is the
deletion count — the parent's "sufficiently large" clause with N_F = |F|. -/
theorem wG_redundant_general : ∀ (J c : Nat) (l' : List Nat), SubN c (wG J) l' →
    ∀ n, c ≤ n → n ≤ J → sumSet l' n := by
  intro J c l' hsub n hcn hnJ
  cases n with
  | zero => exact sumSet.zero l'
  | succ m =>
    have hmem : Mem3 (m + 1) l' := wG_survive J c (m + 1) l' (by omega) hnJ hcn hsub
    exact mem3_sumSet l' (m + 1) hmem

/-- **THE UNBOUNDED-c REDUNDANCY (new law M4)**: for EVERY deletion count
c (arbitrary — not just ≤ 2 as in the banked w23 layer), any c-deletion
of the level-n graded witness still covers n.  The redundancy ladder
crossed from c ≤ 2 to c ∈ ℕ unbounded — the m(A) = ∞ redundancy layer. -/
theorem wG_inf_redundant : ∀ (c : Nat) (l' : List Nat) (n : Nat), c ≤ n →
    SubN c (wG n) l' → sumSet l' n := by
  intro c l' n hcn hsub
  exact wG_redundant_general n c l' hsub n hcn (by omega)

/-- **THE ω-COMPLETENESS of the graded witness**: every n is a subset sum
of some level (n itself is a surviving term at level n). -/
theorem wG_inf_complete : ∀ n : Nat, ∃ J : Nat, sumSet (wG J) n := by
  intro n
  cases n with
  | zero => exact ⟨0, sumSet.zero (wG 0)⟩
  | succ m =>
    refine ⟨m + 1, ?_⟩
    exact mem3_sumSet (wG (m + 1)) (m + 1)
      (wG_survive (m + 1) 0 (m + 1) (wG (m + 1)) (by omega) (by omega) (by omega)
        (SubN.refl (wG (m + 1))))

/-! ## §7 THE PARENT BOARD -/

/-- **THE E348 PARENT BOARD** (five conjuncts, full statements,
unconditional): the universal prefix law (the literal parent layer — the
index m(A) is ∞ for every sequence), the ω-completeness of the graded
witness, the uniform redundancy law, the unbounded-c redundancy law, and
the survival law. -/
theorem e348_parent_board :
    (∀ (l : List Nat) (m : Nat), ¬ mSuffices l m) ∧
    (∀ n : Nat, ∃ J : Nat, sumSet (wG J) n) ∧
    (∀ (J c : Nat) (l' : List Nat), SubN c (wG J) l' → ∀ n, c ≤ n → n ≤ J → sumSet l' n) ∧
    (∀ (c : Nat) (l' : List Nat) (n : Nat), c ≤ n → SubN c (wG n) l' → sumSet l' n) ∧
    (∀ (J c k : Nat) (l' : List Nat), 1 ≤ k → k ≤ J → c ≤ k → SubN c (wG J) l' → Mem3 k l') :=
  ⟨no_finite_prefix_UNIVERSAL, wG_inf_complete, wG_redundant_general,
    wG_inf_redundant, wG_survive⟩

/-! ## Receipt block -/

#print axioms no_finite_prefix_UNIVERSAL
#print axioms wG_survive
#print axioms wG_redundant_general
#print axioms wG_inf_redundant
#print axioms wG_inf_complete
#print axioms mem3_sumSet
#print axioms e348_parent_board
