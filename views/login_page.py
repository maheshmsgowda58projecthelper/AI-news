"""
Admin Login Page
"""

import streamlit as st

from backend.auth import AuthManager
from backend.state import login

from components.notifications import (
    show_error,
    show_success,
)

from backend.utilities.error_handler import (
    handle_error,
)


def show_login_page():
    """
    Display the Admin Login page.
    """

    st.title("🔐 Admin Login")

    st.caption(
        "Login to access the AI Tech News Admin Dashboard."
    )

    st.info(
        "Administrator access only."
    )
    st.info(
        "Demo Project: Contact the developer if you need administrator access."
    )
    st.caption(
        "User Name : Admin1234 , Password : Admin@1234"
    )

    st.divider()

    username = st.text_input(
        "Username",
        placeholder="Enter admin username",
    )

    password = st.text_input(
        "Password",
        type="password",
        placeholder="Enter password",
    )

    st.empty()

    if st.button(
        "🔐 Login",
        width="stretch",
    ):

        username = username.strip()
        password = password.strip()

        # ==========================
        # Validation
        # ==========================

        if not username:

            show_error("Please enter your username.")
            return

        if not password:

            show_error("Please enter your password.")
            return

        # ==========================
        # Authentication
        # ==========================
        try:
            auth = AuthManager()
        
            authenticated = auth.login(username, password)
            
        except Exception as e:
            handle_error(
                e,
                "Login failed."
            )

        if authenticated:

            login()

            show_success("Login successful.")

            st.rerun()

        else:

            show_error("Invalid username or password.")

    st.divider()

    st.caption(
        "Only authorized administrators can access the dashboard."
    )