"""
User Subscription Page
"""

import streamlit as st

from backend.utils import is_valid_email

from components.notifications import (
    show_success,
    show_error,
    show_info,
)

from backend.utilities.error_handler import (
    handle_error,
)


def show_user_page(db):
    """
    Display the User Subscription Page.
    """

    # =====================================
    # Hero Section
    # =====================================

    st.title("📰 AI Tech News Daily")

    st.markdown(
        """
Stay up-to-date with the latest **Artificial Intelligence**, **Machine Learning**,
**Generative AI**, **LLMs**, **Startups**, and **Technology News**.

Subscribe today and receive a beautifully formatted AI-generated newsletter
directly in your inbox.
"""
    )

    st.divider()

    # =====================================
    # Subscription Form
    # =====================================

    st.caption(
        "Receive one AI newsletter every day directly in your inbox. 📩 Subscribe now"
    )

    full_name = st.text_input(
        "Full Name",
        placeholder="Enter your full name",
    )

    email = st.text_input(
        "Email Address",
        placeholder="Enter your email address",
    )



    if st.button(
        "Subscribe",
        width="stretch",
    ):

        full_name = full_name.strip()
        email = email.strip()

        # =====================================
        # Validation
        # =====================================

        if not full_name:
            show_error("Please enter your full name.")
            return

        if len(full_name) < 3:
            show_error("Name must contain at least 3 characters.")
            return

        if not email:
            show_error("Please enter your email address.")
            return

        if not is_valid_email(email):
            show_error("Please enter a valid email address.")
            return

        # =====================================
        # Save Subscriber
        # =====================================
        try:
            
            success, message = db.add_subscriber(
                full_name,
                email,
            )
        except Exception as e:

            handle_error(
                e,
                "Unable to save subscription."
            )

            return
        if success:
            show_success(
                message
            )

        elif "already subscribed" in message.lower():
            show_info(
                message
            )

        else:
            show_error(
                message
            )

    st.divider()

    # =====================================
    # Newsletter Features
    # =====================================

    st.subheader("✨ What You'll Receive")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
✅ Daily AI & Tech News

✅ AI Generated Summaries

✅ Curated Articles

✅ PDF Newsletter
"""
)

    with col2:
        st.markdown("""
✅ Latest LLM Updates

✅ Startup News

✅ Research Highlights

✅ Completely Free
""")

    st.divider()

    # =====================================
    # Footer
    # =====================================

    st.success(
        "🔒 Your email is used only for newsletter delivery. "
        "We never share your information."
    )