import FI_Base
/-! k=12 data G (p=778699, S099 — THE k=12 WITNESS): block 7,
[476286, 482827] — 6542 terms (the §7-freeze one-block-per-process isolation). -/
set_option maxHeartbeats 2000000 in
theorem fi_k12_b7 : prodmod 778699 476286 482827 = 1 := by decide
#eval "FI_D5g_GREEN"
