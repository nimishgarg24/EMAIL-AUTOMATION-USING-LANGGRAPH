from typing import TypedDict, Optional
from safety.validator import ValidationResult


# --------------------------------------------------
# Agent State Definition
# --------------------------------------------------
class AgentState(TypedDict):
    """
    Defines the state that flows through the LangGraph agent.
    """

    # -------- Email input --------
    customer_email: str
    sender_email: str
    subject: str
    thread_id: Optional[str]

    # -------- RAG --------
    policy_context: Optional[str]

    # -------- LLM outputs --------
    draft_reply: Optional[str]
    final_reply: Optional[str]

    # -------- Validation --------
    validation_result: Optional[ValidationResult]

    # -------- Control --------
    retry_count: int
    max_retries: int
    escalate: bool
