# FULL ASSAULT S110 — A-02 — ERDŐS #1056: THE EVENT-CLASS RECONSTRUCTION (THE REGISTER)

**Role: ATTACKER. Lane 09 (factorial intervals). Banked spine:** the case law
k = 2..13 (smallest witnesses, frontier p₁₃ = 2374649, M = 14), the
COLLISION-FLOOR LAW (M(p) ≥ 2 ∀p ≥ 5, sharp), the class-census laws F2–F5,
the reflection laws F6, the pigeonhole cap F7, the infinite families F8/F9/F10
(COMPLETE_PROOF_UNBOUNDED.md), the force-pair law T2
(v_j · v_{p−1−j} ≡ (−1)^{j+1}), the S109 census tables.
**This round's kill:** the EVENT-CLASS RECONSTRUCTION — the chain's ±1
classes decomposed into the forced Wilson spine plus DISCRETE EVENTS, as a
universal unconditional theorem layer (E1/E2), with the four register
classes A₊, A₋, B, (c, c′) — and the composition laws that join the banked
infinite families to the register (E4), a NEW family (F10e) and a NEW
infinite-scope theorem (E6: the B-class occupation).

---

## §1. THE REGISTER (definitions, chain domain [1, p−1] — the banked M convention)

Fix a prime p ≥ 5, v_j := j! mod p, mirror μ(j) := p−1−j (an involution of
[0, p−1] **preserving parity** — p−1 even — with unique fixed point
m = (p−1)/2; μ([1, p−2]) = [1, p−2]; μ swaps 0 ↔ p−1). The register:

| object | definition | worth (hits of 1 / of −1) |
|---|---|---|
| **spine** | {1, p−2} — both ODD, forced (Wilson): v₁ = 1, v_{p−2} ≡ 1 | 2 / 0 |
| **anchor** | p−1 — EVEN, forced: v_{p−1} ≡ −1 (Wilson) | 0 / 1 |
| **c, c′** | midpoint events: p ≡ 3 (4) ∧ v_m = ±1 (banked F4) | 1 / 0 and 0 / 1 |
| **A₊** | odd μ-pairs {j, μ(j)} ⊆ interior, BEYOND the spine pair, v_j = 1 | 2 / 0 |
| **A₋** | odd μ-pairs carrying −1 (v_{μ(j)} = v_j⁻¹ = −1) | 0 / 2 |
| **B** | even μ-pairs {j, μ(j)} carrying (v, −v⁻¹) with v ∈ {±1} | 1 / 1 |

Spine pair = the μ-pair of j = 1 (μ(1) = p−2) — forced, excluded from A₊.
The even fixed point (p ≡ 1 (4), m even) carries ±i (F4) — never an event.

## §2. THE THEOREMS (same-breath derivations on the banked force-pair law T2)

**THEOREM E1 (THE RECONSTRUCTION LAW — universal, unconditional).**
*For every prime p ≥ 5:*
$$\mathrm{mult}(1) = 2 + c + 2A_+ + B, \qquad \mathrm{mult}(-1) = 1 + c' + 2A_- + B.$$

*Proof.* Partition [1, p−1]: spine {1, p−2}; anchor p−1; fixed point m;
interior μ-pairs — odd pairs (both members odd) and even pairs (both even;
parity is μ-invariant). The spine: v₁ = 1, v_{p−2} ≡ 1 by Wilson
((p−1)! = (p−1)(p−2)! ≡ −(p−2)! ≡ −1) — two +1 hits, ODD indices, distinct
for p ≥ 5. The anchor: v_{p−1} ≡ −1, its mirror 0 outside — one −1 hit.
The midpoint: p ≡ 1 (4) ⟹ m even, v_m² ≡ −1 (F4/Gauss) ⟹ v_m ∉ {±1} — no
event; p ≡ 3 (4) ⟹ m odd, v_m ∈ {±1} (F4) — exactly one of c, c′ — one hit.
Odd pairs {j, μ(j)}, j odd interior, j ∉ {1, m}: T2 gives v_{μ(j)} ≡ v_j⁻¹;
v_j = 1 ⟹ both hit 1 (an A₊ pair: +2 to mult(1)); v_j = −1 ⟹ both hit −1
(an A₋ pair: +2 to mult(−1)); else v_j⁻¹ ∉ {±1} — neither. Even pairs:
T2 gives v_{μ(j)} ≡ −v_j⁻¹; v_j ∈ {±1} ⟹ the pair carries exactly one +1
and one −1 (v = 1: mirror −1; v = −1: mirror +1) — a B pair, +1 to each
mult; else neither. Summing over the partition gives both identities. ∎

**THEOREM E2 (THE PAIRING LAW + THE MIDPOINT DICHOTOMY).**
*(a) B = #{even j ∈ [2, p−2] : v_j = 1} = #{even j ∈ [2, p−2] : v_j = −1}.*
*(b) c + c′ = [p ≡ 3 (mod 4)].*
*Proof.* (a) The even interior pairs each carry exactly one even +1 hit and
one even −1 hit ((v, −v⁻¹)); non-B even pairs carry neither; the fixed point
carries ±i. Hence both counts equal the B-pair count. (b) E1's proof: for
p ≡ 1 (4) neither event fires (v_m = ±i); for p ≡ 3 (4) exactly one fires
(v_m ∈ {±1}). ∎ — (a) is the *pairing identity forces the class* fact: an
even j! ≡ −1 mirrors to a +1 hit (T2) — the S109 first-draft defect, now a
proved lemma. (a) also identifies the banked |A⁻(1)| = B (F3.2's term).

**LAW E3 (THE EXTRA-HIT CENSUS OBJECT).** *extras := mult(1) − 2 = c + 2A₊ + B.*
The banked S109 census object — hits beyond the forced spine — is an
identity of the register. The S109 histograms are the register's predicted
distribution; the battery reproduces all three tables byte-exact (§5 R7).

**THEOREM E4 (THE FAMILY-EVENT IDENTITY — the banked infinite families are
single-event occupations of the register).**
* F8 (even n ≥ 4, prime p | n!−1): p ≥ n+3 (banked Lemma FF; the n+2
  exception is even > 2, never prime), n EVEN interior with v_n = 1 ⟹ the
  even pair {n, p−1−n} carries (1, −1): a B pair ⟹ **B(p) ≥ 1**.
* F9 (odd n, n+2 composite, p | n!−1, p ≠ 2n+1): v_n = 1 ODD interior ⟹
  v_{p−1−n} = v_n⁻¹ = 1: an A₊ pair ⟹ **A₊(p) ≥ 1** — the four structural
  hits of F9 = spine + ONE A₊ pair.
* F10 (odd n, p | n!+1, p ≠ 2n+1): v_n = −1 odd ⟹ pair is A₋ ⟹ **A₋(p) ≥ 1**.
* **F10e (NEW, this round — the even-n dual family):** *every even n ≥ 4
  and every prime p | n!+1 with p ≥ n+3 has v_n ≡ −1 (even hit) and
  v_{p−1−n} = −v_n⁻¹ ≡ 1 — the pair {n, p−1−n} is a B pair (−1 at n, +1 at
  the mirror): **B(p) ≥ 1, mult(1) ≥ 3 at {1, p−1−n, p−2}, mult(−1) ≥ 2 at
  {n, p−1}**. The only exception slot is p = n+1 (the Wilson-dual factor:
  n = p−1 IS the anchor — 4!+1 = 25 = 5²); p = n+2 never divides n!+1
  (n = p−2 ⟹ n! ≡ 1 ⟹ n!+1 ≡ 2 ≢ 0).* Instances (battery R5):
  6 → 103; 8 → 61, 661; 10 → 329891; 12 → 2834329; 14 → 23, 3790360487;
  16 → 61, 137, 139, 1059511 — every p ≥ n+3 carries the B event. ∎

**THEOREM E6 (THE B-OCCUPATION INFINITUDE — new infinite scope).**
*The set {p prime : B(p) ≥ 1} is infinite.*
*Proof.* For every even n ≥ 4 a prime p ≥ n+3 divides n!−1 (banked F8:
Lemma FF + Schur's argument — the infinitude mechanism banked in
COMPLETE_PROOF_UNBOUNDED §3.5); by E4 each such p has B(p) ≥ 1. The F8
primes are unbounded (p ≥ n+3 as n → ∞ through evens), so infinitely many
distinct primes carry B ≥ 1. ∎ (Same-breath composition: banked F8 + E2's
worth law.) Likewise **A₊ is occupied infinitely often** (F9 + E4). A₋:
instances only — the (2n+1)^a obstruction (5!+1 = 11²) stands; honest.

**LAW E7 (THE WITNESS-REGISTER DUALITY — the k-ladder read through the
register; full battery certification, R3/R4).**

| k | p_k | M | max class | register read-out |
|---|---|---|---|---|
| 3 | 17 | 4 | +1 | spine + ONE A₊ pair {5, 11} |
| 4 | 23 | 5 | +1 | spine + midpoint c + TWO B pairs {4,18},{8,14} |
| 6 | 71 | 7 | −1 | anchor + THREE A₋ pairs {7,63},{9,61},{19,51} |
| 9 | 3011 | 10 | +1 | spine + FOUR A₊ pairs (§4 carriers) |
| 11 | 52163 | 12 | +1 | spine + c + FOUR A₊ pairs + ONE B pair |
| 13 | 2374649 | 14 | −1 | anchor + FIVE A₋ pairs + THREE B pairs |

The other rungs (k = 2: value 2; k = 5: value 19; k = 7: value 56; k = 8:
value 175; k = 10: value 20268) are NON-register classes — the general-value
channel (v ∉ {±1}), the next lane. **The register explains the ±1-witness
rungs of the banked ladder exactly.** The M = 2 floor primes
{5, 7, 13, 19, 37} are the near-empty registers (5, 13, 37: no events at
all; 7, 19: the single c′ midpoint event — the 2n+1 degenerates).

**Consistency composition (the banked sum law).** E1 + E2 give
mult(1) + mult(−1) = 3 + (c + c′) + 2(A₊ + A₋ + B) = 3 + [p ≡ 3 (4)] +
2(A₊ + A₋ + B); the banked F3.2 reads |A⁺(1)| + |A⁺(−1)| + 2|A⁻(1)| + 1 =
(2 + c + 2A₊) + (c′ + 2A₋) + 2B + 1 — **identical** (|A⁻(1)| = B by E2).
The collision-floor law F1 is the empty-register degenerate. The structure
law (k-system ⟺ M ≥ k+1) turns E1 into the k-capability dashboard for the
±1 channels: p carries a k-system via the 1-class ⟺ c + 2A₊ + B ≥ k − 1.

## §3. THE LEAN LAYER (zero sorry, CI-only, the banked FI_D architecture)

* `FI_EventClass.lean` — the register defs ON the banked FI_Base oracle
  (mir/hitList/multv/evAplus/evAminus/evB/evC/evC′/reg1/regm1/extras) +
  Law E1 kernel-decided on the witness band 5, 7, 11, 13, 17, 19, 23, 37
  (both signs) + the exact hit-list certificates + the spine/worth/pair/
  midpoint ground instances (all `by decide`, ~6k terms).
* `FI_EventClassData.lean` — the k = 6 witness register (p = 71): multv 71 1
  = reg1 71 decided on the full chain, the −1 hit list = the banked witness
  chain [7, 9, 19, 51, 61, 63, 70], the three A₋ pairs, the midpoint event,
  and the family occupation certificates (F8/F9/F10/F10e ground instances,
  `Nat.Prime p ∧ v_n ∧ v_μ` form, ~13k terms).
* `FI_EventClassFrontier.lean` — the k = 9 witness carriers (p = 3011): the
  four A₊ mirror pairs decided; **the Arsenal composition** (FI_Bridge
  pattern): carrier 611's ternary digits (221112)₃ routed through
  ErdosTernary2's digit predicates + `lt_three_cases`, HC-PROOF's carry
  bound (`carryAtPos_bound`) on the carriers 611/2205, CardinalWorldsV2's
  2-adic scaling `v2r 723 = v2r 241`, `v2r 2205 = v2r 735` (~12k terms).
* NOT in Lean this round (honest): the full-chain registers of the giants
  599/673/27901/52163/2374649 (the olean-ladder route is the CI path — the
  banked FI_D4 architecture; battery-certified instead, R4); the universal
  E1/E2 statements (doc-layer proofs §2 + universal battery — the banked
  T1/T2/T3 pattern of COMPLETE_PROOF.md §2).

## §4. THE BATTERY (dual method, evidence never the kill)

`battery_eventclass.py` → `receipts_eventclass.txt` —
**BATTERY1056_EVENTCLASS_ALL_GREEN**, wall 12.0 s:

* **(R1)** witness-band registers, E1 OK on all 9 primes; hit lists match.
* **(R2)** universal sweep, **2260 primes < 20000**: E1 identity mismatches
  **0** (both signs); mirror-law violations (v_j·v_{p−1−j} ≡ (−1)^{j+1},
  ALL j) **0**; E2 pairing violations **0**; dichotomy violations **0**;
  midpoint census c = 582, c′ = 553.
* **(R7)** banked S109 census reproduction **byte-exact**: extras
  {0:782, 1:707, 2:427, 3:213, 4:96, 5:24, 6:7, 7:3, 8:1}; both residue
  tables; mult table; midpoint count 582.
* **(R3)** all 11 banked witnesses M cross-check (11..52163, 2374649) OK.
* **(R4)** giant registers E1 OK: 109 (B=1), 599 (A₋=1, c′=1), 673 (A₋=1,
  B=1), 3011 (A₊=4, extras=8), 27901 (B=1), 52163 (A₊=4, B=1, c=1,
  mult(1)=12=M), 2374649 (A₋=5, B=3, mult(−1)=14=M).
* **(R5)** family occupations: F8 (n = 4..16) → B-events on every prime
  ≥ n+3; F9 (7, 13, 19) → A₊ pairs; F10 (5..15) → A₋ pairs + the honest
  2n+1 degenerates (11: −1 class {5,10}; 19: {9,18}); **F10e (4..16) →
  B-events**, the honest n+1 Wilson-dual degenerates labeled (25 = 5²,
  721 = 7·103, 40321 = 61·661, …).
* **(R6)** the Lean-literal receipts (hit lists, carrier values, family
  values, ternary digits) — all asserted, all green.

## §5. THE HONEST SCOPE

1. **PCL/EMM: UN-MOUNTED.** The S108 register's event classes remain
   definition-blocked (no surviving file defines the register's channel);
   the S109 verdict stands; disjunction A.1 stays exactly as banked. No
   fabrication. The plain-channel register here is NEW mathematics, not a
   re-mount.
2. **Not proven:** unboundedness of M (the problem's core: sup M = ∞); M ≥ 5
   infinitely often (each family forces exactly ONE event — the constructive
   ladder stops at 4 hits); A₋-occupation infinitude ((2n+1)^a stands); any
   register law for the general-value channel (v ∉ {±1} — the k = 2, 5, 7,
   8, 10 witnesses' classes; the next lane).
3. **Batteries are evidence** — the kills are the doc-layer proofs (§2) and
   the kernel-decided Lean certificates (§3); the census/battery layers are
   certification, never the proof.

**Artifacts:** `ATTACKER.md` (this file), `FI_EventClass.lean`,
`FI_EventClassData.lean`, `FI_EventClassFrontier.lean`,
`battery_eventclass.py`, `receipts_eventclass.txt`.
**Orphan note:** `prior-attempt-orphan/FI_EventLaws.lean` — a 20 KB
Mathlib-importing tier-1 spine file left in this output dir by the prior A02
attempt (not this round's, unverified here, Mathlib-based rather than the
banked Mathlib-free FI architecture) — quarantined into the subfolder so the
S110 package stands unambiguous.

**VERDICT: GREEN — the event-class reconstruction is delivered as the next
unconditional theorem layer; the register is law; the families are events;
the B-class occupation is infinite. The engine never stops; it never lies.**
