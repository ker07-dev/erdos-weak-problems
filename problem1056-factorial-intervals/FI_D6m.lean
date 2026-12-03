import FI_Base
/-! k=13 data m (p=2374649, T5/ROUND-012 — THE k=13 WITNESS): block 13,
[1684870, 2374648] — 689779 terms (the §7-freeze one-block-per-process isolation). -/
theorem fi_k13_b13 : prodmod 2374649 1684870 2374648 = 1 := by decide
#eval "FI_D6m_GREEN"
