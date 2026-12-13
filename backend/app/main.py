from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.chat import router as chat_router
from app.api.run import router as run_router

app = FastAPI(title="AgentFlow AI", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)
app.include_router(run_router)


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "agentflow-backend"}