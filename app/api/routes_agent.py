import traceback
from typing import Any, Dict, Optional

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.orchestrator.agent_runner import AgentRunner

router = APIRouter(prefix="/api/agent", tags=["Agent"])
runner = AgentRunner()


class AnalyzeRequest(BaseModel):
    user_prompt: str = ""
    answers: Optional[Dict[str, Any]] = None


@router.get("/schema")
def get_schema():
    try:
        return {
            "status": True,
            "fields": runner.get_form_schema()
        }
    except Exception as ex:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(ex))


@router.post("/generate")
def generate_draft(request: AnalyzeRequest):
    try:
        result = runner.analyze(
            user_prompt=request.user_prompt,
            answers=request.answers or {}
        )
        return result
    except Exception as ex:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(ex))