"""
Admin Dashboard
"""

import streamlit as st

from streamlit_autorefresh import (
    st_autorefresh,
)

from backend.state import logout

from components.dashboard_header import show_dashboard_header
from components.dashboard_stats import (
    show_dashboard_stats,
)


from components.dashboard_tabs import (
    show_dashboard_tabs,
)


def show_admin_page(db):
    """
    Display the Admin Dashboard.
    """

    # ==========================================================
    # Dashboard Header
    # ==========================================================

    scheduler = st.session_state.scheduler

    if scheduler.get_scheduler_mode() == "Automatic":

        st_autorefresh(
            interval=15000,
            key="dashboard_refresh",
        )

        st.caption(
            "🔄 Dashboard refreshes automatically every 15 seconds while Automatic mode is enabled."
        )

    refresh = db.get_setting(
        "dashboard_refresh",
        "0",
    )

    if refresh == "1":

        refresh_type = db.get_setting(
            "dashboard_refresh_type",
            "general",
        )

        notification = db.get_setting(
            "dashboard_notification",
            "",
        )

        if notification:

            st.toast(
                notification,
            )

        db.save_setting(
            "dashboard_refresh",
            "0",
        )

        db.save_setting(
            "dashboard_notification",
            "",
        )

        db.save_setting(
            "dashboard_refresh_type",
            "general",
        )

        st.rerun()



    show_dashboard_header()

    # ==========================================================
    # Dashboard Statistics
    # ==========================================================

    show_dashboard_stats(db)

    # ==========================================================
    # Dashboard Tabs
    # ==========================================================

    show_dashboard_tabs(
        db,
    )

    st.divider()

    # ==========================================================
    # Logout
    # ==========================================================

    st.subheader(
        "👤 Account"
    )

    st.caption(
        "Sign out of the administrator dashboard."
    )

    if st.button(
        "🚪 Logout",
        width="stretch",
    ):

        logout()

        st.toast(
            "👋 Logged out successfully.",
            icon="✅",
        )

        st.rerun()