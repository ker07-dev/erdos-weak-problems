# STATUS_K2 — R13-G round (P289, the k=2 tower-collision front)

## STATE
- **THE k=2 TOWER-COLLISION ROUND** is banked: `COMPLETE_PROOF_K2.md`
  (full proofs, universal scope), `battery289k2.py` +
  `battery289k2_output.txt` (ALL GREEN, 0.3s, dual-method everywhere).
- THEOREMS MINTED (all unconditional, universal, every step derived):
  1. THE k=1 KILL (spine re-derived): v2(σ(W)) = -t(W) ≤ -1 — no window sum
     is an integer.
  2. THE TWO-TOWER COLLISION KILL: t1 ≠ t2 ⟹ v2(σ1+σ2) = -max(t1,t2) ≤ -1
     ⟹ σ1+σ2 never an integer ⟹ never 1. Half of the k=2 case dead.
  3. THE TWIN-SUMMIT LAWS: floor v2(σ1+σ2) ≥ 1-t; MOD-4 SEAM LAW
     (v2 ≥ 2-t ⟺ [v2(u1+u2)=1] + k_{t-1} even).
  4. THE GAP-SHADOW LAW: x = n1+2^t, y = n2-2^t both in the gap with
     v2 ≥ t+1; gap tower t_G ≥ t+1; merged window's tower lives in the gap.
  5. THE PRIME-PAVING LEMMA: σ(S) ∈ ℤ ⟹ every prime dividing any element of
     S divides ≥ 2 of them; corollaries: no prime of S above f/2, e > f/2
     (Bertrand), W2 prime-free, a ≤ f/2 (magnitude).
  6. THE k=2 WITNESS STRUCTURE (Theorem 6): the full necessary-condition
     envelope of any two-interval total-1 witness.
- Cascade spine re-verified dual-generation (n ≤ 40): v2(d_n) = v2(n+1),
  v2(m_n) = v2(n+1)+v2(n+2), champion bound v2(d_k) ≤ floor(log2(k+1)).

## HONEST SCOPE
- KILLED: k=1 all; k=2 adjacent (join collapse); k=2 gapped UNEQUAL towers.
- OPEN: k=2 gapped EQUAL towers — and provably NOT closable by the valuation
  spine alone: 5640 equal-tower completers with v2(total)=0 exist below 80
  (e.g. [2,3]+[10,11] = 169/165); 427 pass the entire Theorem-6 package
  (e.g. [2,4]+[26,28] = 2935/2457). The remaining core is the ODD part
  (prime-paving seam), not the 2-adic tower.
- Bounded windows appear ONLY as secondary re-certification (M=36 dual-method,
  46376 pairs; campaign frontier M=240 stands).

## NEXT-ROUND PATHS
- Attack the equal-tower odd part: the paving law at primes p ∈ (√f, f/2]
  (p ∈ S ⟺ 2p ∈ S) + the seam congruence chain beyond mod 4 (mod 8, 16, …)
  as a full 2-adic descent classification of the equal-tower case.
- Lean minting of Theorems 1–6 into Erdos289.lean (§10 K2 lane, zero sorry).
- Terminal-war connection: an equal-tower k=2 witness forces a d-family
  terminal (1/d = block sum) at d ≥ 2 in the gap shadow — link to the
  banked terminal war shapes.
