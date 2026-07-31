"""
Scheduler Settings Form
"""

from datetime import (
    datetime,
    time,
)

import streamlit as st

from backend.config import (
    GROQ_MODEL,
)
from backend.utilities.error_handler import (
    handle_error,
)


def show_settings(db):
    """
    Automatic Newsletter Settings
    """

    scheduler = st.session_state.scheduler

    # =====================================================
    # Load Saved Settings
    # =====================================================

    saved_time = db.get_setting(
        "schedule_time",
        "09:00",
    )

    try:

        schedule_time = datetime.strptime(
            saved_time,
            "%H:%M",
        ).time()

    except ValueError:

        schedule_time = time(
            9,
            0,
        )

    article_count = int(
        db.get_setting(
            "article_count",
            10,
        )
    )

    additional_prompt = db.get_setting(
        "auto_prompt",
        "Focus on latest AI and Technology updates.",
    )

    scheduler_mode = db.get_setting(
        "scheduler_mode",
        "Manual",
    )

    # =====================================================
    # Scheduler Status
    # =====================================================

    st.subheader(
        "⚙ Scheduler"
    )

    st.caption(
        "Configure automatic newsletter generation and delivery."
    )

    status_col, mode_col = st.columns(
        2,
    )

    with status_col:

        if scheduler.is_running():

            st.success(
                "🟢 Running"
            )

        else:

            st.error(
                "🔴 Stopped"
            )

    with mode_col:

        if scheduler_mode == "Automatic":

            st.success(
                "Mode : Automatic"
            )

        else:

            st.warning(
                "Mode : Manual"
            )

    st.divider()

    left_col, right_col = st.columns(
        2,
    )

    # =====================================================
    # Scheduler Controls
    # =====================================================

    with left_col:

        if st.button(
            "▶ Start Scheduler",
            width="stretch",
            disabled=scheduler.is_running(),
        ):

            scheduler.start()

            st.toast(
                "🤖 Automatic scheduling enabled.",
                icon="✅",
            )

            st.rerun()

    with right_col:

        if st.button(
            "⏹ Stop Scheduler",
            width="stretch",
            disabled=not scheduler.is_running(),
        ):

            scheduler.stop()

            st.toast(
                "✍ Manual mode enabled.",
                icon="ℹ️",
            )

            st.rerun()

    st.divider()
    
    # =====================================================
    # Schedule Time
    # =====================================================

    # =====================================================
    # Schedule Time
    # =====================================================

    st.subheader(
        "🕒 Schedule Time"
    )

    st.caption(
        "Choose the time when the newsletter should be automatically generated and delivered."
    )

    schedule_time = st.time_input(
        "Schedule Time",
        value=schedule_time,
        step=60,
        help=(
            "Choose the daily time "
            "to automatically generate "
            "and send the newsletter."
        ),
    )

    st.divider()

    # =====================================================
    # News Source
    # =====================================================

    st.subheader(
        "News Source"
    )

    st.info(
        "☑ Tavily Search"
    )

    st.caption(
        "Latest AI & Technology news is fetched automatically."
    )

    st.divider()

    # =====================================================
    # Number of Articles
    # =====================================================

    st.subheader(
        "📰 Newsletter Content"
    )

    st.caption(
        "Configure how much news is included in each newsletter."
    )

    article_count = st.number_input(
        "Number of Articles",
        min_value=5,
        max_value=20,
        value=article_count,
        step=1,
    )

    st.divider()

    # =====================================================
    # Groq Model
    # =====================================================

    st.subheader(
        "🤖 AI Model"
    )

    st.text_input(
        "Model",
        value=GROQ_MODEL,
        disabled=True,
    )

    st.divider()

    # =====================================================
    # Additional Prompt
    # =====================================================

    st.subheader(
        "✍ AI Instructions"
    )

    st.caption(
        "Provide additional guidance for AI newsletter generation."
    )

    additional_prompt = st.text_area(
        "Additional Prompt",
        value=additional_prompt,
        height=170,
        placeholder=(
            "Example:\n"
            "Focus on Generative AI, LLMs, "
            "Machine Learning, OpenAI, "
            "Google, Microsoft and "
            "research papers."
        ),
    )

    st.divider()
    
    # =====================================================
    # Save Settings
    # =====================================================

    st.subheader(
        "💾 Save Configuration"
    )

    st.caption(
        "Save all scheduler and newsletter settings."
    )

    if st.button(
        "💾 Save Settings",
        width="stretch",
    ):

        # ---------------------------------------------
        # Save Settings to Database
        # ---------------------------------------------
        try:
            
            db.save_setting(
                "schedule_time",
                schedule_time.strftime(
                    "%H:%M",
                ),
            )

            db.save_setting(
                "article_count",
                article_count,
            )

            db.save_setting(
                "news_topic",
                "Artificial Intelligence",
            )

            db.save_setting(
                "auto_prompt",
                additional_prompt.strip(),
            )

            # ---------------------------------------------
            # Update Session State
            # ---------------------------------------------

            st.session_state.schedule_time = (
                schedule_time
            )

            st.session_state.auto_article_count = (
                article_count
            )

            st.session_state.auto_prompt = (
                additional_prompt.strip()
            )

            # ---------------------------------------------
            # Update Scheduler
            # ---------------------------------------------

            scheduler_mode = db.get_setting(
                "scheduler_mode",
                "Manual",
            )

            if scheduler_mode == "Automatic":

                scheduler.update_schedule(
                    hour=schedule_time.hour,
                    minute=schedule_time.minute,
                )

            # ---------------------------------------------
            # Success Message
            # ---------------------------------------------
            st.toast(
                "⚙ Settings saved successfully.",
                icon="✅",
            )

            if scheduler_mode == "Automatic":

                st.toast(
                    (
                        "⏰ Scheduler updated to "
                        f"{schedule_time.strftime('%H:%M')}"
                    ),
                    icon="🤖",
                )

            st.info(
                f"""
                    Current Configuration

                    • Scheduler Mode : {scheduler_mode}

                    • Schedule Time : {schedule_time.strftime('%H:%M')}

                    • Number of Articles : {article_count}

                    • News Source : Tavily Search

                    • Model : {GROQ_MODEL}
                """
            )
        except Exception as e:

            handle_error(
                e,
                "Unable to save settings."
            )

            return   
            