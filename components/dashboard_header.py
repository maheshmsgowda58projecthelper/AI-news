import streamlit as st


def show_dashboard_header():

    st.title(
        "🤖 AI Tech News Admin Dashboard"
    )

    st.caption(
        "Manage newsletters, subscribers and application settings."
    )

    st.info(
        "📊 Monitor your newsletter platform, manage subscribers, "
        "configure the scheduler and generate newsletters from one place."
    )

    st.divider()