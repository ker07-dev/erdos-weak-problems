import Arsenal.CardinalWorlds
import FI_Base
import FI_D5a
import FI_D5b
import FI_D5c
import FI_D5d
import FI_D5e
import FI_D5f
import FI_D5g
import FI_D5h
import FI_D5i
import FI_D5j
import FI_D5k
import FI_D5l

set_option maxRecDepth 65536

/-! ## The case k = 12 — THE NEW FRONTIER (S099): p = 778699 — twelve
consecutive unit intervals covering [9081, 730034] ⊂ [2, 778698], every
block product ≡ 1 (mod 778699) — the value-394020 chain cut at 9080,
137131, 163149, 240819, 382404, 473719, 476285, 482827, 486833, 565418,
592882, 624737, 730034 (13 hits of the value 394020 — M(778699) = 13,
the unique maximal value). The FINAL ASSEMBLY: zero kernel work. -/
theorem erdos1056_k12 : Nat.Prime 778699 ∧
    prodmod 778699 9081 137131 = 1 ∧
    prodmod 778699 137132 163149 = 1 ∧
    prodmod 778699 163150 240819 = 1 ∧
    prodmod 778699 240820 382404 = 1 ∧
    prodmod 778699 382405 473719 = 1 ∧
    prodmod 778699 473720 476285 = 1 ∧
    prodmod 778699 476286 482827 = 1 ∧
    prodmod 778699 482828 486833 = 1 ∧
    prodmod 778699 486834 565418 = 1 ∧
    prodmod 778699 565419 592882 = 1 ∧
    prodmod 778699 592883 624737 = 1 ∧
    prodmod 778699 624738 730034 = 1 :=
  ⟨by norm_num, fi_k12_b1, fi_k12_b2, fi_k12_b3, fi_k12_b4, fi_k12_b5, fi_k12_b6, fi_k12_b7, fi_k12_b8, fi_k12_b9, fi_k12_b10, fi_k12_b11, fi_k12_b12⟩

#eval "FI_K12_GREEN"
#print axioms erdos1056_k12
