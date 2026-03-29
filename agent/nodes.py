from agent.state import AgentState
from rag.rag_pipeline import retrieve_context
from llm.client import generate_response
from llm.prompts import (
    SYSTEM_PROMPT,
    DRAFT_RESPONSE_PROMPT,
    VALIDATION_PROMPT,
)
from safety.validator import validate_reply, ValidationResult


# --------------------------------------------------
# Node 1: Retrieve policy context
# --------------------------------------------------
def retrieve_policy_node(state: AgentState) -> AgentState:
    policy_chunks = retrieve_context(
        query=state["customer_email"],
        top_k=3
    )

    state["policy_context"] = "\n\n".join(policy_chunks)
    return state


# --------------------------------------------------
# Node 2: Draft reply
# --------------------------------------------------
def draft_reply_node(state: AgentState) -> AgentState:
    prompt = DRAFT_RESPONSE_PROMPT.format(
        policy_context=state["policy_context"],
        customer_email=state["customer_email"],
    )

    reply = generate_response(
        prompt=prompt,
        system_prompt=SYSTEM_PROMPT,
    )

    state["draft_reply"] = reply
    return state


# --------------------------------------------------
# Node 3: Validate reply
# --------------------------------------------------
def validate_reply_node(state: AgentState) -> AgentState:
    result = validate_reply(
        reply=state["draft_reply"],
        policy_context=state["policy_context"],
        customer_email=state["customer_email"],
    )

    state["validation_result"] = result
    return state


# --------------------------------------------------
# Node 4: Rewrite reply (on validation failure)
# --------------------------------------------------
def rewrite_reply_node(state: AgentState) -> AgentState:
    state["retry_count"] += 1

    prompt = VALIDATION_PROMPT.format(
        policy_context=state["policy_context"],
        customer_email=state["customer_email"],
        draft_reply=state["draft_reply"],
    )

    revised_reply = generate_response(
        prompt=prompt,
        system_prompt=SYSTEM_PROMPT,
    )

    state["draft_reply"] = revised_reply
    return state


# --------------------------------------------------
# Node 5: Escalate to human
# --------------------------------------------------
def escalate_node(state: AgentState) -> AgentState:
    state["escalate"] = True
    state["final_reply"] = None
    return state


# --------------------------------------------------
# Node 6: Finalize approved reply
# --------------------------------------------------
def finalize_reply_node(state: AgentState) -> AgentState:
    state["final_reply"] = state["draft_reply"]
    return state
