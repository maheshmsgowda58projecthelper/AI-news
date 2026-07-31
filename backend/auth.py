"""
Authentication functions for the AI Tech News application.
"""

import os

from dotenv import load_dotenv

load_dotenv()


class AuthManager:
    """
    Handles admin authentication.
    """

    def __init__(self):
        self.username = os.getenv("ADMIN_USERNAME")
        self.password = os.getenv("ADMIN_PASSWORD")

    def login(self, username: str, password: str):
        """
        Validate admin credentials.
        """

        return (
            username == self.username
            and password == self.password
        )