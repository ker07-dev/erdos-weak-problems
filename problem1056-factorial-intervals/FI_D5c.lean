import FI_Base
/-! k=12 data C (p=778699, S099 — THE k=12 WITNESS): block 3,
[163150, 240819] — 77670 terms (the §7-freeze one-block-per-process isolation). -/
set_option maxHeartbeats 2000000 in
theorem fi_k12_b3 : prodmod 778699 163150 240819 = 1 := by decide
#eval "FI_D5c_GREEN"
