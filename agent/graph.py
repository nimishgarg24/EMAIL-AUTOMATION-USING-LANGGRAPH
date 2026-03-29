from langgraph.graph import StateGraph, END

from agent.state import AgentState
from agent.nodes import (
    retrieve_policy_node,
    draft_reply_node,
    validate_reply_node,
    rewrite_reply_node,
    finalize_reply_node,
    escalate_node,
)
from safety.validator import ValidationResult


# --------------------------------------------------
# Router after validation
# --------------------------------------------------
def validation_router(state: AgentState) -> str:
    """
    Decide next step based on validation result and retry count.
    """

    result = state["validation_result"]

    if result == ValidationResult.APPROVED:
        return "finalize"

    if result == ValidationResult.RETRY:
        if state["retry_count"] < state["max_retries"]:
            return "rewrite"
        else:
            return "escalate"

    if result == ValidationResult.ESCALATE:
        return "escalate"

    # Fallback safety
    return "escalate"


# --------------------------------------------------
# Build LangGraph
# --------------------------------------------------
def build_agent_graph():
    graph = StateGraph(AgentState)

    # -------- Register nodes --------
    graph.add_node("retrieve_policy", retrieve_policy_node)
    graph.add_node("draft_reply", draft_reply_node)
    graph.add_node("validate_reply", validate_reply_node)
    graph.add_node("rewrite_reply", rewrite_reply_node)
    graph.add_node("finalize", finalize_reply_node)
    graph.add_node("escalate", escalate_node)

    # -------- Define edges --------
    graph.set_entry_point("retrieve_policy")

    graph.add_edge("retrieve_policy", "draft_reply")
    graph.add_edge("draft_reply", "validate_reply")

    # Conditional routing after validation
    graph.add_conditional_edges(
        "validate_reply",
        validation_router,
        {
            "finalize": "finalize",
            "rewrite": "rewrite_reply",
            "escalate": "escalate",
        },
    )

    # Retry loop
    graph.add_edge("rewrite_reply", "validate_reply")

    # End states
    graph.add_edge("finalize", END)
    graph.add_edge("escalate", END)

    return graph.compile()
