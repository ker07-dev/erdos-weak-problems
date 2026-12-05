import FI_Base
/-! k=12 data D (p=778699, S099 — THE k=12 WITNESS): block 4,
[240820, 382404] — 141585 terms (the §7-freeze one-block-per-process isolation). -/
set_option maxHeartbeats 2000000 in
theorem fi_k12_b4 : prodmod 778699 240820 382404 = 1 := by decide
#eval "FI_D5d_GREEN"
