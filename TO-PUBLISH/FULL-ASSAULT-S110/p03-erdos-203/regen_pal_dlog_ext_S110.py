#!/usr/bin/env python3
# regen_pal_dlog_ext_S110.py — A-03 post-wipe re-delivery: REGENERATE the
# 25-row S110 extension bank (pal_dlog_ext_S110.json, dict format).
# PROVENANCE: the original bank file was destroyed by the sandbox wipe. The
# 25-prime list is the transcript-preserved bank inventory (verified 25/25
# before the wipe, max prime 7983361, zero rows beyond 1e7); each row's
# (h, U, V, exists-g certificate) is re-derived NOW by the engine's
# uv_verify (order route + BSGS discrete logs), first_tier by the
# deterministic rule "smallest S110 run tier N in {27720, 55440, 83160,
# 65520, 110880, 138600, 166320, 221760, 277200} with h | N". The
# certificates are fresh valid witnesses (any valid (U,V) pair is a correct
# row; the wiped originals' specific pair choices are not recoverable).
# All rows then re-verified against every structural law.
import json, math, sys
sys.path.insert(0, "/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/"
                   "p03-erdos-203")
from kill203_S110 import uv_verify, order

BANK_PRIMES = [8317, 9901, 12601, 15401, 16381, 18481, 19801, 20161, 21121,
               24571, 26209, 29569, 30241, 34651, 47521, 63361, 65521, 66529,
               79201, 92401, 110881, 131041, 177409, 332641, 7983361]
RUN_TIERS = [27720, 55440, 83160, 65520, 110880, 138600, 166320, 221760,
             277200]
OUT = "/home/z/my-project/TO-PUBLISH/FULL-ASSAULT-S110/p03-erdos-203/pal_dlog_ext_S110.json"

bank = []
for q in BANK_PRIMES:
    h, U, V, (a, b) = uv_verify(q)
    ft = min((N for N in RUN_TIERS if N % h == 0), default=None)
    bank.append({"q": q, "h": h, "U": U, "V": V, "cert_alpha": a,
                 "cert_beta": b, "first_tier": ft})
json.dump(bank, open(OUT, "w"), indent=1)

# re-verification of every structural law (sympy route, independent of the
# engine's own derivation path):
from sympy import isprime, n_order, ilcm, igcd
ok = True
for r in sorted(bank, key=lambda r: r["q"]):
    q, h, U, V = r["q"], r["h"], r["U"], r["V"]
    a, b = r["cert_alpha"], r["cert_beta"]
    o2 = int(n_order(2, q)); o3 = int(n_order(3, q))
    hh = int(ilcm(o2, o3))
    g = pow(2, a, q) * pow(3, b, q) % q
    laws = [
        isprime(q),
        hh == h,
        o2 == h // igcd(h, U),
        o3 == h // igcd(h, V),
        (q - 1) % h == 0,
        pow(3, U, q) == pow(2, V, q),
        pow(g, U, q) == 2,
        pow(g, V, q) == 3,
        pow(g, h, q) == 1,
    ]
    if not all(laws):
        ok = False
        print("FAIL", q, laws)
print(f"regen: {len(bank)} rows written; laws re-verified -> {ok}; "
      f"first_tiers: {sorted({r['first_tier'] for r in bank})}")
sys.exit(0 if ok else 1)
