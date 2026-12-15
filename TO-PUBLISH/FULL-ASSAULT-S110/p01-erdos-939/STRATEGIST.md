# STRATEGIST.md — FULL ASSAULT S110, Task C-01 — Erdős #939 ROUTE MAP

ROLE: STRATEGIST (cold-frame route architect). Target: pairwise-coprime r-powerful sum triples.
Inputs read: ATTACKER.md + DOUBTER.md (this dir), `Erdos939SqW.lean` (this dir, zero-sorry collar
layer), problem939-rpowerful spine (`Erdos939.lean`, `Erdos939R4.lean`, `tail.lean`), LAX
lane-939-algebraic bank (COLLAR LAW, BIRATIONAL LAW, Lutz–Nagell P₀ infinitude, DIMENSION LAW,
band census 1e19), Arsenal (`CardinalWorldsV2.lean`, `ErdosTernary2/Basic.lean`, MonolithGate
`ErdosTernary2.lean`).

---

## 1. THE ACTUAL TRUTH

The coprime front stands because the only engine that mints infinitely many r-powerful sum
triples — the non-torsion walk on E_D — is additive, while coprimality is decided by the
multiplicative adic collar rad(D) ∤ Xₙ: every banked law (collar stack SQW-L1..L5, infection,
coprime kill) is a NECESSITY on the collar side, and no law pins Xₙ's rad(D)-residue for all n,
so neither "coprime infinitude" nor "no coprime triples exist" owns a mechanism today.

---

## 2. THREE INCOMPATIBLE ATTACK ROUTES

### ROUTE 1 — FERMAT-QUARTIC DESCENT NO-GO (multiplicative factorization; aims to KILL r=4 coprime)

(a) **Mechanism:** classical infinite descent transplanted onto the named seam `x⁴ + D·z⁴ = t⁴`:
the 2-adic collar (z even) plus coprimality splits `t⁴ − x⁴ = (t²−x²)(t²+x²)` into two
near-coprime factors that each carry 4-powerful weight, spawning a strictly smaller solution of
the same shape — minimality contradiction ⟹ every square-w row is infected ⟹ zero
pairwise-coprime r=4 triples, resolving #939(r=4) negatively.

(b) **Routes through:** `Erdos939SqW.lean` — `sqw_square_seam` / `sqw_square_converse` (both
directions), `sqw_collar2adic`, `sqw_collar13`, `sqw_collar5a/5b/3/17`, `sqw_infect_t4`,
`sqw_coprime_kill`, `board939_sqw`, `pow_residue_lift`; `Erdos939.lean` spine —
`mod16_obstruction`, `rpow_prime_div`; banked DIMENSION LAW + Erdos939Band five-lane certified
row generators (243/729/3125/3888/23328) as descent's closed world.

(c) **First concrete lemma:** `sqw_descent_step` — `x⁴ + D·z⁴ = t⁴ ∧ gcd(x, rad D) = 1 ∧ D
4-powerful ⟹ ∃ (x', z', t') same shape with t' < t` (factorization algebra over the SqW collar
stack, Boss sieve-composition idiom).

(d) **Kill condition:** a minimal survivor — any coprime-candidate seam row beyond (5,2,15) at
t > 300 (extend battery sweep [C]) breaks descent by example; and if the step closes only on
4th-power-scaled D, the no-go stays non-uniform over 4-powerful D and dies as a resolution of
#939(r=4).

### ROUTE 2 — ADIC COLLAR-PINNING ON THE WALK (residue-dynamical; proves coprime infinitude ON)

(a) **Mechanism:** pin the walk's residues instead of enumerating rows: the duplication P ↦ 2P
on E_D is a rational function of the x-coordinate; build its finite residue table mod
rad(D)^k (36 / 25 / 6), exhibit the forbidden classes (rad(D) ∣ X) as an invariant-avoided set,
lift the table to all dyadic iterates by `pow_residue_lift` induction — the sub-walk n = 2^s
never infects, and with the collar law's primitive column its triples are pairwise coprime for
all s ⟹ coprime INFINITUDE (dyadic subfamily), at r=3 (1944) and r=4 (3125) alike.

(b) **Routes through:** BIRATIONAL LAW — `sqw_map_oncurve`, `anchor3125_map`,
`anchor_lanes_nat` (`Erdos939SqW.lean`); Lutz–Nagell P₀ non-torsion infinitude + COLLAR LAW
(banked, LAX lane-939-algebraic `COMPLETE_PROOF_ALGEBRAIC.md`); `pow_residue_lift` + new minted
`dup_residue_lift`; `Arsenal/ErdosTernary2/Basic.lean` carry-position algebra (`carryAtPos R 1 =
R % 3`, `cascade_universal_mod9`) as the residue-cycle engine for the odd sub-walk extension.

(c) **First concrete lemma:** `dup_collar_1944 : ∀ s, 6 ∤ X(2^s · P₀)` (table mod 36, induction
on s); twin mint `dup_collar_3125 : ∀ s, 5 ∤ x(2^s · P)` on lane 3125 (table mod 25).

(d) **Kill condition:** the finite table itself — if the duplication map mod rad(D)^k admits a
preimage chain entering the forbidden class, the dyadic sub-walk infects, the lemma is false on
that lane, and the route collapses to per-lane census. Kill-check cost: one battery run, before
any Lean spend.

### ROUTE 3 — CARDINAL-WORLDS PACKET CONSTRUCTION (combinatorial digit-carry; bypasses the quartic)

(a) **Mechanism:** refuse the diagonal lane that the DIMENSION LAW killed (r ≥ 4 ⟹ genus ≥ 3 ⟹
Faltings-finite per parameter) and construct coprime r-powerful sums directly: the packet monoid
on (2,3,6)-worlds is closed under multiplication with an exact mixed-coordinate law, and the
ternary carry algebra pins exactly where a+b=c carries land — compose packets with disjoint
prime supports so the sum c inherits fresh 4th-power support; the construction never touches
`x⁴ + D·z⁴ = t⁴`, so Route 1's descent is blind to it and Route 2's walk is irrelevant to it.

(b) **Routes through:** `Arsenal/CardinalWorldsV2.lean` — `cardinal_worlds_v2_crown`,
`packetMul_assoc`, `packet_mixed_reconstruct`, `joined_prefix_succ` (5·6^K recurrence =
prime-support control on the sum); `Arsenal/ErdosTernary2/Basic.lean` — `cascade_universal`,
`noTernaryTwo`/`hasTernaryTwo` crown laws; `Erdos939R4.lean` — `divAll_row`, `rpow_prime_div`,
`census_r4_members` (membership freeze, once the kernel Euclid gap is minted).

(c) **First concrete lemma:** `packet_coprime_seed` — `∃ pairwise-coprime 4-powerful (a, b, c),
a + b = c`, built (not searched) by packet composition outside the 1e19 census box; then
`packet_coprime_infinitude` for the K-indexed family off `joined_prefix_succ`.

(d) **Kill condition:** a general off-diagonal infection law — "the sum of two coprime
r-powerful numbers never carries coprime r-powerful support" (Erdős–Selfridge-shaped no-go,
reachable by composing `sqw_infect_t4` with the rpow spine off the diagonal): once provable,
Route 3 dies outright and Route 1 is vindicated in stronger, uniform form.

---

## 3. THE RECOMMENDED FIRST STRIKE

**ROUTE 2 — adic collar-pinning.** Power: it settles the banked r=3 prize directly (coprime
infinitude of the 1944-family dyadic sub-walk — the exact open seam named in
STATUS_ALGEBRAIC.md: "6 ∤ Xₙ for all n") and transfers unchanged to r=4 lane 3125 (5-adic
table), the one front where #939 goes INFINITE without breaking the DIMENSION LAW. Cost: one
finite residue table + one induction, both inside the frozen spine idiom (sieve row lemma +
residue lift), zero unproved imports, and the kill-check is a single battery run BEFORE any Lean
investment. Route 1 is high-glory but its uniform descent is unsupported by the D-lane data
(D = 3125 = 5⁵ is 4th-power-free — the classical step stays open there); Route 3 needs the
membership Euclid mint before its first seed is even stateable in the kernel.

**EXACT NEXT ACTION (next wave):** extend `battery_s110_939sqw.py` with a dyadic sub-walk —
n = 2^s, s ≤ 12, on lane 1944 (assert 6 ∤ Xₙ, log X mod 36) and lane 3125 (assert 5 ∤ xₙ, log
x mod 25), valuation-aware duplication in the non-invertible rad(D)-zone, collar profile per
row; the run is the kill-check (a hit kills the route in minutes) and simultaneously hands the
residue table that the Lean lemma `dup_collar` (minted over `pow_residue_lift` on the
Erdos939SqW spine) freezes. Same round: mint `prime_e_div_pow4 : prime e = true → e ∣ x^4 →
e ∣ x` on the Erdos939R4 spine — the named kernel Euclid gap — closing the membership freeze
that all three routes' batteries consume regardless of outcome.
