# DOUBTER.md — S110 / B-09 — ADVERSARIAL AUDIT OF THE T10 EQUAL-TOWER SEAM ROUND

Task ID B-09. Audited artifacts: `Erdos289Seam.lean`, `battery289seam.py`,
`battery289seam_output.txt`, `ATTACKER.md`. Doubter weapon: `doubter289.py`
(this directory, same run corpus). No git ops; no local Lean compile.

## [VERDICT] — GREEN

Independent re-run and fully independent method audit (7 points of method
independence) confirm every claim of the round. Zero mathematical cracks.
Three documentation/hygiene nits below (none affects soundness; all repaired
in notes).

## 1. INDEPENDENT RE-RUN (receipt reproduction)

`python3 battery289seam.py` → ALL GREEN, **ok=312918 fail=0**, EXIT=0.
Line-by-line match against `battery289seam_output.txt`: 1711 windows, 72960
twins, census 59089/6933/6938, spectrum {3:233, 5:691, 7:825, 11:1262,
13:845, 17:962, 19:771, 23:534, 29:681, 31:126, 37:2, 41:1}, 0 survivors,
0 witnesses, 178-pair collision sample. Timing 1.5s vs receipt 1.9s — machine
variance only. Check-count arithmetic independently recomputed from source:
4×1711 (A) + 3×72960 + 66027 + 13866 (B+C) + 6933 (D) + 10 (E) + 357 (F) + 1
= **312918 exactly** — the receipt number is internally consistent.

## 2. CRACK HUNT — the seam laws under independent attack (doubter289.py)

Method independence vs the battery: (1) windows enumerated by (start, length),
not endpoints; (2) 2-extraction by lowest-set-bit `n & -n`, not shift loops;
(3) equal-tower test by REDUCED-fraction valuation, not raw-cell t; (4) prime
list from a sieve, not hardcoded; (5) FULL non-twin collision sweep at cap 60
(battery sampled 178); (6) rational `Fraction` dual method on every twin;
(7) an **a=1 window stress pass** the battery never touches (it starts at a=2).

Results — 3,273,487 checks, **0 fail**, 1.5s, EXIT=0:

- **TWIN-SEAM SPLIT** `famNum = 2^G·Q`, `famDen = 2^G·(2^t·P1P2)` (plus the
  2^(Σ1+Σ2)·P1·P2 form): holds on all 72960 twins (a≥2) AND all 78048 twins
  of the a≥1 stress pass; Q = q1·P2 + q2·P1 confirmed against direct
  big-integer cells everywhere.
- **ODD TERMINAL EQUATION** `Q = 2^t·(P1·P2)`: the boolean equivalence
  `famNum = famDen ⟺ Q = target` verified on every twin; rational dual
  (`σ1+σ2 = 1 ⟺ famNum = famDen`) agrees on all 72960 twins — **0 of 72960
  satisfy the equation** (dual-method receipt reproduced).
- **GRADED SEAM CHAIN** 2^s ∣ Q for ALL s = 0..t — verified on all 6933
  at-crest pairs (battery only checked s = t and t+1; doubter closes the full
  grade ladder).
- **CREST** ¬(2^(t+1) ∣ Q): verified on all 6933 at-crest pairs; census
  under/at/over **59089/6933/6938 exact match**; both deviation classes dead.
- **MOD-m CELL LANE / kill spectrum**: first-kill spectrum reproduced **dict
  exact**: {3:233, 5:691, 7:825, 11:1262, 13:845, 17:962, 19:771, 23:534,
  29:681, 31:126, 37:2, 41:1} (sums to 6933); **0 survivors of the full
  prime battery ≤ 113**; 0 survivors also on the a≥1 stress census.
- **TWIN-EXPONENT LAW**: on every one of 880k disjoint pairs,
  (t1 = t2) ⟺ (u1+Σ2 = u2+Σ1); on every window, raw-cell t equals the
  reduced-fraction tower valuation; t ≥ 1 everywhere (unique-max-2-adic law —
  so the battery's `1 << t` can never trip on a negative shift).
- **COLLISION IDENTITY (banked T8)** v2(famNum) = v2(famDen) − max(t1,t2):
  verified on the **full** non-twin population — 351310 pairs at cap 60 (a≥2)
  plus 377078 (a≥1 stress); 0 failures. Battery's 178-pair sample is honest
  but the doubter receipt now covers 100% of the class.
- **ANCHOR [2,3]+[10,11]** recomputed from scratch: cells 6/5 and 110/21,
  famNum 676 / famDen 660, Q = 338 vs target 330, G = 1, t = 1, kill at m = 3,
  crest 338 % 4 = 2, odd parts 169/165 — all exact.

## 3. LEAN AUDIT (`Erdos289Seam.lean`, 475 lines)

- **Smuggle scan** (sorry / admit / native_decide / axiom-decl / unsafe /
  opaque / macro / elab / extern / #eval / partial / Mathlib): **clean**. Only
  hits are the doc-comment phrases "zero sorry" / "no Mathlib" and the
  `#print axioms` audit block (20 commands — a verification feature, not a
  smuggle). The four `by decide` anchors are small closed-Nat kernel
  computations (676/660/338/330/169/165) — admissible.
- **Statement fidelity**: every main theorem (`e289s_twin_split`,
  `e289s_odd_equation`, `e289s_chain`, `e289s_lane`, `e289s_crest`,
  `e289s_mod_lane`, `e289s_mod_screen`, `e289s_classification`) is
  universal, unconditional, carries no bounded-window hypothesis, and states
  exactly what ATTACKER.md claims. Hand-traced proofs: twin-split = pure
  AC-algebra on the four carriers; odd-equation = 2^G-cancellation; chain =
  dvd-trans through 2^t ∣ 2^t·P1P2; crest = cancellation forcing P1·P2 = 2m
  against odd-product parity (needs and uses hP1/hP2 odd, correctly);
  mod-lane = congruence rewrite. All sound; hypotheses consistent (t + u1 = Σ1
  defines the tower; hG/hT the twin additive identity).
- **No overclaim**: the kernel kills only the screens; the odd terminal
  equation Q = 2^t·(P1·P2) is honestly declared OPEN in both the docstring
  and ATTACKER.md. Scope integrity holds.

## 4. DOC/HYGIENE NITS (green-level, repair advised)

1. `Erdos289Seam.lean` imports `Arsenal.CardinalWorlds` and
   `Arsenal.CardinalWorldsV2` — **both `import Mathlib` at line 1** — so the
   file transitively pulls Mathlib despite the header's "no Mathlib". Both
   imports (and `Arsenal.ErdosTernary2.Basic`, which is import-free itself)
   are unused: no name from them is referenced. DROP the two CardinalWorlds
   imports (or reword the header to "statements/proofs core-Nat; imports are
   classical glue").
2. Header claims "no division", but `e289s_decomp_fuel` steps by `n / 2`
   (omega-closed). Reword: "division only as the omega-closed n/2 halving
   step of the fuel induction".
3. ATTACKER.md says "~480 lines, 24 theorems + 2 defs"; actual: 475 lines,
   **30 theorems + 5 defs** (iprod, inum, famNum, famDen, E289S_SEAM_GREEN).
   Fix the count.
4. Battery census starts at a = 2; Erdős intervals may contain 1. Doubter
   PASS2 (a ≥ 1, cap 60): all seam laws hold, 0 witnesses, 0 survivors — the
   lean layer (hypothesis 1 ≤ a) is already universal. Optionally fold a=1
   windows into the battery census.
5. Battery Part F samples the collision identity (178 of 351310); doubter now
   certifies the full class. Optionally make the battery sweep full (≈1s).

## [FILES]

- `doubter289.py` — the doubter weapon (7 independent methods, exit-code
  verdict; run corpus of this audit: 3273487 checks / 0 fail / 1.5s).
- `DOUBTER.md` — this audit.
- Audited: `ATTACKER.md`, `Erdos289Seam.lean`, `battery289seam.py`,
  `battery289seam_output.txt` — unchanged, no repairs required for soundness.

## [NEXT ACTIONS]

1. Apply nits 1–3 (drop unused Mathlib-pulling imports; fix header wording;
   fix theorem count) before the kills.yml wiring.
2. Push the odd terminal equation through the paving zone (mod-3/11 carry the
   heaviest kills: 233/1262) — the named next front, still OPEN as declared.
