from typing import Optional

from backend.models.schemas import Plan, PlannedCommand


def create_plan(request: str, working_directory: Optional[str] = None) -> Plan:
    text = request.lower()
    directory = working_directory or "."
    if "slow" in text or "diagnos" in text:
        commands = [
            PlannedCommand(command="uptime", risk="safe", reason="Checks system load."),
            PlannedCommand(command="free -h", risk="safe", reason="Checks available memory."),
            PlannedCommand(command="df -h", risk="safe", reason="Checks filesystem usage."),
            PlannedCommand(command="ps aux --sort=-%cpu", risk="safe", reason="Finds CPU-heavy processes."),
        ]
        return Plan(intent="system_diagnostics", explanation="I will inspect load, memory, disk usage, and CPU-heavy processes.", commands=commands, requires_confirmation=False)
    if "disk" in text or "space" in text:
        commands = [PlannedCommand(command="df -h", risk="safe", reason="Shows filesystem capacity and free space."),
                PlannedCommand(command="du -sh %s/*" % directory, risk="safe", reason="Summarizes directory sizes.")]
        return Plan(intent="disk_usage", explanation="I will inspect filesystem usage and the largest directories.", commands=commands, requires_confirmation=True)
    if "ssh" in text and any(word in text for word in ("restart", "start", "stop")):
        return Plan(intent="restart_service", explanation="Restarting SSH may temporarily interrupt active connections.", commands=[PlannedCommand(command="sudo systemctl restart sshd", risk="moderate", reason="Restarts the SSH server.")], requires_confirmation=True)
    if "ssh" in text:
        return Plan(intent="service_status", explanation="I will check whether the SSH service is active.", commands=[PlannedCommand(command="systemctl is-active sshd", risk="safe", reason="Checks SSH service state.")], requires_confirmation=False)
    if "python" in text and ("file" in text or "find" in text):
        return Plan(intent="file_search", explanation="I will find Python files in the selected directory.", commands=[PlannedCommand(command="find %s -type f -name '*.py'" % directory, risk="safe", reason="Searches for Python files.")], requires_confirmation=False)
    return Plan(intent="general_linux_query", explanation="I need a more specific operation, but I can safely inspect the current directory.", commands=[PlannedCommand(command="pwd", risk="safe", reason="Shows the current directory.")], requires_confirmation=False)