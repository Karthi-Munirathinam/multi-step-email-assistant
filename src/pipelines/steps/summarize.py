from src.llm import get_llm
from src.logger import get_logger
from src.utils.parsers import extract_text
from langchain_core.prompts import ChatPromptTemplate
from src.utils.typing import EmailDraft, EmailSummary

logger = get_logger(__name__)

llm = get_llm()

def summarize_email(email_draft: EmailDraft) -> EmailSummary:
    logger.info(f"Summarizing email draft in progress...")

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an assistant that summarizes emails."),
        ("user", "Summarize the following email: {email_draft}")
    ])

    # chain using pipe operator
    chain = prompt | llm

    # invoke the chain
    response = chain.invoke(email_draft.model_dump())

    # extract the text from the response
    content = extract_text(response)

    logger.info(f"Email summary generated successfully")

    # return the email summary
    return EmailSummary(summary=content)