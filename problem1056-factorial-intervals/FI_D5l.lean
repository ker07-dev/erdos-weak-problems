import FI_Base
/-! k=12 data L (p=778699, S099 — THE k=12 WITNESS): block 12,
[624738, 730034] — 105297 terms (the §7-freeze one-block-per-process isolation). -/
set_option maxHeartbeats 2000000 in
theorem fi_k12_b12 : prodmod 778699 624738 730034 = 1 := by decide
#eval "FI_D5l_GREEN"
