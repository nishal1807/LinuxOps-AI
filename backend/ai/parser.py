import json
from typing import Any, Dict


def parse_plan(payload: str) -> Dict[str, Any]:
    """Parse provider JSON while keeping malformed responses out of the API."""
    value = json.loads(payload)
    if not isinstance(value, dict) or not isinstance(value.get("commands"), list):
        raise ValueError("AI response must contain a commands list")
    return value