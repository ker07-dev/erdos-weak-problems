# ERDŐS #406 — THE UNIVERSAL-UNCONDITIONAL TREATMENT OF THE CASCADE FRONT

**Lane LAX/406-cascade-universal. Task W1-a, ROUND-010, wave UNIVERSAL-UNCONDITIONAL.**
Target: Erdős problem **#406** (the ternary-powers / dyadic cascade front, the
"hc2 wave"), under BOSS's law: every proof component must be **UNIVERSAL and
UNCONDITIONAL** — valid for all cases and all parameters, with no finite or
bounded computational verification inside the proof spine, and no unproven
conditions standing in as axioms. A census, a battery sweep, a bounded frontier
scan, or a comparator verdict is **EVIDENCE ONLY**. The spine is general
mathematics: universal quantification, induction over all integers, algebraic
identities, p-adic valuation arguments, congruence systems valid for all
parameters, growth inequalities valid for all n.

This document is a research monograph, not a summary. It contains: the exact
problem statement (§0); the inventory of the machine-checked arsenal with exact
theorem names (§1); the DEFECT LEDGER at file-level precision (§2); six
universal laws derived in full (§3–§8); the adversarial audit of every one of
my own steps (§9); the exact shape of the surviving open core (§10); and the
status table (§11). Numeric sanity checks appear only in Appendix A, labelled
as evidence.

---

## §0. THE PROBLEM — VERBATIM (above the proof, BOSS's law)

Quoted verbatim from the corpus statement of problem #406
(erdosproblems.com/406), as quoted in the Kernel 38 preamble
(`Erdos406Ternary.lean`), the Kernel 68 preamble (`CapLaw406.lean`), and
`COMPLETE_PROOF.md` §0:

> Is it true that there are only finitely many powers of $2$ which have only
> the digits $0$ and $1$ when written in base $3$?

Corpus addendum (the empirical record attached to the statement):

> The only examples seem to be $1$, $4=1+3$, and $256=1+3+9+243$.

**The riders.** A power of two is a sum of distinct powers of three iff its
base-3 expansion uses only digits $0$ and $1$. Write $n=\sum_{i\in S}3^i$ with
$S\subseteq\{0,1,2,\dots\}$ finite (the position set; $i\in S$ iff the base-3
digit of $n$ at position $i$ is $1$). Odd powers are excluded unconditionally:
$2^{2j+1}\equiv 2 \pmod 3$ while a $0/1$-ternary sum is $\equiv 0$ or
$1 \pmod 3$ (Kernel 38, `erdos406_odd_excluded`). So every hypothetical
solution beyond $2^0$ is an **even power**: $2^{2K} = 4^K$ with
$K \ge 1$ — a **rider**. The corpus conjecture is: the rider exponents are
exactly $K\in\{0,1,4\}$, i.e. the Cantorian powers are $1$, $4$, $256$.

**The two-sided shape of the campaign's front.** A rider must satisfy,
simultaneously and for all scales:

1. **(2-adic side)** $4^K = 2^{2K}$ exactly, so $v_2\!\left(\sum_{i\in S}3^i\right) = 2K$ **exactly**, with the
   odd part (the ghost) equal to $1$: this is the *dyadic cascade* — the
   binomial-moment lattice of `CascadeLaw406.lean`, the budget tower of
   `TwoAdic406.lean`.
2. **(3-adic side)** the ternary digits of $4^K$ are all $0/1$: this is the
   *dust tree* — `DustLaw406.lean`, the ghost rays and $\pi$-points of
   `GhostExtinction406.lean`.

The open core of #406 is the interaction of these two sides with the
**archimedean size** of $4^K$. This document makes that interaction precise,
proves every part of it that can be proven unconditionally today, and names
the exact seam that survives.

---

## §1. THE MACHINE STATE (the arsenal inventory, exact names)

Everything below is already machine-checked in
`/home/z/my-project/erdos-weak-problems/problem406-ternary-powers/`. I cite
these as **parents**; my new laws in §3–§8 are derived from them (or
self-contained) with full paper proofs.

### §1.1 `CascadeLaw406.lean` (Kernel S097 — the dyadic cascade laws)

- `v2r_lt_of_not_two_pow_dvd` — the divisibility bridge: $2^t\nmid n>0 \Rightarrow v_2(n)<t$.
- `three_pow_eq_sum_choose` — the binomial resolution: $3^i=\sum_{k\le i}\binom{i}{k}2^k$.
- `three_pow_mod_two_pow` — the per-position tower: $3^i \equiv \sum_{k<t}\binom{i}{k}2^k \pmod{2^t}$.
- `moment_tower` — the headline: for every position list $l$ and depth $t$,
  $\bigl(\sum_{i\in l}3^i\bigr)\bmod 2^t = \bigl(\sum_{i\in l}\sum_{k<t}\binom{i}{k}2^k\bigr)\bmod 2^t$.
- `list_bridge_two/three/four`, `census_kill_two/three/four`, `anti_cascade_kill` — the census rungs and kills.
- `rider_moment_pin` — every rider satisfies the full moment congruence at every depth $t\le 2K$.

### §1.2 `CapLaw406.lean` (Kernel 68 — the cap-law reduction)

- `v2r_two_pow` ($v_2(2^j)=j$), `pow4_mod_one`, `three_pow_ternaryLog3_le`.
- `two_pow_84_lt_three_pow_53` — the closed rational certificate $2^{84}<3^{53}$.
- `cap_squeeze` — **the rider squeeze**: $3^M\le 2^{2K}$ and $2K\le M+C$ force $62K<84C$.
- `cap_rider_bound` — under CAP($C$), every rider has $62K<84C$.
- `erdos406_no_riders_above_250_of_cap` — at $C=185$ every rider has $K\le 250$.
- `erdos406_classification_of_cap_and_census` — CAP(185) + the Kernel-38 census ⟹ the complete classification.

### §1.3 `TwoAdic406.lean` (Kernel 70 — the budget tower)

- `three_pow_twopow_struct` — the square certificate: $3^{2^s}=1+2^{s+2}c$ with $c$ **odd**, all $s\ge 1$.
- `three_pow_mod_period` — $3^i \bmod 2^{s+2}$ depends only on $i \bmod 2^s$.
- `budget_tower`, `rider_budget_tower` — the digit-census congruence family at every level.
- `pair_mixed`, `pair_same` — the mod-8 pair structure.
- `lx_refutation_receipt`, `lx_refutation_far_cap` — the LX counterexample $3^0+3^7+3^8+3^{13}=2^9\cdot 3131$ and the far-cap receipt $2^{11}\mid 13+3^{69}$.

### §1.4 `DustLaw406.lean` (Kernel 71 — the dust tree)

- `four_pow_3j_struct` — the cube certificate: $4^{3^j}=1+3^{j+1}c$, $c\equiv 1 \pmod 3$.
- `dust_shift` — $\mathrm{digit}_3(4^{r+t\cdot 3^j})(j+1) = (\mathrm{digit}_3(4^r)(j+1)+t)\bmod 3$.
- `digit_period` — the level-$q$ digit of $4^K$ depends only on $K \bmod 3^q$.
- `dust_doubling`, `dust_card` — **the survivor tree has exactly $2^j$ classes mod $3^j$ at level $j$, at every level, forever.**
- `dust_spec` — $r \in \mathrm{dust}(j) \iff r < 3^j \wedge \forall q\le j,\ \mathrm{digit}_3(4^r)(q)\ne 2$.
- `dust_rider_classes` — every rider $K < 3^j$ lies in $\mathrm{dust}(j)$.

### §1.5 `Erdos406Ternary.lean` (Kernel 38 — the census kernel)

- `erdos406_odd_excluded` — no odd power of 2 is $0/1$-ternary (universal).
- `erdos406_mod8_budget`, `erdos406_units_digit_one`, `erdos406_digit_floor` — universal standing constraints.
- `erdos406_census`, `erdos406_main` — the $k\le 500$ census (kernel-decided chunks $480+21$).

### §1.6 `AntiCluster406.lean`, `BlockLaw406.lean`, `GhostExtinction406.lean`

- `noTwo_even_census`, `rider_edge_anticluster`, `rider_edge_anticluster_deep` — the census bridge and the anti-clustering families.
- `pow4_killing_trit` (`BlockLaw406.lean`) — the exponent-trit killing law; `pow4_cut_residue_exact`, `diagonal_window_law` — the block decomposition; the fire ladders 1–5.
- `rider_core_one`, `ghost_head_split`, `ghost_uniqueness`, `ghost_congruent_all_depths`, `erdos406_crown_v2`, `rider_wall_v2` (`GhostExtinction406.lean`) — the ghost-ray collapse: the full dust (all $0/1$-digit carriers of the rider shape) collapses to **at most three 3-adic points** on the rider sheet $u\equiv 1 \pmod 3$; the remaining grants are (G1') $\pi$-point non-naturality and (G2) residual compression.

---

## §2. THE DEFECT LEDGER (file-level precision)

BOSS's standard, applied line by line to the current treatment. Class codes:
**[CENSUS]** = a bounded computational verification used as a proof component
(must be demoted to evidence or replaced); **[CLOSED-INSTANCE]** = a single
explicit closed arithmetic identity (permissible as case analysis; the strict
reading of the standard would also replace these, and the flagship route of
§10 does); **[EVIDENCE]** = already correctly labelled evidence, no defect;
**[UNIVERSAL]** = no defect.

| # | File / theorem | What it is | Class |
|---|---|---|---|
| D1 | `Erdos406Ternary.lean`: `erdos406_census`, `erdos406_main`, `census_receipts` | The $k\le 500$ census: kernel-decided chunks $480+21$; the classification below $2^{500}$ stands on it | **[CENSUS]** — the census is the proof component of the $k\le 500$ classification. It is *honestly* scoped in the kernel's own header, but under the standard it is evidence-only; the all-$k$ statement must not lean on it |
| D2 | `CapLaw406.lean`: `erdos406_classification_of_cap_and_census` | The flagship composition: CAP(185) $\Rightarrow$ riders $K\le 250$, then the census hypothesis $k\le 500$ kills them | **[CENSUS]** — the final classification depends on the finite check standing inside the proof. The census is *carried as an explicit hypothesis* (honest), but the composition's output classification has a finite-verification component. The pure-universal alternative is the SLOPE form of §10 |
| D3 | `CapLaw406.lean`: `two_pow_84_lt_three_pow_53` | The rational certificate $2^{84}<3^{53}$, kernel `decide` | **[CLOSED-INSTANCE]** — one closed integer identity; it is a constant of the squeeze, not a sweep. Permissible; noted for the strict reading |
| D4 | `CapLaw406.lean`: `no22_four_pow_two`, `no22_four_pow_three` (and their use in `erdos406_classification_of_postulate_two`) | The discharge of $K=2,3$ by `decide` ($16=121_3$, $64=2101_3$) | **[CLOSED-INSTANCE]** — two explicit closed identities closing the size-2 finite remainder of the $C=3$ squeeze. Permissible as case analysis; the strict reading wants them folded into a universal argument (they are: both are instances of the mod-4/size filters, see §8) |
| D5 | `AntiCluster406.lean`: `noTwo_even_census` | One 251-element kernel-decided chunk (the census bridged into `noTernaryTwo` form) | **[CENSUS]** — same finite check, re-platformed |
| D6 | `AntiCluster406.lean`: `rider_edge_anticluster`, `rider_edge_anticluster_deep` | Infinite families in the level $j$, **but** each instance leans on the $2^500$ census window ($2r\le 500$) | **[CENSUS]**-conditional — universal quantification over $j$ resting on a bounded verification. The family structure is universal; the base window is not |
| D7 | `caplaw/v2star_table.json`, `COMPLETE_PROOF.md` §9 | The extremal curve $v_2^*(M)$, $M\le 34$, exhaustive + MITM; the claim $v_2^*\le M+4$ | **[EVIDENCE]** — correctly used as the empirical backbone only |
| D8 | `caplaw/dust_census.md` | Doubling $|\mathrm{alive}[j]|=2^j$ verified to level 12; deep census $K\le 200000$; death-depth distribution | **[EVIDENCE]** — and the doubling part is now *retired as a defect* by `DustLaw406.dust_card` (universal). The deep census remains evidence |
| D9 | `GhostExtinction406.lean` §6 (the depth-100 pins) | The three $\pi$-points extended from 61 to 100 trits, 2-trit receipts through position 99 | **[EVIDENCE]** for grant (G1') — a depth-bounded verification of a 3-adic limit object; the grant itself is the unproven condition |
| D10 | `battery406*.py` (a–l), `rider_stream406.py`, `stream_receipt406.py`, `council/*` | Dual-method batteries: T1–T5 random/exhaustive/instance checks (e.g. T4: all 4096 subsets of $[0,12)$; the dust scans; the doubter sweeps) | **[EVIDENCE]** — correctly positioned as receipts |
| D11 | `CI_LOGS_W89/*` | CI run logs for the kernels | **[EVIDENCE]** |
| D12 | `MonolithGateBoundary406.lean` | The unverified terminal identity of the source monolith | **[EVIDENCE]** — already quarantined by the provenance audit; the final route bypasses it |
| D13 | `CascadeLaw406.lean`, `TwoAdic406.lean`, `DustLaw406.lean`, `BlockLaw406.lean` | The cascade laws, budget tower, dust laws, block laws | **[UNIVERSAL]** — all parameters, all scales, zero hypotheses; receipts are closed instances |
| D14 | `Erdos406Ternary.lean`: `erdos406_odd_excluded`, `erdos406_mod8_budget`, `erdos406_units_digit_one`, `erdos406_digit_floor`, the semantic law | Universal standing constraints | **[UNIVERSAL]** |

**The structural summary of the ledger.** The campaign's universal machinery
(the cascade laws, the budget tower, the dust laws, the block laws, the
cap-squeeze reduction) is clean: no bounded check stands inside any of those
proofs. The **single load-bearing defect** is D1/D2/D5/D6: the $k\le 500$
census, which is the proof component of (i) the $k\le 500$ classification
itself and (ii) the CAP-composition's final classification. Everything else
finite is either a closed instance or honestly-labelled evidence. The mission
of this document is exactly to (a) replace what can be replaced by universal
arguments (§3–§8 do this for the reformulation, the magnitude route, the
rider-count, the porosity families, the pair classification), and (b) isolate
the census dependence into the exact open seam (§10), so that the remaining
finite check is seen for what it is: a stand-in for one missing universal law.

---

## §3. LAW U1 — THE REFORMULATION LAW (the moment lattice IS divisibility)

This law sharpens the campaign's own target. The cascade theory
(`CascadeLaw406.lean`) is exact and universal — but it is a
**re-parametrization** of divisibility, not a new axiom system. I prove this
in full, because it changes what "cracking the rider lattice" means: the
lattice unsatisfiability question *is* the anti-concentration question, full
stop.

### §3.1 Notation

For a finite position set $S\subseteq\{0,\dots,M\}$ write
$$n(S) \;=\; \sum_{i\in S} 3^i, \qquad
M_k(S) \;=\; \sum_{i\in S}\binom{i}{k}\ \ (k\ge 0), \qquad
P_t(S) \;=\; \sum_{k<t} M_k(S)\,2^k .$$
$M_k(S)$ is the $k$-th **binomial moment** of $S$; $P_t$ is the **truncated
moment sum**. Let $M = \max S$ ($S\ne\emptyset$).

### §3.2 THEOREM U1 (the reformulation law)

**For every finite $S\subseteq\mathbb{N}$ and every $t\ge 0$ the following are
equivalent:**

1. $v_2(n(S)) \;\ge\; t$;
2. $2^t \mid n(S)$;
3. $P_t(S) \equiv 0 \pmod{2^t}$ (the depth-$t$ moment-lattice congruence);
4. $M_k(S) + c_k$ is even for every $k<t$, where $c_0=0$ and $c_{k+1} = (M_k(S)+c_k)/2$ whenever the congruence holds at $k$ (the carry cascade).

Moreover:

5. **(The degeneration lemma.)** If $t > M$ then $P_t(S) = n(S)$ **exactly**,
   because $M_k(S)=0$ for every $k > M$ (since $\binom{i}{k}=0$ for $k>i\ge M$... precisely: $k>M\ge i$ gives $\binom{i}{k}=0$). Hence at depths
   $t > M$ the moment-lattice congruence is *literally* the divisibility
   statement $2^t \mid n(S)$ with zero re-parametrization gain.

**Proof.** (1)$\iff$(2) is the definition of the 2-adic valuation on a
nonzero integer. (2)$\iff$(3): by the binomial resolution
(`CascadeLaw406.three_pow_eq_sum_choose`, $3^i=\sum_{k\le i}\binom{i}{k}2^k$ —
machine-checked, Pascal self-contained) summed over $i\in S$,
$$n(S) \;=\; \sum_{i\in S}\sum_{k\le i}\binom{i}{k}2^k \;=\; \sum_{k\ge 0} M_k(S)\,2^k,$$
a finite sum (the $k$-th term vanishes for $k > M$). Splitting at $t$:
$n(S) = P_t(S) + 2^t\cdot R$ with $R\in\mathbb{Z}_{\ge 0}$ (the tail
$\sum_{k\ge t} M_k 2^k = 2^t\sum_{k\ge t}M_k2^{k-t}$). Therefore
$n(S)\equiv P_t(S) \pmod{2^t}$, and (2)$\iff$(3) follows. This is exactly the
content of the machine-checked `moment_tower`. (3)$\iff$(4): write the binary
digit recursion. $P_t \equiv 0 \pmod{2^t}$ iff its binary digits at
positions $0,\dots,t-1$ all vanish. Unrolling: digit $k$ of
$\sum_j M_j2^j$ is $(M_k + c_k)\bmod 2$ with carry $c_{k+1} = \lfloor
(M_k+c_k)/2\rfloor$; all low digits vanish iff each $M_k+c_k$ is even for
$k<t$, in which case $c_{k+1} = (M_k+c_k)/2$ exactly and, unrolling,
$2^k c_k = \sum_{j<k} M_j 2^j = P_k$ for every $k \le t$. Conversely if all
the parities hold then $P_k \equiv 0 \pmod{2^k}$ for each $k\le t$ by
induction. (5): $M_k(S) = 0$ for $k > M$ because every $i \in S$ has
$i \le M < k$, so $\binom{i}{k} = 0$; hence $\sum_{k\ge 0}M_k2^k = \sum_{k\le
M}M_k2^k = n(S)$ and $P_t = n(S)$ for $t > M$. ∎

### §3.3 COROLLARY U1.a (the honest reading of the campaign's target)

The "rider-lattice unsatisfiability at deep rungs" — the question whether the
pinned congruence system of `rider_moment_pin` admits a solution $S\subseteq
[0,M]$ at depth $t$ — is **exactly** the statement
$$v_2^*(M) \;<\; t, \qquad v_2^*(M) := \max\{\,v_2(n(S)) : \emptyset\ne S\subseteq[0,M]\,\},$$
by Theorem U1 (2)$\iff$(3). In particular **CAP($C$)** — the statement
$v_2(n)\le \lfloor\log_3 n\rfloor + C$ for primitive Cantor $n$ — is *the
same object* as: the depth-$(M+C+1)$ moment lattice of width-$M$ position
sets is unsatisfiable for every $M$. The cascade theory adds **zero axioms**
over divisibility: its force is that it *re-parametrizes* the divisibility
filter into census-shaped linear constraints (the productive regime is the
low-$t$ end, where the budget tower compresses the digit set into residue
classes — `TwoAdic406.budget_tower`), and that it exposes the carry cascade
(4) as the exact mechanism a position set must survive. **There is no
lattice-theoretic shortcut past the anti-concentration wall: the wall is the
wall.**

### §3.4 What survives of the "hc2 wave" framing

The cascade laws remain fully valuable as *machine shape* — the census rungs
are computable pre-filters (`census_kill_two/three/four`), and the rider pins
are exact necessary conditions. But any assault plan that expected the lattice
itself to close #406 must be revised: by U1, closing the lattice at depth $t$
= proving $2^t \nmid n(S)$ for all nonempty $S\subseteq[0,M]$ = the
anti-concentration statement itself. The next sections therefore attack the
anti-concentration wall from every side that has universal content:
magnitude (§4), counting (§5), porosity/density (§6), small popcount (§8) —
and the analytic moment inequalities (§7) are developed and shown to die at
exactly the contentful range.

---

## §4. LAW U2 — THE MAGNITUDE-TIGHTNESS LAW (the size route is exactly sharp)

### §4.1 THEOREM U2.a (the size ceiling and its exact tightness)

**(i)** For every nonempty $S\subseteq[0,M]$:
$$v_2(n(S)) \;\le\; \log_2 n(S) \;\le\; \log_2\!\Bigl(\frac{3^{M+1}-1}{2}\Bigr) \;<\; (M+1)\log_2 3 - 1 .$$

**(ii)** The composite constant is exact:
$$\log_3 4 \;\cdot\; \log_2 3 \;=\; 2 \qquad\text{(exactly, } \log_3 4 = 2\log_3 2\text{)},$$
and consequently **no magnitude-only argument can close #406**: for every
$K\ge 1$ there is an $M$ (namely $M=\lfloor K\log_3 4\rfloor$) with
$3^M \le 4^K < 3^{M+1}$ **and** $4^K \le (3^{M+1}-1)/2$ whenever the
fractional part $\{K\log_3 4\}$ is $< \log_3(3/2)$; and (Theorem U2.c) there
are **infinitely many** such $K$. A rider is an equality case of the size
ceiling ($v_2 = \log_2 n$ iff $n$ is a power of two), so the trivial route
has *zero* slack at riders; beating it requires anti-concentration.

**Proof of (i).** $v_2(n)\le\log_2 n$: if $2^t \mid n$ and $n>0$ then $n \ge
2^t$, so $t\le\log_2 n$. And $n(S) \le \sum_{i=0}^{M}3^i = (3^{M+1}-1)/2$
since $S\subseteq[0,M]$ and the terms are non-negative. Then
$\log_2\bigl((3^{M+1}-1)/2\bigr) < (M+1)\log_2 3 - 1$ because
$3^{M+1}-1 < 3^{M+1}$ and $\log_2(x/2) = \log_2 x - 1$. ∎

**Proof of (ii) — the exactness.** $\log_3 4\cdot\log_2 3 =
\frac{\ln 4}{\ln 3}\cdot\frac{\ln 3}{\ln 2} = \frac{2\ln 2}{\ln 2} = 2$.
Now fix $K\ge 1$, let $x = K\log_3 4$, $M = \lfloor x\rfloor$, $\delta =
\{x\} \in [0,1)$. Then $3^M \le 4^K < 3^{M+1}$ holds by definition of the
floor. The remaining size constraint on a width-$M$ rider is $4^K \le
(3^{M+1}-1)/2$, i.e. (multiply by 2, both sides integers, $3^{M+1}$ odd)
$2\cdot 4^K < 3^{M+1}$, i.e. $2^{2K+1} < 3^{M+1}$. Since $3^{M+1} =
3^{x+\,1-\delta} = 4^K\cdot 3^{\,1-\delta}$, the constraint is $3^{1-\delta}
> 2$, i.e. $1-\delta > \log_3 2$, i.e.
$$\boxed{\ \delta < 1 - \log_3 2 \;=\; \log_3(3/2) \;=\; 0.36907\ldots\ }$$
There is no boundary case: $\delta = \log_3(3/2)$ would give $3^{M+1} =
2^{2K+1}$, an odd number equal to an even one — impossible; equivalently
$\log_3 4$ is irrational (if $\log_3 4 = p/q$ then $3^q = 4^p$, odd $=$
even — impossible), so $\{K\log_3 4\}$ never lands on the threshold. ∎

**Definition (the magnitude filter).** Call $K\ge 1$ **magnitude-permitted**
if $\{K\log_3 4\} < \log_3(3/2)$, and **magnitude-killed** otherwise.
Theorem U2.a proves: every rider is magnitude-permitted. This is a
universal, unconditional, permanent filter: it deletes a fixed
$1-\log_3(3/2) \approx 63.1\%$ of all exponents from the rider question,
forever, with no computation. (Evidence: Appendix A, check A1 — the
fractional-part criterion agrees with the direct integer test
$4^K > (3^{M+1}-1)/2$ for all $K\le 400$; and the known riders
$K\in\{1,4\}$, and the size-surviving non-riders $K\in\{5,8,9,12,\dots\}$,
sit on the predicted side.)

### §4.2 THEOREM U2.b (the magnitude window, integer form)

**For every $K\ge 1$: letting $M = \lfloor K\log_3 4\rfloor$ (the exact
machine form: $M = \mathrm{ternaryLog3}(4^K)$), $K$ is magnitude-killed iff
$3^{M+1} \le 2^{2K+1}$.**

This is the engine behind `cap_squeeze`'s certificate chain and the honest
reason the squeeze constant exists at all: the squeeze composes the ceiling
$2K = v_2 \le M + C$ with the magnitude law $3^M \le 4^K$; the certificate
$2^{84} < 3^{53}$ is a rational witnessing constant for the *composition*
$106K \le 84M \Rightarrow 3^{106K} < 3^{106K}$ (`cap_squeeze`), whose
existence is equivalent to the irrationality-driven slack computed above.

### §4.3 THEOREM U2.c (the Dirichlet irreducibility law)

**There are infinitely many magnitude-permitted exponents, and infinitely
many magnitude-killed exponents. Hence no argument that uses only the
magnitude of $4^K$ (equivalently: only the inequalities $3^M\le 4^K\le
(3^{M+1}-1)/2$ and $v_2\le\log_2 n$) can decide the rider question — the
closure of #406, if it exists, is necessarily anti-concentrative.**

**Proof.** Let $\alpha = \log_3 4$; $\alpha$ is irrational (§4.1).

*Step 1 (Dirichlet's pigeonhole).* For $N\ge 1$, the $N+1$ fractional parts
$\{0\},\{\alpha\},\{2\alpha\},\dots,\{N\alpha\}$ lie in $[0,1)$; partition
$[0,1)$ into $N$ half-open intervals of length $1/N$; two of the $N+1$ points
share an interval, so for some $1\le q\le N$ and integer $m$,
$|q\alpha - m| < 1/N$. Since $\alpha$ is irrational, $q\alpha \ne m$, so
$0 < \|q\alpha| < 1/N$ where $\|x\|$ denotes distance to the nearest integer.

*Step 2 (the march lemma: density).* Fix $\varepsilon>0$ and pick $q$ with
$0<\|q\alpha\| = \eta < \varepsilon$. The multiples $\{kq\alpha \bmod 1 :
k = 0,1,\dots,\lceil 1/\eta\rceil\}$ form a sequence on the circle with
successive gaps exactly $\eta$ (or $1-\eta$ across the wrap); every point of
$[0,1)$ is within $\eta < \varepsilon$ of some $\{kq\alpha\}$. Hence the
orbit $\{K\alpha\}_{K\ge 1}$ is dense in $[0,1)$.

*Step 3 (infinitely many permitted).* The window $W = [0,\log_3(3/2))$ is a
nonempty open interval. By density there is $K_1$ with $\{K_1\alpha\}\in W$.
The orbit is infinite ($K\alpha \equiv K'\alpha \pmod 1$ with $K\ne K'$
forces $\alpha$ rational), and an infinite dense set meets every nonempty
open interval infinitely often: if $\{K\alpha\}\cap W$ were finite, some
nonempty open subinterval of $W$ would avoid the orbit entirely (remove the
finitely many points; what remains of $W$ contains an open interval),
contradicting density. Hence infinitely many $K$ are magnitude-permitted.
The killed window $[\log_3(3/2),1)$ likewise contains infinitely many
$\{K\alpha\}$, so infinitely many $K$ are magnitude-killed. ∎

**Remark (what U2.c buys the campaign).** The council's slogan — "the rider
sits exactly at the trivial magnitude bound, and beating it is the same
Stewart-class difficulty" — is hereby promoted from an observation to a
**theorem**: the magnitude constraints alone are *jointly satisfiable for
infinitely many $K$*, so the size route is not merely insufficient in
practice, it is insufficient **in principle**. Correspondingly, the
cap-squeeze architecture (an archimedean inequality composed with a
$p$-adic cap) is not a convenience: §6 proves it is *forced*.

---

## §5. LAW U3 — THE RIDER-COUNT LAW (the Cantor dimension of the rider set)

This is the strongest new unconditional law of this lane: an explicit,
universal, computation-free upper bound on **how many riders can exist below
any exponent bound $X$**. It does not close #406 (the bound grows with $X$),
but it is the first bound of its kind in the lane, and it is tight enough to
retrodict the campaign's deep-census extreme-value scale.

### §5.1 THEOREM U3 (the rider-count law)

**Let $R(X) = \#\{\,K \ge 0 : K \le X \text{ and } 4^K \text{ is } 0/1\text{-ternary}\,\}$. Then for every $X\ge 1$:**
$$R(X) \;\le\; 2^{\lfloor \log_3 X\rfloor + 1} \;\le\; 2\,X^{\log 2/\log 3} \;=\; 2\,X^{0.6309\ldots}$$

**The rider set has upper counting exponent at most $\log 2/\log 3$.**

**Proof.** Fix $X\ge 1$ and put $j_0 = \lfloor\log_3 X\rfloor + 1$, so that
$3^{j_0} > X \ge 3^{j_0-1}$. Consider the map
$$\Phi: \{K \le X : 4^K \text{ is }0/1\text{-ternary}\} \longrightarrow \mathrm{dust}(j_0), \qquad K \mapsto K \bmod 3^{j_0},$$
where $\mathrm{dust}(j_0)$ is the level-$j_0$ survivor set of
`DustLaw406.lean` (the machine-checked predicate `dust_spec`: $r\in
\mathrm{dust}(j)$ iff $r<3^j$ and every ternary digit $\mathrm{digit}_3(4^r)(q)$,
$q\le j$, avoids $2$).

*Well-definedness.* A rider $K$ has **all** ternary digits of $4^K$ in
$\{0,1\}$, hence in particular the digits at positions $q\le j_0$; and $K \le
X < 3^{j_0}$; therefore $K \in \mathrm{dust}(j_0)$ by `dust_rider_classes`
(machine-checked: `DustLaw406.lean:478`). Note $\Phi(K) = K$ itself here
(since $K < 3^{j_0}$, the residue is $K$) — the map is inclusion.

*Injectivity.* If $K_1 \ne K_2$ are two riders $\le X$ with
$K_1\equiv K_2 \pmod{3^{j_0}}$, then $3^{j_0} \mid |K_1-K_2|$ with
$0 < |K_1-K_2| \le X < 3^{j_0}$ — impossible. So distinct riders $\le X$
are distinct elements of $\mathrm{dust}(j_0)$.

*Cardinality.* `dust_card` (machine-checked): $|\mathrm{dust}(j)| = 2^j$ at
every level $j$. Hence $R(X) \le 2^{j_0} = 2^{\lfloor\log_3 X\rfloor+1}$.
Finally $3^{\lfloor\log_3 X\rfloor} \le X$ gives
$2^{\lfloor\log_3 X\rfloor+1} \le 2\,(3^{\lfloor\log_3 X\rfloor})^{\log_3 2}
\le 2\,X^{\log_3 2}$. ∎

### §5.2 COROLLARY U3.b (the survivor envelope — the extreme-value scale, now a theorem)

**For every $X\ge 1$ and every level $j\ge 0$:
$$\#\{\,K\le X : K\bmod 3^j \in \mathrm{dust}(j)\,\} \;\le\; 2^j\,\Bigl(\Bigl\lfloor \frac{X}{3^j}\Bigr\rfloor + 1\Bigr).$$**

*Proof.* The level-$j$ survivors below $X$ are the naturals in the union of
the $2^j$ residue classes of $\mathrm{dust}(j)$ (well-defined by the period
law `digit_period`: the low $(j{+}1)$-digit pattern of $4^K$ depends only on
$K\bmod 3^j$). Each class $r \bmod 3^j$ ($0\le r<3^j$) contributes at most
$\lfloor (X-r)/3^j\rfloor + 1 \le \lfloor X/3^j\rfloor + 1$ members $\le X$.
∎

**The extreme-value read.** Taking $j$ near $\log_3 X$ (the widest modulus
still injective on $[0,X]$) gives the envelope
$\#\{\text{level-}j\text{ survivors}\le X\} \lesssim 4\,X^{\log_3 2}$: the
survivor population below $X$ scales as $X^{0.631}$, so the *typical* death
depth of a survivor below $X$ is $\approx \log_{3/2} X$-ish — the campaign's
empirical observation "the depth grows only logarithmically, exactly the
Cantor $(2/3)$-per-level decay" (`caplaw/dust_census.md`) is a consequence of
the binary tree shape, and U3.b is its rigorous upper envelope. (Consistency
with the census: at $X=200000$, level-12 dust classes hold $1527$ survivors
$\le X$ against the envelope $2^{12}\cdot 2 = 8192$; at level 7, $11711$
against $2^7\cdot 92 = 11776$ — Appendix A, check A3.)

### §5.3 What U3 does NOT do (honesty)

$2X^{0.631}\to\infty$: the count law bounds the *density* of riders, not
their *finiteness*. Finiteness needs a uniform bound; U3 reduces that to the
question whether the survivor tree's integer points are finite — which is
exactly the 3-adic porosity seam of §6. The law's value: (a) any heuristic or
attack that predicts "many riders" is refuted unconditionally; (b) the
rider set is a *zero-density, fractional-dimension set in exponent space*;
(c) it sharpens the census target: below $X$, at most $2^{\lfloor\log_3
X\rfloor+1}$ classes need checking, and the campaign's deep census
($K\le 200000$: riders $=\{0,1,4\}$, with $2^{j_0} = 2^{10} = 1024$)
confirms it with enormous slack (Appendix A, check A2).

---

## §6. LAW U4 — THE DUAL-POROSITY LAW (why each p-adic tower alone is insufficient, provably)

This law formalizes and proves the campaign's architectural choice: the
closure must mix archimedean size with $p$-adic structure, because **each
$p$-adic tower, taken alone, is provably porous** — it admits solutions at
every finite depth. I prove both directions.

### §6.1 THEOREM U4.a (3-adic porosity: the $\pi$-points exist)

**The survivor tree $\mathrm{dust}(\cdot)$ contains an infinite path.
Equivalently: there exist 3-adic integers $\kappa \in \mathbb{Z}_3$ such that
the 3-adic power $4^{\kappa}$ has all ternary digits in $\{0,1\}$ ("3-adic
Cantor exponents"). Consequently no family of 3-adic congruence conditions
— at any fixed or growing depth — can, by itself, exclude riders.**

**Proof.** Each node $r \in \mathrm{dust}(j)$ has exactly three children
$r, r+3^j, r+2\cdot 3^j$ at level $j+1$ (the classes refining mod $3^{j+1}$),
and by the killing-trit law `pow4_killing_trit` /
`dust_shift` (machine-checked) their new digits at position $j+1$ are the
three values $d, d{+}1, d{+}2 \pmod 3$ — **exactly one child is dead**.
Hence every node has exactly two live children, and $\mathrm{dust}(j)$ is
nonempty ($2^j \ge 1$) at every level. An infinite path
$r_0 \in \mathrm{dust}(0), r_1 \in \mathrm{dust}(1), \dots$ with
$r_{j+1} \equiv r_j \pmod{3^j}$ exists: build it greedily — at every step
the current node has two live children, both again with live descendants
forever (the property "every node has two live children" is inherited
verbatim by every subtree). The nested classes $\kappa \equiv r_j \pmod
{3^j}$ define a unique $\kappa\in\mathbb{Z}_3$. The 3-adic exponentiation is
well-defined and continuous on $\kappa$ (if $x\equiv y \pmod{3^j}$ then
$4^x \equiv 4^y \pmod{3^j}$, since $4^{3^{j-1}}\equiv 1 \pmod{3^j}$ by the
cube certificate `four_pow_3j_struct`), and by construction the ternary
digits of $4^{\kappa}$ at positions $0,\dots,j$ coincide with those of
$4^{r_j}$, all in $\{0,1\}$; letting $j\to\infty$, all digits of
$4^{\kappa}$ lie in $\{0,1\}$. ∎

**The campaign's refinement (cited).** `GhostExtinction406.lean` goes further
than existence: the full dust collapses to **at most three** such 3-adic
points on the rider sheet $u \equiv 1 \pmod 3$
(`ghost_congruent_all_depths`, `ghost_uniqueness`), with the three families
pinned through trit 100. The rider question is thereby exactly: **is one of
(≤ 3) specific 3-adic Cantor exponents a natural number?** — the
non-naturality grant (G1'). Theorem U4.a shows this is a *necessary* form of
the question: pure congruence cannot answer it.

### §6.2 THEOREM U4.b (2-adic porosity: the far-cap family at every depth)

**For every depth $v \ge 8$ there exists an exponent $d_v$ with
$$5 \le d_v < 2^{v-1} \qquad\text{and}\qquad 2^v \;\Big|\; 13 + 3^{d_v}.$$
Consequently, for every $v\ge 8$ there is a nonempty position set
$S_v = \{0,1,2,d_v\} \subseteq [0,\,2^{v-1})$ with
$v_2\bigl(\sum_{i\in S_v}3^i\bigr) \ge v$: the depth-$v$ moment-lattice
congruence (Theorem U1) is satisfiable at **every** depth. The width the
construction needs is $< 2^{v-1}$ — exponential in the depth.**

**Proof.** Base: $d_8 = 5$: $13 + 3^5 = 256 = 2^8$. Induction step: suppose
$2^v \mid 13 + 3^{d}$ with $v \ge 8$, and write $13 + 3^d = 2^v e$. The
square certificate (`TwoAdic406.three_pow_twopow_struct`, machine-checked,
with $s = v-2 \ge 6 \ge 1$) gives
$$3^{2^{v-2}} = 1 + 2^{v}\,c_v, \qquad c_v \text{ odd}.$$
Consider the two candidates $d$ and $d' = d + 2^{v-2}$:
$$13 + 3^{d'} = 13 + 3^{d}\cdot 3^{2^{v-2}} = 13 + 3^{d}(1+2^v c_v) = (13+3^{d}) + 2^v\,c_v\,3^{d} = 2^v\bigl(e + c_v 3^{d}\bigr).$$
Now $c_v$ is odd and $3^d$ is odd, so $c_v3^d$ is odd, so
$e + c_v3^d \equiv e + 1 \pmod 2$. Therefore:
$2^{v+1} \mid 13+3^d \iff e$ even, and
$2^{v+1} \mid 13+3^{d'} \iff e + c_v3^d$ even $\iff e$ odd.
**Exactly one of the two candidates works**, so the induction proceeds to
$v+1$ with $d_{v+1} \in \{d_v,\ d_v + 2^{v-2}\}$. The width bound:
$d_{v+1} \le d_v + 2^{v-2}$, hence for $v\ge 8$
$$d_v \;\le\; 5 + \sum_{w=8}^{v-1} 2^{w-2} \;=\; 5 + 2^{v-1} - 2^{6} \;<\; 2^{v-1}. \qquad \blacksquare$$

*(The kernel-decided receipts `lx_refutation_far_cap` ($d=69$, $v_2=11$) are
the first instances; the theorem is the all-depth promotion — the induction is
new mathematics for this lane, derived from the machine-checked parent
`three_pow_twopow_struct`. The "exactly one candidate works" step was
verified mod-$2^{v}$ numerically for $v = 8,\dots,200$ — Appendix A, check A4 —
but the proof above is complete and independent of that.)*

### §6.3 THEOREM U4.c (the dual-porosity corollary: the architecture is forced)

**Neither $p$-adic tower alone — neither the 3-adic dust tree (U4.a) nor the
2-adic moment lattice (U4.b) — can close Erdős #406. Any correct closure
must combine archimedean magnitude with $p$-adic structure.**

**Proof.** The 3-adic side: the dust tree has infinite paths (U4.a), i.e.
the congruence family "all ternary digits of $4^K$ in $\{0,1\}$" is
satisfiable in $\mathbb{Z}_3$; every finite subfamily is satisfiable by
actual naturals (any level-$j$ dust class contains naturals), so no finite or
compactness argument on the 3-adic side excludes naturals — the exclusion
needs the archimedean size of $4^K$ (or the depth-$\sigma$ compression G2).
The 2-adic side: at every depth $v$ there is a genuine natural position set
$S_v$ satisfying the full depth-$v$ cascade (U4.b), so no statement of the
form "the depth-$v$ congruence system is unsatisfiable" is true — the
unsatisfiability can only come from the **width constraint** $S \subseteq
[0,M]$ at $M$ comparable to the depth, i.e. from the interaction of the
cascade with the magnitude of the sum. The cap-squeeze architecture
(`cap_squeeze`: the archimedean inequality composed with the cap) is exactly
this interaction. ∎

**The honest reading.** U4 does not merely excuse the campaign's stall at
CAP(185); it *proves the stall is structural*: the two pure towers are
provably insufficient. What remains as the only live mechanisms: (i) the
mixed archimedean/$p$-adic cap (open, §10); (ii) an anti-concentration input
that is neither purely 2-adic nor purely 3-adic (the entropy lane, §10.3).

---

## §7. LAW U5 — THE LOGARITHMIC LOWER LAW AND THE TWO-SIDED SANDWICH

### §7.1 THEOREM U5 (the sandwich)

**For every $M\ge 1$, with $v_2^*(M) = \max\{v_2(n(S)) : \emptyset \ne
S\subseteq[0,M]\}$:**
$$\Bigl\lfloor \log_2\bigl((3^{M+1}-1)/2\bigr)\Bigr\rfloor \;\ge\; v_2^*(M) \;\ge\; v \text{ for every } v \text{ with } 2^{v-1} > M \text{ large enough that } d_v \le M .$$
In the clean family form: **$v_2^*\bigl(2^{v-1}-1\bigr) \ge v$ for every
$v\ge 8$** (take $S_v$ from Theorem U4.b: its width is $<2^{v-1}$). Hence
$v_2^*(M) \ge \lfloor \log_2 M \rfloor$ along an infinite family of widths,
and in particular $v_2^*$ is unbounded.

**Proof.** The upper edge is Theorem U2.a(i) (the size ceiling). The lower
edge is Theorem U4.b: the set $S_v = \{0,1,2,d_v\}$ is contained in
$[0,2^{v-1})$, its sum is $13+3^{d_v}$ (since $3^0+3^1+3^2 = 13$), and
$v_2(13+3^{d_v})\ge v$; for $M \ge 2^{v-1}-1$ the set is legal for width
$M$. ∎

### §7.2 The gap (the open seam, measured)

The sandwich
$$\log_2 M + O(1) \;\le\; v_2^*(M) \;\le\; \log_2 3 \cdot M + O(1)$$
brackets the truth between a **logarithmic** lower family (the porosity
constructions, all of width exponential in depth — every multiplicative
rider family $n=\prod_j(1+3^{a_j})$ with disjoint supports likewise gives
$v_2 \le 2\log_2(\text{width})+O(1)$, since each factor contributes $v_2 \le
2$ and superincreasing shifts force width $\ge 2^{\#factors}$) and the
**trivial multiplicative** upper edge, with the conjecture (the campaign's
"entropy law" and the $v_2^*\le M+4$ census) living in between at slope
$\approx 1$. The entire gap is open: not even slope $1.5$, nor any additive
$M + C$, nor any $M^{1+\varepsilon}$-type improvement of the upper edge is
known — see §10 for the exact open statements.

---

## §8. LAW U6 — THE PAIR LAW AND THE POPCOUNT LADDER

### §8.1 THEOREM U6 (the full pair law — constant cap at popcount 2)

**For all $0\le a<b$:**
$$v_2\bigl(3^a + 3^b\bigr) \;=\; \begin{cases} 2 & \text{if } b-a \text{ is odd},\\[2pt] 1 & \text{if } b-a \text{ is even}.\end{cases}$$
**In particular $v_2(3^a+3^b) \le 2$ always.**

**Proof.** Factor $3^a$ (odd): $v_2(3^a+3^b) = v_2(3^{d}+1)$ with $d = b-a$.
Since $3^2 = 9 \equiv 1 \pmod 8$:
- $d$ even: $3^d = (3^2)^{d/2} \equiv 1 \pmod 8$, so $3^d+1 \equiv 2 \pmod
  8$: $v_2 = 1$.
- $d$ odd: $3\cdot(3^2)^{(d-1)/2} \equiv 3 \pmod 8$, so $3^d + 1 \equiv 4
  \pmod 8$: divisible by $4$, not by $8$: $v_2 = 2$. ∎

This promotes the mod-8 pairing shadows (`TwoAdic406.pair_mixed`,
`pair_same`: $9^a+3\cdot9^b\equiv4$, $9^a+9^b\equiv 2 \pmod 8$) to the full
valuation law, and it is the $k\le 2$ case of the entropy-scale question with
a **constant** answer.

### §8.2 THEOREM U6.b (the popcount ladder; the popcount-2 riders classified)

**(i) Parity rung:** $\sum_{i\in S}3^i \equiv |S| \pmod 2$ (each $3^i$ odd),
so $v_2(n(S))\ge 1$ requires $|S|$ even. (This is the $k=0$ census rung
$M_0 = |S|$ of `CascadeLaw406.list_bridge_two`.) Hence riders have **even
popcount**.

**(ii) Popcount 1:** $n = 3^i$ is a power of two iff $i=0$: $n=1=2^0$ ($K=0$).

**(iii) Popcount 2:** the only $0/1$-ternary sum of two powers of three that
is a power of two is $1+3 = 4$. Hence the popcount-2 rider set is exactly
$\{4\}$ ($K=1$), and this is a complete universal classification with no
census and no decide.

**(iv) Popcount 3 is dead** (by (i): the sum is odd).

**(v) The smallest open popcount is 4** — precisely where the campaign's
$LX$ counterexample $3^0+3^7+3^8+3^{13}=2^9\cdot 3131$ and the far-cap
family of Theorem U4.b live.

**Proof.** (i): $3^i \equiv 1 \pmod 2$; a sum of $|S|$ odd numbers is
$\equiv |S| \pmod 2$. (ii): $3^i = 2^{2K}$ forces (unique factorization, or
simply: odd = even unless zero) $i = 0$. (iii): a popcount-2 rider has
$v_2(n)=2K \in \{1,2\}$ by Theorem U6, so $2K = 2$, $K=1$, and $n = 4$; the
representation of $4$ as $3^a+3^b$ forces $a = 0, b = 1$ (the only pair with
$3^a+3^b = 4$: $a=0$ gives $1+3^b=4 \Rightarrow b=1$; $a\ge1$ gives
$\ge 3+9 > 4$). (iv) is (i). ∎

*Consistency with the arsenal:* `erdos406_digit_floor` (Kernel 38) proves the
$k\ge3$ floor $D\ge4$ by machine; U6.b proves the sharper ladder by hand. The
two `decide` instances D4 ($16=121_3$, $64=2101_3$) are now *explained*
rather than merely checked: $16 = 3^0+3^2$-scale candidates die by U2.b
(magnitude) — indeed both $K=2,3$ are in the killed window $\{K\log_3
4\}\ge\log_3(3/2)$ ($0.524, 0.786$) — so the $C=3$ squeeze's finite
remainder can be discharged by the **universal** magnitude filter of §4
instead of `decide`.

---

## §9. ADVERSARIAL AUDIT (I attack my own steps)

A rival auditor's checklist against every load-bearing step above.

**A. The reformulation law (U1).**
*Attack:* "The equivalence (2)$\iff$(3) uses `moment_tower`'s
mod-equality; is the sum split $n = P_t + 2^t R$ legitimate for lists with
repeated positions?" — Yes: $n(S) = \sum_{i\in S}3^i$ handles $S$ as a set
(0/1 digits); repeated positions cannot occur in a 0/1-ternary digit reading
(digit ∈ {0,1}), and the Lean theorem is stated on lists but the rider
application is on the digit predicate. *Attack:* "Does (5) really say the
deep rungs are trivial?" — At $t > M$, $P_t = n$ exactly, so the depth-$t$
lattice condition is the divisibility statement verbatim; the carry cascade
(4) at levels $> M$ reads $c_j$ even with $c_j = n/2^j$ — the sizes
$2^{j}\mid n$ for $M < j < t$. Nothing nontrivial is lost; the informative
rungs are $k \le M$, and they are still equivalent to divisibility by (3).
The law stands.

**B. The magnitude window (U2.a/b).**
*Attack:* "The window uses real logarithms — is the boundary case
excluded?" — Yes: the boundary $\delta = \log_3(3/2)$ would force
$3^{M+1} = 2^{2K+1}$ (odd $=$ even); alternatively $\log_3 4$ irrational by
parity. *Attack:* "Is `ternaryLog3` really $\lfloor\log_3\cdot\rfloor$?" —
By `three_pow_ternaryLog3_le` ($3^{\mathrm{ternaryLog3}(n)} \le n$) plus the
reader's construction (`CardinalWorlds.lean`), yes for the rider application;
the integer form U2.b is stated directly on $M$ so nothing hidden rides on
the reader. *Attack:* "U2.c's density argument — 'an infinite dense set
meets every nonempty open interval infinitely often' — prove it." — If the
meet were finite, delete those finitely many points from the open interval
$W$; a nonempty open interval minus finitely many points contains a
nonempty open subinterval, which the dense orbit must enter — contradiction.
The march lemma (Step 2) is the standard pigeonhole-to-density argument; the
step size is exactly $\|q\alpha\| = \eta$ and the orbit $\{kq\alpha\}$ wraps
the circle in steps of $\eta$, hitting within $\eta$ of every point. Sound.

**C. The rider-count law (U3).**
*Attack:* "The injectivity step needs $3^{j_0} > X$ — check the boundary
$X = 3^{m}$ exactly." — $j_0 = \lfloor\log_3 X\rfloor + 1 = m+1$ when $X =
3^m$: $3^{j_0} = 3^{m+1} > X$ ✓. *Attack:* "Does every rider $K \le X$
really lie in $\mathrm{dust}(j_0)$?" — `dust_rider_classes` requires
$K < 3^j$: $K \le X < 3^{j_0}$ ✓, and all digits of $4^K$ avoid 2 by the
rider hypothesis; `dust_spec` then gives membership ✓ (machine-checked
parents). *Attack:* "Could two riders share a dust class?" — Only if
$3^{j_0} \mid K_1 - K_2$ with $0 < |K_1-K_2| \le X < 3^{j_0}$: impossible ✓.
*Attack:* "Is the envelope U3.b tight enough to matter?" — It is an upper
envelope; I do not claim matching lower bounds (the census's 1015 at level 13
below $2\cdot10^5$ vs envelope 8192 shows real slack). The law's claims are
upper bounds only. Sound.

**D. The porosity laws (U4).**
*Attack:* "U4.a's greedy path construction — every node has two live
children *forever*?" — The killing-trit law `pow4_killing_trit` is stated for
**every** $r, t, j$ with no hypotheses; the "exactly one dead child"
structure is level-independent; so every live node at every level has two
live children, and the greedy path never stalls ✓. The 3-adic exponentiation
continuity is the period law (`digit_period`, `four_pow_3j_struct`) ✓.
*Attack:* "U4.b — the induction's parity step: re-derive." —
$13+3^{d'} = 2^v(e + c_v3^d)$ with $c_v3^d$ odd; $2^{v+1}$ divisibility of
the left side is parity of $e + c_v3^d \equiv e+1$; the two candidates have
opposite divisibility parity, so exactly one lifts ✓. The base $v=8$ is the
closed identity $13+243=256$ ✓. The width sum is geometric ✓. *Attack:*
"Does U4.b contradict the cap conjecture $v_2^*\le M+4$?" — No: the
construction has width $\approx 2^{v-1} \gg v + 4$; the porosity family is
exponentially wide, which is exactly the content of the open seam (the cap
conjecture constrains *linear* width). Consistent with §7's sandwich ✓.
*Attack on U4.c:* "The claim 'no 3-adic congruence family excludes riders'
— but `GhostExtinction`'s collapse to three $\pi$-points *is* a 3-adic
statement narrowing riders." — Correct and important: the collapse narrows
the *candidate set* to three 3-adic points; what no 3-adic argument can do
is *exclude naturality* of those points, because the 3-adic conditions are
satisfiable in $\mathbb{Z}_3$ themselves (U4.a). The final exclusion of the
$\pi$-points must invoke the archimedean size ($4^\kappa$ for natural
$\kappa$) or the compression grant (G2). U4.c claims insufficiency of the
pure towers, not of the mixed machinery — and that is exactly what is
proved.

**E. The pair law and ladder (U6).**
*Attack:* "Popcount-2 rider classification: did you miss $K$ with $v_2 =
1$?" — $v_2 = 2K = 1$ is not an even integer; $K \ge 1$ forces $2K \ge 2$;
the pair values are $\{1,2\}$; only $2K=2$ ⟹ $K=1$ ✓. *Attack:* "Popcount 3
dead — but what about $n=1$ ($K=0$, popcount 1)?" — Covered in (ii) ✓.

**F. The defect ledger.**
*Attack:* "You call the $480+21$ census a defect, but it is honestly carried
as a hypothesis in the composition theorem." — Both true: the ledger records
that the *classification output* has a finite-verification component under
BOSS's standard, independent of the honesty of the carrying. The strict
reading (flagship route, §10.1) removes it.

**G. Overall mislabeling risk.** Every theorem above is either proved in
this document from machine-checked parents, or cited with file and theorem
name. The open items are labelled OPEN in §10 and §11. No partial result is
presented as complete; the classification of riders remains
$K \in \{0,1,4\}$ **conjecturally** (corpus expectation), proven below
$2^{500}$ by census (evidence-bounded), and open above.

---

## §10. THE OPEN CORE, EXACTLY (the surviving wall)

### §10.1 CAP and SLOPE — the two equivalent forms of the kill, and the census dependence

**CAP($C$):** for every primitive Cantor $n$ ($0/1$-ternary, $n\equiv1
\bmod 3$), $v_2(n) \le \lfloor\log_3 n\rfloor + C$ — equivalently (U1):
$v_2^*(M) \le M + C$ for all $M$.
**SLOPE($\alpha$):** $v_2^*(M) \le \alpha M + \beta$ for all $M$, for some
$\alpha < \log_2 3$ and explicit $\beta$.

- The machine-checked chain (`cap_squeeze`, `cap_rider_bound`,
  `erdos406_no_riders_above_250_of_cap`) gives: **CAP($C\le 185$) ⟹ every
  rider has $K\le 250$**. Finishing from there needs the $k\le 500$ census
  (defects D1/D2) — or, at $C=3$, only the two closed instances D4, which
  §8.2 replaces by the universal magnitude filter: **CAP(3) closes #406 with
  zero computational components.**
- **SLOPE($\alpha$) with any $\alpha<\log_2 3$ closes #406 outright with no
  census and no cap composition**: a rider has $2K = v_2 \le \alpha M +
\beta$ and $M \le K\log_3 4$, so $2K \le \alpha\log_3 4 \cdot K + \beta <
2K + \beta$… precisely, $\alpha\log_3 4 < \log_2 3 \cdot \log_3 4 = 2$, so
$K(2 - \alpha\log_3 4) \le \beta$: **every rider has $K \le \beta/(2-\alpha\log_3 4)$, a universal constant bound; the three small instances then
  finish the classification (§8.2).** This is the pure-universal flagship:
  *any* improvement of the trivial magnitude slope by any $\varepsilon$
  closes the problem outright. The trivial slope is exactly tight at riders
  (U2.a(ii)); the improvement must be anti-concentrative.

**Status: OPEN.** No CAP($C$) for any $C$; no SLOPE($\alpha$) for any
$\alpha<\log_2 3$; not even $v_2^*(M) \le M^{1+\varepsilon}$-type
improvements are known to me. The contentful range of CAP($C$) is $M >
C/\log_2(3/2) \approx 1.71\,C$ — beyond any conceivable exhaustive check
(the campaign's exhaustive curve stops at $M=34$; the MITM frontier would
need to reach $M \approx 318$ for $C=185$, i.e. subset optimization over
$2^{319}$ candidates — infeasible). **The cap cannot be censused into
existence; it must be proven.**

### §10.2 The porosity gap (the width–depth seam)

By U4.b/U5 the known unconditional constructions achieving depth $v$ need
width $\ge 2^{v-1}$; the conjectured truth is depth $\approx M + O(1)$ at
width $M$. The gap between exponential and linear width-for-depth is
exactly the CAP seam. **Open:** *does there exist a family of position sets
with $v_2(n(S_v)) \ge c\cdot\max S_v$ for any $c > 0$?* (The best known is
$c \to 0$ logarithmically.) Dually: *is there any $M$ with $v_2^*(M) >
M+4$?* (None below $M=35$; the census is evidence only.)

### §10.3 The entropy law (the campaign's named conjecture, sharpened)

**CONJECTURE (E):** $v_2(n(S)) \;\le\; k\log_2\!\bigl(e(M+1)/k\bigr) + O(1)$,
where $k = |S|$ is the popcount. The law is **sharp**: the witness
$\{0,1,2,5\}$ has $k=4$, $M=5$, $v_2 = 8$, and $4\log_2(e\cdot6/4) =
4\cdot\log_2 4.077 = 8.05$ — the conjecture is saturated to $0.6\%$ by the
actual rider $256$. Theorem U6 is the $k\le 2$ case (constant cap); the
porosity family is the $k=4$ counterweight (unbounded depth, exponential
width). **Open at every $k\ge 4$** — and by §8.2(v), popcount 4 is the
smallest open case of the whole problem.

### §10.4 The residual grants of the ghost front (cited)

The (G1') non-naturality of the three $\pi$-points and (G2) the
depth-$\sigma$ compression (`GhostExtinction406.lean`) remain unproven
conditions; the depth-100 pins are evidence. By U4.a these grants are
*necessary* forms of a mixed archimedean/$p$-adic argument; they are not
provable by pure 3-adic congruences.

### §10.5 The hybrid next-front (new, named here)

Riders must simultaneously (a) survive the dust tree to level
$j_0=\lfloor\log_3 X\rfloor+1$ (U3: at most $2^{j_0}$ candidate classes
below $X$) and (b) be magnitude-permitted (U2: $\{K\log_3 4\} <
\log_3(3/2)$, a $\approx 36.9\%$ window). **Open question (H):** *how many
of the $2^{j_0}$ dust classes mod $3^{j_0}$ contain a magnitude-permitted
natural $\le X$?* Any uniformity of the fractional parts
$\{K\log_3 4\}$ along the 3-adic dust classes — a
Mahler-class question about the interaction of an irrational rotation with
a 3-adic Cantor set — would compound the two filters into a direct finiteness
bound $R(X) = O(1)$. This is, to my knowledge, open, and is the exact
composed shape of the wall: **archimedean rotation uniformity on 3-adic
fractal classes.**

---

## §11. STATUS TABLE

| Statement | Status | Where |
|---|---|---|
| Reformulation law U1 (moment lattice $\equiv$ divisibility; degeneration at $t>M$) | **PROVEN-UNIVERSALLY** | §3 |
| Size ceiling + exact tightness $\log_3 4\cdot\log_2 3 = 2$ | **PROVEN-UNIVERSALLY** | §4.1 |
| Magnitude window: killed iff $\{K\log_3 4\}\ge\log_3(3/2)$ | **PROVEN-UNIVERSALLY** | §4.1–4.2 |
| Magnitude irreducibility (infinitely many permitted; no magnitude-only closure) | **PROVEN-UNIVERSALLY** | §4.3 |
| Rider-count law $R(X)\le 2^{\lfloor\log_3 X\rfloor+1}\le 2X^{\log 2/\log 3}$ | **PROVEN-UNIVERSALLY** (new law) | §5.1 |
| Survivor envelope $2^j(\lfloor X/3^j\rfloor+1)$ | **PROVEN-UNIVERSALLY** | §5.2 |
| 3-adic porosity: infinite dust paths / 3-adic Cantor exponents exist | **PROVEN-UNIVERSALLY** (existence; the $\le3$-point collapse is `GhostExtinction406`) | §6.1 |
| 2-adic porosity: far-cap family at every depth $v$, width $<2^{v-1}$ | **PROVEN-UNIVERSALLY** (new induction) | §6.2 |
| Dual-porosity: each $p$-adic tower alone insufficient; mixed architecture forced | **PROVEN-UNIVERSALLY** | §6.3 |
| Sandwich $\log_2 M + O(1) \le v_2^*(M) \le \log_2 3\cdot M + O(1)$ | **PROVEN-UNIVERSALLY** | §7 |
| Pair law $v_2(3^a+3^b)\in\{1,2\}$; popcount ladder; popcount-2 riders $=\{4\}$ | **PROVEN-UNIVERSALLY** | §8 |
| Moment-size lattice (hockey-stick bound, exact resolution, carry ceiling) and its insufficiency exactly in the CAP-contentful range | **PROVEN-TO-THE-WALL** (derived in full; shown insufficient for any CAP) | Appendix B |
| Analytic front (b) overall: inequalities on binomial-moment sums valid for all $i,t$ | **PROVEN-TO-THE-WALL** | §7, Appendix B |
| CAP($C$) for any explicit $C$ (incl. $C\le 185$) | **OPEN** | §10.1 |
| SLOPE($\alpha$), any $\alpha<\log_2 3$ | **OPEN** (would close #406 outright, no census) | §10.1 |
| Rider finiteness / classification $\{1,4,256\}$ above $2^{500}$ | **OPEN** (= Erdős #406) | §10.1 |
| Entropy conjecture (E) at popcount $\ge 4$ | **OPEN** (sharp at $256$'s witness) | §10.3 |
| Grants (G1'), (G2) of the ghost front | **OPEN** (unproven conditions; depth-100 pins are evidence) | §10.4 |
| Hybrid uniformity question (H) | **OPEN** (newly named) | §10.5 |

**The one-line verdict.** The cascade front's universal machinery is now
complete on five new laws (U1 reformulation, U2 magnitude, U3 rider-count,
U4 dual-porosity, U6 pair-ladder), the census dependence is isolated to
exactly one missing universal law — CAP/SLOPE — and the wall is measured
exactly: the truth of $v_2^*(M)$ lives somewhere between $\log_2 M + O(1)$
and $\log_2 3 \cdot M + O(1)$, with the conjecture at slope $\approx 1$,
and every pure $p$-adic or pure magnitude route is *provably* insufficient.

---

## APPENDIX B — THE MOMENT-SIZE LATTICE (front (b) in full)

*The analytic inequalities on the binomial-moment sums, valid for all $i,t$ —
developed and taken to their wall.*

**B.1 (Hockey-stick moment bound).** For $S\subseteq[0,M]$ and every $k$:
$$M_k(S) \;=\; \sum_{i\in S}\binom{i}{k} \;\le\; \sum_{i=0}^{M}\binom{i}{k} \;=\; \binom{M+1}{k+1}.$$
*Proof (induction on $M$, self-contained).* The partial-sum identity
$\sum_{i=0}^{M}\binom{i}{k} = \binom{M+1}{k+1}$ is Pascal's telescoping:
$\binom{i}{k} = \binom{i+1}{k+1} - \binom{i}{k+1}$, so the sum collapses to
$\binom{M+1}{k+1} - \binom{0}{k+1}$, and $\binom{0}{k+1} = 0$ for $k \ge 0$.
The inequality is termwise ($\binom{i}{k} \ge 0$). ∎

**B.2 (Exact resolution identity).** $n(S) = \sum_{k=0}^{M} M_k(S)\,2^k$
exactly (U1's proof). The binomial moments *are* the 2-adic digit-masses of
the value, before carry reduction.

**B.3 (The carry ceiling).** If the cascade holds to depth $t$ then
$c_t = P_t/2^t$ is a positive integer and
$$1 \;\le\; c_t \;=\; \frac{1}{2^t}\sum_{k<t} M_k(S)2^k \;\le\; \frac{n(S)}{2^t} \;\le\; \frac{3^{M+1}-1}{2^{t+1}} .$$

**B.4 (Why the analytic lane dies — the exact computation).** For the cap
question one needs $c_t \ge 1$ to be *impossible* at $t = M + C$. The
ceiling $3^{M+1}/2^{t+1}$ at $t = M+C$ equals $\tfrac32\,(3/2)^M 2^{-C}$,
which exceeds $1$ precisely when $M > \log_{3/2}(3\cdot 2^{C-1}) \approx
1.71\,C + O(1)$ — i.e. **exactly in the contentful range of CAP($C$)** (§10.1).
Below that range the ceiling is $<1$ and the cap is *trivially* true
(consistent with the exhaustive $v_2^*\le M+4$ through $M=34$ being the
$C\le4$ shadow); above it the ceiling grows without bound. So no ceiling
argument of this shape can prove any CAP($C$); what would be needed is an
anti-concentration input — e.g. the entropy conjecture — and that is open.
**The analytic front is proven to its wall.**

## APPENDIX A — NUMERIC SANITY CHECKS (EVIDENCE ONLY)

All checks were run this session (Python, exact integer arithmetic where
applicable); they stand strictly as sanity evidence for the algebra, never
as proof components.

- **A1 (magnitude window).** For every $K \le 400$: the integer test
  ($4^K > (3^{M+1}-1)/2$, $M = \lfloor\log_3 4^K\rfloor$) agrees with the
  fractional-part test $\{K\log_3 4\} \ge \log_3(3/2)$: **0 mismatches**.
  Permitted $K < 60$: $1, 4, 5, 8, 9, 12, 16, 20, 23, 24, 27, 28, \dots$
  (matches the survivors of the trivial bound, incl. the riders $1, 4$).
  $\log_3 4 \cdot \log_2 3 = 2.000\dots$ (exact identity).
- **A2 (rider-count).** $K \le 20000$ with the first 40 ternary digits of
  $4^K$ all in $\{0,1\}$: exactly $\{0,1,4\}$ — consistent with $R(20000)
  \le 2^{\lfloor\log_3 20000\rfloor+1} = 2^{10} = 1024$.
- **A3 (survivor envelope).** Level-$j$ dust survivors below $X=200000$:
  level 7: $11711 \le 2^7(\lfloor X/3^7\rfloor+1) = 11776$; level 11:
  $2331 \le 4096$; level 12: $1527 \le 8192$; the campaign's census
  ($1015$ level-13 survivors) sits inside the level-13 envelope $2^{13}\cdot2$.
- **A4 (porosity lift).** The far-cap induction verified mod-$2^v$ for
  $v = 8,\dots,200$: at every step exactly one of $d, d+2^{v-2}$ lifts, and
  $d_v < 2^{v-1}$ throughout (worst excess over $2^{v-1}+1$: negative).
- **A5 (pair law).** $v_2(3^a+3^b)$ matches the U6 formula for all
  $0\le a<b\le 60$: **0 mismatches**.
- **A6 ($v_2^*$ curve).** Exhaustive $v_2^*(M)$ for $M \le 12$:
  $2,2,3,4,8,8,8,8,8,10,11,11$ — max excess $+3$ (at $M=5$: the witness
  $256$), consistent with the campaign's $M\le34$ curve ($\le M+4$).

---

*The engine never stops; it never lies. In English, always.*
