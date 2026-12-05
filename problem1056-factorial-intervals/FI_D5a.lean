import FI_Base
/-! k=12 data A (p=778699, S099 — THE k=12 WITNESS): block 1,
[9081, 137131] — 128051 terms (the §7-freeze one-block-per-process isolation). -/
set_option maxHeartbeats 2000000 in
theorem fi_k12_b1 : prodmod 778699 9081 137131 = 1 := by decide
#eval "FI_D5a_GREEN"
