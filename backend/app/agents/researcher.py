from app.services.llm import ask_llm
from app.workflows.state import AgentState

SYSTEM = (
    "You are a Researcher agent. Using the task and the plan, gather the key "
    "facts needed. Be concrete and organized. If you are not sure about a "
    "fact, say 'unverified' instead of inventing details. "
    "Do not make up numbers, funding amounts or names."
)


def researcher_agent(state: AgentState) -> dict:
    plan_text = "\n".join(f"{i}. {step}" for i, step in enumerate(state["plan"], 1))
    prompt = f"Task: {state['task']}\n\nPlan:\n{plan_text}\n\nWrite your research findings."
    research = ask_llm(prompt, system=SYSTEM)
    logs = state.get("logs", []) + ["Researcher: findings collected"]
    return {"research": research, "logs": logs}