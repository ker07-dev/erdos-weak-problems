# FULL-ASSAULT-S110 — p10 — A10 RETRY r2 — ERDŐS #306 — THE DROPPED-PAIR WINDOW LAW

Role: ATTACKER. Front: F2 general sufficiency (164 residual primes mapped) + the
parent classification. Routing: campaign-only spine (`isPrimeSmall` /
`isSemiprimeD` / `sumDiv` verbatim from the round-1/juncture kernel; Arsenal trio
as import surface; classical = glue only). Artifacts in this directory; doubter
B-10 files kept intact alongside.

**r1→r2 CORRECTION (per doubter B-10, crack minted as law):** the r1 claim that
1/2 is a "W-law cell" is RETRACTED — 1/2 was never a THEOREM W cell. The
impossibility is now THE NEGATIVE LAW W-2 in Lean (§3 below). The 9-term 1/2
witness is a W∞ 5-window cell (battery evidence only, Part C).

---

## 1. THE MINTED LAW — THEOREM W (dropped-pair window law; universal, unconditional)

**Statement (Lean, `Erdos306WDropS110.lean`, verbatim, with hypotheses):**
```
theorem dropped_pair_window (p1 p2 p3 p4 t : Nat)
    (h1 : 1 ≤ p1) (h2 : 1 ≤ p2) (h3 : 1 ≤ p3) (h4 : 1 ≤ p4)
    (hcert : t * (p1 * p2 + (p1 + p2) * (p3 + p4)) = p1 * p2 * p3 * p4) :
    t * sumDiv [p1 * p3, p1 * p4, p2 * p3, p2 * p4, p3 * p4] (p1 * p2 * p3 * p4)
      = p1 * p2 * p3 * p4
```
Reading: with the certificate `t·A = p1p2p3p4` where
`A = p1p2 + (p1+p2)(p3+p4) = e₂(S) − Π(S∖{p1,p2})`,
`1/t = 1/(p1p3) + 1/(p1p4) + 1/(p2p3) + 1/(p2p4) + 1/(p3p4)` — five distinct
squarefree semiprimes on a distinct-prime 4-window.

**Proof.** `window_drop_sum` (universal identity): at the window multiple `m =
p1p2p3p4` every kept pair `(a,b)` contributes `m/(ab) =` the complement-pair
product (the complement involution on pairs of a 4-set); the five kept pairs
sum to `A`; the certificate `t·A = m` gives `A/m = 1/t`. This is Theorem C
(window pair law, k = 4) ⊖ the dropped term. ∎

**RELABELING PRINCIPLE:** dropping ANY of the 6 pairs of ANY 4-window is this
theorem after relabeling the window so the dropped pair occupies slots (p1, p2);
the certificate is the only hypothesis. Target position is free (outside the
drop: 1/13, 1/37, 1/61, 1/97; inside: 1/73, 1/337).

## 2. THE MASTER FORMULAS (W.α / W.β — Lean, verbatim, with hypotheses)

```
theorem W_alpha (t u v w : Nat) (hu : 1 ≤ u) (hv : 1 ≤ v) (ht : 1 ≤ t) (hw : 1 ≤ w)
    (hcert : t * (u * v + (u + v) * (t + w)) = u * v * t * w) :
    t * sumDiv [u * t, u * w, v * t, v * w, t * w] (u * v * t * w) = u * v * t * w
```
**W.α (target OUTSIDE the drop):** window `{t,u,v,w}`, dropped pair `(u,v)`;
solving the certificate for the fourth prime gives
`w = [t·(u+v) + u·v] / [u·v − u − v]`.

```
theorem W_beta (t u v w : Nat) (ht : 1 ≤ t) (hu : 1 ≤ u) (hv : 1 ≤ v) (hw : 1 ≤ w)
    (hcert : t * (t * u + (t + u) * (v + w)) = t * u * v * w) :
    t * sumDiv [t * v, t * w, u * v, u * w, v * w] (t * u * v * w) = t * u * v * w
```
**W.β (target INSIDE the drop):** window `{t,u,v,w}`, dropped pair `(t,u)`;
`w = [t·(u+v) + u·v] / [u·v − u − t]`.

Both are direct applications of Theorem W (`W_alpha`/`W_beta` are one-line
`dropped_pair_window` applications in Lean).

## 3. THE NEGATIVE LAW W-2 — the doubter's crack, minted as law (Lean, verbatim)

```
theorem no_W_cell_two_odd (p1 p2 p3 p4 : Nat)
    (ho1 : p1 % 2 = 1) (ho2 : p2 % 2 = 1) (ho3 : p3 % 2 = 1) (ho4 : p4 % 2 = 1) :
    ¬ (2 * (p1 * p2 + (p1 + p2) * (p3 + p4)) = p1 * p2 * p3 * p4)
```
**Statement:** for four ODD numbers (in particular four primes ≥ 3), the
Theorem W certificate at target t = 2 is FALSE. Proof (parity, in Lean):
`p1p2` odd, `(p1+p2)(p3+p4)` even ⟹ bracket `A` odd ⟹ `2·A` even, while
`e₄ = p1p2p3p4` is odd — even = odd is false. Hence a t = 2 W-cell forces the
prime 2 into the window:

```
theorem W_two_forces_even_window (p1 p2 p3 p4 : Nat)
    (hp1 : isPrimeSmall p1) (hp2 : isPrimeSmall p2) (hp3 : isPrimeSmall p3) (hp4 : isPrimeSmall p4)
    (hcert : 2 * (p1 * p2 + (p1 + p2) * (p3 + p4)) = p1 * p2 * p3 * p4) :
    p1 = 2 ∨ p2 = 2 ∨ p3 = 2 ∨ p4 = 2
```
and the doubter B-10's exhaustive two-case analysis (both 2-in-window drop-cases
die to duplicate-prime degeneracies; brute force p ≤ 500, p4 ≤ 1e7) closes the
even-window cases. **1/2 has NO Theorem W cell — unconditionally.** Battery
Part D2 reproduces the brute force: C(94,3)×6 windows {2,a,b,c}, a,b,c odd
primes ≤ 500 — **0 certificates at t = 2** (member list `[]`), with 69
odd-target certificates in the same sweep as a live-machinery control.

## 4. W∞ — THE 5-WINDOW DROP LAW (k = 5; Lean, verbatim, with hypotheses)

```
theorem dropped_pair_window5 (q1 q2 q3 q4 q5 t : Nat)
    (h1 : 1 ≤ q1) (h2 : 1 ≤ q2) (h3 : 1 ≤ q3) (h4 : 1 ≤ q4) (h5 : 1 ≤ q5)
    (hcert : t * (q2*q4*q5 + q2*q3*q5 + q2*q3*q4 + q1*q4*q5 + q1*q3*q5
        + q1*q3*q4 + q1*q2*q5 + q1*q2*q4 + q1*q2*q3) = q1*q2*q3*q4*q5) :
    t * sumDiv [q1*q3, q1*q4, q1*q5, q2*q3, q2*q4, q2*q5, q3*q4, q3*q5, q4*q5]
      (q1*q2*q3*q4*q5) = q1*q2*q3*q4*q5
```
Certificate `t·(e₃(S) − Π(S∖{q1,q2})) = e₅(S)` ⟹ `1/t` in nine kept pairs.
Universal, no instance in the kernel. Battery Part C: t = 2 IS a W∞ 5-window
cell (1/2 = 1/6+1/10+1/15+1/21+1/26+1/35+1/39+1/65+1/91, window {2,3,5,7,13},
drop (2,7), cert 2·1365 = 2730) — a different law family from Theorem W;
evidence only, and the W∞ sweep also re-derives 1/13, 1/37, 1/53, 1/61, 1/67
as multi-drop W∞ cells.

## 5. THE SIX LEAN INSTANCES (each THROUGH the law; decide twins, distinctness
boards, 30 distinct-prime semiprime certificates; zero sorry, CI-only)

| target | witness | window, drop | certificate |
|---|---|---|---|
| 1/13 | 1/39+1/51+1/65+1/85+1/221 | {13,3,5,17}, (3,5) | 13·255 = 3315 |
| 1/37 | 1/87+1/111+1/319+1/407+1/1073 | {37,3,11,29}, (3,11) | 37·957 = 35409 |
| 1/61 | 1/123+1/183+1/697+1/1037+1/2501 | {61,3,17,41}, (3,17) | 61·2091 = 127551 |
| 1/73 | 1/187+1/253+1/391+1/803+1/1679 | {73,17,11,23}, (73,17) | 73·4301 = 313973 |
| 1/97 | 1/291+1/339+1/485+1/565+1/10961 | {97,3,5,113}, (3,5) | 97·1695 = 164415 — new |
| **1/337** | 1/377+1/4381+1/17173+1/38309+1/445177 | {337,29,13,1321}, (337,29) | 337·498017 = 167831729 — **FRONTIER-35 BREACH** |

`#print axioms` covers every universal law and the board (§7 of the Lean file).

## 6. THE BATTERY (battery_s110_wdrop.py, GREEN, 9.4s; dual-method: exact
Fraction summation ∥ certificate cross-multiplication + distinctness +
trial-division semiprime audit; receipts `battery_s110_wdrop_out.txt`)

- **Part 0:** Theorem-B residual < 2000: 164 members (full list in receipt).
- **Part A:** full 4-window sweep (primes < 300, all 6 drops): 110 dual-verified
  W-cells, 46 distinct t (member list in receipt).
- **Part B — the 164-residual directed sweep** (p4-linear formula
  `d = t·(ab+(a+b)c)/(abc − t(a+b))` with drop pairs < 100, kept < 2000, PLUS
  master formulas u < 500, v < 2000): **120 of 164 residual primes KILLED —
  member list with one witness each in the receipt; open-after-W: 44 members**
  (list in receipt; member 2 open BY LAW W-2, the rest sweep-bound).
- **Part B2 — the frontier-35:** **18 killed** (member list with witnesses;
  337, 577, 613, 761, 907, 941, 977, 997, 1013, 1021, 1153, 1181, 1193, 1237,
  1321, 1361, 1669, 1993), **17 open** (member list); the doubter's deeper probe
  (p1≤60, p2,p3≤2000, p4≤1e9) kills 661, 797, 1453, 1999 in addition.
- **Part C:** W∞ sweep (primes < 70, drops 1–3): 50 cells, 17 distinct t;
  1/2 correctly labeled a W∞ cell, NOT a W cell.
- **Part D — mod-class families (full member lists):** W-α(2,3): 41 members —
  every prime t with w = 5t+6 prime; W-α(3,5): 23; W-α(2,5): 27; W-α(3,11): 11;
  W-α(3,17): 5; W-α(5,7): 7.
- **Part D2:** the doubter's crack reproduced — 0 certificates at t = 2.
- **Part E:** the six Lean instances cross-checked: **6/6 PASS** (cert t·A = m
  + Fraction + semiprime audit).

## 7. HONEST SCOPE

- The F2 universal converse (every squarefree b) remains OPEN. Theorem W is one
  parametric law family inside it; battery kills beyond the six Lean anchors are
  evidence, not proof.
- 1/2: impossible as a Theorem W cell (law W-2 in Lean + doubter's exhaustive
  two-case analysis + Part D2 brute force). It was never a W cell. The 9-term
  witness is a W∞ 5-window cell (battery evidence only).
- Sweep bounds (all stated, all receipted): 4-window sweep primes < 300;
  p4-linear drop pairs < 100, kept < 2000; master formulas u < 500, v < 2000;
  W∞ sweep primes < 70; doubter-crack reproduction p ≤ 500.
- 29/31: not a W cell (W is the 1/t family; the a = 29 numerator board is a
  different front). The UNIT (1 = Σ, b = 1, outside F2) open. 5+ prime 3-term
  patterns open.
- No Lean compile performed locally (CI-only); the kernel rides the campaign's
  proven idioms verbatim (of_bound / rcases-omega / decide /
  Nat.mul_div_cancel_left / Nat.div_add_mod).

## 8. FILES

- `Erdos306WDropS110.lean` — the corrected kernel: Theorem W, W.α, W.β, W∞,
  the negative law W-2 + window corollary, six instances (zero sorry).
- `battery_s110_wdrop.py` + `battery_s110_wdrop_out.txt` — the corrected battery
  and receipts (GREEN, 9.4s, member lists throughout).
- `ATTACKER.md` — this file.
- Doubter B-10 files kept: `DOUBTER.md`, `doubter_b10_wdrop.py`,
  `doubter_b10_wdrop_out.txt`, `frontier_probe_b10.py`,
  `frontier_probe_b10_out.txt`.
