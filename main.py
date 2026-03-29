from dotenv import load_dotenv

from agent.graph import build_agent_graph
from agent.state import AgentState
from safety.validator import ValidationResult
from gmail.client import GmailClient


# --------------------------------------------------
# Load environment variables
# --------------------------------------------------
load_dotenv()


# --------------------------------------------------
# Create initial state
# --------------------------------------------------
def create_initial_state(
    customer_email: str,
    sender_email: str,
    subject: str,
    thread_id: str | None = None,
) -> AgentState:
    return {
        "customer_email": customer_email,
        "sender_email": sender_email,
        "subject": subject,
        "thread_id": thread_id,

        "policy_context": None,
        "draft_reply": None,
        "final_reply": None,
        "validation_result": None,

        "retry_count": 0,
        "max_retries": 2,
        "escalate": False,
    }


# --------------------------------------------------
# Main execution
# --------------------------------------------------
def main():
    print("📬 Starting Gmail Email Agent\n")

    gmail = GmailClient()
    agent = build_agent_graph()

    messages = gmail.fetch_unprocessed_emails()

    if not messages:
        print("No new emails to process.")
        return

    for msg in messages:
        email = gmail.get_email(msg["id"])

        state = create_initial_state(
            customer_email=email["body"],
            sender_email=email["from"],
            subject=email["subject"],
            thread_id=email["thread_id"],
        )

        final_state = agent.invoke(state)

        if final_state["escalate"]:
            print(f"⚠️ Escalation required for email: {email['subject']}")
            continue

        gmail.send_reply(
            to=email["from"],
            subject=f"Re: {email['subject']}",
            body=final_state["final_reply"],
            thread_id=email["thread_id"],
        )

        gmail.mark_processed(msg["id"])
        print(f"✅ Replied and processed: {email['subject']}")


# --------------------------------------------------
# Entry point
# --------------------------------------------------
if __name__ == "__main__":
    main()
