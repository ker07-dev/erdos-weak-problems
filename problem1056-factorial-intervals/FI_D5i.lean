import FI_Base
/-! k=12 data I (p=778699, S099 — THE k=12 WITNESS): block 9,
[486834, 565418] — 78585 terms (the §7-freeze one-block-per-process isolation). -/
set_option maxHeartbeats 2000000 in
theorem fi_k12_b9 : prodmod 778699 486834 565418 = 1 := by decide
#eval "FI_D5i_GREEN"
