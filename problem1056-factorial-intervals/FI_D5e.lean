import FI_Base
/-! k=12 data E (p=778699, S099 — THE k=12 WITNESS): block 5,
[382405, 473719] — 91315 terms (the §7-freeze one-block-per-process isolation). -/
set_option maxHeartbeats 2000000 in
theorem fi_k12_b5 : prodmod 778699 382405 473719 = 1 := by decide
#eval "FI_D5e_GREEN"
