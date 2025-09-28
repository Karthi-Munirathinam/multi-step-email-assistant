"""
Email Assistant Utilities

This module contains utility functions and type definitions used throughout the email assistant:
- typing: Pydantic models for data validation and structure
- parsers: Functions for parsing LangChain responses and extracting content

These utilities provide the foundation for type-safe data handling and response processing.
"""

from .parsers import extract_text
from .typing import EmailInput, EmailDraft, EmailSummary, FormattedEmail

__all__ = [
    # Type models
    "EmailInput",
    "EmailDraft", 
    "EmailSummary",
    "FormattedEmail",
    
    # Parser utilities
    "extract_text",
]
