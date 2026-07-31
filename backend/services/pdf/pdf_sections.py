"""
PDF Sections
"""

from reportlab.platypus import (
    Paragraph,
    PageBreak,
)

from backend.services.pdf.pdf_utils import (
    add_divider,
    add_paragraph,
    add_space,
    article_count,
    create_link,
    current_date,
    current_time,
)

from backend.services.pdf.pdf_config import (
    APP_NAME,
    AUTHOR_NAME,
    AUTHOR_ROLE,
    WEBSITE_URL,
    GITHUB_URL,
)


class PDFSections:

    def __init__(

        self,

        styles,

    ):

        self.styles = styles

    # ======================================================
    # COVER PAGE
    # ======================================================

    def add_cover_page(

        self,

        story,

        parsed_data,

    ):

        story.append(

            Paragraph(

                "🤖 AI TECH NEWS DAILY",

                self.styles.title_style,

            )

        )

        story.append(

            Paragraph(

                "Daily Artificial Intelligence Newsletter",

                self.styles.subtitle_style,

            )

        )

        add_divider(

            story,

        )

        add_space(

            story,

            10,

        )

        add_paragraph(

            story,

            f"<b>Generated On :</b> {current_date()}",

            self.styles.metadata_style,

        )

        add_paragraph(

            story,

            f"<b>Generated At :</b> {current_time()}",

            self.styles.metadata_style,

        )

        add_paragraph(

            story,

            "<b>Topic :</b> Artificial Intelligence",

            self.styles.metadata_style,

        )

        add_paragraph(

            story,

            f"<b>Articles :</b> {article_count(parsed_data['articles'])}",

            self.styles.metadata_style,

        )

        add_space(

            story,

            12,

        )

        add_divider(

            story,

        )

        add_space(

            story,

            20,

        )

    # ======================================================
    # TODAY'S OVERVIEW
    # ======================================================

    def add_overview(

        self,

        story,

        overview,

    ):

        if not overview:

            return

        story.append(

            Paragraph(

                "TODAY'S OVERVIEW",

                self.styles.heading_style,

            )

        )

        add_divider(

            story,

        )

        add_paragraph(

            story,

            overview,

            self.styles.body_style,

        )

        add_space(

            story,

            15,

        )

    # ======================================================
    # NEWS CARD
    # ======================================================

    def add_news_card(

        self,

        story,

        article,

        index,

    ):

        story.append(

            Paragraph(

                f"📰 Article {index}",

                self.styles.card_title_style,

            )

        )

        add_divider(

            story,

        )

        if article.get(

            "title",

        ):

            story.append(

                Paragraph(

                    "<b>Title</b>",

                    self.styles.sub_heading_style,

                )

            )

            add_paragraph(

                story,

                article["title"],

                self.styles.body_style,

            )

        if article.get(

            "summary",

        ):

            story.append(

                Paragraph(

                    "<b>Summary</b>",

                    self.styles.sub_heading_style,

                )

            )

            add_paragraph(

                story,

                article["summary"],

                self.styles.body_style,

            )
            

        if article.get(

            "why_it_matters",

        ):

            story.append(

                Paragraph(

                    "<b>Why it Matters</b>",

                    self.styles.sub_heading_style,

                )

            )

            add_paragraph(

                story,

                article["why_it_matters"],

                self.styles.body_style,

            )

        if article.get(

            "source",

        ):

            story.append(

                Paragraph(

                    "<b>Source</b>",

                    self.styles.sub_heading_style,

                )

            )

            story.append(

                Paragraph(

                    create_link(

                        article["source"],

                        article["source"],

                    ),

                    self.styles.hyperlink_style,

                )

            )

        add_space(

            story,

            16,

        )

        add_divider(

            story,

        )

        add_space(

            story,

            15,

        )


    # ======================================================
    # KEY TAKEAWAYS
    # ======================================================

    def add_takeaways(

        self,

        story,

        takeaways,

    ):

        if not takeaways:

            return

        story.append(

            Paragraph(

                "KEY TAKEAWAYS",

                self.styles.heading_style,

            )

        )

        add_divider(

            story,

        )

        for takeaway in takeaways:

            add_paragraph(

                story,

                f"• {takeaway}",

                self.styles.takeaway_style,

            )

        add_space(

            story,

            15,

        )

    # ======================================================
    # CONCLUSION
    # ======================================================

    def add_conclusion(

        self,

        story,

        conclusion,

    ):

        if not conclusion:

            return

        story.append(

            Paragraph(

                "CONCLUSION",

                self.styles.heading_style,

            )

        )

        add_divider(

            story,

        )

        add_paragraph(

            story,

            conclusion,

            self.styles.body_style,

        )

        add_space(

            story,

            20,

        )

    # ======================================================
    # END PAGE
    # ======================================================

    def add_end_page(

        self,

        story,

    ):

        story.append(

            PageBreak(),

        )

        story.append(

            Paragraph(

                "Thank You",

                self.styles.title_style,

            )

        )

        add_space(

            story,

            15,

        )

        story.append(

            Paragraph(

                "Thank you for reading today's AI Tech News Daily.",

                self.styles.center_style,

            )

        )

        add_space(

            story,

            10,

        )

        story.append(

            Paragraph(

                "Prepared By",

                self.styles.center_style,

            )

        )

        story.append(

            Paragraph(

                f"<b>{AUTHOR_NAME}</b>",

                self.styles.center_style,

            )

        )

        story.append(

            Paragraph(

                AUTHOR_ROLE,

                self.styles.center_style,

            )

        )

        add_space(

            story,

            18,

        )

        story.append(

            Paragraph(

                "Connect With Us",

                self.styles.center_style,

            )

        )

        add_space(

            story,

            6,

        )

        story.append(

            Paragraph(

                "Our Website",

                self.styles.center_style,

            )

        )

        story.append(

            Paragraph(

                create_link(

                    WEBSITE_URL,

                    WEBSITE_URL,

                ),

                self.styles.hyperlink_style,

            )

        )

        add_space(

            story,

            10,

        )

        story.append(

            Paragraph(

                "GitHub Profile",

                self.styles.center_style,

            )

        )

        story.append(

            Paragraph(

                create_link(

                    GITHUB_URL,

                    GITHUB_URL,

                ),

                self.styles.hyperlink_style,

            )

        )

        add_space(

            story,

            20,

        )

        story.append(

            Paragraph(

                f"© {APP_NAME}",

                self.styles.small_center_style,

            )

        )