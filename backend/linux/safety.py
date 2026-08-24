import re
import shlex
from typing import List


SAFE_COMMANDS = {
    "pwd", "ls", "whoami", "uname", "df", "free", "uptime", "hostname",
    "ip", "ps", "find", "grep", "du", "cat", "systemctl", "journalctl",
}
DANGEROUS_PATTERNS = [
    r"\brm\s+(-[a-zA-Z]*r|--recursive)", r"\bmkfs(?:\.[\w-]+)?\b",
    r"\bdd\s+", r"\b(?:fdisk|parted)\s+", r"\b(?:shutdown|reboot|poweroff)\b",
    r"\biptables\s+", r":\(\)\s*\{", r"(?:>|>>|;)\s*/dev/",
]


def _first_program(command: str) -> str:
    try:
        tokens = shlex.split(command)
    except ValueError:
        return ""
    if tokens and tokens[0] == "sudo":
        tokens = tokens[1:]
    return tokens[0] if tokens else ""


def classify_command(command: str) -> str:
    if not command.strip():
        return "dangerous"
    if any(re.search(pattern, command, re.IGNORECASE) for pattern in DANGEROUS_PATTERNS):
        return "dangerous"
    program = _first_program(command)
    if program not in SAFE_COMMANDS:
        return "moderate"
    if program in {"systemctl", "journalctl"} and any(
        word in command for word in (" restart ", " stop ", " start ", " enable ", " disable ")
    ):
        return "moderate"
    return "safe"


def validate_command(command: str, confirmed: bool = False) -> List[str]:
    errors = []
    try:
        shlex.split(command)
    except ValueError as exc:
        errors.append("The command has invalid quoting: %s" % exc)
        return errors
    risk = classify_command(command)
    if risk == "dangerous":
        errors.append("This command is classified as dangerous and cannot be executed by the assistant.")
    elif risk == "moderate" and not confirmed:
        errors.append("Confirmation is required before running this command.")
    if any(operator in command for operator in ("&&", "||", ";", "|", "$(", "`")):
        errors.append("Shell chaining and substitutions are not allowed.")
    return errors