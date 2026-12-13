from app.services.llm import ask_llm
from app.workflows.state import AgentState

SYSTEM = (
    "You are a Writer agent. Produce a clear, professional report in Markdown "
    "with these sections: Executive Summary, Findings, Analysis, Conclusion. "
    "Use ONLY the research and analysis provided. Keep any 'unverified' "
    "caveats visible. Do not add new facts."
)


def writer_agent(state: AgentState) -> dict:
    prompt = (
        f"Task: {state['task']}\n\n"
        f"Research:\n{state['research']}\n\n"
        f"Analysis:\n{state['analysis']}\n\n"
    )
    feedback = state.get("review")
    if feedback:
        prompt += f"Reviewer feedback to address:\n{feedback}\n\n"
    prompt += "Write the final report."

    report = ask_llm(prompt, system=SYSTEM, max_words=450)
    logs = state.get("logs", []) + ["Writer: report drafted"]
    return {"report": report, "logs": logs}