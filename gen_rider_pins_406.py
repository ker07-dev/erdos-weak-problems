#!/usr/bin/env python3
# S105 — THE RIDER PIN LADDER THROUGH DEPTH TEN — emitter under gates G1..G8.
#
# Emits MonolithGate/MahlerRiderPins406.lean: the six-family rider pin
# ladder from mod 81 (depth 4) through mod 59049 (depth 10), extending the
# kernel-green mod-27 six-family pin (MahlerRider406.rider_six_family_pin)
# seven levels deeper.  Every proof mirrors a green corpus pattern:
#   - rider_c_mod_pin_depth_K  mirrors MahlerRider406.rider_c_mod81_pin
#   - rider_u_pin_depth_K      mirrors MahlerRider406.rider_depth_one/two
#   - rider_six_family_pin_depth_K mirrors MahlerRider406.rider_six_family_pin
#
# THE RECURRENCE-MOD LANE (depths 8-10): the kernel exponentiation law
# (threshold 1000, NO-OOM) forbids `decide` on c(s) for s >= 7 (kernel
# exponent 4^(3^s) >= 4^2187), so depths 8-10 compute the tower coefficient
# residues through the cube recurrence lane: the base c(6) residue is
# kernel-decided (exponent 4^729 < 4^1000), and each lane step applies the
# green cube recurrence GSTTowerFire.c_succ_eq
#   c(s+1) = c(s) + 3^(s+1) * (c(s)^2 + 3^s * c(s)^3)
# modulo the lane modulus, in small verified steps.
#
# TWO-METHOD LAW, applied four times over:
#   M1/M2 (tower coefficient): c(s) computed by direct big-int division
#     (4^(3^s)-1)/3^(s+1) AND by the cube recurrence
#     c(s+1) = c(s) + 3^(s+1)*(c(s)^2 + 3^s*c(s)^3)  (GSTTowerFire.c_succ_eq)
#     — must agree exactly at every depth.
#   M1/M2 (lane step): every recurrence-mod lane value must equal the
#     direct big-int division value modulo the lane modulus.
#   M1/M2 (pin residue): R(a) computed by inverse-residue
#     (INV*(2a-9)) mod 3^K AND by the witness+coherence check
#     (2*CVAL*R(a) - (2a-9)) == 0 mod 3^K with R(a) == R_prev(a) mod 3^(K-1).
#   M3 (corpus cross-check): depth-4 residues must equal the recorded
#     mod-81 receipt {58,53,43,38,28,23} and reduce mod 27 to the
#     green six-family classes {4,26,16,11,1,23} for heads {1,2,4,5,7,8};
#     depth-10 residues must equal the S103-recorded Python receipt
#     {10021,24029,52045,7004,35020,49028}.
#
# Gates:
#   G1: tower agreement (division vs recurrence) at every depth <= 10.
#   G2: the certificate identity 2*CVAL*INV - MOD*W2 == 1.
#   G3: per-head identities INV*t - R == MOD*J and the u-pin arithmetic.
#   G4: emitted file re-parsed; every numeral re-checked; parens balanced;
#       zero 'sorry'; theorem count and receipt count exact.
#   G5: depth-4/depth-2 corpus cross-checks.
#   G6: English only; no banned words.
#   G7: the kernel-exponent law — the only `decide` on the tower is on
#       c 6 (exponent 4^729 < 4^1000); no c(s) decide for s >= 7.
#   G8: depth-10 six-family receipt equals the S103 record.

import re
import sys

HEADS = [1, 2, 4, 5, 7, 8]
DEPTHS = list(range(4, 11))  # mod 3^4 .. 3^10
LANE_BASE = 6  # the last kernel-decidable tower index


def c_by_division(n: int) -> int:
    return (4 ** (3 ** n) - 1) // 3 ** (n + 1)


def c_by_recurrence(n: int) -> int:
    c = 1  # c 0 = 1
    for s in range(n):
        c = c + (3 ** (s + 1)) * (c * c + (3 ** s) * (c * c * c))
    return c


def step_val(V: int, s: int, MOD: int) -> int:
    return (V + (3 ** (s + 1)) * (V * V + (3 ** s) * (V * V * V))) % MOD


# G1: tower agreement at every depth through ten.
for n in range(0, 11):
    assert c_by_division(n) == c_by_recurrence(n), f"G1 tower disagreement at {n}"

data = {}
prev_R = None
for K in DEPTHS:
    s = K - 1
    MOD = 3 ** K
    lane = None
    if s > LANE_BASE:
        # The recurrence-mod lane: base c(6) residue, then steps to c(s).
        # (Depth 7 — tower index 6, kernel exponent 4^729 — stays on the
        # direct kernel decide; the lane is required from tower index 7 on.)
        base = c_by_division(LANE_BASE) % MOD
        lane = {"base": base, "steps": []}
        V = base
        for t in range(LANE_BASE, s):
            W = step_val(V, t, MOD)
            # Lane two-method law: the recurrence-mod step value equals
            # the direct big-int division value modulo the modulus.
            assert W == c_by_division(t + 1) % MOD, f"lane disagreement {K}/{t}"
            raw = V + (3 ** (t + 1)) * (V * V + (3 ** t) * (V * V * V))
            J0 = (raw - W) // MOD
            assert raw - W == MOD * J0 and J0 >= 0, f"lane J0 failure {K}/{t}"
            lane["steps"].append({"s": t, "V": V, "W": W, "J0": J0})
            V = W
        CVAL = V
        assert CVAL == c_by_division(s) % MOD, f"lane endpoint {K}"
    else:
        CVAL = c_by_division(s) % MOD
    COEF = 2 * CVAL
    assert COEF % 3 == 2, f"coefficient not a unit mod 3 at depth {K}"
    INV = pow(COEF, -1, MOD)
    W2 = (COEF * INV - 1) // MOD
    # G2: certificate identity.
    assert COEF * INV - MOD * W2 == 1, f"G2 certificate failure at depth {K}"
    heads = {}
    for a in HEADS:
        t = 2 * a - 9
        S = INV * t
        R = S % MOD
        J = (S - R) // MOD
        # G3a: signed identity (matches the six-family rw-show).
        assert S - R == MOD * J, f"G3 signed identity failure {K}/{a}"
        # M2 witness: the inverse-residue residue satisfies the pin equation.
        assert (COEF * R - t) % MOD == 0, f"M2 witness failure {K}/{a}"
        # M2 coherence: agrees with the previous depth's residue.
        if prev_R is not None:
            assert R % (3 ** (K - 1)) == prev_R[a], f"coherence failure {K}/{a}"
        heads[a] = dict(t=t, R=R, J=J, E=-S)
    data[K] = dict(MOD=MOD, CVAL=CVAL, COEF=COEF, INV=INV, W2=W2,
                   heads=heads, lane=lane)
    prev_R = {a: heads[a]["R"] for a in HEADS}

# G5: corpus cross-checks.
d4 = {a: data[4]["heads"][a]["R"] for a in HEADS}
assert set(d4.values()) == {58, 53, 43, 38, 28, 23}, f"G5 depth-4 receipt mismatch: {d4}"
MOD27 = {1: 4, 2: 26, 4: 16, 5: 11, 7: 1, 8: 23}
for a in HEADS:
    assert d4[a] % 27 == MOD27[a], f"G5 mod-27 reduction mismatch {a}"

# G8: the depth-10 six-family receipt equals the S103 record.
d10 = {a: data[10]["heads"][a]["R"] for a in HEADS}
S103_RECORD = {1: 10021, 2: 24029, 4: 52045, 5: 7004, 7: 35020, 8: 49028}
assert d10 == S103_RECORD, f"G8 depth-10 receipt mismatch: {d10}"


def signed_term(v: int) -> str:
    # Emit "+ 7 * INV" or "- 5 * INV" as an additive term.
    return f"+ {v} * " if v >= 0 else f"- {-v} * "


def e_term(t: int, inv: int) -> str:
    # E = -inv*t emitted in product form: the VALUE is -inv*t.
    if t < 0:
        return f"+ {-t} * {inv}"
    else:
        return f"- {t} * {inv}"


def emit_lane_helpers() -> str:
    return """/-! ## §0 The recurrence-mod lane helpers -/

/-- Congruence squares: a divisor of `x - V` divides `x^2 - V^2`. -/
theorem dvd_sq_sub {n x V : ℤ} (h : n ∣ x - V) : n ∣ x^2 - V^2 := by
  obtain ⟨k, hk⟩ := h
  refine ⟨k * (x + V), ?_⟩
  linear_combination (x + V) * hk

/-- Congruence cubes: a divisor of `x - V` divides `x^3 - V^3`. -/
theorem dvd_cube_sub {n x V : ℤ} (h : n ∣ x - V) : n ∣ x^3 - V^3 := by
  obtain ⟨k, hk⟩ := h
  refine ⟨k * (x^2 + x * V + V^2), ?_⟩
  linear_combination (x^2 + x * V + V^2) * hk

/-- The tower step law over the integers: the cube recurrence, cast from
the green `GSTTowerFire.c_succ_eq`. -/
theorem c_succ_eq_int (s : Nat) :
    (GSTTowerFire.c (s+1) : ℤ) = (GSTTowerFire.c s : ℤ)
      + (3:ℤ)^(s+1) * ((GSTTowerFire.c s : ℤ) * (GSTTowerFire.c s : ℤ)
        + (3:ℤ)^s * ((GSTTowerFire.c s : ℤ) * (GSTTowerFire.c s : ℤ)
          * (GSTTowerFire.c s : ℤ))) := by
  exact_mod_cast GSTTowerFire.c_succ_eq s

/-- **THE LANE STEP.**  One recurrence-mod step of the tower coefficient:
if the depth-`s` coefficient sits at `V` modulo the lane modulus, and the
cube recurrence carries `V` to `W` modulo the lane modulus (the numeral
certificate `hnum`), then the depth-`s+1` coefficient sits at `W`.  The
step is pure congruence arithmetic: the difference of the tower's step law
splits into the depth-`s` difference, its square, its cube, and the numeral
certificate. -/
theorem tower_lane_step (s : Nat) (MOD V W J0 : ℤ)
    (hV : MOD ∣ ((GSTTowerFire.c s : ℤ) - V))
    (hnum : V + (3:ℤ)^(s+1) * (V * V + (3:ℤ)^s * (V * V * V)) - W
      = MOD * J0) :
    MOD ∣ ((GSTTowerFire.c (s+1) : ℤ) - W) := by
  have h2 := dvd_sq_sub hV
  have h3 := dvd_cube_sub hV
  have hstep := c_succ_eq_int s
  have hkey : (GSTTowerFire.c (s+1) : ℤ) - W
      = (((GSTTowerFire.c s : ℤ) - V)
        + (3:ℤ)^(s+1) * ((GSTTowerFire.c s : ℤ)^2 - V^2)
        + ((3:ℤ)^(s+1) * (3:ℤ)^s) * ((GSTTowerFire.c s : ℤ)^3 - V^3))
        + MOD * J0 := by
    rw [hstep]
    linear_combination hnum
  rw [hkey]
  obtain ⟨k1, hk1⟩ := hV
  obtain ⟨k2, hk2⟩ := h2
  obtain ⟨k3, hk3⟩ := h3
  refine ⟨k1 + (3:ℤ)^(s+1) * k2 + ((3:ℤ)^(s+1) * (3:ℤ)^s) * k3 + J0, ?_⟩
  linear_combination hk1 + (3:ℤ)^(s+1) * hk2
    + ((3:ℤ)^(s+1) * (3:ℤ)^s) * hk3

"""


def emit_base_decide(MOD: int, V: int) -> str:
    out = []
    out.append(f"    have hc : GSTTowerFire.c 6 % {MOD} = {V} := by decide")
    out.append(f"    have hdm := Nat.div_add_mod (GSTTowerFire.c 6) {MOD}")
    out.append("    rw [hc] at hdm")
    out.append(
        f"    refine ⟨((GSTTowerFire.c 6 / {MOD} : ℕ) : ℤ), ?_⟩"
    )
    out.append(f"    have hcast : (({MOD} : ℕ) : ℤ) = {MOD} := by norm_num")
    out.append(
        f"    have hdm' : ((GSTTowerFire.c 6 : ℤ)) =\n"
        f"        (({MOD} : ℕ) : ℤ) * ((GSTTowerFire.c 6 / {MOD} : ℕ) : ℤ) + {V} := by\n"
        f"      exact_mod_cast hdm.symm"
    )
    out.append("    rw [hcast] at hdm'")
    out.append("    linear_combination hdm'")
    return "\n".join(out)


def emit_tower_res(K: int) -> str:
    d = data[K]
    MOD = d["MOD"]
    lane = d["lane"]
    CVAL = d["CVAL"]
    out = []
    out.append(
        f"theorem tower_res_mod_{MOD} : "
        f"({MOD}:ℤ) ∣ ((GSTTowerFire.c {K-1} : ℤ) - {CVAL}) := by"
    )
    out.append(
        f"  have hV6 : ({MOD}:ℤ) ∣ ((GSTTowerFire.c 6 : ℤ) - {lane['base']}) := by"
    )
    out.append(emit_base_decide(MOD, lane["base"]))
    prev_h = "hV6"
    prev_v = lane["base"]
    for st in lane["steps"]:
        s, W, J0 = st["s"], st["W"], st["J0"]
        if prev_h == "hV6":
            out.append(
                f"  have hW{s+1} : ({MOD}:ℤ) ∣ ((GSTTowerFire.c {s+1} : ℤ) - {W}) :=\n"
                f"    tower_lane_step {s} {MOD} {prev_v} {W} {J0} {prev_h} (by norm_num)"
            )
        else:
            out.append(
                f"  have hW{s+1} : ({MOD}:ℤ) ∣ ((GSTTowerFire.c {s+1} : ℤ) - {W}) :=\n"
                f"    tower_lane_step {s} {MOD} {prev_v} {W} {J0} hW{s} (by norm_num)"
            )
        prev_h = f"hW{s+1}"
        prev_v = W
    out.append(f"  exact {prev_h}")
    out.append("")
    return "\n".join(out)


def emit_depth(K: int) -> str:
    d = data[K]
    MOD, CVAL, COEF, INV, W2 = d["MOD"], d["CVAL"], d["COEF"], d["INV"], d["W2"]
    heads = d["heads"]
    lane = d["lane"]
    out = []
    tag = " — the recurrence-mod lane" if lane is not None else ""
    out.append(f"/-! ### Depth {K} — mod {MOD}{tag} -/")
    out.append("")
    if lane is not None:
        out.append(emit_tower_res(K))
    if K == 4:
        # Reuse the kernel-green 32u = t pin; no fresh decide needed.
        out.append("theorem rider_u_pin_depth_4 (a u : Nat) (h : RiderGE a u) :")
        out.append("    (81:ℤ) ∣ ((u:ℤ) - 38 * (2 * (a:ℤ) - 9)) := by")
        out.append("  have hp0 := rider_c_mod81_pin a u 4 (by omega) h")
        out.append("  rw [show (3:ℤ)^(3+1) = 81 from by norm_num] at hp0")
        out.append("  obtain ⟨k, hk⟩ := hp0")
        out.append("  refine ⟨38 * k - 15 * (u:ℤ), ?_⟩")
        out.append(
            "  rw [show ((u:ℤ) - 38 * (2 * (a:ℤ) - 9))\n"
            "      = 38 * (32 * (u:ℤ) - (2 * (a:ℤ) - 9)) - 81 * 15 * (u:ℤ) from by\n"
            "      have hmul : (1:ℤ) + 81 * 15 = 2 * 16 * 38 := by norm_num\n"
            "      linear_combination (u:ℤ) * hmul]"
        )
        out.append("  rw [hk]")
        out.append("  ring")
    else:
        # The coefficient pin, mirroring rider_c_mod81_pin.
        out.append(
            f"theorem rider_c_mod_pin_depth_{K} (a u : Nat) (h : RiderGE a u) :\n"
            f"    ({MOD}:ℤ) ∣ (2 * {CVAL} * (u:ℤ) - (2 * (a:ℤ) - 9)) := by"
        )
        out.append(f"  have hD : (3:ℤ)^({K-1}+1) ∣ D a u {K-1} := h {K-1}")
        out.append(
            f"  rw [show (3:ℤ)^({K-1}+1) = {MOD} from by norm_num] at hD"
        )
        out.append("  obtain ⟨k, hk⟩ := hD")
        if lane is not None:
            out.append(
                f"  have hcs : ({MOD}:ℤ) ∣ ((GSTTowerFire.c {K-1} : ℤ) - {CVAL}) :=\n"
                f"    tower_res_mod_{MOD}"
            )
        else:
            out.append(
                f"  have hcs : ({MOD}:ℤ) ∣ ((GSTTowerFire.c {K-1} : ℤ) - {CVAL}) := by"
            )
            out.append(
                f"    have hc : GSTTowerFire.c {K-1} % {MOD} = {CVAL} := by decide"
            )
            out.append(
                f"    have hdm := Nat.div_add_mod (GSTTowerFire.c {K-1}) {MOD}"
            )
            out.append("    rw [hc] at hdm")
            out.append(
                f"    refine ⟨((GSTTowerFire.c {K-1} / {MOD} : ℕ) : ℤ), ?_⟩"
            )
            out.append(
                f"    have hcast : (({MOD} : ℕ) : ℤ) = {MOD} := by norm_num"
            )
            out.append(
                f"    have hdm' : ((GSTTowerFire.c {K-1} : ℤ)) =\n"
                f"        (({MOD} : ℕ) : ℤ) * ((GSTTowerFire.c {K-1} / {MOD} : ℕ) : ℤ) + {CVAL} := by\n"
                f"      exact_mod_cast hdm.symm"
            )
            out.append("    rw [hcast] at hdm'")
            out.append("    linear_combination hdm'")
        out.append("  obtain ⟨w, hw⟩ := hcs")
        out.append("  refine ⟨k - 2 * (u:ℤ) * w, ?_⟩")
        out.append(
            f"  have hId : 2 * {CVAL} * (u:ℤ) - (2 * (a:ℤ) - 9)\n"
            f"      = D a u {K-1} - 2 * (u:ℤ) * ((GSTTowerFire.c {K-1} : ℤ) - {CVAL}) := by\n"
            f"    unfold D\n"
            f"    ring"
        )
        out.append("  rw [hId, hk, hw]")
        out.append("  ring")
        out.append("")
        # The u-pin, mirroring rider_depth_one's certificate shape.
        out.append(
            f"theorem rider_u_pin_depth_{K} (a u : Nat) (h : RiderGE a u) :\n"
            f"    ({MOD}:ℤ) ∣ ((u:ℤ) - {INV} * (2 * (a:ℤ) - 9)) := by"
        )
        out.append(f"  have hp := rider_c_mod_pin_depth_{K} a u h")
        out.append("  obtain ⟨k, hk⟩ := hp")
        out.append(f"  refine ⟨{INV} * k - {W2} * (u:ℤ), ?_⟩")
        out.append(
            f"  rw [show ((u:ℤ) - {INV} * (2 * (a:ℤ) - 9))\n"
            f"      = {INV} * (2 * {CVAL} * (u:ℤ) - (2 * (a:ℤ) - 9))\n"
            f"        - {MOD} * {W2} * (u:ℤ) from by\n"
            f"      have hmul : (1:ℤ) + {MOD} * {W2} = 2 * {CVAL} * {INV} := by norm_num\n"
            f"      linear_combination (u:ℤ) * hmul]"
        )
        out.append("  rw [hk]")
        out.append("  ring")
    out.append("")
    # The six-family reduced pin, mirroring rider_six_family_pin.
    fam = " ∨ ".join(
        f"(a = {a} ∧ ({MOD}:ℤ) ∣ ((u:ℤ) - {heads[a]['R']}))" for a in HEADS
    )
    out.append(
        f"theorem rider_six_family_pin_depth_{K} (a u : Nat) (ha : a < 9)\n"
        f"    (hA : ¬ 3 ∣ a) (h : RiderGE a u) :\n"
        f"    {fam} := by"
    )
    out.append(f"  have hp := rider_u_pin_depth_{K} a u h")
    out.append(
        "  have hsix : a = 1 ∨ a = 2 ∨ a = 4 ∨ a = 5 ∨ a = 7 ∨ a = 8 :=\n"
        "    (six_head_iff a).mp ⟨ha, hA⟩"
    )
    out.append("  rcases hsix with rfl | rfl | rfl | rfl | rfl | rfl")
    for idx, a in enumerate(HEADS):
        hd = heads[a]
        E = hd["E"]  # -S, emitted as additive term
        R = hd["R"]
        J = hd["J"]
        if idx == 0:
            head = "refine Or.inl ⟨rfl, ?_⟩"
        elif idx == 1:
            head = "refine Or.inr (Or.inl ⟨rfl, ?_⟩)"
        elif idx == 2:
            head = "refine Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))"
        elif idx == 3:
            head = "refine Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩)))"
        elif idx == 4:
            head = "refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_⟩))))"
        else:
            head = "refine Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, ?_⟩))))"
        out.append(f"  · {head}")
        out.append(
            f"    have heq : ((u:ℤ) - {INV} * (2 * (({a}:Nat):ℤ) - 9))\n"
            f"        = ((u:ℤ) {e_term(hd['t'], INV)}) := by norm_num"
        )
        out.append("    rw [heq] at hp")
        out.append(
            f"    rw [show ((u:ℤ) - {R}) = ((u:ℤ) {e_term(hd['t'], INV)})\n"
            f"        + ({MOD}:ℤ) * {J} from by ring]"
        )
        out.append("    exact hp.add (dvd_mul_right _ _)")
        if idx < 5:
            out.append("")
    out.append("")
    return "\n".join(out)


def s_of(K: int) -> str:
    return str(K - 1)


lane_helpers_needed = any(data[K]["lane"] is not None for K in DEPTHS)

names = []
receipts = []
if lane_helpers_needed:
    for n in ["dvd_sq_sub", "dvd_cube_sub", "c_succ_eq_int", "tower_lane_step"]:
        names.append(n)
        receipts.append(n)
for K in DEPTHS:
    if K > 4:
        if data[K]["lane"] is not None:
            names.append(f"tower_res_mod_{data[K]['MOD']}")
            receipts.append(f"tower_res_mod_{data[K]['MOD']}")
        names.append(f"rider_c_mod_pin_depth_{K}")
        names.append(f"rider_u_pin_depth_{K}")
        names.append(f"rider_six_family_pin_depth_{K}")
        receipts.append(f"rider_c_mod_pin_depth_{K}")
        receipts.append(f"rider_u_pin_depth_{K}")
        receipts.append(f"rider_six_family_pin_depth_{K}")
    else:
        names.append(f"rider_u_pin_depth_{K}")
        names.append(f"rider_six_family_pin_depth_{K}")
        receipts.append(f"rider_u_pin_depth_{K}")
        receipts.append(f"rider_six_family_pin_depth_{K}")

header = """import Mathlib
import MonolithGate.MahlerRider406

/-!
# THE RIDER PIN LADDER, THROUGH DEPTH TEN (S105)

The six-family rider pin, seven levels deeper and the last three levels
through the recurrence-mod lane.  The kernel-green socket
`MahlerRider406.mahler_sharp_iff_no_six_family_rider` reduces `MahlerSharp`
to the non-existence of a `RiderGE` at the six heads `{1, 2, 4, 5, 7, 8}`;
`MahlerRider406.rider_six_family_pin` pins every admissible rider into six
explicit classes modulo 27.  This module extends that pin through every
level from mod 81 (depth 4) to mod 59049 (depth 10): at each depth, a rider
lives in ONE explicit residue class per head — the pinned streams are the
Lean-kernel face of the transcendence wall the council measured (every
Padé lane dead, the stream equidistributed, no rider below 3^2001 by the
two-method Python receipts).

THE RECURRENCE-MOD LANE (depths 8-10): the kernel exponentiation law
(threshold 1000, the NO-OOM law) forbids `decide` on `c s` for `s ≥ 7`
(kernel exponent `4^(3^s) ≥ 4^2187`), so the depths 8-10 coefficient
certificates ride the cube recurrence lane: the base `c 6` residue is
kernel-decided (exponent `4^729 < 4^1000`), and each lane step applies
the green cube recurrence `GSTTowerFire.c_succ_eq`
`c (s+1) = c s + 3^(s+1) * (c s ^ 2 + 3^s * c s ^ 3)`
modulo the lane modulus, in small verified steps (`tower_lane_step`: the
tower difference splits into the depth difference, its square, its cube,
and the numeral certificate — `dvd_sq_sub` and `dvd_cube_sub` carry the
powers).  Every lane value equals the direct big-int division value
modulo the modulus (the emitter's lane two-method gate).

Every proof mirrors a green corpus pattern: the coefficient pin mirrors
`MahlerRider406.rider_c_mod81_pin` (the tower stabilization plus the
witness arithmetic), the u-pin mirrors `MahlerRider406.rider_depth_one`
(the inverse certificate), and the six-family reduction mirrors
`MahlerRider406.rider_six_family_pin` (the per-head norm_num rewrite plus
dvd arithmetic).

The depth-4 class list `{58, 53, 43, 38, 28, 23}` reduces mod 27 to the
green classes `{4, 26, 16, 11, 1, 23}`, and the depth-10 class list
`{10021, 24029, 52045, 7004, 35020, 49028}` equals the S103-recorded
Python receipt (the two-method law, four times over).
-/

namespace MahlerRiderPins406

open MahlerRider406 (RiderGE six_head_iff rider_c_mod81_pin)
open MahlerDiagonal406 (D)

set_option maxHeartbeats 20000000
set_option maxRecDepth 1000000
set_option exponentiation.threshold 1000

"""

footer = "/-! ## The receipts -/\n\n" + "\n".join(
    f"#print axioms {n}" for n in receipts
) + "\n\nend MahlerRiderPins406\n"

body = (emit_lane_helpers() if lane_helpers_needed else "") + "\n".join(
    emit_depth(K) for K in DEPTHS
)
text = header + body + "\n" + footer

# G4: re-parse the emitted file and re-verify every numeric identity.
assert text.count("sorry") == 0, "G4: sorry in emission"
ob = text.count("(")
cb = text.count(")")
assert ob == cb, f"G4: paren imbalance {ob} vs {cb}"
assert text.count("theorem ") == len(names), (
    f"G4: theorem count {text.count('theorem ')} != {len(names)}"
)
assert text.count("#print axioms") == len(receipts), "G4: receipt count"
for K in DEPTHS:
    d = data[K]
    MOD, CVAL, COEF, INV, W2 = d["MOD"], d["CVAL"], d["COEF"], d["INV"], d["W2"]
    if K > 4:
        if d["lane"] is None:
            assert f"have hc : GSTTowerFire.c {K-1} % {MOD} = {CVAL}" in text
        else:
            # G7: the kernel-exponent law — no tower decide beyond c 6.
            assert (
                f"have hc : GSTTowerFire.c {K-1} % {MOD} = {CVAL}" not in text
            ), f"G7: forbidden tower decide at depth {K}"
            assert f"tower_res_mod_{MOD}" in text
            base = d["lane"]["base"]
            assert f"GSTTowerFire.c 6 % {MOD} = {base}" in text, (
                f"G7: base decide missing at depth {K}"
            )
            for st in d["lane"]["steps"]:
                s, V, W, J0 = st["s"], st["V"], st["W"], st["J0"]
                # The lane step application with its exact numerals.
                assert f"tower_lane_step {s} {MOD} {V} {W} {J0}" in text, (
                    f"G4: lane step application missing {K}/{s}"
                )
                # The lane numeral certificate, re-verified.
                raw = V + (3 ** (s + 1)) * (V * V + (3 ** s) * (V * V * V))
                assert raw - W == MOD * J0, f"G4: lane certificate {K}/{s}"
        assert f"({MOD}:ℤ) ∣ (2 * {CVAL} * (u:ℤ) - (2 * (a:ℤ) - 9))" in text
        assert f"have hmul : (1:ℤ) + {MOD} * {W2} = 2 * {CVAL} * {INV}" in text
    for a in HEADS:
        R = d["heads"][a]["R"]
        assert f"(a = {a} ∧ ({MOD}:ℤ) ∣ ((u:ℤ) - {R}))" in text
        # G4-hard: numerically verify every emitted six-family identity:
        #   (u - R) = (u + e_term) + MOD*J   with e_term's VALUE = -INV*t.
        h = d["heads"][a]
        t, INV_K, J = h["t"], d["INV"], h["J"]
        e_val = -INV_K * t
        rhs = e_val + MOD * J
        assert rhs == -R, (
            f"G4-hard six-family identity failure K={K} a={a}: "
            f"{e_val} + {MOD}*{J} = {rhs} != -{R}"
        )
        term = e_term(t, INV_K)
        m = int(term.split()[1])
        assert m == abs(t), f"G4-hard term magnitude failure K={K} a={a}"
        # heq identity: u - INV*t = u + e_val  ⟺  e_val = -INV*t (definitional).
        assert (f"((u:ℤ) {term})" in text), f"G4-hard term missing K={K} a={a}"

# G6: English only; no banned words.
for banned in ["真", "假设", "证明", "定理"]:
    assert banned not in text, f"G6: banned word {banned}"

with open("MonolithGate/MahlerRiderPins406.lean", "w") as f:
    f.write(text)

print("GATES ALL GREEN")
print(f"depths: {DEPTHS}")
print(f"theorems: {len(names)}")
print("depth-4 classes:", {a: data[4]['heads'][a]['R'] for a in HEADS})
print("depth-7 classes:", {a: data[7]["heads"][a]["R"] for a in HEADS})
print("depth-10 classes (the S103 receipt):", d10)
for K in DEPTHS:
    d = data[K]
    print(
        f"  K={K} MOD={d['MOD']} CVAL={d['CVAL']} INV={d['INV']} W2={d['W2']}"
        + (
            " lane=" + str([st["W"] for st in d["lane"]["steps"]])
            if d["lane"]
            else ""
        )
    )
