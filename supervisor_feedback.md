Supervisor Feedback

Supervisor: Abzal Kyzyrkanov
Meeting date: 17.10.2026

1. What the supervisor said
He advised us to use Ollama to run the language model locally.
He asked whether we have a computer or laptop strong enough to run a local model. We answered yes.
He said it would be better to focus only, or at least mostly, on Excel, and to use something like Python for the work.
He also said that we are free to choose any tools we want. This was advice, not a requirement.

2. What we decided
We lean towards the supervisor's advice, because it fits our plan and our scope.
Ollama stays as the model runtime. See docs/technology_comparison.md.
The project stays focused on Excel files (xlsx and CSV), and the main language is Python, with openpyxl and pandas. See docs/proposal.md.
Our computers are strong enough for a local model, as we told the supervisor. We will still write the exact hardware in the test report.

3. Follow up
We will show the first working backend and Excel module at the next supervisor meeting.

4. How the advice was addressed by PA2
Ollama: docs/adr/ADR-001.md and src/assistant/llm.py. Focus on Excel and Python: requirements and proof of concept. Hardware: to be measured in task T01 (risk R02).
PA2 feedback: none received yet. To agree: the MVP and the list of applicable national requirements.
