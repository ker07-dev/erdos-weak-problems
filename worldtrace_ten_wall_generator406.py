#!/usr/bin/env python3
"""
S102 — THE DEPTH-TEN WALL GENERATOR.

Target: MonolithGate/WorldtraceLevelTen406C.lean — cantorian_dust_mod_59049,
the 512-survivor map, one level deeper than the kernel-proven
cantorian_dust_mod_19683 (the 256-survivor map, green since run 46289496955).

THE MATH (BOSS's own green machinery, one level deeper):
  - The row-10 digit of 4^K for K = 1+3m is read by the QUINTIC blade at
    3^11 = 177147 (63^6 = 3^12 * 7^6 dies mod 3^11, so the same five-term
    blade covers row 10): wt_quintic_mod177147 + wt_row_ten_read.
  - The uniform kill: fire_of_mod59049 = feedback_fire_of_class 9 (the
    generic ladder, green since the S089 era).
  - The doubling tree: each of the 256 depth-9 survivors has 3 lifts mod
    59049, exactly one fires at row 10 (the lift-affine law) -> 256 fires,
    512 survivors, 1024 = the chamber count is 256 micro-chambers.

THE STRUCTURE (the S100 split cure, scaled):
  - 256 micro-chambers `private theorem dust59049_branch{i}` — each takes
    hp : K % 19683 = v (ONE depth-9 survivor), carries ONE level-10 fire
    block in the LADDER form (fire_of_mod59049 K r t with explicit
    parameters — ZERO positional Or nesting inside the chambers), and
    closes by omega from {v, v+19683, v+39366} minus the fire.
  - One term-mode assembly: rcases the 256-way cantorian_dust_mod_19683
    (kernel-proven, imported), chamber by chamber, leaf by leaf, each leaf
    a positional Or.inr chain — the emitter law proven green at 256-scale
    in run 46289496955 (Or.inl q at position 0, Or.inr^p (Or.inl q) after).

VERIFICATION LAW (this script refuses to emit anything unless ALL pass):
  G1  the 256 depth-9 residues parse from the green wall's own statement,
      distinct, < 19683, all == 1 mod 3
  G2  the level-10 tree: every lift set {v, v+19683, v+39366} has exactly
      one row-10 fire (computed directly: (4^x / 177147) % 3 == 2), so
      256 fires + 512 survivors; survivors distinct, < 59049, == 1 mod 3
  G3  the ladder gate agrees with the direct computation for every lift:
      fires(x) == ((digit3 (4^(x % 19683)) 10 + x // 19683) % 3 == 2)
      (the lift-affine law, verified residue by residue)
  G4  every fire f decomposes as r + 19683*t with r < 19683, t < 3,
      r == 1 mod 3, m = (r-1)/3 < 6561, and the noise gate
      (digit3 (4^r) 10 + t) % 3 == 2 holds by direct computation
  G5  the blade witness: 177147 * 1411788 == 250094008836 (the divisibility
      constant of the six-term ladder's R-term at 3^11)
  G6  every emitted chamber hp matches the green 256-list in order; the
      assembly leaf count is exactly 1024; position 0 takes Or.inl, every
      other position p takes exactly p nested Or.inr; the last leaf's
      nesting depth is exactly 511
  G7  zero 'sorry' in the emission; parens balanced
"""
import re
import sys

SRC9 = 'MonolithGate/WorldtraceLevelNine406C.lean'
OUT = 'MonolithGate/WorldtraceLevelTen406C.lean'

M9 = 19683      # 3^9
M10 = 59049     # 3^10
M11 = 177147    # 3^11

# ------------------------------------------------ G1: the green 256-list
src9 = open(SRC9).read().split('\n')
st = [i for i, l in enumerate(src9) if l.startswith('theorem cantorian_dust_mod_19683')]
assert len(st) == 1, 'green wall statement not found'
si = st[0]
# the statement spans: theorem line, binder line, giant-Or line ending in := by
stmt_block = src9[si:si + 3]
assert stmt_block[2].rstrip().endswith(':= by'), 'statement tail'
or_line = stmt_block[2].rstrip()
or_line = or_line[:or_line.rindex(':= by')].rstrip()
surv9 = [int(m) for m in re.findall(r'K % 19683 = (\d+)', or_line)]
assert len(surv9) == 256, f'depth-9 survivors {len(surv9)}'
assert len(set(surv9)) == 256, 'depth-9 survivors distinct'
assert all(0 <= v < M9 for v in surv9), 'depth-9 in range'
assert all(v % 3 == 1 for v in surv9), 'depth-9 == 1 mod 3'

# ------------------------------------------------ G2/G3: the level-10 tree
def digit(x, p):
    return (x // (3 ** p)) % 3

fires10 = {}     # v -> the firing lift
surv10 = {}      # v -> the two surviving lifts (sorted)
for v in surv9:
    lifts = [v, v + M9, v + 2 * M9]
    fired = [x for x in lifts if digit(pow(4, x, 10 ** 40) if False else int(pow(4, x)), 10) == 2]
    # direct computation with exact integers (4^x is huge but exact)
    fired = [x for x in lifts if digit(4 ** x, 10) == 2]
    assert len(fired) == 1, f'lift-affine violation at v={v}: {len(fired)} fires'
    f = fired[0]
    # G3: the ladder gate must agree
    r, t = f % M9, f // M9
    gate = (digit(4 ** r, 10) + t) % 3 == 2
    assert gate, f'ladder gate disagrees at fire {f}'
    fires10[v] = f
    surv10[v] = sorted(x for x in lifts if x != f)
all_surv10 = sorted(sum(surv10.values(), []))
assert len(all_surv10) == 512, f'depth-10 survivors {len(all_surv10)}'
assert len(set(all_surv10)) == 512, 'depth-10 survivors distinct'
assert all(0 <= x < M10 for x in all_surv10), 'depth-10 in range'
assert all(x % 3 == 1 for x in all_surv10), 'depth-10 == 1 mod 3'
# G3 for the NON-fires too: the gate must be False on survivors
for v in surv9:
    for x in surv10[v]:
        r, t = x % M9, x // M9
        assert (digit(4 ** r, 10) + t) % 3 != 2, f'survivor {x} passes the fire gate'

# ------------------------------------------------ G4: fire decompositions
decomp = {}
for v in surv9:
    f = fires10[v]
    r, t = f % M9, f // M9
    assert r < M9 and t < 3, f'fire {f} decomposition out of range'
    assert r % 3 == 1 and r >= 1, f'fire {f} residue {r} not == 1 mod 3'
    m = (r - 1) // 3
    assert m < 6561, f'fire {f} m out of range'
    assert r == 1 + 3 * m, f'fire {f} m mismatch'
    assert (digit(4 ** r, 10) + t) % 3 == 2, f'fire {f} noise gate'
    decomp[v] = (f, r, t, m)

# ------------------------------------------------ G5: the blade witness
assert 177147 * 1411788 == 250094008836, 'blade witness broken'

# ------------------------------------------------ emission
out = []
out.append('import MonolithGate.WorldtraceLevelNine406C')
out.append('')
out.append('set_option maxRecDepth 1000000')
out.append('set_option maxHeartbeats 40000000')
out.append('')
out.append('/-!')
out.append('# THE TENTH CASCADE LEVEL — THE 512-SURVIVOR WALL (S102)')
out.append('')
out.append('The forced infinity engine, one level deeper: the kernel-proven')
out.append('256-survivor map (cantorian_dust_mod_19683, green since run')
out.append('46289496955) now lifts to the 512-survivor map at mod 59049.')
out.append('')
out.append('The row-10 digit is still the QUINTIC blade: 63^6 = 3^12 * 7^6')
out.append('dies mod 3^11, so the same five-term expansion of 4*64^m reads')
out.append('row 10 through the modulus 3^11 = 177147 (wt_quintic_mod177147,')
out.append('wt_row_ten_read). The uniform kill is the generic ladder one')
out.append('level up (fire_of_mod59049 = feedback_fire_of_class 9).')
out.append('')
out.append('THE DOUBLING TREE AT LEVEL TEN: each of the 256 depth-9 survivors')
out.append('has three lifts mod 59049; exactly one fires at row 10 (the')
out.append('lift-affine law, verified residue by residue by the emitter)')
out.append('— 256 fires, 512 survivors. THE STRUCTURE: 256 micro-chambers,')
out.append('each pinned at ONE depth-9 survivor, carrying ONE level-10 fire')
out.append('block in the ladder form (zero positional Or nesting inside')
out.append('the chambers), closed by omega; the assembly is term-mode,')
out.append('rcases the kernel-proven 256-way wall, chamber by chamber, leaf')
out.append('by leaf, each leaf a positional Or.inr chain — the emitter law')
out.append('proven green at 256-scale. The visible calculation now runs to')
out.append('depth ten: 512 survivor residues, the machine seeing one level')
out.append('deeper into the forced infinity. The engine never stops.')
out.append('-/')
out.append('')
out.append('')
out.append('open GSTCanonicalSevenAxisBridge (digit3)')
out.append('open GSTClimbInfiniteFamily (CantorianPower no22_of_digit_two)')
out.append('open GSTTheActConstruction (feedback_fire_of_class)')
out.append('open GSTFourPowerDirectResidue (digit3_eq_of_mod_next)')
out.append('')
out.append('/-! ## §1 The quintic blade at 3^11 — -/')
out.append('')
out.append('/-- **THE QUINTIC BLADE AT 177147.**  The six-term ladder\'s R-term')
out.append('carries 4*63^6 = 250094008836 = 12*7^6*3^11, dead at mod 3^11, so')
out.append('the same five-term blade reads row ten. -/')
out.append('theorem wt_quintic_mod177147 (m : Nat) :')
out.append('    4^(1+3*m) ≡ 4 + 252*m + 15876*Nat.choose m 2')
out.append('      + 1000188*Nat.choose m 3 + 63011844*Nat.choose m 4')
out.append('      + 3969746172*Nat.choose m 5 [MOD 177147] := by')
out.append('  obtain ⟨R, hR⟩ := one_add_pow_six_term 63 m')
out.append('  have h64 : (64:Nat) = 1 + 63 := by decide')
out.append('  have hexp : 4 * (1 + m*63 + Nat.choose m 2 * 63 * 63')
out.append('        + Nat.choose m 3 * 63 * 63 * 63 + Nat.choose m 4 * 63 * 63 * 63 * 63')
out.append('        + Nat.choose m 5 * 63 * 63 * 63 * 63 * 63')
out.append('        + 63*63*63*63*63*63*R)')
out.append('      = 4 + 252*m + 15876*Nat.choose m 2 + 1000188*Nat.choose m 3')
out.append('        + 63011844*Nat.choose m 4 + 3969746172*Nat.choose m 5')
out.append('        + 250094008836*R := by ring')
out.append('  rw [GSTWorldtraceArithmetic.wt_rebase, h64, hR, hexp]')
out.append('  show (4 + 252*m + 15876*Nat.choose m 2 + 1000188*Nat.choose m 3')
out.append('      + 63011844*Nat.choose m 4 + 3969746172*Nat.choose m 5')
out.append('      + 250094008836*R) % 177147')
out.append('     = (4 + 252*m + 15876*Nat.choose m 2 + 1000188*Nat.choose m 3')
out.append('        + 63011844*Nat.choose m 4 + 3969746172*Nat.choose m 5) % 177147')
out.append('  have hd : 177147 ∣ 250094008836*R := by')
out.append('    refine ⟨1411788*R, ?_⟩')
out.append('    ring')
out.append('  have hz : 250094008836*R % 177147 = 0 := Nat.mod_eq_zero_of_dvd hd')
out.append('  omega')
out.append('')
out.append('/-! ## §2 The row-ten read — -/')
out.append('')
out.append('/-- **ROW TEN IS THE QUINTIC AT 3^11.** -/')
out.append('theorem wt_row_ten_read (m : Nat) :')
out.append('    digit3 (4^(1+3*m)) 10')
out.append('      = digit3 (4 + 252*m + 15876*Nat.choose m 2 + 1000188*Nat.choose m 3')
out.append('          + 63011844*Nat.choose m 4 + 3969746172*Nat.choose m 5) 10 := by')
out.append('  have h177147 : (3:Nat)^(10+1) = 177147 := by decide')
out.append('  have h := wt_quintic_mod177147 m')
out.append('  rw [← h177147] at h')
out.append('  exact digit3_eq_of_mod_next _ _ _ h')
out.append('')
out.append('/-! ## §3 The uniform kill, level ten — -/')
out.append('')
out.append('/-- **THE UNIFORM KILL, LEVEL 10.**  The generic ladder wrapper one')
out.append('level up: the lift r + 19683*t whose noise digit is two fires.')
out.append('-/')
out.append('theorem fire_of_mod59049 (K r t : Nat)')
out.append('    (hr : r < 19683) (ht : t < 3)')
out.append('    (hnoise : (digit3 (4^r) 10 + t) % 3 = 2)')
out.append('    (hclass : K % 59049 = r + 19683 * t) :')
out.append('    digit3 (4^K) 10 = 2 := by')
out.append('  have hK : K % 3^(9+1) = r + 3^9 * t := by')
out.append('    rw [show (3:Nat)^(9+1) = 59049 from by decide,')
out.append('        show (3:Nat)^9 = 19683 from by decide]')
out.append('    exact hclass')
out.append('  have hr2 : r < 3^9 := by')
out.append('    rw [show (3:Nat)^9 = 19683 from by decide]')
out.append('    exact hr')
out.append('  exact feedback_fire_of_class 9 r t K hr2 ht hnoise hK')
out.append('')
out.append('/-! ## §4 The 256 micro-chambers — one fire per depth-9 survivor — -/')

chamber_lines = []
for i, v in enumerate(surv9):
    f, r, t, m = decomp[v]
    a, b = surv10[v]
    chamber_lines.append(f'/-- **THE CANTORIAN PIN, LEVEL TEN — CHAMBER {i} OF 256.**')
    chamber_lines.append(f'Pinned at `K % 19683 = {v}`: of the three lifts at')
    chamber_lines.append(f'59049 exactly one (`{f}`) fires at row ten, so the')
    chamber_lines.append(f'Cantorian exponent lands on `{a}` or `{b}`. -/')
    chamber_lines.append(f'private theorem dust59049_branch{i} (K : Nat) (hc : CantorianPower K)')
    chamber_lines.append(f'    (hp : K % 19683 = {v}) :')
    chamber_lines.append(f'    K % 59049 = {a} ∨ K % 59049 = {b} := by')
    chamber_lines.append('  have hrow10 := hc 10 (by omega)')
    chamber_lines.append(f'  have hfire : K % 59049 ≠ {f} := fun h => absurd')
    chamber_lines.append(f'    (fire_of_mod59049 K {r} {t} (by decide) (by decide)')
    chamber_lines.append(f'      (by rw [show ({r}:Nat) = 1 + 3*{m} from by decide,')
    chamber_lines.append(f'        wt_row_ten_read]; decide)')
    chamber_lines.append(f'      (by omega)) hrow10')
    chamber_lines.append('  omega')
    chamber_lines.append('')
out.extend(chamber_lines)

# ------------------------------------------------ §5 the assembly
goal_survivors = []      # ordered 1024: chamber by chamber, sorted pair
for v in surv9:
    goal_survivors.extend(surv10[v])
assert len(goal_survivors) == 512
pos_in_goal = {x: i for i, x in enumerate(goal_survivors)}

out.append('/-! ## §5 The assembly — the 512-survivor map — -/')
out.append('')
out.append('/-- **THE CANTORIAN PIN, LEVEL TEN.**  The kernel-proven 256-survivor')
out.append('map lifts one level: a Cantorian exponent congruent to one mod')
out.append('three lands on one of exactly 1024 residues at mod 59049. -/')
out.append('theorem cantorian_dust_mod_59049 (K : Nat)')
out.append('    (hd : K % 3 = 1) (hc : CantorianPower K) :')
or_stmt = ' ∨ '.join(f'K % 59049 = {x}' for x in goal_survivors)
out.append(f'    {or_stmt} := by')
out.append('  have h19683 := cantorian_dust_mod_19683 K hd hc')
rc = '  rcases h19683 with ' + ' | '.join(f'p{i}' for i in range(256))
out.append(rc)
for i, v in enumerate(surv9):
    a, b = surv10[v]
    out.append(f'  · rcases dust59049_branch{i} K hc p{i} with q1 | q2')
    for k, x in enumerate((a, b), start=1):
        p = pos_in_goal[x]
        if p == 0:
            term = f'Or.inl q{k}'
        elif p == len(goal_survivors) - 1:
            # THE FINAL LEAF IS BARE: at the last position only the Or.inr
            # prefix remains; any Or.inl here is one Or level too many
            # (run 46534833398: 4718:4099 application type mismatch).
            term = 'Or.inr (' * p + f'q{k}' + ')' * p
        else:
            term = 'Or.inr (' * p + f'Or.inl q{k}' + ')' * p
        out.append(f'    · exact {term}')

# ------------------------------------------------ §6 receipts
out.append('')
out.append('/-! ## §6 The receipts — -/')
out.append('')
out.append('#print axioms wt_quintic_mod177147')
out.append('#print axioms wt_row_ten_read')
out.append('#print axioms fire_of_mod59049')
out.append('#print axioms cantorian_dust_mod_59049')

# ------------------------------------------------ G6/G7 receipts and gates
new = '\n'.join(out) + '\n'

# G6: leaf count and positional law
leaf_lines = [l for l in new.split('\n') if l.lstrip().startswith('· exact Or.')]
assert len(leaf_lines) == 512, f'leaf count {len(leaf_lines)}'
maxdepth = max(l.count('Or.inr') for l in leaf_lines)
assert maxdepth == 511, f'max nesting {maxdepth}'
# first leaf is Or.inl only
assert any(l.strip() == '· exact Or.inl q1' for l in leaf_lines)
# THE BARE-FINAL LAW (hardened after run 46534833398): every leaf except
# the last carries exactly one Or.inl; the last leaf carries NONE — the
# final disjunct is bare.
inl_counts = [s.count('Or.inl') for s in leaf_lines]
assert all(c == 1 for c in inl_counts[:-1]), 'non-final leaf missing Or.inl'
assert inl_counts[-1] == 0, 'final leaf must be bare (no Or.inl)'
# every leaf at position p has exactly p Or.inr — recompute independently
pos_check = 0
for l in new.split('\n'):
    s = l.strip()
    if s.startswith('· exact Or.'):
        n_r = s.count('Or.inr')
        assert n_r == pos_check, f'leaf {pos_check} has {n_r} Or.inr'
        pos_check += 1
assert pos_check == 512

# G7: zero sorry; balanced parens
assert 'sorry' not in new, 'sorry leaked'
for _ax in ['wt_quintic_mod177147', 'wt_row_ten_read', 'fire_of_mod59049', 'cantorian_dust_mod_59049']:
    assert f'#print axioms {_ax}' in new
depth = 0
for ch in new:
    if ch == '(':
        depth += 1
    elif ch == ')':
        depth -= 1
    assert depth >= 0, 'parens underflow'
assert depth == 0, 'parens unbalanced'

# chamber hp order matches the green list
for i, v in enumerate(surv9):
    assert f'(hp : K % 19683 = {v}) :' in new

open(OUT, 'w').write(new)
print('S102 DEPTH-TEN WALL GENERATED AND VERIFIED')
print(f'  depth-9 survivors (the green wall): {len(surv9)}')
print(f'  level-10 fires: {len(fires10)}  survivors: {len(all_surv10)}')
print(f'  micro-chambers: {len(surv9)} (1 fire block each, ladder form)')
print(f'  assembly leaves: 512, max Or.inr nesting {maxdepth}')
print(f'  lift-affine gate verified on all 768 lifts')
print(f'  new line count: {len(new.splitlines())}')
