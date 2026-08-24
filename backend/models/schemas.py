from typing import List, Optional

from pydantic import BaseModel, Field


class PlannedCommand(BaseModel):
    command: str
    risk: str = Field(pattern="^(safe|moderate|dangerous)$")
    reason: str


class Plan(BaseModel):
    intent: str
    explanation: str
    commands: List[PlannedCommand]
    requires_confirmation: bool


class ChatRequest(BaseModel):
    request: str = Field(min_length=1, max_length=2000)
    working_directory: Optional[str] = None


class ExecuteRequest(BaseModel):
    command: str = Field(min_length=1, max_length=1000)
    confirmed: bool = False


class CommandResult(BaseModel):
    command: str
    risk: str
    status: str
    output: str
    error: Optional[str] = None
    duration_ms: int