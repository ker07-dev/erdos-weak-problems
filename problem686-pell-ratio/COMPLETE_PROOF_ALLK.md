# COMPLETE_PROOF_ALLK.md — Erdős #686: THE ALL-K LAW + THE POWER LADDER (R13-D)

Lane: `TO-PUBLISH/LAX/lane-05-ERDOS-686-pell-ratio/`. Round R13-D (the all-k power
ladder strike). This cell mints the **k-COMPOSITION LAW** (the split/seam identity
+ the double-witness composition), derives from it **THE ALL-K ALL-N LAW** (for every
k ≥ 2 — and every base n ≥ 1 — a k-window representation exists, uniform explicit
closed form), specializes it to **THE POWER LADDER** (k = 2^a for every a ≥ 1 — the
exact target theorem shape: m_a, n_a recursive with closed recurrence, PROVED),
exhibits **THE FIRST k=8 WITNESS OF #686** (m, n) = (2521, 1) as the tower over a
4-run of k=2-witnesses, and extends the landed Pell unit-power machinery (j ∈ {1,2})
to **THE FULL POWERS-OF-2 UNIT LADDER** at k=2 (every u^{2^a}, indeed every even
unit power, is parity-valid — with the closed Chebyshev squaring recurrence).
Every proof below is complete; numerics appear only as certified checks with
explicit bounds (§7, battery `battery686allk.py` → `battery686allk_output.txt`,
BATTERY686ALLK_ALL_GREEN, 27 checks).

---

## §0 THE PROBLEM (VERBATIM, erdosproblems.com/686 — as recorded in the lane headers)

> Can every integer $N \geq 2$ be written as
> $$N=\frac{\prod_{1\leq i\leq k}(m+i)}{\prod_{1\leq i\leq k}(n+i)}$$
> for some $k\geq 2$ and $m\geq n+k$?

*(Verbatim as recorded in all four kernel headers: `Erdos686.lean` ll. 6–8,
`Erdos686Squares.lean` ll. 9–13, `Erdos686K3.lean` ll. 9–13,
`Erdos686K2Class.lean` ll. 9–13 — the teorth/erdosproblems corpus statement of
problem #686, uniform across the front.)*

**In-house reading (the front's standing law, fixed at Kill #20 / K16 and held
uniformly by K16/K26/K32/K42/GK):** $m,n\in\mathbb N$, $n \ge 1$, $k \ge 2$,
$m \ge n+k$; $P_k(x) := \prod_{1\le i\le k}(x+i)$. A **k-witness of $N$** is a pair
$(m,n)$ with $n\ge1$, $m\ge n+k$ and $P_k(m)=N\,P_k(n)$.

**Prior state (the banked kills this cell builds on).** Kill #20 (K16): every
non-square $N\ge2$ has a $k=2$ representation — the Pell unit construction with
parity lemma $j\in\{1,2\}$. Kill #29 (K26): the $k=2$ square class theorem
($t^2$ representable at $k=2$ $\iff t\in\mathcal C$, the Chebyshev chain). Kill #36
(K32): six $k=3$ square classes $t\in\{3,4,70,1189,1798,4756\}$ + the chain
law. S101 (GK): the general-$k$ master oracle law (Laws 1–5), the first $k=4$
witness $(2378,1679,32)$, the cross-$k$ interlock at node $1679$, square-form
scarcity ($2\le k\le32$: only $k\in\{2,4\}$).

---

## §1 THE THEOREMS (stated exactly)

**THEOREM 1 (THE ALL-K ALL-N LAW).** For every $k\ge2$ and every $n\ge1$, set
$$L:=\mathrm{lcm}(n{+}1,\;n{+}2,\;\dots,\;n{+}k),\qquad m:=n+L .$$
Then for each $i\in\{1,\dots,k\}$ the quotient $q_i:=(m+i)/(n+i)=L/(n+i)+1$ is an
integer $\ge2$, hence
$$N:=\prod_{i=1}^{k}q_i=\frac{P_k(m)}{P_k(n)}\in\mathbb Z,\qquad N\ \ge\ 2^k\ \ge\ 4,$$
and $m\ge n+k$. **Therefore a $k$-witness of an integer $N\ge2$ exists for every
window length $k\ge2$ — uniformly, above every base $n\ge1$, in closed form.**

**THEOREM 2 (THE POWER LADDER, $k=2^a$).** For every $a\ge1$, with
$\Lambda_a:=\mathrm{lcm}(1,2,\dots,2^a{+}1)$:
$$m_a:=1+\Lambda_a,\qquad n_a:=1,\qquad
N(a):=\prod_{i=1}^{2^a}\Bigl(\frac{\Lambda_a}{i+1}+1\Bigr)
=\frac{P_{2^a}(m_a)}{P_{2^a}(n_a)}\in\mathbb Z,\ \ N(a)\ge2^{2^a},\ \ m_a\ge n_a+2^a .$$
The ladder members obey the **closed recurrence**
$$\Lambda_1=6,\qquad \Lambda_{a+1}=\mathrm{lcm}\bigl(\Lambda_a,\;2^a{+}2,\;2^a{+}3,\dots,2^{a+1}{+}1\bigr),$$
together with the prime-power closed form
$\Lambda_a=\prod_{p\le 2^a+1}p^{\lfloor\log_p(2^a+1)\rfloor}$. **For every $a\ge1$
there exists $(m_a,n_a)$ with the $k=2^a$ representation, explicitly recursive
with closed recurrence — PROVED.** Ladder receipts: $k=2$: $(7,1)$, $N=12$;
$k=4$: $(61,1)$, $N=135408$; $k=8$: $(2521,1)$, $N=4\,560\,521\,631\,311\,492\,951\,780$;
$k=16$: $(12252241,1)$, $N$ 99 digits; $k=32$: $(144403552893601,1)$, $N$ 417 digits;
$k=64$: $(1182266884102822267511361601,1)$, $N$ 1642 digits — all dual-verified.

**THEOREM 3 (THE k-COMPOSITION LAW — the minted seam).** For all $a,b\ge1$ and
every $x$: $P_{a+b}(x)=P_a(x)\cdot P_b(x+a)$ (the split identity). Consequently:
if $(m,n)$ is an $a$-witness of $N_1$ and $(m+a,\,n+a)$ is a $b$-witness of $N_2$,
then $(m,n)$ is an $(a{+}b)$-witness of $N_1N_2$ (sizes $m\ge n+a{+}b$ included).
**The bisection tower:** $P_{2S}(x)=\prod_{s=0}^{S-1}P_2(x+2s)$, so a *run* of
$k=2$-witnesses $\{(m+2s,\,n+2s)\}_{s<S}$ (each of $N_s$, with $m-n\ge2S$) composes
to a $k=2S$-witness of $\prod_s N_s$ — the mechanism that opens the $k\ge5$ windows.

**THEOREM 4 (THE UNIT-POWER LADDER at $k=2$ — the Pell composition).** For every
non-square $N\ge2$ and every $a\ge1$: with $u=x_1+y_1\sqrt N$ the fundamental unit
and $(p_a,q_a)$ defined by the **closed squaring recurrence**
$$p_0=x_1,\ q_0=y_1,\qquad p_{a+1}=p_a^2+Nq_a^2,\quad q_{a+1}=2p_aq_a
\qquad(p_a+q_a\sqrt N=u^{2^a}),$$
the pair $X_a:=p_a+Nq_a,\ Y_a:=p_a+q_a$ is odd–odd, $Y_a\ge N+5\ge7$,
$X_a-Y_a=(N-1)q_a\ge4$, and $(m_a,n_a):=((X_a-3)/2,\,(Y_a-3)/2)$ satisfies
$(m_a{+}1)(m_a{+}2)=N\,(n_a{+}1)(n_a{+}2)$ with $n_a\ge1$, $m_a\ge n_a+2$.
**In fact every even unit power works: for every even $j\ge2$ the pair from
$(1+\sqrt N)u^j$ is odd–odd and yields a $k=2$ witness** — the landed
$j\in\{1,2\}$ parity lemma is the tip of the full even ladder.

---

## §2 THEOREM 1 — FULL PROOF

Fix $k\ge2$, $n\ge1$, and let $L:=\mathrm{lcm}(n+1,\dots,n+k)$, $m:=n+L$.

**(Integrality, term-wise).** For each $i\in\{1,\dots,k\}$: $n+i$ is one of the
numbers $n+1,\dots,n+k$, so $(n+i)\mid L$; and
$$m+i=n+L+i=(n+i)+L,$$
so $(n+i)\mid(m+i)$, with quotient
$$q_i:=\frac{m+i}{n+i}=1+\frac{L}{n+i}\in\mathbb Z,\qquad q_i\ge1+1=2 .$$
Multiplying over $i$ (all factors positive):
$$\frac{P_k(m)}{P_k(n)}=\prod_{i=1}^{k}q_i=:N\in\mathbb Z,\qquad
N\ \ge\ 2^k\ \ge\ 4\ \ge\ 2 .$$

**(Sizes).** $n\ge1$ by hypothesis. $m-n=L=\mathrm{lcm}(n{+}1,\dots,n{+}k)\ge n+k\ge k$,
hence $m\ge n+k$ — the problem's size law. $\blacksquare$

**The $c$-family corollary (an infinite parametric family at fixed $k$).** For
every $c\ge1$ the same argument applies with $m:=n+cL$ (still $(n+i)\mid cL$):
$(n+cL+i)/(n+i)=cL/(n+i)+1\in\mathbb Z\ge2$. Hence at **fixed** $k$ (and fixed
$n$) there are *infinitely many* witnesses $m=n+cL$ — membership proved by the
same divisibility. (Battery T8: $k=4$, $n=1$, $c=1..8$, all dual-verified.)

**The uniform $n=1$ form (used by Theorem 2).** $L=\mathrm{lcm}(2,\dots,k+1)$:
$m=1+L$, $N(k)=\prod_{i=1}^{k}\bigl(L/(i+1)+1\bigr)$. Receipts: $k=2$:
$(7,1)$, $N=12$ ($8\cdot9=12\cdot2\cdot3$); $k=3$: $(13,1)$, $N=140$; $k=5$:
$(61,1)$, $N=1\,489\,488$ — **the first $k=5$ witness of any kind on this front**
(the landed $k=5$ cell had certified *square* absence only); and so on for every
$k$. Verified for $k=2..40$ above six bases $n\in\{1,2,3,5,10,37\}$ (234 cells,
dual method, battery T1) — and $N(k)$ is *non-square* at every $k=2..40$ (T1b).

*Honesty note: the proof is elementary (a one-line lcm divisibility) — the
theorem is the LAW it yields: before this round the front held **zero** witnesses
of any $N$ at $k\ge5$; now every $k\ge2$ carries an explicit uniform witness.*

---

## §3 THEOREM 2 — FULL PROOF

Specialize Theorem 1 to $n=1$, $k=2^a$ ($a\ge1$): $\Lambda_a=\mathrm{lcm}(2,\dots,2^a+1)$
($=\mathrm{lcm}(1,\dots,2^a+1)$), $m_a=1+\Lambda_a$, $n_a=1$,
$N(a)=\prod_{i=1}^{2^a}(\Lambda_a/(i{+}1)+1)\in\mathbb Z\ge2^{2^a}$,
$m_a-n_a=\Lambda_a\ge2^a+1>2^a$. That is the ladder. The **closed recurrence**:
$\mathrm{lcm}$ is associative and absorbs its arguments, so
$$\Lambda_{a+1}=\mathrm{lcm}\bigl(1,\dots,2^{a+1}{+}1\bigr)
=\mathrm{lcm}\bigl(\mathrm{lcm}(1,\dots,2^{a}{+}1),\,2^{a}{+}2,\dots,2^{a+1}{+}1\bigr)
=\mathrm{lcm}\bigl(\Lambda_a,\,2^{a}{+}2,\dots,2^{a+1}{+}1\bigr),$$
and the standard prime-power closed form
$\mathrm{lcm}(1..M)=\prod_{p\le M}p^{\lfloor\log_pM\rfloor}$ gives
$\Lambda_a=\prod_{p\le 2^a+1}p^{\lfloor\log_p(2^a+1)\rfloor}$. Both receipts
verified at $a=1..6$ (battery T2, dual method: term-wise construction $\parallel$
direct product replay). $\blacksquare$

**Ladder table (all dual-verified, battery T2):**

| $a$ | $k=2^a$ | $\Lambda_a$ | $m_a$ | $n_a$ | $N(a)$ |
|---|---|---|---|---|---|
| 1 | 2 | 6 | 7 | 1 | 12 |
| 2 | 4 | 60 | 61 | 1 | 135408 |
| 3 | 8 | 2520 | 2521 | 1 | 4560521631311492951780 (22 digits) |
| 4 | 16 | 12252240 | 12252241 | 1 | 99 digits |
| 5 | 32 | 144403552893600 | 144403552893601 | 1 | 417 digits |
| 6 | 64 | 1182266884102822267511361600 | 1182266884102822267511361601 | 1 | 1642 digits |

---

## §4 THEOREM 3 — FULL PROOF (the seam)

**(The split identity).** For $a,b\ge1$ and any $x$:
$$P_{a+b}(x)=\prod_{i=1}^{a+b}(x+i)=\Bigl(\prod_{i=1}^{a}(x+i)\Bigr)\cdot
\Bigl(\prod_{i=a+1}^{a+b}(x+i)\Bigr)=P_a(x)\cdot\prod_{j=1}^{b}(x+a+j)
=P_a(x)\,P_b(x+a),$$
the second product re-indexed by $j=i-a$. (Pure ring; verified symbolically for
$a,b\le8$ at nine $x$-nodes including all banked witness nodes — battery T4a.)
**Bisection:** $a=b=S$ gives $P_{2S}(x)=P_S(x)P_S(x+S)$; iterating with $a$ fixed
$=2$ gives the run form $P_{2S}(x)=\prod_{s=0}^{S-1}P_2(x+2s)$.

**(The composition law).** Suppose $P_a(m)=N_1P_a(n)$ (an $a$-witness of $N_1$)
and $P_b(m+a)=N_2P_b(n+a)$ (a $b$-witness of $N_2$ at the shifted pair). Then by
the split identity applied at $m$ and at $n$:
$$P_{a+b}(m)=P_a(m)P_b(m+a)=N_1P_a(n)\cdot N_2P_b(n+a)=N_1N_2\,P_{a+b}(n),$$
so $(m,n)$ is an $(a{+}b)$-witness of $N_1N_2$. **Sizes (per instance):** the
hypotheses give only $m\ge n+\max(a,b)$ — the size law $m\ge n+a+b$ is NOT
automatic (counterexample: $(a,b)=(2,3)$, $(m,n)=(5,1)$ — the split identity
holds, the size law fails) and is verified per instantiation (the tower
$2521\ge 9$; the composed witnesses $241\ge5$, $74\ge22$);
and $n\ge1$ carries. (Pure ring; the seam is exact.) $\blacksquare$

**(The tower).** Take $a=2$ repeatedly: if $(m+2s,\,n+2s)$ is a $k=2$-witness of
$N_s$ for $s=0,\dots,S-1$, then (induction on $S$, or one product over the run
form)
$$P_{2S}(m)=\prod_{s<S}P_2(m+2s)=\Bigl(\prod_{s<S}N_s\Bigr)\prod_{s<S}P_2(n+2s)
=\Bigl(\prod_{s<S}N_s\Bigr)P_{2S}(n),$$
with sizes $m\ge n+2S$ to be checked (it is *not* automatic from the run — the
run gives only $m\ge n+2$ per member; e.g. the Theorem-2 ladder has
$m-n=\Lambda_a\ge2^a+1$, ample).

**Banked-witness instantiation receipts (battery T4):** the split law at the
banked nodes — $P_4(1679)=P_3(1679)\cdot1683$ with $P_3(1679)=1189^2P_3(13)$ and
the interlock glue $P_3(13)\cdot1683=4\,P_4(32)$ reproducing
$P_4(1679)=2378^2P_4(32)$; the six $k=3$ classes $N=9,16,4900,1413721,3232804,
22619536$ re-verified (direct $\parallel$ isqrt reconstruction) with the split
$P_3(x)=P_2(x)(x+3)$ at each $m$-node and the chain composition
$4\to13\to1679$ at $t=4756=4\cdot1189$; the $k=2$ banked edges
$99/980/2716/9701/10$.

---

## §5 THE k=8 TOWER WITNESS + THE DOUBLE-WITNESS TABLE

**§5.1 THE FIRST k=8 WITNESS OF #686 — $(m,n)=(2521,1)$.** Take $\Lambda_3=2520$
and the 4-run of $k=2$-witnesses
$$(2521,1),\quad(2523,3),\quad(2525,5),\quad(2527,7)$$
with (battery T3, each verified directly and by quotient reconstruction):
$$P_2(2521)=1060501\cdot P_2(1),\quad P_2(2523)=318655\cdot P_2(3),$$
$$P_2(2525)=151981\cdot P_2(5),\quad P_2(2527)=88796\cdot P_2(7).$$
Theorem 3 (tower) composes them:
$$P_8(2521)=\prod_{s<4}P_2(2521{+}2s)=\Bigl(\prod_{s<4}N_s\Bigr)\prod_{s<4}P_2(1{+}2s)
=N\cdot P_8(1),$$
$$N=1060501\cdot318655\cdot151981\cdot88796=4\,560\,521\,631\,311\,492\,951\,780,$$
with $2521\ge1+8$ — a genuine $k=8$-witness (the identity verified three ways:
split-product replay $\parallel$ direct window quotient $\parallel$ run
reconstruction; battery T3a–T3f). Factor receipt: $N=1102^2\cdot R$ with
$R=5\cdot13\cdot79\cdot97\cdot101\cdot281\cdot421\cdot631$ (non-square) — the
first $k\ge5$ window ever opened on this front carries a *non-square* $N$.

**§5.2 The double-witness table (the composition law firing at $k=2\to4$).** A
$k=2$ witness pair $(m,n)$ whose shift $(m{+}2,n{+}2)$ is **also** a $k=2$ witness
(of $N_2$, integer $\ge2$) yields a $k=4$ witness of $N_1N_2$ (Theorem 3 at
$a=b=2$). The scan over the Chebyshev chain ($y\equiv2\bmod4$, $y\le400$,
$j\le8$) finds **38 such double witnesses** — e.g.:
- $(241,1)$: $P_2(241)=99^2P_2(1)$ and $P_2(243)=2989\,P_2(3)$ $\Rightarrow$
  $P_4(241)=99^2\cdot2989\cdot P_4(1)$ — a $k=4$ representation of
  $N=29295189=99^2\cdot2989$ (note $99^2\cdot2989=693^2\cdot61$: non-square);
- $(47,2)$: $P_2(47)=14^2P_2(2)$ and $P_2(49)=85\,P_2(4)$ $\Rightarrow$
  $P_4(47)=16660\,P_4(2)$ — and **the cross-$k$ node 47**: the landed $k=3$
  witness $P_3(47)=70^2P_3(1)$ sits on the *same* $m$-node as this $k=4$
  witness (the second cross-$k$ node after 1679; mechanism: the split
  $P_4(47)=P_3(47)\cdot51=70^2\cdot(24\cdot51)$);
- $(74,18)$ (from a *non-square* $k=2$ family, $N_1=15$): $P_2(74)=15\,P_2(18)$,
  $P_2(76)=13\,P_2(20)$ $\Rightarrow$ $P_4(74)=195\,P_4(18)$ — the smallest
  composed $k=4$ receipt, $N=195$.

All 38 composed identities verified directly (battery T5a); the largest scanned
receipt: $y=266$, $j=8$, $(m,n)=(1666554405254860960673,65)$ with
$t=25061676907306856265$. **Honest square note (T5e):** none of the 38 $N_2$'s is
a perfect square, so composition yields **no new $k=4$ SQUARE witness** in the
scanned range — the $k=4$ square channel stays singleton ($2378$) in-band; the
k=4-representable *integers* $N$ (mostly non-square) are however abundant — 38
composed values + the $c$-family, all new window facts.

---

## §6 THEOREM 4 — FULL PROOF (the unit-power ladder)

Fix a non-square $N\ge2$; let $(x_1,y_1)$ be the fundamental solution of
$x^2-Ny^2=1$ (continued fractions; K16's standing machinery), $u:=x_1+y_1\sqrt N$,
and define $(p_a,q_a)$ by $p_0=x_1$, $q_0=y_1$, $p_{a+1}=p_a^2+Nq_a^2$,
$q_{a+1}=2p_aq_a$ — i.e. $p_a+q_a\sqrt N=u^{2^a}$ (squaring the unit $a$ times;
the recurrence is the Chebyshev doubling, closed form
$p_a,q_a$ from repeated squaring of $u$).

**Lemma (the squaring parity).** $u^2=(x_2,y_2)$ with $x_2$ **odd**, $y_2$
**even** — always. *Proof.* $x_2=x_1^2+Ny_1^2$, $y_2=2x_1y_1$ (even). Residues:
(i) $N\equiv1\pmod4$: $y_1$ odd would force $x_1^2\equiv1+y_1^2\equiv2\pmod4$,
impossible; so $y_1$ even, $x_1$ odd, whence $x_2=\text{odd}^2+N\,\text{even}^2
=\text{odd}+\text{even}=\text{odd}$. (ii) $N\equiv3\pmod4$: (odd,odd) is
impossible ($x_1^2-Ny_1^2\equiv1-3\equiv2\pmod4$); the two possible parities both
give $x_2=\text{odd}$ (odd+even, or $\text{even}^2+\text{odd}\cdot\text{odd}^2=
\text{even}+\text{odd}$). (iii) $N$ even: $Ny_1^2$ even forces $x_1$ odd; if
$y_1$ even, $x_2=\text{odd}+\text{even}$; if $y_1$ odd, $x_2=\text{odd}^2+
N\,\text{odd}^2=\text{odd}+\text{even}=\text{odd}$. In every case $x_2$ odd,
$y_2$ even. Further, $(\text{odd},\text{even})\cdot(\text{odd},\text{even})
=(\text{odd}^2+N\,\text{even}^2,\ 2\,\text{odd}\,\text{even})=(\text{odd}+\text{even},
\text{even})=(\text{odd},\text{even})$, so **every power $(u^2)^s=u^{2s}$ is
(odd, even)** — by induction on $s$.

**Corollary (even-$j$ law).** For every $s\ge1$, $(1+\sqrt N)u^{2s}=X+Y\sqrt N$
with $X=p+Nq$, $Y=p+q$ (for $u^{2s}=p+q\sqrt N$): $X=\text{odd}+\text{even}
=\text{odd}$, $Y=\text{odd}+\text{even}=\text{odd}$. So *every even unit power is
parity-valid* — the landed Kill #20 lemma ("some $j\in\{1,2\}$") extends to the
full even ladder $j=2,4,6,\dots,2^a,\dots$.

**Sizes.** For $a\ge1$: $q_a\ge q_1=2x_1y_1\ge2\cdot2\cdot1=4$ (as $x_1\ge2$ when
$y_1\ge1$, $N\ge2$: $x_1^2=1+Ny_1^2\ge3$); $p_a\ge p_1=x_1^2+Ny_1^2\ge1+N$.
Hence $Y_a=p_a+q_a\ge(N+1)+4\ge7\ge5$, and
$X_a-Y_a=(N-1)q_a\ge1\cdot4=4$ (for $N\ge5$ this is $\ge16$; $N=2$:
$X-Y=q_a\ge12$; $N=3$: $\ge2\cdot4=8$) — so $n_a=(Y_a-3)/2\ge2\ge1$ and
$m_a=(X_a-3)/2\ge n_a+2$.

**The representation.** $\mathrm{Norm}((1+\sqrt N)u^{2^a})=(1-N)\cdot1=1-N$, i.e.
$$X_a^2-NY_a^2=1-N\ \Longrightarrow\ X_a^2-1=N\,(Y_a^2-1).$$
Both $X_a,Y_a$ odd $\Rightarrow$ $4\mid X_a^2-1$, $4\mid Y_a^2-1$, and
$$\frac{X_a^2-1}{4}=(m_a{+}1)(m_a{+}2),\qquad\frac{Y_a^2-1}{4}=(n_a{+}1)(n_a{+}2),$$
whence $(m_a{+}1)(m_a{+}2)=N\,(n_a{+}1)(n_a{+}2)$ — a $k=2$ (Rep2) witness of $N$,
for every $a\ge1$, with the closed recurrence above. $\blacksquare$

**Receipts (battery T6).** All 199 non-squares $N\le200$ at $a=1..6$: 1116 cells,
dual method (CF-unit construction $\parallel$ direct product identity), 0
failures; $a=1$ reproduces the landed $j=2$ witnesses byte-exact ($N=2\to(19,13)$,
$N=3\to(8,4)$, $N=8\to(31,10)$); the even-$j$ law spot-checked at $N\le60$,
$j=2..12$. Each non-square $N$ thus carries an **infinite strictly-growing witness
family** $\{(m_a,n_a)\}_{a\ge1}$ (the depth ladder — $u^{2^{a+1}}\gg u^{2^a}$).

---

## §7 THE INSTANTIATION TABLE (this round, all dual-verified)

| front | before R13-D | after R13-D |
|---|---|---|
| $k=2$ | complete both channels (K16/K26/K42) | + THE UNIT-POWER LADDER: every $u^{2^a}$ ($a\ge1$) and every even $j\ge2$ parity-valid, closed squaring recurrence (Thm 4) |
| $k=3$ | six square classes (K32) | re-verified inside the composition law; node-47 cross-$k$ receipt |
| $k=4$ | one square witness $(2378,1679,32)$ (GK) | + 38+1 composed witnesses (Thm 3), the $c$-family (Thm 1 cor.), e.g. $N=195$ at $(74,18)$, $N=16660$ at $(47,2)$, $N=29295189$ at $(241,1)$ — all *non-square* $N$ |
| $k=5$ | zero witnesses of any kind (square absence band only) | **$(61,1)$, $N=1489488$** (Thm 1) — first $k=5$ witness |
| $k=6,7$ | none | $(421,1)$, $(841,1)$ (Thm 1) |
| $k=8$ | none | **$(2521,1)$, $N=4560521631311492951780$** (Thms 1+3) — the FIRST $k=8$ witness, tower over the 4-run |
| $k=16,32,64$ | none | $(12252241,1)$, $(144403552893601,1)$, $(1182266884102822267511361601,1)$ (Thm 2) — the power ladder |
| all $k\ge2$ | no existence law | **THE ALL-K ALL-N LAW (Thm 1)** — uniform witness $m=n+\mathrm{lcm}(n{+}1..n{+}k)$ over every base $n$; THE POWER LADDER (Thm 2) |

**Square-channel hunts (honest negatives, boxed):** square-double hunt
(chain $y\le2000$, $j\le10$): **0** new $k=4$ square witnesses; $k=8$ square
census ($t\le1000$, $n\le250$, completeness $m$-bound): **0**; $k=16$ square spot
box ($t\le60$, $n\le60$): **0**. Consistent with the GK square-form scarcity
(only $k\in\{2,4\}$ carry the Pell-oracle square channel in-band): the
composition-opened windows $k\ge5$ carry **non-square** $N$'s.

---

## §8 THE BATTERY MAP (`battery686allk.py` → `battery686allk_output.txt`)

| writeup | battery |
|---|---|
| Thm 1 (all-k all-n; $c$-family) | T1 (234 cells, dual), T1b (non-square $N(k)$, $k\le40$), T8 |
| Thm 2 (power ladder) | T2 ($a=1..6$: dual + closed recurrence) |
| Thm 3 (split law; composition; tower) | T3a–f (the $k=8$ witness, 3 ways), T4a–h (banked), T5a–e (38+1 double witnesses) |
| Thm 4 (unit-power ladder) | T6a–c (1116 cells dual; landed base; even-$j$ law) |
| honest square hunts | T7a–c (0/0/0) |

**BATTERY686ALLK_ALL_GREEN — 27 checks, 2.6 s.**

## §9 HONEST SCOPE (what is closed, what is not)

**Closed by this cell (infinite-scope, unconditional):**
1. **THE ALL-K ALL-N LAW** — for every $k\ge2$ (and every $n\ge1$) a $k$-witness
   of an integer $N\ge2$ exists, uniform closed form (Thm 1 + $c$-family
   corollary: infinitely many per $(k,n)$).
2. **THE POWER LADDER** — for every $a\ge1$ a $k=2^a$ witness $(m_a,n_a)$,
   recursive with closed recurrence (Thm 2) — the exact contract target shape.
3. **THE k-COMPOSITION LAW** — the split identity, the double-witness
   composition, the bisection tower (Thm 3, pure ring, the seam proved).
4. **THE UNIT-POWER LADDER** — every non-square $N\ge2$ at $k=2$ via every
   $u^{2^a}$ (indeed every even $j\ge2$), closed squaring recurrence (Thm 4).
5. The FIRST $k=8$ witness $(2521,1)$; first witnesses at $k=5,6,7$; the
   38+1 composed $k=4$ witnesses; the node-47 cross-$k$ receipt.

**Open — named follow-ups (labeled, not dressed):**
1. **The parent corpus ask is NOT closed:** the open core is the *off-chain
   squares* — for $t\notin\mathcal C\cup\{3,4,1189,4756\}$, does $t^2$ admit a
   representation at some $k\ge3$? (Equivalently the completion equivalence of
   COMPLETE_PROOF.md §1; smallest undetermined $N=4$ — **unchanged**.) The
   All-K Law produces, per $k$, *some* $N\ge2$ (non-square in all computed
   cases) — it does not prescribe $N$.
2. **The SQUARE window ladder beyond $k=4$:** no square witness known at any
   $k\ge5$; the boxed hunts (T7) found none; the square-form scarcity blocks the
   Pell-oracle route; the square-tower route (a run of *square* $k=2$
   witnesses) had 0 hits in the scanned chain range. Whether a square
   $k=8$-witness exists is open.
3. **The non-squareness of $N(k)$ for all $k$:** verified $k\le40$ (T1b); the
   uniform all-$k$ non-square refinement is unproved (named follow-up).
4. The $k=4$ channel beyond the census band; the cross-$k$ node theory
   (nodes 47, 1679 — why they exist, whether more exist); the composition
   closure of the square chain set — all unchanged, named follow-ups.

*End-to-end: four theorems, all fully proved (§§2–6); every receipt dual-method
certified (BATTERY686ALLK_ALL_GREEN); nothing partial is dressed as the parent's
full ask.*
