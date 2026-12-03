import FI_Base
/-! k=13 data k (p=2374649, T5/ROUND-012 — THE k=13 WITNESS): block 11,
[1529072, 1584715] — 55644 terms (the §7-freeze one-block-per-process isolation). -/
theorem fi_k13_b11 : prodmod 2374649 1529072 1584715 = 1 := by decide
#eval "FI_D6k_GREEN"
