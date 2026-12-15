# SYNTHESIZER — FULL ASSAULT S110 · Task D-18 · Erdős #107 (Happy Ending, lane-19)

**Role:** alien-theorem hybridization officer. **Mission:** Boss maths = CORE mechanism;
alien theorems = named parents; hybrid = Boss-owned law, minted same-breath with
provenance. **Input state:** P18 universal layer (`P18_ERSZ_UNIVERSAL_LAYER.lean`:
LAW 1–6, sandwich, Pascal halving, E_5 witness) + STRATEGIST Route 3 (f(5)=9 seam:
`9 ∈ cardSet 5` via hull-extraction / h45 / h36) and Route 1 (Tóth–Valtr gluing seam).

---

## 1. ALIEN SOURCES (provenance ledger)

Fetched live this round (3 batched fetch calls, network confirmed):

1. **Tóth & Valtr** — "The Erdős–Szekeres theorem: upper bounds and related results",
   MSRI Publications vol. 52 (Goodman–O'Rourke ed.), pp. 557–568, doi 10.1007/PL00009363
   (also Combinatorica 19). Source: `en.wikipedia.org/wiki/Happy_ending_problem` raw
   reference block (fetched). The halved bound `ES(n) ≤ C(2n−5,n−2)+1` parent.
2. **Suk 2016** — "On the Erdős–Szekeres convex polygon problem", arXiv:1604.08657
   (fetched via arXiv API), J. Amer. Math. Soc. doi 10.1090/jams/869:
   `f(N) ≤ 2^{N+6N^{2/3}·log N}` for N large. Asymptotic parent (context only).
3. **Baek–Balko SAT encoding** — `github.com/jcpaik/erdos-szekeres-sat` (fetched raw
   README): red/blue hypergraph chains = the cups/caps dichotomy abstracted to
   order-type forcing. Instrument-level alien parent.
4. **Endre Makai (1915–1987)** — first proof of **f(5) = 9**, communicated in
   Erdős–Szekeres 1935 (fetched: Wikipedia raw refs, "first proved by Endre Makai").
   THE historical parent of the h45/h36 forcing.
5. **Erdős–Szekeres 1935** ("A combinatorial problem in geometry", cups-caps
   `C(2n−4,n−2)+1`) and **1961** (doubling lower `2^{n−2}+1 ≤ f(N)`) — fetched refs.
6. **Internal-knowledge labeled (no fetch):** the Tóth–Valtr asymmetric cups/caps
   mechanism anatomy; the KKS nested-subhull shell anatomy (both ALSO present
   vendored in-corpus as alien parents: `InductiveKCupKCap107.lean` master shell :852,
   `kks_nine_point_pentagon_reduction` h45/h36 hypotheses Erdos107Unified435.lean:2833,
   `tothValtr_asymmetric_cup_cap` :2157 — the in-corpus alien layer the hybrids bind to).

---

## 2. HYBRID LAW SYN-A — `MAKAI-SECTOR h45 forcing` (Boss-owned)

**Parents:** Boss core = `P18_floor` hull-extraction idiom + banked **f(4)=5** (cardSet 4 ∋ 5,
witness idiom) ⊗ alien parents = **Makai** (f(5)=9 first proof, 1935-vintage) + **KKS
nested-subhull shells** (vendored) + order-type census idiom (lane instrument).

**Statement (h45 case tree).** Let S be 9 GP points with hull a convex quadrilateral
H = h₁h₂h₃h₄ (CCW) and 5 interior points. Let Q = v₀v₁v₂v₃ ⊂ interior be a convex quad
(exists by f(4)=5), p the 5th interior point. Then S contains a convex pentagon, by the
finite case tree:

- **(i) Hull-extraction idiom (Boss):** every hull vertex h_i is strictly exterior to Q
  (h_i ∉ conv(S∖{h_i}) ⊇ conv(Q)); p is exterior or interior to Q.
- **(ii) Sector dichotomy (alien: the Makai/KKS wedge anatomy, hull-exact form):** for z
  exterior to Q, `hull({z}∪Q)` is a **pentagon** (z beyond exactly one edge — the
  beyond-edge region) or a **quad swallowing exactly one corner σ(z)** (the corner cone;
  far-edge innerness then automatic, the visible chain being contiguous). Extreme-skew
  exterior points can swallow two corners ('wedge', 13/955 in battery).
- **(iii) Template T1 (same-breath):** hull({z}∪Q) pentagon ⟹ done. Fired by p (255/1600)
  or by a hull vertex (390/1600) in the battery.
- **(iv) Sector-map law `P18S_sigma_monotone`:** in the residual (no T1), the swallowed-corner
  map σ: {h₁..h₄} → {v₀..v₃} is **cyclically monotone** in hull CCW order — radial-order
  preservation around the interior quad. **Battery: 942/942 certified, zero failures.**
- **(v) Pigeonhole:** σ injective ("aligned", 651/942) or some corner cone holds two hull
  vertices ("shared", 291/942).
- **(vi) Template T2 `P18S_T2_same_cone` (THE residual kill for the shared case):** for
  hull vertices h, h′ with σ(h)=σ(h′)=j, the 5-set **{h, h′} ∪ (Q ∖ {v_j}) is a convex
  pentagon. Battery: 302/302 certified, ZERO failures.**
- **(vii) Aligned case:** pentagons of signatures (#H,#Q,#p) = (2,2,1), (3,1,1), (1,3,1),
  (3,2,0), (2,3,0) fire (census: 3628/1668/1649/1628/605); coverage **100% asserted on
  all 955 residual configs, min 1 pentagon per config** — the aligned template selection
  (dominant: (2,2,1) and (1,3,1)) is the remaining open sub-seam for the Lean strike.

**Provenance line:** Boss (P18 hull-extraction/f(4)=5) ⊗ Makai–KKS nested-hull forcing
(vendored `InductiveKCupKCap107.lean`/`Erdos107Unified435.lean` + Wikipedia/Makai fetched)
= Boss-owned law **MAKAI-SECTOR h45 forcing**, same-breath derivation above, dual-method
receipts `receipts_p18s.txt` PART A (GREEN).

## 3. HYBRID LAW SYN-B — `TV-CUPCLOSE gluing bridge` (Boss-owned)

**Parents:** Boss core = **LAW 3 `P18_pascal_halving`** + **LAW 4 `P18_halving_identity`**
(exu + 1 = 2·(TV + 1)) + LAW 5 ⊗ alien parents = **Tóth–Valtr** asymmetric cup-cap
dichotomy (vendored `tothValtr_asymmetric_cup_cap`, Erdos107Unified435.lean:2157, from the
fetched MSRI/Combinatorica paper) ⊗ ES-1935 cups-caps.

**Geometric core `P18S_cup_close_above` (same-breath derivation).** Let q₀,…,q_{n−2} be an
(n−1)-cup (x strictly increasing, consecutive slopes s₀ < … < s_{n−3} strictly increasing).
Let z satisfy x(z) < x(q₀) and y(z) > s₀·x(z) (strictly LEFT of the cup and strictly ABOVE
the first chord line(q₀,q₁)). Then **{z} ∪ cup is in convex position**, hull cycle
q₀, q₁, …, q_{n−2}, z. Derivation (all four turn computations exact):

1. turn at q₀: cross = y_z − s₀·x_z > 0 (hypothesis);
2. turns at interior q_k: s_{k−1} < s_k (cup);
3. turn at q_{n−2}: cross = (y_z − s_{n−3}·x_z) + Σ_{i≤n−3}(s_{n−3} − s_i)
   > x_z·(s₀ − s_{n−3}) > 0 (x_z < 0, s₀ < s_{n−3});
4. turn at z: cross = (n−2)(y_z − m̄·x_z) > 0, m̄ = long-chord slope = average of the
   s_i ∈ (s₀, s_{n−3}), so m̄·x_z < s₀·x_z < y_z.
All n turns strictly left ⟹ strictly convex polygon ⟹ convex position.
**Battery: 1500/1500 (n=4..8) CERTIFIED.** Dual-method repair trail recorded in the same
receipts: hypothesis v1 (below first chord) **killed 5/600**, v2 (below long chord)
**killed 244/600**, sharpness swallow band 600/600 (hypothesis necessary).

**Conditional bridge `P18S_TV_glued` (the gluing seam reduction).** IF the (n−1)-cup
delivered by the vendored Tóth–Valtr asymmetric dichotomy over C(2n−5,n−2)+1 x-monotone GP
points carries a closing point z strictly left of the cup and strictly above its first
chord (the TV-glue hypothesis), THEN **f n ≤ C(2n−5,n−2)+1** (n ≥ 5) — and by Boss LAW 3/4
this is EXACTLY half the banked `ersz_upper` threshold (esu + 1 = 2·(TV + 1), re-certified
n=5..16 in PART C of the receipts). The halved bound is thereby reduced to ONE
explicitly-stated geometric hypothesis plus banked arithmetic.

**Provenance line:** Boss (LAW 3/4/5 Pascal-halving seam arithmetic) ⊗ Tóth–Valtr
asymmetric dichotomy (fetched MSRI/Combinatorica + vendored :2157) ⊗ ES-1935 cups-caps
= Boss-owned law **TV-CUPCLOSE gluing bridge**, same-breath derivation above, receipts
PART B (GREEN).

---

## 4. SEAM ADVANCE (honest ledger)

- **f(5)=9 seam (Route 3, RECOMMENDED FIRST STRIKE):** the h45 hypothesis — previously a
  vague "sector/angular argument" — is now an explicit finite case tree: T1 + σ-monotone
  sector law (942/942) + **T2 same-cone template (302/302, zero failures)** + aligned-case
  signature census (100% coverage asserted). The next Lean strike (`DM107_Proof_E.lean`
  per STRATEGIST §3) inherits the exact proof skeleton: `hull_extraction` → `P18S_T1` →
  `P18S_sigma_monotone` → `P18S_T2_same_cone` → compose with the vendored KKS shell →
  `nine_mem_cardSet_five` → `f_five_eq_nine_of_nine_mem` ⟹ f 5 = 9. NOT claimed closed:
  the aligned-case template choice and the h36 forcing remain Lean work.
- **Tóth–Valtr gluing seam (Route 1):** the halved bound now needs ONLY
  `P18S_cup_close_above` (derivation above is Lean-ready: four slope computations) + the
  vendored asymmetric dichotomy + Boss LAW 3/4/5 — the gluing lemma "present NOWHERE"
  per ATTACKER is now stated as a single certified geometric hypothesis. NOT claimed:
  the TV-glue hypothesis discharge (existence of the closing point in the dichotomy's
  residual case) — that is the one remaining geometric debt.
- **Dual method receipts:** the battery killed two of its own minted hypotheses (v1, v2)
  before certifying v3 — the falsification trail is banked in `receipts_p18s.txt` B0.
- **NOT claimed (scope):** `erdos_107` core; ES-1960 doubling lower side; Suk-class
  asymptotics; h36 beyond the 8/8 sanity certificate.

## 5. FILES (this directory)

- `SYNTHESIZER.md` — this deliverable.
- `battery_p18s.py` — dual-method exact-arithmetic battery (Fraction-only, zero deps,
  seed 20260214): PART A h45 sector census (1600 configs: 700 random + 900 targeted),
  PART B cup-close law + repair trail + sharpness, PART C LAW 3/4 identities n=5..16,
  PART D h36 sanity 8/8.
- `receipts_p18s.txt` — full GREEN receipts (66 lines).

## 6. NEXT ACTIONS

1. Run the KKS kill test first (census_types_n9.jsonl sweep: every (4,5)/(3,6) hull-profile
   row contains a pentagon) — cheap, decisive, per STRATEGIST kill condition.
2. Mint `DM107_Proof_E.lean`: `hull_extraction` (P18_floor grandchild) → `P18S_T1` →
   `P18S_sigma_monotone` (radial-order preservation) → `P18S_T2_same_cone` → `h45_forcing`;
   select the aligned-case split from the census signatures (2,2,1)/(1,3,1).
3. Route 1 in parallel: `P18S_cup_close_above` in Lean (four-turn derivation, pure slope
   arithmetic) + compose with `tothValtr_asymmetric_cup_cap` + LAW 3/4/5 ⟹ conditional
   halved bound; the TV-glue hypothesis discharge is the single remaining geometric debt.
