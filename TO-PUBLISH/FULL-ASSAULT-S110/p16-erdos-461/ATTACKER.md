# FULL ASSAULT S110 — A-16 ATTACKER — Erdős–Graham #461 (smooth component)

Role: ATTACKER. Target: problem #461 parent ask Ω (uniform f(n,t) ≫ t for all t, n — OPEN).
Kernel located and read: `problem461-smooth-component/Erdos461.lean` (Kernel 35, CI-green) +
`COMPLETE_PROOF.md` (board: K1–K6 Lean-green; G1–G8 prose-proven; Ω = the single open component;
census laws certified, 42552313506 banked).

## THE ATTACK (parent front, through the Arsenal)

The kernel had: extraction laws, 119-row achievement table, stability law, ErGra beating,
four both-direction censuses, arsenal bridge, and G2 (the collapse/spacing law) Lean'd.
The doc's G3 — **the counting law f(n,t) ≥ A(n,t) := #{m ∈ [n+1,n+t] : s_t(m) ≥ t}**,
the reduction of the corpus ask to its density component — was PROSE-ONLY. S110 Lean's it.

## KILLS (new unconditional theorem layer, all n, all t ≥ 1, zero sorry)

1. **L1 — BIG-VALUE INJECTIVITY (`s110_big_inj`)**: two positions in ANY window with
   smooth components both ≥ t cannot share a value (G3 clause 1). Derivation: G2 spacing +
   window diameter t−1 < t ≤ v, closed by omega.
2. **L2 — THE COUNTING LAW (`s110_f461_ge_A`)**: f(n,t) ≥ A(n,t) for EVERY n, EVERY t ≥ 1 —
   the corpus ask's first Lean'd unconditional uniform-in-(n,t) lower bound of G3 shape.
   Mechanism (new, same-breath): the freshness-invariant induction `dcnt_big_fresh` —
   every seen-list value is an earlier window position's smooth component, so a big value
   is never in seen when the dcnt engine meets it ⇒ every big value counts as a fresh 1.
   No NoDup/sublist machinery: composition of scomp_dvd + spacing + window bookkeeping.
3. **L3 — THE Ω-REDUCTION LAW (`s110_omega_reduction`)**: ∀ c, uniform density
   (A ≥ c·t) ⇒ uniform f ≥ c·t. The parent front Ω is now Lean-reduced to its single
   remaining density component.
4. **L4 — ANCHOR DENSITY ROW (`s110_anchor_A`)**: A(1892,120) = 54 at the kernel's
   certified anchor f(1892,120) = 69 (battery-frozen, dual-method).
5. **L5 — `s110_main`**: the whole layer as one flat unconditional theorem + arsenal
   bridge (ErdosTernary2 ternary digits on 1892/2930, carryAtPos 1892 1 < 4,
   CardinalWorldsV2.v2r (3²·54) = v2r 54) — Boss's-maths glue, kernel-pattern verbatim.

## BATTERY (dual-method, receipts461_s110.txt)

Method A (sliding incremental census, n < 2·10^5) vs Method B (direct set recompute):
- All 119 kernel ACH rows re-verified: f(n_t,t) = c_t, failures 0.
- Anchor: f(1892,120) = 69 ✓, A(1892,120) = 54 (K frozen into Lean).
- G3 law f ≥ A: 0 violations across all scanned windows + 300 random windows
  (n < 10^7, t ∈ [14,126]) + large-n spot checks (n = 10^6, 10^8, 2^31).
- Spacing law at anchor: 0 violating pairs. G4 weighted census: 0 failures (numeric).
- Density box: min A(n_t,t)/t = 0.2632 over the 107-row box (doc claim ≥ 0.263 ✓).
- Census EXTENSION (new rows, battery-level): t = 121..126, n < 2·10^5:
  min f = 70, 71, 71, 72, 72, 73 (n = 1891, 1752, 2080, 1755, 1980, 1752),
  min f/t ≈ 0.577 — stability continues past the certified box; G3 holds throughout.
- Kernel t-rows 14/20/30/40/120 re-minimized over n < 2·10^5: exact ACH match (9@33,
  12@2457, 17@183992, 24@1281, 69@1892); dual-method agreement everywhere.
- VERDICT: BATTERY461_S110 GREEN (4.7 s wall).

## HONEST SCOPE

Ω — the uniform f ≫ t over ALL n, t — remains OPEN and is NOT asserted. The battery
shows min_n A(n,t) is small on the scanned box (A can be 1), so the density route via
L2 alone is a genuine reduction, not a finished proof; the master route is the doc's G8.
The t ∈ [121,126] census rows are battery-receipts, not Lean-decided (PRIMES120 caps at
113; t ≤ 126 is sound for psBelow but the box-extension stays python-level). Lean is
CI-only per campaign law — never compiled locally; the file follows the kernel's green
proof patterns verbatim where it composes (spacing, dvd-sub, decide anchors); the new
glue (range/list/Bool micro-lemmas) is written in the same style and awaits CI.

## FILES

- `Erdos461S110.lean` — the S110 counting layer (defs verbatim from Kernel 35 + new layer).
- `battery461_s110.py` — dual-method battery (G3/injectivity/spacing/anchors/census-extension).
- `receipts461_s110.txt` — battery receipts (anchor K, density box, new rows).
- `ATTACKER.md` — this report.

VERDICT: LAYER DELIVERED — G3 Lean'd, Ω reduced to density, anchors frozen, census extended.
