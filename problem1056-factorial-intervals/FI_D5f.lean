import FI_Base
/-! k=12 data F (p=778699, S099 — THE k=12 WITNESS): block 6,
[473720, 476285] — 2566 terms (the §7-freeze one-block-per-process isolation). -/
set_option maxHeartbeats 2000000 in
theorem fi_k12_b6 : prodmod 778699 473720 476285 = 1 := by decide
#eval "FI_D5f_GREEN"
