"""
Reusable Navbar
"""

import streamlit as st


def show_navbar():

    col1, col2 = st.columns([8, 2])

    with col1:
        st.title("🤖 AI Tech News Daily")

    with col2:

        if st.button(
            "🔐 Login as Admin",
            width="stretch"
        ):

            st.session_state.current_page = "admin"

            st.rerun()

    st.divider()