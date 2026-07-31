"""
Utility functions used throughout the application.
"""

from datetime import datetime
from email_validator import validate_email, EmailNotValidError

from backend.config import DATETIME_FORMAT


def get_current_datetime() -> str:
    """
    Returns the current date and time as a formatted string.
    """
    return datetime.now().strftime(DATETIME_FORMAT)


def is_valid_email(email: str) -> bool:
    """
    Validates an email address.

    Returns:
        True if valid, otherwise False.
    """
    try:
        validate_email(email, check_deliverability=False)
        return True
    except EmailNotValidError:
        return False