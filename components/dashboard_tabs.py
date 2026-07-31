"""
Dashboard Tabs
"""

import streamlit as st

from components.mode_switch import (
    show_mode_switch,
)

from components.settings_form import (
    show_settings,
)

from components.subscriber_table import (
    show_subscribers,
)

from components.newsletter_history import (
    show_newsletter_history,
)


def show_dashboard_tabs(db):
    """
    Display Admin Dashboard Tabs.
    """

    scheduler = st.session_state.scheduler
    
    if "history_refresh" not in st.session_state:

        st.session_state.history_refresh = False

    # ==========================================================
    # Initialize Dashboard Mode
    # ==========================================================


    previous_mode = scheduler.get_scheduler_mode()
    
    mode = st.segmented_control(
        "Newsletter Mode",
        options=[
            "Manual",
            "Automatic",
        ],
        default=previous_mode,
    )

    st.caption(
        f"Current Mode : {previous_mode}"
    )

    # ==========================================================
    # Synchronize Dashboard Mode
    # ==========================================================

    if (mode and mode != previous_mode):

        if mode == "Automatic":

            scheduler.start()

            st.toast(
                "🤖 Automatic scheduling enabled.",
                icon="✅",
            )

        else:

            scheduler.stop()

            st.toast(
                "✍ Manual mode enabled.",
                icon="ℹ️",
            )

        st.rerun()

    st.divider()

    # ==========================================================
    # Dashboard Tabs
    # ==========================================================

    (
        manual_tab,
        automatic_tab,
        subscribers_tab,
        history_tab,
    ) = st.tabs(
        [
            "✍ Manual",
            "🤖 Automatic",
            "👥 Subscribers",
            "📚 History",
        ]
    )

    # ==========================================================
    # Manual Newsletter
    # ==========================================================

    with manual_tab:

        show_mode_switch(
            db,
        )

    # ==========================================================
    # Automatic Newsletter
    # ==========================================================

    with automatic_tab:

        show_settings(
            db,
        )

    # ==========================================================
    # Subscribers
    # ==========================================================

    with subscribers_tab:

        show_subscribers(
            db,
        )

    # ==========================================================
    # Newsletter History
    # ==========================================================

    with history_tab:

        if st.session_state.history_refresh:

            st.session_state.history_refresh = False

            st.rerun()

        show_newsletter_history(
            db,
        )