# DOUBTER — FULL ASSAULT S110 / p11 — ERDŐS #1212 (B-11 adversarial audit)

ROLE: doubter, sub-agent B-11. Target: WAVE-1 attack on Erdős #1212
(coprime-composite periodic kill), dir p11-erdos-1212. Verdict below.

## 1. INDEPENDENT RE-RUN (receipt vs. re-execution)
`python3 battery1212g.py` → exit 0; output byte-identical to
battery1212g_output.txt (`diff` exit 0). RECEIPT VERIFIED.

## 2. CRACK HUNT (own script doubter_crack1212.py, own RNG seed 0xB11D,
## own walk generator, NEW moduli — none of the banked three)
- LAW C (e1212g_cross_mult): 8000 random (a,M), M up to 1e12 incl.
  2·3·5·7·11·17, 2·997, 10^9+7 — multiple of 2M in [a,a+2M]: 0 fails.
- LAW A (e1212g_periodic_kill mechanism) at 11 NEW moduli
  (39270=2·3·5·7·11·17, 130=2·5·13, 462=2·3·7·11, 34, 606=2·3·101,
  1994=2·997, 18=2·3², 98=2·7², 100=2²·5², 286=2·11·13, 78540):
  233 random net-(M,M) walks, dips allowed — IVT-window completeness 0
  fails, crossing attainment 233/233, anti-diagonal set-equality 0 fails,
  64 kill bites. LAW D even-column: covered (all probe moduli are M=2u).
- LAW B (subsumption) at {210, 2310, 30030} with MY generator: 10 walks,
  14 crossed hubs, 0 fails.
- Odd-M vacuity re-verified: ±2-step net displacement is always even;
  0 odd M ≤ 399 admit any net-(M,M) ±2-walk — the odd-M content of the
  all-M claim is vacuous (true, honestly scoped in the battery docstring).
- Kill-bite core unit tests: 4226 random crossed hubs with carrier q∣M in
  one coordinate — carrier shared to both coordinates, gcd ≥ q: 0 fails.
- THE THEOREM PROBE (strongest test): flood-fill component labeling of the
  region {gcd=1 ∧ carrier-certified w.r.t. divisors ≥3 of M} on [0,M+52]²,
  ±2 single-coordinate edges; a witness = start s with s+(M,M) in the same
  component. Even start-sum (the kill's hS0 class): 104 moduli (every even
  M = 4..200, plus 210, 420, 462, 660, 840): **0 witnesses** — no
  computational counterexample to the kill. (An earlier buggy union-of-
  targets BFS produced 10 spurious "witnesses"; root cause: reachability
  from SOME target conflated start-target pairs. Fixed to per-start
  component equality; all spurious witnesses dissolve — e.g. M=6,
  start (5,9): component {(5,9),(7,9)}, its own target (11,15) sits in a
  disjoint component. No crack.)

## 3. LEAN AUDIT (Erdos1212G.lean — read once, line by line)
- Smuggles: rg `sorry|admit|native_decide|sorryAx|^axiom` over the dir:
  zero hits in code (only the two prose lines declaring zero-sorry).
  Three `by decide` instances prove `0 < 210/2310/30030` (numeral Nat
  decisions) — legitimate, not native_decide. omega = declared glue.
- Statement fidelity: the banked e1212_periodic_kill_210/_2310/_30030
  (problem1212-coprime-composite/Erdos1212.lean, lines 615/665/712) carry
  EXACTLY the hypotheses of e1212g_kill_210/_2310/_30030 (hst, hS0, hstep,
  hcop, hcar with q∣M) — subsumption statements are faithful one-line
  instances; LAW B holds in-Lean as claimed.
- Math audit of the new bodies: e1212g_cross_mult fuel induction sound
  (zero case 0; succ case: in-window multiple of a+1 or shifted v+2M);
  e1212g_ivt induction sound (the a+2 ≤ b / a+2 ≤ v steps close via
  parity hypotheses + v ≤ b transitivity — verified derivable, not a gap);
  e1212g_periodic_kill composition sound (dvd_trans q∣M∣2M, antidiag,
  dvd_gcd, dvd_one, q ≥ 3 contradiction); even_column_law/board wiring
  type-correct. §G0–§G2 match the banked green bodies as claimed.
- Hypotheses honestly stated as conditions: hS0 (even start sum), hstep
  (±2 one-coordinate steps), hcar (q ≥ 3, q∣M) are explicit hypotheses of
  the theorem, not hidden lemmas. Seams honestly open in the header:
  non-divisor carriers and non-periodic paths excluded from claims;
  parent ask #1212 stays OPEN.

## 4. VERDICT: **GREEN**

The general-modulus periodic carrier-certified kill layer is dual-verified:
independent battery re-run (exit 0, byte-identical), independent mechanism
probe at 11 new moduli (0 fails), direct theorem probe at 104 moduli (0
witnesses), Lean audited line-by-line with zero smuggles and faithful
subsumption statements. No crack found.

## 5. HARDENING NOTES (non-blocking, for the next round)
1. ATTACKER.md KILLS-1 prose omits the hS0 (even start-sum) and hstep
   conditions from its one-line summary of e1212g_periodic_kill. The Lean
   statement is the frozen truth and carries both; the prose should mirror
   them so the informal claim cannot be read stronger than the theorem.
2. The "even and odd" all-M phrasing: the odd-M branch is vacuous (no
   ±2-step walk nets (M,M) for odd M). True as stated; recommend one honest
   line in the header (the battery docstring already has it).
3. hS0 looks REMOVABLE: the odd-start-sum probe found 0 witnesses across
   the same 104 moduli. Follow-up strengthening layer: cross by odd
   carriers (odd q∣M multiples alternate parity, so an odd-parity multiple
   of q lies in the sum window) plus a per-coordinate trap for pure
   2^j-moduli (all carriers even). Would upgrade the kill to all net-(M,M)
   walks unconditionally.
4. CI elaboration of Erdos1212G.lean is claimed but not yet evidenced in
   this dir; run CI before publish and attach the `#print axioms`
   receipt for namespace E1212G (the banked layer has one, lines 835–866).
5. doubter_crack1212.py stays in the dir as the doubter receipt
   (exit 0, TOTAL FAILURES: 0, THEOREM PROBE witnesses 0).

FILES: DOUBTER.md, doubter_crack1212.py (new); ATTACKER.md, Erdos1212G.lean,
battery1212g.py, battery1212g_output.txt (audited, unchanged).
