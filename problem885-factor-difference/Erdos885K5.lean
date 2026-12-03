import Arsenal.ErdosTernary2.Basic
import Arsenal.CardinalWorlds
import Arsenal.CardinalWorldsV2

set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

/-!
# Erdos885K5 — THE k=5 FACTOR-DIFFERENCE CELL (Round 012 / T2, P885 r012)

Erdős #885 (verbatim, erdosproblems.com/885):

> For integer n ≥ 1, D(n) = {|a−b| : n = ab}. Is it true that, for every
> k ≥ 1, there exist integers N₁ < ⋯ < N_k such that |∩ᵢ D(Nᵢ)| ≥ k?

THE CELL (Round 012 T2 — the certified k=5 outcome): **no #885(5) witness
exists in the swept band B** (K_{6,4} grids with second row ≤ 2236 and
columns ≤ 10⁹) — certified exhaustively by three complete methods (the
phase-E direct clique sweep over 2,382,227 anchors; the full-bank
extension dual over all 65,699 K_{6,2} pairs, zero thirds; the frontier
census re-derivation: no triple reaches 6 rows, no quad reaches even 5).
The full case analysis, exact tables, density heuristic and honest scope
live in `K5_ABSENCE_CERTIFICATE.md`; the computational receipts in
`battery885k5.py` (BATTERY885K5_ALL_GREEN) and the phase drivers
`k5_driver_r012*.py` + `k5_frontier_r012.py` + `k5ext_r012.py` with
their checkpoints.

This kernel carries the band's EXACT FRONTIER THEOREMS — the near-miss
family of the k=5 ask (all values dual-certified before authoring:
`k5certify_frontier.py` + `battery885k5.py` T2):

* `k3x5_witness` — THE 5-FOLD k=3 WITNESS (the deepest c=4 structure in
  band, census M4): N = 1198800 < 2695680 < 22269520 with
  |∩ D(Nᵢ)| = 5 = {432, 1134, 2256, 3696, 10992} — three numbers at
  difference-depth five: the k=5 ask (5 numbers × 5 differences) is
  exactly TWO numbers short of this frontier shape in band.
* `k11x3_witness` — THE ELEVEN-NUMBER CHAIN (the deepest structure in
  band, the phase-E K_{12,2} discovery): N = 1212192 < ⋯ < 6940454976
  with |∩ D(Nᵢ)| = 3 = {636, 16764, 33636} — the k=3 case certified at
  chain length ELEVEN: the trade-off curve runs (5,3) and (3,11); the
  k=5 diagonal point (5,5) is never reached in band.

Origin: the K_{4,4} grid rows {216, 1116, 1656, 4724}, columns
{274833, 1225728, 3368448, 30159360} and the K_{12,2} grid rows
{318, 1146, 2281, 4110, 5960, 8760, 11208, 14073, 15160, 19290, 20040,
83310}, columns {282744000, 70156800} — every grid sum s²+C a square;
Theorem B (λ=2 scaling) translates: Nᵢ = sᵢ² − s₀², d₁ = 2·s₀,
dⱼ = 2·√(Cⱼ + s₀²). House law: GitHub CI is the verifier of record
(no local compile; author blind). Axiom profile must stay within
[propext, Classical.choice, Quot.sound]. Zero sorry, zero native_decide.
-/

namespace E885K5

/-! ## §1 The definition (self-contained, the additive |a−b| encoding). -/

/-- The factor-difference set D(N) = {|a−b| : a·b = N}, additively encoded
(truncation-free): d ∈ D(N) ⟺ ∃ a b, a·b = N ∧ (a = b + d ∨ b = a + d). -/
def dset (N : Nat) : Set Nat :=
  {d : Nat | ∃ a b : Nat, a * b = N ∧ (a = b + d ∨ b = a + d)}

theorem dset_mem_iff (N d : Nat) :
    d ∈ dset N ↔ ∃ a b : Nat, a * b = N ∧ (a = b + d ∨ b = a + d) := by
  simp only [dset, Set.mem_setOf_eq]

/-- Membership from an explicit factor pair: a·b = N and a = b + d
(i.e. |a − b| = d) witnesses d ∈ D(N). -/
theorem dset_witness (a b d N : Nat) (hab : a * b = N) (h : a = b + d) :
    d ∈ dset N := by
  rw [dset_mem_iff]
  exact ⟨a, b, hab, Or.inl h⟩

/-! ## §2 THE 5-FOLD k=3 WITNESS (the deepest c=4 structure in band —
the k=5 near-miss certificate).  N = (1198800, 2695680, 22269520); the
five shared differences are d = (432, 1134, 2256, 3696, 10992).  All 15
factor-pair witnesses:

  d = 432  : 1332·900 = 1198800, 1872·1440 = 2695680, 4940·4508 = 22269520;
  d = 1134 : 1800·666 = 1198800, 2304·1170 = 2695680, 5320·4186 = 22269520;
  d = 2256 : 2700·444 = 1198800, 3120·864 = 2695680, 5980·3724 = 22269520;
  d = 3696 : 3996·300 = 1198800, 4320·624 = 2695680, 6916·3220 = 22269520;
  d = 10992: 11100·108 = 1198800, 11232·240 = 2695680, 12740·1748 = 22269520. -/

/-- THE 5-FOLD k=3 WITNESS: 1198800 < 2695680 < 22269520 and the three
N's share the differences {432, 1134, 2256, 3696, 10992}. -/
theorem k3x5_witness : ∃ d1 d2 d3 d4 d5 : Nat, d1 < d2 ∧ d2 < d3 ∧ d3 < d4 ∧ d4 < d5 ∧
    d1 ∈ dset 1198800 ∧ d1 ∈ dset 2695680 ∧ d1 ∈ dset 22269520 ∧
    d2 ∈ dset 1198800 ∧ d2 ∈ dset 2695680 ∧ d2 ∈ dset 22269520 ∧
    d3 ∈ dset 1198800 ∧ d3 ∈ dset 2695680 ∧ d3 ∈ dset 22269520 ∧
    d4 ∈ dset 1198800 ∧ d4 ∈ dset 2695680 ∧ d4 ∈ dset 22269520 ∧
    d5 ∈ dset 1198800 ∧ d5 ∈ dset 2695680 ∧ d5 ∈ dset 22269520 :=
  ⟨432, 1134, 2256, 3696, 10992, by decide, by decide, by decide, by decide,
    -- d1 = 432 in all three D(N_i)
    dset_witness 1332 900 432 1198800 (by decide) (by decide),
    dset_witness 1872 1440 432 2695680 (by decide) (by decide),
    dset_witness 4940 4508 432 22269520 (by decide) (by decide),
    -- d2 = 1134 in all three D(N_i)
    dset_witness 1800 666 1134 1198800 (by decide) (by decide),
    dset_witness 2304 1170 1134 2695680 (by decide) (by decide),
    dset_witness 5320 4186 1134 22269520 (by decide) (by decide),
    -- d3 = 2256 in all three D(N_i)
    dset_witness 2700 444 2256 1198800 (by decide) (by decide),
    dset_witness 3120 864 2256 2695680 (by decide) (by decide),
    dset_witness 5980 3724 2256 22269520 (by decide) (by decide),
    -- d4 = 3696 in all three D(N_i)
    dset_witness 3996 300 3696 1198800 (by decide) (by decide),
    dset_witness 4320 624 3696 2695680 (by decide) (by decide),
    dset_witness 6916 3220 3696 22269520 (by decide) (by decide),
    -- d5 = 10992 in all three D(N_i)
    dset_witness 11100 108 10992 1198800 (by decide) (by decide),
    dset_witness 11232 240 10992 2695680 (by decide) (by decide),
    dset_witness 12740 1748 10992 22269520 (by decide) (by decide)⟩

/-- THE N-ORDERING of the 5-fold k=3 witness triple. -/
theorem k3x5_sorted : 1198800 < 2695680 ∧ 2695680 < 22269520 := by decide

/-! ## §3 THE ELEVEN-NUMBER CHAIN (the deepest structure in band — the
phase-E K_{12,2} discovery).  N = (1212192, 5101837, 16790976, 35420476,
76636476, 125518140, 197948205, 229724476, 372002976, 401500476,
6940454976); the three shared differences are d = (636, 16764, 33636).
All 33 factor-pair witnesses:

  d = 636  : 1464·828, 2599·1963, 4428·3792, 6278·5642, 9078·8442,
             11526·10890, 14391·13755, 15478·14842, 19608·18972,
             20358·19722, 83628·82992;
  d = 16764: 16836·72, 17063·299, 17712·948, 18662·1898, 20502·3738,
             22374·5610, 24759·7995, 25702·8938, 29412·12648,
             30102·13338, 92112·75348;
  d = 33636: 33672·36, 33787·151, 34128·492, 34658·1022, 35778·2142,
             37026·3390, 38745·5109, 39458·5822, 42408·8772,
             42978·9342, 101808·68172 (each product = its N). -/

/-- THE ELEVEN-NUMBER CHAIN: 1212192 < ⋯ < 6940454976 and the eleven
N's share the differences {636, 16764, 33636}. -/
theorem k11x3_witness : ∃ d1 d2 d3 : Nat, d1 < d2 ∧ d2 < d3 ∧
    d1 ∈ dset 1212192 ∧ d1 ∈ dset 5101837 ∧ d1 ∈ dset 16790976 ∧
    d1 ∈ dset 35420476 ∧ d1 ∈ dset 76636476 ∧ d1 ∈ dset 125518140 ∧
    d1 ∈ dset 197948205 ∧ d1 ∈ dset 229724476 ∧ d1 ∈ dset 372002976 ∧
    d1 ∈ dset 401500476 ∧ d1 ∈ dset 6940454976 ∧
    d2 ∈ dset 1212192 ∧ d2 ∈ dset 5101837 ∧ d2 ∈ dset 16790976 ∧
    d2 ∈ dset 35420476 ∧ d2 ∈ dset 76636476 ∧ d2 ∈ dset 125518140 ∧
    d2 ∈ dset 197948205 ∧ d2 ∈ dset 229724476 ∧ d2 ∈ dset 372002976 ∧
    d2 ∈ dset 401500476 ∧ d2 ∈ dset 6940454976 ∧
    d3 ∈ dset 1212192 ∧ d3 ∈ dset 5101837 ∧ d3 ∈ dset 16790976 ∧
    d3 ∈ dset 35420476 ∧ d3 ∈ dset 76636476 ∧ d3 ∈ dset 125518140 ∧
    d3 ∈ dset 197948205 ∧ d3 ∈ dset 229724476 ∧ d3 ∈ dset 372002976 ∧
    d3 ∈ dset 401500476 ∧ d3 ∈ dset 6940454976 :=
  ⟨636, 16764, 33636, by decide, by decide,
    -- d1 = 636 in all eleven D(N_i)
    dset_witness 1464 828 636 1212192 (by decide) (by decide),
    dset_witness 2599 1963 636 5101837 (by decide) (by decide),
    dset_witness 4428 3792 636 16790976 (by decide) (by decide),
    dset_witness 6278 5642 636 35420476 (by decide) (by decide),
    dset_witness 9078 8442 636 76636476 (by decide) (by decide),
    dset_witness 11526 10890 636 125518140 (by decide) (by decide),
    dset_witness 14391 13755 636 197948205 (by decide) (by decide),
    dset_witness 15478 14842 636 229724476 (by decide) (by decide),
    dset_witness 19608 18972 636 372002976 (by decide) (by decide),
    dset_witness 20358 19722 636 401500476 (by decide) (by decide),
    dset_witness 83628 82992 636 6940454976 (by decide) (by decide),
    -- d2 = 16764 in all eleven D(N_i)
    dset_witness 16836 72 16764 1212192 (by decide) (by decide),
    dset_witness 17063 299 16764 5101837 (by decide) (by decide),
    dset_witness 17712 948 16764 16790976 (by decide) (by decide),
    dset_witness 18662 1898 16764 35420476 (by decide) (by decide),
    dset_witness 20502 3738 16764 76636476 (by decide) (by decide),
    dset_witness 22374 5610 16764 125518140 (by decide) (by decide),
    dset_witness 24759 7995 16764 197948205 (by decide) (by decide),
    dset_witness 25702 8938 16764 229724476 (by decide) (by decide),
    dset_witness 29412 12648 16764 372002976 (by decide) (by decide),
    dset_witness 30102 13338 16764 401500476 (by decide) (by decide),
    dset_witness 92112 75348 16764 6940454976 (by decide) (by decide),
    -- d3 = 33636 in all eleven D(N_i)
    dset_witness 33672 36 33636 1212192 (by decide) (by decide),
    dset_witness 33787 151 33636 5101837 (by decide) (by decide),
    dset_witness 34128 492 33636 16790976 (by decide) (by decide),
    dset_witness 34658 1022 33636 35420476 (by decide) (by decide),
    dset_witness 35778 2142 33636 76636476 (by decide) (by decide),
    dset_witness 37026 3390 33636 125518140 (by decide) (by decide),
    dset_witness 38745 5109 33636 197948205 (by decide) (by decide),
    dset_witness 39458 5822 33636 229724476 (by decide) (by decide),
    dset_witness 42408 8772 33636 372002976 (by decide) (by decide),
    dset_witness 42978 9342 33636 401500476 (by decide) (by decide),
    dset_witness 101808 68172 33636 6940454976 (by decide) (by decide)⟩

/-- THE N-ORDERING of the eleven-number chain. -/
theorem k11x3_sorted :
    1212192 < 5101837 ∧ 5101837 < 16790976 ∧ 16790976 < 35420476 ∧
    35420476 < 76636476 ∧ 76636476 < 125518140 ∧ 125518140 < 197948205 ∧
    197948205 < 229724476 ∧ 229724476 < 372002976 ∧ 372002976 < 401500476 ∧
    401500476 < 6940454976 := by decide

/-! ## §4 THE ARSENAL BRIDGE (BOSS's mathematics applied to the k=5
frontier numbers — erdosternary2 + HC-PROV).  Anchors: 636 = 2·318 is
d₁ = 2·s_min of the K_{12,2} grid (s_min = 318); 16764 and 33636 are
the scaled column square-roots dⱼ; 6940454976 is N₁₁ (the chain's
largest member); 1212192 is N₁; 318 is the K_{12,2} s_min row; 432 =
2·216 is d₁ of the 5-fold k=3 witness grid (s_min = 216). -/

theorem e885_k5_arsenal_bridge :
    ErdosTernary2.isTernaryDigit (636 % 3) ∧
    (16764 ^ 2 - 1 = (16764 - 1) * (16764 + 1)) ∧
    (6940454976 % (636 * 2)) % 636 = 6940454976 % 636 ∧
    carryAtPos 1212192 1 < 4 ∧
    v2r (3 ^ 2 * 318) = v2r 318 :=
  ⟨by decide, sq_sub_one 16764 (by decide),
    mod_mod_mul 6940454976 636 2 (by decide),
    carryAtPos_bound 1212192 1,
    CardinalWorldsV2.v2r_ternary_scaling 2 318⟩

/-! ## §5 THE k=5 MASTER BOARD. -/

/-- THE P885 k=5 CELL BOARD (five conjuncts, full statements,
unconditional): the 5-fold k=3 witness + its N-ordering + the
eleven-number chain + its N-ordering + the arsenal bridge core.  (The
band-absence statement — no #885(5) witness with second row ≤ 2236 and
columns ≤ 10⁹ — is the dual-method computational certificate of
K5_ABSENCE_CERTIFICATE.md, certified by battery885k5.py.) -/
theorem e885_k5_board :
    (∃ d1 d2 d3 d4 d5 : Nat, d1 < d2 ∧ d2 < d3 ∧ d3 < d4 ∧ d4 < d5 ∧
      d1 ∈ dset 1198800 ∧ d1 ∈ dset 2695680 ∧ d1 ∈ dset 22269520 ∧
      d2 ∈ dset 1198800 ∧ d2 ∈ dset 2695680 ∧ d2 ∈ dset 22269520 ∧
      d3 ∈ dset 1198800 ∧ d3 ∈ dset 2695680 ∧ d3 ∈ dset 22269520 ∧
      d4 ∈ dset 1198800 ∧ d4 ∈ dset 2695680 ∧ d4 ∈ dset 22269520 ∧
      d5 ∈ dset 1198800 ∧ d5 ∈ dset 2695680 ∧ d5 ∈ dset 22269520) ∧
    (1198800 < 2695680 ∧ 2695680 < 22269520) ∧
    (∃ d1 d2 d3 : Nat, d1 < d2 ∧ d2 < d3 ∧
      d1 ∈ dset 1212192 ∧ d1 ∈ dset 5101837 ∧ d1 ∈ dset 16790976 ∧
      d1 ∈ dset 35420476 ∧ d1 ∈ dset 76636476 ∧ d1 ∈ dset 125518140 ∧
      d1 ∈ dset 197948205 ∧ d1 ∈ dset 229724476 ∧ d1 ∈ dset 372002976 ∧
      d1 ∈ dset 401500476 ∧ d1 ∈ dset 6940454976 ∧
      d2 ∈ dset 1212192 ∧ d2 ∈ dset 5101837 ∧ d2 ∈ dset 16790976 ∧
      d2 ∈ dset 35420476 ∧ d2 ∈ dset 76636476 ∧ d2 ∈ dset 125518140 ∧
      d2 ∈ dset 197948205 ∧ d2 ∈ dset 229724476 ∧ d2 ∈ dset 372002976 ∧
      d2 ∈ dset 401500476 ∧ d2 ∈ dset 6940454976 ∧
      d3 ∈ dset 1212192 ∧ d3 ∈ dset 5101837 ∧ d3 ∈ dset 16790976 ∧
      d3 ∈ dset 35420476 ∧ d3 ∈ dset 76636476 ∧ d3 ∈ dset 125518140 ∧
      d3 ∈ dset 197948205 ∧ d3 ∈ dset 229724476 ∧ d3 ∈ dset 372002976 ∧
      d3 ∈ dset 401500476 ∧ d3 ∈ dset 6940454976) ∧
    (1212192 < 5101837 ∧ 5101837 < 16790976 ∧ 16790976 < 35420476 ∧
      35420476 < 76636476 ∧ 76636476 < 125518140 ∧ 125518140 < 197948205 ∧
      197948205 < 229724476 ∧ 229724476 < 372002976 ∧ 372002976 < 401500476 ∧
      401500476 < 6940454976) ∧
    ((6940454976 % (636 * 2)) % 636 = 6940454976 % 636 ∧
      v2r (3 ^ 2 * 318) = v2r 318) :=
  ⟨k3x5_witness, k3x5_sorted, k11x3_witness, k11x3_sorted,
    ⟨mod_mod_mul 6940454976 636 2 (by decide),
      CardinalWorldsV2.v2r_ternary_scaling 2 318⟩⟩

end E885K5

/-! ## RECEIPT. -/

#print axioms E885K5.dset_mem_iff
#print axioms E885K5.dset_witness
#print axioms E885K5.k3x5_witness
#print axioms E885K5.k3x5_sorted
#print axioms E885K5.k11x3_witness
#print axioms E885K5.k11x3_sorted
#print axioms E885K5.e885_k5_arsenal_bridge
#print axioms E885K5.e885_k5_board

#eval "E885_K5_GREEN"
