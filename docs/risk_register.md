# 9. Risk register
Qualitative level from probability and impact (H, M, L). Cost = impact hours × 3,000 KZT (a nominal rate assumed for planning, not a salary) plus cash. Expected value (EV) = probability × cost.

| ID | Risk | P | Level | Cost, KZT | EV, KZT | Own. | Response |
|---|---|---|---|---|---|---|---|
| R01 | Local model accuracy below 70% | 0.40 | H | 60,000 (20 h) | 24,000 | R | Spike in S1; compare models; narrow question types |
| R02 | Hardware too weak or answers too slow | 0.30 | H | 174,000 (8 h + 150,000 rent or RAM) | 52,200 | R | Measure in S1; smaller quantisation; llama.cpp |
| R03 | Text in cells steers the model to a wrong answer | 0.50 | H | 30,000 (10 h) | 15,000 | R | Data block, short samples, show code, injection tests |
| R04 | Sandbox escape or wrong container settings | 0.10 | H | 90,000 (30 h) | 9,000 | R | Container tests on each change; patch Docker; localhost only |
| R05 | Messy layout breaks header detection | 0.60 | M | 36,000 (12 h) | 21,600 | D | Test file per case; let the user correct the header row |
| R06 | A member is unavailable, for example exams or illness | 0.35 | H | 75,000 (25 h) | 26,250 | B | Weekly sync, cross-review, buffer |
| R07 | Scope grows | 0.30 | M | 60,000 (20 h) | 18,000 | B | Fixed drop order; changes need both to agree |
| R08 | Weak user evidence, usability not confirmed | 0.40 | M | 18,000 (6 h) | 7,200 | D | Book 2 outside testers by week 7 |
| R09 | Loss or failure of a development laptop | 0.05 | M | 224,000 (8 h + 200,000 replacement) | 11,200 | B | Push daily; documented setup |
| R10 | Real personal data gets into the repository or tests (legal) | 0.10 | H | 48,000 (16 h; fines not estimated) | 4,800 | D | Synthetic data only; review before merge |
| R11 | Unplanned paid service, e.g. reference cloud model | 0.20 | L | 15,000 cash | 3,000 | B | Optional item; spending cap 15,000 KZT |
| R12 | A library or model update breaks results | 0.25 | L | 18,000 (6 h) | 4,500 | R | Pin versions; record model digest |

**Financial view.** Software is free; planned cash cost is 0 KZT. Notional labour is 603,000 KZT (201 h). Total risk EV is 196,750 KZT: 58,000 KZT in cash (R02, R09, R11) and about 46 h of work. The 46 h exceed the 39 h buffer, so if risks occur, cleaning (T13, 10 h) is dropped first, which raises the buffer to 49 h.

## Update for MTR, 27 December 2026 (proposed)
- R01 unchanged (P 0.40): the spike scored 10/10, but only 10 easy questions on 6 rows.
- R02 P 0.30 -> 0.20: median code answer 4.1 s in the spike; large files not yet measured. EV 34,800 KZT.
- R13 new (occurred once): the model invents data instead of using the file. P 0.30, cost 30,000 KZT (10 h), EV 9,000 KZT, owner Rassul. Response: prompt and policy fix, verifier (FR-08).
- Total EV: 188,350 KZT (was 196,750).
