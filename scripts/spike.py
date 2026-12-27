"""Model spike: code execution vs. table-in-prompt (Baseline 1) on examples/sales.csv.
python scripts/spike.py      (needs Docker image and Ollama; writes docs/spike_results.md)
Ten easy questions on a tiny file: a smoke test, NOT the evaluation.
"""
import os
import platform
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from assistant import llm  # noqa: E402
from assistant.pipeline import ask  # noqa: E402

CSV = ROOT / "examples" / "sales.csv"
CASES = [
    ("What is the total amount?", "1050"),
    ("How many orders are there?", "6"),
    ("Which region has the highest total amount?", "East"),
    ("What is the total amount for South?", "300"),
    ("What is the average amount?", "175"),
    ("How many orders are for Desk?", "3"),
    ("What is the largest amount?", "300"),
    ("How many orders have amount 0?", "1"),
    ("What is the total amount for North?", "250"),
    ("Which product has the highest total amount?", "Desk"),
]


def matches(expected, got):
    """Strict: the whole answer must be the expected value."""
    text = str(got).strip().strip(".\"'")
    if re.fullmatch(r"-?\d+(\.\d+)?", expected):
        try:
            return abs(float(text) - float(expected)) < 0.01
        except ValueError:
            return False
    return text.lower() == expected.lower()


def baseline(question):
    prompt = f"Table (CSV):\n{CSV.read_text()}\nQuestion: {question}\nReply with the value only."
    llm_system, llm.SYSTEM = llm.SYSTEM, "Answer questions about the table."
    try:
        return llm.ollama(prompt)
    finally:
        llm.SYSTEM = llm_system


def main():
    rows, score = [], [0, 0]
    for question, expected in CASES:
        start = time.time()
        answer = ask(question, CSV)
        seconds = time.time() - start
        got = answer.result if answer.status == "ok" else answer.status
        a, b = matches(expected, got), matches(expected, baseline(question))
        score[0] += a
        score[1] += b
        rows.append(f"| {question} | {expected} | {'yes' if a else 'no'} | {'yes' if b else 'no'} | {seconds:.1f} |")
    report = "\n".join([
        "# Model spike results",
        f"Model: {os.getenv('LLM_MODEL', 'qwen2.5-coder:7b')}. Machine: {platform.platform()}.",
        f"Code execution: {score[0]}/{len(CASES)}. Baseline 1: {score[1]}/{len(CASES)}.", "",
        "| Question | Expected | Code | Baseline | Seconds (code) |", "|---|---|---|---|---|", *rows, ""])
    (ROOT / "docs" / "spike_results.md").write_text(report)
    print(report)


if __name__ == "__main__":
    main()
