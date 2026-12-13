import json
import re

from app.services.llm import ask_llm
from app.workflows.state import AgentState

SYSTEM = (
    "You are a Planner agent. Break the user's task into 3 to 5 clear, ordered "
    "subtasks that a researcher, analyst and writer can carry out. "
    "Respond with ONLY a JSON array of strings. No explanation, no markdown."
)


def _parse_plan(text: str) -> list[str]:
    match = re.search(r"\[.*\]", text, re.DOTALL)
    if match:
        try:
            return [str(item) for item in json.loads(match.group(0))]
        except json.JSONDecodeError:
            pass
    # Fallback: treat each non-empty line as a subtask
    lines = [line.strip("-*0123456789. ").strip() for line in text.splitlines()]
    return [line for line in lines if line]


def planner_agent(state: AgentState) -> dict:
    raw = ask_llm(state["task"], system=SYSTEM)
    plan = _parse_plan(raw)
    logs = state.get("logs", []) + [f"Planner: created {len(plan)} subtasks"]
    return {"plan": plan, "logs": logs}