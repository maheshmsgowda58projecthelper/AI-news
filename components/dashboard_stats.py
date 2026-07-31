import streamlit as st

from datetime import (
    datetime,
)


def format_datetime(
    value,
):
    """
    Convert database datetime into
    dd/mm/yyyy HH:MM format.
    """

    if (
        not value
        or value == "Never"
    ):

        return "Never"

    try:

        return datetime.strptime(
            value,
            "%Y-%m-%d %H:%M:%S",
        ).strftime(
            "%d/%m/%Y %H:%M",
        )

    except Exception:

        return value


def show_dashboard_stats(db):
    """
    Display Dashboard Statistics.
    """

    subscriber_count = db.count_subscribers()

    newsletter_count = db.count_newsletters()

    active_subscribers = len(
        db.get_active_subscribers()
    )

    scheduler = st.session_state.get(
        "scheduler",
        None,
    )

    scheduler_status = (
        "Running"
        if (
            scheduler
            and scheduler.is_running()
        )
        else "Stopped"
    )
    next_run = "Not Scheduled"

    if (
        scheduler
        and scheduler.is_running()
    ):

        job = scheduler.scheduler.get_job(
            "daily_news"
        )

        if (
            job
            and job.next_run_time
        ):

            next_run = (
                job.next_run_time.strftime(
                    "%d/%m/%Y %H:%M"
                )
            )

    last_run = format_datetime(
        db.get_setting(
            "last_delivery_time",
            "Never",
        )
    )

    delivery_mode = db.get_setting(
        "last_delivery_mode",
        "Not Available",
    )

    last_status = db.get_setting(
        "last_delivery_status",
        "Not Available",
    )

    emails_sent = db.get_setting(
        "last_delivery_sent",
        0,
    )

    emails_failed = db.get_setting(
        "last_delivery_failed",
        0,
    )


    col1, col2 = st.columns(2)

    col3, col4 = st.columns(2)

    full_width = st.container()

    col5, col6 = st.columns(2)

    col7, col8 = st.columns(2)

    col9, col10 = st.columns(2)

    with col1:

        st.metric(
            label="👥 Subscribers",
            value=subscriber_count,
        )

    with col2:

        st.metric(
            label="📰 Newsletters",
            value=newsletter_count,
        )
    with col3:

        st.metric(
            label="✅ Active Subscribers",
            value=active_subscribers,
        )

    with col4:

        st.metric(
            label="⚙ Scheduler",
            value=scheduler_status,
        )
    with full_width:

        st.metric(
            label="⏰ Next Scheduled Run",
            value=next_run,
        )

    with col5:

        st.metric(
            label="🕒 Last Delivery",
            value=last_run,
        )

    with col6:

        st.metric(
            label="🚀 Delivery Mode",
            value=delivery_mode,
        )

    with col7:

        st.metric(
            label="✅ Delivery Status",
            value=last_status,
        )

    with col8:

        st.metric(
            label="📤 Emails Sent",
            value=emails_sent,
        )

    with col9:

        st.metric(
            label="❌ Emails Failed",
            value=emails_failed,
        )

    st.divider()
