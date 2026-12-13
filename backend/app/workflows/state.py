from typing import TypedDict


class AgentState(TypedDict, total=False):
    task: str          # the user's original request
    plan: list[str]    # subtasks from the Planner
    research: str      # findings from the Researcher
    analysis: str      # insights from the Analyst
    report: str        # draft from the Writer
    review: str        # verdict and feedback from the Reviewer
    logs: list[str]    # one line per agent step, for monitoring later
    revisions: int     # how many reviews have happened