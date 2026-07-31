import streamlit as st


def show_news_preview(news):

    st.subheader("📰 Latest News")

    if not news:
        st.info("No news found.")
        return

    for index, article in enumerate(news, start=1):

        st.markdown(f"### {index}. {article.get('title', 'No Title')}")

        st.write(article.get("content", "No content available."))

        if article.get("url"):
            st.markdown(f"🔗 {article['url']}")

        st.divider()


def show_newsletter(newsletter):

    st.subheader("🤖 AI Generated Newsletter")

    st.caption(
        "Preview the generated newsletter before creating the PDF."
    )

    st.text_area(
        "Newsletter",
        value=newsletter,
        height=450,
        disabled=True,
    )