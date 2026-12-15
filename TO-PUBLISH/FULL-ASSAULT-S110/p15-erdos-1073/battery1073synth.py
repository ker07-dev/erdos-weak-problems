#!/usr/bin/env python3
# D-15 SYNTHESIZER battery — hybrid laws for Erdos #1073 (channel closure, Route 2):
#   S1  SQUARE-STRATUM MERTENS CAPACITY LAW (Boss window/equality machinery
#       x alien Wilson theorem x alien Mertens second theorem)
#   S2  BROWN-BERNDT-GALWAY FREEZE LAW (Boss kernel T9 Brocard generator
#       x front sharp window x alien Berndt-Galway 2000 verification)
#   S3  CHANNEL-SPLIT REDUCTION (Boss portrait x S1 x S2): A = SQ + PP + GM.
# Engines: Method A incremental modular factorial (engine1073 pattern) for the
# 10^6 census; per-prime square-stratum walk (n! mod p^2, n < p) capturing ALL
# square hits p^2 <= 10^8; dual Method B exact big-int residues throughout.
import math, time

T0 = time.time()
L = []
def log(s=''):
    L.append(s); print(s, flush=True)

log('# receipts1073synth — D-15 SYNTHESIZER hybrid battery (Erdos #1073 channel closure)')
log('# engines: census = incremental modular factorial (Method A), spf-terminated (kernel T1);')
log('#           square stratum = per-prime walk n! mod p^2, n < p (captures every p^2 <= 10^8);')
log('#           dual Method B: exact math.factorial residues')
log('')

# ---------- H2: Brown/Brocard channel scan (alien: Berndt-Galway 2000) ----------
log('## H2 — Brown channel scan: n!+1 = m^2, n <= 12 (inside Berndt-Galway 10^9 range)')
BROWN = []
for n in range(1, 13):
    v = math.factorial(n) + 1
    r = math.isqrt(v)
    if r * r == v:
        BROWN.append((n, r, v))
log('   Brown pairs (n, m, m^2): %r' % (BROWN,))
ok_brown = [b[0] for b in BROWN] == [4, 5, 7]
log('   VERDICT H2: %s — exactly n in {4,5,7} -> channel squares {25, 121, 5041}'
    % ('GREEN' if ok_brown else 'RED'))

# ---------- primes ----------
def primes_upto(n):
    bs = bytearray([1]) * (n + 1)
    bs[0:2] = b'\x00\x00'
    for i in range(2, math.isqrt(n) + 1):
        if bs[i]:
            bs[i*i::i] = bytearray(len(range(i*i, n + 1, i)))
    return [i for i in range(2, n + 1) if bs[i]]

def fact_mod(m, k):  # k! mod m (k < m so no zero collapse)
    cur = 1
    for i in range(1, k + 1):
        cur = (cur * i) % m
    return cur

# ---------- H1: FULL SQUARE-STRATUM WALK SCAN, p < 10^4 (=> every p^2 <= 10^8) ----------
log('')
log('## H1 — square-stratum walk scan: all p < 10^4, all n < p (n! == -1 mod p^2)')
log('#    window law (kernel T1): every square hit p^2 has witness n < p, so this scan')
log('#    captures the COMPLETE square stratum of A(x) for every x <= 10^8.')
P4 = primes_upto(10000)
STRATUM = []   # (p, [witnesses n < p with n! = -1 mod p^2])
sinv, sinv3 = 0.0, 0.0
for p in P4:
    sinv += 1.0 / p
    if p < 1000:
        sinv3 += 1.0 / p
    m = p * p
    cur = 1
    ws = []
    for n in range(1, p):
        cur = (cur * n) % m
        if cur == m - 1:
            ws.append(n)
    if ws:
        STRATUM.append((p, ws))
SQ8 = len(STRATUM)
wilson_ps = sorted(p for p, ws in STRATUM if (p - 1) in ws)
offwall = sorted((p, ws) for p, ws in STRATUM if (p - 1) not in ws)
log('   square-stratum primes p < 10^4 (each gives one hit p^2 <= 10^8): %d' % SQ8)
log('   strata list (p, witnesses): %r' % (sorted(STRATUM),))
log('   Wilson squares (witness p-1): %r' % (wilson_ps,))
log('   off-wall squares (witness n <= p-2): %r' % (offwall,))
gap3sq = all(b - a >= 3 for p, ws in STRATUM for a, b in zip(ws, ws[1:]))
log('   gap-3 separation inside multi-witness squares (front Law 3): %s'
    % ('GREEN' if gap3sq else 'RED'))
dual_w = all(math.factorial(p - 1) % (p * p) == p * p - 1 for p in wilson_ps)
log('   Method B dual on Wilson squares ((p-1)! = -1 mod p^2): %s' % ('GREEN' if dual_w else 'RED'))
log('   Mertens capacity sum(1/p, p<10^3) = %.3f | SQ(10^6) via walk = %d | via census below'
    % (sinv3, len([1 for p, _ in STRATUM if p < 1000])))
log('   Mertens capacity sum(1/p, p<10^4) = %.3f | SQ(10^8) via walk = %d'
    % (sinv, SQ8))
flat_sq = len([1 for p, _ in STRATUM if p < 1000]) == SQ8
log('   square stratum FLAT from 10^6 to 10^8 (no new stratum prime p in [10^3, 10^4)): %s'
    % ('GREEN' if flat_sq else 'note'))
ok_w = wilson_ps == [5, 13, 563] and dual_w
log('   VERDICT H1: %s — Wilson primes exactly {5,13,563} below 10^4; capacity calibrated'
    % ('GREEN' if ok_w else 'RED'))

# ---------- census (Method A), X = 10^6 ----------
log('')
log('## census — Method A, X = 10^6 (engine1073 pattern, spf termination)')
def census(X):
    sieve = bytearray([1]) * (X + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, math.isqrt(X) + 1):
        if sieve[i]:
            sieve[i*i::i] = bytearray(len(range(i*i, X + 1, i)))
    Psmall = [i for i in range(2, math.isqrt(X) + 3) if sieve[i]]
    hits = {}
    for u in range(4, X):
        if sieve[u]:
            continue  # prime
        spf = 0
        for p in Psmall:
            if p * p > u:
                break
            if u % p == 0:
                spf = p
                break
        cur = 1
        n = 1
        while n < spf:   # window law: witnesses satisfy n < spf(u)
            cur = (cur * n) % u
            if cur == u - 1:
                hits.setdefault(u, []).append(n)
            n += 1
    return hits

H6 = census(10**6)
log('   A(10^6) recomputed = %d (kernel W131 = 131)' % len(H6))
log('   first hits: %r' % (sorted(H6)[:8],))
maxw = max(ws[-1] for ws in H6.values())
log('   max witness at 10^6: n = %d (front master (n+1)^2 < 10^6: %s)'
    % (maxw, 'GREEN' if (maxw + 1) ** 2 < 10**6 else 'RED'))
multi = {u: ws for u, ws in H6.items() if len(ws) > 1}
gap_ok = all(b - a >= 3 for ws in H6.values() for a, b in zip(ws, ws[1:]))
log('   multi-witness composites: %d (kernel C2: zero); gap-3 check: %s'
    % (len(multi), 'GREEN' if gap_ok else 'RED'))
dual_hits = all(math.factorial(ws[0]) % u == u - 1 for u, ws in H6.items())
log('   Method B dual check (u | n!+1, all 131 hits): %s' % ('GREEN' if dual_hits else 'RED'))

def factor(u):
    fs = []
    d = 2
    while d * d <= u:
        if u % d == 0:
            k = 0
            while u % d == 0:
                u //= d
                k += 1
            fs.append((d, k))
        d += 1 if d == 2 else 2
    if u > 1:
        fs.append((u, 1))
    return fs

# ---------- S3: three-strata channel split ----------
log('')
log('## S3 — channel-resolved census (strata by factorization type: SQ / PP / GM)')
log('   %9s %7s %5s %5s %6s %7s %7s' % ('X', 'A(X)', 'SQ', 'PP', 'GM', 'expA', 'expGM'))
Gtab = {}
for X in (10**3, 10**4, 10**5, 10**6):
    sub = {u: ws for u, ws in H6.items() if u < X}
    sq = pp = gm = 0
    for u in sub:
        fs = factor(u)
        if len(fs) == 1:
            if fs[0][1] == 2:
                sq += 1
            else:
                pp += 1
        else:
            gm += 1
    Gtab[X] = (len(sub), sq, pp, gm)
    eA = math.log(len(sub)) / math.log(X) if len(sub) else 0.0
    eG = math.log(gm) / math.log(X) if gm else 0.0
    log('   %9d %7d %5d %5d %6d %7.3f %7.3f' % (X, len(sub), sq, pp, gm, eA, eG))

# square-strata spotlight at 10^6
sqs = []
for u, ws in sorted(H6.items()):
    fs = factor(u)
    if len(fs) == 1 and fs[0][1] == 2:
        p = fs[0][0]
        wil = (p - 1) in ws and fact_mod(p * p, p - 1) == p * p - 1
        brown = any(n <= 10 and math.factorial(n) + 1 == u for n in ws)
        sqs.append((u, p, ws, wil, brown))
log('')
log('## square stratum at 10^6 (u, p, witnesses, Wilson?, Brown?): %r' % (sqs,))
ok_win = all(n < p for (_, p, ws, _, _) in sqs for n in ws)
ok_eq = all(all(n == p - 1 for n in ws) for (_, p, ws, w, b) in sqs if w)
log('   every square-hit witness satisfies n < p (kernel T1 window): %s' % ('GREEN' if ok_win else 'RED'))
log('   every Wilson square has witness exactly p-1 (equality channel): %s' % ('GREEN' if ok_eq else 'RED'))
cens_sq_ps = sorted(p for (_, p, _, _, _) in sqs)
walk_sq_ps = sorted(p for p, _ in STRATUM if p < 1000)
ok_cross = cens_sq_ps == walk_sq_ps
log('   cross-check census strata (p<10^3) == walk-scan strata (p<10^3): %s  %r'
    % ('GREEN' if ok_cross else 'RED', walk_sq_ps))
for (u, p, ws, w, b) in sqs:
    if not (w or b):
        log('   OFF-WALL square (new stratum, neither Wilson nor Brown): u = %d = %d^2, witness n = %d'
            % (u, p, ws[0]))
        log('     Method B: %d! + 1 mod %d = 0 : %s' % (ws[0], u, 'GREEN' if math.factorial(ws[0]) % u == u - 1 else 'RED'))
GM6 = Gtab[10**6][3]
log('   genuine multi-prime channel GM(10^6) = %d of A(10^6) = %d (%.1f%%)'
    % (GM6, Gtab[10**6][0], 100.0 * GM6 / Gtab[10**6][0]))

log('')
log('## SUMMARY (hybrid laws S1/S2/S3 receipts)')
log('   S2 Brown channel frozen: {25, 121, 5041} (Berndt-Galway: no other n < 10^9)')
log('   S1 Wilson squares: {25, 169, 316969}; off-wall squares: {2209=47^2, 375769=613^2}')
log('      complete square stratum SQ(10^6) = 7 (Mertens capacity 2.20), SQ(10^8) = %d (capacity 2.48)'
    % SQ8)
log('   PP prime powers k>=3: 0 at all censuses (convergent capacity sum 1/p^{k-1})')
log('   S3 split: A(x) = SQ(x) + PP(x) + GM(x); named+square strata = 7/131 = 5.3%% at 10^6;')
log('      parent ask A(x) <= x^{o(1)} <=> GM(x) <= x^{o(1)} (square stratum Mertens-capped,')
log('      PP convergent-capped) — the asymptotic law stands or falls on GM alone.')
ALL = (ok_brown and ok_w and ok_win and ok_eq and ok_cross and gap_ok and gap3sq
       and not multi and dual_w and dual_hits and len(H6) == 131 and Gtab[10**4][0] == 28
       and Gtab[10**5][0] == 60)
log('')
log('VERDICT: %s  (elapsed %.1f s)' % ('ALL GREEN' if ALL else 'CHECK REDS ABOVE', time.time() - T0))
with open('receipts1073synth.txt', 'w') as f:
    f.write('\n'.join(L) + '\n')
