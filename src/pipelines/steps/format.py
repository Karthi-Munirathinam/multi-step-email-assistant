from src.logger import get_logger
from src.utils.typing import EmailInput, EmailDraft, EmailSummary, FormattedEmail

logger = get_logger(__name__)

def format_email(
    email_input: EmailInput,
    email_draft: EmailDraft,
    summary: EmailSummary
) -> FormattedEmail:
    logger.info(f"Formatting email in progress...")

    body = (
        f"{email_draft.email_draft}\n\n"
        f"{'Best regards,' if email_input.tone == 'formal' else 'Cheers,'}\nAI Assistant"
    )

    logger.info(f"Email formatted successfully")

    return FormattedEmail(
        subject=email_input.subject,
        email_input=email_input.email_input,
        recipient=email_input.recipient or 'Recipient',
        body=body,
        signature="AI Assistant",
        summary=summary.summary
    )
