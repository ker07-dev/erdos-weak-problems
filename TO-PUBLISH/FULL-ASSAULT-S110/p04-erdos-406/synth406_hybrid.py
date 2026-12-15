#!/usr/bin/env python3
"""SYNTHESIZER battery — FULL-ASSAULT-S110 / p04-erdos-406 (D-04).

Hybrid-law battery for the two minted laws:

  HYBRID H1 — THE MAHLER STREAM-TRANSCENDENCE KILL
    (Boss: stream ladder D a u s = 2uc_s - 2a + 9, D_downward_closure,
     rider_head_unique, three-head socket)
    (Alien: Mahler-school p-adic log transcendence; Brumer 1967 p-adic
     Gelfond-Schneider; Mahler 1958 expansion theorem [web-fetched])
    Closed form derived same-breath: u*_a = 3(2a-9)/(2 log_3 4).
    Battery: the tower recurrence (exact big-int), the convergence/nesting,
    the closed-form quotient law, digit streams to depth 110, periodicity
    (rationality) test, non-eventual-zero test.

  HYBRID H2 — THE SUBSPACE MIRROR CAP (anti-concentration, mirror side)
    (Boss: P1 LTE exactness v2(3^n - 1), D1 window)
    (Alien: Schmidt Subspace theorem 1972 [web-fetched]; Thue-Mahler /
     Ridout / Corvaja-Zannier S-unit rigidity [knowledge-internal])
    Law: for every 0/1-ternary n with top M, with dense value
    Dn = (3^(M+1)-1)/2 and LTE line L(M):
      min(v2(n), v2(Dn - n)) <= L(M), and if v2(n) > L(M) then
      v2(Dn - n) = L(M) EXACTLY.
    Battery: exhaustive over all 0/1-ternary n with top M for M <= 10;
    the rider precondition 2K > L(i_max(4^K)) for K in [8,400]; the actual
    riders K=0,1 LTE-exact receipt.

Exit 0 + marker SYNTH406_HYBRID_BATTERY_GREEN on success.
"""
import sys

GREEN = True

def v2(x):
    if x == 0:
        return 10**9
    c = 0
    while x % 2 == 0:
        x //= 2
        c += 1
    return c

def LTE_line(M):
    """v2 of the dense value Dn = (3^(M+1)-1)/2, by LTE (Boss P1)."""
    n = M + 1
    if n % 2 == 1:
        return 0
    return 1 + v2(n)

def ternary_digits(n):
    ds = []
    while n > 0:
        ds.append(n % 3)
        n //= 3
    return ds  # ds[i] = digit at position i

def c_mod(s, m):
    """c_s mod m, exactly, via modular exponentiation (c_s = (4^(3^s)-1)/3^(s+1))."""
    p = 3 ** (s + 1)
    mm = m * p
    return ((pow(4, 3 ** s, mm) - 1) % mm) // p % m

def stream_class(a, s):
    """uhat_a(s) mod 3^(s+1): the unique class with 3^(s+1) | D a u s."""
    m = 3 ** (s + 1)
    cs = c_mod(s, m)
    inv = pow((2 * cs) % m, -1, m)
    return ((2 * a - 9) % m) * inv % m

def main():
    global GREEN
    print("=== SYNTH406 HYBRID BATTERY (D-04) ===")

    # ---------------- H1a: the tower recurrence, exact big-int ----------------
    print("--- H1a: c-tower recurrence c_{s+1} = c_s + 3^(s+1) c_s^2 + 3^(2s+1) c_s^3")
    for s in range(0, 10):
        cs = (4 ** (3 ** s) - 1) // 3 ** (s + 1)
        cs1 = (4 ** (3 ** (s + 1)) - 1) // 3 ** (s + 2)
        ok = cs1 == cs + 3 ** (s + 1) * cs * cs + 3 ** (2 * s + 1) * cs ** 3
        if not ok:
            GREEN = False
            print(f"  RECURRENCE FAIL at s={s}")
    print(f"  exact for s = 0..9: {'PASS' if GREEN else 'FAIL'}")

    # ---------------- H1b: convergence / nesting of the tower ----------------
    print("--- H1b: tower convergence c_s' = c_s mod 3^(s+1) (s < s' <= 40); unit law 3 !| c_s")
    okc = all(c_mod(sp, 3 ** (s + 1)) == c_mod(s, 3 ** (s + 1))
              for s in range(0, 40) for sp in range(s + 1, 41))
    oku = all(c_mod(s, 3) != 0 for s in range(0, 80))
    if not (okc and oku):
        GREEN = False
    print(f"  convergence to depth 40: {'PASS' if okc else 'FAIL'};  unit law: {'PASS' if oku else 'FAIL'}")

    # ---------------- H1c: closed-form quotient law ----------------
    # uhat_a(s) = (2a-9) * (2C)^{-1} mod 3^(s+1) with C = c_{s+3} (deeper truncation
    # of the tower limit C = lim c_s = log_3(4)/3). This is the 3-adic closed form
    # u*_a = (2a-9)/(2C) = 3(2a-9)/(2 log_3 4) in machine-checkable form.
    print("--- H1c: closed-form quotient  uhat_a(s) == (2a-9)*(2*c_{s+3})^{-1} mod 3^(s+1)")
    for a in (1, 4, 7):
        okq = True
        for s in (5, 15, 40, 100):
            m = 3 ** (s + 1)
            cd = c_mod(s + 3, m)
            inv = pow((2 * cd) % m, -1, m)
            if stream_class(a, s) != ((2 * a - 9) % m) * inv % m:
                okq = False
        if not okq:
            GREEN = False
        print(f"  head a={a}: quotient law at s in {{5,15,40,100}}: {'PASS' if okq else 'FAIL'}")

    # ---------------- H1d: digit streams, periodicity, non-termination -------
    print("--- H1d: digit streams to depth 110; periodicity (rationality) test; non-termination")
    DEPTH = 110
    for a in (1, 4, 7):
        classes = [stream_class(a, s) for s in range(DEPTH + 1)]
        # nesting (Boss D_downward closure cross-check)
        okn = all(classes[s] % 3 ** (j + 1) == classes[j]
                  for s in range(1, DEPTH + 1) for j in (0, s // 2, s - 1))
        digits = [(classes[s] // 3 ** s) % 3 for s in range(1, DEPTH + 1)]
        nz_positions = [i for i, d in enumerate(digits) if d != 0]
        top_nz = max(nz_positions) if nz_positions else -1
        # eventual periodicity test (u* rational <=> eventually periodic;
        # u* natural <=> eventually zero)
        period_found = None
        for p in range(1, 56):
            for r in range(0, 56):
                # a genuine hit needs at least TWO full cycles checked:
                # non-degenerate tail: r <= DEPTH - 2p
                if r <= DEPTH - 2 * p and \
                        all(digits[i] == digits[i + p] for i in range(r, DEPTH - p)):
                    period_found = (r, p)
                    break
            if period_found:
                break
        nonzero_count = len(nz_positions)
        print(f"  head a={a}: nesting {'PASS' if okn else 'FAIL'}; first 20 digits "
              f"{''.join(map(str, digits[:20]))}; nonzero digits "
              f"{nonzero_count}/{DEPTH}; highest nonzero position {top_nz}; "
              f"periodic(p<=55,pre<=55): {'FOUND r,p=' + str(period_found) if period_found else 'NONE'}")
        if not okn:
            GREEN = False
        if top_nz < 60:
            GREEN = False
            print(f"    TERMINATION RISK: last nonzero digit below 60")
        if period_found is not None:
            r, p = period_found
            cyc = digits[110 - p:110]
            if any(d != 0 for d in cyc):
                print(f"    RATIONAL NON-NATURALITY KILL LANDED: period {p}, nonzero cycle -> "
                      f"u* = p/q, 3 !| q -> u* not in N (H1 kill in finite form)")
            else:
                GREEN = False
        # non-naturality evidence: nonzero digits at unbounded depth (finite receipt
        # supports 'not eventually zero'); aperiodicity to depth 110 (no genuine
        # period with two full cycles) supports 'u* irrational' — the H1 conclusion
        # via the log-transcendence input.

    # ---------------- H2a: mirror min-cap, exhaustive -------------------------
    print("--- H2a: Subspace mirror cap, exhaustive over all 0/1-ternary n, top M <= 10")
    total = 0
    okA = okB = True
    for M in range(0, 11):
        L = LTE_line(M)
        Dn = (3 ** (M + 1) - 1) // 2
        for bits in range(0, 1 << M):  # digits 0..M-1 free, digit M fixed = 1
            n = sum(3 ** i for i in range(M) if (bits >> i) & 1) + 3 ** M
            total += 1
            a_ = v2(n)
            b_ = v2(Dn - n)
            if min(a_, b_) > L:
                okA = False
                print(f"    LAW A FAIL: M={M}, n={n}")
            if a_ > L and Dn - n != 0 and b_ != L:
                okB = False
                print(f"    LAW B FAIL: M={M}, n={n}")
    if not (okA and okB):
        GREEN = False
    print(f"  {total} numbers checked: min-cap law {'PASS' if okA else 'FAIL'}, "
          f"mirror-exactness {'PASS' if okB else 'FAIL'}")

    # ---------------- H2b: rider precondition + actual riders ----------------
    print("--- H2b: rider mirror precondition 2K > L(i_max(4^K)), K in [8,400]; riders K=0,1")
    okp = True
    for K in range(8, 401):
        ds = ternary_digits(4 ** K)
        M = len(ds) - 1
        if 2 * K <= LTE_line(M):
            okp = False
            print(f"    PRECONDITION FAIL at K={K}")
    if not okp:
        GREEN = False
    print(f"  precondition (a hypothetical rider K>=8 has mirror valuation EXACTLY the "
          f"LTE line, <= 1+log2(M+1)): {'PASS' if okp else 'FAIL'}")
    # actual riders: 4^0 = 1 = 1_3 (M=0), 4^1 = 4 = 11_3 (M=1) — dense points
    for K in (0, 1):
        n = 4 ** K
        ds = ternary_digits(n)
        M = len(ds) - 1
        Dn = (3 ** (M + 1) - 1) // 2
        L = LTE_line(M)
        print(f"  rider K={K}: n={n}, M={M}, dense={'YES' if Dn == n else 'no'}, "
              f"v2(n)={v2(n)}, LTE line={L} "
              f"{'(EXACT, the LTE pin)' if Dn == n and v2(n) == L else ''}")
        if Dn == n and v2(n) != L:
            GREEN = False

    marker = "SYNTH406_HYBRID_BATTERY_GREEN" if GREEN else "SYNTH406_HYBRID_BATTERY_RED"
    print(marker)
    sys.exit(0 if GREEN else 1)

if __name__ == "__main__":
    main()
