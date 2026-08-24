from fastapi import APIRouter, HTTPException

from backend.ai.agent import create_plan
from backend.linux.diagnostics import system_info
from backend.linux.executor import execute_command
from backend.models.schemas import ChatRequest, ExecuteRequest

router = APIRouter()


@router.get("/health")
def health():
    return {"status": "ok", "service": "linux-ops-assistant"}


@router.get("/system")
def system():
    return system_info()


@router.post("/chat")
def chat(request: ChatRequest):
    return create_plan(request.request, request.working_directory)


@router.post("/execute")
def execute(request: ExecuteRequest):
    result = execute_command(request.command, request.confirmed)
    if result.status == "blocked" and not result.error:
        raise HTTPException(status_code=400, detail="Command was blocked")
    return result