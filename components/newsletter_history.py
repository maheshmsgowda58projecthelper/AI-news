import os

import pandas as pd
import streamlit as st
from backend.utilities.error_handler import (
    handle_error,
)

def show_newsletter_history(db):
    """
    Display newsletter history.
    """

    st.subheader("📚 Newsletter History")

    newsletters = db.get_all_newsletters()

    if not newsletters:

        st.info(
            "No newsletters have been generated yet."
        )

        return

    df = pd.DataFrame(
        newsletters,
        columns=newsletters[0].keys(),
    )

    st.caption(
        f"Total Newsletters : {len(df)}"
    )

    search_col, sort_col, date_col = st.columns(
        [2.5, 1.2, 1.3]
    )

    with search_col:

        search_text = st.text_input(
            "🔍 Search by Title",
            placeholder="Enter newsletter title...",
        )

    with sort_col:

        sort_order = st.selectbox(
            "↕ Sort",
            [
                "Newest First",
                "Oldest First",
            ],
        )

    with date_col:

        filter_date = st.date_input(
            "📅 Date",
            value=None,
        )
        
    # =====================================================
    # Search
    # =====================================================

    if search_text:

        df = df[
            df["title"]
            .str.contains(
                search_text,
                case=False,
                na=False,
            )
        ]

    # =====================================================
    # Sort
    # =====================================================

    df["created_at"] = pd.to_datetime(
        df["created_at"]
    )

    if sort_order == "Newest First":

        df = df.sort_values(
            "created_at",
            ascending=False,
        )

    else:

        df = df.sort_values(
            "created_at",
            ascending=True,
        )

    # =====================================================
    # Date Filter
    # =====================================================

    if filter_date:

        df["created_date"] = (
            df["created_at"]
            .dt.date
        )

        df = df[
            df["created_date"]
            == filter_date
        ]
    st.divider()

    if df.empty:

        st.warning(
            "No newsletters found."
        )

        return

    st.divider()

    for _, row in df.iterrows():

        formatted_date = (
            row["created_at"]
            .strftime(
                "%d %b %Y • %H:%M"
            )
        )

        with st.expander(
            (
                f"📰 {row['title']} "
                f"({formatted_date})"
            ),
            expanded=False,
        ):

            info1, info2, info3 = st.columns(
                3
            )

            with info1:

                st.metric(
                    "📰 Topic",
                    row["topic"],
                )

            with info2:

                st.metric(
                    "🤖 Model",
                    row["model"],
                )

            with info3:

                st.metric(
                    "📄 Articles",
                    row["article_count"],
                )

            st.divider()

            st.text_area(
                "Newsletter",
                value=row["newsletter"],
                height=350,
                disabled=True,
                key=f"newsletter_{row['id']}",
            )

            st.divider()

            left, right = st.columns( [2,1] )

            with left:
                
                pdf_path = row["pdf_path"]
                
                if (
                    pdf_path
                    and os.path.exists(row["pdf_path"])
                ):

                    try:
                        
                        with open(
                            row["pdf_path"],
                            "rb",
                        ) as pdf_file:

                            st.download_button(
                                "📄 Download PDF",
                                data=pdf_file,
                                file_name=os.path.basename(
                                    pdf_path
                                ),
                                mime="application/pdf",
                                key=f"pdf_{row['id']}",
                                width="stretch",
                            )
                    except OSError as e:

                        handle_error(
                            e,
                            "Unable to open PDF."
                        )

            with right:

                if st.button(
                    "🗑 Delete",
                    key=f"delete_{row['id']}",
                    type="secondary",
                    width="stretch",
                ):

                    try:
                        
                    
                        deleted = db.delete_newsletter(
                            row["id"]
                        )

                    except Exception as e:

                        handle_error(
                            e,
                            "Unable to delete newsletter."
                        )

                        return

                    if deleted:

                        db.trigger_dashboard_refresh(
                            notification=(
                                "🗑 Newsletter deleted "
                                "successfully."
                            ),
                            refresh_type="newsletter",
                        )

                        st.toast(
                            "🗑 Newsletter deleted successfully.",
                            icon="🗑",
                        )
                    else:
                        
                        st.error(
                            "Unable to delete newsletter."
                        )

                    st.rerun()