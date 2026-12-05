# UNIVERSAL_PROOF.md — P289, THE 2-ADIC EXTENSION, THE UNIVERSAL VERSION (W1-g)

Author: Berserker sub-agent W1-g (ROUND-010, wave UNIVERSAL-UNCONDITIONAL,
MATHS v2.0 / prove-that-shit). English only. No emojis.

**THE STANDARD (BOSS's law), enforced here:** every theorem in this document
is UNIVERSAL and UNCONDITIONAL — quantified over ALL tower heights, ALL
parameters, ALL indices. No finite/bounded verification is a proof
component; no cutoffs; no unproven conditions. The battery
`battery289univ.py` (ALL GREEN, `battery289univ_output.txt`) is EVIDENCE
ONLY — it re-checks the theorems' predictions far beyond the old banked
cutoffs, but no theorem below cites it.

**What this round kills.** The K2 round (COMPLETE_PROOF_K2.md) left the
cascade tower laws and the seam analysis bounded: $v_2(d_n)=v_2(n+1)$ and
$v_2(m_n)=v_2(n+1)+v_2(n+2)$ verified only for $n\le 40$, family totals
only for $k\le 8$, the seam congruence only at mod 4, and the obstruction
("2-adic completers exist") certified only by a bounded probe. This round
replaces ALL of it by universal mathematics: Pell/cascade valuation laws
proved for ALL indices by mod-2 periodicity + LTE-style doubling + induction
(the "$v_2(a^{2^t}-b^{2^t})=v_2(a-b)+t\,v_2(a+b)+\ldots$" mechanism, here in
the ramified ring $\mathbb{Z}[\sqrt2]$), the seam chain extended to a full
congruence LADDER valid at every depth $2^m$ with a Hensel-type locality law,
congruence-stability periodicity valid for every modulus, and the obstruction
upgraded from bounded evidence to a THEOREM: exact 2-adic completers exist
at EVERY tower height, infinitely many per height.

---

## §0. THE PROBLEM AND THE K2 INHERITANCE

Erdős #289 (verbatim, corpus / FULL_PROOF_CAMPAIGN/P289/PROOF.md §0):

> Is it true that, for all sufficiently large $k$, there exist finite intervals
> $I_1,\ldots,I_k\subset\mathbb{N}$, distinct, not overlapping or adjacent,
> with $|I_i|\ge 2$ for $1\le i\le k$, such that
> $$1=\sum_{i=1}^k \sum_{n\in I_i}\frac{1}{n}\ ?$$

The k=2 front attacked by K2: windows $W_1=[a,c]$, $W_2=[e,f]$, lengths
$\ge 2$, denominators $\ge 2$, non-adjacent ($e\ge c+2$), asking for
$\sigma(W_1)+\sigma(W_2)=1$, $\sigma([x,y])=\sum_{n=x}^y 1/n$.

**Inherited from COMPLETE_PROOF_K2.md (all universal, all re-derived there;
cited, not reproved except where extended):**
- Lemma K2-1 (unique summit): in any window, $\max v_2$ is attained exactly once.
- Lemma K2-2 (single-window tower law): $v_2(\sigma(W))=-t(W)\le-1$.
- Theorem K2-1 (k=1 kill): no window sum is an integer.
- Theorem K2-2 (collision kill): unequal towers $t_1\ne t_2$ ⟹
  $v_2(\sigma_1+\sigma_2)=-\max(t_1,t_2)\le-1$ ⟹ never an integer, never 1.
- Corollary K2-2.1: any k=2 witness must have equal towers $t_1=t_2=:t\ge1$.
- Theorem K2-3: (i) floor law $v_2\ge 1-t$; (ii) the mod-4 seam law
  ($v_2\ge 2-t \iff [v_2(u_1+u_2){=}1]+k_{t-1}$ even).
- Theorem K2-4 (gap-shadow), K2-5 (merged tower), Lemma K2-3 (prime paving),
  Theorem K2-6 (witness envelope: equal towers, seam, shadow, paving,
  Bertrand placement $e>f/2$, magnitude $a\le f/2$).
- The banked cascade (battery289k2.py Part D / battery289b.py / Erdos289.lean
  §8): sequences $d_0=1,d_1=6$, $d_n=6d_{n-1}-d_{n-2}$; $m_0=2,m_1=14$,
  $m_n=2d_n+m_{n-1}$; structural laws (additive recurrence $d_{n+2}+d_n=6d_{n+1}$,
  Pell invariant $d_{n+1}^2+d_n^2=6d_nd_{n+1}+1$, S-relation
  $d_{n+1}=d_n+2m_n+1$, split core $m_n(m_n+1)=d_nd_{n+1}$) — of these, the
  structural four are Lean-proved universally in `Erdos289.lean` §8, but the
  VALUATION laws and the all-$k$ family totals had NO universal proof anywhere
  in the campaign (bounded machine verification only — see the ledger).

---

## §1. THE DEFECT LEDGER (file-level precision)

Where the K2 lane and its ancestors lean on bounded computation, per-level
checks, or cutoffs — and where this round's theorems kill each entry.

| # | Location | Defect | Status after this round |
|---|----------|--------|------------------------|
| D1 | `COMPLETE_PROOF_K2.md` §6, final block: "$v_2(d_n)=v_2(n+1)$ and $v_2(m_n)=v_2(n+1)+v_2(n+2)$ for $n\le 40$ (dual generation)" | universal laws stated with a 40-cutoff verification; NO derivation anywhere in the lane | KILLED — Thms I.3, I.5 below: both laws proved for ALL $n\ge 0$ |
| D2 | `COMPLETE_PROOF_K2.md` §6: "family totals $\sum_{i<k}\sigma([m_i,m_i+1])=1-1/d_k$ for $k\le 8$ dual-verified" | 8-cutoff on a law stated for all $k$ | KILLED — Thm I.7: telescoping identity proved for ALL $k\ge1$ |
| D3 | `COMPLETE_PROOF_K2.md` §6: "champion bound $v_2(d_k)\le\lfloor\log_2(k+1)\rfloor$" | bound banked on the $n\le 40$ verification only | KILLED — Cor. I.3.1: immediate from Thm I.3, ALL $k$ |
| D4 | `COMPLETE_PROOF_K2.md` Thm 3(ii): the seam law stops at mod 4; `STATUS_K2.md` NEXT-ROUND PATHS names "the seam congruence chain beyond mod 4 (mod 8, 16, …)" as the queue item | per-level check at depth 2 only; deeper descent absent | KILLED — Thm II.1: the full ladder at EVERY depth $2^m$, with locality; level 1 = Thm K2-3(i), level 2 = Thm K2-3(ii) |
| D5 | `COMPLETE_PROOF_K2.md` §6 + `STATUS_K2.md` HONEST SCOPE: "gapped equal-tower pairs with $v_2=0$ exist (battery Part F: 5640 below 80 …)" — the obstruction claim rests on the bounded probe ($\le 80$, len $\le 8$) | scope claim carried by bounded evidence | KILLED — Thms III.1–III.3: exact completers exist at EVERY tower height, infinitely many per height, with universal $\ne 1$ proofs |
| D6 | `battery289b.py` (W64-J): the four structural cascade laws "on the full engine range $n\le 11$" (families $k=5,7$ only) | bounded mirror; the Lean §8 versions are universal, but the lane's own re-cert and the family totals were bounded | KILLED — Thm I.6 (structural four, ALL $n$) and Thm I.7 (families, ALL $k$); battery289univ.py re-certs to $n\le 200$, $k\le 10$ as evidence |
| D7 | `battery289k2.py` Part E (M=36) and Part F (M=80) | bounded batteries — acceptable ONLY as evidence; no theorem of K2 cites them, and after D5 the scope claims do not either | CLEAN (evidence-only role, unchanged) |
| D8 | `battery289k2.py` Part D: "n ≤ 40, dual generation", "$k\le 8$" | the battery itself is bounded — legitimate as evidence, but it was the ONLY support of D1–D3 | SUPERSEDED — battery289univ.py Parts A–C re-cert the same laws at $n\le 200/400$, $k\le 10$ as evidence |

Everything else in the K2 lane (Lemmas K2-1..3, Theorems K2-1..6) is already
universal and needs no repair.

---

## §2. THE TOOLKIT: THE RING $\mathbb{Z}[\sqrt2]$ AND THE $\pi$-VALUATION

Notation: $v_2:\mathbb{Z}\to\mathbb{N}$ (2-adic valuation, $v_2(0)=\infty$),
extended to $\mathbb{Q}$ by $v_2(p/q)=v_2(p)-v_2(q)$; $\mathbb{Z}_{(2)}
:=\{c/d\in\mathbb{Q}: d\ \text{odd}\}$ (the 2-adic localization). For
$x=c/d\in\mathbb{Z}_{(2)}$ (any spelling) and $m\ge1$ define the residue
$x\bmod 2^m:=c\,d^{-1}\bmod 2^m\in\mathbb{Z}/2^m$.

**Lemma T-0 (residue formalism).** $x\bmod 2^m$ is well defined (spellings
$c/d=c'/d'$ give equal residues), and for $x\in\mathbb{Z}_{(2)}$:
$v_2(x)\ge m\iff x\equiv 0\pmod{2^m}$; $v_2(x+y)\ge\min(v_2(x),v_2(y))$
with equality when $v_2(x)\ne v_2(y)$; $v_2(xy)=v_2(x)+v_2(y)$.
*Proof.* Well-definedness: $cd'=c'd$ ⟹ multiplying by $(dd')^{-1}$ (odd, so
invertible mod $2^m$) gives $c\,d^{-1}\equiv c'd'^{-1}$. For $x=c/d$ with $d$
odd, $v_2(x)=v_2(c)$, so $v_2(x)\ge m\iff 2^m\mid c\iff c\,d^{-1}\equiv0$.
The three $v_2$ laws are the standard laws on $\mathbb{Q}$. ∎

The ring: $R:=\mathbb{Z}[\pi]$ with $\pi^2=2$ (i.e. $\pi=\sqrt2$;
$R\subset\mathbb{R}$, commutative, a domain). Norm $N(a+b\pi)=(a+b\pi)(a-b\pi)
=a^2-2b^2\in\mathbb{Z}$, multiplicative, $N(\pi)=-2$.

**Lemma T-1 (the prime $\pi$).** $(\pi)$ is a prime ideal of $R$ and
$R/(\pi)\cong\mathbb{F}_2$ via $a+b\pi\mapsto a\bmod 2$. Consequently
$\pi\mid a+b\pi\iff a$ even; and $v_\pi(a+b\pi)=0\iff a$ odd, where for
$x\ne0$, $v_\pi(x):=\max\{s:\pi^s\mid x\}\in\{0,1,2,\dots\}$.
*Proof.* The map $R\to\mathbb{F}_2$, $a+b\pi\mapsto a\bmod2$ is a surjective
ring homomorphism (it is the evaluation $\pi\mapsto0$, and $0^2=2\cdot0$ in
$\mathbb{F}_2$). Its kernel is $\{a+b\pi: a$ even$\}$, which equals $(\pi)$:
$a$ even ⟹ $a+b\pi=\pi\,(b+\tfrac a2\pi)$; conversely $\pi(c+d\pi)=2d+c\pi$
has even constant part. Hence $R/(\pi)\cong\mathbb{F}_2$, a field, so $(\pi)$
is prime. Divisibility and the $v_\pi$ criterion follow. ∎

**Lemma T-2 (valuation laws in $R$).** For $x,y\in R\setminus\{0\}$:
(i) $v_\pi(xy)=v_\pi(x)+v_\pi(y)$; (ii) $v_\pi(x+y)\ge\min(v_\pi(x),v_\pi(y))$,
with equality when $v_\pi(x)\ne v_\pi(y)$; (iii) $v_\pi(\text{unit})=0$;
(iv) $v_\pi(2)=2$; (v) for integers $m\ne0$: $v_\pi(m)=2v_2(m)$.
*Proof.* (i) Write $x=\pi^a x'$, $y=\pi^b y'$ with $a=v_\pi(x),b=v_\pi(y)$,
$\pi\nmid x',y'$. Then $xy=\pi^{a+b}x'y'$ and $x'y'\not\equiv0\pmod\pi$
(product of two nonzero classes in the field $R/(\pi)$), so
$v_\pi(xy)=a+b$. (ii) $a<b$: $x+y=\pi^a(x'+\pi^{b-a}y')$ with bracket
$\equiv x'\not\equiv0\pmod\pi$. (iii) If $\pi\mid u$ with $u$ a unit then
$1=u\,u^{-1}\in(\pi)$, but $1\not\equiv0$ in $\mathbb{F}_2$. (iv) $2=\pi^2$;
if $\pi^3\mid 2$, write $2=\pi^3w$, take norms: $4=|N(\pi)|^3|N(w)|=8|N(w)|$,
forcing $|N(w)|=1/2\notin\mathbb{Z}$ — impossible. (v) $m=2^{v_2(m)}\cdot
(\text{odd})=\pi^{2v_2(m)}\cdot(\text{odd})$ and $\pi\nmid$ odd integers
(T-1). ∎

**The Pell sequences.** $\eta:=1+\pi\in R$; $N(\eta)=-1$, so $\eta$ is a unit
with $\eta^{-1}=\pi-1$ and $\bar\eta=1-\pi=-\eta^{-1}$. Define integers
$A_k,B_k$ by $\eta^k=A_k+B_k\pi$ ($k\ge0$; $A_0=1,B_0=0$; $A_1=1,B_1=1$).
Since $\eta^2=3+2\pi$, each of $A_k,B_k$ satisfies $X_k=2X_{k-1}+X_{k-2}$;
$B_k$ is the Pell sequence $0,1,2,5,12,29,\dots$

**Lemma T-3 (Pell identities, all $k$).** (i) $A_k^2-2B_k^2=(-1)^k$;
(ii) $2\pi B_k=\eta^k-\bar\eta^k$; (iii) addition: $A_{r+s}=A_rA_s+2B_rB_s$,
$B_{r+s}=A_rB_s+B_rA_s$; (iv) doubling: $A_{2k}=A_k^2+2B_k^2$,
$B_{2k}=2A_kB_k$; (v) difference: $B_{k+2}-B_k=2B_{k+1}$; (vi) for odd $k$:
$2\pi B_k=\eta^k+\eta^{-k}$; (vii) Cassini: $B_k^2-B_{k-1}B_{k+1}=(-1)^{k+1}$,
so for odd $k$: $B_k^2-1=B_{k-1}B_{k+1}$.
*Proof.* (i) $N(\eta^k)=N(\eta)^k=(-1)^k$. (ii) Subtract
$\eta^k=A_k+B_k\pi$ from its conjugate. (iii) Multiply $\eta^r\eta^s$ and
compare coefficients. (iv) $s=r=k$. (v) From the recurrence. (vi) For odd $k$,
$\bar\eta^k=(-\eta^{-1})^k=-\eta^{-k}$, so (ii) reads $2\pi B_k=\eta^k+\eta^{-k}$.
(vii) Induction: $\begin{pmatrix}B_{k+1}&B_k\\B_k&B_{k-1}\end{pmatrix}=
\begin{pmatrix}2&1\\1&0\end{pmatrix}^{k}$ — base $k=1$ is the matrix itself;
multiplying by $\begin{pmatrix}2&1\\1&0\end{pmatrix}$ on the right uses the
recurrence twice — so the determinant is $(-1)^k$, i.e.
$B_{k+1}B_{k-1}-B_k^2=(-1)^k$. ∎

**Lemma T-4 (the unit $\gamma=\eta^2$).** $\gamma:=3+2\pi=\eta^2$;
$N(\gamma)=1$, $\gamma^{-1}=\bar\gamma=3-2\pi$, $\gamma+\gamma^{-1}=6$, so
$\gamma$ is a root of $x^2-6x+1$ and for all $n\ge2$:
$\gamma^n=6\gamma^{n-1}-\gamma^{n-2}$; consequently $B_{2n}=6B_{2n-2}-B_{2n-4}$
(all $n\ge2$; the even-indexed Pell run satisfies the cascade recurrence).
*Proof.* $N(\gamma)=9-8=1$; $\gamma+\bar\gamma=3+2\pi+3-2\pi=6$; multiply
$\gamma^{n-2}(\gamma^2-6\gamma+1)=0$. For the last claim, $\gamma^n=\eta^{2n}
=A_{2n}+B_{2n}\pi$; the $6$-recurrence for $\gamma^n$ gives, on $\pi$-
coefficients, $B_{2n}=6B_{2n-2}-B_{2n-4}$. ∎

---

## §3. FRONT I — THE CASCADE TOWER LAWS, UNIVERSAL

Throughout Fronts I and III, $d_n,m_n$ are the banked cascade sequences:
$d_0=1,d_1=6$, $d_n=6d_{n-1}-d_{n-2}$; $m_0=2,m_1=14$,
$m_n=2d_n+m_{n-1}$ ($n\ge1$).

### 3.1 The Pell valuation law

**Theorem I.2 (THE PELL VALUATION LAW).** For every $k\ge1$:
$v_2(B_k)=v_2(k)$.

*Proof.* Three universal pieces.

**(a) Mod-2 periodicity (all indices).** $B_k\equiv B_{k-2}\pmod 2$ (the
recurrence $B_k=2B_{k-1}+B_{k-2}$). By induction on $k$, $B_k\equiv
B_{k\bmod 2}\pmod 2$; since $B_0=0$, $B_1=1$: **$B_{2j}$ is even and
$B_{2j+1}$ is odd, for every $j$.**

**(b) $A_k$ is odd for every $k\ge1$.** T-3(i) mod 2: $A_k^2\equiv(-1)^k
\equiv1\pmod2$, and squares mod 2 are the elements themselves.

**(c) Doubling.** $B_{2k}=2A_kB_k$ (T-3 iv) with $A_k$ odd (b), so
$v_2(B_{2k})=1+v_2(B_k)$ for every $k\ge1$.

Now induction on $a:=v_2(k)$. If $a=0$ ($k$ odd): $B_k$ odd by (a), so
$v_2(B_k)=0=v_2(k)$. If $a\ge1$, write $k=2k'$; by (c) and the induction
hypothesis on $k'<k$: $v_2(B_k)=1+v_2(B_{k'})=1+v_2(k')=v_2(k)$. ∎

### 3.2 Closed forms

**Theorem I.1 (CASCADE CLOSED FORMS).** For every $n\ge0$:
$$d_n=\frac{B_{2n+2}}{2},\qquad m_n=\frac{B_{2n+3}-1}{2}.$$

*Proof.* (d) $B_{2n+2}$ is even (Theorem I.2(a)); set $e_n:=B_{2n+2}/2\in
\mathbb{Z}$. By T-4, $B_{2n+2}=6B_{2n}-B_{2n-2}$, so $e_n=6e_{n-1}-e_{n-2}$
for $n\ge2$; $e_0=B_2/2=1=d_0$, $e_1=B_4/2=6=d_1$. A second-order linear
recurrence with fixed initials has a unique solution (induction on $n$), so
$e_n=d_n$ for all $n$.

(m) $B_{2n+3}$ is odd (I.2(a)), so $f_n:=(B_{2n+3}-1)/2\in\mathbb{Z}$;
$f_0=(B_3-1)/2=2=m_0$. For $n\ge1$, using T-3(v) at $k=2n+1$:
$f_n-f_{n-1}=(B_{2n+3}-B_{2n+1})/2=B_{2n+2}$, while
$m_n-m_{n-1}=2d_n=B_{2n+2}$ (by the (d) part). Two sequences with equal
initial value and equal successive differences coincide (induction on $n$). ∎

### 3.3 The tower laws

**Theorem I.3 (THE d-TOWER LAW).** For every $n\ge0$:
$v_2(d_n)=v_2(n+1)$.

*Proof.* $v_2(d_n)=v_2(B_{2n+2})-1$ (I.1) $=v_2(2n+2)-1$ (I.2)
$=1+v_2(n+1)-1=v_2(n+1)$. ∎

**Corollary I.3.1 (champion bound, universal).** For every $k\ge1$:
$v_2(d_k)=v_2(k+1)\le\lfloor\log_2(k+1)\rfloor$, with equality iff $k+1$ is
a power of $2$. *Proof.* $2^{v_2(k+1)}\le k+1$ gives
$v_2(k+1)\le\log_2(k+1)$; integrality floors it. ∎

### 3.4 The $\gamma$-law (LTE at the ramified prime)

**Theorem I.4 (THE $\gamma$-LAW).** For every $j\ge1$, with
$\gamma=3+2\sqrt2$ and $g(j):=v_\pi(\gamma^j-1)$:
$$g(j)=\begin{cases}2,& j\ \text{odd},\\[2pt] 2\,v_2(j)+3,& j\ \text{even}.\end{cases}$$

*Proof.* Four universal lemmas.

**Lemma G1 (odd case).** $j$ odd ⟹ $g(j)=2$. *Proof.*
$\gamma^j-1=(\gamma-1)(1+\gamma+\cdots+\gamma^{j-1})$. Now
$\gamma-1=2+2\pi=2\eta$ has $v_\pi=2+0=2$ (T-2(iv), $\eta$ unit). The sum
$S$ satisfies $S\equiv j\cdot1\equiv1\pmod\pi$ (each $\gamma^i\equiv1$, as
$\pi\mid\gamma-1$; $j$ odd), so $v_\pi(S)=0$ (T-1). Hence $g(j)=2$. ∎

**Lemma G2 (doubling).** For all $m\ge1$: $g(2m)=g(m)+s(m)$, where
$s(m):=v_\pi(\gamma^m+1)$. *Proof.* Factor
$\gamma^{2m}-1=(\gamma^m-1)(\gamma^m+1)$; apply T-2(i). ∎

**Lemma G3 (sum side, odd).** $m$ odd ⟹ $s(m)=3$. *Proof.*
$\gamma^m+1=(\gamma+1)T$ with $T=\gamma^{m-1}-\gamma^{m-2}+\cdots-\gamma+1$
($m$ terms, valid for odd $m$). $\gamma+1=4+2\pi=2(2+\pi)=2\pi\eta$
(since $\pi\eta=\pi+\pi^2=2+\pi$), so $v_\pi(\gamma+1)=2+1+0=3$. And
$T\equiv\underbrace{1-1+\cdots+1}_{m}=1\pmod\pi$ ($\gamma^i\equiv1$; $m$ odd),
so $v_\pi(T)=0$. ∎

**Lemma G4 (sum side, even).** $m$ even ⟹ $s(m)=2$. *Proof.* First note
$s(m)\ge2$ for EVERY $m$: $\gamma\equiv1\pmod{\pi^2}$ (as $v_\pi(\gamma-1)=2$),
so $\gamma^m\equiv1\pmod{\pi^2}$ and $\gamma^m+1\equiv2=\pi^2\equiv0\pmod{\pi^2}$.
Second, by strong induction on even $m$: $g(m)\ge5$. Base $m=2$:
$g(2)=g(1)+s(1)=2+3=5$ (G1, G3). Step: $m\equiv2\pmod4$:
$g(m)=g(\tfrac m2)+s(\tfrac m2)=2+3=5$ ($\tfrac m2$ odd: G1, G3).
$4\mid m$: $g(m)=g(\tfrac m2)+s(\tfrac m2)\ge5+2=7$ (induction; $s\ge2$
unconditional). Now for even $m$: $\gamma^m+1=(\gamma^m-1)+2$ with
$v_\pi(\gamma^m-1)=g(m)\ge5>2=v_\pi(2)$; the collision law (T-2(ii)) gives
$s(m)=2$ exactly. ∎

**Conclusion.** Write $j=2^a u$, $u$ odd. $a=0$: G1. $a\ge1$, induction on
$a$: $g(2^au)=g(2^{a-1}u)+s(2^{a-1}u)$; at $a=1$ add $s(u)=3$ (G3), at
$a\ge2$ add $s(2^{a-1}u)=2$ (G4). So $g(j)=2+3+2(a-1)=2a+3$. ∎

### 3.5 The $m$-tower law

**Theorem I.5 (THE $m$-TOWER LAW).** For every $n\ge0$:
$v_2(m_n)=v_2(n+1)+v_2(n+2)$.

*Proof.* By I.1 it suffices to prove, for all odd $k\ge3$ (with $k=2j+1$,
$j\ge1$):
$$v_2(B_k-1)=1+v_2(j)+v_2(j+1).\tag{$\ast$}$$

**The product identity.** For odd $k$: $2\pi B_k=\eta^k+\eta^{-k}$ (T-3(vi))
and, at $k=1$: $2\pi=\eta+\eta^{-1}$. Subtract:
$$2\pi(B_k-1)=(\eta^k-\eta)+(\eta^{-k}-\eta^{-1}).$$
Factor the first term $\eta^k-\eta=\eta(\eta^{k-1}-1)$ and the second
$\eta^{-k}-\eta^{-1}=\eta^{-k}(1-\eta^{k-1})=-\eta^{-k}(\eta^{k-1}-1)$; total:
$$2\pi(B_k-1)=(\eta^{k-1}-1)(\eta-\eta^{-k})
=(\eta^{k-1}-1)\,\eta^{-k}\,(\eta^{k+1}-1),$$
using $\eta-\eta^{-k}=\eta^{-k}(\eta^{k+1}-1)$. Since $k\pm1$ are even,
$\eta^{k\mp1}=\gamma^{(k\mp1)/2}$, so
$$2\pi(B_k-1)=\eta^{-k}\big(\gamma^{j}-1\big)\big(\gamma^{j+1}-1\big),
\qquad j=\tfrac{k-1}{2}.$$

**Valuation.** $\eta^{-k}$ is a unit. LHS: $v_\pi=3+2v_2(B_k-1)$ (T-2(iv),
$v_\pi(\text{integer})=2v_2$, T-2(v)). RHS: $v_\pi=g(j)+g(j+1)$ (T-2(i)).
Now $j$ and $j+1$ are consecutive, so exactly one is even. If $j$ is odd:
$g(j)+g(j+1)=2+(2v_2(j+1)+3)$; if $j$ is even: $=(2v_2(j)+3)+2$. Either way
$g(j)+g(j+1)=5+2v_2(j)+2v_2(j+1)$ (the odd one of $j,j+1$ contributes
$v_2=0$). Hence
$$3+2v_2(B_k-1)=5+2v_2(j)+2v_2(j+1),$$
i.e. $(\ast)$. Then $v_2(m_n)=v_2(B_{2n+3}-1)-1$ (I.1)
$=1+v_2(n+1)+v_2(n+2)-1=v_2(n+1)+v_2(n+2)$. ∎

### 3.6 The structural cascade, universal

**Theorem I.6 (STRUCTURAL CASCADE).** For every $n\ge0$:
1. $d_{n+2}+d_n=6d_{n+1}$ (additive recurrence);
2. $d_{n+1}^2+d_n^2=6d_nd_{n+1}+1$ (Pell invariant);
3. $d_{n+1}=d_n+2m_n+1$ (S-relation);
4. $m_n(m_n+1)=d_nd_{n+1}$ (split core).

*Proof.* (1) is the defining recurrence of $d$.

**(2)** Claim: $A_{2n+2}=d_{n+1}-3d_n$ for all $n$. Base $n=0$: $A_2=3=6-3$;
$n=1$: $A_4=17=35-18$. Step: the even-indexed $A$-run satisfies
$A_{2m}=6A_{2m-2}-A_{2m-4}$ (T-4 applied to $\gamma^m=A_{2m}+B_{2m}\pi$), so
$$A_{2n+4}=6A_{2n+2}-A_{2n}=6(d_{n+1}-3d_n)-(d_n-3d_{n-1})
=6d_{n+1}-19d_n+3d_{n-1}.$$
The target $d_{n+2}-3d_{n+1}=(6d_{n+1}-d_n)-3d_{n+1}=3d_{n+1}-d_n$; these
agree iff $3d_{n+1}-18d_n+3d_{n-1}=0$ iff $d_{n+1}+d_{n-1}=6d_n$ — true by
(1). Now apply the norm identity at even index (T-3(i)):
$1=A_{2n+2}^2-2B_{2n+2}^2=(d_{n+1}-3d_n)^2-2(2d_n)^2=d_{n+1}^2-6d_nd_{n+1}
+d_n^2$.

**(3)** $d_{n+1}-d_n=(B_{2n+4}-B_{2n+2})/2=B_{2n+3}$ (T-3(v)) $=2m_n+1$ (I.1).

**(4)** $m_n(m_n+1)=\frac{(B_{2n+3}-1)(B_{2n+3}+1)}{4}
=\frac{B_{2n+3}^2-1}{4}=\frac{B_{2n+2}B_{2n+4}}{4}$ (Cassini T-3(vii) at
odd index $2n+3$) $=d_nd_{n+1}$ (I.1). ∎

### 3.7 The family telescoping

**Theorem I.7 (FAMILY TOTALS, ALL $k$).** For every $i\ge0$:
$$\sigma([m_i,m_i+1])=\frac{1}{d_i}-\frac{1}{d_{i+1}},$$
and consequently for every $k\ge1$:
$$\sum_{i=0}^{k-1}\sigma([m_i,m_i+1])=\frac{1}{d_0}-\frac{1}{d_k}=1-\frac{1}{d_k}.$$

*Proof.* $\sigma([m_i,m_i+1])=\frac{2m_i+1}{m_i(m_i+1)}
=\frac{d_{i+1}-d_i}{d_id_{i+1}}$ (I.6 (3),(4)) $=\frac1{d_i}-\frac1{d_{i+1}}$.
Telescope; $d_0=1$. ∎

### 3.8 Congruence stability (Hensel-type periodicity)

**Theorem I.8 (CONGRUENCE STABILITY).** For all $k\ge0$ and $m\ge1$:
$$B_{k+2^m}\equiv B_k\pmod{2^m},\qquad A_{k+2^m}\equiv A_k\pmod{2^m}.$$

*Proof.* By T-3(iii) with $(r,s)=(k,2^m)$:
$B_{k+2^m}-B_k=A_kB_{2^m}+B_k(A_{2^m}-1)$.
- $v_2(A_kB_{2^m})=v_2(A_k)+v_2(B_{2^m})=0+v_2(2^m)=m$ ($A_k$ odd by
  part (b) of Thm I.2's proof; $v_2(B_{2^m})=v_2(2^m)$ by Thm I.2).
- $v_2(B_k(A_{2^m}-1))\ge v_2(A_{2^m}-1)\ge m$: for $m=1$, $A_2-1=2$; for
  $m\ge2$, $A_{2^m}-1=4B_{2^{m-1}}^2$ — because $A_{2K}-1=A_K^2+2B_K^2-1=
  4B_K^2$ when $K$ is even (T-3(iv) plus T-3(i) $A_K^2=1+2B_K^2$ at even
  $K$) — so $v_2=2+2v_2(B_{2^{m-1}})=2+2(m-1)\ge m$.
So $2^m\mid B_{k+2^m}-B_k$. Similarly
$A_{k+2^m}-A_k=A_k(A_{2^m}-1)+2B_kB_{2^m}$: first term $\ge m$ as above;
second has $v_2=1+m>m$. ∎

---

## §4. FRONT II — THE UNIVERSAL DESCENT LADDER (the seam chain beyond mod 4)

### 4.1 Setup

$W_1=[a,c]$, $W_2=[e,f]$: gapped ($e\ge c+2$), lengths $\ge2$, elements
$\ge2$; **equal towers** $t(W_1)=t(W_2)=t\ge1$; summits $n_1\in W_1$,
$n_2\in W_2$ (unique, K2 Lemma 1), $n_i=2^tu_i$ with $u_i$ odd, $u_1\ne u_2$.
Let $S:=W_1\cup W_2$, and for $0\le j\le t$ let
$S_j:=\{n\in S: v_2(n)=j\}$ (so $S_t=\{n_1,n_2\}$), $q_n:=n/2^{v_2(n)}$
(odd part), and $\Sigma_j:=\sum_{n\in S_j}1/q_n\in\mathbb{Z}_{(2)}$.
Define
$$Z:=2^t(\sigma_1+\sigma_2)=\sum_{n\in S}\frac{2^t}{n}
=\frac{1}{u_1}+\frac{1}{u_2}+\sum_{j=0}^{t-1}2^{\,t-j}\,\Sigma_j
\ \in\ \mathbb{Z}_{(2)}.$$

### 4.2 The ladder and the locality law

**Theorem II.1 (THE DESCENT LADDER + HENSEL LOCALITY).** For EVERY $m\ge1$:
1. **(Ladder)** $v_2(\sigma_1+\sigma_2)\ge m-t\iff Z\equiv0\pmod{2^m}$
   (residue in $\mathbb{Z}_{(2)}$, Lemma T-0);
2. **(Locality)** $Z\equiv Z_m\pmod{2^m}$, where
   $$Z_m:=\frac{1}{u_1}+\frac{1}{u_2}+\sum_{j=t-m+1}^{t-1}2^{\,t-j}\Sigma_j$$
   (levels $j\ge t-m+1$ only; the sum is empty for $m=1$). Equivalently:
   every element of $S$ with $v_2\le t-m$ is **invisible mod $2^m$** — the
   depth-$m$ 2-adic behavior of the pair sum is a function of the top $m$
   levels of the tower alone (the two summits included).

*Proof.* (1) $v_2(\sigma_1+\sigma_2)=v_2(Z)-t$ (valuation shift by
$2^t$), and $v_2(Z)\ge m\iff Z\equiv0\pmod{2^m}$ (T-0).

(2) The contribution of $n\in S$ to $Z$ is $2^t/n=2^{t-v_2(n)}/q_n
=2^{t-v_2(n)}\cdot q_n^{-1}$ with $q_n^{-1}\in\mathbb{Z}_{(2)}$. If
$v_2(n)\le t-m$, i.e. $t-v_2(n)\ge m$, the factor $2^{t-v_2(n)}$ makes the
contribution $\equiv0\pmod{2^m}$. The summits contribute $1/u_1+1/u_2$.
The visible sub-summit levels are exactly $j>t-m$, i.e. $j\ge t-m+1$. ∎

**Corollary II.2 (K2 recovered; the ladder's first rungs).**
- **Level $m=1$ (floor law, K2 Thm 3(i)):** automatic. $Z\equiv
  \frac1{u_1}+\frac1{u_2}\equiv u_2+u_1\equiv0\pmod2$ (odd+odd), so
  $v_2(\sigma_1+\sigma_2)\ge1-t$ for every equal-tower pair, no hypothesis.
- **Level $m=2$ (mod-4 seam law, K2 Thm 3(ii)):**
  $Z\equiv\frac1{u_1}+\frac1{u_2}+2\Sigma_{t-1}\pmod4$; with $h:=v_2(u_1+u_2)$,
  $\frac{1}{u_1}+\frac{1}{u_2}=2^h\frac{w}{u_1u_2}$ ($w$ odd) contributes
  $2\cdot[h{=}1]$ mod 4, and $2\Sigma_{t-1}\equiv2\,k_{t-1}$ (each $1/q\equiv
  1\bmod2$), so $v_2\ge2-t\iff[h{=}1]+k_{t-1}$ even.
- **Level $m=3$ (mod-8, new):** $Z\equiv\frac{u_1+u_2}{u_1u_2}+2\Sigma_{t-1}
  +4\Sigma_{t-2}\pmod8$; e.g. $2\Sigma_{t-1}\equiv2\sum_{v_2(n)=t-1}q_n
  \pmod8$ (since $q^{-1}\equiv q\pmod4$ for odd $q$), $4\Sigma_{t-2}\equiv
  4k_{t-2}\pmod8$, and the summit pair $2^h\,w\,(u_1u_2)^{-1}$ by $h$ and
  $w\,(u_1u_2)^{-1}\bmod 2^{3-h}$. Every deeper level likewise: explicit
  congruences, all parameters, all $t$.

### 4.3 The 2-adic gate and the master classification

**Theorem II.3 (THE 2-ADIC GATE).** For every equal-tower gapped pair:
$\sigma_1+\sigma_2\in\mathbb{Z}$ ⟹ $v_2(\sigma_1+\sigma_2)\ge0$ ⟹ the
ladder completes at $m=t$ ($Z\equiv0\bmod 2^t$) — a tower of $t$
simultaneous congruences, level $\ell$ reading only the elements at levels
$\ge t-\ell+1$. For $\sigma_1+\sigma_2=1$ exactly, one needs moreover the
level-$(t{+}1)$ FAILURE: $v_2(Z)=t$ exactly, i.e. $Z\equiv2^t\cdot
\text{odd}\pmod{2^{t+1}}$ (so that $v_2(\sigma_1+\sigma_2)=0=v_2(1)$).
*Proof.* $v_2(\sigma_1+\sigma_2)=v_2(Z)-t$ (Thm II.1). If $\sigma_1+\sigma_2\in
\mathbb{Z}$ then $v_2\ge0$, so $v_2(Z)\ge t$, i.e. $Z\equiv0\pmod{2^t}$
(Thm II.1 at $m=t$). If moreover $\sigma_1+\sigma_2=1$ then $v_2=0$ exactly, so
$v_2(Z)=t$ exactly, i.e. the level-$(t{+}1)$ rung FAILS: $Z\not\equiv0
\pmod{2^{t+1}}$, equivalently $Z\equiv2^t\cdot\text{odd}\pmod{2^{t+1}}$
(Thm II.1 at $m=t+1$). ∎

**Theorem II.4 (MASTER 2-ADIC CLASSIFICATION OF k=2, universal).**
Every two-window family (lengths $\ge2$, elements $\ge2$, gapped; adjacent
families collapse to k=1 by the banked join law and are dead by K2 Thm 1)
falls in exactly one of:
1. **unequal towers** — dead: $v_2(\sigma_1+\sigma_2)=-\max(t_1,t_2)\le-1$
   (K2 Thm 2, never an integer, never 1);
2. **equal towers, ladder fails** at the least level $m\le t$ with
   $Z\not\equiv0\bmod 2^m$ — dead: $v_2(\sigma_1+\sigma_2)=m-1-t\le-1$;
3. **equal towers, ladder completes** ($v_2(Z)\ge t$): the 2-adic gate is
   passed — $v_2(\sigma_1+\sigma_2)\ge0$; if exact ($v_2(Z)=t$), the sum is
   2-adically indistinguishable from $1$ by valuation alone: the surviving
   class.
*Proof.* Classes 1–3 partition by K2 Cor 2.1 + the ladder; the valuations are
K2 Thm 2 and Thm II.1. ∎

---

## §5. FRONT III — THE OBSTRUCTION MADE UNIVERSAL (the honest boundary's wall)

The K2 honest scope said, on bounded evidence (Part F, $\le80$): equal-tower
2-adic completers exist, so the valuation spine cannot close class 3. Here
that becomes a theorem at EVERY tower height — the obstruction is not a
small-number artifact.

**Theorem III.1 (EXACT COMPLETERS AT EVERY HEIGHT $\ge2$).** For every
$t\ge2$ the pair
$$W_1=[\,2^t,\ 2^t+1\,],\qquad W_2=[\,2^t(2^t-1),\ 2^t(2^t-1)+1\,]$$
has: (a) lengths 2, elements $\ge2$, non-adjacent (gap
$[\,2^t+2,\ 2^{2t}-2^t-1\,]$ nonempty since $2^{2t}-2\cdot2^t-3
=2^t(2^t-2)-3\ge 8-3>0$); (b) equal towers $t$ with summits $2^t$ and
$2^t(2^t-1)$, $u_1=1$, $u_2=2^t-1$; (c) the ladder COMPLETE at level $t$;
(d) EXACT: $v_2(\sigma_1+\sigma_2)=0=v_2(1)$; (e) $\sigma_1+\sigma_2<1$
(indeed $<2/3$), so $\ne1$.

*Proof.* (b) $v_2(2^t)=t>v_2(2^t+1)=0$; $v_2(2^t(2^t-1))=t$
($2^t-1$ odd) $>v_2(2^t(2^t-1)+1)=0$.

(c) The four contributions to $Z$:
$$Z=1+\frac{2^t}{2^t+1}+\frac{1}{u_2}+\frac{2^t}{2^tu_2+1}.$$
Mod $2^t$: $\frac{2^t}{2^t+1}=2^t\cdot(2^t{+}1)^{-1}\in2^t\mathbb{Z}_{(2)}
\equiv0$; likewise $\frac{2^t}{2^tu_2+1}\equiv0$; and $u_2\equiv-1\pmod{2^t}$
gives $\frac1{u_2}\equiv(-1)^{-1}=-1\pmod{2^t}$. So $Z\equiv1+0-1+0\equiv0
\pmod{2^t}$ — ladder complete (Thm II.3 gate passed).

(d) Mod $2^{t+1}$: $(2^t+1)^{-1}\equiv1-2^t$ (since $(2^t+1)(1-2^t)
=1-2^{2t}\equiv1$), so $\frac{2^t}{2^t+1}\equiv2^t$; likewise
$\frac{2^t}{2^tu_2+1}\equiv2^t$ (it is $2^t$ times an odd-residue class);
and $u_2=-(1-2^t)$ gives $u_2^{-1}\equiv-(1+2^t)\equiv-1-2^t$ (since
$(1-2^t)(1+2^t)=1-2^{2t}\equiv1$). Hence
$$Z\equiv1+2^t+(-1-2^t)+2^t=2^t\pmod{2^{t+1}},$$
so $v_2(Z)=t$ exactly and $v_2(\sigma_1+\sigma_2)=0$ exactly (Thm II.3).

(e) $\sigma_1<2^{1-t}\le\frac12$ and $\sigma_2<\frac{2}{2^{2t}-2^t}\le
\frac{2}{12}=\frac16$ for $t\ge2$; total $<\frac12+\frac16=\frac23<1$. ∎

**Theorem III.2 (EXACT COMPLETERS AT HEIGHT 1).** For every odd $u\equiv1
\pmod4$ with $u\ge5$: the pair $[2,3]$, $[2u,2u+1]$ has equal towers $t=1$,
$Z=1+\frac23+\frac1u+\frac{2}{2u+1}$ with $Z\equiv0\pmod2$ (level-1 rung:
$1+0+1+0$) and $Z\equiv2\pmod4$ ($1+2+1+2\equiv6\equiv2$; note
$3^{-1}\equiv3$, $u^{-1}\equiv1$, $2(2u{+}1)^{-1}\equiv2$ mod 4), so
$v_2(\sigma_1+\sigma_2)=0=v_2(1)$ exactly. And the total is never $1$:
$\frac56+\frac1{2u}+\frac1{2u+1}=1$ would force $2u^2-11u-3=0$, whose
discriminant $145$ lies strictly between $12^2$ and $13^2$ — no rational
root. ∎

**Corollary III.3 (INFINITUDE AT EVERY HEIGHT).** At every height $t\ge2$,
EVERY $u=2^{t+1}r+2^t-1$ ($r\ge0$; note $u\ge3$) gives an exact completer
$[2^t,2^t+1]+[2^tu,2^tu+1]$; at height 1, every odd $u\equiv1\pmod4$,
$u\ge5$ does. *Proof.* Same as III.1 with $s:=2r+1$ (odd) in $u=-1+2^ts$:
mod $2^{t+1}$ the four terms give $1+2^t+(-(1+2^ts))+2^t=2^t(2-s)\equiv
2^t\pmod{2^{t+1}}$ ($2-s$ odd) — complete and exact; non-adjacency needs
$2^t(u-1)\ge3$, true for $u\ge3$. ∎

**THE HONEST BOUNDARY — the surviving obstruction, stated exactly.**

**OPEN COMPONENT (P289-k2-ODD).** Does there exist a gapped equal-tower pair
$W_1,W_2$ (lengths $\ge2$, elements $\ge2$) with $\sigma(W_1)+\sigma(W_2)=1$?
By the classification (II.4) and the gate (II.3), such a witness must lie in
class 3 with exact $v_2(Z)=t$ — and by Theorems III.1–III.3 such pairs EXIST
in abundance at EVERY tower height, with $v_2(\sigma_1+\sigma_2)=0=v_2(1)$.
On them, every valuation-only argument is silent: the entire K2/W1-g spine
(Lemma K2-2, Theorem K2-2, the ladder) consists of statements about
$v_2(\sigma_1+\sigma_2)$ alone, and that invariant equals $v_2(1)$ there.
Distinguishing such a total from $1$ requires the ODD part — the
prime-paving seam (K2 Lemma 3: every prime dividing an element of
$S=W_1\cup W_2$ divides at least two of them; no prime of $S$ above $f/2$;
$e>f/2$ (Bertrand); $a\le f/2$ (magnitude)) — combined with the ladder
envelope of Theorem 6/K2. That seam is unconditionally open; no bounded
probe is cited as its evidence here. What is NOT claimed: this document does
not close it, and does not claim progress on the odd part beyond K2's
structural envelope — the boundary is exactly as stated.

---

## §6. ADVERSARIAL AUDIT (every theorem attacked for standard violations)

1. **Thm I.2** — "mod-2 periodicity is a finite check?" No: $B_k\equiv
   B_{k-2}\pmod2$ is an identity of the integer recurrence valid for all
   $k$; the induction $B_k\equiv B_{k\bmod2}$ covers all indices. The
   doubling step $v_2(B_{2k})=1+v_2(B_k)$ + induction on $v_2(k)$
   quantifies over all $k$ via $k=2^a u$. No cutoff.
2. **Thm I.1** — "closed forms verified on a range?" No: uniqueness of
   second-order-recurrence solutions with fixed initials is an induction
   over all $n$; the $m$-form's step uses T-3(v) at arbitrary index.
3. **Thm I.4** — "per-level case checks?" The strong induction in G4 runs
   over all even $m$ with base $m=2$; G1/G3 use residue fields mod $\pi$
   (all elements at once); the closed form is proved for all $j=2^au$.
4. **Thm I.5** — "LTE-at-2 with hidden exceptions?" The product identity
   is proved for all odd $k\ge3$ in the ring; the excluded $k=1$
   ($B_1-1=0$) is outside the theorem's quantification ($j\ge1$). The
   inverse computations used are identities valid for all $t\ge1$
   (e.g. $(1-2^t)(1+2^t)=1-2^{2t}\equiv1\bmod2^{t+1}$).
5. **Thm II.1** — "ladder bounded by $m\le t$?" No: stated for EVERY $m\ge1$;
   for $m>t$ the visible set is all of $S$ (locality still holds).
   The residue formalism (T-0) is well defined for all spellings.
6. **Thm II.4** — rests on K2 Thm 2 (universal, re-derived in K2 with no
   bounded step) and Thm II.1 (this document). Adjacent-collapse uses the
   banked join law (universal identity $\sigma(a,b)+\sigma(b+1,d)=
   \sigma(a,d)$ — an algebraic identity).
7. **Thms III.1–III.3** — "small-height artifacts?" No: every $t\ge2$,
   every $r\ge0$, every odd $u\equiv1\bmod4$; the $\ne1$ proofs are the
   magnitude bound (all $t\ge2$) and the quadratic-irrationality argument
   (height 1) — both universal. The congruence computations are mod $2^t$,
   $2^{t+1}$ for arbitrary $t$.
8. **Battery leakage?** No theorem cites battery output; the battery was
   run AFTER the proofs and is evidence only (its ranges — $k\le400$,
   $n\le200$, $k\le10$, $m\le8$, 4724 pairs, $t\le10$ — sample the
   theorems, never prove them).
9. **Circularity?** Dependency order: T-0..T-4 → I.2 → I.1 → I.3 → I.4 →
   I.5 → I.6 → I.7 → I.8; Fronts II/III use only T-0, I-laws, and K2's
   universal theorems. No cycles.
10. **Overclaim check on the honest boundary:** the open component is
    stated as a question; the "silent spine" claim is restricted to
    valuation-only arguments, which is exactly what the K2 spine is; no
    claim that the odd seam is closed or nearly closed.

---

## §7. STATUS TABLE

| Item | Before this round | After this round |
|------|-------------------|------------------|
| $v_2(B_k)=v_2(k)$ | not stated anywhere | **THEOREM, all $k\ge1$** (I.2) |
| $v_2(d_n)=v_2(n+1)$ | bounded $n\le40$ (D1) | **THEOREM, all $n\ge0$** (I.3) |
| $v_2(m_n)=v_2(n+1)+v_2(n+2)$ | bounded $n\le40$ (D1) | **THEOREM, all $n\ge0$** (I.5) |
| champion bound | bounded (D3) | **THEOREM, all $k\ge1$** (Cor. I.3.1) |
| family totals $1-1/d_k$ | bounded $k\le8$ (D2) | **THEOREM, all $k\ge1$** (I.7) |
| structural cascade (4 laws) | Lean §8 universal; battery $n\le11$ (D6) | **re-derived universally** (I.6) |
| congruence stability $B_{k+2^m}\equiv B_k$ | absent | **THEOREM, all $k,m$** (I.8) |
| seam law | mod 4 only (D4) | **full ladder, every depth $2^m$, + locality** (II.1) |
| 2-adic gate / classification | implicit | **THEOREMS** (II.3, II.4) |
| obstruction (completers) | bounded evidence $\le80$ (D5) | **THEOREM: exact completers at every height, infinitely many** (III.1–III.3) |
| k=2 equal-tower kill | open | **still open — P289-k2-ODD, stated exactly** |

## §8. ARTIFACTS

- This file: `UNIVERSAL_PROOF.md` (the universal extension; existing K2 files
  untouched).
- `battery289univ.py` → `battery289univ_output.txt`: ALL GREEN, 0.2 s.
  Parts A–F as itemized in its header; dual methods throughout (recurrence
  vs matrix powers; division-loop vs bit-trick $v_2$; Fraction vs integer
  cross-multiplication; exact-Fraction residues vs level-formula residues).
  EVIDENCE ONLY — the proof spine of this document is §2–§5.

## §9. NEXT ACTIONS

1. Lean minting of Fronts I–III (I.2, I.3, I.5, I.7, II.1, II.4, III.1) into
   the P289 lane kernel (Erdos289.lean §8 companion) — zero sorry.
2. Attack P289-k2-ODD: combine the ladder envelope (II.3) with prime paving
   at primes $p\in(\sqrt f,f/2]$ ($p\in S\iff2p\in S$) — the only live
   route to the k=2 kill; the 2-adic spine is provably closed out.
3. k=3 front: the ladder generalizes verbatim to $k$-window unions with
   equal towers (the collision law already forces equal towers pairwise) —
   a candidate for the next universal round.
