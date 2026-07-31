"""
Main entry point for AI Tech News Daily.
"""

import streamlit as st

from backend.database import DatabaseManager

from backend.state import initialize_session

from backend.services.scheduler import (
    NewsletterScheduler,
)

from views.user_page import (
    show_user_page,
)

from views.admin_page import (
    show_admin_page,
)

from views.login_page import (
    show_login_page,
)


# =====================================================
# Page Configuration
# =====================================================

st.set_page_config(
    page_title="AI Tech News Daily",
    page_icon="🤖",
    layout="wide",
)


# =====================================================
# Initialize Session
# =====================================================

initialize_session()


# =====================================================
# Initialize Database
# =====================================================

if "db" not in st.session_state:

    st.session_state.db = (
        DatabaseManager()
    )

db = st.session_state.db


# =====================================================
# Initialize Scheduler
# =====================================================

if "scheduler" not in st.session_state:

    st.session_state.scheduler = (
        NewsletterScheduler(
            db,
        )
    )

scheduler = (
    st.session_state.scheduler
)


# =====================================================
# Restore Scheduler
# =====================================================

scheduler_mode = db.get_setting(
    "scheduler_mode",
    "Manual",
)

if (
    scheduler_mode == "Automatic"
    and not scheduler.is_running()
):

    scheduler.start()



# =====================================================
# Sidebar Navigation
# =====================================================

st.sidebar.title(
    "📰 Navigation"
)
st.sidebar.caption(
    "AI Tech News Daily"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 User",
        "🔐 Admin",
    ],

)


# =====================================================
# Routing
# =====================================================

if page == "🏠 User":

    show_user_page(
        db,
    )

elif page == "🔐 Admin":

    if st.session_state.logged_in:

        show_admin_page(
            db,
        )

    else:

        show_login_page()