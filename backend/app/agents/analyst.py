from app.services.llm import ask_llm
from app.workflows.state import AgentState

SYSTEM = (
    "You are an Analyst agent. Analyze ONLY the research provided. "
    "Compare the subjects, identify strengths, weaknesses, opportunities and "
    "risks, and draw clear insights. Do not introduce new facts that are not "
    "in the research. If the research marks something 'unverified', keep that "
    "caveat in your analysis."
)


def analyst_agent(state: AgentState) -> dict:
    prompt = (
        f"Task: {state['task']}\n\n"
        f"Research findings:\n{state['research']}\n\n"
        "Write your analysis."
    )
    analysis = ask_llm(prompt, system=SYSTEM)
    logs = state.get("logs", []) + ["Analyst: analysis completed"]
    return {"analysis": analysis, "logs": logs}