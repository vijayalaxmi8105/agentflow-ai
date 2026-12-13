from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.workflows.graph import run_workflow

router = APIRouter(prefix="/api", tags=["workflow"])


class RunRequest(BaseModel):
    task: str


class RunResponse(BaseModel):
    plan: list[str]
    report: str
    review: str
    logs: list[str]


@router.post("/run", response_model=RunResponse)
def run(req: RunRequest):
    try:
        state = run_workflow(req.task)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Workflow error: {e}")
    return RunResponse(
        plan=state.get("plan", []),
        report=state.get("report", ""),
        review=state.get("review", ""),
        logs=state.get("logs", []),
    )