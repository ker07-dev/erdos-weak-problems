import FI_Base
/-! k=13 data f (p=2374649, T5/ROUND-012 — THE k=13 WITNESS): block 6,
[946502, 950026] — 3525 terms (the §7-freeze one-block-per-process isolation). -/
theorem fi_k13_b6 : prodmod 2374649 946502 950026 = 1 := by decide
#eval "FI_D6f_GREEN"
