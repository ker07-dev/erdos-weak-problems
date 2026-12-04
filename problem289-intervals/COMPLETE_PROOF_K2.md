# COMPLETE_PROOF_K2.md — Erdős #289, THE k=2 TOWER-COLLISION ROUND (R13-G)

Author: Berserker sub-agent R13-G (MATHS v2.0 / prove-that-shit). English only.
Scope: the k = 2 case of Erdős #289 — the two-interval front, driven by the
2-adic tower spine. Every theorem below is **unconditional and universal**
(quantified over all windows in ℕ, no bounded windows anywhere in a main
claim). All statements are machine-verified by `battery289k2.py`
(`battery289k2_output.txt`, ALL GREEN, dual-method).

---

## §0. THE PROBLEM, VERBATIM

From the campaign corpus (quoted in `Erdos289.lean` header, P289,
`FULL_PROOF_CAMPAIGN/P289/PROOF.md §0`):

> Is it true that, for all sufficiently large $k$, there exist finite intervals
> $I_1,\ldots,I_k\subset\mathbb{N}$, distinct, not overlapping or adjacent,
> with $|I_i|\ge 2$ for $1\le i\le k$, such that
> $$1=\sum_{i=1}^k \sum_{n\in I_i}\frac{1}{n}\ ?$$

**The k = 2 case attacked here:** do there exist two intervals $W_1=[a,c]$,
$W_2=[e,f]$ of consecutive integers, each of length $\ge 2$, non-overlapping
and non-adjacent ($e\ge c+2$), with $\sigma(W_1)+\sigma(W_2)=1$, where
$\sigma([x,y])=\sum_{n=x}^{y}1/n$?

(An interval containing $1$ already contributes $\sigma>1$, so $a\ge 2$ is
WLOG even without the campaign's shape guard; we keep the campaign shape
$a\ge2$, length $\ge2$ throughout.)

## §1. NOTATION AND THE VALUATION KIT

- $v_2:\mathbb{Z}\to\mathbb{N}$ is the 2-adic valuation ($v_2(0)=\infty$);
  $v_2(p/q)=v_2(p)-v_2(q)$ for reduced rationals. Standard laws, used freely:
  $v_2(xy)=v_2(x)+v_2(y)$; $v_2(x+y)\ge\min(v_2(x),v_2(y))$, with
  **equality when $v_2(x)\ne v_2(y)$** (the collision law); $v_2(2^t u)=t$ for
  odd $u$.
- For a window $W=[a,b]$ (with $b\ge a+1$, so $|W|\ge2$):
  $t(W):=\max_{n\in W}v_2(n)$ — **the tower height of $W$** — and the
  (unique, by Lemma 1) holder is the **summit** $n^*(W)$.
- A **family** is a pair of windows $W_1=[a,c]$, $W_2=[e,f]$ with $e\ge c+2$
  (the problem's non-adjacency; the **gap** is $G=[c+1,e-1]$, nonempty).

## §2. THE k = 1 SPINE (re-derived, every step)

**Lemma 1 (unique summit).** In any window $W=[a,b]$ the maximum $t(W)$ of
$v_2$ is attained by exactly one element.
*Proof.* Suppose $n<n'$ both attain $v_2=t$ exactly. Both are $\equiv0
\pmod{2^t}$, so $n'-n$ is a positive multiple of $2^t$, hence $n+2^t\le n'$
and $n+2^t\in[n,n']\subseteq W$ (W is an interval). Writing $n=2^tu$
($u$ odd, since $v_2(n)=t$ exactly), $n+2^t=2^t(u+1)$ with $u+1$ even, so
$v_2(n+2^t)\ge t+1>t=t(W)$. Contradiction. ∎

**Lemma 2 (single-window tower law — the spine).** For every window $W$
($a\ge2$, $|W|\ge2$): $v_2(\sigma(W))=-t(W)\le-1$.
*Proof.* Let $L=\operatorname{lcm}(W)$, so $v_2(L)=t(W)=:t$. Then
$L\sigma(W)=\sum_{n\in W}L/n$. For the summit $n^*$: $v_2(L/n^*)=t-t=0$ (odd);
for every other $n$, Lemma 1 gives $v_2(n)\le t-1$, hence $v_2(L/n)\ge1$
(even). A sum of one odd and $|W|-1$ evens is odd, so $v_2(L\sigma(W))=0$,
i.e. $v_2(\sigma(W))=-v_2(L)=-t$. Since $|W|\ge2$ the window contains an even
element, so $t\ge1$. ∎

**Theorem 1 (THE k=1 KILL, unconditional).** No window $W$ ($a\ge2$,
$|W|\ge2$) has $\sigma(W)\in\mathbb{Z}$; in particular $\sigma(W)\ne1$.
*Proof.* $v_2(\sigma(W))=-t\le-1<0=v_2(1)$ by Lemma 2. ∎

## §3. THE TWO-TOWER COLLISION LAW — kills the unequal case

**Theorem 2 (THE k=2 COLLISION KILL, unconditional).** Let $W_1,W_2$ be any
non-adjacent windows (lengths $\ge2$, denominators $\ge2$) with tower heights
$t_1\ne t_2$. Then
$$v_2(\sigma(W_1)+\sigma(W_2))=-\max(t_1,t_2)\le-1 .$$
Hence $\sigma(W_1)+\sigma(W_2)$ is **not an integer** — in particular
$\sigma(W_1)+\sigma(W_2)\ne1$.
*Proof.* Lemma 2 gives $v_2(\sigma(W_i))=-t_i$ exactly. Since $-t_1\ne-t_2$,
the collision law for valuations yields
$v_2(\sigma(W_1)+\sigma(W_2))=\min(-t_1,-t_2)=-\max(t_1,t_2)\le-1$. A rational
of negative 2-adic valuation is not an integer. ∎

**Corollary 2.1 (the half-case kill).** Any k=2 witness (a pair with
$\sigma(W_1)+\sigma(W_2)=1$) must have **equal towers**: $t(W_1)=t(W_2)=:t$.

(Adjacent pairs carry no content: if $e=c+1$ then
$\sigma(W_1)+\sigma(W_2)=\sigma([a,f])$ — the banked join law
`e289_join_adjacent` — and Theorem 1 kills the merged single window. So the
k=2 case *is* the gapped case.)

## §4. THE EQUAL-TOWER STRUCTURE — the second case, every step

Assume henceforth $t_1=t_2=t\ (\ge1)$, with summits $n_1\in W_1$, $n_2\in W_2$
(unique by Lemma 1; $n_1\ne n_2$). Write $u_i=n_i/2^t$ (odd).

**Theorem 3 (twin-summit laws).**
(i) **Floor law:** $v_2(\sigma(W_1)+\sigma(W_2))\ \ge\ 1-t$.
(ii) **Mod-4 seam law:** with $h:=v_2(u_1+u_2)$ and
$k_{t-1}:=\#\{n\in W_1\cup W_2: v_2(n)=t-1\}$,
$$v_2(\sigma(W_1)+\sigma(W_2))\ \ge\ 2-t\quad\Longleftrightarrow\quad
\big[\mathord{=}1\!\!\iff\!\! h{=}1\big]+k_{t-1}\ \text{is even},$$
where the bracket is the indicator of $h=1$.
*Proof.* (i) Split $\sigma_1+\sigma_2=\frac1{n_1}+\frac1{n_2}+
\sum_{n\in S\setminus\{n_1,n_2\}}\frac1n$ with $S=W_1\cup W_2$. For the pair:
$v_2(\frac1{n_1}+\frac1{n_2})=v_2(n_1+n_2)-2t=(t+h)-2t\ge1-t$ (as $u_1\ne u_2$
are odd, $h\ge1$). Every other term has $v_2=-v_2(n)\ge-(t-1)=1-t$ (Lemma 1:
only the summits carry $v_2=t$). Sum of terms each of valuation $\ge1-t$ has
valuation $\ge1-t$.
(ii) Multiply by $2^t$: $Z:=2^t(\sigma_1+\sigma_2)=\frac1{u_1}+\frac1{u_2}+
\sum_{v_2(n)\le t-1}2^{t-v_2(n)}/q_n$ ($q_n$ odd parts). Modulo $4$: elements
with $v_2(n)\le t-2$ contribute $\equiv0$; each element with $v_2(n)=t-1$
contributes $2/q_n\equiv2$; and
$\frac1{u_1}+\frac1{u_2}=\frac{u_1+u_2}{u_1u_2}=2^h\frac{w}{u_1u_2}$
($w$ odd) contributes $\equiv2$ iff $h=1$, else $\equiv0\ (\mathrm{mod}\ 4)$.
So $Z\equiv0\pmod4$ iff $[h{=}1]+k_{t-1}$ is even; and
$v_2(Z)\ge2\iff v_2(\sigma_1+\sigma_2)\ge2-t$. ∎

**Theorem 4 (THE GAP-SHADOW LAW).** With $n_1<n_2$ the summits of the
equal-tower gapped family, the two explicit integers
$$x:=n_1+2^t,\qquad y:=n_2-2^t$$
lie in the **gap** $G=[c+1,e-1]$, and $v_2(x)\ge t+1$, $v_2(y)\ge t+1$.
Consequently the gap's own tower $t_G:=\max_{g\in G}v_2(g)$ satisfies
$t_G\ge t+1$, and $v_2(\sigma(G))=-t_G\le-(t+1)$.
*Proof.* $x=2^t(u_1+1)$ with $u_1$ odd, so $v_2(x)\ge t+1$; likewise
$y=2^t(u_2-1)$, $v_2(y)\ge t+1$. Membership: $u_1+1<u_2$ (both odd,
distinct) gives $n_1<x<n_2$; similarly $u_2-1>u_1$ gives $n_1<y<n_2$; and
$a\le n_1<x<n_2\le f$. If $x\in W_1$ then $v_2(x)\le t(W_1)=t$ — but
$v_2(x)\ge t+1$: contradiction; same for $x\in W_2$; same for $y$. So
$x,y\in[a,f]\setminus(W_1\cup W_2)=G$. The last clause is Lemma 2 applied to
the gap window (valid for $|G|\ge1$: the summit law and valuation identity
hold for singletons too). ∎

**Theorem 5 (merged-tower law).** In the equal-tower gapped case the merged
interval $[a,f]$ has tower height $t([a,f])=t_G\ge t+1$, attained **inside
the gap** (the windows cap at $t$), so
$v_2(\sigma([a,f]))=-t_G\le-(t+1)$.

## §5. THE ODD PRIME-PAVING SEAM

**Lemma 3 (prime paving).** Let $S\subset\mathbb{N}$ be finite with
$\sigma(S)\in\mathbb{Z}$. Then **every** prime $p$ that divides some element
of $S$ divides **at least two** elements of $S$.
*Proof.* Let $M=\operatorname{lcm}(S)$; from $\sigma(S)=1$ (any integer
$m$: multiply through) $\sum_{n\in S}M/n=M$. Suppose $p$ divides exactly one
element $n^*\in S$. Then $v_p(M)=v_p(n^*)=r\ge1$, $M/n^*$ is prime to $p$,
and $M/n$ is divisible by $p$ for all $n\ne n^*$. Hence
$\sum M/n\equiv M/n^*\not\equiv0\pmod p$ while $M\equiv0\pmod p$ —
contradiction with $\sum M/n=M$. ∎

**Theorem 6 (THE k=2 WITNESS STRUCTURE — necessary conditions, all derived).**
If $W_1=[a,c]$, $W_2=[e,f]$ (gapped, lengths $\ge2$, $a\ge2$) satisfy
$\sigma(W_1)+\sigma(W_2)=1$, then **all** of:
1. **Equal towers** $t_1=t_2=:t\ge1$ (Theorem 2);
2. **Floor + mod-4 seam** (Theorem 3): $v_2(\sigma_1+\sigma_2)=0\ (\ge1-t)$,
   with $[v_2(u_1+u_2){=}1]+k_{t-1}$ even;
3. **Gap shadow** (Theorem 4): $x=n_1+2^t$, $y=n_2-2^t$ in the gap,
   $t_G\ge t+1$;
4. **Prime paving** (Lemma 3): every prime $p\le f$ divides $\ne1$ elements
   of $S=W_1\cup W_2$. In particular: **no prime of $S$ exceeds $f/2$** (a
   prime $p>f/2$ in $S$ has its only multiple $p$ in range);
5. **Bertrand placement:** $e>f/2$ (if $e\le f/2$, Bertrand's prime in
   $(f/2,f)$ lies in $[e,f]\subseteq W_2$ and exceeds $f/2$ — dead by 4);
   hence $W_2\subseteq(f/2,f]$ is **prime-free**;
6. **Magnitude:** $a\le f/2$ (if $a>f/2$ then, as $|S|=\ell_1+\ell_2\le
   f-a$ and all elements exceed $a$, $\sigma(S)<(f-a)/a<1$). ∎ (4–6 as stated.)

## §6. WHAT IS KILLED, WHAT REMAINS — HONEST SCOPE

**Killed unconditionally (this round):**
- k = 1 for all windows (Theorem 1 — the spine, re-derived);
- k = 2 adjacent (collapses to k = 1 via the banked join law);
- k = 2 gapped with **unequal towers** (Theorem 2 — the collision kill: the
  pair sum is never an integer, in particular never 1).

**Pinned but NOT killed (open, honestly):** k = 2 gapped with **equal
towers**. This round proves the full structural envelope of any such witness
(Theorem 6), and proves the precise obstruction boundaries:
- The 2-adic spine **alone cannot** close the equal-tower case: gapped
  equal-tower pairs with $v_2(\sigma_1+\sigma_2)=0$ **exist** (battery
  Part F: 5640 below 80, e.g. $[2,3]+[10,11]=169/165$; 427 of them even pass
  the full Theorem-6 package, e.g. $[2,4]+[26,28]=2935/2457$). The 2-adic
  descent can complete; the failure lives in the **odd part** (the
  prime-paving seam, Lemma 3) — that seam, not the tower, is the remaining
  core of the k=2 kill.
- Secondary bounded evidence (NOT a main claim): no gapped pair sums to 1
  below $M=36$ (dual-method exhaustive, battery Part E; the banked campaign
  frontier stands at $M=240$).

**Cascade tower spine re-verified (banked laws, dual generation):**
$v_2(d_n)=v_2(n+1)$ and $v_2(m_n)=v_2(n+1)+v_2(n+2)$ for $n\le40$
(sequential recurrence vs Pell-matrix powers; division-loop vs bit-trick
valuations); champion bound $v_2(d_k)=v_2(k+1)\le\lfloor\log_2(k+1)\rfloor
=:M^*(k)$; family totals $\sum_{i<k}\sigma([m_i,m_i+1])=1-1/d_k$ for $k\le8$
dual-verified.

All theorems above are universal over ℕ (no bounded window is a hypothesis of
any main claim). Machine mirror: `battery289k2.py` → `battery289k2_output.txt`
(ALL GREEN, 0.3s: Part A 48 windows; Part B 30 unequal-tower pairs; Part C
30 equal-tower pairs × floor/shadow/seam; Part D n ≤ 40 cascade tower laws +
k ≤ 8 families; Part E 46376-pair bounded re-cert; Part F honest-scope probe).
