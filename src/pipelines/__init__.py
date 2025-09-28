"""
Email Assistant Pipelines

This module contains the main email processing pipeline and orchestration logic.
The pipeline follows a three-step process:
1. Generate - Creates email content using LLM
2. Summarize - Generates a summary of the email
3. Format - Applies proper formatting and structure
"""

from .email_assistant import email_pipeline

__all__ = [
    "email_pipeline",
]