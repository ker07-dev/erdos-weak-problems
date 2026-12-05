import FI_Base
/-! k=12 data K (p=778699, S099 — THE k=12 WITNESS): block 11,
[592883, 624737] — 31855 terms (the §7-freeze one-block-per-process isolation). -/
set_option maxHeartbeats 2000000 in
theorem fi_k12_b11 : prodmod 778699 592883 624737 = 1 := by decide
#eval "FI_D5k_GREEN"
