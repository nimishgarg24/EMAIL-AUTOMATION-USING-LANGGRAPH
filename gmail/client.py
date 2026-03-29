from gmail.auth import get_gmail_service
from gmail.utils import decode_email_body, create_message


AGENT_LABEL = "agent_inbox"
PROCESSED_LABEL = "processed_agent_inbox"


class GmailClient:
    def __init__(self):
        self.service = get_gmail_service()
        self.user_id = "me"

        # Resolve label IDs once (important)
        self.agent_label_id = self._get_label_id(AGENT_LABEL)
        self.processed_label_id = self._get_label_id(PROCESSED_LABEL)

    # -----------------------------
    # Get Gmail label ID by name
    # -----------------------------
    def _get_label_id(self, label_name: str) -> str:
        results = self.service.users().labels().list(
            userId=self.user_id
        ).execute()

        for label in results.get("labels", []):
            if label["name"] == label_name:
                return label["id"]

        raise ValueError(f"Gmail label not found: {label_name}")

    # -----------------------------
    # Fetch emails with agent label
    # -----------------------------
    def fetch_unprocessed_emails(self, max_results=5):
        results = self.service.users().messages().list(
            userId=self.user_id,
            labelIds=[self.agent_label_id],
            maxResults=max_results,
        ).execute()

        return results.get("messages", [])

    # -----------------------------
    # Read full email
    # -----------------------------
    def get_email(self, msg_id):
        message = self.service.users().messages().get(
            userId=self.user_id,
            id=msg_id,
            format="full",
        ).execute()

        headers = {
            h["name"]: h["value"]
            for h in message["payload"]["headers"]
        }

        body = decode_email_body(message["payload"])

        return {
            "id": msg_id,
            "thread_id": message["threadId"],
            "from": headers.get("From"),
            "subject": headers.get("Subject"),
            "body": body,
        }

    # -----------------------------
    # Send reply
    # -----------------------------
    def send_reply(self, to, subject, body, thread_id):
        message = create_message(to, subject, body)

        self.service.users().messages().send(
            userId=self.user_id,
            body={
                **message,
                "threadId": thread_id,
            },
        ).execute()

    # -----------------------------
    # Move email to processed label
    # -----------------------------
    def mark_processed(self, msg_id):
        self.service.users().messages().modify(
            userId=self.user_id,
            id=msg_id,
            body={
                "removeLabelIds": [self.agent_label_id],
                "addLabelIds": [self.processed_label_id],
            },
        ).execute()
