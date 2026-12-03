# GENERALK_COMPLETE_PROOF.md — Erdős #686, the general-k master oracle law: COMPLETE PROOFS (T4, Round 012)

Target kernel: `Erdos686GeneralK.lean` (Kernel 686-GK). The mission: mint the
general-k law — the structure the landed k=2 class theorem (`K2CLASS_COMPLETE_PROOF.md`)
and the k=3 witness laws (`Erdos686K3.lean`) share — derive it fully from the lane's
own machinery, and certify it: k=2 byte-agreement with the landed class theorem,
k=3 byte-agreement with the landed witness law, fresh cells at k=4 and k=5.
Every proof below is complete; numerics appear only as certified exhaustive finite
checks with explicit bounds (§6, §8).

**Notation.** $P_k(x) := \prod_{1\le i\le k}(x+i)$ (the k-window product); a
**k-witness of $N$** is a pair $(m,n)$ with $n\ge 1$, $m\ge n+k$ and
$P_k(m)=N\,P_k(n)$ (`RepK`). For $k=2$ this is the landed `Rep2`; for $k=3$ the
landed `Rep3`. All arithmetic in $\mathbb N$ or $\mathbb Z$; every subtraction
exhibited as exact.

---

## §1 THE LAW (stated exactly)

**THE GENERAL-k MASTER ORACLE LAW.** For every $k\ge 2$:

**LAW 1 (the centered master identity, both parities).**
- **(a) odd $k = 2\ell+1$:** with $z := x+\ell+1$,
  $P_k(x) = z\cdot\displaystyle\prod_{j=1}^{\ell}\bigl(z^2-j^2\bigr).$
- **(b) even $k = 2\ell$:** with $C := 2x+2\ell+1$,
  $2^{2\ell}\,P_k(x) = \displaystyle\prod_{j=1}^{\ell}\bigl(C^2-(2j-1)^2\bigr).$

**LAW 2 (the Pell-oracle channel, $k\in\{2,4\}$).**
- **(a)** $P_2(m)=t^2P_2(n)\iff(2m+3)^2-t^2(2n+3)^2=1-t^2$ — the landed master.
- **(b)** $P_4(m)=t^2P_4(n)\iff(m^2+5m+5)^2-t^2\,(n^2+5n+5)^2=1-t^2$ — **NEW**.
- **(c)** In both channels the equation factors as
  $(tV-U)(tV+U)=t^2-1$ — the **divisor oracle**: every $k\in\{2,4\}$ witness is a
  divisor pair $(d_1,d_2)$ of $t^2-1$ with $d_1+d_2\equiv 0 \pmod{2t}$ and the
  channel's residue constraint ($k=2$: $U$ linear-odd; $k=4$: $4U+5=(2m+5)^2$ a
  perfect odd square — the parabola $U=m^2+5m+5$). Per $t$ the oracle is finite
  and complete (no search bounds).
- **(d) Square-form scarcity:** $2^kP_k(x)=W(x)^2-c$ is solvable only at
  $k\in\{2,4\}$ in the certified band $2\le k\le 32$ (odd $k$ impossible by
  degree parity — complete; even $k$ by exact rational elimination — §3.4).
  The Pell-oracle channel is exactly the square-form channel in-band.

**LAW 3 (the composition law, all $k$).**
$P_k(a)=t_1^2P_k(b)\wedge P_k(b)=t_2^2P_k(c)\Rightarrow P_k(a)=(t_1t_2)^2P_k(c)$;
the sizes compose ($a\ge b+k\ge c+2k\ge c+k$).

**LAW 4 (the oracle ratio window, all $k$).** Every k-witness of $t^2$ satisfies
$$\frac{m+k}{n+k}\;<\;t^{2/k}\;<\;\frac{m+1}{n+1}$$
(strict both sides). At $k=2$: $t(n+1)<m+1\wedge m+2<t(n+2)$ (Lean `gk2_window`).

**LAW 5 (the oracle convergence, all $k$).** For fixed $t\ge 2$ and $k\ge 2$,
any k-witness family of $t^2$ with $n\to\infty$ satisfies $m/n\to t^{2/k}$
(at $k=2$: the polynomial shadow of the Pell convergence $X/Y\to t$ — the
landed master bounds $|tY-X|=d_1\le t^2-1$).

---

## §2 LAW 1 — FULL DERIVATION (both parities)

**§2.1 (a) odd $k=2\ell+1$.** Write $x+i$ in terms of the center
$z=x+\ell+1$: $x+i = z+i-(\ell+1)$, and as $i$ runs over $1,\dots,2\ell+1$ the
offset $i-(\ell+1)$ runs over $\{-\ell,-\ell+1,\dots,-1,0,1,\dots,\ell\}$ — every
integer of $[-\ell,\ell]$ exactly once. Hence
$$P_k(x)=\prod_{j=-\ell}^{\ell}(z+j).$$
The $j=0$ factor is $z$ itself; pairing $j$ with $-j$ ($1\le j\le\ell$):
$(z-j)(z+j)=z^2-j^2$ (exact difference of squares, valid in $\mathbb Z$; each
factor positive at the witness habitat). Therefore
$$P_k(x)=z\prod_{j=1}^{\ell}(z^2-j^2).\qquad\blacksquare$$
Instantiations: $k=3$ ($\ell=1$, $z=x+2$): $P_3(x)=z(z^2-1)$ — **the landed
`c3` structure byte-exact**; $k=5$ ($\ell=2$, $z=x+3$): $P_5(x)=z(z^2-1)(z^2-4)$
(no-sub form: $P_5+5z^3=z^5+4z$ — Lean `gk5_center`).

**§2.2 (b) even $k=2\ell$.** Write $x+i = \frac{C + (2i-2\ell-1)}{2}$ with
$C=2x+2\ell+1$. As $i$ runs over $1,\dots,2\ell$ the offset $2i-2\ell-1$ runs
over $\{-(2\ell-1),-(2\ell-3),\dots,-3,-1,1,3,\dots,2\ell-1\}$ — every odd
integer of $[-(k-1),k-1]$ exactly once. Hence
$$2^{2\ell}P_k(x)=\prod_{\text{odd }o\in[-(2\ell-1),2\ell-1]}(C+o)
=\prod_{j=1}^{\ell}\bigl(C-(2j-1)\bigr)\bigl(C+(2j-1)\bigr)
=\prod_{j=1}^{\ell}\bigl(C^2-(2j-1)^2\bigr).\qquad\blacksquare$$
Instantiations: $k=2$ ($\ell=1$, $C=2x+3$): $4P_2(x)=C^2-1$ — **the landed
master identity byte-exact** (Lean `gk2_square`: $4P_2+1=(2x+3)^2$); $k=4$
($\ell=2$, $C=2x+5$): $16P_4(x)=(C^2-1)(C^2-9)$ (Lean `gk4_Cform` in the
no-sub shape $16P_4+10C^2=C^4+9$).

**§2.3 The k=4 square form (the gateway to LAW 2(b)).**
$(C^2-1)(C^2-9) = C^4-10C^2+9$ and $(C^2-5)^2-16 = C^4-10C^2+25-16$ —
identical; hence $16P_4(x)=(C^2-5)^2-16$. For $C$ odd (which $C=2x+5$ is),
$C^2\equiv 1\pmod 8$, so $C^2-5\equiv 4\pmod 8$ is exactly divisible by $4$,
and
$$W(x):=\frac{C^2-5}{4}=\frac{(2x+5)^2-5}{4}=x^2+5x+5\in\mathbb Z\ (\text{odd}),$$
giving the **exact integer identity**
$$\boxed{P_4(x)=W(x)^2-1=(x^2+5x+5)^2-1}$$
(Lean `gk4_square`: $P_4(x)+1=W(x)^2$; verified $x=0$: $24+1=25=5^2$ ✓).
This is the k=4 analogue of the k=2 form $4P_2(x)=(2x+3)^2-1$.

---

## §3 LAW 2 — FULL DERIVATION (the Pell-oracle channel)

**§3.1 (a) k=2, byte-agreement.** $P_2(m)=t^2P_2(n)\iff 4P_2(m)=t^2\,4P_2(n)
\iff (2m+3)^2-1=t^2\bigl((2n+3)^2-1\bigr)\iff X^2-t^2Y^2=1-t^2$ with
$X=2m+3$, $Y=2n+3$ — the master identity of K26 (`erdos686sq_noRep`) and
K42 (T7 step 1) **verbatim** (Lean `gk2_master`, no-sub form
$X^2+t^2=t^2Y^2+1$). ∎

**§3.2 (b) k=4, NEW.** $P_4(m)=t^2P_4(n)\iff W_m^2-1=t^2\,(W_n^2-1)$ (§2.3)
$\iff W_m^2-t^2W_n^2=1-t^2$ with $W_m=m^2+5m+5$, $W_n=n^2+5n+5$ — the **same
Pell form as k=2 with the quadratic substitution** (Lean `gk4_master`,
no-sub form $W_m^2+t^2=t^2W_n^2+1$). ∎

**§3.3 (c) The divisor oracle.** In either channel write $U$ for the m-side
variable ($X$ at k=2, $W_m$ at k=4) and $V$ for the n-side ($Y$, $W_n$). From
$U^2-t^2V^2=1-t^2$: $t^2V^2-U^2=t^2-1>0$ (as $t\ge2$), so $tV>U$ (if $tV\le U$
then $t^2V^2\le U^2$, forcing $t^2-1\le 0$), and
$$(tV-U)(tV+U)=t^2V^2-U^2=t^2-1,$$
with $d_1:=tV-U\ge1$, $d_2:=tV+U>d_1$, $d_2-d_1=2U$, $d_1+d_2=2tV$. Thus every
witness determines a divisor pair of $t^2-1$ with $d_1+d_2\equiv 0\pmod{2t}$.
Conversely a divisor pair with that congruence and matching parity determines
$U=(d_2-d_1)/2$, $V=(d_1+d_2)/(2t)$ solving the master; the witness exists iff
the channel's residue condition makes $U,V$ integral witnesses:
- **k=2**: $U$ must be an odd $\ge 9$ of the form $2m+3$ (automatic for odd
  $U$), $V$ odd $\ge 5$ of the form $2n+3$, $U\ge V+4$ — **exactly the landed
  `divNoRepSmall` check**;
- **k=4**: $4U+5=(2m+5)^2$ and $4V+5=(2n+5)^2$ must be perfect odd squares (the
  parabola $U=m^2+5m+5$), $m\ge n+4$, $n\ge1$.
Per $t$ the divisor set of $t^2-1$ is finite: the oracle is **complete per t**
— no search bounds on $m,n$. ∎

**§3.4 (d) Square-form scarcity — the certified band $2\le k\le 32$.**
*Odd $k$ (complete):* $W(x)^2$ has even degree while $2^kP_k(x)$ has degree
$k$ (odd) — impossible. *Even $k=2\ell$ (exact rational elimination):*
work in the centered variable $C$: $2^{2\ell}P_k=\prod_{j=1}^{\ell}(C^2-o_j^2)$,
$o_j=2j-1$; a square-form $W(C)^2-c$ needs $W$ even or odd in $C$ (since
$W(-C)^2=W(C)^2$ forces $W(-C)=\pm W(C)$), monic of degree $\ell$:
$W=C^{\ell}+a_1C^{\ell-2}+\dots+a_M C^{\ell-2M}$, $M=\lfloor\ell/2\rfloor$ free
unknowns plus $c$ (which absorbs the constant term). Matching the
$C^{2\ell-2j}$ coefficients of $R(C):=\prod(C^2-o_j^2)=C^{2\ell}-E_1C^{2\ell-2}
+E_2C^{2\ell-4}-\cdots$ top-down determines $a_1,\dots,a_M$; the coefficients
$j=M{+}1,\dots,\ell-1$ are then **overdetermined checks**. The elimination is
exact rational arithmetic (`fractions.Fraction`, battery T7e):
- $\ell=1$ ($k=2$): no checks — consistent: $W=C$, $c=1$ ($4P_2=C^2-1$) ✓.
- $\ell=2$ ($k=4$): no checks — consistent: $W=C^2-5$, $c=16$
  ($16P_4=(C^2-5)^2-16$, §2.3) ✓.
- $\ell=3$ ($k=6$): $a_1=-E_1/2=-35/2$ from $C^4$; the $C^2$-coefficient
  demands $a_1^2=E_2=259$, but $(35/2)^2=306.25\ne259$ — **inconsistent** ✗.
- $\ell=4$ ($k=8$): $a_1=-42$, $a_2=105$; the $C^6$-check demands
  $2a_1a_2=-E_3=-12916$, but $2(-42)(105)=-8820\ne-12916$ — **inconsistent** ✗.
- Every even $6\le k\le 32$ fails likewise (first failing $j=\lceil k/4\rceil{+}1$;
  full table in battery T7e). **Scarcity certified in-band: only $k\in\{2,4\}$.** ∎
*(Band statement, honestly scoped: the elimination extends mechanically to any
fixed $k$; the all-$k$ impossibility beyond the band is a named follow-up.)*

---

## §4 LAW 3 (composition) and LAW 4/5 (ratio window and convergence) — FULL PROOFS

**LAW 3.** Substitute $P_k(b)=t_2^2P_k(c)$ into $P_k(a)=t_1^2P_k(b)$:
$P_k(a)=t_1^2t_2^2P_k(c)=(t_1t_2)^2P_k(c)$ — pure ring, every $k$ (Lean
`gk_chain`, symbolic $k$). Sizes: $a\ge b+k$ and $b\ge c+k$ give
$a\ge c+2k\ge c+k$; $n\ge1$ carries through (Lean `gk_rep_chain`). ∎
*Instantiation receipts:*
- **k=3 (landed byte-agreement):** the chain $4\to13\to1679$:
  $P_3(13)=16\,P_3(4)$, $P_3(1679)=1189^2P_3(13)$ $\Rightarrow$
  $P_3(1679)=4756^2P_3(4)$ with $4756=4\cdot1189$ — the landed
  `erdos686k3_chain` + `edge4756` (Lean `gk3_edge4756`).
- **k=2 (the Chebyshev layer structure reproduced):** the chain
  $1\to23\to2399$: $P_2(23)=10^2P_2(1)$ (the family witness at $t=10$),
  $P_2(2399)=98^2P_2(23)$ (the family witness at $t=98$,
  $m=4u^2+4u-1=2399,n=u-1=23$ at $u=24$) $\Rightarrow$
  $P_2(2399)=980^2P_2(1)$ — **the landed `edge980` witness** ($2400\cdot2401=
  5762400=980^2\cdot6$, $t=980=\mathrm{chev}\,10\,3$) **reproduced by the
  composition law**: the composite of two $j=1$-layer witnesses is the
  $j=3$-layer chain value. The Chebyshev-chain structure of the landed class
  theorem IS the composition law instantiated at $k=2$ (Lean `gk2_edge980`).

**LAW 4 (the ratio window).** Let $r_i:=(m+i)/(n+i)$. Since $m>n$ (as
$m\ge n+k$):
$$r_i-r_{i+1}=\frac{(m+i)-(n+i)}{(n+i)(n+i+1)}\cdot\frac{m-n}{1}>0,$$
in fact $r_i-r_{i+1}=(m-n)/((n+i)(n+i+1))>0$, so $r_1>r_2>\cdots>r_k$. Now
$t^2=\prod_{i=1}^{k}r_i$: each $r_i\le r_1$ with $r_k<r_1$, hence
$t^2\le r_1^{k-1}r_k<r_1^k$, i.e. $t^{2/k}<r_1=\frac{m+1}{n+1}$; symmetrically
$t^2\ge r_k^{k-1}r_1>r_k^k$, i.e. $\frac{m+k}{n+k}=r_k<t^{2/k}$ (all in
$\mathbb Q$, exact). ∎ (Lean carries the k=2 form `gk2_window` — proven by the
interlacing argument: $a(a{+}1)=c(c{+}t)$, $t\ge2$ forces $c<a<c+t-1$; full
Lean proof in the kernel. Battery T1d/T3f/T4g/T7d verify the all-k window on
every witness of every $k$.)

**LAW 5 (the oracle convergence).** Fix $t,k$. By LAW 4,
$m<\,t^{2/k}(n+k)-k\le t^{2/k}n+t^{2/k}k$, so $m/n$ stays bounded as $n\to\infty$.
Then
$$t^2=\prod_{i=1}^{k}\frac{m+i}{n+i}
=\prod_{i=1}^{k}\frac{m/n+i/n}{1+i/n}\longrightarrow\Bigl(\frac mn\Bigr)^{k}$$
(each factor $\to m/n$ since $i\le k$ fixed and $m/n$ bounded), whence every
witness family with $n\to\infty$ has $m/n\to t^{2/k}$. At $k=2$ the Pell master
gives the sharper exponential statement: $|tY-X|=d_1\le t^2-1$ bounded, so
$X/Y\to t$ at the Pell rate — $m/n\to t$ is its polynomial shadow. ∎

---

## §5 THE k=2 AND k=3 INSTANTIATIONS (byte-agreement with the landed lanes)

**§5.1 k=2 — byte-agreement with the landed class theorem (Kernel 42 / T7).**
The general-k divisor oracle at $k=2$ (§3.3; **identical in content to the landed
`nogoScan`/`divNoRepSmall`**) was run for all $2\le t\le 20000$ (battery T1/T2):
- The oracle's representable $t$-set is **exactly** the Chebyshev chain set
  $\mathcal C\cap[2,20000]$ ($y\equiv2\bmod4$, $y\ge10$, $j\ge1$): $5037$
  values both sides — **byte-agreement with the class theorem T7 on a 20×
  extension of the landed $t\le1000$ divisor seal** (the landed seal covered
  $t\le1000$: 255 values; this round: $t\le20000$: 5037 values, still exactly
  one witness pair per $t$ — the uniqueness seal extended).
- The witness edges match the landed receipts byte-exact:
  $t=99\to(241,1)$ (`erdos686sq_99`), $t=980\to(2399,1)$ (`edge980`),
  $t=2716\to(9407,2)$ (`edge2716`), $t=9701\to(23761,1)$ (`edge9701`); and the
  Y-law spot receipts $t=10\to(23,1)$, $t=98\to(2399,23)$.
- The master identity $X^2-t^2Y^2=1-t^2$ verified on **all 5037 witnesses**
  (battery T1b), together with the direct product identity and sizes (T1c), and
  the ratio window (T1d).

**§5.2 k=3 — byte-agreement with the landed witness law (Kernel 32).**
Law 1(a) at $k=3$ is the landed `c3` structure ($P_3=z(z^2-1)$, $z=x+2$;
battery T3b); Law 3 at $k=3$ is the landed `erdos686k3_chain` **verbatim**
(Lean `gk_chain` with $k=3$); the composite `edge4756` reproduced (§4). The six
landed witnesses verified dual-method (direct ‖ isqrt-reconstruction, T3a); the
landed censuses re-run and byte-matched: $t\le300$ ($n\le400$) exactly
$\{(3,25,11),(4,13,4),(70,47,1)\}$ (T3c) and $t\le5000$ ($n\le120$) exactly the
six (T3d) — agreeing with `engine686k3_census.py`/`battery686k3.py`.

---

## §6 THE FRESH CELL k=4 — the first k=4 witness, full derivation

**§6.1 The census (complete per t, n unbounded).** The k=4 divisor oracle
(§3.3, k=4 residue: $4U+5=(2m+5)^2$, $4V+5=(2n+5)^2$ perfect odd squares) was
run for all $2\le t\le 10^4$ (battery T4): **exactly one k=4 witness exists in
band — $(t,m,n)=(2378,1679,32)$** — dual-verified:
$$P_4(1679)=1680\cdot1681\cdot1682\cdot1683=7\,994\,422\,608\,480
=2378^2\cdot P_4(32)=2378^2\cdot(33\cdot34\cdot35\cdot36),$$
with the Pell master
$(m^2+5m+5)^2-t^2(n^2+5n+5)^2=1-t^2$ (T4c), the square/C-forms (T4d/e), sizes
$m\ge n+4$ ✓, and the ratio window (T4g). The product-scan dual method
(M2, $t\le3000$, $n\le200$) agrees byte-exact with the oracle restricted to the
same box (T5) — both methods: the single witness $(2378,1679,32)$.

**§6.2 The derivation (how the witness was forced — the Pell intersection).**
In the divisor-pair channel $d_1=1$ (the pair $(1,t^2-1)$): $tV-U=1$, so
$U=tV-1$; and $d_1+d_2=t^2$ gives $V=t^2/(2t)=t/2$ ($t$ even, $t=2V$), hence
$U=2V^2-1$. The parabola constraints $U=m^2+5m+5$, $V=n^2+5n+5$ then force
$4U+5=8V^2+1$, i.e.
$$C_m^2-8\,V^2=1,\qquad C_m=2m+5,\quad V=n^2+5n+5$$
— **the Pell equation $X^2-8Y^2=1$ with $Y$ on the quadratic family
$\{n^2+5n+5\}$**. The Pell $Y$-sequence of $X^2-8Y^2=1$ (fundamental $(3,1)$;
recurrence $Y_{j+2}=6Y_{j+1}-Y_j$) is
$$1,\;6,\;35,\;204,\;\mathbf{1189},\;6930,\;40391,\;235416,\;1372105,\;\dots$$
and the quadratic family is $11,19,29,41,55,\dots,\mathbf{1189}\,(n=32),\dots$
The first intersection is $Y=1189$ (the 5th Pell $Y$, at $n=32$), with
$X=C_m=3363=2\cdot1679+5$ ($3363^2-8\cdot1189^2=1$ ✓ — battery T4f/T8d).
This gives
$$V=W(32)=1189,\qquad U=W(1679)=2\cdot1189^2-1=2827441,\qquad t=2V=2378,$$
and the master identity closes it:
$U^2-1=4\cdot1189^2\,(1189^2-1)=t^2\,(V^2-1)=t^2P_4(32)$ — the witness. The
other Pell $Y$-values $\le1.4\times10^6$ ($6,35,204,6930,40391,235416,1372105$)
are **not** of the form $n^2+5n+5$ (discriminants
$25+4(W-5)$ non-square — checked exactly), so within the band the
$(1,t^2-1)$ channel contributes exactly this one witness; the full oracle scan
confirms no other divisor-pair channel contributes any witness for
$t\le10^4$. ∎

**§6.3 The cross-k interlock (the node 1679 serves k=3 AND k=4).** The landed
k=3 witness law contains $P_3(1679)=1189^2P_3(13)$; the fresh k=4 witness is
$P_4(1679)=2378^2P_4(32)$ with $2378=2\cdot1189$. **One m-node, two
squares across k** — the first cross-k node of #686. The mechanism is the
certified glue identity
$$P_3(13)\cdot 1683=4\cdot P_4(32)\qquad(3360\cdot1683=5654880=4\cdot1413720),$$
witnessed as: $P_4(1679)=P_3(1679)\cdot1683=1189^2P_3(13)\cdot1683
=1189^2\cdot4\,P_4(32)=2378^2P_4(32)$ (battery T8a–T8c; Lean
`gk_interlock`). Also structural: $P_4(32)=W(32)^2-1=1189^2-1$ — **the k=4
witness's $V$-value IS the k=3 witness's $t$-value.** The general cross-k
theory is a named follow-up; the receipts here are exact.

---

## §7 THE FRESH CELL k=5 (and the k=6 data point) — certified absence bands

Law 1(a) at $k=5$: $P_5(x)=z(z^2-1)(z^2-4)$, $z=x+3$ (battery T6b; no-sub
form $P_5+5z^3=z^5+4z$ — Lean `gk5_center`). The product-scan census (M2)
on the explicit box $2\le t\le200$, $1\le n\le150$, $m\le\lceil(t^2P_5(n))^{1/5}\rceil$
(**the m-bound is the census's own completeness bound**: every k-witness of
$t\le T$ at fixed $n$ has $P_k(m)=t^2P_k(n)\le T^2P_k(n)$, hence $m$ below the
real k-th root of $T^2P_k(n)$): **zero witnesses** (battery T6a) — a certified
absence band with explicit bounds. Bonus data point: the k=6 box
$t\le60$, $n\le40$: zero witnesses (T6c). The k=5 near-miss curiosities
(observed, not law): $P_5(11)=P_5(1)\cdot(27^2-1)$ and
$P_5(22)=P_5(1)\cdot(116^2-1)$ — each one short of a witness square.
Kernel-decided small boxes: no k=5 solution for $2\le t\le8$, $1\le n\le8$,
$m\le25$ (Lean `k5_box_clear`; the box is exhaustive for $(t\le8,n\le8)$ since
$P_5(m)=t^2P_5(n)\le64\cdot154440=9884160<P_5(23)=11793600$); no k=4 solution
for $2\le t\le8$, $1\le n\le8$, $m\le29$ (`k4_box_clear`; exhaustive since
$P_4(m)\le64\cdot11880=760320<P_4(28)=863040$).

---

## §8 THE INSTANTIATION TABLE (k = 2 .. 6, exact values/certificates)

| k | channel (Law 1/2) | oracle | census (this round, all dual-verified) | byte-agreement |
|---|---|---|---|---|
| 2 | square-form (landed) | divisor pairs of $t^2-1$; $X=2m+3$ odd | $t\le20000$: oracle set $=$ chain set **exactly** (5037 values; unique witness per $t$) | K42 T7 (the class theorem); landed edges 99/980/2716/9701 byte-exact |
| 3 | odd/elliptic (landed) | product scan (Thue box) | $t\le300$ ($n\le400$): exactly $\{3,4,70\}$; $t\le5000$ ($n\le120$): exactly the six | K32: `c3` structure + `erdos686k3_chain` + six witnesses + both censuses |
| 4 | square-form (**FRESH**) | divisor pairs of $t^2-1$; $U=m^2+5m+5$ ($4U+5$ odd square) | $t\le10^4$ (n unbounded): **exactly $\{(2378,1679,32)\}$** — the FIRST k=4 witness; dual: product scan $t\le3000$, $n\le200$: same single witness | Law 2(b) Pell master; the Pell-interlock derivation §6.2 |
| 5 | odd/genus-2 (FRESH) | product scan | box $t\le200$, $n\le150$: **zero witnesses** (certified absence band) | Law 1(a) at $k=5$; Lean `k5_box_clear` |
| 6 | even/square-form-free | product scan | box $t\le60$, $n\le40$: zero witnesses | scarcity: no square-form at $k=6$ (§3.4) |

**Square-form scarcity table (§3.4, exact rational elimination, battery T7e):**
even $k\in[2,32]$: consistent only $k=2$ ($W=C$, $c=1$) and $k=4$
($W=C^2-5$, $c=16$); $k=6,8,10,\dots,32$ all inconsistent (first failing
coefficient exhibited; e.g. $k=6$: $(35/2)^2\ne259$; $k=8$: $2a_1a_2=-8820\ne-12916$);
odd $k$: impossible (degree parity). **The Pell-oracle channel is exactly
$k\in\{2,4\}$ in-band.**

**Composition receipts (Law 3):** $k=2$: $1\to23\to2399$ at $(10,98)$,
composite $t=980$ — the landed `edge980`; $k=3$: $4\to13\to1679$ at
$(4,1189)$, composite $t=4756$ — the landed `edge4756`; $k=4$: no chain in
band (single witness).

---

## §9 THE KERNEL MAP (Erdos686GeneralK.lean)

| writeup | Lean |
|---|---|
| Law 1 k=2/3/4/4C/5 | `gk2_square`, `gk3_center`, `gk4_square`, `gk4_Cform`, `gk5_center` |
| Law 2 (a)/(b) | `gk2_master`, `gk4_master` |
| Law 3 | `gk_chain` (symbolic k), `gk_rep_chain` |
| k=2/k=3 back-edges | `gk2_edge10/98/99/980`, `gk3_edge4/1189/4756`, `gk2_rep99`, `gk3_rep1189` |
| k=4 fresh witness | `gk4_edge2378`, `gk4_rep2378` |
| the interlock | `gk_interlock`, `gk_interlock_glue` |
| Law 4 (k=2 form) | `gk2_window` |
| absence boxes | `k4_box_clear`, `k5_box_clear` (decided) |
| arsenal bridge | `erdos686gk_arsenal_bridge` (ternary digits of 2378; `carryAtPos 5654880 1 < 4`; `v2r (3^2·1413720) = v2r 1413720`) |

Patterns mirrored from the landed green kernels (K3 `decide`/`ring`, K26
`decide`-scans, K2Class `rfl`/`omega`/`Nat.mul_*` atom discipline); zero
`sorry`; `#print axioms` receipts on the mains.

## §10 VERIFICATION RECEIPTS

`battery686gk.py` → `battery686gk_output.txt`: **8 test groups, 30 checks,
ALL PASS, BATTERY686GK_ALL_GREEN** (14.6 s): T1 k=2 master+edges (5037
witnesses), T2 k=2 census seal t≤20000 (oracle $==$ chain, uniqueness),
T3 k=3 six+censuses+chain, T4 k=4 oracle census t≤10⁴ (the single witness,
Pell master, C-form, interlock, window), T5 k=4 dual methods byte-agreement,
T6 k=5/k=6 absence bands + master, T7 the law identities (Law 1 k=2..8, Law 3
chains, Law 4 all witnesses, scarcity 2≤k≤32), T8 the cross-k interlock
receipts (incl. the Pell tower $(3,1),(17,6),(99,35),(577,204),(3363,1189)$).

## §11 HONEST SCOPE (what is closed, what is not)

**Closed by this cell:** the general-k master oracle law (Laws 1–5 with complete
proofs, every $k\ge2$); the k=2 instantiation byte-agreement (census seal
extended to $t\le20000$: oracle set $=$ chain set exactly, uniqueness —
extending the landed $t\le1000$ seal ×20); the k=3 instantiation byte-agreement
(the six witnesses, both censuses, the chain law — the landed content
re-derived inside the general law); **the k=4 channel census $t\le10^4$
(complete per t, n unbounded): exactly one witness $(2378,1679,32)$ — the FIRST
k=4 witness of #686 — with its full Pell-interlock derivation and dual-method
certificates**; the k=5 absence band (box $t\le200$, $n\le150$) and the k=6
data point; the square-form scarcity (band $2\le k\le 32$, exact algebra +
the odd-$k$ parity proof — the Pell-oracle channel is exactly $\{2,4\}$
in-band); the cross-k interlock receipts (node 1679, glue identity, the Pell
tower).

**Open — named follow-ups (labeled as follow-ups, not dressed):**
1. The all-$k$ square-form scarcity beyond $k=32$ (each fixed $k$ is a
   mechanical exact elimination; the uniform all-$k$ statement is unproved).
2. The k=4 channel beyond $t\le10^4$ (the oracle is complete per $t$; whether
   the k=4 witness set is infinite — e.g. further Pell $Y\cap$ quadratic
   intersections beyond $1189$ — is open; the $(1,t^2-1)$ sub-channel is
   Siegel-finite per curve by the classical theory, a structural note, not a
   theorem of this lane).
3. The k=5 general classification (the absence band is box-bounded — like the
   landed k=3 census bands, a bounded-range fact, NOT a non-existence proof).
4. The cross-k node theory (why $m=1679$ serves both $k=3$ and $k=4$, and
   whether other shared nodes exist).
5. The PARENT corpus ask (the off-chain $k\ge3$ channel $\mathcal R$ of
   COMPLETE_PROOF.md §6) — unchanged: the general-k law does NOT close it.
   The completion equivalence of COMPLETE_PROOF.md §1 stands verbatim; the
   smallest undetermined $N$ is still $N=4$.

*End-to-end: the general-k law is a theorem (Laws 1–5, §§2–4, complete); the
instantiation table is certified at $k=2,3,4,5,6$ with exact values; nothing
partial is dressed as the parent's full ask.*
