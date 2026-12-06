# W15_b_RECOVERY.md — the #1056 fifth-hit wall: recovery status + fresh chain census (honest ledger)

**Round:** S107. **Lane:** lane-09 (P1056 factorial intervals). **Disposition:** Attacker.

## 1. What survived the S106 rollback, exactly

The W2-b artifact (`WALL_ATTACK_2b.md`, 612 lines) was WIPED by the mid-session
storage rollback and was NOT among the reconstructed files (only W2-h and W2-j
survived; see WORKLOG_S106). The banked register (WAVE_S106_CONSOLIDATION.md §W2-b)
preserves the theorem LINES:
- A (channel law): mult(1) = 2 + 2a + b + c; fifth hit ⟺ event load ≥ 3 —
  "verified on all 2260 primes < 20000";
- A′: doubling values ±1 only — the four-hit ladder is the identity maximum, PROVEN;
- A.1 (wall disjunction): {mult(1) ≥ 5} infinite ⟺ PCL ∨ EMM;
- B/B.1: shape dichotomy + machine-certified caps;
- C: Res(f_L, f_{L+1}) = ±1 ∀L;  D: the Mordell channel (MML → class numbers).

## 2. What is RECOVERY-BLOCKED (stated plainly, nothing invented)

The internal definitions of the event classes a, b, c, and of the two named
lemmas PCL and EMM, lived in the wiped artifact. The register records their
statements only as one-line theorem claims. THE DEFINITIONS ARE NOT RECOVERABLE
FROM ANY SURVIVING FILE (verified: git history contains the string "PCL" only
from f0bf2ed's consolidation register onward; the arsenal payload archives do
not decode to wave artifacts). This round therefore does NOT re-attack PCL/EMM —
an attack on un-recovered definitions would be fabrication. The lane's next
order of work is the channel-law REBUILD: re-derive A/A′/A.1 from the surviving
lines (the four-hit identity maximum and the caps B.1 are independently
re-derivable — the certificate arithmetic is deterministic), then re-mount the
PCL/EMM attack on rebuilt definitions.

## 3. Fresh dual-method evidence banked this round (a DIFFERENT object, labeled)

This round computed, dual-method with ZERO mismatches across all 2260 primes
< 20000 (engine `/home/z/my-project/scripts/census_mult1_1056.py`, receipt
`W15_mult1_census_output.txt`):

  mult_chain(1)(p) = #{0 ≤ j < p : j! ≡ 1 (mod p)}  (the plain factorial-chain
  multiplicity of the value 1).

- Histogram: {3: 782, 4: 707, 5: 427, 6: 213, 7: 96, 8: 24, 9: 7, 10: 3, 11: 1}
  (min 3 for every prime ≥ 5 — the two unit intervals j = 0, 1 plus at least one
  more hit; max 11 at p = 3011; 1478 of 2260 primes have ≥ 4).
- STRUCTURAL FINDING, labeled EVIDENCE: under the plain-chain reading, fifth
  hits are COMMON (427 primes < 20000). This is INCOMPATIBLE with the register's
  "four-hit identity maximum" being a statement about mult_chain(1) — hence the
  register's mult(1) is a DIFFERENT object (the event-decomposed channel count
  of Theorem A), NOT the plain chain multiplicity. The census therefore serves
  as the DEFINITION-DISAMBIGUATION instrument: any rebuilt channel law must
  reproduce both (i) the identity-maximum claim and (ii) this census, in their
  separate scopes.
- The census itself is banked as fresh data: every value dual-method verified
  (forward factorial walk vs backward Wilson-recurrence, byte-equal per prime).

## 4. Honest scope

No new universal theorem on the fifth-hit wall this round — the wall's two named
lemmas are not yet re-mounted. What IS banked: the disambiguation census (fresh,
dual-method, zero mismatches), the recovery status, and the rebuild order. The
lane's surviving banked theorems (A′ identity maximum, B.1 caps with machine
certificates, C resultant ladder, D Mordell channel) remain the standing record
of record; their certificate arithmetic is deterministic and re-derivable on
demand.
