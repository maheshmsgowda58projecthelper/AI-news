"""
PDF Utility Functions
"""

from datetime import datetime

from reportlab.lib import colors
from reportlab.platypus import (
    HRFlowable,
    Paragraph,
    Spacer,
)

from backend.services.pdf.pdf_config import (
    APP_NAME,
    AUTHOR_NAME,
    AUTHOR_ROLE,
    WEBSITE_URL,
    GITHUB_URL,
)


# ==========================================================
# HEADER
# ==========================================================

def draw_header(

    canvas,

    doc,

):

    canvas.saveState()

    canvas.setFont(

        "Helvetica-Bold",

        10,

    )

    canvas.drawString(

        40,

        810,

        APP_NAME,

    )

    canvas.setFont(

        "Helvetica",

        9,

    )

    canvas.drawRightString(

        555,

        810,

        datetime.now().strftime(

            "%d %b %Y",

        ),

    )

    canvas.setStrokeColor(

        colors.HexColor("#CBD5E1"),

    )

    canvas.line(

        40,

        804,

        555,

        804,

    )

    canvas.restoreState()


# ==========================================================
# FOOTER
# ==========================================================

def draw_footer(

    canvas,

    doc,

):

    canvas.saveState()

    canvas.setStrokeColor(

        colors.HexColor("#CBD5E1"),

    )

    canvas.line(

        40,

        35,

        555,

        35,

    )

    canvas.setFont(

        "Helvetica",

        9,

    )

    canvas.drawString(

        40,

        20,

        APP_NAME,

    )

    canvas.drawRightString(

        555,

        20,

        f"Page {canvas.getPageNumber()}",

    )

    canvas.restoreState()


# ==========================================================
# DIVIDER
# ==========================================================

def add_divider(

    story,

):

    story.append(

        HRFlowable(

            width="100%",

            thickness=1,

            color=colors.HexColor("#CBD5E1"),

            spaceBefore=10,

            spaceAfter=10,

        )

    )


# ==========================================================
# SPACER
# ==========================================================

def add_space(

    story,

    height=10,

):

    story.append(

        Spacer(

            1,

            height,

        )

    )


# ==========================================================
# PARAGRAPH
# ==========================================================

def add_paragraph(

    story,

    text,

    style,

):

    if not text:

        return

    story.append(

        Paragraph(

            text.replace(

                "\n",

                "<br/>",

            ),

            style,

        )

    )


# ==========================================================
# HYPERLINK
# ==========================================================

def create_link(

    title,

    url,

):

    return (

        f'<link href="{url}">'

        f"{title}"

        "</link>"

    )


# ==========================================================
# DATE
# ==========================================================

def current_date():

    return datetime.now().strftime(

        "%d %B %Y",

    )


# ==========================================================
# TIME
# ==========================================================

def current_time():

    return datetime.now().strftime(

        "%I:%M %p",

    )


# ==========================================================
# ARTICLE COUNT
# ==========================================================

def article_count(

    articles,

):

    return len(

        articles,

    )