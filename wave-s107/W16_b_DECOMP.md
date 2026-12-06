# W16_b_DECOMP.md — THE CHANNEL-LAW REBUILD, LAYER 1: THE FORCED-HIT LADDER (Erdős #1056)

**Round:** S108 (round-end T+10 continuation, 2026-12-06). **Lane:** lane-09
(P1056 factorial intervals). **Disposition:** command layer (sub-agent W16-b died
to the channel with zero artifacts banked; the lane was taken over per the
write-early doctrine's fallback — the command layer's own hands).
**Engine:** `scripts/decomp_mult1_1056.py`. **Receipt:**
`W16_b_decomp_output.txt` (lane + wave-s107 mirror).

## What this round rebuilds (and what stays blocked — stated plainly)

The S106 rollback wiped the definitions of the event classes a/b/c and of the two
named lemmas (the recovery ledger, W15_b_RECOVERY.md, holds the full history).
This round rebuilds the PLAIN-channel layer — the part that is fully determined
by the channel object itself — with complete proofs and a dual-method zero-
mismatch machine verification. The register's event-channel lines (A, A.1 with
the two named lemmas) remain definition-blocked: no attack on unrecovered
definitions, no fabricated reconstruction, no new names coined.

THE CHANNEL (plain, well-defined): mult_chain(1)(p) = #{ 0 ≤ j < p : j! ≡ 1 (mod p) }.

## THEOREM T-A — the Wilson floor (universal, complete proof)

For every prime p ≥ 5, the residues j ∈ {0, 1, p − 2} are hits (j! ≡ 1 mod p):
0! = 1! = 1; Wilson gives (p−1)! ≡ −1, and (p−1)! = (p−1)·(p−2)! ≡ −(p−2)!, so
(p−2)! ≡ 1 (mod p). For p ≥ 5 the three residues are distinct (p−2 ≥ 3), hence

  **mult_chain(1)(p) ≥ 3 for every prime p ≥ 5** — universally.

This PROVES what the S107 census observed ("min 3 for every prime ≥ 5"): the
floor is the Wilson floor. Machine-verified on all 2260 primes < 20000
(forced-hit violations: 0).

## THEOREM T-B — the half-factorial dichotomy (universal, complete proof)

Let m = (p−1)/2. Wilson-pairing: ∏_{i=1..m} i(p−i) = (p−1)! ≡ −1 and
i(p−i) ≡ −i², so (−1)^m (m!)² ≡ −1 (mod p). Hence:

- **p ≡ 1 (mod 4)** (m even): (m!)² ≡ −1, so m! is a square root of −1 and
  m! ∉ {±1} (else 1 ≡ −1) — **the half-factorial is NEVER a hit**;
- **p ≡ 3 (mod 4)** (m odd): (m!)² ≡ +1, so m! ≡ ±1 — **the half-factorial is a
  hit exactly when the sign is +1**.

Machine-verified on all 2260 primes: 1125 of 1125 primes ≡ 1 (mod 4) have a
non-±1 half-factorial; 582 primes ≡ 3 (mod 4) carry the +1 half-factorial (a
fourth hit, NON-forced). [Correction banked: the pre-round hypothesis "Gauss
fourth hit for p ≡ 1 mod 4" was FALSE — p = 5: 2! ≡ 2 mod 5 — caught in the
re-derivation BEFORE any artifact was written; the census arithmetic would have
refused it in any case.]

## THEOREM T-C — the forced-ladder cap (the rebuilt identity layer)

The forced hits are EXACTLY {0, 1, p−2} — size 3 for every prime p ≥ 5. The
identity-driven ladder caps at the THREE-hit ladder, universally; every fourth
and higher hit is non-forced. In the rebuilt plain-channel reading: the
register's "four-hit identity maximum" line corresponds to its own event-channel
object (definition-blocked); in the plain channel the identity layer is the
three-hit Wilson ladder, and the S107 census's identity-maximum INCOMPATIBILITY
finding is now explained in full: mult_chain(1) = 3 + (#non-forced hits), so the
plain channel's fourth hit is the +1 half-factorial (582 primes ≡ 3 mod 4) or a
non-forced hit — the plain channel CANNOT be the register's mult(1).

## THEOREM T-D — the exact decomposition (fresh census, dual-method, zero mismatches)

For all 2260 primes < 20000, dual-method verified (forward factorial walk ≡
backward Wilson-recurrence walk, byte-equal per prime, **0 mismatches**):
the S107 histogram is reproduced EXACTLY ({3: 782, 4: 707, 5: 427, 6: 213,
7: 96, 8: 24, 9: 7, 10: 3, 11: 1}) and decomposes as

  mult = 3 + extras,  extras histogram {0: 782, 1: 707, 2: 427, 3: 213, 4: 96,
                                      5: 24, 6: 7, 7: 3, 8: 1}.

By residue class: p ≡ 1 (mod 4): {3: 527, 4: 280, 5: 186, 6: 81, 7: 35, 8: 11,
9: 4, 10: 1}; p ≡ 3 (mod 4): {3: 255, 4: 427, 5: 241, 6: 132, 7: 61, 8: 13,
9: 3, 10: 2, 11: 1}. Totals: 2775 non-forced hits; 1478 primes with ≥ 1 extra;
**771 primes with ≥ 2 extras** (plain-channel fifth hits below 20000). Smallest
extra carrier: p = 17 (extras at j = 5, 11); heaviest: p = 3011 (8 extras).

## T-E — the wall, restated well-formed (honest; no resolution claimed)

With the plain channel fully defined, the fifth-hit wall becomes the well-formed
question: **are there infinitely many primes p with mult_chain(1)(p) ≥ 5** (i.e.
≥ 2 non-forced hits)? Census below 20000: 771 of 2260. The register's event-
channel disjunction (A.1, with the two named lemmas) remains exactly as banked —
definition-blocked, not abandoned. The rebuilt layer gives the wall its clean
data spine: any future event-class reconstruction must reproduce BOTH the
Wilson-forced structure proven here AND the extra-hit census banked here, in
their separate scopes.

## Scope

Theorems T-A/T-B/T-C are universal over all primes (proofs complete as written;
machine verification range: all 2260 primes < 20000). T-D is fresh certified
data in that range. T-E is a question, labeled as one.

## Artifacts

- Engine: `scripts/decomp_mult1_1056.py` (mirror: repo `wave-s107/`).
- Receipt: lane-09 `W16_b_decomp_output.txt` + wave-s107 mirror.
- Prior: `W15_b_RECOVERY.md` (the recovery ledger), `census_mult1_1056.py` +
  `W15_mult1_census_output.txt` (S107), WAVE_S106_CONSOLIDATION.md §W2-b (the
  surviving register lines).
