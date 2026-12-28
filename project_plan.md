# 8. Project plan
Assumption to confirm: course week 3 starts on 28 December 2026, so week 10 ends on 21 February 2027. Capacity: 2 students × 15 h × 8 weeks = 240 h. Estimates are three-point, E = (O + 4M + P) / 6, in hours. R = Rassul, D = Damir, B = both (split equally).

| Task | Work | Requirements | Who | Sprint | O/M/P | E | After |
|---|---|---|---|---|---|---|---|
| T01 | Review PA2, rerun PoC, run model spike | FR-05, NFR-02 | B | S1 | 4/6/10 | 6.3 | - |
| T02 | API skeleton, token login, per-user files, delete | FR-01, FR-11, FR-14 | R | S1 | 9/13/19 | 13.3 | - |
| T03 | Excel reader: headers, merged cells, types, preview | FR-02, FR-03 | D | S1 | 12/18/28 | 18.7 | - |
| T04 | Harden sandbox: output cap, pinned image, cleanup | NFR-02 | R | S1 | 5/8/14 | 8.5 | T01 |
| T05 | Test workbooks and 50 questions with answers | NFR-04 | D | S2 | 10/16/24 | 16.3 | T03 |
| T06 | Prompt, Ollama, retry, answer with code | FR-04, FR-05, FR-06 | R | S2 | 8/12/20 | 12.7 | T03, T04 |
| T07 | Benchmark script, Baseline 1, model choice | NFR-04, NFR-05 | D | S2 | 8/12/18 | 12.3 | T05, T06 |
| T08 | Streamlit interface with AI label | NFR-10, NFR-12 | D | S3 | 10/15/22 | 15.3 | T02 |
| T09 | Activity log and copy-only output | FR-10, FR-12 | R | S2 | 6/8/12 | 8.3 | T02 |
| T10 | Verifier (second calculation) | FR-08 | R | S3 | 10/16/26 | 16.7 | T06 |
| T11 | Formula generation, LibreOffice check | FR-07 | R | S3 | 6/10/18 | 10.7 | T10 |
| T12 | Merge two tables by key | FR-13 | D | S4 | 5/8/12 | 8.2 | T03 |
| T13 | Cleaning suggestions and cleaned copy | FR-09 | D | S3 | 6/10/16 | 10.3 | T03 |
| T14 | Security tests: injection, network capture | NFR-01, NFR-03 | R | S4 | 6/10/16 | 10.3 | T06 |
| T15 | Full evaluation and usability check | NFR-04, NFR-05, NFR-10 | D | S4 | 8/12/18 | 12.3 | T07, T08 |
| T16 | Setup guide, API docs, clean-machine check | NFR-06 to NFR-09 | R | S4 | 4/6/10 | 6.3 | T09 |
| T17 | Evaluation report, final documents, defence | all | B | S4 | 10/14/20 | 14.3 | T14, T15 |

| Sprint | Weeks and dates | Milestone (exit condition) | Load R / D (h) |
|---|---|---|---|
| S1 | 3–4: 28 Dec – 10 Jan | M1: PA2 tag; skeleton and Excel reader work | 25 / 22 |
| S2 | 5–6: 11 – 24 Jan | M2: MVP end to end through the API; baseline measured | 21 / 29 |
| S3 | 7–8: 25 Jan – 7 Feb | M3: verifier, formula, cleaning, interface | 27 / 26 |
| S4 | 9–10: 8 – 21 Feb | M4: merge, security tests, evaluation, final report | 24 / 28 |

**Total 201 h, buffer 39 h (16%).** Critical chain: T03 → T06 → T07 → T15 → T17. External dependencies: hardware able to run a 7 to 8B model, model weights through Ollama, Docker, supervisor meetings every second Saturday.
