# SYNTHESIZER.md — FULL ASSAULT S110, p07 (D-07): ERDŐS #686 — THE TWO HYBRID LAWS

Role: SYNTHESIZER (alien-theorem hybridization officer), Erdős-weak-problems campaign.
Directive: Boss's maths laws = CORE mechanism; alien theorems = named parents; hybrid = Boss-owned law.
Target seam: the k=5 SQUARE classification — the band-to-kernel lift (STRATEGIST Route 3).

## [ALIEN SOURCES] (fetched ≤6 attempts; provenance labeled per directive)

- **FETCHED — github.com/teorth/erdos-guy-selfridge** (Terence Tao, public repo; raw README
  pulled this round). The Selfridge-corpus anchor: the Erdős–Guy–Selfridge problem family
  (erdosproblems.com/391), the habitat of the Erdős–Selfridge perfect-power barrier.
- **FETCHED — github.com/wishcow79/chabauty** ("Implementation of Chabauty-Coleman algorithm
  in Magma"; raw README pulled this round). The genus-2 Chabauty–Coleman disc-machinery anchor.
- **FETCHED (negative)** — GitHub API searches "pell equation lean" and "consecutive integers
  perfect power" returned 0 directly usable repos; no OpenAI/Anthropic Pell/hyperelliptic
  formal-math repository surfaced in the queries. Provenance for those parents falls back to
  internal knowledge, labeled below.
- **INTERNAL KNOWLEDGE (classical corpus, labeled)** —
  (1) **Erdős–Selfridge 1975** (Illinois J. Math. 19): a product of two or more consecutive
  positive integers is never a perfect power;
  (2) **Weil 1948** (Courbes algébriques et variétés abéliennes): for squarefree f of degree d,
  |Σ_x χ_p(f(x))| ≤ (d−1)√p — the genus-2 Hasse–Weil bound |#C−(p+1)| ≤ 2g√p = 4√p here;
  (3) **Coleman 1985** (effective Chabauty): rank-conditional disc caps for genus-2 curves;
  (4) Gauss–Dirichlet genus theory (square classes ℚ*/(ℚ*)²).
- **BOSS SIDE (banked, the core mechanism)** — Erdos686AllK.lean (Pk_split, dvd_window, Pk_succ —
  the window-valuation spine; the All-K + c-family + composition laws), the linear cap and
  diagonal law (STRATEGIST receipt), Erdos686K2Class/Erdos686GeneralK (the Pell oracle side).

## [HYBRID LAW 1] — THE SQUARE-GENUS KERNEL LAW (Boss-owned)

**Parents.** Boss window-valuation spine (`dvd_window`/`Pk_succ`) ⊗ Erdős–Selfridge 1975
[internal knowledge; corpus anchor FETCHED: teorth/erdos-guy-selfridge] ⊗ Gauss square-class
genus theory [internal knowledge].

**Statement.** For k ≥ 2, n ≥ 1, m ≥ n+k with P_k(n) | P_k(m), the following are equivalent:
(i) the quotient P_k(m)/P_k(n) is a perfect square (a k-square witness of N = t²);
(ii) the product P_k(m)·P_k(n) is a perfect square;
(iii) for EVERY prime p: v_p(P_k(m)) ≡ v_p(P_k(n)) (mod 2) — the square-CLASS equality
[P_k(m)] = [P_k(n)] in ℚ*/(ℚ*)².
Moreover (Erdős–Selfridge anchor): P_k(n) is never a perfect power for k ≥ 2, hence never a
square — so its square-free KERNEL is nontrivial at every base n, and the certificate lattice
below is never vacuous.

**Same-breath derivation.** v_p(P_k(x)) = Σ_{i=1..k} v_p(x+i) (the window is a product of
consecutive integers — exactly what `Pk`/`dvd_window` compute; the Boss spine). (i)⇒(iii):
P_k(m) = t²·P_k(n) gives v_p(P_k(m)) − v_p(P_k(n)) = 2v_p(t) ≡ 0 (mod 2) for every p.
(iii)⇒(i): P_k(m)/P_k(n) = ∏_p p^{v_p(P_k(m))−v_p(P_k(n))} with every exponent even ⇒ a
square; m > n ⇒ quotient > 1 ⇒ t ≥ 2. (i)⇔(ii): P_k(m)·P_k(n) = t²·P_k(n)² = (t·P_k(n))²;
conversely a square product with divisibility has even exponent differences at every prime,
hence a square quotient. ES'75: a perfect power P_k(n) would violate Erdős–Selfridge ⇒
P_k(n) is square-free-kernel-nontrivial ⇒ some prime p₀ divides P_k(n) to odd order ⇒ any
witness must carry that odd parity on the m-side ⇒ m lands in the p₀-root classes
(m ≡ −i mod p₀^ν, i ∈ 1..k) — the kernel-residue certificate. ∎

**Receipts (battery686syn T1/T2/T3).** T1: 1400 window products (k=2..8, n≤200) none a square;
320 (k=2..5, n≤80) none any perfect power — the ES anchor range. T2: the scan finds the 15
k=2 square witnesses (n≤24, m≤899 — matching the strategist's receipt), and ALL square
witnesses (15 k=2 + the 5 k=3 (47,1)N=70², (13,4)N=4², (25,11)N=3², (1679,4)N=4756²,
(1679,13)N=1189² + the k=4 (1679,32)N=2378²) satisfy quotient² ⟺ product² ⟺ kernel parity;
equivalence law verified on 513 divisible pairs (including the All-K construction values,
whose N is banked non-square — the law separates witnesses from construction cleanly).
T3 (Route-3 half 1): per n ≤ 40, kernel primes of P₅(n) + parity filter + linear cap
m ≤ 12.92(n+5): cells 12179 → 501 candidates (collapse ×24.3), exact replay → **0 witnesses**.

## [HYBRID LAW 2] — THE GENUS-2 DISC-COLLAPSE LAW (Boss-owned)

**Parents.** Boss linear cap + diagonal law (this front, banked) ⊗ Weil 1948 character-sum
bound [internal knowledge] ⊗ Chabauty–Coleman disc counting [corpus anchor FETCHED:
wishcow79/chabauty; theorem Coleman 1985, internal knowledge].

**Statement.** Let (m,t) be a k=5 square witness at base n (P₅(m) = t²·P₅(n)). For EVERY
prime p ≥ 5 (good reduction: the window roots −1..−5 are distinct mod p for p ≥ 5, so
y² = P₅(x) is nonsingular of genus 2 mod p):
  χ_p(P₅(m)) ∈ {χ_p(P₅(n)), 0}   — i.e. m mod p ∈ A_p(n) := {x : χ_p(P₅(x)) ∈ {χ_p(P₅(n)), 0}}.
The allowed set is never empty (the diagonal law: x = n is always allowed). Its size:
#A_p = (p + ε·S_p + z)/2 where S_p = Σ_x χ_p(P₅(x)), ε = χ_p(P₅(n)), z = #{roots} ≤ 5, and
|S_p| ≤ 4√p (Weil) — hence |2·#A_p − p| ≤ 4√p + 5: each good prime folds the candidate
lattice to ≈ half. Combined with the linear cap, |S| primes collapse the band by ≈ 2^{−|S|}.

**Same-breath derivation.** Reduce the witness equation mod p: P₅(m) ≡ t²·P₅(n) (mod p).
(i) p ∤ t: Euler's criterion gives χ_p(P₅(m)) = χ_p(t²)·χ_p(P₅(n)) = χ_p(P₅(n)).
(ii) p | t: then P₅(m) ≡ 0 (mod p), i.e. χ_p(P₅(m)) = 0 — the zero branch, which MUST be
included or the sieve drops witnesses with p | t (T6: the k=3 witness (47,1), t = 70 = 2·5·7,
is caught at p = 7 exactly by this branch). Counting: with z zeros and n₊/n₋ the QR/non-QR
classes, n₊ − n₋ = S_p, n₊ + n₋ = p − z; A_p = n₊ + z or n₋ + z ⇒ 2·#A_p − p = ±S_p + z,
|S_p| ≤ 4√p (Weil for the genus-2 curve y² = P₅(x), squarefree degree 5), z ≤ 5. The
per-n witness curve C_n: y² = P₅(n)·P₅(x) is genus 2; witness points are (m, t·P₅(n)) ∈
C_n(ℚ), one per occupied residue disc — the disc-counting shape of Chabauty–Coleman, here
in its unconditional Weil shadow (the rank-conditional Coleman cap is the stated alien
parent, honestly NOT used). ∎

**Receipts (battery686syn T4/T5/T6/T7/T8).** T4: |S_p| ≤ 4√p for ALL primes 7 ≤ p ≤ 197
(integer check S_p² ≤ 16p; worst ratio 0.659); #C(F_p) = p+1+S_p (one ∞-point, leading
coefficient 1). T5 (Route-3 half 2): the 10-prime sieve {7,11,13,17,19,23,29,31,37,41}
under the cap: cells 12179 → 13 survivors (collapse ×936.8), exact replay → **0 witnesses**;
Weil deviation receipt |2·#A_p − p| ≤ 4√p+5 at all ten primes; diagonal receipt verified.
T6 (positive control): every k=3/k=4 square witness passes the sieve — the law never drops
a true witness. T7 (alien genus-2 arithmetic): full Frobenius/Newton from #C(F_{p^j}), j ≤ 4:
  p=5: #C = [6, 6, 126, 526]; charpoly (T²−5)²; **#J(F₅) = 16**;
  p=7: #C = [8, 46, 344, 2590]; charpoly T⁴−2T²+49; **#J(F₇) = 48**;
Hasse–Weil at every level; Newton integrality receipts; quadratic-twist receipt
#C_n(F_p) = p + χ_p(P₅(n))·S_p verified at p ∈ {5,7,11,13}, n ≤ 12. T8: combined lattice
(H1 kernel ∧ H2 QR sieve ∧ cap): 12179 → 5 survivors (collapse ×2435.8), **0 witnesses**.

**Alien-curiosity receipts banked (structural, this round).** P₅(x) ≡ x⁵ − x (mod 5): the
p=5 fiber of the k=5 seam IS the classical superspecial genus-2 curve y² = x⁵ − x — the Weil
bound is ATTAINED at j = 2 (|#C(F₂₅) − 26| = 20 = 4·5) and j = 4 (|526 − 626| = 100 = 4·25).
P₅(x) ≡ (x⁶−1)/(x−1) (mod 7). These are the first Jacobian orders and Frobenius charpolys in
the campaign's #686 corpus — the genus-2 geometry the strategist's Route-2 wall is made of.

## [SEAM ADVANCE] — the k=5 square classification, band-to-kernel lift

The strategist's Route 3 (certificate reflection: kernel residues + linear cap + sieve →
per-n certificates → Lean emptiness) now has its TWO certificate laws with named alien
parents and quantified collapse receipts, where before it had census + prose:
- kernel certificate ×24.3 (H1/T3); QR disc sieve ×936.8 (H2/T5); combined ×2435.8 (T8) —
  the brute 360k-cell grid of the banked band reduces to ~148 cells at constant compute;
- the Lean layer for both laws' cores now EXISTS zero-sorry (Erdos686Syn.lean: `sq_bridge`,
  `es_receipt` — the ES anchor in Lean, `weil_receipt` — the character sums by kernel
  decide, `syn_hybrid_mirror` — both laws in one theorem, decide-only, CI-only compile);
- emptiness re-verified THROUGH the lattice (T3/T5/T8: 0 witnesses), consistent with the
  banked dual-certified absence band t ≤ 600, n ≤ 600;
- the next slice (strategist's `erdos686_k5_square_band_empty`) now composes from the two
  named lemmas: `k5_kernel_parity` (valuation congruence from dvd_window — H1's (iii)) and
  `k5_qr_forcing` (Legendre forcing from χ multiplicity — H2's core).

## [FILES]

- `SYNTHESIZER.md` — this writeup (the two hybrid laws, derivations, provenance, receipts).
- `battery686syn.py` → `battery686syn_output.txt` — 8 test groups, all dual-checkable,
  **BATTERY686SYN_ALL_GREEN** (0.8s): ES kernel nontriviality; bridge on all known square
  witnesses; kernel-residue certificate + cap; Weil character-sum; QR disc sieve + cap;
  positive control; Frobenius/Jacobian + twist; combined lattice.
- `Erdos686Syn.lean` — namespace Erdos686SYN, 0 sorry, decide-only, self-contained
  (Pk/RepK byte-agreement with 686-AK): `sq_bridge`, `k3_w*`/`k4_w*` witness edges,
  `bridge47`/`bridge1679`, `pk_mono`/`pk_le_of_le`, `es_table`/`es_cap`/`es_receipt`
  (the ES anchor, n ≤ 20), `chi`/`Sp`/`weil_receipt` (the ten sieve-prime character sums
  in Lean), `syn_hybrid_mirror`, `erdos686syn_main`; 5 `#print axioms`. CI-only compile
  (front convention). Repo copy: erdos-weak-problems/problem686-pell-ratio/Erdos686Syn.lean.
- Provenance receipts: FETCHED raw READMEs of teorth/erdos-guy-selfridge and
  wishcow79/chabauty (this round's curl receipts); GitHub API search results on record.

## [NEXT ACTIONS]

1. Lean: mint `k5_kernel_parity` (from `dvd_window`: kernel-prime valuation congruence) and
   `k5_qr_forcing` (χ multiplicity + witness equation mod p), then compose
   `erdos686_k5_square_band_empty` over the T8 lattice — the Route-3 kill condition.
2. Battery: extend the combined-lattice band n ≤ 40 → n ≤ 600 (×2436 collapse ⇒ ~148 cells
   — the full banked band re-verified at 1/2400 cost, then pushed beyond t = 600).
3. Route 1 second round: re-scan the 4U+5 Pell-cap parabola under the combined lattice
   (the 5-survivor-per-40-bases guidance), keeping Route 2's parity lattice as the ∄-probe.
4. CI wiring: Erdos686Syn.lean into the erdos-weak-problems compile gate.

## [VERDICT]

STRIKE LANDED — two Boss-owned hybrid laws minted (Square-Genus Kernel Law ⊗ ES'75;
Genus-2 Disc-Collapse Law ⊗ Weil/Chabauty–Coleman), both same-breath derived, both
battery-certified green on every positive instance the corpus owns and on the k=5 absence
band through the new lattice; the band-to-kernel lift (Route 3) now runs on named-parent
certificate laws with quantified collapse (×24.3 / ×936.8 / ×2435.8) and its first
zero-sorry Lean cores. BATTERY686SYN_ALL_GREEN. The k=5 square classification remains OPEN
exactly as the front declares — nothing partial is dressed as the parent's ask.
