from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.llm import ask_llm

router = APIRouter(prefix="/api", tags=["chat"])


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    try:
        return ChatResponse(reply=ask_llm(req.message))
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"LLM error: {e}")