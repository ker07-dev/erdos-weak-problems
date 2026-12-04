# STATUS_COVER.md — R13-I, Erdős #203 (S043) covering front

**Front:** the covering search (the universal unconditional strike). **Round outcome:**
mission branch (II)+(III) — universal tier-structure + budget laws PROVED for all
tiers/primes; covering closure NOT achieved; seam named and quantified.

## Banked this round
- THEOREMS T1–T4 (see COMPLETE_PROOF_COVER.md §3): coset–lattice law (partition of
  Z² into index-h cosets, uniform N²/h fibers — universal proof + exact machine
  verification at tier 5040 for all 31 palette primes); budget necessity law
  Σ1/h ≥ 1 (universal); monotone tier law N|N′ ⇒ B(N) ≤ B(N′) (universal, exact
  rationals verified); CRT bridge (any covering closure at ANY alive tier ⟹
  explicit m, (m,6)=1, 2^k3^lm+1 composite ∀k,l ≥ 0 — constructive, machinery
  demonstrated in-round).
- Dead tiers certified (B < 1 ⇒ no covering, by T2): 720, 1440, 2880, 11088.
- Alive tiers on the workspace palette: 5040 (1.0214), 10080 (1.0318), 27720
  (1.0563), 55440 (1.1628). Lane ALIVE at every certified tier; budget-blocked DEAD.
- Dual-method battery (19.2s): M1 exact residue enumeration ∥ M2 direct-integer
  (CRT witness + modular exponentiation, no lattice data).
  - @5040 fresh LP-guided greedy: covered 18,181,868; residual 7,219,732 (28.42%);
    M1 and M2 EXACT-IDENTICAL.
  - @27720 banked family: residual 218,794,308 (28.47%) — INDEPENDENTLY REPRODUCED
    exactly (banked bestres27720 matched); M2 MC agrees within 3σ.
  - @55440 banked family: residual 880,352,431 (28.64%); M2 MC agrees within 3σ.
- Palette structural verification: 1004/1004 entries (primality, orders, h, U/V laws).

## The seam (live front)
THE 28.5% RESIDUAL PLATEAU: all alive tiers plateau at 28.42–28.64% uncovered while
budgets are 1.02–1.16; overlap waste ≈ 0.31–0.45 is the blocker; closure needs a
near-perfect packing (only 2–16% headroom above the T2 necessity bound).

## Next actions
1. Closure laboratory at N=5040 (25.4M cells, budget 1.0214): exact-cover /
   annealing / pair-swap engine on the 7.2M-cell residual using the battery's
   marginal-histogram (LP-guidance) core.
2. Enlarge palette to THE_CORE's tier-2 1855-prime bank to widen the alive tier set
   and the budget headroom.
3. Attack overlap-waste structure (LP column generation over residual histograms;
   coset swaps; multi-coset per prime is FORBIDDEN by the problem's one-coset rule
   — keep the exact-cover formulation).
4. If closure lands: T4 constructs m — full kill of #203, publish lane.

## Artifacts
- `battery203cover.py` + `battery203cover_output.txt` (dual-method battery).
- `COMPLETE_PROOF_COVER.md` (verbatim restatement, full proofs, honest scope).
- `STATUS_COVER.md` (this file).
- Mirrored at `/home/z/my-project/TO-PUBLISH/LAX/lane-203-cover/`.
