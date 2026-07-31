"""
Reusable Notification Components
"""

import streamlit as st


def show_success(message: str):

    st.toast(
        message,
        icon="✅",
    )


def show_error(message: str):

    st.error(
        message,
    )


def show_warning(message: str):

    st.warning(
        message,
    )


def show_info(message: str):

    st.info(
        message,
    )