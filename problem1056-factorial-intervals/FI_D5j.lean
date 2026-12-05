import FI_Base
/-! k=12 data J (p=778699, S099 — THE k=12 WITNESS): block 10,
[565419, 592882] — 27464 terms (the §7-freeze one-block-per-process isolation). -/
set_option maxHeartbeats 2000000 in
theorem fi_k12_b10 : prodmod 778699 565419 592882 = 1 := by decide
#eval "FI_D5j_GREEN"
