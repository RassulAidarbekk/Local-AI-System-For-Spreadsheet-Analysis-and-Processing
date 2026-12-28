# Build from the repository root:  docker build -f sandbox/Dockerfile -t spreadsheet-sandbox .
FROM python:3.12-slim
RUN pip install --no-cache-dir pandas==2.2.3 numpy==2.1.3 openpyxl==3.1.5
COPY src/assistant/tables.py sandbox/worker.py /opt/
USER 65534:65534
