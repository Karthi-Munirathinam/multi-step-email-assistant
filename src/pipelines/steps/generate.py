# Langchain
from langchain_core.prompts import ChatPromptTemplate

# Modules
from src.llm import get_llm
from src.logger import get_logger
from src.utils.parsers import extract_text
from src.utils.typing import EmailInput, EmailDraft

logger = get_logger(__name__)

llm = get_llm()

def generate_email(email_input: EmailInput) -> EmailDraft:
    logger.info(f"Generating email in progress...")

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an assistant that writes professional emails."),
        ("user", "Write a {tone} email about '{email_input}' within {word_limit} words. The email should be about the following subject: {subject} and the recipient is {recipient}. The output should contain only the email body, no other text.")
    ])

    # chain using pipe operator
    chain = prompt | llm

    # invoke the chain
    response = chain.invoke(email_input.model_dump())

    # extract the text from the response
    content = extract_text(response)

    logger.info(f"Email draft generated successfully")

    # return the email draft
    return EmailDraft(email_draft=content)
