# ENGINE.md — E-03 ENGINE-RUNNER: consolidated computational sweep (FULL ASSAULT S110, Erdős #203)

Every battery `.py` in the assault dir executed sequentially with `python3`;
exit codes captured; all runs GREEN, no math touched. One script fix (not math)
was applied mid-sweep to the runner's own extension battery (see EXTENSION).

## Battery table

| # | battery | checks | verdict | wall |
|---|---------|--------|---------|------|
| 1 | `kill203_S110.py` (`all`, 9 tiers 27720..277200) | 76 = 9 L5' palette-completeness certs + 9 dual-route factorization AGREE + 9 budget verdicts + 49 v1-v4 new-row certificates | GREEN (exit 0) | 10.5s |
| 2 | `regen_pal_dlog_ext_S110.py` | 225 = 25 rows × 9 structural laws (sympy route) | GREEN (exit 0) | 1.6s |
| 3 | `verify_bank_S110retry.py` | 240 = 25 rows × 9 dual-route (route A sympy + route B exists-g) + 15-tier register harvest | GREEN (exit 0) | 1.6s |
| 4 | `verify_bank_S110_doubter.py` | 28 = [A] 14 palette/boundary audits + [B] 3 kill-tier arithmetic + [C] 6 palette certifications + [D] 5 order-law cross-checks | GREEN (exit 0) | 5.1s |
| 5 | `ring_T20_S110.py` | 51 = 12/12 small-N falsification sweep + 23 per-new-prime T20 law bundles + 2 rings × (dual-route agreement, L5' strip, 3 budgets, ΔB cap, verdict, ring-2 register cross-check + residual-factorization match) | GREEN (exit 0) | 9.1s |
| — | **battery subtotal** | **620** | **5/5 GREEN** | **29.5s** |
| 6 | `ENGINE_ext_verify.py` (EXTENSION, this sweep) | 484 = 300 (25-row ext bank: fresh uv_verify re-derivation + stored-cert route + first_tier rule + register-wide palette membership) + 184 (23-row T20 ring bank: re-derivation + ring-split laws) | GREEN (exit 0) | 1.6s |
| — | **GRAND TOTAL** | **1104 checks** | **6/6 GREEN** | **31.1s** |

## Ground-truth state after the sweep

- 9-tier `all` run: every palette COMPLETE (L5' residual strips to 1), dual route
  AGREE at all 9 tiers (42–81 primes), budgets 0.89 (720) … 1.208575 (277200);
  kill-tier register re-harvested: 15 tiers budgeted, 9 tiers T16-killed.
- 25-row extension bank regenerated (dict format with certificates) and
  re-verified through three independent routes; 23-row T20 ring bank
  (rings 277200→554400→1108800) re-written and re-verified.
- `S110_output.txt` grew by the re-delivery block (append mode, by design);
  all receipts (`S110retry_receipt.txt`, `DOUBTER_S110_receipt.txt`,
  `T20_SYNTH_receipt.txt`) refreshed by their batteries.

## EXTENSION (cheap, per mission)

`ENGINE_ext_verify.py`: independent re-derivation of BOTH artifact banks through
`uv_verify` (fresh orders + BSGS discrete logs — not the writing battery's own
in-run path), plus the T20 ring-split laws (h | 2N, h ∤ N, v2 top) per row, plus
register-wide palette membership (2^t ≡ 3^t ≡ 1 mod q at the true first register
tier). First run was RED on 2/300 first_tier-minimality laws — a defect of the
runner's stronger claim, not of the bank (q=20161 h=10080 and q=110881 h=11088
genuinely first appear at budget tiers 10080/11088, matching the tier receipts);
fixed the script to the documented 9-run-tier rule + membership check, re-run
GREEN: 484/484 checks, exit 0.

## Artifacts

Battery logs: `ENGINE_kill203.log`, `ENGINE_regen.log`, `ENGINE_retry.log`,
`ENGINE_doubter.log`, `ENGINE_t20.log`, `ENGINE_ext.log`; extension battery:
`ENGINE_ext_verify.py`; this file: `ENGINE.md`.
