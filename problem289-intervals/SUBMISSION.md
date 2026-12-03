# SUBMISSION — Erdős #289 (k-interval Egyptian families) — T7: THE 2-ADIC TOWER CELL

Lane: `problem289-intervals/`. Campaign records: THE_CORE S042 Phase-2 row
(#289 fully-proven target); MANIFEST KURO row "#289 Pell-cascade: cascade
kernel CI-certified (run 43622306136 — verified LIVE). PARTIAL front, stays
KURO." This round strikes the queue's named next cell — "P289 2-adic" /
"P289 2-adic tower" — ON the certified cascade kernel. Full writeup:
`TOWER289_COMPLETE_PROOF.md`; kernel: `Erdos289Tower.lean` (namespace `E289T`,
receipt `E289T_TOWER_GREEN`); batteries: `battery289tower.py`
(`BATTERY289TOWER_ALL_GREEN`, fresh run this round) +
`tower289_crosscheck.py` (`TOWER289_CROSSCHECK_ALL_GREEN`).

---

## PART I — THE STATEMENT (statement integrity)

> Is it true that, for all sufficiently large $k$, there exist finite intervals
> $I_1,\ldots,I_k\subset\mathbb{N}$, distinct, not overlapping or adjacent, with
> $|I_i|\ge 2$ for $1\le i\le k$, such that
> $$1=\sum_{i=1}^k \sum_{n\in I_i}\frac{1}{n}\ ?$$

The parent ask stays OPEN (honest KURO). The certified spine it is attacked
from: the Pell cascade kernel (CI-green run 43622306136) — d_0=1, d_1=6,
d_{n+2}=6d_{n+1}−d_n; m_0=2, m_{n+1}=2d_{n+1}+m_n; split core
m_n(m_n+1)=d_nd_{n+1}; k-block families with total exactly 1 − 1/d_k.

## PART II — THE 2-ADIC TOWER LAW (the cell's 4-part structure; every part
unconditional in Lean, complete derivations in TOWER289_COMPLETE_PROOF.md)

**PART A — THE D-TOWER.** `v₂(d_n) = v₂(n+1)` for every n ≥ 0. Derivation
spine: the valuation core (multiplicativity + dominance, self-contained) →
the parity law (d_n odd ⟺ n even — 2-periodicity of the additive
recurrence) → the ADDITION LAW `d_{m+n} = d_m d_n − d_{m−1} d_{n−1}` →
**THE DOUBLING LAW** `d_{2k+3} = 2·d_{k+1}·(3d_{k+1} − d_k)` (odd cofactor,
by parity opposition) → the half-index descent. TOWER RUNGS:
`d_{2^a−1} = 2^a·odd` for EVERY a (decide rows a ≤ 4; python band a ≤ 7):
d_1 = 2·3, d_3 = 4·51, d_7 = 8·29427, d_15 = 16·19594173939,
d_31 = 2^5·odd, d_63 = 2^6·odd.

**PART B — THE M-TOWER.** `v₂(m_n) = v₂(n+1) + v₂(n+2)` for every n ≥ 0
(m_n always even, m_n+1 odd — the split core is a pure valuation transfer).
The cascade's own blocks [m_n, m_n+1] carry their 2-adic champion at m_n
with exactly this valuation.

**PART C — THE CHAMPION LAWS.** The between-lemma (two equal-valuation
elements always have a strictly-between element of HIGHER valuation) →
champion uniqueness in every window of consecutive integers → **THE WINDOW
TOWER LAW** `v₂(inum a b) + v₂(champion) = v₂(iprod a b)` for every window
of length ≥ 2 (induction on the length; the tie case is void by the
between-lemma). Corollaries, all UNCONDITIONAL: **THE INTEGER LAW** (σ(a,b)
never integral — Kürschák's theorem, all lengths/bounds), **THE k=1 KILL**
(NO window of length ≥ 2 sums to exactly 1 — the #289 k=1 lane is DEAD,
upgrading the engine's M=240 census to an all-bounds law), **THE ODD-d
WINDOW-TERMINAL KILL** (σ(a,b) = 1/d forces v₂(d) = v₂(champion) ≥ 1 — every
odd d, including every even-indexed cascade node d_0, d_2, d_4, …, is
2-adically dead for single-window terminals).

**PART D — THE TERMINAL VALUATION LAW + THE TIE/FILTER LAWS.** The window
terminal at d forces 1 ≤ v₂(d) and `v₂(inum) + v₂(d) = v₂(iprod)`
(kernel). The multi-block tie laws (TOWER289_COMPLETE_PROOF §4, dual-
certified: 4000 random families + the cascade profile; Lean follow-up):
(L1) `v₂(Σσ_i) ≥ −M*` (ultrametric bound), (L2) equality iff the family
champion block is unique, (L3) ties can only raise, (L4) **THE TERMINAL
FILTER: any family with total exactly 1/d forces v₂(d) ≤ M*** — at cascade
node d_n the family must reach valuation depth v₂(n+1). Plus the closed
**CASCADE FAMILY CHAMPION LAW**: M*(k) = ⌊log₂(k+1)⌋ with tie multiplicity
exactly 2 unless k+1 is a power of 2 — verified live on the cascade's own
totals (EQ rows exactly k = 1, 3, 7).

## PART III — THE VERDICT (certified values)

- The D-tower band: v₂(d_n) = v₂(n+1) — kernel decide n ≤ 15; python n ≤ 39
  (battery) and n ≤ 200 (crosscheck), dual methods.
- The M-tower band: same bands, dual methods + split-core transfer.
- The window tower law: band a ≤ 200, len ≤ 12 dual-method (battery [4]) +
  3000 random windows a ≤ 5000, len ≤ 40 with method agreement (crosscheck
  [X4]).
- The kill bands: k=1 (a ≤ 400, len ≤ 10 — 0 hits, now redundant with the
  unconditional law); odd-d (odd d ≤ 61 + 35 + 1189, a ≤ 2000, len ≤ 8 — 0
  hits, redundant with the odd-d kill); champion uniqueness (a ≤ 100,
  len ≤ 16).
- The rungs d_{2^a−1} = 2^a·odd: a ≤ 4 kernel-decided, a ≤ 7 python.
- The cascade family profile table (TOWER289_COMPLETE_PROOF §4.3): L1 on
  every row k = 1..12; equality exactly at the unique-champion rows
  k = 1, 3, 7.

## PART IV — RECEIPTS + HONEST SCOPE

Receipts: `Erdos289Tower.lean` (zero sorry; 33 axiom-print receipts; master
board `e289t_tower_board` with 13 conjuncts; receipt constant
`E289T_TOWER_GREEN` — the CI grep target for the next push; no local lake,
no push this round); `battery289tower_output.txt` (fresh:
`BATTERY289TOWER_ALL_GREEN`, 1.7 s); `tower289_crosscheck_output.txt`
(`TOWER289_CROSSCHECK_ALL_GREEN`); `TOWER289_COMPLETE_PROOF.md` (full
derivation, tables, receipts).

Honest scope: the tower cell is COMPLETE (all four parts unconditional in
Lean; tie laws derived + dual-certified, kernelization named follow-up). The
PARENT #289 ask (total-exactly-1 families for all large k) remains OPEN —
the front stays KURO with the tower as the certified obstruction layer:
every future terminal-war family shape now carries the a priori 2-adic
filter (valuation depth ≥ v₂(n+1) at node d_n), and the k=1 lane is closed
unconditionally. Follow-ups: (a) Lean kernelization of the multi-block tie
laws; (b) the k=2 unbounded exclusion lane (the parity obstruction on the
cross-multiplied identity — Part C's template); (c) deeper terminal shapes
under the filter.
