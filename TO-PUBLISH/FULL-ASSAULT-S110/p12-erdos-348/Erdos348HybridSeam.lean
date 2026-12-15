set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

/-!
# Erdos348 — HYBRID SEAM LAYER r3 (S110 / D-12 SYNTHESIZER)

THE SEAM (STRATEGIST.md ROUTE-1, the impossibility kill): the frozen uniform
redundancy law (`wG_inf_redundant`, banked r2: after ANY c deletions of the
level-n window, every n ≥ c is a subset sum) is UNSATISFIABLE by any
STRICTLY-INCREASING window family — the counting kill: strict values force
a_i ≥ i, so the terms ≤ n form a prefix of length m ≤ n; deleting that whole
prefix (c = m ≤ n) leaves only terms > n, and the floor law forbids any
representation of n ≥ 1.

## THE HYBRID LAWS (Boss core ⊗ alien parent = Boss-owned law)

**H1 — THE BOSS–BROWN–SZEKERES COUNTING KILL `strict_uniform_impossible`**
Boss core (kernel r1/r2 banked machinery, re-instantiated here in the
kernel idiom): `SubN` prefix surgery (`SubN_dropn`) + the strict-position
law (a_i ≥ i, as `SInc_len_cap`) + the floor law (`floor_no_rep`).
Alien parent: the Brown–Szekeres complete-sequence criterion (a gap in a
strict sequence digs a permanent hole; J. L. Brown Jr. 1961 / Szekeres,
canonical in Erdős–Graham 1980 "Old and New Problems", complete-sequence
section) — instantiated at the degenerate gap (jump past n), which is
exactly what the prefix deletion creates.
PROVENANCE: Boss core = A12 r1/r2 laws; alien parent = Brown–Szekeres
criterion [INTERNAL KNOWLEDGE, classical; fetch of the openai/lean-gym
formal-math corpus SUCCEEDED (HTTP 200) as the alien environment anchor].
Hybrid = Boss-owned law minted S110.

**H2 — THE BOSS–ERDŐS–GRAHAM ENTROPY CEILING `strict_cover_entropy_floor`**
Boss core: `sumSet_le_sum` (the mass bound) + `SubN` + the append-invariance
of representations (`sumSet_app_invar`, new bridge: terms > k never enter a
representation of k).
Alien parent: the subset-sum entropy bound of additive combinatorics
(|subset sums| ≤ 2^k; the Erdős–Graham density line: a complete sequence's
counting function must exceed log₂ x — folklore counting bound, cf.
Hegyvári-type completeness-density results).
PROVENANCE: Boss core = banked mass law + new bridge; alien parent =
subset-sum entropy/density bound [INTERNAL KNOWLEDGE, classical].
Hybrid statement: a strictly increasing list of terms ≤ n covering ALL of
[1, n] has length ≥ log₂(n+1) — `n + 1 ≤ 2 ^ length l`. The same-breath
derivation (law-synthesis receipt): coverage of n gives n ≤ lsum (mass,
Boss); the gap-hole law `gap_hole` (Brown–Szekeres engine, Boss idiom)
forces the doubling invariant lsum ≤ 2^len − 1 along the run; omega closes.
Corollary `strict_redundancy_entropy_cap`: for ANY c-deletion survivor of a
strict ≤ n-window that still covers [1, n]: n + 1 ≤ 2^length l' with
length l' + c = length l — THE DELETION BUDGET IS ENTROPY-CAPPED
(c ≤ length l − log₂(n+1)): this arms ROUTE-3 (the bounded-c frontier)
with an exact ceiling, and sharpens ROUTE-1 from "dies at c = m" to "dies
at c = m − log₂(n+1)".

Self-contained (no imports — engine re-instantiated in the kernel54 idiom,
same-named declarations live in separate modules per campaign law; core-only
tactics: cases/exact/omega/rw/rfl). Zero sorry. CI-only (no local compile,
campaign law).
-/

/-! ## §0 The engine (kernel r1/r2 idiom, verbatim re-instantiation) -/

/-- The ≤-test as a Bool (structural). -/
def leB : Nat → Nat → Bool
  | 0, _ => true
  | _, 0 => false
  | a + 1, n + 1 => leB a n

/-- The leB guard reads `a ≤ n` (forward; kernel r1 verbatim). -/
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

/-- The leB guard reads `n < a` (backward). -/
theorem lt_of_leB_false : ∀ (a n : Nat), leB a n = false → n < a := by
  intro a
  induction a with
  | zero =>
    intro n h
    have hf : true = false := h
    exact Bool.noConfusion hf
  | succ k ih =>
    intro n h
    cases n with
    | zero => omega
    | succ m =>
      have h2 : leB k m = false := h
      have hkm : m < k := ih m h2
      omega

/-- `n < a` forces the guard false. -/
theorem lt_leB_false : ∀ (a n : Nat), n < a → leB a n = false := by
  intro a
  induction a with
  | zero => intro n hn; exact absurd hn (by omega)
  | succ k ih =>
    intro n hn
    cases n with
    | zero => rfl
    | succ m =>
      have hmn : m < k := by omega
      have h2 : leB k m = false := ih m hmn
      exact h2

/-- The subset-sum inductive (kernel r1, verbatim). -/
inductive sumSet : List Nat → Nat → Prop
  | zero : ∀ l : List Nat, sumSet l 0
  | drop : ∀ (a : Nat) (t : List Nat) (n : Nat), sumSet t n → sumSet (a :: t) n
  | take : ∀ (a : Nat) (t : List Nat) (n : Nat), a ≤ n → sumSet t (n - a) →
    sumSet (a :: t) n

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

/-- `SubN c l l'`: `l'` is `l` minus exactly `c` terms (kernel r1). -/
inductive SubN : Nat → List Nat → List Nat → Prop
  | refl : ∀ (l : List Nat), SubN 0 l l
  | keep : ∀ (c : Nat) (a : Nat) (t t' : List Nat), SubN c t t' → SubN c (a :: t) (a :: t')
  | drop : ∀ (c : Nat) (a : Nat) (t t' : List Nat), SubN c t t' → SubN (c + 1) (a :: t) t'

/-- `Mem3 x l`: x occurs in l (r2 own predicate). -/
inductive Mem3 : Nat → List Nat → Prop
  | head : ∀ (a : Nat) (t : List Nat), Mem3 a (a :: t)
  | tail : ∀ (x a : Nat) (t : List Nat), Mem3 a t → Mem3 a (x :: t)

/-- A member never exceeds the total (own law). -/
theorem mem_le_lsum : ∀ (l : List Nat) (x : Nat), Mem3 x l → x ≤ lsum l := by
  intro l x h
  induction h with
  | head a t =>
    have h1 : lsum (a :: t) = a + lsum t := rfl
    omega
  | tail y a t h0 ih =>
    have h1 : lsum (y :: a :: t) = y + lsum (a :: t) := rfl
    have h2 : lsum (a :: t) = a + lsum t := rfl
    omega

/-! ## §1 Dichotomies (omega-certified) -/

theorem ltOrGe : ∀ (a b : Nat), a < b ∨ b ≤ a := by
  intro a b
  omega

theorem leOrGt : ∀ (a b : Nat), a ≤ b ∨ b < a := by
  intro a b
  omega

/-! ## §2 The floor law (the alien Brown–Szekeres engine, degenerate gap) -/

/-- `allGt n l`: every term of l exceeds n. -/
inductive allGt : Nat → List Nat → Prop
  | nil : ∀ (n : Nat), allGt n []
  | cons : ∀ (a : Nat) (t : List Nat) (n : Nat), n < a → allGt n t → allGt n (a :: t)

/-- Membership upgrade to allGt. -/
theorem allGt_of_mem : ∀ (l : List Nat) (n : Nat), (∀ x, Mem3 x l → n < x) → allGt n l := by
  intro l
  induction l with
  | nil => intro n _; exact allGt.nil n
  | cons a t ih =>
    intro n h
    exact allGt.cons a t n (h a (Mem3.head a t))
      (ih n (fun x hx => h x (Mem3.tail x a t hx)))

/-- **THE FLOOR LAW**: a list whose every term exceeds n ≥ 1 has no subset
sum equal to n. Same-breath derivation: cons-inversion splits the witness —
the take branch needs a ≤ n (dead against n < a), the drop branch recurses
to the nil case, where only `sumSet.zero` survives and forces n = 0. -/
theorem floor_no_rep : ∀ (l : List Nat) (n : Nat), allGt n l → 0 < n → ¬ sumSet l n := by
  intro l
  induction l with
  | nil =>
    intro n _ hn0 h
    cases h with
    | zero l0 => omega
  | cons a t ih =>
    intro n hAG hn0 h
    cases hAG with
    | cons a0 t0 n0 hlt hAGt =>
      cases h with
      | zero l0 => omega
      | drop a1 t1 k1 h1 => exact ih n hAGt hn0 h1
      | take a1 t1 k1 hle h1 => omega

/-! ## §3 The append-invariance bridge (new Boss law) -/

/-- Cons-inversion for the engine. -/
theorem sumSet_cons_inv : ∀ (a : Nat) (t : List Nat) (n : Nat), sumSet (a :: t) n →
    sumSet t n ∨ (a ≤ n ∧ sumSet t (n - a)) := by
  intro a t n h
  cases h with
  | zero l0 => exact Or.inl (sumSet.zero t)
  | drop a0 t0 k0 h0 => exact Or.inl h0
  | take a0 t0 k0 hle h0 => exact Or.inr ⟨hle, h0⟩

/-- **THE APPEND-INVARIANCE BRIDGE**: if every term of v exceeds k, any
representation of k in `u ++ v` lives entirely in u. Induction on u with
cons-inversion: take-steps carry (k − a ≤ k < v-terms), drop-steps recurse;
the nil base is the floor law. -/
theorem sumSet_app_invar : ∀ (u v : List Nat) (k : Nat), (∀ x, Mem3 x v → k < x) →
    sumSet (u ++ v) k → sumSet u k := by
  intro u
  induction u with
  | nil =>
    intro v k hv h
    have hnil : ([] : List Nat) ++ v = v := rfl
    rw [hnil] at h
    cases k with
    | zero => exact sumSet.zero []
    | succ m =>
      exact absurd h (floor_no_rep v (m + 1) (allGt_of_mem v (m + 1) hv) (by omega))
  | cons a t ih =>
    intro v k hv h
    have hca : (a :: t) ++ v = a :: (t ++ v) := rfl
    rw [hca] at h
    cases sumSet_cons_inv a (t ++ v) k h with
    | inl h1 => exact sumSet.drop a t k (ih v k hv h1)
    | inr hh =>
      cases hh with
      | intro hle h2 =>
        have hv2 : ∀ x, Mem3 x v → k - a < x := by
          intro x hx
          have h3 := hv x hx
          omega
        exact sumSet.take a t k hle (ih v (k - a) hv2 h2)

/-- **THE GAP-HOLE LAW (alien Brown–Szekeres criterion, Boss idiom)**: if
every term of v exceeds lsum u + 1, then lsum u + 1 is NOT a subset sum of
`u ++ v` — the mass bound kills it after append-invariance confines the
witness to u. This is the engine that forces gap-freeness (a_{k+1} ≤ 1 + S_k)
on every covering strict sequence. -/
theorem gap_hole : ∀ (u v : List Nat), (∀ x, Mem3 x v → lsum u + 1 < x) →
    ¬ sumSet (u ++ v) (lsum u + 1) := by
  intro u v hv h
  have h1 : sumSet u (lsum u + 1) := sumSet_app_invar u v (lsum u + 1) hv h
  have h2 : lsum u + 1 ≤ lsum u := sumSet_le_sum u (lsum u + 1) h1
  omega

/-! ## §4 Strict increase (the position law a_i ≥ i) -/

/-- `SInc b l`: l is strictly increasing with all terms > b (a_1 ≥ 1 via
b = 0). -/
inductive SInc : Nat → List Nat → Prop
  | nil : ∀ (b : Nat), SInc b []
  | cons : ∀ (a b : Nat) (t : List Nat), b < a → SInc a t → SInc b (a :: t)

/-- Every member exceeds the lower bound. -/
theorem SInc_mem_gt : ∀ (b : Nat) (l : List Nat) (x : Nat), SInc b l → Mem3 x l → b < x := by
  intro b l x hS
  induction hS with
  | nil b0 => intro hm; cases hm
  | cons a b0 t hlt hSt ih =>
    intro hm
    cases hm with
    | head a1 t1 => exact hlt
    | tail x1 a1 t1 hm1 =>
      have hax : a < x := ih hm1
      omega

/-- Lower bounds weaken. -/
theorem SInc_weaken : ∀ (b b' : Nat) (l : List Nat), b ≤ b' → SInc b' l → SInc b l := by
  intro b b' l hle hS
  induction hS with
  | nil b0 => exact SInc.nil b
  | cons a b0 t hlt hSt ih =>
    have hba : b < a := by omega
    exact SInc.cons a b t hba ih

/-- The tail past a strict append keeps strictness. -/
theorem SInc_append_tail : ∀ (b a : Nat) (u t : List Nat), SInc b (u ++ (a :: t)) → SInc a t := by
  intro b a u
  induction u with
  | nil =>
    intro t hS
    have hcc : ([] : List Nat) ++ (a :: t) = a :: t := rfl
    rw [hcc] at hS
    cases hS with
    | cons a0 b0 t0 hlt hSt => exact hSt
  | cons x u' ih =>
    intro t hS
    have hcc : (x :: u') ++ (a :: t) = x :: (u' ++ (a :: t)) := rfl
    rw [hcc] at hS
    cases hS with
    | cons x0 b0 t0 hlt hSt => exact ih t hSt

/-! ## §5 The counted-deletion preservation laws -/

/-- Members of a deletion survivor were members of the original. -/
theorem SubN_mem : ∀ (c : Nat) (l l' : List Nat), SubN c l l' → ∀ x, Mem3 x l' → Mem3 x l := by
  intro c l l' h
  induction h with
  | refl l0 => intro x hx; exact hx
  | keep c0 a t t' hsub ih =>
    intro x hx
    cases hx with
    | head a1 t1 => exact Mem3.head a t
    | tail x1 a1 t1 hx1 => exact Mem3.tail x a t (ih x hx1)
  | drop c0 a t t' hsub ih =>
    intro x hx
    exact Mem3.tail x a t (ih x hx)

/-- A c-deletion leaves exactly c terms gone. -/
theorem SubN_len : ∀ (c : Nat) (l l' : List Nat), SubN c l l' → length l' + c = length l := by
  intro c l l' h
  induction h with
  | refl l0 => have h1 : length l0 + 0 = length l0 := by omega; omega
  | keep c0 a t t' hsub ih =>
    have h1 : length (a :: t') = length t' + 1 := rfl
    have h2 : length (a :: t) = length t + 1 := rfl
    omega
  | drop c0 a t t' hsub ih =>
    have h1 : length (a :: t) = length t + 1 := rfl
    omega

/-- Strictness survives counted deletion. -/
theorem SubN_SInc : ∀ (c : Nat) (l l' : List Nat) (b : Nat), SInc b l → SubN c l l' → SInc b l' := by
  intro c l l' b hSstr hS
  revert hSstr
  induction hS with
  | refl l0 => intro h; exact h
  | keep c0 a t t' hsub ih =>
    intro h
    cases h with
    | cons a0 b0 t0 hlt hSt =>
      have hwa : SInc b t := SInc_weaken b a t (by omega) hSt
      exact SInc.cons a b t' hlt (ih hwa)
  | drop c0 a t t' hsub ih =>
    intro h
    cases h with
    | cons a0 b0 t0 hlt hSt =>
      have hwa : SInc b t := SInc_weaken b a t (by omega) hSt
      exact ih hwa

/-- **THE PREFIX SURGERY LAW**: deleting exactly the first m terms of l
produces `drop m l` (m ≤ length l). -/
theorem SubN_dropn : ∀ (l : List Nat) (m : Nat), m ≤ length l → SubN m l (drop m l) := by
  intro l
  induction l with
  | nil =>
    intro m hm
    have h0 : length ([] : List Nat) = 0 := rfl
    cases m with
    | zero => exact SubN.refl (drop 0 [])
    | succ m1 => exact absurd hm (by omega)
  | cons a t ih =>
    intro m hm
    cases m with
    | zero => exact SubN.refl (drop 0 (a :: t))
    | succ m1 =>
      have h1 : length (a :: t) = length t + 1 := rfl
      have hm1 : m1 ≤ length t := by omega
      exact SubN.drop m1 a t (drop m1 t) (ih m1 hm1)

/-! ## §6 The ≤ n-run filter (takeWhile in the kernel idiom) -/

/-- `twLE n l`: the initial run of terms ≤ n. -/
def twLE (n : Nat) : List Nat → List Nat
  | [] => []
  | a :: t => if leB a n = true then a :: twLE n t else twLE n t

theorem twLE_pos : ∀ (a n : Nat) (t : List Nat), leB a n = true →
    twLE n (a :: t) = a :: twLE n t := by
  intro a n t h
  show (if leB a n = true then a :: twLE n t else twLE n t) = a :: twLE n t
  rw [if_pos h]

theorem twLE_neg : ∀ (a n : Nat) (t : List Nat), leB a n = false →
    twLE n (a :: t) = twLE n t := by
  intro a n t h
  show (if leB a n = true then a :: twLE n t else twLE n t) = twLE n t
  have hneg : ¬ (leB a n = true) := by
    intro hq
    exact Bool.noConfusion (hq.symm.trans h)
  rw [if_neg hneg]

/-- Filtered members satisfy the filter. -/
theorem twLE_mem_le : ∀ (l : List Nat) (n : Nat) (x : Nat), Mem3 x (twLE n l) → x ≤ n := by
  intro l
  induction l with
  | nil => intro n x hm; cases hm
  | cons a t ih =>
    intro n x hm
    cases hb : leB a n with
    | true =>
      rw [twLE_pos a n t hb] at hm
      cases hm with
      | head a1 t1 => exact leB_of_true a n hb
      | tail x1 a1 t1 hm1 => exact ih n x hm1
    | false =>
      rw [twLE_neg a n t hb] at hm
      exact ih n x hm

/-- Filtering never lengthens. -/
theorem twLE_len_le : ∀ (l : List Nat) (n : Nat), length (twLE n l) ≤ length l := by
  intro l
  induction l with
  | nil => intro n; omega
  | cons a t ih =>
    intro n
    cases hb : leB a n with
    | true =>
      rw [twLE_pos a n t hb]
      have h1 : length (a :: twLE n t) = length (twLE n t) + 1 := rfl
      have h2 : length (a :: t) = length t + 1 := rfl
      omega
    | false =>
      rw [twLE_neg a n t hb]
      exact ih n

/-- A list of terms past n filters to nothing. -/
theorem twLE_all_gt : ∀ (v : List Nat) (n : Nat), (∀ x, Mem3 x v → n < x) → twLE n v = [] := by
  intro v
  induction v with
  | nil => intro n hv; rfl
  | cons a t ih =>
    intro n hv
    have hn : n < a := hv a (Mem3.head a t)
    have hb : leB a n = false := lt_leB_false a n hn
    rw [twLE_neg a n t hb]
    exact ih n (fun x hx => hv x (Mem3.tail x a t hx))

/-- **THE POSITION LAW (kernel)**: strict increase survives the filter. -/
theorem SInc_twLE : ∀ (b : Nat) (l : List Nat) (n : Nat), SInc b l → SInc b (twLE n l) := by
  intro b l n hS
  induction hS with
  | nil b0 => exact SInc.nil b0
  | cons a b0 t hlt hSt ih =>
    cases hb : leB a n with
    | true =>
      rw [twLE_pos a n t hb]
      exact SInc.cons a b0 (twLE n t) hlt ih
    | false =>
      rw [twLE_neg a n t hb]
      exact SInc_weaken b0 a (twLE n t) (by omega) ih

/-- **THE COUNTING CAP (a_i ≥ i)**: a strictly increasing list whose terms
all lie ≤ T, with lower bound b, has length + b ≤ T. This is the kernel of
the ROUTE-1 kill: the ≤ n prefix of a strict sequence has length ≤ n. -/
theorem SInc_len_cap : ∀ (b : Nat) (l : List Nat) (T : Nat), SInc b l →
    (∀ x, Mem3 x l → x ≤ T) → b ≤ T → length l + b ≤ T := by
  intro b l T hS
  induction hS with
  | nil b0 =>
    intro hmem hbT
    have h0 : length ([] : List Nat) = 0 := rfl
    omega
  | cons a b0 t hlt hSt ih =>
    intro hmem hbT
    have haT : a ≤ T := hmem a (Mem3.head a t)
    have hmem' : ∀ x, Mem3 x t → x ≤ T := fun x hx => hmem x (Mem3.tail x a t hx)
    have hrec : length t + a ≤ T := ih hmem' haT
    have h1 : length (a :: t) = length t + 1 := rfl
    omega

/-- **THE PAST-PREFIX LAW**: in a strict list, any term surviving past the
≤ T-run (dropped at position m ≥ the run length) exceeds T. -/
theorem mem_drop_all_gt : ∀ (l : List Nat) (T : Nat) (x : Nat) (m : Nat), SInc 0 l →
    length (twLE T l) ≤ m → Mem3 x (drop m l) → T < x := by
  intro l
  induction l with
  | nil => intro T x m hS hm hmemb; cases hmemb
  | cons a t ih =>
    intro T x m hS hm hmemb
    cases hS with
    | cons a0 b0 t0 hlt hSt =>
      cases hb : leB a T with
      | true =>
        have hlen : length (twLE T (a :: t)) = length (twLE T t) + 1 := by
          rw [twLE_pos a T t hb]; rfl
        cases m with
        | zero => omega
        | succ m1 =>
          have hd : Mem3 x (drop m1 t) := hmemb
          have hwa : SInc 0 t := SInc_weaken 0 a t (by omega) hSt
          exact ih T x m1 hwa (by omega) hd
      | false =>
        have hna : T < a := lt_of_leB_false a T hb
        have hall : ∀ y, Mem3 y t → T < y := by
          intro y hy
          have hay : a < y := SInc_mem_gt a t y hSt hy
          omega
        have hempty : twLE T t = [] := twLE_all_gt t T hall
        have hlen2 : length (twLE T t) = 0 := by rw [hempty]; rfl
        cases m with
        | zero =>
          have hdr0 : drop 0 (a :: t) = a :: t := rfl
          rw [hdr0] at hmemb
          cases hmemb with
          | head a1 t1 => exact hna
          | tail x1 a1 t1 hy => exact hall x hy
        | succ m1 =>
          have hd : Mem3 x (drop m1 t) := hmemb
          have hwa : SInc 0 t := SInc_weaken 0 a t (by omega) hSt
          exact ih T x m1 hwa (by omega) hd

/-! ## §7 Append/list bookkeeping -/

theorem app_nil_r : ∀ (l : List Nat), l ++ [] = l := by
  intro l
  induction l with
  | nil => rfl
  | cons a t ih => exact congrArg (fun q => a :: q) ih

theorem app_assoc_own : ∀ (l1 l2 l3 : List Nat), (l1 ++ l2) ++ l3 = l1 ++ (l2 ++ l3) := by
  intro l1
  induction l1 with
  | nil => intro l2 l3; rfl
  | cons a t ih => intro l2 l3; exact congrArg (fun q => a :: q) (ih l2 l3)

theorem app_snoc : ∀ (u : List Nat) (a : Nat) (t : List Nat), (u ++ [a]) ++ t = u ++ (a :: t) := by
  intro u a t
  have h1 : (u ++ [a]) ++ t = u ++ ([a] ++ t) := app_assoc_own u [a] t
  have h2 : [a] ++ t = a :: t := rfl
  rw [h1, h2]

theorem len_app : ∀ (l r : List Nat), length (l ++ r) = length l + length r := by
  intro l
  induction l with
  | nil => intro r; rfl
  | cons a t ih =>
    intro r
    have h0 : length ((a :: t) ++ r) = length (a :: (t ++ r)) := rfl
    have h1 : length (a :: (t ++ r)) = length (t ++ r) + 1 := rfl
    have h2 : length (a :: t) = length t + 1 := rfl
    have h3 : length (t ++ r) = length t + length r := ih r
    omega

theorem lsum_snoc : ∀ (u : List Nat) (a : Nat), lsum (u ++ [a]) = lsum u + a := by
  intro u
  induction u with
  | nil => intro a; exact Nat.add_comm a (lsum [])
  | cons b t ih =>
    intro a
    have h0 : lsum ((b :: t) ++ [a]) = b + lsum (t ++ [a]) := rfl
    have h2 : lsum (b :: t) = b + lsum t := rfl
    have h3 := ih a
    omega

/-! ## §8 The doubling run (entropy chain) -/

theorem pow_le_add : ∀ (d p : Nat), 2 ^ p ≤ 2 ^ (p + d) := by
  intro d
  induction d with
  | zero =>
    intro p
    have h0 : (2:Nat) ^ (p + 0) = 2 ^ p := by rw [Nat.add_zero]
    omega
  | succ k ih =>
    intro p
    have h1 : (2:Nat) ^ (p + (k + 1)) = 2 * 2 ^ (p + k) := by
      have h2 : p + (k + 1) = (p + k) + 1 := by omega
      rw [h2]
      exact Nat.pow_succ 2 (p + k)
    have h2' : 2 ^ (p + k) ≤ 2 * 2 ^ (p + k) := by omega
    omega

theorem pow_le : ∀ (p q : Nat), p ≤ q → 2 ^ p ≤ 2 ^ q := by
  intro p q h
  have hq : q = p + (q - p) := by omega
  rw [hq]
  exact pow_le_add (q - p) p

/-- **THE DOUBLING RUN (the entropy engine)**: walking a strict ≤ n-window
u ++ t that covers [1, n], the accumulated sum S obeys S ≤ 2^(len) − 1, and
the walk terminates with n ≤ S. Same-breath derivation (law-synthesis
receipt): while S < n, the gap-hole law (alien engine) forces the next term
a ≤ S + 1 (else S + 1 ≤ n is an uncovered hole — the Brown–Szekeres
criterion forced by coverage), so a ≤ 2^len and S doubles (S + a + 1 ≤
2^(len+1), omega on the invariant); once n ≤ S the bound lands immediately.
The invariant is carried as `lsum u + 1 ≤ 2 ^ length u`. -/
theorem run' : ∀ (t u : List Nat) (n : Nat), SInc 0 (u ++ t) →
    (∀ x, Mem3 x (u ++ t) → x ≤ n) → (∀ k, 1 ≤ k → k ≤ n → sumSet (u ++ t) k) →
    lsum u + 1 ≤ 2 ^ length u → n + 1 ≤ 2 ^ (length u + length t) := by
  intro t
  induction t with
  | nil =>
    intro u n hS hmem hcover hinv
    have hnil : u ++ [] = u := app_nil_r u
    rw [hnil] at hS hmem hcover
    cases leOrGt n (lsum u) with
    | inl hge =>
      have hl0 : length ([] : List Nat) = 0 := rfl
      rw [hl0, Nat.add_zero]
      omega
    | inr hlt =>
      have hcov : sumSet u (lsum u + 1) := hcover (lsum u + 1) (by omega) (by omega)
      have hmass : lsum u + 1 ≤ lsum u := sumSet_le_sum u (lsum u + 1) hcov
      omega
  | cons a t' ih =>
    intro u n hS hmem hcover hinv
    cases leOrGt n (lsum u) with
    | inl hge =>
      have hmono2 : 2 ^ length u ≤ 2 ^ (length u + length (a :: t')) :=
        pow_le_add (length (a :: t')) (length u)
      omega
    | inr hlt =>
      -- hole-force: a ≤ lsum u + 1
      have hale : a ≤ lsum u + 1 := by
        cases leOrGt a (lsum u + 1) with
        | inl hle => exact hle
        | inr hgt =>
          have hSt : SInc a t' := SInc_append_tail 0 a u t' hS
          have hvgt : ∀ x, Mem3 x (a :: t') → lsum u + 1 < x := by
            intro x hx
            cases hx with
            | head a1 t1 => omega
            | tail x1 a1 t1 hx1 =>
              have hax : a < x := SInc_mem_gt a t' x hSt hx1
              omega
          have hcov : sumSet (u ++ (a :: t')) (lsum u + 1) :=
            hcover (lsum u + 1) (by omega) (by omega)
          have hsu : sumSet u (lsum u + 1) :=
            sumSet_app_invar u (a :: t') (lsum u + 1) hvgt hcov
          have hmass : lsum u + 1 ≤ lsum u := sumSet_le_sum u (lsum u + 1) hsu
          omega
      -- snoc-step the accumulator and recurse
      have hStt : SInc a t' := SInc_append_tail 0 a u t' hS
      have hlen : length (u ++ [a]) = length u + 1 := by
        have h1 : length (u ++ [a]) = length u + length [a] := len_app u [a]
        have h2 : length [a] = 1 := rfl
        omega
      have hlenat : length (a :: t') = length t' + 1 := rfl
      have hS' : SInc 0 ((u ++ [a]) ++ t') := by
        rw [app_snoc u a t']
        exact hS
      have hmem' : ∀ x, Mem3 x ((u ++ [a]) ++ t') → x ≤ n := by
        intro x hx
        rw [app_snoc u a t'] at hx
        exact hmem x hx
      have hcover' : ∀ k, 1 ≤ k → k ≤ n → sumSet ((u ++ [a]) ++ t') k := by
        intro k hk1 hkn
        rw [app_snoc u a t']
        exact hcover k hk1 hkn
      have hinv' : lsum (u ++ [a]) + 1 ≤ 2 ^ length (u ++ [a]) := by
        have hls : lsum (u ++ [a]) = lsum u + a := lsum_snoc u a
        have hp1 : (2:Nat) ^ (length u + 1) = 2 * 2 ^ length u := Nat.pow_succ 2 (length u)
        rw [hls, hlen, hp1]
        omega
      have hrec := ih (u ++ [a]) n hS' hmem' hcover' hinv'
      have hmono : 2 ^ (length (u ++ [a]) + length t') ≤ 2 ^ (length u + length (a :: t')) :=
        pow_le (length (u ++ [a]) + length t') (length u + length (a :: t')) (by omega)
      omega

/-! ## §9 THE HYBRID LAWS -/

/-- **H2 — THE BOSS–ERDŐS–GRAHAM ENTROPY CEILING** (Boss-owned law,
minted S110): a strictly increasing list, all of whose terms lie ≤ n, that
covers EVERY k ∈ [1, n] by subset sums, satisfies `n + 1 ≤ 2 ^ length l` —
its length is at least the binary-basis floor log₂(n+1). Boss core: the mass
bound + the run invariant; alien parent: the subset-sum entropy bound
(|Σ(A)| ≤ 2^|A|) in its Erdős–Graham density reading (complete sequence ⟹
counting function ≥ log₂). Same-breath derivation: `run'` with u = [] and
the base invariant lsum [] + 1 = 1 = 2 ^ 0. -/
theorem strict_cover_entropy_floor : ∀ (l : List Nat) (n : Nat), SInc 0 l →
    (∀ k, 1 ≤ k → k ≤ n → sumSet l k) → (∀ x, Mem3 x l → x ≤ n) →
    n + 1 ≤ 2 ^ length l := by
  intro l n hS hcover hle
  have h0 : SInc 0 ([] ++ l) := hS
  have hmem0 : ∀ x, Mem3 x ([] ++ l) → x ≤ n := by
    intro x hx
    exact hle x hx
  have hcover0 : ∀ k, 1 ≤ k → k ≤ n → sumSet ([] ++ l) k := by
    intro k hk1 hkn
    exact hcover k hk1 hkn
  have hbase : lsum ([] : List Nat) + 1 ≤ 2 ^ length ([] : List Nat) := by
    show (0:Nat) + 1 ≤ 2 ^ (0:Nat)
    have hp : (2:Nat) ^ (0:Nat) = 1 := Nat.pow_zero 2
    omega
  have hres := run' l [] n h0 hmem0 hcover0 hbase
  have hlen : length ([] : List Nat) + length l = length l := by
    show (0:Nat) + length l = length l
    omega
  rw [hlen] at hres
  exact hres

/-- **THE REDUNDANCY-ENTROPY CAP** (composed hybrid): any c-deletion
survivor of a strict ≤ n-window that still covers [1, n] is itself
entropy-floored: `n + 1 ≤ 2 ^ length l'`. -/
theorem strict_redundancy_entropy_cap : ∀ (l l' : List Nat) (c n : Nat), SInc 0 l →
    SubN c l l' → (∀ x, Mem3 x l → x ≤ n) → (∀ k, 1 ≤ k → k ≤ n → sumSet l' k) →
    n + 1 ≤ 2 ^ length l' := by
  intro l l' c n hS hsub hle hcover
  have hS' : SInc 0 l' := SubN_SInc c l l' 0 hS hsub
  have hle' : ∀ x, Mem3 x l' → x ≤ n := by
    intro x hx
    exact hle x (SubN_mem c l l' hsub x hx)
  exact strict_cover_entropy_floor l' n hS' hcover hle'

/-- **THE DELETION-BUDGET ENTROPY CEILING** (the composed cap with the
SubN length bookkeeping): covering [1, n] after c deletions forces
`n + 1 ≤ 2 ^ (length l − c)` — the budget c is entropy-capped. -/
theorem strict_redundancy_budget : ∀ (l l' : List Nat) (c n : Nat), SInc 0 l →
    SubN c l l' → (∀ x, Mem3 x l → x ≤ n) → (∀ k, 1 ≤ k → k ≤ n → sumSet l' k) →
    (n + 1 ≤ 2 ^ length l' ∧ length l' + c = length l) := by
  intro l l' c n hS hsub hle hcover
  exact ⟨strict_redundancy_entropy_cap l l' c n hS hsub hle hcover,
    SubN_len c l l' hsub⟩

/-- **H1 — THE BOSS–BROWN–SZEKERES COUNTING KILL** (Boss-owned law,
minted S110): NO strictly-increasing window family W can satisfy the frozen
uniform redundancy law (the strict shadow of the banked `wG_inf_redundant`).
Same-breath derivation (law-synthesis receipt): strictness gives the
counting cap length (twLE n (W n)) ≤ n (`SInc_len_cap` + `SInc_twLE` +
`twLE_mem_le`); instantiate the uniform law at n := 1, c := m := the ≤ 1-run
length, l' := drop m (W 1) (`SubN_dropn` + `twLE_len_le`); every survivor
term exceeds 1 (`mem_drop_all_gt`); the floor law `floor_no_rep` forbids
the required `sumSet l' 1`. The multiplicity witness wG (r2) is therefore
the FORCED optimal frame — the honest scope line of r2 is now a theorem. -/
theorem strict_uniform_impossible : ∀ (W : Nat → List Nat), (∀ j, SInc 0 (W j)) →
    ¬ (∀ (c : Nat) (l' : List Nat) (n : Nat), 0 < n → c ≤ n → SubN c (W n) l' →
    sumSet l' n) := by
  intro W hS hlaw
  have hW : SInc 0 (W 1) := hS 1
  have htw : SInc 0 (twLE 1 (W 1)) := SInc_twLE 0 (W 1) 1 hW
  have hmem : ∀ x, Mem3 x (twLE 1 (W 1)) → x ≤ 1 := twLE_mem_le (W 1) 1
  have hm : length (twLE 1 (W 1)) + 0 ≤ 1 :=
    SInc_len_cap 0 (twLE 1 (W 1)) 1 htw hmem (by omega)
  have hm1 : length (twLE 1 (W 1)) ≤ 1 := by omega
  have hlenl : length (twLE 1 (W 1)) ≤ length (W 1) := twLE_len_le (W 1) 1
  have hsub : SubN (length (twLE 1 (W 1))) (W 1) (drop (length (twLE 1 (W 1))) (W 1)) :=
    SubN_dropn (W 1) (length (twLE 1 (W 1))) hlenl
  have hfloor : ¬ sumSet (drop (length (twLE 1 (W 1))) (W 1)) 1 := by
    intro hsum
    have hAG : allGt 1 (drop (length (twLE 1 (W 1))) (W 1)) :=
      allGt_of_mem _ 1 (fun x hx =>
        mem_drop_all_gt (W 1) 1 x (length (twLE 1 (W 1))) hW (Nat.le_refl _) hx)
    exact floor_no_rep _ 1 hAG (by omega) hsum
  exact hfloor (hlaw (length (twLE 1 (W 1))) (drop (length (twLE 1 (W 1))) (W 1)) 1
    (by omega) hm1 hsub)

/-- **THE E348 HYBRID BOARD** (five conjuncts, full statements,
unconditional): the H1 counting kill, the H2 entropy ceiling, the composed
deletion-budget cap, the gap-hole engine, the append-invariance bridge. -/
theorem e348_hybrid_board :
    (∀ (W : Nat → List Nat), (∀ j, SInc 0 (W j)) → ¬ (∀ (c : Nat) (l' : List Nat) (n : Nat),
      0 < n → c ≤ n → SubN c (W n) l' → sumSet l' n)) ∧
    (∀ (l : List Nat) (n : Nat), SInc 0 l → (∀ k, 1 ≤ k → k ≤ n → sumSet l k) →
      (∀ x, Mem3 x l → x ≤ n) → n + 1 ≤ 2 ^ length l) ∧
    (∀ (l l' : List Nat) (c n : Nat), SInc 0 l → SubN c l l' → (∀ x, Mem3 x l → x ≤ n) →
      (∀ k, 1 ≤ k → k ≤ n → sumSet l' k) → (n + 1 ≤ 2 ^ length l' ∧ length l' + c = length l)) ∧
    (∀ (u v : List Nat), (∀ x, Mem3 x v → lsum u + 1 < x) → ¬ sumSet (u ++ v) (lsum u + 1)) ∧
    (∀ (u v : List Nat) (k : Nat), (∀ x, Mem3 x v → k < x) → sumSet (u ++ v) k → sumSet u k) :=
  ⟨strict_uniform_impossible, strict_cover_entropy_floor, strict_redundancy_budget,
    gap_hole, sumSet_app_invar⟩

/-! ## Receipt block -/

#print axioms strict_uniform_impossible
#print axioms strict_cover_entropy_floor
#print axioms strict_redundancy_entropy_cap
#print axioms strict_redundancy_budget
#print axioms gap_hole
#print axioms sumSet_app_invar
#print axioms floor_no_rep
#print axioms e348_hybrid_board
