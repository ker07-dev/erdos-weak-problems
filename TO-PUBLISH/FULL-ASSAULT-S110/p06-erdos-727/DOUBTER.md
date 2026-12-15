# DOUBTER.md — FULL-ASSAULT S110 / p06 — ERDŐS #727 k=5 WITNESS STRIKE
# Role: DOUBTER (adversarial audit), Task B-06. Verdict: **GREEN**.

## 1. Independent re-runs (fresh this session, zero attacker code reused where it matters)

- `battery727k5.py` re-run (own shell, default env): exit 0, all 26 checks PASS,
  output **byte-identical** to `battery727k5_output.txt` modulo runtime figures
  (26/26 GREEN; actual wall time ~13 s, not the "~4 min" the ATTACKER.md quotes).
- `hunt_k5_transport.py` re-run (copy in /tmp, HUNT_LONG_SECONDS=1500,
  HUNT_TMAX=3000 → 6000 t-values, both seeds): output **byte-identical** to
  `hunt_k5_transport_output.txt` — same 3 hits at the same t = 1588 / 2675 /
  2209, same N values, same reject ledger {bigprime 5880, abort 0, cert 117}.
- `doubter_verify.py` (this directory, my own code: floor-sum Legendre as the
  primary method, own sieve, own funnel re-derivation, own Pollard/Miller–Rabin):
  **ALL GREEN** (26 checks).

## 2. The crack hunt — the big items, independently re-proved

1. **The k=5 witness n = 252965.** (a) Legendre FLOOR-SUM sweep over ALL
   41989 primes p ≤ 505930: v_p((505930)!) − 2·v_p((252970)!) ≥ 0 for every p
   (zero negatives; tight-all 13445, primes ≤ n+5 = 22278). (b) Exact big-int
   division: (505930)! = (252970)!²·Q5 with remainder 0; Q5 has 152244 digits,
   505741 bits; leading/trailing digit blocks match ATTACKER.md; the
   `witnessQ5` literal in `Erdos727K5.lean` is byte-exact (int-equal) to the
   computed Q5. Second witness 347849: exact division also verified (R = 0).
   Completeness of the window-prime certificate re-derived from scratch:
   c_q(n) = ⌊(2r−10)/q⌋ with r = (n+5) mod q, negative only when q divides a
   window number — so non-window primes can never fail. Sound.
2. **Minimality + funnel.** My own 4-stage funnel (prime-free window; digit
   laws at 2, 3, 5; √-smooth stage) over all n ≤ 5·10⁵: **174 survivors**,
   full-certificate witnesses exactly **[252965, 347849]** — nothing below
   252965. My independent census < 10⁶ returns exactly the four claimed
   members (252965, 347849, 681546, 844964).
3. **The 60-member census ≤ 10⁷.** Every member certified by my floor-sum
   window certificate (complete proof); the first 10 dual-certified by the
   digit-sum Legendre formula; my own re-filter of the banked 998-member
   k=4 bank reproduces the 60-list EXACTLY (order included); all 60 ⊆ bank;
   4 below 10⁶ and 8 in [9·10⁶, 10⁷] as claimed; the four consecutive pairs
   present. Census-bank law sound: (n+4)!² ∣ (n+5)!² ∣ (2n)!.
4. **The three transported ~10²⁹ witnesses.** Each re-derived with my own L
   (my own window factorization), N = seed + t·L matches the receipt values;
   cofactors e_i re-factored by my own Pollard + MR (factors multiply back
   exactly); full floor-sum certificates: every window prime ≥ 0; slack
   profiles byte-equal to the hunt receipt. These are complete proofs, not
   spot-checks.

## 3. Lean audit (`Erdos727K5.lean`, CI-only per law)

- 0 `sorry`, 0 `admit`, 0 `native_decide`, 0 rogue `axiom`/`unsafe`/
  `implemented_by`. 47 theorems, 9 defs, 21 `#print axioms` receipts — matches
  ATTACKER.md exactly. sha256 of the file matches the ATTACKER.md receipt.
- Statement fidelity: `erdos727_k5_witness : ∃ n ≥ 1, (Nat.factorial (n+5))^2 ∣
  Nat.factorial (2*n)` — the k=5 case of Erdős #727, proven at n = 252965
  through `witnessQ5 * (Nat.factorial 252970)^2 = Nat.factorial 505930`,
  bridged by `prodW_correct` (block-tree law) — faithful to the problem.
  `decide` uses are kernel reductions (legitimate); the lone `try omega` in
  `c5_bonus` is not a smuggle (elaboration fails if goals remain).

## 4. Cracks found

**NONE at math level.** Two receipt-level nits:
- ATTACKER.md quoted 187681 bytes for `Erdos727K5.lean`; actual 188574
  (sha256 matched, size stale). **REPAIRED** by the doubter in ATTACKER.md.
- ATTACKER.md quotes battery runtime "~4 min"; actual ~13 s. Cosmetic.

## 5. Hardening notes (no action forced)

- Census completeness ≤ 10⁷ inherits the lane-07 k=4 bank completeness
  (998 members) — banked in the prior wave, not re-proven here; the k=5
  filter over the bank was independently re-derived and is exact.
- Transport-hit certificates rest on Pollard/MR factorizations; the doubter's
  re-factorization (independent implementation) agrees byte-for-byte, and every
  factorization multiplies back — dual-implementation agreement.
- Density/Poisson claims are labeled heuristic — correctly scoped in
  ATTACKER.md Part 6.

## 6. Verdict

**[GREEN]** — the k=5 witness strike survives full adversarial re-derivation:
the witness, the minimality funnel, the 60-census, the three transported
~10²⁹ witnesses, both Python batteries, and the Lean kernel statements all
check out under independent methods. Files: `doubter_verify.py` (this dir) is
the doubter's own verifier; its run receipt is reproducible in ~17 s.
