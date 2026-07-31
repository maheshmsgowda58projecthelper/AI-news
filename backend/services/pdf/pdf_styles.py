"""
PDF Styles
"""

from reportlab.lib import colors
from reportlab.lib.enums import (
    TA_CENTER,
    TA_LEFT,
)
from reportlab.lib.styles import (
    ParagraphStyle,
    getSampleStyleSheet,
)


class PDFStyles:

    def __init__(self):

        self.styles = getSampleStyleSheet()

        self._create_styles()

    # ======================================================
    # CREATE CUSTOM STYLES
    # ======================================================

    def _create_styles(self):

        self.title_style = ParagraphStyle(

            name="TitleStyle",

            parent=self.styles["Title"],

            fontName="Helvetica-Bold",

            fontSize=24,

            leading=30,

            alignment=TA_CENTER,

            textColor=colors.HexColor("#0F172A"),

            spaceAfter=18,

        )

        self.subtitle_style = ParagraphStyle(

            name="SubTitleStyle",

            parent=self.styles["Heading2"],

            fontName="Helvetica",

            fontSize=13,

            leading=18,

            alignment=TA_CENTER,

            textColor=colors.HexColor("#475569"),

            spaceAfter=22,

        )

        self.heading_style = ParagraphStyle(

            name="HeadingStyle",

            parent=self.styles["Heading1"],

            fontName="Helvetica-Bold",

            fontSize=18,

            leading=24,

            textColor=colors.HexColor("#0F172A"),

            spaceBefore=20,

            spaceAfter=10,

        )

        self.sub_heading_style = ParagraphStyle(

            name="SubHeadingStyle",

            parent=self.styles["Heading2"],

            fontName="Helvetica-Bold",

            fontSize=14,

            leading=18,

            textColor=colors.HexColor("#1D4ED8"),

            spaceBefore=10,

            spaceAfter=6,

        )

        self.card_title_style = ParagraphStyle(

            name="CardTitleStyle",

            parent=self.styles["Heading2"],

            fontName="Helvetica-Bold",

            fontSize=15,

            leading=20,

            textColor=colors.HexColor("#111827"),

            spaceBefore=12,

            spaceAfter=8,

        )

        self.body_style = ParagraphStyle(

            name="BodyStyle",

            parent=self.styles["BodyText"],

            fontName="Helvetica",

            fontSize=10.5,

            leading=18,

            alignment=TA_LEFT,

            textColor=colors.HexColor("#1F2937"),

            spaceAfter=8,

        )

        self.metadata_style = ParagraphStyle(

            name="MetadataStyle",

            parent=self.styles["BodyText"],

            fontName="Helvetica",

            fontSize=11,

            leading=18,

            alignment=TA_LEFT,

            textColor=colors.HexColor("#374151"),

            spaceAfter=6,

        )

        self.takeaway_style = ParagraphStyle(

            name="TakeawayStyle",

            parent=self.styles["BodyText"],

            fontName="Helvetica",

            fontSize=11,

            leading=18,

            leftIndent=18,

            bulletIndent=8,

            textColor=colors.HexColor("#1F2937"),

            spaceAfter=6,

        )

        self.center_style = ParagraphStyle(

            name="CenterStyle",

            parent=self.styles["BodyText"],

            fontName="Helvetica",

            fontSize=11,

            leading=18,

            alignment=TA_CENTER,

            textColor=colors.HexColor("#374151"),

            spaceAfter=8,

        )

        self.footer_style = ParagraphStyle(

            name="FooterStyle",

            parent=self.styles["Normal"],

            fontName="Helvetica",

            fontSize=8,

            alignment=TA_CENTER,

            textColor=colors.grey,

        )

        self.hyperlink_style = ParagraphStyle(

            name="HyperlinkStyle",

            parent=self.styles["BodyText"],

            fontName="Helvetica-Bold",

            fontSize=11,

            alignment=TA_CENTER,

            textColor=colors.HexColor("#2563EB"),

            spaceAfter=8,
            wordWrap="CJK",

            splitLongWords=True,
  
        )

        self.small_center_style = ParagraphStyle(

            name="SmallCenterStyle",

            parent=self.styles["BodyText"],

            fontName="Helvetica",

            fontSize=9,

            leading=14,

            alignment=TA_CENTER,

            textColor=colors.HexColor("#6B7280"),

        )