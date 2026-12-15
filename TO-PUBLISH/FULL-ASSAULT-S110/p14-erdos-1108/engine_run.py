#!/usr/bin/env python3
# =====================================================================
# engine_run.py — FULL ASSAULT S110 / E-14 (Erdős #1108) ENGINE-RUNNER
# Runs ONE battery .py unmodified: the source is read at runtime and a
# single line `__C__[0] += 1` is injected as the first statement of the
# check/ck function body — pure invocation counter, zero math/logic change.
# Full battery output is banked to receipts/engine_run_<name>.txt; an
# ENGINE-SUMMARY line is printed (checks / fails / exit / wall / verdict).
# Usage: python3 engine_run.py <battery.py>
# =====================================================================
import os, sys, io, time, contextlib

KEYS = ("VERDICT", "census ", "elapsed", "N=", "seed=", "random squares",
        "battery_p14:", "total-failures", "DOUBTER", "squares")

def run(path):
    path = os.path.abspath(path)
    src = open(path).read()
    sig = None
    for cand in ("def check(cond, tag):", "def ck(cond, tag):"):
        if cand + "\n" in src:
            sig = cand
            break
    if sig is None:
        print(f"ENGINE-SUMMARY name={os.path.basename(path)} ERROR=no-check-function")
        return 2
    src = src.replace(sig + "\n", sig + "\n    __C__[0] += 1\n", 1)
    g = {"__name__": "__battery__", "__C__": [0]}
    out, err = io.StringIO(), io.StringIO()
    t0 = time.time()
    exit_code = 0
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            exec(compile(src, path, "exec"), g)
    except SystemExit as e:
        exit_code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    wall = time.time() - t0
    fails = g.get("FAIL", g.get("fails", 0))
    checks = g["__C__"][0]
    text = out.getvalue() + (("\n--stderr--\n" + err.getvalue()) if err.getvalue() else "")
    base = os.path.dirname(path)
    recdir = os.path.join(base, "receipts")
    os.makedirs(recdir, exist_ok=True)
    rec = os.path.join(recdir, "engine_run_" + os.path.basename(path)[:-3] + ".txt")
    with open(rec, "w") as f:
        f.write(text)
    verdict = "PASS" if (fails == 0 and exit_code == 0) else f"FAIL(fails={fails},exit={exit_code})"
    print(f"ENGINE-SUMMARY name={os.path.basename(path)} checks={checks} fails={fails} "
          f"exit={exit_code} wall={wall:.1f}s verdict={verdict} receipt={os.path.basename(rec)}")
    for line in text.splitlines():
        if any(k in line for k in KEYS):
            print("  | " + line[:200])
    return 0 if verdict == "PASS" else 1

if __name__ == "__main__":
    sys.exit(run(sys.argv[1]))
