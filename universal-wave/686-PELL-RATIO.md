# UNIVERSAL_PROOF.md — Erdős #686 (Pell-ratio), general k — THE UNIVERSAL-UNCONDITIONAL CELL

**Task ID:** W1-c (ROUND-010, wave UNIVERSAL-UNCONDITIONAL). **Lane:** `TO-PUBLISH/LAX/lane-05-ERDOS-686-pell-ratio/`.
**Mode:** RESEARCH + WRITING only (no git, no push, no servers). English only. No emojis.

**THE STANDARD (BOSS's law, restated as this cell's contract).** A statement here is
*universal unconditional* iff it is valid for ALL k in range and ALL indices, with NO
finite/bounded verification as a proof component, NO cutoffs, NO unproven conditions.
Batteries and censuses are EVIDENCE only, and are labeled as such wherever they appear.
The proof spine is general mathematics: universal quantification, Pell /
algebraic-number-theory (unit groups, norm equations), descent valid for all solutions,
congruences valid for all parameters and all indices.

**HONESTY LAW.** Every theorem below is stated at exactly the strength proved. Where an
obstruction survives, it is NAMED precisely and the open part is labeled EXACTLY. Nothing
partial is dressed as complete. Nothing is fabricated.

**Inputs read (this round, only these):** `DERIVATION.md`, `STATUS.md`,
`GENERALK_COMPLETE_PROOF.md`, `COMPLETE_PROOF_ALLK.md` (lane dir).

**Notation (the front's standing law).** $P_k(x):=\prod_{1\le i\le k}(x+i)$; a
**k-witness of $N$** is $(m,n)$, $n\ge1$, $m\ge n+k$, with $P_k(m)=N\,P_k(n)$.
The parent ask (verbatim, `COMPLETE_PROOF_ALLK.md` §0): can every integer $N\ge2$ be
written as $N=P_k(m)/P_k(n)$ for some $k\ge2$ and $m\ge n+k$?

---

## §0 WHAT THIS CELL DELIVERS (the map)

1. **§1 THE DEFECT LEDGER** — file-level inventory of every bounded/census component in
   the four input files (the finite verifications that are NOT proof components under
   the standard).
2. **§2.1 THEOREM U1 — THE ALL-k SQUARE-FORM SCARCITY LAW (NEW, universal, all k, no
   band).** For every $k\ge5$ there is NO square-form identity
   $2^kP_k(x)=W(x)^2-c$ ($W\in\mathbb Q[x]$, $c\in\mathbb Q$). This closes the named
   follow-up #1 of `GENERALK_COMPLETE_PROOF.md` §11 (scarcity beyond the band $k\le32$)
   for ALL $k$. The Pell-oracle (divisor) channel is exactly $k\in\{2,4\}$ — for every
   $k$, no band, no cutoff.
3. **§2.2 THEOREM U2 — THE $\mathbb Z[\sqrt2]$ UNIT-LADDER PERIODICITY AND CONGRUENCE
   SIEVE (NEW, universal over all indices).** Pure periodicity of the Pell sequences mod
   $m$ with period dividing a bound depending only on $m$ (no index cutoffs), plus two
   universal congruence obstructions on the $k=4$ $(1,t^2-1)$-channel witness indices:
   $j$ ODD and $j\not\equiv0\pmod3$ — valid for ALL indices.
4. **§2.2.4 The N=4 sharpening:** $N=4$ is PROVED witness-free at $k\in\{2,4\}$ (per-t
   oracles, complete, no bounds on $m,n$) — the smallest undetermined $N$ is now
   undetermined ONLY through $k=3$ (bounded evidence) and $k\ge5$ (no square-form
   channel, by U1).
5. **§3 The banked universal laws** (cited, with audit notes — not re-proved here).
6. **§4 THE SURVIVING OBSTRUCTION** (named exactly, proved to the wall, open part
   labeled).
7. **§5 ADVERSARIAL AUDIT** and **§6 STATUS TABLE**.
8. **§7 VERIFICATION RECEIPTS** (battery `battery686univ.py` →
   `battery686univ_output.txt` — EVIDENCE only, dual-method).

---

## §1 THE DEFECT LEDGER (file-level precision)

*Every per-k case that stops at finitely many k, every bounded census/sweep, in the four
input files. Class: [E] = evidence-only (bounded); [E→R] = evidence that this round's
U1 RESOLVES into a universal theorem.*

**DERIVATION.md**
- D1 [E] "battery: 186/186 non-squares ≤ 200 close at j ∈ {1,2}" — bounded census
  standing behind the Size Lemma prose; the lemma itself is general but its written
  argument ("growing in j") is loose; the two failure cases $N=2,3$ are handled
  individually. See §3, audit note on B1.
- D2 [E] Lean table `pellWitnesses`: 90 non-squares $2\le N\le100$ — receipts, not a
  proof component (the construction is general).
- D3 [E] Square residue: "the k=3,4 searches have not yet yielded witnesses for
  $t\in\{5,7,8,11,12,13,16,20,24\}$" — bounded searches; no theorem.

**STATUS.md**
- D4 [E] "square-double hunt 0 hits ($y\le2000$, $j\le10$)"; "k=8 square census 0
  ($t\le1000$, $n\le250$)"; "k=16 square box 0 ($t\le60$, $n\le60$)" — bounded
  negatives.
- D5 [E] "Non-squareness of $N(k)$ proved nowhere; verified $k\le40$" — bounded
  verification of a universal claim (still open).

**GENERALK_COMPLETE_PROOF.md**
- D6 [E→R] §3.4 square-form scarcity: exact elimination certified ONLY in the band
  $2\le k\le32$; "the all-k impossibility beyond the band is a named follow-up."
  **RESOLVED THIS ROUND: Theorem U1 proves it for ALL $k\ge5$ (§2.1).**
- D7 [E] §5.1 k=2 census seal $t\le20000$ (oracle set = chain set) — bounded in $t$
  (agreement evidence for the banked class theorem).
- D8 [E] §6 k=4 oracle census $t\le10^4$ (complete per $t$, but $t$-bounded);
  "the other Pell Y-values $\le1.4\times10^6$ … checked exactly" — bounded.
- D9 [E] §7 k=5 box $t\le200$, $n\le150$; k=6 box $t\le60$, $n\le40$; Lean boxes
  `k4_box_clear`/`k5_box_clear` ($t\le8$, $n\le8$) — certified absence BANDS, not
  non-existence proofs (GK §11.3 says so itself).
- D10 [E] §5.2 k=3 censuses $t\le300$ ($n\le400$), $t\le5000$ ($n\le120$) — bounded in
  BOTH $t$ and $n$.

**COMPLETE_PROOF_ALLK.md**
- D11 [E] T1b: $N(k)$ non-square verified $k\le40$ only (= D5).
- D12 [E] §5.2 double-witness scan (chain $y\le400$, $j\le8$) — bounded.
- D13 [E] T7a–c square hunts (= D4): three bounded negative boxes.
- D14 (structural caveat, not a defect of a law) §4: the composition law's size
  condition $m\ge n+a+b$ is NOT automatic and is "verified per instantiation" — the LAW
  is universal; the size side-condition is checked per instance.

**Ledger verdict.** No input file claims a bounded check as a proof of a universal
statement (each labels its bands honestly); the defects are the open universal
statements that the bounded checks stand in front of. This cell attacks exactly those:
D6 (closed by U1), and the square-channel core behind D3/D4/D8/D9/D13 (attacked by U2;
the surviving residue is named in §4).

---

## §2 THE UNIVERSAL ATTACK (all k, all indices)

### §2.1 THEOREM U1 — the all-k square-form scarcity law

**THEOREM U1.** For every $k\ge5$ there exist **no** $W\in\mathbb Q[x]$ and $c\in\mathbb Q$
(constant) with
$$2^k\,P_k(x)\;=\;W(x)^2-c\qquad\text{for all }x\in\mathbb Z.$$
The square-form channel exists **exactly** at $k\in\{2,4\}$ (where it is real:
$4P_2(x)=(2x+3)^2-1$ and $P_4(x)=(x^2+5x+5)^2-1$). **No band, no cutoff, all $k$.**

*Context.* `GENERALK_COMPLETE_PROOF.md` §3.4 proved the same statement only in the
band $2\le k\le32$ (exact rational elimination per fixed $k$) and named the all-$k$
statement as open follow-up #1. Theorem U1 closes that follow-up. The proof below is a
different mechanism (a Prouhet–Tarry–Escott descent + parity + quadratic-residue
Vandermonde sieve), not an extension of the per-$k$ elimination.

[SYNTHESIZED: **PTE-Scarcity Law** = GK Law 1(b) (banked, Lean `gk2_square`/`gk4_Cform`)
⊗ Prouhet–Tarry–Escott reformulation ⊗ Bertrand's postulate ⊗ Vandermonde over
$\mathbb F_q$ : what it closes = the all-$k$ square-form channel.]

#### §2.1.0 The input (banked)

**GK Law 1(b)** (`GENERALK_COMPLETE_PROOF.md` §2.2; Lean `gk2_square`, `gk4_Cform`).
For $k=2\ell$ and $C:=2x+2\ell+1$:
$$2^{2\ell}P_k(x)=R(C):=\prod_{j=1}^{\ell}\bigl(C^2-o_j^2\bigr),\qquad o_j:=2j-1 .$$
(Receipt: $\ell=1$: $4(x{+}1)(x{+}2)=(2x{+}3)^2-1$; $\ell=2$, $x=0$: $16\cdot24=384=
(25-1)(25-9)$ ✓.) All arguments below are universally quantified over $x$ where used.

#### §2.1.1 LEMMA P (the Prouhet descent)

**LEMMA P.** Let $k=2\ell\ge2$. The following are equivalent:

- (SF) There are $W\in\mathbb Q[C]$ monic of degree $\ell$ and $c\in\mathbb Q$ with
  $R(C)=W(C)^2-c$.
- (PTE-1) The set $\{\pm o_1,\dots,\pm o_\ell\}$ of the $2\ell$ distinct odd integers
  $\pm1,\pm3,\dots,\pm(2\ell-1)$ admits a partition $S\sqcup S'$ into two
  $\ell$-element subsets with
  $$p_m(S)=p_m(S')\quad\text{for }m=1,\dots,\ell-1,$$
  where $p_m(A)=\sum_{a\in A}a^m$ (integer power sums).

Moreover, when $\ell$ is even, (SF) forces $W$ **even** ($W(-C)=W(C)$), $W=g(C^2)$ with
$g$ monic of degree $\ell/2$, and the **level-2 descent**
$$\rho(u):=\prod_{j=1}^{\ell}\bigl(u-o_j^2\bigr)=g(u)^2-c,$$
which is equivalent to (PTE-2): a partition $S_2\sqcup S_2'$ of the $\ell$ odd squares
$\{o_j^2\}$ into two $\ell/2$-element subsets with
$$p_m(S_2)=p_m(S_2')\quad\text{for }m=1,\dots,\tfrac{\ell}{2}-1 .$$

**Proof.** (SF)$\Rightarrow$(PTE-1). From $R=W^2-c$: $\deg W=\ell$ (the leading
coefficient of $W^2$ is a square $=1$, so $W$ is monic up to sign; absorb the sign).
$c\neq0$, since $c=0$ would make $R$ a square, but $R$ has $2\ell$ simple roots
$\pm o_j$. Put $s:=\sqrt c\in\overline{\mathbb Q}$, $F_1:=W-s$, $F_2:=W+s$: monic of
degree $\ell$ over $\overline{\mathbb Q}$, with
$$F_1F_2=R,\qquad F_1-F_2=-2s\ne0 .$$
$R$ splits over $\mathbb Z$ with the $2\ell$ **distinct** roots $\pm o_j$; hence
$F_1=\prod_{r\in S}(C-r)$, $F_2=\prod_{r\in S'}(C-r)$ with $S,S'$ disjoint
$\ell$-element **sets** of these roots and $S\sqcup S'=\{\pm o_j\}$ (a common root of
$F_1,F_2$ would be a double root of $R$). Write
$F_i=C^\ell-e_1(S_i)C^{\ell-1}+e_2(S_i)C^{\ell-2}-\cdots$. $F_1-F_2$ is the constant
$-2s$ iff the coefficients of $C^{\ell-1},\dots,C^1$ vanish, i.e.
$e_m(S)=e_m(S')$ for $m=1,\dots,\ell-1$. Over any field of characteristic $0$ (Newton's
identities), $e_m(S)=e_m(S')$ for $m\le \ell-1$ is equivalent to
$p_m(S)=p_m(S')$ for $m\le\ell-1$ (induction on $m$: $p_m=\sum_{i<m}(-1)^{i-1}e_i p_{m-i}\cdot(-1)\cdots$,
all divisions by $m\le\ell-1$ are by nonzero integers — valid over $\mathbb Q$; the
$e_m,p_m$ here are integers). This is (PTE-1).

(PTE-1)$\Rightarrow$(SF). Given $S,S'$: $F_1:=\prod_{r\in S}(C-r)$,
$F_2:=\prod_{r\in S'}(C-r)\in\mathbb Z[C]$; $F_1-F_2=-2s$ is constant with
$s:=(F_2-F_1)/2$; then $W:=(F_1+F_2)/2$ and $c:=s^2=(F_2-F_1)^2/4$ give
$W^2-c=F_1F_2=R$. ($W$ has integer coefficients except possibly its constant term;
$c\in\frac14\mathbb Z$. We only need the forward direction for the kills.)

**Parity and the level-2 descent.** $R$ is even in $C$; hence
$W(-C)^2=W(C)^2$, so $(W(-C)-W(C))(W(-C)+W(C))=0$ in the domain $\mathbb Q[C]$,
forcing $W(-C)=W(C)$ or $W(-C)=-W(C)$ (a *global* choice of sign). If $W$ were odd,
its leading term $C^\ell$ would be an odd power, so $\ell$ would be odd. Therefore:
$\ell$ even $\Rightarrow$ $W$ even $\Rightarrow$ $W=g(C^2)$ with $g$ monic of degree
$\ell/2$. Substituting $u=C^2$ (the injection $g\mapsto g(C^2)$, $\mathbb Q[u]\to
\mathbb Q[C]$, is injective), $R(C)=\rho(C^2)$ gives
$$\rho(u)=g(u)^2-c .$$
Now run the *same* argument on $\rho$ (monic degree $\ell$, roots the $\ell$ distinct
positive integers $o_j^2$): $g\pm\sqrt c$ are monic of degree $\ell/2$, their root sets
$S_2,S_2'$ partition $\{o_j^2\}$ with $|S_2|=|S_2'|=\ell/2$, and
$g-s,\,g+s$ differing by the constant $2\sqrt c$ forces $e_m(S_2)=e_m(S_2')$ for
$m\le \ell/2-1$, i.e. $p_m(S_2)=p_m(S_2')$ for $m\le\ell/2-1$ (Newton again). This is
(PTE-2). ∎

#### §2.1.2 KILL I — odd $k$ (degree parity; all odd $k\ge3$)

$2^kP_k(x)$ is a polynomial of odd degree $k$ (with nonzero leading coefficient
$2^k$). $W(x)^2-c$ has even degree $2\deg W$, or is constant. Odd $\ne$ even. No
square form for **any** odd $k\ge3$. ∎

#### §2.1.3 KILL II — $k\equiv2\pmod4$, $k\ge6$ (level-1 sum parity)

Here $k=2\ell$ with $\ell$ odd, $\ell\ge3$. By Lemma P, a square form would give a
partition $S\sqcup S'=\{\pm1,\pm3,\dots,\pm(2\ell-1)\}$ with $|S|=|S'|=\ell$ and
$p_1(S)=p_1(S')$ (the constraint $m=1\le\ell-1$ is available since $\ell\ge3\ge2$).
Then
$$p_1(S)+p_1(S')=p_1(\{\pm o_j\})=\sum_{j\le\ell}(o_j-o_j)=0
\;\Longrightarrow\; p_1(S)=0 .$$
But $S$ consists of $\ell$ **odd** integers with $\ell$ **odd**, so
$p_1(S)\equiv\ell\equiv1\pmod2$: odd, in particular $\neq0$. Contradiction. ∎
(For $k=2$: $\ell=1$, the constraint range $m\le\ell-1=0$ is empty — exactly why
$k=2$ survives.)

#### §2.1.4 KILL III — $k\equiv4\pmod8$, $k\ge12$ (level-2 sum mod 8)

Here $\ell\equiv2\pmod4$, $\ell\ge6$, so $\ell$ is even and Lemma P's descent applies:
a partition $S_2\sqcup S_2'$ of the $\ell$ odd squares $\{o_1^2,\dots,o_\ell^2\}$ with
$|S_2|=|S_2'|=\ell/2$ and $p_1(S_2)=p_1(S_2')$ (constraint $m=1\le\ell/2-1$ needs
$\ell\ge4$; we have $\ell\ge6$). Then
$$p_1(S_2)=p_1(S_2')=\tfrac12\,p_1\bigl(\{o_j^2\}\bigr)
=\frac12\sum_{j=1}^{\ell}(2j-1)^2=\frac{\ell(4\ell^2-1)}{6}\in\mathbb Z .$$
Every odd square is $\equiv1\pmod8$, and $|S_2|=\ell/2$, so
$$p_1(S_2)\equiv \ell/2 \pmod 8 .$$
Hence necessarily
$$\frac{\ell(4\ell^2-1)}{6}-\frac{\ell}{2}=\frac{2\,\ell(\ell^2-1)}{3}\ \equiv\ 0\pmod8
\iff 4\ \big|\ \frac{\ell(\ell^2-1)}{3}
\iff v_2\bigl(\ell(\ell^2-1)\bigr)\ge2 ,$$
using $3\mid\ell(\ell^2-1)$ always (three consecutive integers), so division by $3$
does not change the $2$-adic valuation. For $\ell\equiv2\pmod4$:
$v_2(\ell)=1$ and $\ell^2-1$ is odd, so $v_2(\ell(\ell^2-1))=1<2$. Contradiction. ∎
(For $k=4$: $\ell=2$, the level-2 constraint range $m\le\ell/2-1=0$ is empty — exactly
why $k=4$ survives.)

#### §2.1.5 KILL IV — $k\equiv0\pmod8$, $k\ge8$ (level-2 Vandermonde / quadratic-residue sieve)

Here $\ell\equiv0\pmod4$, $\ell\ge4$; Lemma P's descent gives the level-2 partition
$S_2\sqcup S_2'$ of $\{o_j^2:1\le j\le\ell\}$ with $|S_2|=|S_2'|=\ell/2$ and
$p_m(S_2)=p_m(S_2')$ for $m=1,\dots,\ell/2-1$.

**Case $\ell=4$ (i.e. $k=8$).** Take $q=3$. The residues $o_j^2\pmod3$ for
$j=1,2,3,4$ are $1,0,1,1$: the residue classes present are $R=\{0,1\}$ with total
count $c_1=3$ in class $1$ and $c_0=1$ in class $0$. Write
$n_r:=\#\{x\in S_2: x\equiv r\pmod q\}$, $\Delta_r:=n_r(S_2)-n_r(S_2')$. The equalities
$|S_2|=|S_2'|$ and $p_1(S_2)=p_1(S_2')$ (available: $\ell/2-1=1\ge1$) give, mod $3$:
$$\Delta_0+\Delta_1\equiv0,\qquad 0\cdot\Delta_0+1\cdot\Delta_1\equiv0\pmod3 .$$
The Vandermonde matrix on nodes $\{0,1\}$ is invertible over $\mathbb F_3$, so
$\Delta_1\equiv0\pmod3$. But $n_1(S_2)+n_1(S_2')=c_1=3$ with $n_1(S_2),n_1(S_2')\le
|S_2|=2$ forces $(n_1(S_2),n_1(S_2'))\in\{(1,2),(2,1)\}$, i.e. $\Delta_1=\pm1\not\equiv
0\pmod3$. Contradiction. ∎ (This is the $k=8$ member of GK's band, now proved by
residue counting rather than coefficient elimination.)

**Case $\ell\ge8$.** By Bertrand's postulate (for every integer $n>1$ there is a prime
$p$ with $n<p<2n$; here $n=\ell/2\ge4$) there is a prime $q$ with
$$\ell/2<q<\ell .$$
Then:
(i) $q\ge5$ (since $q>\ell/2\ge4$).
(ii) Let $R$ be the set of residues mod $q$ attained by the odd squares
$o_j^2$, $1\le j\le\ell$. Each $o_j^2$ is a square mod $q$, so
$|R|\le\frac{q-1}{2}+1=\frac{q+1}{2}$; and $q\le\ell-1$ (as $q<\ell$), so
$|R|\le\frac{q+1}{2}\le\frac{\ell}{2}$. Hence the moment range
$m=1,\dots,\ell/2-1$ contains $m=1,\dots,|R|-1$.
(iii) **Vandermonde.** For $r\in R$ let $n_r(S_2)=\#\{x\in S_2:x\equiv r\}$ and
$\Delta_r=n_r(S_2)-n_r(S_2')$. The exact equalities $|S_2|=|S_2'|=\ell/2$ and
$p_m(S_2)=p_m(S_2')$ for $m=1,\dots,|R|-1$ yield, modulo $q$:
$$\sum_{r\in R}\Delta_r\,r^m\equiv0\pmod q,\qquad m=0,1,\dots,|R|-1 .$$
The matrix $(r^m)_{r\in R,\;0\le m\le|R|-1}$ is a Vandermonde matrix on the distinct
nodes $r\in\mathbb F_q$; its determinant is $\pm\prod_{r<r'}(r'-r)\not\equiv0\pmod q$.
Hence $\Delta_r\equiv0\pmod q$ for **every** $r\in R$.
(iv) **The class $r=1$.** $c_1:=n_1(S_2)+n_1(S_2')=\#\{1\le j\le\ell: o_j^2\equiv
1\pmod q\}=\#\{j\le\ell: 2j-1\equiv\pm1\pmod q\}=\#\{j\le\ell:\ j\equiv0 \text{ or }
1\pmod q\}$. The elements are exactly $j\in\{1,\;q,\;q{+}1\}$: indeed $1\le1$;
$q\le\ell-1<\ell$; $q+1\le\ell$ (as $q\le\ell-1$); and there are no others because
$2q+1>\ell$ and $2q>\ell$ (as $q>\ell/2$). So
$$c_1=3\quad\text{exactly.}$$
(v) $|\Delta_1|\le c_1=3<5\le q$ together with $\Delta_1\equiv0\pmod q$ forces
$\Delta_1=0$, so $n_1(S_2)=n_1(S_2')$ and $c_1=2\,n_1(S_2)$ is **even** — but
$c_1=3$ is odd. Contradiction. ∎

#### §2.1.6 ASSEMBLY of Theorem U1

Every $k\ge5$ falls into exactly one case:
- $k$ odd, $k\ge5$: Kill I;
- $k\equiv2\pmod4$ (so $k\ge6$): Kill II ($\ell=k/2$ odd $\ge3$);
- $k\equiv4\pmod8$, $k\ge12$ ($\ell\equiv2\pmod4$, $\ell\ge6$): Kill III;
- $k\equiv0\pmod8$, $k\ge8$ ($\ell\equiv0\pmod4$, $\ell\ge4$): Kill IV.

In every case the assumed square form $2^kP_k(x)=W(x)^2-c$ produces a contradiction
through Lemma P. Hence no square form exists for any $k\ge5$. At $k\in\{2,4\}$ the
forms exist (exhibited at §2.1.0). $\blacksquare$

**COROLLARY U1c (no Pell-oracle channel at any $k\ge5$).** The mechanism by which
$k=2$ and $k=4$ reduce $P_k(m)=t^2P_k(n)$ to the norm equation
$U^2-t^2V^2=1-t^2$ with the divisor oracle $(tV-U)(tV+U)=t^2-1$
(`GENERALK_COMPLETE_PROOF.md` §3, Laws 2(a),(b),(c)) is exactly the square form
$2^kP_k(x)=W(x)^2-c$ with $W$ evaluated at $m$ and $n$:
$W(m)^2-t^2W(n)^2=c(1-t^2)$. By Theorem U1 this mechanism **does not exist at any
$k\ge5$**. Consequently any square witness ($N=t^2$) at any $k\ge5$, if one exists,
necessarily arises from a non-square-form channel: composition of non-square witnesses
(the banked $k$-composition law, Theorem 3 of `COMPLETE_PROOF_ALLK.md`), or
direct Thue/elliptic-type solutions. **Honesty:** U1 kills the *channel*, not the
*witnesses* — it does not prove, and must not be read as proving, absence of
$k\ge5$ square witnesses.

#### §2.1.7 Why this is universal-unconditional (standard check)

- Quantification: "for every $k\ge5$" — all $k$ in range; the two surviving $k$ are
  exhibited, not assumed. Indices: $x$ is universally quantified (polynomial identity);
  no index is bounded anywhere.
- No finite/bounded verification enters any proof step: Kills I–IV are parity, one
  mod-8 congruence, and one Vandermonde/prime argument — each valid for its whole case
  class. Bertrand's postulate is a theorem for all $n>1$, used at $n=\ell/2$ for all
  $\ell\ge8$.
- The battery in §7 re-verifies the statement on fresh $k$ beyond the old band
  ($k\le64$, and the PTE reformulation by brute force up to $k=20$) — as **evidence**,
  explicitly not part of the proof.

### §2.2 THEOREM U2 — the ℤ[√2] unit ladder: periodicity and the congruence sieve

The $k=4$ square channel is where the ring $\mathbb Z[\sqrt2]$ governs #686 (banked:
`GENERALK_COMPLETE_PROOF.md` §6.2 — the first $k=4$ witness $(t,m,n)=(2378,1679,32)$
was *forced* by the Pell intersection $C_m^2-8V^2=1$ with $V=n^2+5n+5$). This cell
builds the universal congruence theory of that intersection: pure periodicity mod $m$
with a period bound depending only on $m$ (no index cutoffs), and two universal
obstructions on the witness indices, valid for ALL indices.

#### §2.2.1 THEOREM U2a — the unit ladder and its half-index roots

**THEOREM U2a.** Let $\varepsilon:=1+\sqrt2$ (fundamental unit of $\mathbb Z[\sqrt2]$,
$N(\varepsilon)=-1$). Write $\varepsilon^n=A_n+B_n\sqrt2$ ($A_n,B_n\in\mathbb Z$, $n\ge0$).
Then:

- **(a)** The solutions of $X^2-8Y^2=1$ in positive integers are exactly
  $(X_j,Y_j)$, $j\ge1$, where
  $$X_j+2Y_j\sqrt2=(3+2\sqrt2)^j=\varepsilon^{2j},\qquad\text{so }Y_j=B_{2j}/2 ,$$
  and $(3+2\sqrt2)=\varepsilon^2$ is the fundamental unit of the norm-$1$ subgroup:
  the norm-$1$ units of $\mathbb Z[\sqrt2]^{\times}=\{\pm\varepsilon^n\}$ are the
  **even** powers $\pm\varepsilon^{2j}$.
- **(b)** The **half-index roots** $\varepsilon^{2j+1}$ ($j\ge0$) — the square roots
  of $(3+2\sqrt2)^{2j+1}$ at half-integer index, and the norm-$(-1)$ units — are
  exactly the solutions of $A^2-2B^2=-1$ (negative Pell).
- **(c)** $B_n$ is odd for $n$ odd, even for $n$ even; in fact
  $$B_{n+2}\equiv 2-B_n\pmod4,\quad (B_1,B_2)=(1,2),$$
  whence $B_n\equiv(1,2,1,0)\pmod4$ as $n\equiv(1,2,3,0)\pmod4$. In particular
  $$Y_j=B_{2j}/2\text{ is an integer},\qquad Y_j\text{ odd}\iff 2j\equiv2\pmod4
  \iff j\text{ odd}.$$

**Proof.** (a),(b): standard Pell theory. $3+2\sqrt2=\varepsilon^2$ has norm $1$;
the unit group of $\mathbb Z[\sqrt2]$ is $\{\pm\varepsilon^n:n\ge0\}$ ($\varepsilon$ fundamental,
$N(\varepsilon)=-1$), and $N(\varepsilon^n)=(-1)^n$, so the norm-$1$ units are the even powers
$\pm\varepsilon^{2j}=\pm(3+2\sqrt2)^j$ — the half-index roots of the norm-$1$ units are the
odd powers $\varepsilon^{2j+1}$, of norm $-1$, which solve $A^2-2B^2=-1$ exactly (negative
Pell). For (a) directly: $X^2-8Y^2=1$ iff $X+2Y\sqrt2$ is a norm-$1$ unit of
$\mathbb Z[\sqrt2]$ whose $\sqrt2$-coefficient is even; every norm-$1$ unit
$\pm\varepsilon^{2j}=\pm(X_j+2Y_j\sqrt2)$ has even $\sqrt2$-coefficient $2Y_j=B_{2j}$ by (c), and
positivity of $X,Y$ selects the sign $+$ and $j\ge1$ ($j=0$ is the trivial $Y=0$).
(c): $A_n^2-2B_n^2=(-1)^n$ with $2B_n^2$ even forces $A_n$ odd. Multiplying by
$\varepsilon^2$: $\varepsilon^{n+2}=(3+2\sqrt2)\varepsilon^n$ gives $A_{n+2}=3A_n+4B_n$,
$B_{n+2}=2A_n+3B_n$. Modulo $4$, using $A_n$ odd so $2A_n\equiv2\pmod4$, and
$3B_n\equiv-B_n\pmod4$:
$$B_{n+2}\equiv2A_n+3B_n\equiv2-B_n\pmod4,\qquad(B_1,B_2)=(1,2),$$
which by induction gives the $4$-periodic pattern $B_n\equiv(1,2,1,0)\pmod4$ as
$n\equiv(1,2,3,0)\pmod4$ (check: $B_1,B_2,B_3,B_4=1,2,5,12\equiv(1,2,1,0)$ ✓;
the recurrence propagates it: $B_{n+2}\equiv2-B_n$ maps $1\mapsto1\mapsto1$ on odd
indices and $2\mapsto0\mapsto2$ on even). Consequently $B_{2j}\equiv2\pmod4\iff
2j\equiv2\pmod4\iff j$ odd, and $Y_j=B_{2j}/2$ is odd exactly then. ∎

#### §2.2.2 THEOREM U2b — pure periodicity mod m, all indices, bound depending only on m

**THEOREM U2b.** Fix $m\ge2$. Let $R_m:=(\mathbb Z/m\mathbb Z)[T]/(T^2-2)$ (a finite
ring of $m^2$ elements) and $\pi(m):=$ the multiplicative order of the unit
$3+2\sqrt2\in R_m^{\times}$. Then:

- **(a)** For **every** $j\ge0$:
  $(X_{j+\pi(m)},Y_{j+\pi(m)})\equiv(X_j,Y_j)\pmod m$, and $\pi(m)$ is the minimal
  such period from $j=0$ (pure periodicity — no pre-period).
- **(b)** $\pi(m)$ divides $|R_m^{\times}|\le m^2$; hence the period is bounded by a
  quantity depending **only on $m$** — never on the index $j$.
- **(c)** (CRT) If $m=\prod_i p_i^{e_i}$ then
  $\pi(m)=\operatorname{lcm}_i\pi(p_i^{e_i})$.

**Proof.** (a) The map $j\mapsto(3+2\sqrt2)^j$ in the finite group $R_m^{\times}$ is a
group-power sequence; the coefficient pair $(X_j,2Y_j)$ of the unit in the basis
$(1,\sqrt2)$ is a function of the unit, and raising to the power $\pi(m)$ fixes the
unit. Pure periodicity: for all $0\le j\le j'$, $(3+2\sqrt2)^{j'}=(3+2\sqrt2)^j$
whenever $j'\equiv j\bmod\pi(m)$ — in particular from $j=0$ on; no pre-period exists
precisely because the base is a unit (invertibility of the multiplier is the entire
content — this is what makes the law valid for ALL indices with no cutoff).
(b) Lagrange's theorem in the finite group $R_m^{\times}$: the order of an element
divides the group order; and $|R_m^{\times}|\le|R_m|=m^2$. (c) CRT:
$R_m\cong\prod_i(\mathbb Z/p_i^{e_i})[T]/(T^2-2)$ as rings, so the order of the unit
is the lcm of the component orders. ∎

*Standard check:* this is the "mod-$m$ periodicity of Pell sequences, universal: period
divides a bound depending only on $m$" mechanism of the brief — realized with the unit
group of $\mathbb Z[\sqrt2]$, with $(3+2\sqrt2)^j$ and its half-index roots
$\varepsilon^{2j+1}$ (Theorem U2a) as the governing structure. No index is ever
bounded: every statement quantifies over all $j\ge0$.

#### §2.2.3 THEOREM U2c — the congruence sieve on the k=4 (1, t²−1)-channel indices

**Background (banked, re-derived).** In the $k=4$ channel, the divisor pair
$(d_1,d_2)=(1,t^2-1)$ gives $tV-U=1$, $V=t/2$ (so $t$ even), $U=2V^2-1$; with the
parabola residue conditions $U=m^2+5m+5$, $V=n^2+5n+5$ one gets $4U+5=(2m+5)^2$,
i.e.
$$C_m^2-8V^2=1,\qquad C_m=2m+5,\qquad V=n^2+5n+5 .$$
By U2a, $V=Y_j$ and $C_m=X_j$ for a **unique** $j\ge1$, and $t=2Y_j$. So the
$(1,t^2-1)$ sub-channel of $k=4$ is **exactly** the intersection
$$Y_j\in\{n^2+5n+5:\ n\ge1\},\qquad\text{i.e.}\qquad 4Y_j+5=(2n+5)^2 .$$

**THEOREM U2c (the sieve).** Let a $k=4$ $(1,t^2-1)$-witness have Pell index $j$
(as above). Then for **every** modulus $m\ge2$:
$$\exists\,n\in\mathbb Z:\quad Y_j\equiv n^2+5n+5\pmod m .$$
Consequently, defining for each $m$
$$J_m:=\{\,j\bmod\pi(m):\ \exists n\in\mathbb Z/m\mathbb Z,\ Y_j\equiv n^2+5n+5
\pmod m\,\},$$
(a set of residue classes mod $\pi(m)$, computable in $\pi(m)\cdot m\le m^3$ residue
operations — **a bound depending only on $m$**), every witness index $j$ satisfies
$j\in J_m$ **for every $m$ simultaneously**.

**Proof.** The witness gives $Y_j=n^2+5n+5$ exactly, hence modulo every $m$; $Y_j$
mod $m$ depends only on $j\bmod\pi(m)$ (U2b), and $n^2+5n+5$ mod $m$ depends only on
$n\bmod m$ (its period in $n$ is $m$: $f(n+m)-f(n)=m(2n+5)+m^2\equiv0$). So the
predicate "$\exists n: Y_j\equiv f(n)\pmod m$" is a well-defined function of
$j\bmod\pi(m)$, and the class of the true witness index lies in $J_m$. Universality
over indices: the statement holds for every witness, whatever its (finite but
unbounded) index $j$. ∎

**THEOREM U2d — two universal congruence obstructions (all indices).** Every $k=4$
$(1,t^2-1)$-witness Pell index $j$ satisfies:

- **(i)** $j$ is **odd**;
- **(ii)** $j\not\equiv0\pmod3$.

**Proof.** (i) The parabola value $n^2+5n+5=n(n+5)+5$ is odd ($n$ and $n+5$ have
opposite parity, so $n(n+5)$ is even). So $Y_j$ is odd; by U2a(c), $Y_j=B_{2j}/2$ odd
$\iff B_{2j}\equiv2\pmod4\iff2j\equiv2\pmod4\iff j$ odd.
(ii) Work mod $7$. Since $2\equiv3^2\pmod7$, the ring
$(\mathbb Z/7)[\sqrt2]$ splits: $\sqrt2\mapsto\pm3$, an isomorphism
$(\mathbb Z/7)[\sqrt2]\cong\mathbb F_7\times\mathbb F_7$. Under it
$3+2\sqrt2\mapsto(3+6,\,3-6)=(2,\,-3)\equiv(2,4)$, so
$$X_j+2Y_j\sqrt2=(3+2\sqrt2)^j\ \longmapsto\ (X_j+6Y_j,\;X_j-6Y_j)=(2^j,\,4^j)\pmod7 .$$
Subtracting components: $12Y_j\equiv2^j-4^j$, i.e. (as $12\equiv5$, $5^{-1}\equiv3$:
$5\cdot3=15\equiv1$):
$$Y_j\equiv3\bigl(2^j-2^{2j}\bigr)=3\cdot2^j\bigl(1-2^j\bigr)\pmod 7 .$$
The parabola residues mod $7$ are $\{n^2+5n+5:n=0,\dots,6\}=\{5,4,5,1,6,6,1\}
=\{1,4,5,6\}$ — in particular **$0$ is not attained**. If $3\mid j$ then
$2^j\equiv1\pmod7$ (the order of $2$ mod $7$ is $3$), so $Y_j\equiv0\pmod7$
— unattainable. Hence $j\not\equiv0\pmod3$. ∎

**Receipts (exact, small):** $j=5$ (the landed witness $Y_5=1189=32^2+5\cdot32+5$) is
odd ✓ and $5\not\equiv0\pmod3$ ✓ — both obstructions keep the known witness alive,
as they must. $Y_3=35\equiv0\pmod7$ (dead), $Y_6=6930\equiv0\pmod7$ (dead),
$Y_2=6$ even (dead): consistent with (i),(ii). Full computed tables: §7 battery T3.

**Honest scope of U2c/U2d.** The sieve is a *constraint* law, not a non-existence
law: it cannot exclude all $j$ (the true solution $j=5$ must survive every $J_m$).
What it gives, universally: the witness indices of the $k=4$ $(1,t^2-1)$ sub-channel
lie in the intersection $\bigcap_m J_m$ — a shrinking, explicitly computable,
residue-class family. Whether that intersection contains any $j$ beyond $5$ is exactly
the open "further Pell$\cap$parabola intersections" question (GK §11 follow-up #2),
equivalently: whether $4Y_j+5$ is a perfect square for any $j\ne5$ — a named open
problem (a special case of polynomial values in a binary recurrence; per-curve
finiteness is the classical Siegel phenomenon, a structural note, not a theorem of
this lane).

#### §2.2.4 THEOREM U2e — the N=4 sharpening (per-t oracles; universal, no bounds)

**THEOREM U2e.** $N=4$ (i.e. $t=2$) has **no** $k=2$ witness and **no** $k=4$
witness. Both statements are unconditional per-$t$ oracle conclusions: complete over
ALL $m,n$ (the divisor oracle for fixed $t$ is a finite complete enumeration with no
search bounds — `GENERALK_COMPLETE_PROOF.md` §3.3).

**Proof.** $k=2$: $t^2-1=3$; divisor pairs $(d_1,d_2)$ with $d_1d_2=3$:
$(1,3)$. Congruence $d_1+d_2=4\equiv0\pmod{2t=4}$ ✓; so
$U=(d_2-d_1)/2=1$, $V=(d_1+d_2)/(2t)=1$. The $k=2$ residue conditions require
$U=X=2m+3\ge9$ odd; $U=1$ fails. No $k=2$ witness.
$k=4$: the same unique pair gives $U=1$, $V=1$; the $k=4$ residue conditions require
$U=m^2+5m+5$ and $V=n^2+5n+5$ with $m\ge n+4\ge5$, $n\ge1$; but
$m^2+5m+5=1\Rightarrow(m+1)(m+4)=0\Rightarrow m\in\{-1,-4\}$, and likewise $n$: no
solution. No $k=4$ witness. ∎

**Consequence (honest restatement of "smallest undetermined $N=4$").** $N=4$ is now
pinpointed: dead at $k=2$ and $k=4$ (universal per-$t$ oracles, this theorem);
undetermined at $k=3$ (bounded censuses only: no witness with $t=2$, $n\le400$ — the
$k=3$ channel is elliptic, no finite oracle; D10); undetermined at every $k\ge5$
(no square-form channel exists at all, by Theorem U1/corollary U1c — there is
currently *no method*: this is the precise content of "undetermined" at $k\ge5$).

---

## §3 THE BANKED UNIVERSAL LAWS (cited, audit notes)

These are NOT re-proved here; they are the standing universal-unconditional layer this
cell builds on (each fully proved in its own file; each checked against the standard
by this round's audit):

| # | Law (exact short form) | Class | Where proved |
|---|---|---|---|
| B1 | Every non-square $N\ge2$ has a $k=2$ witness (Pell unit construction, parity lemma $j\in\{1,2\}$; cases $N=2,3$ handled individually) | UNIVERSAL | `DERIVATION.md` Part I |
| B2 | $t^2$ has a $k=2$ witness $\iff t\in\mathcal C$ (Chebyshev chain); per-$t$ divisor oracle complete, no bounds on $m,n$ | UNIVERSAL per $t$ | K26/K42 (cited; not in this round's read list) |
| B3 | THE ALL-K ALL-N LAW: for every $k\ge2$, $n\ge1$: $m=n+\mathrm{lcm}(n{+}1..n{+}k)$ is a $k$-witness of $N\ge2^k$ | UNIVERSAL | `COMPLETE_PROOF_ALLK.md` Thm 1 |
| B4 | THE POWER LADDER ($k=2^a$, closed recurrence) | UNIVERSAL | ibid. Thm 2 |
| B5 | THE k-COMPOSITION LAW ($P_{a+b}(x)=P_a(x)P_b(x+a)$; double-witness composition; bisection tower) | UNIVERSAL (size side-condition per instance) | ibid. Thm 3 |
| B6 | THE UNIT-POWER LADDER: every non-square $N\ge2$ at $k=2$ via every $u^{2^a}$ (every even $j\ge2$), closed squaring recurrence | UNIVERSAL | ibid. Thm 4 |
| B7 | GK Laws 1–5: centered master identities (both parities), Pell-oracle channels $k\in\{2,4\}$, composition, ratio window, oracle convergence | UNIVERSAL | `GENERALK_COMPLETE_PROOF.md` §§2–4 |
| B8 | Six $k=3$ square classes ($t\in\{3,4,70,1189,1798,4756\}$) + chain law | witnessed facts + universal chain law | K32 (cited) |
| B9 | The $k=4$ witness $(2378,1679,32)$; cross-$k$ interlock at node $1679$ | receipts (exact) | `GENERALK_COMPLETE_PROOF.md` §6 |

**Audit note on B1 (the one banked universal whose written prose is loose):** the Size
Lemma in `DERIVATION.md` says "growing in j" without an explicit all-$N$ bound, and
leans on the 186/186 battery (D1). The mathematics is nevertheless complete and
elementary; this round's tightened version: for $N\ge5$, at the parity-valid
$j\in\{1,2\}$, $Y=x_j$-side value is odd $\ge5$ (odd and $\ge3+1$: $x_1\ge2$ since
$x_1^2=1+Ny_1^2\ge3$, $y_1\ge1$) giving $n=(Y-3)/2\ge1$, and $X-Y=(N-1)\cdot y$-side
$\ge4\cdot1$ giving $m\ge n+2$; the two cases $N=2$ ($j=2$: $(m,n)=(19,13)$,
$41+29\sqrt2$) and $N=3$ ($j=2$: $(8,4)$, $19+11\sqrt3$) are explicit. PASS with
tightening (nothing bounded is load-bearing).

**What this cell ADDS to the banked layer:** U1 (all-$k$ square-form scarcity —
closes GK §11 follow-up #1), U2a–U2e (the $\mathbb Z[\sqrt2]$ congruence theory of the
$k=4$ channel — periodicity + sieve + two universal index obstructions), U2e (N=4 dead
at $k\in\{2,4\}$ by complete per-$t$ oracles). B2 was NOT re-audited this round (not in
the read list) — it is cited as banked.

---

## §4 THE SURVIVING OBSTRUCTION (honesty law — named precisely, proved to the wall)

**The parent ask.** "Can every integer $N\ge2$ be written as
$N=P_k(m)/P_k(n)$ for some $k\ge2$ and $m\ge n+k$?" — **OPEN.** By B1 the non-square
half is closed unconditionally. **The entire surviving obstruction is the square half,
at windows $k\ge3$, for off-chain $t$:**

$$\mathcal O:=\bigl\{t\ge2:\ t\notin\mathcal C\cup\{3,4,70,1189,1798,4756,2378\}
\bigr\},\qquad \text{open core}=\bigcup_{k\ge3}\bigl\{t^2:\ P_k(m)=t^2P_k(n)
\text{ unsolved}\bigr\}.$$

Smallest undetermined $N$: $\;4$ ($t=2$). Its exact status after this cell (U2e + U1c):

1. $k=2$: **no witness — PROVED** (per-$t$ oracle, complete over all $m,n$).
2. $k=4$: **no witness — PROVED** (per-$t$ oracle, complete over all $m,n$).
3. $k=3$: **undetermined** — the channel is the elliptic curve
   $z_m(z_m^2-1)=4\,z_n(z_n^2-1)$ (centered $z=x+2$); no finite oracle exists;
   bounded censuses (D10) certify no witness with $t=2$, $n\le400$.
4. $k\ge5$: **undetermined, and now STRUCTURALLY unprobed**: by Theorem U1 there is no
   square-form identity, hence no Pell oracle (Corollary U1c) — there is currently no
   mechanism that could decide $P_k(m)=4P_k(n)$ at $k\ge5$. Any resolution at $k\ge5$
   must come from the composition route (B5: factor $4=N_1N_2$ into two non-square
   $k=2$-witnessed factors at a double witness — but $4=2\cdot2$ with $N_1=N_2=2$
   requires a simultaneous $k=2$ witness pair at $(m,n)$ and $(m+2,n+2)$ for $N=2$;
   the scanned ranges found none) or from direct solution of the high-degree equation.

**The two named open questions this cell isolates (EXACT labels):**

- **(O1) The off-chain square ask.** For every $t\in\mathcal O$: does $t^2$ admit a
  representation at SOME $k\ge3$? (Equivalently: is the answer to #686 affirmative?)
  No universal construction and no universal obstruction is known. Open.
- **(O2) The Pell–parabola intersection.** Does $4Y_j+5=(2n+5)^2$ have a solution
  $j\ne5$ (further $k=4$ $(1,t^2-1)$ witnesses)? Universal constraint set:
  $j$ odd, $j\not\equiv0\pmod3$, $j\in\bigcap_m J_m$ (U2c/U2d) — open whether the
  intersection is exactly $\{5\}$. (Per-curve finiteness: classical Siegel-type
  phenomenon — structural note only.)

**Nothing in this file resolves (O1) or (O2).** What this cell did to the wall: closed
the square-form/oracle route for ALL $k\ge5$ (so the obstruction cannot be attacked by
Pell oracles at $k\ge5$ — it must be attacked by composition or by Thue/elliptic
channels); built the universal congruence cage on (O2); and proved $N=4$'s window-death
at $k\in\{2,4\}$. The residual ask is exactly as stated.

---

## §5 ADVERSARIAL AUDIT

*Stance: a rival attacks this exact text. Each attack is answered; unresolved items
would be listed as open — none are.*

**On Theorem U1 / Lemma P:**

- **A1. "$c$ may be $0$, or $s=\sqrt c\notin\mathbb Q$ — the $F_1,F_2$ split may be
  illegitimate."** $c=0$ would make $R=W^2$ a perfect square, but $R$ has $2\ell$
  simple roots $\pm o_j$ — impossible. For $s\notin\mathbb Q$: $F_1,F_2$ live in
  $\overline{\mathbb Q}[C]$; their roots are among the integer roots of $R$
  ($F_1F_2=R$ and roots of $R$ are simple), and all symmetric functions compared are
  integers — the PTE constraints are equalities of integers, so they hold in every
  characteristic-0 field containing them. No leakage.
- **A2. "Maybe $\deg W<\ell$ or $W$ not monic."** Matching $2^{2\ell}P_k$ (monic in
  $C$ of degree $2\ell$ after the substitution) against $W^2-c$: the leading
  coefficient of $W^2$ is a square of the leading coefficient of $W$ and must equal
  $1$, so it is $\pm1$ (absorb sign) and $\deg W=\ell$ exactly.
- **A3. "Newton's identities divide by $m$."** Only by nonzero integers
  $m\le\ell-1$, over $\mathbb Q$ (char 0): legitimate; and since all $p_m$, $e_m$ of
  the integer root sets are integers, the equivalences $e\!\leftrightarrow\!p$ hold as
  integer equalities.
- **A4. "The parity step (global sign of $W(-C)=\pm W(C)$) may fail."**
  $(W(-C)-W(C))(W(-C)+W(C))=W(-C)^2-W(C)^2=0$ in the integral domain $\mathbb Q[C]$;
  a product zero in a domain forces a factor zero — one of the two identities holds
  identically (a "global" sign, not pointwise). If the odd sign held, the leading term
  $C^\ell$ of $W$ would be an odd power of $C$, forcing $\ell$ odd — excluded when
  $\ell$ even.
- **A5. "Kill III does arithmetic with fractions mod 8."** All three quantities
  $p_1(S_2)$, $\ell(4\ell^2-1)/6$, $\ell/2$ are integers (integrality of
  $\ell(4\ell^2-1)/6$: $3\mid\ell(4\ell^2-1)$ always — case $\ell\equiv0\pmod3$ and
  case $\ell^2\equiv1\pmod3$); the difference is the integer $2\ell(\ell^2-1)/3$;
  $v_2$ is unaffected by division by the odd number $3$.
- **A6. "Kill IV uses the $m=0$ moment (sizes) — is it really available?"** Yes:
  $|S_2|=|S_2'|=\ell/2$ is exact, from $\deg(g\pm\sqrt c)=\ell/2$ (both monic).
- **A7. "Vandermonde with the node $r=0$."** The moment matrix
  $(r^m)_{r\in R,\,0\le m\le|R|-1}$ (with $0^0=1$, $0^m=0$ for $m\ge1$) is the
  classical Vandermonde on distinct nodes; determinant $\pm\prod_{r<r'}(r'-r)
  \not\equiv0\pmod q$ since the nodes are distinct in $\mathbb F_q$. Invertible.
- **A8. "Bertrand for all $\ell\equiv0\pmod4$, $\ell\ge8$."** Used at $n=\ell/2\ge4>1$
  — valid; and $\ell=4$ ($k=8$) is handled by the explicit $q=3$ computation.
- **A9. "Is $c_1=3$ really exact (no fourth $j$)?"** $j\equiv1\pmod q$: $1,\,1+q\le
  \ell$ (as $q\le\ell-1$), $1+2q>\ell$ (as $2q>\ell$ since $q>\ell/2$). $j\equiv0\pmod
  q$: $q<\ell$, $2q>\ell$. No other $j\le\ell$.
- **A10. "The converse direction of Lemma P produces half-integer $W$ — does that
  weaken the kills?"** No: the kills use ONLY the forward direction
  (SF)$\Rightarrow$(PTE). The half-integer caveat is recorded in Lemma P's statement.
- **A11. "Does U1 accidentally kill $k=2$ or $k=4$?"** No: at $k=2$ ($\ell=1$) the
  level-1 constraint range $m\le\ell-1=0$ is empty (Kill II needs $\ell\ge3$); at
  $k=4$ ($\ell=2$) the level-2 range $m\le\ell/2-1=0$ is empty (Kills III/IV need
  $\ell\ge4$). Both channels survive — consistently with the exhibited forms
  $4P_2=C^2-1$, $P_4=W^2-1$.
- **A12. "The theorem says $W\in\mathbb Q[x]$; the oracle channel wants integer
  $W(m)$. Is the absence statement strong enough?"** The absence of $W\in\mathbb Q[x]$
  is the STRONGER statement (it excludes integer-valued rational polynomials a
  fortiori). The corollary is safe in the strong direction.
- **A13. "Mislabeling check: does U1 prove no square WITNESSES at $k\ge5$?"** NO —
  and the text says so twice (Corollary U1c and §4). U1 kills the identity/channel,
  not the solutions. Verified no sentence claims otherwise.

**On Theorem U2:**

- **A14. "Pure periodicity needs the multiplier to be a unit."** Yes — that is the
  entire point: $3+2\sqrt2$ is a unit of $R_m$ (its norm $9-8=1$ is invertible mod
  every $m$), which is exactly why the period bound depends only on $m$ and the law
  holds for ALL indices with no pre-period and no cutoff.
- **A15. "The mod-7 computation could have sign errors."** Cross-checked numerically
  at $j=1,2,3,5$ ($Y\equiv1,6,0,6$) and re-run for all $j$ in the battery (T3);
  the isomorphism $(\mathbb Z/7)[\sqrt2]\cong\mathbb F_7^2$ via $\sqrt2\mapsto\pm3$
  uses $3^2=9\equiv2\pmod7$.
- **A16. "Uniqueness of the index $j$ for a witness."** The Pell solutions
  $(X_j,Y_j)$ have strictly increasing $Y_j$, so $V=Y_j$ determines $j$.
- **A17. "U2e: is the $k=4$ conclusion complete for $t=2$ (all divisor pairs,
  all $m,n$)?"** $t^2-1=3$ has exactly one unordered divisor pair $(1,3)$; it passes
  the congruence $d_1+d_2\equiv0\pmod{2t}$; it yields $U=1$, $V=1$; the residue
  conditions (parabola membership $U=m^2+5m+5$, $V=n^2+5n+5$ with $m\ge n+4\ge5$,
  $n\ge1$) fail since $x^2+5x+5=1$ has only negative roots. Complete, no bounds.
- **A18. "U2d(ii) uses $n\bmod7$ residues of the parabola — including $n\equiv0\dots6$
  rather than $n\ge1$."** The residue set over ALL $n\in\mathbb Z$ equals the set over
  $n\bmod7$; using the larger (all-integer) set only weakens the obstruction, so the
  kill is valid a fortiori.
- **A19. "Could the sieve be vacuous (bad $J_m$ definitions)?"** Receipts: $j=5$
  survives every computed $J_m$ (T3), and the two hand obstructions (i),(ii) are
  verified inside the computed tables. The sieve is a constraint law and is labeled
  as such (§2.2.3 honest scope).

**On the file's standard compliance:**

- **A20. "Any bounded check load-bearing anywhere in §2?"** No: §2's proofs use
  parity, one mod-8 congruence, Vandermonde mod $q$, Bertrand, group theory in
  $\mathbb Z[\sqrt2]$, and per-$t$ divisor oracles (finite but COMPLETE per $t$ with
  no $m,n$ bounds). The battery (§7) is cited as evidence only, in no proof step.
- **A21. "Anything claimed about B2 (the k=2 class theorem) not re-audited?"** B2 is
  cited as banked and explicitly flagged as not re-audited this round. No claim of
  this cell depends on re-verifying it.

**AUDIT VERDICT: PASS.** All attacks resolved; two honesty labels (U1 kills channel not
witnesses; sieve is constraint not non-existence) are enforced in the text; B2
explicitly cited-not-audited.

---

## §6 STATUS TABLE

| # | Claim | Status under the standard | Where |
|---|---|---|---|
| 1 | **THEOREM U1**: no square form $2^kP_k=W^2-c$ for ANY $k\ge5$ (all $k$, no band) | **UNIVERSAL — PROVED THIS CELL** (§2.1, Kills I–IV) | this file |
| 2 | Pell-oracle (divisor) channel exists exactly at $k\in\{2,4\}$, for every $k$ | **UNIVERSAL — PROVED** (U1 + banked forms) | §2.1.6, U1c |
| 3 | Square-form scarcity beyond $k=32$ (GK §11 follow-up #1) | **CLOSED** by U1 | §2.1 |
| 4 | **THEOREM U2a**: $\mathbb Z[\sqrt2]$ unit ladder, half-index roots, $Y_j=B_{2j}/2$, $B$ mod-4 law | **UNIVERSAL — PROVED THIS CELL** | §2.2.1 |
| 5 | **THEOREM U2b**: Pell pair mod $m$ purely periodic, $\pi(m)\mid |R_m^\times|\le m^2$ (bound only on $m$; all indices) | **UNIVERSAL — PROVED THIS CELL** | §2.2.2 |
| 6 | **THEOREM U2c**: sieve $J_m$, witness indices in $\bigcap_m J_m$ | **UNIVERSAL — PROVED THIS CELL** | §2.2.3 |
| 7 | **THEOREM U2d**: witness indices $j$ odd, $j\not\equiv0\pmod3$ (all indices) | **UNIVERSAL — PROVED THIS CELL** | §2.2.3 |
| 8 | **THEOREM U2e**: $N=4$ has no $k=2$ and no $k=4$ witness (per-$t$ oracles, no bounds) | **UNIVERSAL — PROVED THIS CELL** | §2.2.4 |
| 9 | Non-square $N\ge2$: $k=2$ witness (B1) | UNIVERSAL (banked; audit-pass with tightening, §3) | DERIVATION.md I |
| 10 | $t^2$ at $k=2$ $\iff t\in\mathcal C$ (B2) | UNIVERSAL per $t$ (banked; cited, not re-audited) | K26/K42 |
| 11 | All-K All-N Law, Power Ladder, k-Composition, Unit-Power Ladder, GK Laws 1–5 (B3–B7) | UNIVERSAL (banked) | COMPLETE_PROOF_ALLK, GENERALK |
| 12 | Six $k=3$ classes; $k=4$ witness $(2378,1679,32)$; interlock (B8–B9) | receipts (exact); censuses bounded | K32, GENERALK §6 |
| 13 | k=4 oracle census $t\le10^4$; k=3 censuses; k=5/6/8/16 square hunts; $N(k)$ non-squareness ($k\le40$) | **EVIDENCE-ONLY** (ledger D4–D13) | ledger §1 |
| 14 | Parent ask #686 (every $N\ge2$) | **OPEN** — surviving obstruction $\mathcal O$ (§4), smallest undetermined $N=4$ | §4 |

**Class counts.** Universal-unconditional theorems in this file: 8 proved this cell
(#1–#8) + 6 banked cited (#9–#11 groups). Bounded/evidence items: 0 used as proof
components (ledger items are evidence only). Open-named: (O1) off-chain square ask,
(O2) Pell–parabola intersection beyond $j=5$.

---

## §7 VERIFICATION RECEIPTS (battery — EVIDENCE only)

**Artifacts:** `battery686univ.py` → `battery686univ_output.txt`:
**BATTERY686UNIV_ALL_GREEN — 152 checks, 0 failures.** Dual-method throughout
(rational elimination ∥ PTE brute force; matrix order ∥ sequence period). No battery
output is a proof component (§2 is self-contained; A20).

- **T1 (U1 cross-check, k beyond the old band).** Exact rational square-form
  elimination for even $k\le64$: consistent exactly at $k\in\{2,4\}$ — the theorem's
  content confirmed on the fresh range $34\le k\le64$ (the lane's old band was
  $k\le32$). Dual method: PTE-partition brute force for $\ell\le10$ ($k\le20$):
  valid partitions exist exactly at $\ell\in\{1,2\}$ (the $k=2$ and $k=4$
  partitions) — the reformulation agrees with the elimination byte-exact on all
  overlap. Odd $k$ spot-checks (3,5,7,9,33,41): dead, as degree parity demands.
- **T2 (U2b periodicity).** For $m\in\{3,\dots,41\}$ (18 moduli): $\pi(m)$ computed
  two ways (order of $M=\begin{psmallmatrix}3&8\\1&3\end{psmallmatrix}$ mod $m$; minimal
  period of the $(X_j,Y_j)$ sequence) — **agreement on every $m$** (purely periodic
  from $j=0$, minimal period = matrix order, as the unit argument proves);
  $\pi(m)\le m^2$ on every modulus (e.g. $\pi(3)=4$, $\pi(7)=3$, $\pi(9)=12$,
  $\pi(25)=30$, $\pi(37)=38$); CRT receipt $\pi(m_1m_2)=\mathrm{lcm}$ on 6 coprime
  pairs.
- **T3 (the sieve, instantiated).** $J_m$ tables for $m\in\{3,4,5,7,8,9,11,13,16,17,
  19,23\}$: the class of $j=5$ survives every modulus; $J_4=\{1,3\}$ — **all odd**
  (U2d(i) receipt); $J_7=\{1,2\}$ — **excludes $0\bmod3$** (U2d(ii) receipt).
  Intersection over the twelve moduli: modulus $L=18480$, **1176 surviving classes**
  ($\approx6.4\%$ — the cage compresses the admissible index set ~15×), every
  survivor odd, none $\equiv0\pmod3$, $j=5$ among them.
- **T4 (the Pell$\cap$parabola scan, BOUNDED — evidence).** For $j\le60$:
  $4Y_j+5=(2n+5)^2$ with $n\ge1$ holds **only at $j=5$** ($Y_5=1189$, $n=32$). One
  ghost: $j=1$ ($Y_1=1$, $4Y_1+5=9=3^2$) — the negative root $n=-1$ of
  $n^2+5n+5=1$; **this ghost is structurally immortal in the congruence sieve**
  ($n\equiv-1$ solves the congruence mod every $m$), which is an exact statement of
  the sieve's strength: it is a necessary condition on indices, blind to the sign
  constraint $n\ge1$. Consistent with the landed receipt "Pell $Y$-values
  $\le1.4\times10^6$ checked exactly" (D8), extended.
- **T5 (U2e).** The $N=4$ computations exhibited: $t=2$: $t^2-1=3$, unique pair
  $(1,3)$ passes $d_1+d_2\equiv0\pmod{2t}$, yields $U=V=1$, fails both parabola
  residue conditions ($n$-roots of $n^2+5n+5=1$: $\{-4,-1\}$). No $k=2$, no $k=4$
  witness — matching the theorem.
- **T6 (Kill IV receipts).** For $\ell\in\{8,\dots,40\}$: every prime $q\in(\ell/2,
  \ell)$ (Bertrand's window nonempty, $q\ge5$) gives $c_1=3$ **exactly** (e.g.
  $\ell=32$: primes 17,19,23,29,31 all give $c_1=3$) and $|R|\le\ell/2$ — the two
  computational facts the Vandermonde kill rests on, confirmed on 30 $(\ell,q)$
  pairs.
- **T7 (Kill II receipt).** For odd $\ell\le11$: brute-force zero $\ell$-subsets of
  $\pm$odds: none (the parity argument, confirmed by exhaustion).
- **T8 (Kill III receipt).** For $\ell\equiv2\pmod4$, $\ell\le26$: $v_2(\ell(\ell^2
  -1))=1$ — the mod-8 obstruction fires on every member.

---

## §8 WORKLOG (this cell)

- READ (only the named four): DERIVATION.md, STATUS.md, GENERALK_COMPLETE_PROOF.md,
  COMPLETE_PROOF_ALLK.md.
- MINTED: Lemma P (Prouhet descent) + Kills I–IV → **Theorem U1** (all-$k$
  square-form scarcity; closes GK §11 follow-up #1); **U2a–U2e** ($\mathbb Z[\sqrt2]$
  unit ladder, pure periodicity with $m$-only period bound, the congruence sieve, two
  universal index obstructions, the $N=4$ window-death). Defect ledger (14 items,
  D1–D14), adversarial audit (21 attacks, PASS), status table (14 rows).
- BATTERY: `battery686univ.py` (8 groups, 152 checks, dual-method),
  BATTERY686UNIV_ALL_GREEN — evidence only.
- OPEN items handed forward: (O1) off-chain square ask (parent #686 core),
  (O2) Pell$\cap$parabola beyond $j=5$; both named exactly in §4.
- SCOPE: no git, no push, no servers (per task); artifact =
  `UNIVERSAL_PROOF.md` + battery pair, all inside the lane dir.

*End of UNIVERSAL_PROOF.md — W1-c, ROUND-010.*
