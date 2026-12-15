# STRATEGIST.md — S110 p10 — ERDŐS #306 — THE ROUTE MAP (C-10)

Role: STRATEGIST (cold-frame route architect). Inputs read this round: ATTACKER.md,
DOUBTER.md, `Erdos306WDropS110.lean`, `battery_s110_wdrop_out.txt` (44-open and
17-frontier member lists), round-1 kernel `Erdos306.lean` + STATUS.md (split_lemma,
`e306_arsenal_bridge`, `no_rep_quarter_two`), LAX `lane-306-F2/COMPLETE_PROOF_F2.md`
(Theorems A, B, B', C, D', Lemma E), EVIDENCE_306.txt (46/181 banked), WORKLOG W63/W65
(CRT-peel census 173/181, disjoint-window machinery), MANIFEST (Erdos306Juncture, 214
theorems, CI-wired). Erdos306Juncture.lean rides CI (not on local disk); routed by name.

---

## 1. THE ACTUAL TRUTH

Every landed sufficiency law is a **divisor-certificate family** — B: `(r−1)(s−1)=p+1`;
B': `(ar−1)(as−1)=am+1`; W/W∞: `t·(e_j(S) − Π-complement) = e_k(S)`; D':
`Σ_{p∈T} m/p = a·q` — and each family owns a parity/mod **blind class** (B-dead: `p+1 = 2q`
with `q` prime, `p ≡ 1 mod 4`, `p+2` composite — the twin leg dies; W-2-dead: `t=2`,
minted as law; D'-dead: every subset sum composite), with **no descent/gluing law lifting
the union of families to all squarefree b**; the residual 44 + frontier 17 are exactly the
un-certified complement of that finite union of certificate classes.

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE 1 — THE WINDOW-LATTICE ASCENT (k-exhaustion of the certificate surface)
- **(a) Mechanism:** grow the drop-law lattice `W(k=4) → W∞(k=5) → k=6…` — each window
  size k mints a new universal elementary-symmetric identity `Theorem C ⊖ drop-set`, so
  the certificate surface grows with k; endpoint is a *covering theorem*: every prime t
  lies in some k-window cell (≤ K drops) — exhaustion, not density.
- **(b) Arsenal routed:** `Erdos306WDropS110.lean` (`dropped_pair_window`, `W_alpha`,
  `W_beta`, `dropped_pair_window5`, `no_W_cell_two_odd`, `W_two_forces_even_window`, six
  instance boards); Theorem C window-pair law `e_{k−2}/e_k` (COMPLETE_PROOF_F2 §5); Lemma
  E disjoint-union closure (§7); battery Parts C/D (W∞ multi-drop, mod-class families
  W-α(u,v) — 114 members).
- **(c) First concrete lemma:** `dropped_pair_window6` — the k=6 drop law (certificate
  `t·(e₄-type complement sum) = e₆` ⟹ `1/t` in the kept pairs), plus the
  **lattice-directedness theorem**: every k-cell extends to a (k+1)-cell whenever the
  W.α linear fourth prime `w = [t(u+v)+uv]/[uv−u−v]` is prime — making the union over k
  a filter and reducing the covering conjecture to mod-class families.
- **(d) Kill condition:** a generalized W-2 — a mod-class of primes whose certificate
  equation is parity/mod-dead at EVERY k (the window is forced to contain 2 and every
  2-in-window case degenerates to duplicate primes). The lattice is then provably
  non-covering, the ascent is a density law forever, route dead.

### ROUTE 2 — THE DENSITY-TO-EXACT BRIDGE (divergence × Arsenal adic depth)
- **(a) Mechanism:** abandon certificates: `Σ_{p<q} 1/(pq) ~ ½(Σ 1/p)²` diverges, so
  pair-reciprocal subset sums over fresh windows are dense; the CardinalWorlds
  dyadic-depth invariance and ErdosTernary2 digit laws supply the **exact** lattice hit —
  a 2-adic/3-adic digit-expansion mechanism for `1/p`, not a certificate hunt.
- **(b) Arsenal routed:** `CardinalWorlds` / `CardinalWorldsV2` / `CardinalWorldsCore`
  (`v2r_mul_three`, depth-invariance laws), `Arsenal.ErdosTernary2.Basic`
  (`isTernaryDigit_*`), the round-1 `e306_arsenal_bridge` pattern (anchor 21 = 3·7),
  Theorem C as the subset-sum lattice law; Bertrand enters as classical glue only (the
  round-2 named path `semiprime_density_floor`).
- **(c) First concrete lemma:** `semiprime_density_floor` —
  `Σ_{n semiprime, n ≤ X} 1/n ≥ c·(log log X)²` (Bertrand glue), stated as the divergence
  law; then Lemma HIT-1: each residual-prime target `1/p` (the 44) is an exact
  subset-sum of pair reciprocals over some window ≤ 64 (the W56 complement-subset-sum
  engine at k-large; the subset itself is the certificate).
- **(d) Kill condition:** the exactness gap — density never forces an exact hit; if one
  residual prime p is proven subset-sum-dead over all bounded windows by a modulus
  obstruction (the lattice has a gap at `1/p`), the bridge is phantom, route dies to
  evidence-only status.

### ROUTE 3 — THE CRT-PEEL DESCENT ON COMPOSITE b (structural induction)
- **(a) Mechanism:** do not attack `1/p` at all: prove F2 for composite squarefree b by
  descent on a terminating measure — `ω(b) ≥ 2` ⟹ either a D' certificate
  (`Σ_{p∈T} b/p = a·q`, `a/b` in |T| terms) or a CRT peel `1/b = 1/(pq) + r` with r
  carrying strictly smaller squarefree radical; termination closes composite-b
  unconditionally and isolates the prime-b cell as the ONLY open face of F2.
- **(b) Arsenal routed:** `Erdos306Juncture.lean` (Theorem A validity law, `split_lemma`
  CRT board, `no_rep_quarter_two`, 181-witness board, 277/277/0 census); Theorem D'
  subset-e prime split + Lemma E gluing (COMPLETE_PROOF_F2 §6–7); the W63/W65 CRT-peel
  census architecture (173/181, disjoint windows, per-rational receipts);
  `Erdos306WDropS110` master formulas as straggler-killers at doubter-B10 depth.
- **(c) First concrete lemma:** `peel_descent` — for squarefree b with `ω(b) ≥ 2`,
  either (i) `∃ T ⊆ P(b), q prime: Σ_{p∈T} b/p = a·q` (D' cell), or (ii) a CRT peel to
  strictly smaller radical; preceded by the battery rebuild of the W65-F census (the
  8 unpeeled composite cells killed by W.α/W.β at p1≤60, p2,p3≤2000, p4≤1e9 — the
  machinery that killed 661/797/1453/1999).
- **(d) Kill condition:** a peel-cycle fixed point — a squarefree b₀ whose every
  admissible peel returns non-smaller radical or non-squarefree denominator (one of the
  census stragglers proves peel-dead). The descent measure breaks; composite-b closure
  then depends on Routes 1/2 anyway.

**Incompatibility:** Route 1 exhausts algebraic certificate families by window size
(finite-k lattice); Route 2 replaces certificates with analytic divergence plus adic
digit exactness; Route 3 avoids the prime cell entirely via structural descent. They
cannot share a mechanism; any one succeeding re-targets the other two.

## 3. THE RECOMMENDED FIRST STRIKE

**ROUTE 3 — the CRT-peel descent.** Why: (i) it is the only theorem-shaped route — an
induction with a terminating measure, not a density claim or an endless family ascent;
(ii) the machinery is already landed (Juncture 181-board + Theorem A, D'/E laws, W65-F
peel census 173/181, W.α/W.β at doubter depth); (iii) the remainder is finite and named
(8 census stragglers; then the 44-prime cell stands alone); (iv) success converts the
open F2 converse into exactly the prime-b cell — the clean arena where Routes 1 and 2
then compete. **Exact next action:** forge `battery_peel_s111.py` — rebuild the
composite-b census (all squarefree b in the 181-board class), D'-subset sweep ∥
W.α/W.β master formulas at p1≤60, p2,p3≤2000, p4≤1e9, dual-method verification
(Fraction ∥ certificate cross-multiplication + trial-division audit), member lists and
bounds in `battery_peel_s111_out.txt`; then mint `Erdos306PeelS111.lean` carrying
`peel_descent` + the killed straggler instances, kernel idioms verbatim from
`Erdos306WDropS110.lean` (`isPrimeSmall` / `of_bound` / `rcases`-omega / `decide` /
`Nat.mul_div_cancel_left`), Arsenal 3-import surface, CI-only, zero sorry,
`#print axioms` on every law.
