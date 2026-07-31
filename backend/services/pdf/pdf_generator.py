"""
Professional PDF Generator
"""

from datetime import datetime
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    PageBreak,
    SimpleDocTemplate,
)

from backend.config import PDF_DIR
from backend.utilities.logger import logger

from backend.services.pdf.pdf_parser import PDFParser
from backend.services.pdf.pdf_sections import PDFSections
from backend.services.pdf.pdf_styles import PDFStyles
from backend.services.pdf.pdf_utils import (
    draw_footer,
    draw_header,
)

from backend.services.pdf.pdf_config import (
    APP_NAME,
)


class PDFGenerator:

    def __init__(

        self,

    ):

        self.styles = PDFStyles()

        self.parser = PDFParser()

        self.sections = PDFSections(

            self.styles,

        )

    # ======================================================
    # GENERATE PDF
    # ======================================================

    def generate(

        self,

        newsletter,

        filename=None,

    ):

        try:

            parsed_data = self.parser.parse(

                newsletter,

            )

            PDF_DIR.mkdir(

                parents=True,

                exist_ok=True,

            )

            if filename:

                pdf_filename = filename

            else:

                pdf_filename = (

                    f"newsletter_"

                    f"{datetime.now().strftime('%Y%m%d_%H%M%S')}"

                    ".pdf"

                )

            pdf_path = PDF_DIR / pdf_filename

            doc = SimpleDocTemplate(

                str(

                    pdf_path,

                ),

                pagesize=A4,

                rightMargin=40,

                leftMargin=40,

                topMargin=55,

                bottomMargin=45,

                title=APP_NAME,

                author="Mahesh M S Gowda",

            )

            story = []

            self.sections.add_cover_page(

                story,

                parsed_data,

            )

            self.sections.add_overview(

                story,

                parsed_data.get(

                    "overview",

                    "",

                ),

            )

            for index, article in enumerate(

                parsed_data.get(

                    "articles",

                    [],

                ),

                start=1,

            ):

                self.sections.add_news_card(

                    story,

                    article,

                    index,

                )

            self.sections.add_takeaways(

                story,

                parsed_data.get(

                    "takeaways",

                    [],

                ),

            )

            self.sections.add_conclusion(

                story,

                parsed_data.get(

                    "conclusion",

                    "",

                ),

            )

            self.sections.add_end_page(

                story,

            )

            doc.build(

                story,

                onFirstPage=self._draw_page,

                onLaterPages=self._draw_page,

            )

            logger.info(

                f"PDF generated successfully: {pdf_path}",

            )

            return pdf_path

        except Exception as e:

            logger.exception(

                f"Error generating PDF: {e}",

            )

            raise

    # ======================================================
    # DRAW PAGE
    # ======================================================

    def _draw_page(

        self,

        canvas,

        doc,

    ):

        draw_header(

            canvas,

            doc,

        )

        draw_footer(

            canvas,

            doc,

        )