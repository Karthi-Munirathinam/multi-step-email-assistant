"""
Email Assistant Pipeline Steps

This module contains individual pipeline steps for email processing:
- generate: Creates email content based on user input
- summarize: Generates summaries of email content  
- format: Applies formatting and structure to emails

Each step is designed to be modular and can be used independently or as part of the main pipeline.
"""

from .generate import generate_email
from .summarize import summarize_email
from .format import format_email

__all__ = [
    "generate_email",
    "summarize_email", 
    "format_email",
]