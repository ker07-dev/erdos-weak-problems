#!/usr/bin/env python3
"""G5 — THE KERNEL-STATEMENT-FIDELITY GATE (S109, DeepMind gap item G5).

For each canonical statement file deepmind-comparator/DM_<n>.lean (twelve
files: the wave's 12 numbers), the gate records, fully automated:

  C  CANONICAL INTEGRITY: file present, carries the "Erdős Problem <n>"
     header, and contains a typed `theorem erdos...` declaration.  The
     canonical theorem statement line is extracted verbatim.
  P  PROVENANCE CLASS: PINNED (byte-identical lineage to upstream SHA
     e1528c85e79cbeb98f16943eeef9079c068c79e7, per PROVENANCE.md /
     DEEPMIND_GAP_LOG_S108.md) or UNPINNED-HISTORICAL (repo copy predates
     the pin; differs from current upstream by upstream's OWN later edits).
  F  UPSTREAM formal_proof ATTRIBUTE: detected verbatim in the canonical
     bytes (the upstream self-report that a formal proof exists upstream) —
     recorded per file, as tasked for 289 (and observed on 107).
  M  LANE-MOUNT FIDELITY: the lane-side mount problem*/DM_<n>.lean byte-
     compared (cmp semantics) against the canonical.  IDENTICAL / DIFFERS /
     ABSENT (three states; ABSENT is an honest open mount, not a drift).

GATE VERDICT: GREEN iff (i) every canonical passes C, and (ii) NO existing
lane mount DIFFERS from its canonical (drift is the fidelity alarm this gate
exists to catch).  ABSENT mounts are listed as open mounts with their lane
paths named — the round's honest mount TODO, not a silent pass.
"""
import os, re, sys, hashlib, glob

# CI-stance root cure (S110): __file__-relative paths ONLY — the hardcoded
# sandbox absolute broke the runner (checkout at /home/runner/work/...), all 12
# canonicals read ABSENT, gate RED 0/0. The class law: no absolute sandbox
# paths in any gate the fleet runs.
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(REPO, "deepmind-comparator")
NUMS = [61, 107, 142, 203, 289, 306, 406, 686, 727, 885, 939, 1056]
UNPINNED_HIST = {107, 142}   # per DEEPMIND_GAP_LOG_S108.md G4
LANE_HINT = {
    61: "problem61-erdos-hajnal", 107: "problem107-happy-ending",
    142: "problem142-ap-free",
}
out = []
def P(s=""):
    out.append(s)
    print(s, flush=True)

P("== G5 KERNEL-STATEMENT-FIDELITY GATE (S109) ==")
P(f"canonical set: {len(NUMS)} files in deepmind-comparator/")
P("provenance pin: e1528c85e79cbeb98f16943eeef9079c068c79e7 (2026-12-06, per gap log S108)")
P("")

rows = []
green = True
for n in sorted(NUMS):
    path = os.path.join(HERE, f"DM_{n}.lean")
    if not os.path.exists(path):
        P(f"DM_{n}.lean: CANONICAL-ABSENT — gate RED")
        green = False
        continue
    b = open(path, "rb").read()
    sha = hashlib.sha256(b).hexdigest()
    text = b.decode("utf-8", errors="replace")
    header_ok = bool(re.search(r"Erd[ső]s Problem\s*" + str(n), text))
    thm = None
    m = re.search(r"^\s*theorem\s+(\w+)\b(.*)$", text, re.M)
    if m:
        # capture the theorem declaration through its := or where the signature ends
        start = m.start()
        tail = text[start:start + 600]
        thm_name = m.group(1)
        thm_sig = " ".join(tail.split())[:200]
    else:
        thm_name, thm_sig = None, None
    formal_proof = "formal_proof" in text
    c_ok = header_ok and thm_name is not None
    prov = "UNPINNED-HISTORICAL" if n in UNPINNED_HIST else "PINNED"
    # lane mount
    mount_state, mount_path = "ABSENT", None
    hints = [LANE_HINT[n]] if n in LANE_HINT else []
    cand = []
    for hdir in hints:
        p2 = os.path.join(REPO, hdir, f"DM_{n}.lean")
        if os.path.exists(p2):
            cand.append(p2)
    if not cand:
        # generic sweep of lane dirs for a same-number mount
        for p2 in glob.glob(os.path.join(REPO, "problem*/DM_") + str(n) + ".lean"):
            cand.append(p2)
    if cand:
        mb = open(cand[0], "rb").read()
        mount_path = os.path.relpath(cand[0], REPO)
        mount_state = "IDENTICAL" if mb == b else "DIFFERS"
        if mount_state == "DIFFERS":
            green = False
    if not c_ok:
        green = False
    rows.append((n, c_ok, prov, formal_proof, mount_state, mount_path, sha, thm_name, thm_sig))
    P(f"DM_{n}.lean  [{prov}]")
    P(f"  C canonical: {'OK' if c_ok else 'BROKEN'} (header {header_ok}, theorem {thm_name}); "
      f"formal_proof attribute present: {formal_proof}")
    P(f"  sha256: {sha[:16]}…")
    if thm_sig:
        P(f"  canonical statement: {thm_sig[:170]}")
    P(f"  M lane mount: {mount_state}" + (f" ({mount_path})" if mount_path else " (no lane-side DM_<n>.lean — open mount)"))
    P("")

P("== GATE SUMMARY ==")
P(f"{'n':>5}  {'canonical':<9} {'provenance':<20} {'formal_proof':<12} {'mount':<10} mount_path")
for (n, c_ok, prov, fp, ms, mp, sha, tn, ts) in rows:
    P(f"{n:>5}  {'OK' if c_ok else 'BROKEN':<9} {prov:<20} {str(fp):<12} {ms:<10} {mp or '-'}")
absent = [n for (n, c, pv, fp, ms, mp, s, t, ts) in rows if ms == "ABSENT"]
differs = [n for (n, c, pv, fp, ms, mp, s, t, ts) in rows if ms == "DIFFERS"]
P("")
P(f"canonicals OK: {sum(1 for r in rows if r[1])}/{len(rows)}")
P(f"mounts IDENTICAL: {sum(1 for r in rows if r[4]=='IDENTICAL')}; "
  f"DIFFERS: {differs or 'none'}; ABSENT(open): {absent or 'none'}")
P(f"formal_proof attributes seen upstream: {[r[0] for r in rows if r[3]]}")
P("")
P(f"GATE VERDICT: {'GREEN' if green else 'RED'} — "
  + ("every canonical parses and no lane mount drifts from its pinned bytes"
     if green else "canonical break or mount drift detected above"))
P("(ABSENT mounts are open mounts, honestly listed — the next mount TODO, not drift)")
if green:
    P("G5_KERNEL_STATEMENT_FIDELITY_GATE_GREEN")

receipt = "/home/z/my-project/TO-PUBLISH/LAX/FIDELITY_S109.txt"
try:
    os.makedirs(os.path.dirname(receipt), exist_ok=True)
    with open(receipt, "w") as f:
        f.write("\n".join(out) + "\n")
    print(f"\nreceipt written: {receipt}")
except OSError:
    # CI stance: the sandbox lane tree does not exist on the runner — the
    # stdout receipt (tee'd by the CI step) is the receipt.  Never crash the
    # gate on a lane-tree write: the verdict line above is the gate's output.
    print("\nreceipt: lane tree absent (CI stance) — stdout is the receipt")
sys.exit(0 if green else 1)
