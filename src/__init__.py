"""
Email Assistant - A sophisticated multi-step email generation pipeline built with LangChain and OpenAI.

This package provides a complete email generation solution with the following features:
- Multi-step pipeline processing (Generate → Summarize → Format)
- Tone control (formal/casual)
- Word limit management
- Professional formatting
- Summary generation
"""

__version__ = "0.1.0"
__author__ = "Karthi Munirathinam"

# Core imports
from .config import settings
from .llm import get_llm
from .logger import get_logger

# Pipeline imports
from .pipelines.email_assistant import email_pipeline

# Type definitions
from .utils.typing import EmailInput, EmailDraft, EmailSummary, FormattedEmail

# Utility functions
from .utils.parsers import extract_text

__all__ = [
    # Core functionality
    "settings",
    "get_llm", 
    "get_logger",
    
    # Main pipeline
    "email_pipeline",
    
    # Data models
    "EmailInput",
    "EmailDraft", 
    "EmailSummary",
    "FormattedEmail",
    
    # Utilities
    "extract_text",
]
