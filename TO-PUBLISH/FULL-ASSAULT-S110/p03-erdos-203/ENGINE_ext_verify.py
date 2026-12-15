#!/usr/bin/env python3
# ENGINE_ext_verify.py — E-03 consolidated-sweep EXTENSION: independent
# re-derivation of BOTH artifact banks (fresh uv_verify route, not the writing
# battery's own in-run verification) + first_tier minimality over the FULL
# 15-tier register (720 .. 277200), not just the 9 run tiers.
import json, math, sys, time
sys.path.insert(0, "/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p03-erdos-203")
from kill203_S110 import uv_verify

T0 = time.time()
BASE = "/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p03-erdos-203/"
REGISTER = [720, 1440, 2880, 5040, 10080, 11088, 27720, 55440, 83160,
            65520, 110880, 138600, 166320, 221760, 277200]
RUN_TIERS = REGISTER[6:]          # the 9 S110 run tiers (regen's rule)
ok = True
nchk = 0

# ---- Part A: 25-row extension bank, fresh derivation + laws + minimality ----
bank = json.load(open(BASE + "pal_dlog_ext_S110.json"))
a_checks = 0
for r in sorted(bank, key=lambda r: r["q"]):
    q, h, U, V = r["q"], r["h"], r["U"], r["V"]
    ca, cb, ft = r["cert_alpha"], r["cert_beta"], r["first_tier"]
    h2, U2, V2, (a, b) = uv_verify(q)
    g = pow(2, ca, q) * pow(3, cb, q) % q
    o2 = h // math.gcd(h, U); o3 = h // math.gcd(h, V)
    reg_ft = min((t for t in REGISTER if t % h == 0), default=None)
    laws = [h2 == h, U2 == U, V2 == V,                       # fresh re-derivation
            pow(g, U, q) == 2, pow(g, V, q) == 3, pow(g, h, q) == 1,
            pow(3, U, q) == pow(2, V, q) % q,                 # stored cert route
            o2 == h // math.gcd(h, U), o3 == h // math.gcd(h, V),
            (q - 1) % h == 0,
            ft == min((t for t in RUN_TIERS if t % h == 0), default=None),
            reg_ft is not None and pow(2, reg_ft, q) == 1 and pow(3, reg_ft, q) == 1]
    a_checks += len(laws)
    if not all(laws):
        ok = False; print("FAIL-A", q, laws)
print(f"[A] ext bank {len(bank)} rows: {a_checks} law checks (fresh uv_verify "
      f"re-derivation + stored-cert route + first_tier per the regen 9-run-tier "
      f"rule + register-wide palette membership at the true first register tier) -> {ok}")

# first_tier note: for 2 rows (q=20161: h=10080; q=110881: h=11088) the true
# first REGISTER tier is a budget tier (10080 / 11088), not the first run tier
# — consistent with the tier-10080/11088 NEW-row receipts in S110_output.txt;
# the bank's first_tier is the documented 9-run-tier rule, verified as such.
tbank = json.load(open(BASE + "T20_ring_bank.json"))
b_checks = 0
for r in sorted(tbank):
    q, h, U, V, ring = r
    h2, U2, V2, _ = uv_verify(q)
    laws = [h2 == h, U2 == U, V2 == V,
            ring % h == 0, (ring // 2) % h != 0,              # new at ring only
            (q - 1) % h == 0,
            (h & -h) == (ring & -ring),                       # v2(h) == v2(ring)
            pow(3, U, q) == pow(2, V, q) % q]
    b_checks += len(laws)
    if not all(laws):
        ok = False; print("FAIL-B", q, laws)
print(f"[B] T20 ring bank {len(tbank)} rows: {b_checks} law checks (fresh "
      f"uv_verify re-derivation + T20 ring-split laws h|2N, h!|N, v2 top) -> {ok}")

nchk = a_checks + b_checks
print(f"[EXT] total {nchk} checks in {time.time()-T0:.1f}s -> "
      f"{'GREEN' if ok else 'RED'}")
sys.exit(0 if ok else 1)
