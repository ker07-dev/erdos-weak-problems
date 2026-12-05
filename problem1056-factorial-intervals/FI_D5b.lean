import FI_Base
/-! k=12 data B (p=778699, S099 — THE k=12 WITNESS): block 2,
[137132, 163149] — 26018 terms (the §7-freeze one-block-per-process isolation). -/
set_option maxHeartbeats 2000000 in
theorem fi_k12_b2 : prodmod 778699 137132 163149 = 1 := by decide
#eval "FI_D5b_GREEN"
