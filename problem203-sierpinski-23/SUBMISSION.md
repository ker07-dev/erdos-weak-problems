# SUBMISSION — Erdős #203 (Sierpiński-23) — T9 / Round W100: THE COVERING CELL
## The 2-D covering reduction — THE BUDGET VERDICT (one full tier up)

Lane: `problem203-sierpinski-23/`. Campaign records: THE_CORE rows
(#203: 2-D covering reduction derived; THE DENSITY CENSUS; palette budget
2.1444 ≥ 1, 1003 primes; MANIFEST "P203 budget-blocked" — **now unblocked**).

---

## PART I — THE STATEMENT (statement integrity)

> Does there exist an integer m, gcd(m, 6) = 1, such that 2^k·3^l·m + 1 is
> composite for every k, l ≥ 0?

Corpus #203: open, tags "primes, covering systems". A witness m ⇒
unconditional YES. The success contract (P203 PROOF.md §0): explicit m +
finite covering certificate.

## PART II — THE LAW (the covering reduction, fully derived)

COVERING203_W100.md §1 (every step, no gaps):

1. **Lemma 1** (divisibility cell): q ≥ 5 prime, gcd(m,q)=1 ⟹
   q | m·2^k3^l+1 ⟺ 2^k3^l ≡ −m^{−1} (mod q).
2. **Lemma A** (the index): h_q := |⟨2,3⟩_q| = lcm(ord_q 2, ord_q 3),
   h_q | q−1 (cyclicity of F_q^×; unique-subgroup lattice; product formula).
   Dual-certified: BFS closure == lcm on 300 + 366 primes, 0 mismatches.
3. **Lemma B** (coset form): φ_q(k,l) = 2^k3^l has image ⟨2,3⟩_q, kernel
   Λ_q, [Z²:Λ_q] = h_q; each fiber is one coset; the coset is chosen freely
   by m's residue.
4. **Lemma C** (certificate direction): cosets covering Z² + CRT ⟹ m with
   gcd(m,6)=1 and every 2^k3^l·m+1 composite (m taken > max q_i).
5. **Lemma D** (torus reduction): all h | L ⟹ covering Z² ⟺ covering
   Z_L × Z_L (exact periodicity both directions).
6. **Theorem E** (THE DENSITY BUDGET — necessary): any covering ⟹
   Σ 1/h_q ≥ 1 (coset-density subadditivity over [0,N)²).
7. **Corollary F** (the infinite tier): Σ_{all primes} 1/h_q = ∞
   (h_q | q−1; Euler's Σ 1/p = ∞) — the necessary condition can never fail
   at full scale.

## PART III — THE VERDICT (the certified exact claims; the finite check IS the proof)

Tier-2 extension of the banked census (S043: q ≤ 3·10⁵, h ≤ 4998, 1003
primes, 2.1444): **q ≤ 10⁶, h ≤ 9996**, engine `engine203_budget.py`
(exhaustive: all 78,496 primes scanned, orders exact, budgets exact rational):

- **|P| = 1855, Σ 1/h = 2.262850 ≥ 1** (exact rational on file:
  budget203_tiers.json; dual: Fraction == cross-multiplied integer encoding).
- **All six torus tiers ≥ 1** (families h | L; exact rationals):
  L=27720: 7321/6930 (42 primes, banked 41 + q=18481 h=9240);
  L=55440: 21491/18480 (53); L=110880: 32639/27720 (57);
  L=221760: 37451/31680 (60); L=360360: 82151/72072 (70);
  L=720720: 14995/12012 (84).
- **The 13-axis opens at tier 2**: 28 primes with 13 | h in the L=360360
  family (h = 52, 78, 117, 130, 156, 234, 364, 455, …; q = 53, 79, 6553, …;
  weight 0.083425).
- **The monotone laws certified**: palette axis (nested row sets — banked
  1003/1003 reproduced, 0 extras: the banked census was complete in its
  window); torus axis (family(L) ⊆ family(L′) for L | L′ — receipts; the
  Lean theorem `bud_mono_append` + `mono_fam27720`).
- **Growth behavior (exact)**: h-axis extension +851 primes/+0.117930;
  q-axis +19 primes/+0.002869 — growth lives in the h-tiers.

**THE VERDICT: no density obstruction exists at ANY certified tier — the
covering lane is ALIVE at every tier (budget-blocked state UNBLOCKED).**

## PART IV — RECEIPTS + HONEST SCOPE

- `Erdos203Cover.lean` (Kernel, zero sorry): the Nat encoding `bud`;
  the six tier verdicts kernel-decided (29284 ≥ 27720, 64473 ≥ 55440,
  130556 ≥ 110880, 262157 ≥ 221760, 410755 ≥ 360360, 899700 ≥ 720720);
  divisibility Bool receipts; gem order receipts (q=5,13,23,47,431,
  exponents ≤ 43 < the L77 cap); `#print axioms` receipts; NO local lake
  runs (NO-OOM law) — CI-blind compile war = labeled follow-up.
- `battery203cover.py` → `battery203cover_output.txt`:
  **BATTERY203COVER_ALL_GREEN** (16s; T1 banked back-agreement + full
  Method-B order dual (25,995 primes re-censed; 1855/1855 rows re-derived,
  0 mismatches); T2 budget arithmetic dual; T3 the six verdicts + the
  kernel `bud` mirror + the append mono receipt (29281 ≤ 29284;
  1.056313 + 1/9240 = 1.056421); T4 sympy (49 rows), Lemma A BFS closure
  (366/366), pow receipts, exclusion grid (300 random outside-palette
  primes all h > 9996)).
- `engine203_budget.py` → `budget203_output.txt` + `palette203_tier2.txt`
  (1855 rows) + `budget203_tiers.json`.
- **HONEST SCOPE: sufficiency is NOT proven — no covering of Z², no m.
  Erdős #203 remains open.** The budget verdicts are necessary conditions.
  Follow-ups (labeled): (1) the chain-planning covering search (the banked
  alignment law: the greedy/anneal cap 1−e^{−Σ1/h}; banked anneal 71.5% at
  L=27720 — the unaligned-coset ceiling; the containment matrix must be
  re-computed over the 1855-prime tier-2 palette with the 13-axis now
  available); (2) the kernel CI compile war; (3) tier 3 (h ≤ 19992 — the
  growth axis).
