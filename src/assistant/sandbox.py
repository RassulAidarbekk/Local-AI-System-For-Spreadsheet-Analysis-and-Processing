"""Run code in a throw-away Docker container. The container is the security boundary."""
import json
import os
import subprocess
import uuid
from dataclasses import dataclass
from pathlib import Path

IMAGE = os.getenv("SANDBOX_IMAGE", "spreadsheet-sandbox")


@dataclass
class Outcome:
    status: str  # ok | error | timeout | killed | unavailable
    result: object = None
    error: str = ""


def command(name, file_path, memory_mb=512):
    src = Path(file_path).resolve()
    if "," in str(src):
        raise ValueError("Commas are not allowed in the file path")
    return [
        "docker", "run", "--rm", "-i", "--name", name,
        "--network", "none",
        "--memory", f"{memory_mb}m", "--memory-swap", f"{memory_mb}m",
        "--cpus", "1", "--pids-limit", "64",
        "--read-only", "--tmpfs", "/tmp:size=16m",
        "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
        "--user", "65534:65534", "--log-driver", "none",
        "--mount", f"type=bind,source={src},target=/data/input{src.suffix.lower()},readonly",
        IMAGE, "python3", "-B", "/opt/worker.py",
    ]


def run(code, file_path, timeout=20, memory_mb=512):
    """The uploaded file must be readable by uid 65534 (mode 0644)."""
    name = f"sbx-{uuid.uuid4().hex[:12]}"
    job = json.dumps({"code": code, "path": f"/data/input{Path(file_path).suffix.lower()}"})
    try:
        proc = subprocess.run(command(name, file_path, memory_mb), input=job,
                              capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        subprocess.run(["docker", "kill", name], capture_output=True)
        return Outcome("timeout", error=f"stopped after {timeout} s")
    except FileNotFoundError:
        return Outcome("unavailable", error="docker is not installed")
    if proc.returncode == 137:
        return Outcome("killed", error="killed, memory limit exceeded")
    if proc.returncode != 0:
        return Outcome("unavailable", error=proc.stderr.strip()[:500])
    try:
        reply = json.loads(proc.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return Outcome("error", error="no readable reply from the sandbox")
    if reply.get("ok"):
        return Outcome("ok", result=reply.get("result"))
    return Outcome("error", error=reply.get("error", "unknown error"))
