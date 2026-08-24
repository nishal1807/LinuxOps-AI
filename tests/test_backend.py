from fastapi.testclient import TestClient

from backend.main import app
from backend.linux.executor import execute_command
from backend.linux.safety import classify_command, validate_command


client = TestClient(app)


def test_safety_classification():
    assert classify_command("df -h") == "safe"
    assert classify_command("sudo systemctl restart sshd") == "moderate"
    assert classify_command("rm -rf /") == "dangerous"


def test_confirmation_and_shell_chaining_are_blocked():
    assert validate_command("sudo systemctl restart sshd")
    assert validate_command("df -h && whoami")


def test_safe_command_executes_without_shell():
    result = execute_command("pwd")
    assert result.status == "success"
    assert result.output


def test_api_endpoints():
    assert client.get("/api/health").json()["status"] == "ok"
    assert "hostname" in client.get("/api/system").json()
    response = client.post("/api/chat", json={"request": "is ssh running?"})
    assert response.status_code == 200
    assert response.json()["intent"] == "service_status"