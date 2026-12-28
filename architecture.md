# 3. Architecture and diagrams
Style: a modular monolith (one API process with separate modules) plus short-lived sandbox containers. Context and component views answer the organisation's and team's concerns; sequence and state views show correctness and safety; deployment and ER views show locality and access.

## 3.1 System context
![context](../diagrams/png/context.png)
**Purpose:** show the boundary. **Elements:** two human roles, the system, Ollama, local storage, and external services that receive nothing. **Alternative:** a cloud model API, rejected by NFR-01. **Implementation:** the only model endpoint is `OLLAMA_HOST` on localhost.

## 3.2 Use cases
![use_case](../diagrams/png/use_case.png)
**Purpose:** scope of user-visible functions. **Elements:** User and Administrator; formula, cleaning, merge and delete extend the core flow. **Alternative:** one role for everything, rejected because the log must not be editable by users. **Implementation:** roles in the USER table; endpoints in docs/api_examples.md.

## 3.3 Components (draft)
![component](../diagrams/png/component.png)
**Purpose:** responsibilities and interfaces. **Elements:** the query pipeline is the only caller of the model and the sandbox. **Alternative:** microservices, rejected as needless for one machine and two developers. **Implementation:** built in the PoC: `tables.py`, `llm.py`, `policy.py`, `sandbox.py`, `pipeline.py`, `sandbox/worker.py`. Planned: API, auth, log, UI, verifier.

## 3.4 Deployment
![deployment](../diagrams/png/deployment.png)
**Purpose:** where processes and data live. **Elements:** one host; the container receives a single file read-only. **Alternative:** a shared GPU server, possible later with the same design. **Implementation:** flags in `sandbox.command()`. The API can control Docker, which is equivalent to root on the host, so the API binds to localhost and model code never reaches the Docker socket.

## 3.5 Sequence: asking a question
![sequence](../diagrams/png/sequence.png)
**Purpose:** order of checks. **Elements:** access check before any processing; the model sees the question, schema and 3 sample rows; at most one retry. **Alternative:** an open-ended agent loop, rejected for unpredictable time and behaviour. **Implementation:** `pipeline.ask()`; the access check, log and verifier are planned.

## 3.6 Domain classes
![class](../diagrams/png/class.png)
**Purpose:** shared vocabulary. **Elements:** a question has one or two attempts and at most one answer. **Alternative:** treating a file as one table, rejected because workbooks have several sheets. **Implementation:** `Answer` in `pipeline.py`; sheets are DataFrames in `tables.py`.

## 3.7 Data model (ER)
![er](../diagrams/png/er.png)
**Purpose:** ownership and audit. **Elements:** every file has one owner; a log entry survives file deletion (`deleted_at`). Only token hashes are stored. **Alternative:** JSON log files, rejected because they are hard to query. **Implementation:** SQLite, sprints 1 and 2.

## 3.8 Query states
![state](../diagrams/png/state.png)
**Purpose:** every question ends in one logged outcome. **Elements:** Answered, Warned, Blocked, Failed. **Alternative:** returning raw exceptions, rejected (FR-04). **Implementation:** `Answer.status`; the two verifier states are planned.

Editable sources: diagrams/*.mmd. Decisions: docs/adr/.
