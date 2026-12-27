"""Question -> code -> policy check -> sandbox, with one retry."""
from dataclasses import dataclass

from . import llm, policy, sandbox
from .tables import describe, load_tables


@dataclass
class Answer:
    status: str  # ok | blocked | error | timeout | killed | unavailable
    code: str
    result: object = None
    error: str = ""
    attempts: int = 1


def ask(question, file_path, model=llm.ollama, run=sandbox.run, max_attempts=2):
    description = describe(load_tables(file_path))
    error, answer = None, None
    for attempt in range(1, max_attempts + 1):
        code = llm.extract_code(model(llm.build_prompt(question, description, error)))
        problems = policy.check(code)
        if problems:
            error = "; ".join(problems)
            answer = Answer("blocked", code, error=error, attempts=attempt)
            continue
        out = run(code, file_path)
        answer = Answer(out.status, code, out.result, out.error, attempt)
        if out.status != "error":
            break
        error = out.error
    return answer
