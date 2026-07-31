import streamlit as st

from backend.config import GROQ_MODEL

from backend.services.email_sender import EmailSender
from backend.services.news_fetcher import NewsFetcher
from backend.services.pdf.pdf_generator import PDFGenerator
from backend.services.summarizer import NewsletterGenerator

from components.newsletter_preview import (
    show_news_preview,
    show_newsletter,
)

from backend.utilities.error_handler import (
    handle_error,
)

from backend.services.pdf.pdf_config import (
    APP_NAME,
)

def show_mode_switch(db):
    """
    Manual Newsletter Generation
    """

    # =====================================================
    # Session State
    # =====================================================

    session_defaults = {
        "news": None,
        "newsletter": None,
        "pdf_path": None,
        "pdf_name": None,
        "download_started": False,
        "manual_prompt": (
            "Focus on Artificial Intelligence, "
            "Machine Learning, Generative AI, "
            "Programming and Technology News."
        ),
    }

    for key, value in session_defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value

    # =====================================================
    # Manual Newsletter
    # =====================================================

    st.subheader("✍ Manual Newsletter")

    st.caption(
        "Generate today's AI Tech News newsletter manually."
    )

    st.divider()

    # =====================================================
    # News Source
    # =====================================================

    st.markdown("### 🔍 News Source")

    st.info("☑ Tavily Search")

    st.divider()

    # =====================================================
    # Number of Articles
    # =====================================================

    article_count = st.number_input(
        "Number of Articles",
        min_value=5,
        max_value=20,
        value=10,
        step=1,
        key="manual_article_count",
    )

    st.divider()

    # =====================================================
    # AI Provider
    # =====================================================

    st.markdown("### 🤖 AI Provider")

    st.info("☑ Groq")

    st.text_input(
        "Model",
        value=GROQ_MODEL,
        disabled=True,
        key="manual_model",
    )

    st.divider()

    # =====================================================
    # Additional Prompt
    # =====================================================

    st.markdown("### ✍ Additional Prompt")

    st.session_state.manual_prompt = st.text_area(
        "Prompt",
        value=st.session_state.manual_prompt,
        height=150,
        label_visibility="collapsed",
    )

    st.divider()

    # =====================================================
    # Generate Newsletter
    # =====================================================

    st.caption(
        "Generate a newsletter using the selected settings."
    )

    if st.button(
        "📰 Generate Newsletter",
        type="primary",
        width="stretch",
    ):

        progress = st.progress(0)

        status = st.empty()

        try:

            status.info("Fetching latest news...")

            fetcher = NewsFetcher()

            news = fetcher.fetch_news(
                topic="Artificial Intelligence",
                max_results=article_count,
            )


            if not news:

                st.error(
                "No news articles were found."
                )

                progress.empty()

                status.empty()

                return
            st.session_state.news = news

            progress.progress(40)

            status.info("Generating newsletter...")

            generator = NewsletterGenerator()

            newsletter = generator.generate(
                news_articles=news,
            )

            if not newsletter:

                st.error(
                    "Newsletter generation failed."
                )
            
                progress.empty()

                status.empty()

                return
            
            st.session_state.newsletter = (
                newsletter
            )
            st.session_state.pdf_path = None
            st.session_state.pdf_name = None

            progress.progress(100)

            status.empty()

            st.toast(
                "📰 Newsletter generated successfully.",
                icon="✅",
            )

        except Exception as e:
            
            progress.empty()

            status.empty()
            handle_error(
                e,
                "Newsletter generation failed."
                
            )


        finally:

            progress.empty()
            status.empty()
            

    # =====================================================
    # News Preview
    # =====================================================

    if st.session_state.news:

        with st.expander(
            "📰 View Fetched News",
            expanded=False,
        ):

            show_news_preview(
                st.session_state.news
            )

    # =====================================================
    # Newsletter Preview
    # =====================================================
    if st.session_state.newsletter:

        st.subheader("📝 Newsletter Preview")

        show_newsletter(
            st.session_state.newsletter
        )

        st.divider()




        # =====================================================
        # PDF Options
        # =====================================================

        st.subheader(
            "📄 PDF Options"
        )

        st.caption(
            "Generate a PDF version of the newsletter and download it."
        )

        left_col, right_col = st.columns(2)

        # =====================================================
        # Generate PDF
        # =====================================================

        with left_col:

            if st.button(
                "📄 Generate PDF",
                key="generate_pdf_btn",
                width="stretch",
                disabled=(
                    st.session_state.pdf_path
                    is not None
                ),
            ):

                try:

                    with st.spinner(
                        "Generating PDF..."
                    ):

                        pdf_generator = PDFGenerator()

                        pdf_path = pdf_generator.generate(
                            st.session_state.newsletter
                        )
                        
                        if not pdf_path:

                            st.error(
                                "PDF generation failed."
                            )

                            return

                        st.session_state.pdf_path = str(
                            pdf_path,
                        )

                        st.session_state.pdf_name = (
                            pdf_path.name
                        )

                        st.session_state.download_started = False

                        
                        db.save_newsletter(
                            title=APP_NAME,
                            topic="Artificial Intelligence",
                            model=GROQ_MODEL,
                            article_count=len(
                                st.session_state.news
                            ),
                            newsletter=st.session_state.newsletter,
                            pdf_path=st.session_state.pdf_path,
                        )
                        db.trigger_dashboard_refresh(
                            notification=(
                                "📰 New newsletter added "
                                "to history."
                            ),
                            refresh_type="newsletter",
                        )
                        st.session_state.history_refresh = True

                    st.toast(
                        (
                            "📄 PDF generated successfully.\n"
                            f"{st.session_state.pdf_name}"
                        ),
                        icon="✅",
                    )

                except Exception as e:

                    handle_error(
                        e,
                        "Failed to generate PDF."
                    )

        # =====================================================
        # Download PDF
        # =====================================================

        with right_col:

            if st.session_state.pdf_path:

                try:

                    if not st.session_state.pdf_path:

                        st.warning(
                            "No PDF available."
                        )

                    else:
                        with open(
                            st.session_state.pdf_path,
                            "rb",
                            ) as pdf_file:

                                download_clicked = (
                                    st.download_button(
                                        label="⬇ Download PDF",
                                        data=pdf_file,
                                        file_name=(
                                            st.session_state.pdf_name
                                        ),
                                        mime="application/pdf",
                                        key="download_pdf_btn",
                                        width="stretch",
                                    )
                                )

                                if (
                                    download_clicked
                                    and not st.session_state.download_started
                                ):

                                    st.session_state.download_started = True

                                    st.toast(
                                        "⬇ PDF download started.",
                                        icon="📄",
                                    )

                except Exception as e:

                    handle_error(
                        e,
                        "Unable to read PDF."
                    )

            else:

                st.info(
                    "Generate a PDF to enable download."
                )

        st.divider()

        # =====================================================
        # Email Newsletter
        # =====================================================

        st.subheader(
            "📧 Email Newsletter"
        )

        st.caption(
            "Send today's newsletter to all active subscribers."
        )

        if st.button(
            "📧 Send Newsletter",
            key="send_newsletter_btn",
            type="primary",
            width="stretch",
        ):

            if not st.session_state.pdf_path:

                st.warning(
                    "Please generate the PDF first."
                )

            else:

                subscribers = db.get_active_subscribers()

                if not subscribers:

                    st.warning(
                        "No active subscribers found."
                    )

                else:

                    sender = EmailSender()

                    total = len(subscribers)

                    progress = st.progress(0)

                    status = st.empty()

                    success_count = 0

                    failed = []

                    with st.spinner(
                        "Sending newsletters..."
                    ):
                        for index, subscriber in enumerate(
                            subscribers,
                            start=1,
                        ):

                            

                            status.info(
                                f"Sending email {index} of {total} : \n\n"
                                f"{subscriber['email']}"
                            )

                            success = sender.send_email(
                                receiver_email=subscriber["email"],
                                subject="AI Tech News Daily",
                                body="""
Hello,

Please find today's AI Tech News Daily newsletter attached.

Thank you for subscribing to AI Tech News Daily.

Regards,
AI Tech News Daily Team
""",
                                pdf_path=st.session_state.pdf_path,
                            )
                            
                            if success:
                                success_count += 1

                            else:

                                failed.append(
                                    {
                                        "email": subscriber["email"],
                                        "error":"Unable to send email.",
                                    }
                                )

                            progress.progress(
                                index / total
                            )

                    progress.empty()
                    status.empty()


                    delivery_status = "Failed"

                    if success_count > 0:

                        if len(failed) == 0:

                            delivery_status = "Success"

                        else:

                            delivery_status = "Partial Success"

                    db.save_delivery_status(
                        mode="Manual",
                        status=delivery_status,
                        emails_sent=success_count,
                        emails_failed=len(failed),
                    )
                    
                    st.divider()
                    # =====================================================
                    # Summary
                    # =====================================================

                    if success_count > 0:

                        st.toast(
                            (
                                f"📧 Newsletter sent to "
                                f"{success_count} subscriber(s)."
                            ),
                            icon="✅",
                        )

                    if failed:

                        st.warning(
                            f"⚠ Failed to send newsletter to "
                            f"{len(failed)} subscriber(s)."
                        )

                        with st.expander(
                            "View Failed Emails",
                            expanded=False,
                        ):

                            for item in failed:

                                st.error(
                                    item["email"]
                                )

                                st.caption(
                                    item["error"]
                                )

                    if (
                        success_count == total
                        and total > 0
                    ):

                        st.balloons()
                        st.toast(
                            "🎉 Newsletter delivery completed.",
                            icon="🎉",
                        )

                    if success_count > 0:

                        db.trigger_dashboard_refresh(
                            notification=(
                                f"📧 Newsletter sent to "
                                f"{success_count} subscriber(s)."
                            ),
                            refresh_type="newsletter",
                        )

    else:

        st.info(
            "Generate a newsletter to preview, "
            "download and send it."
        )