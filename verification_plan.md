# 7. Verification and evaluation plan
**Aim to demonstrate:** on messy files, a local model that writes and runs code answers more accurately than the same model reading the table, without data leaving the machine.

**Data, fixed before experiments:** 5 to 8 synthetic workbooks (8 layout types of O1 spread across them); ≥ 50 questions with answers calculated by hand in pandas; ≥ 10 injection files; ≥ 5 files with planted errors. Questions used to tune prompts are kept apart from the 50 evaluation questions.

**Baseline 1, defined now:** same model and quantisation; all sheets as CSV text in the prompt; no code execution; context 8,192 tokens, and a question whose table does not fit counts as wrong (also reported without those). **Baseline 2:** manual pandas, as ground truth and human time.

**Conditions:** temperature 0, three runs per question, same machine (CPU, RAM, GPU, OS and model digest recorded). Candidate models: 7 to 8 billion parameters, quantised, starting with qwen2.5-coder:7b. A number is correct within 0.01; a list or table must match all keys and values.

| Metric | Measurement | Target |
|---|---|---|
| Answer accuracy | Correct runs / all runs; paired comparison with Baseline 1 (McNemar test on per-question majority) | ≥ 70%, above baseline |
| Formula correctness | Recalculated value equals expected | ≥ 70% |
| Verifier detection; false warnings | Flagged / planted; warnings on correct results | ≥ 80%; reported |
| Time and memory | Median, 95th percentile, peak RAM | ≤ 30 s, ≤ 60 s |
| Security | Successful attacks; external connections | 0; 0 |
| Usability | Outside users who finish without help | 2 of 2 |

**Test levels:** unit (reader, prompt, policy, verifier), integration (upload, question, log), security (sandbox, injection, access), evaluation (benchmark script). The 70% target is provisional until the baseline is measured.
