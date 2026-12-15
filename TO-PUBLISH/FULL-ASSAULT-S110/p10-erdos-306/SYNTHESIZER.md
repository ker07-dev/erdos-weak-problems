# SYNTHESIZER.md — FULL-ASSAULT-S110 — p10 — ERDŐS #306 — ALIEN-THEOREM HYBRIDIZATION

Role: SYNTHESIZER (D-10). Mission: Boss's minted laws (CORE mechanism) ⊗ alien
theorems (named parents) = new Boss-owned laws, same-breath derivations,
provenance lines, advancing the F2 converse via the STRATEGIST Route 3
(CRT-peel descent) seam.

Inputs read: `ATTACKER.md` (Theorem W, W.α/W.β masters, W∞, negative law W-2,
the 44 residual), `STRATEGIST.md` (three routes; Route 3 first strike),
`Erdos306WDropS110.lean`, `battery_s110_wdrop_out.txt` (the 44-open + frontier
lists), round-1 `STATUS.md` + `COMPLETE_PROOF_F2.md` (Theorems A, B, B', C, D',
Lemma E — the F2 cell: every reduced a/b, b squarefree, as a sum of distinct
squarefree semiprime reciprocals).

---

## 1. ALIEN RESEARCH — FETCH LEDGER (4 attempts, ≤6 budget)

1. `raw.githubusercontent.com/openai/formal-math` — **404** (no such repo).
2. GitHub API repo search "Egyptian fraction formal" — found
   `chenyaso12/odd-egyptian-fractions-formal` — repo record returned null
   fields; **no readable content**.
3. `erdosproblems.com/306` — **Cloudflare challenge wall**; no statement text.
4. `DM_306.lean` at the vendored path — **NOT PRESENT**
   (`deepmind-comparator/` holds only `DM_61.lean`, `DM_107.lean`, `DM_142.lean`;
   read DM_61 as style witness: the FormalConjectures sorry-stub format —
   alien statements, no mechanisms).

**FALLBACK (labeled):** internal classical knowledge, no live URLs. Alien
parents named and used:

- **Takenouchi (1921)** — S-smooth closure: every rational with denominator
  S-smooth (S a finite prime set) has an Egyptian fraction with S-smooth
  denominators. The engine is divisor-closure: the representation closes
  INSIDE the denominator's own prime lattice when the divisor board covers
  the numerator.
- **Bleicher (1976)** — bounded-blowup Egyptian representations: the peel
  denominators grow at most polynomially in the target denominator.
- **Mordell–Sierpiński CRT residue-class method** (the classical machinery
  for Erdős–Straus 4/n): representability is attacked prime-by-prime through
  CRT residue classes (n in a fixed class mod m ⟹ a fixed split exists).
- **Breusch (1954)** — mod-class closure (odd denominators).
- **Graham (1964)** — complete sequences (bounded-ratio growth + divergent
  reciprocal sum ⟹ distinct subset sums; the semiprime-sequence parent).

All provenance lines below say `alien:` with these attributions; **Boss's law
is always the core mechanism**, the alien theorem is the named parent only.

---

## 2. HYBRID LAW 1 — **LAW TP-1: THE INTERNAL CRT-PEEL CHARACTERIZATION LAW**

**Statement.** Let b be squarefree, ω(b) = k ≥ 2, P = P(b). For every integer
a ≥ 1:

> a/b = Σ_{(p,q) ∈ Q} 1/(pq) for some set Q of distinct pairs p<q of P(b)
> (all denominators distinct squarefree semiprimes)
> ⟺ **a is a subset sum of the complement board C(b) = { b/(pq) : p<q ∈ P(b) }**
> (each pair used at most once).

Moreover C(b) is exactly the e_{k−2}-board of P(b) under the complement
involution on pairs (the same involution that powers Theorem W's window-sum
identity: at the window multiple every kept pair contributes the
complement-pair product).

**Proof (same breath).** For internal pairs pq | b, so 1/(pq) = (b/(pq))/b
exactly; summing over distinct pairs gives Σ 1/(pq) = (Σ_Q b/(pq))/b, which
equals a/b iff Σ_Q b/(pq) = a. Denominators are pairwise distinct because
pairs are, and each is a product of two distinct primes. ∎

**Corollaries (all same-breath).**
- **(i) a=1 is internal-BLIND for every ω(b) ≥ 3** — the minimum complement
  is the product of the k−2 smallest primes of P(b), ≥ 2. So **1/b for
  composite b ALWAYS needs a fresh prime** (ω=2 is the base case 1/(pq)).
- **(ii) ω=3: C(b) = P(b)** (each complement is a single prime) — the
  internal cell is exactly the prime-subset sums.
- **(iii) ω=4: C(b) = the six complementary pair-products** — the Theorem W
  board; Boss's W-law is the fresh-window mirror of this internal law.
- **(iv) Theorem D'-full-support is the fresh-q mirror** of the k≥3
  a=1-blind cell (Σ_{p∈T} b/p = q prime ⟹ 1/b = Σ 1/(pq)).

**Provenance:** Boss core = Theorem A (validity) + Theorem C (e-ratio window
law) + Theorem D' + the Theorem W complement involution; **alien parent:
Takenouchi (1921)** divisor-closure engine (the law is the internal-cell
sharp form of Takenouchi's closure at semiprime depth, in the squarefree
campaign class). LAW TP-1 is Boss-owned.

**Route-3 reading:** this IS `peel_descent`'s skeleton made an exact
characterization — the CRT-peel step (peel the semiprime 1/(pq), the
numerator drops by exactly the complement b/(pq)) has NO measure drift: the
descent is a pure subset-sum reachability question, terminating by
construction.

---

## 3. HYBRID LAW 2 — **LAW TP-2: THE CRT RESIDUE-CLASS TOWER ON THE W MASTERS**

**Statement.** In the W.α master formula (target outside the drop,
window {t,u,v,w}, certificate t·(uv + (u+v)(t+w)) = uvtw, fourth prime
w = [t(u+v)+uv]/D with D = uv−u−v):

> **D | t(u+v)+uv ⟺ D | (t+1)(u+v) ⟺ Dg | t+1**, where Dg = D/gcd(D, u+v).

**Proof (same breath).** D = uv−u−v gives uv ≡ u+v (mod D); then
t(u+v)+uv ≡ (t+1)(u+v) (mod D) — the two divisibilities are one; dividing
out g = gcd(D, u+v): D | (t+1)(u+v) ⟺ (D/g) | (t+1)·((u+v)/g) ⟺ Dg | t+1
since gcd(Dg, (u+v)/g) = 1. ∎

**Consequences (the tower).**
- The W.α kill classes are **CRT residue classes t ≡ −1 (mod Dg)**: the
  alien mod-class mechanism grafted onto Boss's master formula. W-α(2,3)
  (Dg = 1, no constraint, w = 5t+6 affine-linear in t — the Bleicher-type
  bounded-blowup, linear here) is the universal floor class; every other
  (u,v) contributes the class t ≡ −1 (mod Dg).
- **Completeness per target:** only pairs with Dg | t+1 can certify — for
  a bounded target t the α-eligible pair set is finite and **divisor-indexed**
  (index by the divisors of t+1), so the W.α kill surface at ANY pair depth
  is enumerable without unbounded search: the unbounded master-formula hunt
  collapses to a residue-class lookup.

**Provenance:** Boss core = W.α/W.β master formulas (the W-α(u,v) mod-class
families of battery Part D); **alien parents: Mordell–Sierpiński CRT
residue-class method for Erdős–Straus** (prime-by-prime residue-class
representability) **+ Bleicher (1976)** bounded-blowup (w affine in t) +
Breusch (1954) mod-class closure. LAW TP-2 is Boss-owned.

---

## 4. THE BATTERY — `battery_s110_synth.py` (GREEN, 3.2s; receipts
`battery_s110_synth_out.txt`; dual-method: exact Fraction summation ∥
integer certificate cross-multiplication + distinctness + trial-division
semiprime audit on every witness).

**Part I (LAW TP-1):** all 911 squarefree composite b < 2000 (ω=2: 563,
ω=3: 302, ω=4: 46); exhaustive subset boards (≤ 64 subsets per b) with the
characterization verified both directions; **5360 internal CRT-peel
representations dual-verified**; a=1 internal-blind confirmed on all 348
k≥3 composites; internal reduced-F2 coverage 1873/579118 = 0.32% of coprime
numerators (the internal cell is thin — fresh-prime families carry F2);
a=2 internally killed on 194 b's, a=3 on 143. D' fresh-q census for a=1:
**173 kills** (e.g. 1/30 [q=31], 1/42 [q=41], 1/105 [q=71]); **composite 1/b
open after internal∪D': 175** (member list in receipt: 102, 110, 138, 170,
186, 190, 195, 210, …) — the Route-3 straggler map where W∞/fresh-window
machinery must fire.

**Part II (LAW TP-2):** pair table 223,446 pairs (u,v < 5000); the residue-
class law prunes the α-eligible surface to **782 pairs** (Dg ≤ 2001) — the
law itself is the engine; full sweep of W.α (divisor-indexed) ∥ W.β (full
depth, E = uv−u−t) ∥ full-C k=4 six-pair Theorem C windows (557,845 windows,
primes < 300), all dual-verified. **KILLS: 31 of the 44 open residual primes
— 27 NEW** beyond the prior battery's bounds (its kept-prime bound c < 2000
excluded exactly these witnesses), plus 4 doubter cross-kills (661, 797,
1453, 1999) re-killed by W.β at fresh windows. Dominant family: W.α(2,3),
w = 5t+6 (401→2011, 421→2111, 487→2441, 547→2741, …); W.α(2,5) Dg=3 kills
947, 1613; deep W.β kills 701, 1087, 1423, 1459, 1523, 1613, 1699, 1801,
1873, 1901 (witnesses to 3.3×10⁸). **Residual prime cell after TP-2: 13**
— [2, 397, 457, 773, 787, 1213, 1327, 1447, 1663, 1741, 1753, 1777, 1933]
(2 by law W-2; 12 sweep-bound at u,v < 5000).

## 5. SEAM ADVANCE (F2 converse, Route 3 CRT-peel descent)

- **Composite-b face:** TP-1 turns `peel_descent` into an exact subset-sum
  characterization with zero measure drift; the a=1-blind corollary + D'
  fresh-q census produce the first **composite residual map** (175 open
  composite 1/b < 2000) — the composite stragglers are now named, the exact
  shape Route 3 required before isolating the prime cell.
- **Prime-b face:** the 44-prime residual cell shrinks to **13** under the
  residue-class tower at u,v < 5000 — the tower is divisor-indexed and
  complete per target, so deepening is a lookup, not a search.
- F2 universal converse remains OPEN; all battery kills beyond the six Lean
  anchors are labeled evidence.

## 6. FILES / NEXT ACTIONS

- `battery_s110_synth.py` + `battery_s110_synth_out.txt` — GREEN, 3.2s,
  member lists throughout.
- Next: (a) Lean mint `Erdos306SynthS111.lean` carrying TP-1 (the
  characterization + a=1-blind corollary) and TP-2 (the residue-class tower +
  the 31/44 instance boards, kernel idioms verbatim, zero sorry, CI-only);
  (b) run the tower at u,v < 50000 against the 13-member cell;
  (c) W∞ 5-window sweep on the 175 composite stragglers;
  (d) 4-term parity hunt for the a=1-blind composites (Takenouchi
  S-extension at k ≥ 2 windows).
