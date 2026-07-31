"""
Subscriber Management
"""

import pandas as pd
import streamlit as st
from backend.utilities.error_handler import (
    handle_error,
)

def show_subscribers(db):
    """
    Display subscriber management page.
    """

    # =====================================================
    # Session State
    # =====================================================

    if "delete_subscriber_id" not in st.session_state:
        st.session_state.delete_subscriber_id = None

    # =====================================================
    # Load Subscribers
    # =====================================================

    subscribers = db.get_all_subscribers()

    st.subheader("👥 Subscribers")
    
    total_subscribers = db.count_subscribers()
    
    metric1, metric2 = st.columns(
        2
    )

    with metric1:

        st.metric(
            "Total Subscribers",
            total_subscribers,
        )

    with metric2:

        st.metric(
            "Active Subscribers",
            len(
                [
                    row
                    for row in subscribers
                    if row["status"] == "Active"
                ]
            ),
        )

    st.divider()

    # =====================================================
    # Empty State
    # =====================================================

    if not subscribers:

        st.info("No subscribers found.")


    # =====================================================
    # DataFrame
    # =====================================================

    df = pd.DataFrame(
        [dict(row) for row in subscribers]
    )

    # =====================================================
    # Search
    # =====================================================

    search = st.text_input(
        "🔍 Search Subscriber",
        placeholder="Search by name or email...",
    )

    if search.strip():

        results = db.search_subscribers(
            search.strip()
        )

        df = pd.DataFrame(
            [dict(row) for row in results]
        )

    st.divider()

    # =====================================================
    # Subscriber Table
    # =====================================================

    st.subheader("Subscriber List")

    if df.empty:

        st.info("No subscribers found.")

    else:

        # ---------------- Header ---------------- #

        col1, col2, col3, col4, col5 = st.columns(
            [2.3, 3.3, 2.2, 1.5, 1.5]
        )

        with col1:
            st.markdown("**Name**")

        with col2:
            st.markdown("**Email**")

        with col3:
            st.markdown("**Date**")

        with col4:
            st.markdown("**Status**")

        with col5:
            st.markdown("**Action**")

        st.divider()

        # =====================================================
        # Render Subscriber Table
        # =====================================================
        for _, row in df.iterrows():

            col1, col2, col3, col4, col5 = st.columns(
                [2.3, 3.3, 2.2, 1.5, 1.5]
            )

            with col1:
                st.write(
                    row["full_name"]
                )

            with col2:
                st.caption(
                    row["email"]
                )

            with col3:

                date_value = (
                    row.get("subscribed_at")
                    or row.get("created_at")
                    or "-"
                )

                st.write(date_value)

            with col4:
                status = row["status"]
                
                if status == "Active":

                    st.success(status)

                elif status == "Inactive":
                    st.warning(status)
                else:
                    st.info(status)

            with col5:

                if st.session_state.delete_subscriber_id != row["id"]:

                    if st.button(
                        "🗑 Remove",
                        key=f"remove_{row['id']}",
                        width="stretch",
                    ):

                        st.session_state.delete_subscriber_id = row["id"]

                        st.rerun()

                else:

                    st.warning(
                        "Confirm Delete?"
                    )

                    confirm_col, cancel_col = st.columns(2)

                    with confirm_col:

                        if st.button(
                            "✅ Yes",
                            key=f"confirm_{row['id']}",
                            width="stretch",
                        ):

                            try:
                            
                                db.delete_subscriber(
                                    row["id"]
                                )
                                
                            except Exception as e:
                                handle_error(
                                        e,
                                        "Unable to delete subscriber."
                                    )
                                st.session_state.delete_subscriber_id = None
                                return

                            st.session_state.delete_subscriber_id = None

                            db.trigger_dashboard_refresh(
                                notification=(
                                    f"👤 {row['full_name']} "
                                    "removed successfully."
                                ),
                                refresh_type="subscriber",
                            )

                            st.toast(
                                f"{row['full_name']} removed successfully."
                            )

                            st.rerun()

                    with cancel_col:

                        if st.button(
                            "❌ No",
                            key=f"cancel_{row['id']}",
                            width="stretch",
                        ):

                            st.session_state.delete_subscriber_id = None

                            st.rerun()

            st.divider()

    # =====================================================
    # Add Subscriber
    # =====================================================

    st.subheader("➕ Add Subscriber")
    st.caption(
        "Add a new subscriber to receive future newsletters."
    )

    left_col, right_col = st.columns(2)

    with left_col:

        name = st.text_input(
            "Full Name",
            key="add_name",
        )

    with right_col:

        email = st.text_input(
            "Email",
            key="add_email",
        )
               
    if st.button(
        "➕ Add Subscriber",
        width="stretch",
    ):

        if not name.strip():

            st.warning(
                "Please enter subscriber name."
            )

        elif not email.strip():

            st.warning(
                "Please enter email address."
            )

        else:

            try:
                
                success, message = db.add_subscriber(
                    name.strip(),
                    email.strip(),
                )
            
            except Exception as e:

                handle_error(
                        e,
                        "Unable to add subscriber."
                    )

                return

            if success:

                db.trigger_dashboard_refresh(
                    notification=(
                        f"👤 {name.strip()} "
                        "added successfully."
                    ),
                    refresh_type="subscriber",
                )

                st.toast(
                    message,
                    icon="✅",
                )

                st.rerun()
            else:

                st.error(message)

    st.divider()

    # =====================================================
    # Export CSV
    # =====================================================

    csv =( 
        db.export_dataframe()
        .to_csv(
            index=False,
        )
        .encode("utf-8")
    )

    st.download_button(
        label="📤 Export CSV",
        data=csv,
        file_name="subscribers.csv",
        mime="text/csv",
        width="stretch",
    )



    st.divider()

    # =====================================================
    # Summary
    # =====================================================

    st.success(
        f"Total Subscribers : {total_subscribers}"
    )