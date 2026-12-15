# SYNTHESIZER — D-13 — ERDŐS #282 — FULL-ASSAULT-S110 — ALIEN-THEOREM HYBRIDIZATION

Cold-frame inputs: ATTACKER.md (13-theorem layer, L1–L10), STRATEGIST.md (3 routes;
recommended first strike = Route 1 radical ledger), TerminationLayer282.lean
(Erdos282S110), Kernel 28 bank. Mission: Boss law (ratchet family / radical ledger /
three-phase structure) ⊗ alien theorem = Boss-owned hybrid, same-breath derivation,
provenance per law.

## 1. ALIEN SOURCES (provenance — honest)

Six live fetch attempts, all dead: Mathlib raw `EgyptianFraction(s).lean` ×3 (404),
GitHub API ×2 (rate-limited), arxiv API "odd greedy + Egyptian fraction" (empty),
openai/prim raw README (404). NOTHING external was retrieved — no alien code or
theorem text entered this file. Fallback = internal knowledge, every item LABELED:

- **TAKENOUCHI (1921)** — every rational admits a finite Egyptian expansion with all
  denominators odd (classical; Tôhoku Math. J. tradition). [INTERNAL KNOWLEDGE —
  citation not re-verified live; the hybrids only use the EXISTENCE shell, which also
  has a trivial witness (p copies of 1/q), so no unverified dependency is load-bearing.]
- **SYLVESTER (1880)** — classical greedy termination via telescoping
  remainder/product; banked in Arsenal E243 as `sylv_telescope` / `sylv_greedy_identity`
  (per STRATEGIST.md route 3). [INTERNAL KNOWLEDGE + Arsenal-internal bank.]
- **BLEICHER–GRAHAM (1976)**, *Computer algorithms for Egyptian fractions* — context
  only, not a parent. [INTERNAL KNOWLEDGE, unverified live.]
- **SABER–ZOTTL** (odd-greedy literature) — could NOT be verified live (arxiv empty);
  treated as unverified, zero dependency placed on it.
- **openai/prim, Claude/Anthropic formal-math repos** — fetch FAILED (404/empty);
  no Lean from them used; only idioms already banked in TerminationLayer282.lean.

## 2. HYBRID LAW H1 — **PIN LAW** (Boss greedy-step engine ⊗ Takenouchi 1921)

**Statement.** Let r = p/q (q odd) have ANY finite odd expansion r = Σ_{i<t} 1/m_i
(multiset, any order; existence = Takenouchi — alien parent; trivial witness: p copies
of 1/q). Let (n_k) be the odd greedy selector stream. Then:
- (i) **matched-prefix dominance**: if n_i = m_i for all i < k, then n_k ≤ m_k;
- (ii) **dichotomy**: the run either FULL-MATCHES the expansion (then it is dead with
  exactly t selectors — r_t = 0, L10) or strictly **DEVIATES BELOW**: the first
  difference j ≤ t satisfies n_j < m_j;
- (iii) it NEVER deviates above and NEVER dies mid-match.

**Same-breath derivation.** Matched prefix ⟹ r_k = r_0 − Σ_{i<k} 1/n_i =
Σ_{i≥k} 1/m_i ≥ 1/m_k (all terms positive), so odd m_k is a cover candidate, hence the
least candidate obeys n_k ≤ m_k; equality through k = t forces r_t = 0 (dead, L10);
dying at k < t with matched prefix forces 0 = r_k = Σ_{i≥k} 1/m_i > 0 — impossible.
QED — elementary, same difficulty class as banked L8.

**Lean-ready engine (namespace Erdos282S110, one line):**
`theorem pin_step (p q m : ℕ) (hp : 0 < p) (hm : m % 2 = 1) (hc : q ≤ p * m) :
leastOdd p q hp ≤ m := Nat.find_le (exists_odd_mul p q hp) ⟨hm, hc⟩`
(the full law = this engine + list-induction over ms; known Nat.find seam applies).

**Provenance:** BOSS CORE = greedy cover/minimality + L10 (TerminationLayer282.lean)
⊗ ALIEN = Takenouchi 1921 (finite odd expansion existence). BOSS-OWNED NAME: PIN LAW.

## 3. HYBRID LAW H2 — **PHANTOM PARITY LEDGER LAW** (Boss L2/L8/L9/L3 ⊗ Sylvester/E243 telescope)

**Statement.** For any odd greedy run from p₀/q₀ (q₀ odd) with pre-step states
(p_j, q_j, n_j), define L_j = lcm(n₀,…,n_{j−1}) (odd; L₀ = 1) and
A_j = Σ_{k<j} L_j/n_k (each term an odd integer). Then for EVERY j ≥ 0:
- (i) **EXACT LEDGER IDENTITY**: p₀·L_j − q₀·A_j = p_j·G_j, with
  G_j = q₀·L_j/q_j an ODD integer — the global closure of the per-step radical ledger;
- (ii) **PARTIAL-SUM PARITY**: A_j ≡ j (mod 2) — the lcm-normalized partial-sum
  numerator counts the terms mod 2;
- (iii) **GLOBAL PARITY**: p_j ≡ p₀ + j (mod 2) — L2's flip pinned to absolute step
  index (a re-derivation of L2∘iteration through the telescope machinery);
- (iv) **PHANTOM COLLISION SURFACE**: an infinite ≥5-tail (phantom stream) must satisfy
  (i)–(ii) at EVERY j with L_j growing DOUBLY-EXPONENTIALLY (L3 ratchet) while
  v₂(p₀L_j − q₀A_j) = v₂(p_j) < j + log₂ p₀ grows at most LINEARLY (L1 compounding
  p' < 2p). Kill surface: prove that any ratchet-consistent infinite odd stream forces
  v₂(p₀L_j − q₀A_j) superlinear — then no phantom exists, the tail is finite, Stein
  closes. (Not yet a contradiction — the surface is minted, the kill is the next
  assault.)

**Same-breath derivation.** r_j = r₀ − Σ_{k<j} 1/n_k exactly (iterated L9 step
identity); over the common odd denominator q₀L_j (L8 ⟹ every factor odd):
r_j = (p₀L_j − q₀A_j)/(q₀L_j); p_j/q_j is its reduced form, so
p₀L_j − q₀A_j = p_j·G_j with G_j = q₀L_j/q_j odd (oddness = the global shadow of the
radical ledger law: every reduction prime divides gcd(n,q), all odd). Mod 2, with
L_j, q₀, G_j odd: p_j ≡ p₀L_j − q₀A_j ≡ p₀ − A_j; each L_j/n_k odd ⟹ A_j ≡ j (mod 2)
⟹ p_j ≡ p₀ + j. QED.

**Provenance:** BOSS CORE = L9 + L8 + L2 + L3 (TerminationLayer282.lean) ⊗ ALIEN =
Sylvester 1880 telescope structure (E243 `sylv_telescope`, phantom-stream route 3).
BOSS-OWNED NAME: PHANTOM PARITY LEDGER LAW.

## 4. SEAM ADVANCE (odd ≥5-tail finiteness)

- **Route 1 (radical ledger):** H2(i) IS the ledger's global closure — the accumulated
  reduction is exactly G_j = q₀L_j/q_j, provably odd, i.e. the per-step radical ledger
  composes across the whole run (the Route-1 bank "lands" as a global identity).
- **Route 3 (phantom stream):** H2(iv) is the exact 2-adic/parity ledger STRATEGIST
  demanded: phantom ⟹ exact identity family with linear 2-adic ceiling against a
  doubly-exponential lcm ledger. Census: max(v₂(p_j) − j) = 5 — the ceiling is real,
  the surface is non-vacuous.
- **Route 2 (two-sided ratchet):** H2(i) with lcm (not full product) quantifies exactly
  how much reduction collapses the selector stream — direct input to the closed 2-D
  recurrence.
- **H1 (new lever):** termination ⟺ the deviation chase against finite odd expansions
  is finite — converts Stein's question into expansion-length ascent vs. the pin.

**Next actions:** (a) Lean-mint `pin_step` + `phantom_ledger_identity` into
TerminationLayer282.lean (same class as L8; known Nat.find/omega seams); (b) v₂
divergence hunt on ratchet-consistent infinite odd streams (H2 kill battery);
(c) H1 kill battery: remainder families whose every finite odd expansion is long.

## 5. BATTERY + RECEIPTS

`synth282_S110.py` — 420-pair census band (q odd 3..41, all 1 ≤ p < q, reduced at
entry), independent odd-greedy reimplementation. Echoes ATTACKER exactly: 420 runs,
1756 steps, deepest 12 steps at 38/39 (byte-consistent with receipts282_S110.txt).
- **H2:** 1756/1756 steps exact-identity-verified; A_j ≡ j (mod 2), global parity
  p_j ≡ p₀+j, G_j odd — all asserted, **0 anomalies**; max(v₂(p_j) − j) = 5.
- **H1:** 1003 expansions tested — trivial 420, self 420, DFS-found non-greedy 77,
  first-selector-forced-different 86 (every expansion independently re-summed to p/q);
  461 FULL-MATCH (run length == t verified), 542 DEVIATE-BELOW (all strict),
  **0 DEVIATE-ABOVE, 0 died-mid-match**.
Receipts: `synth_receipts282_S110.txt`. Max reduced final denominator 210 digits.

**HONEST SCOPE:** no local Lean compile (CI-bound, campaign law); parent termination
(Stein) remains OPEN — not claimed. No external code/theorem text retrieved; all alien
parents are internal-knowledge-labeled.

## [FILES]
- SYNTHESIZER.md (this file).
- synth282_S110.py — hybrid-law battery (H1 + H2).
- synth_receipts282_S110.txt — receipts (0 anomalies).
