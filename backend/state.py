"""
Session state management.
"""

import streamlit as st


def initialize_session():

    defaults = {
        "current_page": "user",
        "logged_in": False,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def login():

    st.session_state.update(
        {
            "logged_in": True,
            "current_page": "admin",
        }
    )


def logout():

    st.session_state.update(
        {
            "logged_in": False,
            "current_page": "user",
        }
    )