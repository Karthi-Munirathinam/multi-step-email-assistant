from typing import Optional
from pydantic import BaseModel, Field

class EmailInput(BaseModel):
    subject: str = Field(..., description="The subject of the email")
    email_input: str = Field(..., description="The input of the email")
    recipient: Optional[str] = Field(None, description="The recipient of the email")
    tone: str = Field("formal", description="Tone of the email (formal/casual)")
    word_limit: int = Field(150, description="Word limit for the email")

class EmailDraft(BaseModel):
    email_draft: str = Field(..., description="Generated draft email")

class EmailSummary(BaseModel):
    summary: str = Field(..., description="Summary of the draft email")

class FormattedEmail(BaseModel):
    body: str
    subject: str
    summary: str
    email_input: str
    recipient: Optional[str]
    signature: str = "AI Assistant"
