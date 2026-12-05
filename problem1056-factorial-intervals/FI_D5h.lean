import FI_Base
/-! k=12 data H (p=778699, S099 — THE k=12 WITNESS): block 8,
[482828, 486833] — 4006 terms (the §7-freeze one-block-per-process isolation). -/
set_option maxHeartbeats 2000000 in
theorem fi_k12_b8 : prodmod 778699 482828 486833 = 1 := by decide
#eval "FI_D5h_GREEN"
