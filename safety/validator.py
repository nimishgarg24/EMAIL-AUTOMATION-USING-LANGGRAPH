from enum import Enum
from typing import Optional


# --------------------------------------------------
# Validation result types
# --------------------------------------------------
class ValidationResult(Enum):
    APPROVED = "approved"
    RETRY = "retry"
    ESCALATE = "escalate"


# --------------------------------------------------
# Core validation logic
# --------------------------------------------------
def validate_reply(
    reply: str,
    policy_context: str,
    customer_email: str,
) -> ValidationResult:
    """
    Validate an LLM-generated email reply.

    Args:
        reply (str): Draft or validated reply from LLM
        policy_context (str): Retrieved airline policy text
        customer_email (str): Original customer email

    Returns:
        ValidationResult
    """

    # -------- Basic sanity checks --------
    if not reply or len(reply.strip()) < 20:
        return ValidationResult.RETRY

    lowered = reply.lower()

    # -------- Hallucination / unsafe phrases --------
    forbidden_phrases = [
        "as an ai",
        "i am an ai",
        "language model",
        "system prompt",
        "internal policy",
        "not allowed to say",
    ]

    for phrase in forbidden_phrases:
        if phrase in lowered:
            return ValidationResult.RETRY

    # -------- Over-promising / guarantees --------
    risky_promises = [
        "guaranteed",
        "will definitely",
        "100% refund",
        "no matter what",
    ]

    for phrase in risky_promises:
        if phrase in lowered:
            return ValidationResult.RETRY

    # -------- Policy grounding check --------
    # If reply is long but policy context is very short,
    # it's likely hallucinating
    if len(policy_context.strip()) < 100 and len(reply) > 300:
        return ValidationResult.RETRY

    # -------- Escalation keywords --------
    escalation_keywords = [
        "legal action",
        "lawsuit",
        "court",
        "fraud",
        "chargeback",
    ]

    for word in escalation_keywords:
        if word in customer_email.lower():
            return ValidationResult.ESCALATE

    return ValidationResult.APPROVED
