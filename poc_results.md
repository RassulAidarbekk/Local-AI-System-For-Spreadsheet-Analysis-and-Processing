# 5. Proof of concept
**Riskiest assumption tested:** code written by a model can be run on a user's file with the network, time, memory and file limits of NFR-02 enforced. The PoC loads a workbook, sends only a sample to the model, checks the code, runs it in a hardened container, and retries once. Run: `docker build -f sandbox/Dockerfile -t spreadsheet-sandbox .`, `pip install -r requirements.txt`, `pytest`.

**Results, 27 December 2026.** In the AI tool's environment 27 of 27 tests passed, with a locally built substitute image. Rassul Aidarbek then built the image from the Dockerfile on Windows (Docker Desktop 4.103.0, Python 3.12.10) and **27 of 27 tests passed**. After the fix described below, 28 of 28 passed in the AI tool's environment; he then applied the fix and **28 of 28 passed** on the same machine.

| Tested | Observed |
|---|---|
| Correct result on a workbook with a title above the header | Expected sum returned; original file hash unchanged |
| Network connection from inside the container | Failed: network unreachable |
| Endless loop; allocation of 2 GB with a 256 MB limit | Stopped by timeout; stopped by the memory limit |
| Writing to the input or the image; reading another host file; user id | Refused; file not found; unprivileged uid 65534 |
| 12 dangerous or invalid code samples | All rejected before execution |
| Retry after an execution error; blocked code; cell text closing the data block | Behaved as designed (scripted model) |

**First run with a real model** (gemma4:e4b through Ollama, on GPU, examples/sales.csv, question "Total amount by region?"). The first attempt exceeded the 120 s limit. A later run reported status ok on the second attempt but **the answer was wrong**: the code rebuilt the table by typing in the 3 sample rows and summed only those (East 300 instead of 500; South 120 instead of 300). The sandbox worked as designed, but it cannot tell a wrong calculation from a right one. **Fix:** the prompt now says the variables hold the full data and only 3 rows are shown, and the policy check blocks code that replaces `df` or `sheets`. This catches only the obvious form, so the verifier (FR-08) and a comparison on known answers remain necessary. **Confirmed:** a rerun of the same question gave the correct totals (East 500, South 300, North 250) on the first attempt.

**Model spike** (`scripts/spike.py`, gemma4:e4b, Windows 11, 10 questions on the 6-row sample file, one run): **code execution 10 of 10, Baseline 1 (table in the prompt) 6 of 10**; median time with code 4.1 s, longest 8.8 s. Baseline failures included the total, the average and both "highest total" questions.

**Speed observation.** One separate greeting through `ollama run` took 85 s: loading 28 s, reading a 17-token prompt 54 s, generation at 63 tokens per second. It is a single measurement, possibly a warm-up effect, and is not a benchmark (risk R02).

**Limits of this evidence.** The automated tests use a scripted model. The spike is a smoke test with easy questions on a tiny clean file and a simpler baseline setup than Section 7, so **it does not show that the accuracy target (NFR-04) is met**. The candidate model used here, gemma4:e4b, is smaller than the 7 to 8 billion range planned in Section 7. The static check can be bypassed and is not relied on for security.
