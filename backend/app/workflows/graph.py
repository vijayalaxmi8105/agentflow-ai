from langgraph.graph import END, START, StateGraph

from app.agents.analyst import analyst_agent
from app.agents.planner import planner_agent
from app.agents.researcher import researcher_agent
from app.agents.reviewer import reviewer_agent
from app.agents.writer import writer_agent
from app.workflows.state import AgentState

MAX_REVIEWS = 2  # first review + one revision


def route_after_review(state: AgentState) -> str:
    approved = state["review"].strip().upper().startswith("VERDICT: APPROVED")
    if approved or state.get("revisions", 0) >= MAX_REVIEWS:
        return "done"
    return "revise"


def build_graph():
    g = StateGraph(AgentState)

    g.add_node("planner", planner_agent)
    g.add_node("researcher", researcher_agent)
    g.add_node("analyst", analyst_agent)
    g.add_node("writer", writer_agent)
    g.add_node("reviewer", reviewer_agent)

    g.add_edge(START, "planner")
    g.add_edge("planner", "researcher")
    g.add_edge("researcher", "analyst")
    g.add_edge("analyst", "writer")
    g.add_edge("writer", "reviewer")
    g.add_conditional_edges(
        "reviewer", route_after_review, {"revise": "writer", "done": END}
    )

    return g.compile()


workflow = build_graph()


def run_workflow(task: str) -> AgentState:
    return workflow.invoke({"task": task, "logs": [], "revisions": 0})