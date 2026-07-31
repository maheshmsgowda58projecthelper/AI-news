"""
Centralized Error Handler
"""

import streamlit as st

from backend.utilities.logger import logger

def handle_error(
    exception: Exception,
    user_message: str,
) -> None:
    """
    Log an exception and
    display a user-friendly
    error message.
    """

    logger.exception(
        user_message
    )

    st.error(
        (
            f"{user_message}\n\n"
            f"{exception}"
        )
    )