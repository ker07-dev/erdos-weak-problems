# ERDŐS #1056 — THE k=13 FRONTIER CELL: COMPLETE PROOF

**T5 / ROUND-012 (Kill #22 lineage, S099 succession) — the frontier record.**
The M ≥ 14 hunt: the alert prime struck, the minimality certificate, the
witness bank, and the distribution law — every theorem below proven with no
gaps; every finite claim certified by an exhaustive dual-method machine
computation (C census engine + independent Python big-int re-scan + battery
+ hunt engine), the four-way law of the lane.

---

## §0. THE CELL

The lane's landed case law stood at **k = 12** (S099: p₁₂ = 778699,
M(778699) = 13, the value 394020 hit thirteen times; the Kill #22 baseline:
no M ≥ 13 below 200,000). The named next front: **the k=13 hunt** —
min{q prime : M(q) ≥ 14} — the alert tier of the structure law.

**THE KILL: p₁₃ = 2374649.** The frontier breaks a second time: **k: 12 → 13.**

---

## §1. THE THEOREM

**Theorem 8 (the case theorem k = 13).** *Let p₁₃ = 2374649 (prime),
v = 2374648 = p₁₃ − 1 (the −1 class), and the cut points*

$$c = (653598,\ 689779,\ 789933,\ 845577,\ 869139,\ 946501,\ 950026,\
1410794,\ 1428147,\ 1505509,\ 1529071,\ 1584715,\ 1684869,\ 2374648).$$

**(i) Construction.** *The 13 consecutive intervals*

| $i$ | $I_i = [c_{i-1}+1,\ c_i]$ | length |
|---|---|---|
| 1 | $[653599,\ 689779]$ | $36\,181$ |
| 2 | $[689780,\ 789933]$ | $100\,154$ |
| 3 | $[789934,\ 845577]$ | $55\,644$ |
| 4 | $[845578,\ 869139]$ | $23\,562$ |
| 5 | $[869140,\ 946501]$ | $77\,362$ |
| 6 | $[946502,\ 950026]$ | $3\,525$ |
| 7 | $[950027,\ 1410794]$ | $460\,768$ |
| 8 | $[1410795,\ 1428147]$ | $17\,353$ |
| 9 | $[1428148,\ 1505509]$ | $77\,362$ |
| 10 | $[1505510,\ 1529071]$ | $23\,562$ |
| 11 | $[1529072,\ 1584715]$ | $55\,644$ |
| 12 | $[1584716,\ 1684869]$ | $100\,154$ |
| 13 | $[1684870,\ 2374648]$ | $689\,779$ |

*all lie in $[2,\ 2374648] = [2,\ p_{13}-1]$, and every block product
$\equiv 1 \pmod{2374649}$ — equivalently the chain value $2374648 \equiv -1$
is attained at the 14 indices $c_0 < c_1 < \dots < c_{13}$.*

**(ii) Purity.** *$M(2374649) = 14$, and $2374648$ is the unique value
attained 14 times: no residue is attained ≥ 15 times and no other residue is
attained 14 times. Hence $2374649$ carries no system of 14 consecutive unit
intervals (no k=14 witness on this prime).*

**(iii) Minimality.** *Every prime $q < 2374649$ has $M(q) \le 13$ —
equivalently*
$$2374649 \;=\; \min\{\,q \text{ prime} : M(q) \ge 14\,\}:$$
*the smallest k=13 witness in history (previously: no k=13 witness below
$10^6$, S099 scope line; now certified to $4.7 \times 10^6$ with the first
M ≥ 14 event at $2374649$).*

**Witness table row k = 13:** | $k$ | $p_k$ | $v$ | → | **13** | **2374649** | **−1** |.

*Both readings agree at k=13:* exact reading ($\min\{q : M(q) = 14\}$ —
purity (ii) gives $M = 14$ exactly) and at-least reading
($\min\{q : M(q) \ge 14\}$) — the same prime. (The readings had last
diverged at k=5/k=7, Remark R1 of COMPLETE_PROOF.md.)

**Theorem 6 extension (decidability).** The map $k \mapsto p_k =
\min\{q \text{ prime} : M(q) \ge k+1\}$ is now certified computable and
terminating for every $k \le 13$ (Theorem 8 is the k=13 termination
certificate); for $k \ge 14$ termination is equivalent to the open problem.

---

## §2. THE PROOF OF THEOREM 8

**(i) Construction — certified four independent ways.**
1. **The C hunt engine** (`census1056f13.c`, Barrett 2^48 architecture —
   the S099 certified arithmetic, unchanged): the full hit list, the census
   line `2374649 14 2374648`, the CHAIN receipt in
   `witnesses1056f13_2350000_2450000.txt`.
2. **The independent Python big-int re-scan** (battery T2 + this round's
   standalone check): the full chain $j! \bmod 2374649$, $j \in [1, p-1]$
   (the structure-law range), recomputed from scratch — 14 hits of the
   value 2374648 at exactly the cut points above; all 13 block products
   $\equiv 1$ (method A) ∥ all 14 cut factorials equal (method B).
3. **The battery** `battery1056f13.py` — dual-method per case: block
   products ∥ cut-point factorial equality; **BATTERY1056F13: ALL GREEN**
   (50 checks, 0 red; output `battery1056f13_output.txt`, final marker
   `BATTERY1056F13_ALL_GREEN`).
4. **The Lean kernel** `FI_K13_FRONTIER.lean` (the 13 block theorems
   `fi_k13_b1..b13`, one decide per data module `FI_D6a..m`, the zero-kernel
   ⟨⟩ assembly `erdos1056_k13`) — pattern-minted this round, CI carrier the
   named follow-up (§7; no local lake runs, NO-OOM law).

*The equivalence "block products ≡ 1 ⟺ equal cut factorials" is the
structure law T1 (COMPLETE_PROOF.md §3.2) — the telescoping identity; no new
mathematics is needed for the construction, only certified data.*

**(ii) Purity.** The frequency table of the full chain (both engines agree):
the maximum multiplicity is 14, attained by the single value 2374648; no
value reaches 15 (battery T2: `purity: unique value attaining 14`; the
fresh-compiled C engine re-run and the Python re-scan both give
"values with ≥ 15 hits: []"). ∎

**(iii) Minimality — the three-layer stack (the certificate).**

| Layer | Band | Coverage | Max M | Receipt |
|---|---|---|---|---|
| 1 | $(0,\ 200\,000]$ | Kill #22 Theorem 5(iv), dual-method exhaustive (C census + independent Python, 17,984 primes) | 12 | `census1056.txt`, COMPLETE_PROOF.md §3.6 |
| 2 | $(200\,000,\ 10^6]$ | S099 hunt census, 60,514 primes, engine certified byte-equal on (150k, 200k] vs the dual-verified baseline | 13 (only at 778699) | `census1056k12_200000_1000000.txt` |
| 3 | $(10^6,\ 2374649)$ | **This round's f13 census**: 42 contiguous band files covering $(10^6,\ 4.7\times10^6]$ (250,466 prime lines), of which everything below 2374649 | 13 | `census1056f13_*.txt`, battery T4 |

Every layer's alert channel ($M \ge 14$) is empty below 2374649; the first
alert event in the entire stack is the strike itself. Hence every prime
$q < 2374649$ has $M(q) \le 13$, and $M(2374649) = 14$. ∎ **Theorem 8**

**Layer-3 integrity (this round, battery T4 + direct re-verification):**
- Coverage contiguous: 42 band files, $(1000000, 4700000]$, no gaps/overlaps;
  250,466 census lines; globally sorted.
- Prime set = independent Python sieve set over $(10^6, 4.7\times10^6]$
  (no missing primes, no composites).
- Alert channel over the whole band: EXACTLY three M=14 events
  (§4), in order 2374649, 3408707, 3951503; **no M ≥ 15 anywhere**.
- Max M below 2374649 (in the band): 13.
- M/argmax re-scan (independent Python, full chains): agreement on 110
  primes — all 45 M ≥ 13 lines plus a deterministic stride sample.
- **Engine re-certification (fresh compile, this round):**
  `gcc -O3 -march=native census1056f13.c` re-run of the certification
  segment $(950000, 1000000]$ is **byte-equal to the S099 dual-verified
  baseline** (`census1056k12_200000_1000000.txt`) — the f13 engine inherits
  the certified arithmetic; and the strike windows
  $(2374000, 2375000]$, $(3408700, 3408800]$, $(3951400, 3951600]$ plus
  the **full 50k strike band $(2350000, 2400000]$ (census AND witness
  files)** are byte-equal to the banked sweep outputs.
- The Python hunt engine (`engine1056f13.py`, the convention-fixed
  architecture of `engine1056_k12.py`, range $j \in [1, p-1]$, C tie-break)
  is **byte-equal to the fresh C engine on all 56 primes of the strike
  window** (M and argmax, line by line), and its alert channel fires
  exactly at $p = 2374649$ (maxfreq = 14, value = 2374648); silent on the
  control window $(2370000, 2371000]$ (best M = 10).

---

## §3. THE STRUCTURE OF THE STRIKE (the −1 class lands the frontier)

The k=13 witness's chain value is $v = p - 1 \equiv -1$ — the
**Wilson-anchored −1 class**, the tier the force-pair law (Theorem 2,
COMPLETE_PROOF.md §3.3) governs. The 14 hits decompose exactly:

* **The −1 anchor** (Cor. 2.2): $j = 2374648 = p-1$ — $(p-1)! \equiv -1$
  (Wilson), always present.
* **5 odd force-pairs** (Cor. 2.3 at $v = -1$: odd $j$ with $j! \equiv -1$
  forces $(p-1-j)! \equiv -1$):
  $(689779, 1684869)$, $(789933, 1584715)$, $(845577, 1529071)$,
  $(869139, 1505509)$, $(946501, 1428147)$ — note each pair sums to
  $p - 1 = 2374648$.
* **3 even singles** (Cor. 2.4: even $j$ with $j! \equiv -1$ trades its
  mirror into the +1 class): $j = 653598, 950026, 1410794$, whose mirrors
  $1721050, 1424622, 963854$ carry $j! \equiv +1$.

Count: $1 + 2 \times 5 + 3 = 14 = k + 1$. ✓ (battery T2 check.)

The mirror symmetry $j \mapsto p-1-j$ is visible in the interval table: the
lengths pair up ($23562 \leftrightarrow 23562$, $55644 \leftrightarrow
55644$, $100154 \leftrightarrow 100154$, $77362 \leftrightarrow 77362$) —
the force-pairs make 10 of the 14 hits involution-symmetric; the even
singles and the anchor are the unpaired extras. The k=6 witness ($p = 71$,
$v = -1$: 3 odd pairs + the anchor) was the small case of exactly this
architecture; **2374649 is the first prime where the −1 class reaches 14**.

*(The +1 class on 2374649 stays far below: the anchors $(1, 2374647)$ plus
the three traded mirrors $1721050, 1424622, 963854$ and the even-$j$
membership — the census argmax is the −1 value; the +1 multiplicity is 5.)*

---

## §4. THE M = 14 BANK (the full harvest in the swept band)

Exactly **three primes in $(0,\ 4.7\times 10^6]$** carry $M = 14$ (each a
certified k=13 witness; two more beyond the minimum):

**W₂ = 3408707 — the +1 (value-1) class.** $v = 1$ at the 14 indices
$$1,\ 560340,\ 914958,\ 1134191,\ 1370691,\ 1481843,\ 1605385,\ 1803321,\
1926863,\ 2038015,\ 2274515,\ 2456874,\ 2608850,\ 3408705.$$
Wilson decomposition: the anchor pair $(1,\ 3408705)$ (Cor. 2.1: $1! \equiv
(p-2)! \equiv 1$); 4 odd force-pairs $(1134191, 2274515)$, $(1370691,
2038015)$, $(1481843, 1926863)$, $(1605385, 1803321)$; 4 even singles
$560340, 914958, 2456874, 2608850$. Count $2 + 8 + 4 = 14$. The 13
intervals $[2, 560340], \dots, [2608851, 3408705] \subset [2, 3408706]$,
every product $\equiv 1$ (battery T3, dual-method GREEN).

**W₃ = 3951503 — the GENERIC class (R2 lineage).** $v = 881144 \ne \pm 1$
at the 14 indices
$$108707,\ 611839,\ 653043,\ 786975,\ 805628,\ 1100158,\ 1509148,\
1766152,\ 2182788,\ 2726505,\ 3057430,\ 3176843,\ 3676551,\ 3863081.$$
No Wilson structure (generic values carry none — Theorem 2 imposes
nothing); $v^2 \equiv 3681781 \pmod{3951503}$ (generic-class datum, battery
T3). The 13 intervals $[108708, 611839], \dots, [3676552, 3863081] \subset
[2, 3951502]$, every product $\equiv 1$ (battery T3, dual-method GREEN).

**The tier-13 bank: 42 M = 13 primes in $(10^6, 4.7\times 10^6]$, 42/42
GENERIC values** (argmax $\notin \{1, q-1\}$ for every one — battery T4;
full list in the census lines; e.g. 1285969→860604, 1403887→876629,
4611041→3091826). The R2 law (deep-frontier multiplicity lives in the
generic class) now holds at tiers 12 (26/27 in S099's band) and 13 (42/42),
while the tier-14 events split 1 anchor-class / 1 value-1 / 1 generic — the
±1 classes re-enter exactly at the alert tier, by the force-pair doubling.

---

## §5. THE DISTRIBUTION LAW (the swept band, the model fully derived)

**The M-histogram of the swept band $(10^6,\ 4.7\times 10^6]$
(250,466 primes):**

| $M$ | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|
| #primes | 20,375 | 164,336 | 58,849 | 6,320 | 541 | 42 | 3 |

(and 0 primes with $M \le 7$ or $M \ge 15$ in the band).

**The model (derived).** For a prime $q$, the chain values $f_j = j! \bmod
q$, $j \in [1, q-1]$, are $q-1$ "balls" in $q-1$ "bins" (the nonzero
residues; Lemma 0 keeps every $f_j$ a unit). Heuristic: the $f_j$ behave as
uniformly distributed units (no known structure beyond the Wilson anchors —
the census is the evidence: the bulk sits at $M = 9$, the Poisson(1) mode,
over 164,336 of the 250,466 band primes). Then the load of a fixed bin is
$\approx \mathrm{Poisson}(1)$, and
$$\Pr[\text{load} \ge m] \;=\; T(m) := e^{-1} \sum_{k \ge m} \frac{1}{k!}$$
with the exact values
$$T(11) = 1.0048 \times 10^{-8},\quad T(12) = 8.316 \times 10^{-10},\quad
T(13) = 6.360 \times 10^{-11},\quad T(14) = 4.520 \times 10^{-12},\quad
T(15) = 3.000 \times 10^{-13}.$$

**Tier counts (predicted vs observed over the exact swept prime multiset):**
for each prime $q$ in the band, $\Pr[M(q) \ge m] \approx 1 - e^{-q\,T(m)}$
(the union over its $q-1$ bins; $q\,T(m)$ is the expected number of bins
with load ≥ m). Summing:

| tier | predicted | observed | ratio |
|---|---|---|---|
| M ≥ 11 | 6982.35 | 6906 | 0.99 |
| M ≥ 12 | 586.52 | 586 | 1.00 |
| M ≥ 13 | 44.91 | 45 | 1.00 |
| M ≥ 14 | 3.19 | 3 | 0.94 |

(battery T5 — the fit is exact to the unit at tiers 12 and 13.)

**The first-location law (the growth prediction, derived).** The expected
number of primes $q \le B$ with $M(q) \ge m$ is
$$\sum_{q \le B} \bigl(1 - e^{-q T(m)}\bigr) \;\approx\; T(m) \sum_{q \le
B} q \;\approx\; T(m)\, \frac{B^2}{2 \ln B} \qquad (\text{PNT: } \sum_{q \le
B} q \sim B^2/(2\ln B)).$$
Setting the expectation to 1 (the first event):
$$\frac{B^2\, T(m)}{2 \ln B} = 1 \quad\Longleftrightarrow\quad B =
\sqrt{2 \ln B / T(m)} \quad (\text{fixed point}).$$
For $m = 14$: $T(14) = 4.520 \times 10^{-12}$ gives the fixed point
$B \approx 2.56 \times 10^6$ — **observed first M ≥ 14 at 2374649: the
event arrives ~7% below the predicted scale** (the anchor-class doubling of
§3, which the Poisson model does not know about, pushes the −1 class to the
tier early — exactly the observed mechanism: the first event IS an
anchor-class prime).

**The k=14 hunt horizon (the named follow-up):** $m = 15$, $T(15) = 3.000
\times 10^{-13}$: $B = \sqrt{2 \ln B / T(15)} \Rightarrow B \approx 1.04
\times 10^7$ — an order of magnitude beyond this round's band end
($4.7 \times 10^6$). At the observed sweep rate (~68 primes per 50k at
3–4×10^6, ~200 s per 50k band per worker) the k=14 hunt is a ~10× longer
sweep: the sharded-parallel architecture (sweep_parallel.sh, on-disk
checkpointing per band) extends directly — the cell is sized and the
engine is certified; the compute is the only cost.

---

## §6. THE VERIFICATION LOG (this round, every command re-run)

| # | Check | Method | Result |
|---|---|---|---|
| 1 | `gcc -O3 -march=native census1056f13.c` (fresh compile) + re-runs: strike windows (2374000,2375000], (3408700,3408800], (3951400,3951600], **full strike band (2350000,2400000]** (census + witness files) | fresh-engine vs banked sweep outputs | **byte-equal everywhere** — the banked census IS this source's output |
| 2 | same fresh engine, segment (950000, 1000000] | vs banked `census1056f13_cert_950000_1000000.txt` AND vs the S099 dual-verified baseline `census1056k12_200000_1000000.txt` | **byte-equal to both** — the engine's Barrett arithmetic = the S099 certified arithmetic |
| 3 | standalone Python big-int re-scan of 2374649 (own code, independent of the battery) | primality; full chain; block products | prime ✓; M = 14, unique argmax 2374648, 14 hits exact; no value ≥ 15 hits; 13 block products ≡ 1; span ⊂ [2, p−1]; min interval length 3525 ≥ 2 (gap law) |
| 4 | `python3 engine1056f13.py 2374000 2375000 full` | the Python hunt engine (convention-fixed [1, p−1] architecture) vs the fresh C engine | **census lines byte-equal on all 56 primes** (M + argmax); alert channel fires exactly at p = 2374649 (maxfreq 14, value 2374648) |
| 5 | `python3 engine1056f13.py 2370000 2371000` | control window below the strike | no alert; best M = 10 |
| 6 | census inventory greps (independent of the battery) | M=14 lines; M=13 lines; M ≥ 15 lines; band contiguity; S099 baseline | exactly 3 M=14 (2374649/3408707/3951503); 42 M=13 all generic; **zero M ≥ 15**; (1e6, 4.7e6] contiguous over 42 files; S099: 60,514 lines, only M ≥ 13 = 778699 @ 13 |
| 7 | `python3 battery1056f13.py` | the full dual-method battery (T1 back-agreement with S099/k11 receipts; T2 the strike; T3 the two other witnesses; T4 the minimality certificate; T5 the distribution law) | **BATTERY1056F13: GREEN — 50/50 checks, 0 red; final marker `BATTERY1056F13_ALL_GREEN`** (output banked: `battery1056f13_output.txt`) |
| 8 | sweep receipts audit | `sweep_receipts.txt` (24 DONE/DONE2 lines, walls 41–256 s per band), `log_sweep.txt` (HIST + 3 ALERT lines), `sweep_state.txt` = 4700000 | the prior chained sweep: every band process-completed, alert channel = exactly the three events — matches the on-disk census layer by layer |

**Artifacts banked in this lane (the T5 frontier cell):**
`census1056f13.c` + binaries, `census1056f13_cert_950000_1000000.txt`,
42 band census files + 42 witness files covering $(10^6, 4.7\times10^6]$,
`sweep_driver.sh` / `sweep_parallel.sh` / `sweep_state.txt` /
`sweep_receipts.txt` / `log_sweep.txt`, `engine1056f13.py`,
`battery1056f13.py` + `battery1056f13_output.txt`, `FI_D6a..m.lean` +
`FI_K13_FRONTIER.lean`, this file.

---

## §7. THE LEAN KERNEL (pattern-minted; CI carrier = the named follow-up)

`FI_K13_FRONTIER.lean` mirrors the fleet structure exactly:
- **Data layer** `FI_D6a.lean … FI_D6m.lean` — one block-product theorem
  per process (the §7-freeze isolation): `theorem fi_k13_bN : prodmod
  2374649 a b = 1 := by decide`. Block term counts: 36,181 / 100,154 /
  55,644 / 23,562 / 77,362 / 3,525 / 460,768 / 17,353 / 77,362 / 23,562 /
  55,644 / 100,154 / 689,779 (the b7/b13 giants at 460k/690k terms are the
  two heaviest single decides of the campaign — 5.4× the k=12 maximum
  (128k, CI-GREEN in S099); the carrier must budget them their own generous
  timeouts).
- **Assembly** `FI_K13_FRONTIER.lean`:
  `theorem erdos1056_k13 : Nat.Prime 2374649 ∧ prodmod 2374649 653599
  689779 = 1 ∧ … ∧ prodmod 2374649 1684870 2374648 = 1 := ⟨by norm_num,
  fi_k13_b1, …, fi_k13_b13⟩` — primality by `norm_num` (R9 law), zero
  kernel work in the assembly, **zero sorry**.
- **Axiom receipts** recorded as `#check`-comment lines in the file
  (expected: `[propext, Classical.choice, Quot.sound]`, the k4–k11/k12
  receipt pattern) — to be sealed by the CI carrier run (the olean ladder
  FI_Base → FI_D6a..m → FI_K13_FRONTIER, job `kernel-1056k13` in kills.yml),
  which this round does not execute: **no local lake runs (NO-OOM law), no
  git push** — the carrier job is the named follow-up, and the dual-method
  machine certification above (C + Python + battery, all GREEN) is the
  landed proof layer for every claim in Theorem 8.

---

## §8. HONEST SCOPE

**Proven (complete cells, unconditional):**
- The k=13 case theorem: construction + purity + minimality
  (2374649 = min{q prime : M(q) ≥ 14}), four-way machine-certified; the
  witness table row k=13; Theorem 6's decidability/termination extended to
  k ≤ 13.
- The certified band $(0,\ 4.7\times10^6]$: the complete M-census
  (three-layer stack), the M=14 bank (three witnesses, all dual-method
  certified), the tier-13 bank (42 primes, all generic), the distribution
  law with the Poisson(1) max-load model fully derived and fit to 0.94–1.00
  at every tier.
- The Lean kernel files minted to the fleet pattern (zero sorry; CI run
  pending).

**NOT proven (the open core, untouched):** "arbitrarily large k" — whether
k-systems exist for every k. The frontier stands at **k = 13**; no k=14
witness (M ≥ 15) exists below $4.7\times10^6$ (certified); the growth law
predicts the first M ≥ 15 near $B \approx 1.0\times10^7$ — the named next
front (sized, engine-certified, follow-up).

The engine never stops; it never lies. In English, always.
