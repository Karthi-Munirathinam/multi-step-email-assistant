from src.logger import get_logger
from src.pipelines.steps.format import format_email
from src.utils.typing import EmailInput, FormattedEmail
from src.pipelines.steps.generate import generate_email
from src.pipelines.steps.summarize import summarize_email

logger = get_logger(__name__)

def email_pipeline(email_input: EmailInput) -> FormattedEmail:
    email_draft = generate_email(email_input)
    summary = summarize_email(email_draft)
    formatted = format_email(email_input, email_draft, summary)

    logger.info(f"Email pipeline completed successfully")

    return formatted
