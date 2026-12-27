"""Ask one question.  python scripts/demo.py examples/sales.csv "Total amount by region?"
Needs Docker (image built) and a running Ollama with the model in LLM_MODEL.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from assistant.pipeline import ask  # noqa: E402

answer = ask(sys.argv[2], sys.argv[1])
print(f"status: {answer.status} (attempts: {answer.attempts})\n\n{answer.code}\n")
print(answer.result if answer.status == "ok" else answer.error)
