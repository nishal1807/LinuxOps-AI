import subprocess
import time
from typing import Optional

from backend.config import settings
from backend.linux.safety import classify_command, validate_command
from backend.models.schemas import CommandResult


def execute_command(command: str, confirmed: bool = False, cwd: Optional[str] = None) -> CommandResult:
    started = time.monotonic()
    risk = classify_command(command)
    errors = validate_command(command, confirmed)
    if errors:
        return CommandResult(command=command, risk=risk, status="blocked", output="",
                             error=" ".join(errors), duration_ms=0)
    try:
        completed = subprocess.run(
            __import__("shlex").split(command), capture_output=True, text=True,
            timeout=settings.command_timeout, cwd=cwd, check=False,
        )
        duration = int((time.monotonic() - started) * 1000)
        return CommandResult(command=command, risk=risk,
                             status="success" if completed.returncode == 0 else "failed",
                             output=completed.stdout.strip(), error=completed.stderr.strip() or None,
                             duration_ms=duration)
    except subprocess.TimeoutExpired:
        return CommandResult(command=command, risk=risk, status="timeout", output="",
                             error="The command exceeded the configured timeout.", duration_ms=settings.command_timeout * 1000)
    except (OSError, ValueError) as exc:
        return CommandResult(command=command, risk=risk, status="failed", output="",
                             error=str(exc), duration_ms=int((time.monotonic() - started) * 1000))