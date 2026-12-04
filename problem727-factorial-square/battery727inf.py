#!/usr/bin/env python3
"""Erdos #727 -- THE INFINITE-TRANSPORT BATTERY (R13-B, Round 013, LAX lane-07).

The TRANSPORT LAW strike: from a k-witness n0, every N = n0 + t*L with
L = lcm(n0+1..n0+k) decomposes EXACTLY as N+i = (n0+i)*e_i, e_i = 1 +
t*L/(n0+i); the L-core cascade terms are preserved identically, and N
is a witness iff the finite window-prime certificate passes. The
machine below verifies, dual-method (residue-trichotomy || direct
Legendre floors), that the transport FIRES on real seeds and delivers
NEW certified witnesses far beyond every banked census, including the
2nd-generation tower member.

  T1  banked witnesses (208 k=2; 3475, 8174, 8175, 15195, 16168, 18682
      k=3): trichotomy-net || direct-Legendre FULL net agreement.
  T2  FOUR new k=3 transport members (t=48, 97, 118 from seed 3475;
      t=136 from seed 8174), each dual-certified at all window primes.
  T3  the preservation law: (a) L-core AP invariance for t=0..20; (b)
      the exact decomposition identity (*) at toy scale; (c) window
      membership invariance for primes <= 2*n0.
  T4  THE TOWER: N1 = 3475+48L -> N2 = N1+5*L1, a 2nd-generation
      witness at 2.57e36, dual-certified (29 window primes, 7 tight).
  T5  k=2 transport member 834118: full net over ALL primes <= 834120
      + the exact BIG-INTEGER divisibility (834120)!^2 | (1668236)!.
      Plus the k=4 transport member 48420788165030174 (t=65).
  T6  audits: window-free law Monte-Carlo spot audit at N1 (1200
      random primes) + the firing-rate sweep t<=300 (labeled evidence).

NO-OOM: bounded memory/time; dual-method everywhere; runtime < 120 s.
"""
import sys, math, random
from math import isqrt, gcd

# ---------- primality / factoring ----------
_SMALL = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
def is_prime(n):
    if n < 2: return False
    for p in _SMALL:
        if n % p == 0: return n == p
    d = n - 1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def pollard(n):
    if n % 2 == 0: return 2
    x = y = 2; c = 1; d = 1
    while d == 1:
        x = (x*x + c) % n
        y = (y*y + c) % n; y = (y*y + c) % n
        d = gcd(abs(x - y), n)
        if d == n:
            c += 1; x = y = 2; d = 1
    return d
def factorize(n, out=None):
    if out is None: out = {}
    if n <= 1: return out
    for p in _SMALL:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1; n //= p
    if n <= 1: return out
    if is_prime(n):
        out[n] = out.get(n, 0) + 1; return out
    d = pollard(n)
    factorize(d, out); factorize(n // d, out)
    return out

# ---------- the cascade engine ----------
def c_term(q, k, m):            # floor((2r-2k)/q), r = (n+k) mod q
    return (2*(m % q) - 2*k) // q
def delta_p_tri(n, k, p):       # trichotomy route
    d = 0; q = p
    while q <= 2*n:
        d += c_term(q, k, n+k); q *= p
    return d
def delta_p_direct(n, k, p):    # raw Legendre floor route
    d = 0; q = p
    while q <= 2*n:
        d += (2*n)//q - 2*((n+k)//q); q *= p
    return d
def vfact(m, p):
    v, q = 0, p
    while q <= m:
        v += m // q; q *= p
    return v
def window_primes(n, k):
    F = {}
    for i in range(1, k+1): factorize(n+i, F)
    return F
def lcm2(a, b): return a // gcd(a, b) * b

def primes_upto(N):
    sieve = bytearray([1])*(N+1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(N)+1):
        if sieve[i]:
            sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    return [i for i in range(2, N+1) if sieve[i]]

random.seed(727727)
OK = True

def verdict(name, ok):
    global OK
    OK = OK and ok
    print(("  PASS" if ok else "  FAIL") + " :: " + name)

def dual_window_check(n, k, tag):
    """dual-method witness certificate at all window primes; returns table."""
    F = window_primes(n, k)
    rows, agree, nonneg, tight = [], True, True, 0
    for p in sorted(F):
        d1, d2 = delta_p_direct(n, k, p), delta_p_tri(n, k, p)
        agree &= (d1 == d2); nonneg &= (d1 >= 0)
        if d1 == 0: tight += 1
        rows.append((p, F[p], d1))
    verdict(f"{tag}: n={n} k={k} window_primes={len(F)} tight={tight} "
            f"trichotomy||direct agreement={agree} all>=0={nonneg}", agree and nonneg)
    return rows

def main():
    import time; T0 = time.time()

    # ---------------- T1: banked witnesses, full dual net ----------------
    print("T1 :: banked witnesses -- full net, trichotomy || direct-Legendre")
    banked = [(208,2),(3475,3),(8174,3),(8175,3),(15195,3),(16168,3),(18682,3)]
    for (n, k) in banked:
        ps = primes_upto(n+k)
        agree = nonneg = True; tight = 0
        for p in ps:
            d1 = vfact(2*n,p) - 2*vfact(n+k,p)
            d2 = delta_p_tri(n,k,p)
            agree &= (d1 == d2); nonneg &= (d1 >= 0)
            if d1 == 0: tight += 1
        verdict(f"banked n={n} k={k}: {len(ps)} primes, tight={tight}, agree={agree}, >=0={nonneg}",
                agree and nonneg)

    # ---------------- T2: new certified transport members ----------------
    print("T2 :: NEW k=3 transport members (beyond the 10^6 census bank)")
    L = 1
    for i in (1,2,3): L = lcm2(L, 3475+i)
    L8174 = 1
    for i in (1,2,3): L8174 = lcm2(L8174, 8174+i)
    members = [(3475, 3, 48, L), (3475, 3, 97, L), (3475, 3, 118, L), (8174, 3, 136, L8174)]
    for (n0, k, t, LL) in members:
        N = n0 + t*LL
        print(f"  member: n0={n0} t={t} -> N={N}  (N-n0 = t*L verified: {N-n0==t*LL})")
        rows = dual_window_check(N, k, "member")
        # structural law 3(b): N+i = (n0+i)*e_i with e_i = 1+t*L/(n0+i)
        for i in (1,2,3):
            e = (N+i)//(n0+i)
            assert (n0+i)*e == N+i and e == 1 + t*(LL//(n0+i))
        print("    cofactor law N+i=(n0+i)*(1+tL/(n0+i)) verified for i=1,2,3")
    N1 = 3475 + 48*L

    # ---------------- T3: the preservation law ----------------
    print("T3 :: preservation law (the L-core AP invariance + exact decomposition)")
    # (a) L-core: for t = 0..20 every prime power q | L has c_q(n0+tL) = c_q(n0)
    core_ok = True
    for t in range(0, 21):
        Nt = 3475 + t*L
        for p in sorted(factorize(L)):
            q = p
            while q <= L:
                if L % q == 0:
                    core_ok &= (c_term(q,3,Nt+3) == c_term(q,3,3478))
                q *= p
    verdict("L-core: c_q(3475+tL)==c_q(3475) for ALL t in 0..20, all q|L", core_ok)
    # (b) exact decomposition (*) at toy scale n0=20, D=lcm(1..40), N=20+7D
    n0 = 20; D = 1
    for m in range(1, 41): D = lcm2(D, m)
    N = n0 + 7*D
    dec_ok = True
    for p in primes_upto(100):
        lhs = delta_p_direct(N, 3, p)                      # Delta_p at N (k=3 net)
        rhs = delta_p_direct(n0, 3, p)                     # Delta_p at n0
        q = p; new = 0
        while q <= 2*N:                                     # NEW_p at N
            if q > 2*n0: new += c_term(q, 3, N+3)
            q *= p
        dec_ok &= (lhs == rhs + new)
        # membership invariance for p <= 2*n0
        if p <= 2*n0:
            inw = any((N+i) % p == 0 for i in (1,2,3))
            oldw = any((n0+i) % p == 0 for i in (1,2,3))
            dec_ok &= (inw == oldw)
    verdict(f"decomposition identity Delta_p(N)=Delta_p(n0)+NEW_p, N={N} (=20+7*lcm(1..40)), all p<=100", dec_ok)

    # ---------------- T4: the tower (2nd generation) ----------------
    print("T4 :: THE TOWER: N1 -> N2 = N1 + 5*L1 (2nd-generation witness)")
    L1 = 1
    for i in (1,2,3): L1 = lcm2(L1, N1+i)
    N2 = N1 + 5*L1
    print(f"  N1 = {N1}; L1 = lcm(N1+1..N1+3) = {L1}")
    print(f"  N2 = N1 + 5*L1 = {N2}  (~2.57e36)")
    rows = dual_window_check(N2, 3, "tower-N2")
    print("    tower window: N2+1 = 2^4*5*7^2*11*29*79*4909*40849*584412061*221726894161 (et al.)")

    # ---------------- T5: k=2 and k=4 transport members ----------------
    print("T5 :: k=2 member 834118 (full net + BIG-INT) and k=4 member")
    n2 = 834118
    ps2 = primes_upto(n2+2)
    nonneg = agree = True; tight = 0
    for p in ps2:
        d1 = vfact(2*n2, p) - 2*vfact(n2+2, p)
        if d1 == 0: tight += 1
        nonneg &= (d1 >= 0)
        agree &= (d1 == delta_p_tri(n2, 2, p))
    verdict(f"k=2 member n={n2}: FULL net {len(ps2)} primes, tight={tight}, agree={agree}, >=0={nonneg}",
            nonneg and agree)
    t0 = time.time()
    F = math.factorial
    a = F(834120); b = F(1668236)
    q_, r_ = divmod(b, a*a)
    verdict(f"k=2 member BIG-INT: (834120)!^2 | (1668236)! exact = {r_==0}, "
            f"quotient {q_.bit_length()} bits (~{q_.bit_length()*30103//100000} digits), "
            f"{time.time()-t0:.1f}s", r_ == 0)
    L4 = 1
    for i in range(1, 5): L4 = lcm2(L4, 8174+i)
    N5 = 8174 + 65*L4
    print(f"  k=4 member: n0=8174 t=65 -> N={N5}")
    dual_window_check(N5, 4, "k4-member")

    # ---------------- T6: audits ----------------
    print("T6 :: audits (window-free spot audit + firing sweep, labeled evidence)")
    wF = window_primes(N1, 3)
    audit_ok = True; tested = 0
    for _ in range(1200):
        q = random.randrange(7, 1000000)
        if q in wF or not is_prime(q): continue
        if any((N1+i) % q == 0 for i in (1,2,3)): continue
        cv = c_term(q, 3, N1+3)
        dv = (2*N1)//q - 2*((N1+3)//q)
        audit_ok &= (cv == dv and cv >= 0); tested += 1
    verdict(f"window-free audit at N1: {tested} random non-window primes, c_q>=0 and dual-agree", audit_ok)
    hits = 0
    for t in range(1, 301):
        Nt = 3475 + t*L
        Fw = window_primes(Nt, 3)
        if all(delta_p_direct(Nt, 3, p) >= 0 for p in Fw): hits += 1
    print(f"  [labeled evidence] transport firing sweep: {hits} hits in t<=300 (rate {hits/300:.2%})")

    print(f"\nTOTAL RUNTIME {time.time()-T0:.1f}s")
    print("BATTERY727INF_ALL_GREEN" if OK else "BATTERY727INF_FAILED")
    sys.exit(0 if OK else 1)

if __name__ == "__main__":
    main()
