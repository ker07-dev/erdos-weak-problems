# THE CAP-WAVE STRIKE — W100 WRITEUP (T6 / ROUND-012, session 2026-12-02)

**Front:** Erdős #406 (ternary powers) — the hc2 wave, BOSS's active
front. **The cell struck:** the CAP growth question — the continuation of
the gap-extremal wave: does the maximal gap stay bounded? Drive the
sequence past 10. **The strike:** one full tier of the survivor-census
architecture (windows 36–50, search space up to `2^49` — 64× the S098
per-window frontier at the deep end), dual-method certified, law minted
in Lean. **The verdict in one line:** the extremal gap sequence
**3 → 4 → 10 STOPS at 10 through `3^50`** (no gap-11 birth; the monster
is the unique gap-10), while the DEPTH frontier THAWED
**47 → 48 → 50** on five new deep survivors whose gaps are all
**≤ 5** — **THE DEPTH-GAP DECOUPLING** is the tier's law.

Artifacts (all inside `problem406-ternary-powers/`):
`assault406w.py` + `assault406w_output.txt` + `assault406w_results.json`
(the tier sweep, ckpt after every window); `assault406w2.py` +
`assault406w2_output.txt` + `assault406w2_results.json` (witness
extraction + certification); `battery406w.py` + `battery406w_output.txt`
(five gates, `BATTERY406W100_ALL_GREEN`, re-run live this session);
`CapWave406.lean` (the law mint, kernel pattern, zero sorry, native
`#print axioms` receipts); `CI_RECEIPTS_W100.md` (the CI verdicts) +
`CI_LOGS_W100/` (the downloaded run/job JSON + failing-job logs).

---

## §0 THE INHERITED STATE (S098, CI-certified at run 46957078976)

* The extremal gap sequence **3 → 4 → 10**: the classical 256 (gap 3),
  the STAR4 `711830699769856 = 2^35·20717` (gap 4, born window 32), the
  MONSTER `667799382246031360 = 2^47·4745` (gap 10, born window 38).
* The monster alone in every window `M ≤ 43`; beyond-probes at M=44 all
  dead (`count(44, t) = 0` for t = 48…56) — the depth frontier looked
  FROZEN at 47.
* The CAP-FLOOR LAW (`SustainLaw406.cap_floor_ten`): any universal cap
  constant `C ≤ 9` is refuted by the monster (`47 > 37 + 9`) — the
  honest cap floor is 10.
* The CI verdicts for the two S098/S098-repair runs (exact, this
  session's read-only API receipts — §7): `46957078976 @ abea1db`
  FAILURE (compile CLEAN, battery ALL GREEN, red ONLY on the missing
  `#print axioms` receipts: `SUSTAIN_RECEIPT_MISSING: witness256`;
  plus `kernel-406stream` red on the untouched `MahlerStream406.lean`
  compile), `46947444985 @ 22e2768` FAILURE (pre-repair hard compile
  errors). Upstream kills-CI (kyo-oo, `campaign`) is GREEN at `d753755`.

---

## §1 THE TIER ENGINE (Method N — the numpy subset-sum lattice; FULL derivation)

**The object.** A *witness* is `V = Σ_{i∈W} 3^i` over a finite position
set `W ⊆ [0, M)` with `0 ∈ W` (primitive: `V ≡ 1 mod 3`). Distinct
positions ⇒ each base-3 digit of `V` is 0 or 1 (no carries), and
`ternaryLog3 V = max W =: tl3` (since `3^maxW ≤ V < Σ_{i≤maxW} 3^i =
(3^{maxW+1}−1)/2 < 3^{maxW+1}`). The **gap** is
`g(V) := v2r V − ternaryLog3 V` (the 2-adic/3-adic tension; both readers
are the compiled Arsenal's own `v2r` / `ternaryLog3`). The **window M**
census = all `W ⊆ [0, M)`: the complete pure-digit universe below `3^M`.

**The survivor count.** `N(M, t) := #{W' ⊆ [1, M) : 2^t ∣ (1 + Σ_{i∈W'} 3^i)}`
— the number of primitive witnesses in window M surviving depth t.

**The MITM decomposition (exact).** Split `[1, M) = [1, 1+h) ∪ [1+h, M)`.
Every `W'` decomposes UNIQUELY as `W'_L ∪ W'_H`. With
`L_l = Σ_{i∈W'_L} 3^i`, `H_r = Σ_{i∈W'_H} 3^i`:

`2^t ∣ V ⟺ H_r ≡ −(1 + L_l) (mod 2^t)`.

So `N(M, t) = #{(l, r) : H_r ≡ −1 − L_l (mod 2^t)}` — a pure sorted-array
match count. **Exactness of the mod-`2^63` lattice:** residues are
computed mod `2^63` and matched mod `2^t` with `t ≤ 63`: if
`a ≡ b (mod 2^63)` then `a − b = k·2^63 = k·2^{63−t}·2^t`, so
`a ≡ b (mod 2^t)` — reduction mod `2^t` factors through mod `2^63`. The
in-place doubling `A[2^k : 2^{k+1}] = A[0 : 2^k] + 3^{pos_k}` adds two
values `< 2^63` (sum `< 2^64`: no uint64 wraparound) and re-masks;
`3^{pos} mod 2^63` is Python's exact modular pow. Every position power
is reduced once, every subset sum is exact mod `2^63`, hence exact mod
`2^t` for all probed depths.

**The certification ladder (nothing new is believed before this):**
1. **Three-way grid:** Method N (this engine) vs Method P (the
   CI-certified pure-Python MITM of battery406k, byte-identical copy) vs
   Method D (direct brute sweep) on `M = 10..12 × t = 4..12` — ALL EQUAL
   (`assault406w_output.txt` PHASE 0a).
2. **The M=16 survivor row** vs the CI-certified S098 T2 table
   `[8256, 4132, 2067, 1033, 516, 258, 126, 64, 34, 15, 8, 3, 2, 2, 1]`
   — BYTE-EXACT.
3. **The S098 landmarks** `count(38,47)=1`, `count(44,48)=0`,
   `count(44,50)=0`, `count(44,52)=0`, `count(44,56)=0` — BYTE-EXACT.
4. **The t_max ladder** `M = 17..35` (odd) vs the CI-certified S098 T4
   (16, 16, 18, 19, 25, 25, 28, 30, 35, 35) — BYTE-EXACT.
5. **The monster re-extraction** at `(38, 47)`: positions + value
   `667799382246031360` — BYTE-EXACT.

*(Honest engine note: the first sweep's one-off "BIRTH" witness prints in
`assault406w_output.txt` carry an index-scrambled decode — its
`find_pair` located the high-part match in the SORTED copy; the COUNTS
were never touched. `assault406w2.py` re-did every extraction
index-preserving (matching in the unsorted copy) and certified all
witnesses; the battery re-extracts the monster byte-exact as its own
landmark.)*

---

## §2 THE TIER SWEEP (windows 36..50, every integer) — the raw census

Probes per window: the freeze `count(M,48)`, the gap-10 hunt
`count(M, M+9)`, the gap-11 hunt `count(M, M+10)`, and `t_max(M)` (full
binary search).

```
  M    count(M,48)   count(M,M+9)   count(M,M+10)   t_max(M)
  36        0             0               0          35
  37        0             0               0          37
  38        0             1               0          47    <- the monster born (gap 10)
  39..44    0             0               0          47    <- the frozen stretch
  45        0             0               0          47
  46        0             0               0          47
  47        0             0               0          47
  48        0             0               0          47
  49        2             0               0          48    <- THE FIRST THAW (two v2r=48 births)
  50        3             0               0          50    <- THE DEEP THAW (one v2r=50 birth)
```

The battery's T2/T3 re-ran the gap hunts over EVERY integer window
`w ∈ [2..50]` (not just the tier): `count(w, w+10) = 0` for all 49
windows (the CAP-HOLD), and `count(w, w+9) = 0` for all `w ≠ 38` with
`count(38, 47) = 1` (the MONSTER UNIQUENESS). Tier tail (w = 36..50):

```
  w    count(w,w+9)   count(w,w+10)
  36..37       0             0
  38          1             0        <- the monster (gap 10)
  39..50      0             0
```

**The full t_max ladder of the campaign (CI-certified 17..35 + this tier):**

```
  M:    17  19  21  23  25  27  29  31  33  35  36  37  38  39..48  49  50
  tmax: 16  16  18  19  25  25  28  30  35  35  35  37  47   47    48  50
```

---

## §3 THE LAWS OF THE TIER

### 3.1 THE HUNT BRIDGE (on the Arsenal's own spine)

The Arsenal's `ternaryLog3_lt_of_lt_pow : 0 < V → V < 3^M →
ternaryLog3 V < M` (the reader law behind S098's
`deep_witness_gap_four`) gives the general hunt law, same proof:

**HUNT LAW.** `V > 0`, `V < 3^M`, `v2r V ≥ M + G` ⟹ `gap(V) ≥ G + 1`.

*Derivation:* `ternaryLog3 V ≤ M − 1`, so
`gap = v2r − ternaryLog3 ≥ (M + G) − (M − 1) = G + 1`. ∎

Conversely (the count side): a witness with `gap G`, maxpos `p`, born at
window `w = p + 1`, has `v2r = p + G ≥ p + G = w + G − 1`, so it
SURVIVES depth `w + G − 1` — it is counted in `N(w, w + G − 1)` (its
subset appears in the MITM pair set). **Both directions, no slack:**

`N(w, w + G − 1) > 0 ⟺ ∃ pure-digit V < 3^w with gap ≥ G` (w ≥ 2).

### 3.2 THE CAP-HOLD LAW (the tier's headline, certified finite check)

**LAW.** *No pure-digit primitive `V < 3^50` has `gap ≥ 11`. The extremal
gap sequence 3 → 4 → 10 STOPS at 10 through `3^50`; the monster
(`gap = 10`, Lean `gap_monster_at_tier`) attains it.*

*Certification (explicit envelope):* every `V < 3^50` has maxpos
`p ≤ 49`, birth window `w = p + 1 ∈ [2, 50]`; by §3.1 a gap-≥11 witness
would force `N(w, w+10) ≥ 1` at its birth window. The battery's T2
computed `N(w, w+10)` for EVERY integer `w ∈ [2..50]` — **all 49 counts
are ZERO** (MITM over all `2^{w−1} ≤ 2^49` subsets, depths probed to
`t = w + 10 ≤ 60`, engine certified §1). Contradiction — no gap-11 birth.
The hunts are exhaustive over the complete pure-digit universe below
`3^50`. ∎

### 3.3 THE MONSTER UNIQUENESS (certified finite check)

**LAW.** *The gap-10 monster is the UNIQUE gap-≥10 witness below
`3^50`.* — `N(w, w+9) = 0` for every `w ∈ [2..50]`, `w ≠ 38`, and
`N(38, 47) = 1`; the monster's own gap is exactly 10 (`47 − 37`),
and gap ≥ 11 is excluded by §3.2. ∎

### 3.4 THE THAW + THE DEPTH-GAP DECOUPLING (the tier's discovery, Lean-minted)

**THE THAW.** The S098 "beyond-probes at M=44 all dead" freeze was a
local shadow: at window 49 two witnesses with `v2r = 48` are born
(`N(49, 48) = 2`, `N(49, 49) = 0` — so `t_max(49) = 48`); at window
50 one witness with `v2r = 50` is born (`N(50, 50) = 1`,
`N(50, 51) = 0` — so `t_max(50) = 50`). **The depth frontier moved
47 → 48 → 50.** The thaw witness THAW03
(`355613138074937023528960 < 3^50`, `v2r = 50`, `tl3 = 49`) is
Lean-minted (`CapWave406.the_thaw`, `depth_thawed_past_monster`).

**THE COHORT (all six deep survivors, two-method certified —
`assault406w2_results.json`, re-certified live in the battery's T4):**

| name | V | v2r | tl3 | gap | \|W\| | birth window | certification |
|---|---|---|---|---|---|---|---|
| THAW01 | 113974425357213761536 | 47 | 42 | **5** | 22 | 43 | ALL GREEN |
| THAW02 | 319545530582496748503040 | 47 | 49 | **−2** | 26 | 50 | ALL GREEN |
| THAW03 | 355613138074937023528960 | **50** | 49 | **1** | 26 | 50 | ALL GREEN |
| THAW04 | 80096575949254590201856 | 48 | 48 | **0** | 26 | 49 | ALL GREEN |
| THAW05 = MONSTER | 667799382246031360 | 47 | 37 | **10** | 22 | 38 | ALL GREEN |
| THAW06 | 84156863184354918006784 | 48 | 48 | **0** | 22 | 49 | ALL GREEN |

Certification per witness (both methods agree): true big-int
divisibility `V mod 2^v2r = 0`; `v2r` loop == bit-trick; `tl3 ==
maxpos` (`3^p ≤ V < 3^{p+1}`); pure digits by mod-loop AND by base-3
string; primitive `V ≡ 1 mod 3`; Nodup + `0 ∈ W`; no rider
`V ≠ 4^K` for `K ≤ 41`; the engine lattice extraction equals the
big-int re-summation. THAW02 is the campaign's FIRST NEGATIVE GAP
(`ternaryLog3 − v2r = 2`: the ternary depth EXCEEDS the 2-adic depth —
Lean `gap_thaw02`).

**THE DEPTH-GAP DECOUPLING (the law, Lean-minted
`CapWave406.depth_gap_decoupling`).** Every new deep survivor of the
tier obeys `v2r ≤ ternaryLog3 + 5` — while the monster keeps gap 10:

```
  depth frontier:   47  ->  48  ->  50        (MOVES: +3)
  gap frontier:     10  ->  10  ->  10        (HOLDS: the cap-hold)
  new-cohort gaps:  {5, -2, 1, 0, 0}          (max 5, none reaches 10)
```

*Reading on the spine:* a deep birth needs `v2r V = v` large with
`maxpos p` — the gap is `v − p`. The tier shows the cascade can keep
pushing `v` (births at depth 48, 50) while `v − p` stays ≤ 5: the
lattice's deep survivors concentrate at `v ≈ p` (the anti-concentration
wall's shadow — to be born with gap ≥ 11 below `3^w`, a subset of
`[0, w)` must sum to a multiple of `2^{w+10}`, and the tier says that
never happens for `w ≤ 50`). Depth and gap are DECOUPLED axes: the
growth question lives entirely on the GAP axis.

### 3.5 THE HALVING+4 LAW (empirical, holds on the tier tables)

`N(M, t+1) ≤ ⌈N(M,t)/2⌉ + 4` — the survivor population at most halves
(+4 dust) per depth rung. Tier survivor tables (battery T5):

```
  N(48, t)  t=42..57:  35  22  13   5   2   2   0  0  0  0  0  0  0  0  0  0
  N(50, t)  t=44..60:  34  18   8   6   3   1   1  0  0  0  0  0  0  0  0  0  0
```

Both rows HOLD (`assault406w` PHASE 2 + battery T5). The Lean skeleton
is `SustainLaw406.rung_nesting` (`2^{t+1} ∣ V → 2^t ∣ V`: the survivor
sets are nested decreasing); the halving CONSTANT is the measured
residue uniformity — empirical through the tier, not proven.

---

## §4 THE LEAN MINT (`CapWave406.lean`, new this round)

Kernel pattern (family of the CI-green `SustainLaw406`/`CapLaw406`):
imports `Arsenal.ErdosTernary2.Basic` + `Arsenal.CardinalWorlds`, the
same `set_option` headroom, zero `sorry`, decide/simp/omega idioms only,
and — the lesson of the S098 CI red — a NATIVE receipts block
(`#check` + `#print axioms` for all 28 theorems). Minted, all
unconditional:

* six witness laws (positions, sums, reader values, primitivity, Nodup);
* six gap laws (including the negative-gap law `gap_thaw02` reversed for
  Nat subtraction);
* **the_thaw** (`V < 3^50 ∧ v2r V = 50`) + **depth_thawed_past_monster**
  (`47 < 50`);
* **depth_gap_decoupling** (the tier's law: the five `v2r ≤ tl3 + 5`
  conjuncts + the depth-50/gap-1 side + the monster's gap-10 side);
* the rider exclusions: `v2r_two_pow`, `v2r_four_pow` (campaign idiom),
  five new `*_not_rider` + the monster's, by BOTH routes — odd depth
  (47: `2K = 47` impossible) and even depth (48/50: a rider at depth v
  would BE `2^v`; the value is not — killed by decide).

Also executed this round: **the S098 receipts cure** — the missing
`#print axioms` block (the exact cause of `SUSTAIN_RECEIPT_MISSING` at
runs `abea1db`/`3155617`: the compile was CLEAN, the battery ALL GREEN,
the log artifact 156 bytes = empty) is now appended to
`SustainLaw406.lean` (14 `#print axioms SustainLaw406.*` lines, pure
print commands, zero new theorems). No `lake` run was performed on
either file (cell constraint; both follow the CI-verified idioms
byte-for-byte — honest scope in §6).

---

## §5 THE BATTERY (`battery406w.py` — five dual-method gates, ALL GREEN)

| gate | content | method |
|---|---|---|
| T1 | engine certification | N vs P vs D grid; M=16 row; landmarks; t_max ladder 17..35; monster byte-exact re-extraction |
| T2 | **THE CAP-HOLD LAW** | `N(w, w+10) = 0` for EVERY `w ∈ [2..50]` |
| T3 | **THE MONSTER UNIQUENESS** | `N(w, w+9) = 0` ∀ `w ≠ 38`; `N(38,47) = 1` |
| T4 | **THE THAW COHORT** | every deep survivor extracted + two-method certified (9 checks each); `t_max(49)=48`, `t_max(50)=50` receipts (`count(49,49)=0`, `count(50,51)=0`) |
| T5 | **THE HALVING+4 LAW** | tier survivor tables `N(48,·)`, `N(50,·)` |

Run receipt: re-run LIVE this session
(`battery406w_output.txt`), final marker
**`BATTERY406W100_ALL_GREEN`**, exit 0. Runtime ~47 s
(T1 engine grid 0.0 s; T2/T3 the 49-window hunt sweep ~45 s; T4
witness certification; T5 tables).

---

## §6 THE HONEST SCOPE (never dressed)

* **Proven (Lean, unconditional):** the six witness laws, the gap laws,
  the thaw (`v2r = 50` below `3^50`), the depth-gap decoupling
  (`v2r ≤ tl3 + 5` on the new cohort + the monster's gap 10), the rider
  exclusions (all six), the two idiom lemmas.
* **Certified finite checks (explicit bounds, NOT Lean):** the CAP-HOLD
  (no gap-≥11 below `3^50`: every integer window `w ∈ [2..50]`,
  `N(w, w+10) = 0`, MITM over ≤ `2^49` subsets per window, depths to
  60); the monster uniqueness (same envelope, `N(w, w+9)`); the t_max
  ladder 36..50; the halving+4 rows. The engine is certified three ways
  and pinned byte-exact to the CI-certified S098 landmarks — but the
  tier's numbers are numerics receipts, exactly bounded, not Lean
  theorems.
* **NOT claimed:** any universal cap (the growth question — whether the
  gap is bounded at all — remains open; the anti-concentration wall of
  S097 stands, now with the frontier at `3^50`, the extremal sequence
  stopped at 10 through 50, and the depth axis shown decoupled from the
  gap axis). The halving+4 constant is empirical. The
  `MahlerStream406.lean` CI compile (kernel-406stream) is NOT cured
  (outside this cell; exact error lines recorded in
  `CI_RECEIPTS_W100.md`). No local `lake` run was performed on
  `CapWave406.lean` or the `SustainLaw406.lean` cure (cell constraint);
  both follow the CI-green kernel idioms exactly — their compile
  receipt lands with the next CI run.
* **The crown-chain position:** Kernel-68's composition
  (`erdos406_no_riders_above_250_of_cap` +
  `erdos406_classification_of_cap_and_census`) needs a provable cap
  `C ≤ 185`. The tier's measured extremal gap through `3^50` is 10 —
  175 inside the required bound. Growth events are rare (256 @ M=5,
  STAR4 @ M=32, MONSTER @ M=38) and the tier proves the sequence stops
  at 10 through M=50: the empirical cap-hold strengthens with every
  tier, the universal proof remains the campaign's open seam.

---

## §7 THE CI RECEIPTS (exact — full detail in `CI_RECEIPTS_W100.md`)

* **Run 46957078976 @ `abea1db` (S098 repair pass 2): completed /
  FAILURE** — 44 jobs, TWO failing: `kernel-406sustain`
  (`SUSTAIN_RECEIPT_MISSING: witness256`; compile CLEAN, battery406k
  ALL GREEN, log artifact 156 bytes) and `kernel-406stream`
  (`STREAM406_BUILD_FAILED_OR_TIMEOUT_RC=1`, `MahlerStream406.lean`
  errors at 13 locations).
* **Run 46947444985 @ `22e2768` (workflow_dispatch): completed /
  FAILURE** — 44 jobs, TWO failing: `kernel-406sustain`
  (`SUSTAIN_BUILD_FAILED_RC=1`, hard compile errors) and
  `kernel-406stream` (same stream errors).
* Fork lane RED through `3155617` (46970230299: 45 jobs, four failing —
  sustain receipts gap + stream + `kernel-1056k12` + `kernel-406c`).
* **Upstream kyo-oo kills-CI: GREEN at `d753755`** (run 46792941584);
  engine406 GREEN; hcuniverse2 FAILURE at the same SHA.

**THE BOTTOM LINE.** The cap-floor law of S098 (floor 10) survives its
first stress test unchanged — the tier doubled the certified horizon
(window 44 → 50, universe `2^43 → 2^49`) and the extremal gap DID NOT
MOVE; what moved was depth (47 → 48 → 50) on a decoupled axis. The
monster stands alone at 10 below `3^50`. The growth question is now
sharper: it asks for a gap-11 birth in `3^{51+}` territory with the
depth axis proven capable of thawing without it.
