from app.services.llm import ask_llm
from app.workflows.state import AgentState

SYSTEM = (
    "You are a Reviewer agent. Check the report against the original task and "
    "the research. Look for: claims not supported by the research, missing "
    "parts of the task, unclear writing, and 'unverified' caveats that were "
    "dropped. "
    "Your reply MUST start with exactly one of these two lines:\n"
    "VERDICT: APPROVED\n"
    "VERDICT: NEEDS_REVISION\n"
    "Then give 2 to 5 short bullet points of feedback."
)


def reviewer_agent(state: AgentState) -> dict:
    prompt = (
        f"Original task: {state['task']}\n\n"
        f"Research:\n{state['research']}\n\n"
        f"Report to review:\n{state['report']}\n\n"
        "Write your review."
    )
    review = ask_llm(prompt, system=SYSTEM)
    logs = state.get("logs", []) + ["Reviewer: review completed"]
    return {
        "review": review,
        "logs": logs,
        "revisions": state.get("revisions", 0) + 1,
    }