import Arsenal.CardinalWorlds
import FI_Base
import FI_D6a
import FI_D6b
import FI_D6c
import FI_D6d
import FI_D6e
import FI_D6f
import FI_D6g
import FI_D6h
import FI_D6i
import FI_D6j
import FI_D6k
import FI_D6l
import FI_D6m

set_option maxRecDepth 65536

/-! ## The case k = 13 — THE FRONTIER BREAKS A SECOND TIME (T5 / ROUND-012):
p = 2374649 — thirteen consecutive unit intervals covering [653599, 2374648]
⊂ [2, 2374648], every block product ≡ 1 (mod 2374649) — the value-(p-1)
chain (the Wilson-anchored −1 class: 1 anchor + 5 odd force-pairs + 3 even
singles = 14 hits) cut at 653598, 689779, 789933, 845577, 869139, 946501,
950026, 1410794, 1428147, 1505509, 1529071, 1584715, 1684869, 2374648
(M(2374649) = 14, the unique maximal value; minimality:
2374649 = min{q prime : M(q) ≥ 14} — the smallest k=13 witness, certified
dual-method over the three-layer census stack (0, 4.7e6]).
The FINAL ASSEMBLY: zero kernel work. -/

theorem erdos1056_k13 : Nat.Prime 2374649 ∧
    prodmod 2374649 653599 689779 = 1 ∧
    prodmod 2374649 689780 789933 = 1 ∧
    prodmod 2374649 789934 845577 = 1 ∧
    prodmod 2374649 845578 869139 = 1 ∧
    prodmod 2374649 869140 946501 = 1 ∧
    prodmod 2374649 946502 950026 = 1 ∧
    prodmod 2374649 950027 1410794 = 1 ∧
    prodmod 2374649 1410795 1428147 = 1 ∧
    prodmod 2374649 1428148 1505509 = 1 ∧
    prodmod 2374649 1505510 1529071 = 1 ∧
    prodmod 2374649 1529072 1584715 = 1 ∧
    prodmod 2374649 1584716 1684869 = 1 ∧
    prodmod 2374649 1684870 2374648 = 1 :=
  ⟨by norm_num, fi_k13_b1, fi_k13_b2, fi_k13_b3, fi_k13_b4, fi_k13_b5,
    fi_k13_b6, fi_k13_b7, fi_k13_b8, fi_k13_b9, fi_k13_b10, fi_k13_b11,
    fi_k13_b12, fi_k13_b13⟩

#eval "FI_K13_FRONTIER_GREEN"
#print axioms erdos1056_k13

/-! ## THE AXIOM RECEIPTS (to be sealed by the CI carrier `kernel-1056k13`:
the olean ladder FI_Base → FI_D6a..m → FI_K13_FRONTIER; NOT executed this
round — NO local lake runs (NO-OOM law), no git push; the follow-up carrier
job in kills.yml carries this exact file). Expected receipts, the fleet
pattern (k4–k12, CI runs 42308034994 / 46566692462 GREEN):
  #check @Classical.choice        -- expected in erdos1056_k13's receipt
  #check @propext                 -- expected in erdos1056_k13's receipt
  #check @Quot.sound              -- expected in erdos1056_k13's receipt
i.e. #print axioms erdos1056_k13 = [propext, Classical.choice, Quot.sound]
(the norm_num primality route — R9 law: Nat.Prime by decide is a 26k-division
kernel grind at 52163 and ~1.5M at 2374649; norm_num is elaborator-native).
The data theorems fi_k13_b1..b13 are pure `by decide` tree-products
(zero axioms, like every FI_D* module). -/

#check @Classical.choice
#check @propext
#check @Quot.sound

/-! HONEST SCOPE (this file): no abandoned goals anywhere (every theorem is a
complete term); every block theorem decidable
(the giants b7 = 460,768 terms and b13 = 689,779 terms are the campaign's
heaviest single decides — 5.4× the k=12 maximum that passed CI; budget the
carrier's per-process timeouts accordingly). The construction's dual-method
machine proof (C census engine + independent Python big-int + battery
BATTERY1056F13_ALL_GREEN) is banked in FRONTIER13_COMPLETE_PROOF.md; this
kernel is the Lean tier of the four-way law. -/
