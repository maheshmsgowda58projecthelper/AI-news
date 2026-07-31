"""
PDF Newsletter Parser
"""

import re


class PDFParser:

    def parse(

        self,

        newsletter,

    ):

        if not newsletter:

            return {

                "overview": "",

                "articles": [],

                "takeaways": [],

                "conclusion": "",

            }

        newsletter = newsletter.replace(

            "\r",

            "",

        ).strip()

        return {

            "overview": self._parse_overview(

                newsletter,

            ),

            "articles": self._parse_articles(

                newsletter,

            ),

            "takeaways": self._parse_takeaways(

                newsletter,

            ),

            "conclusion": self._parse_conclusion(

                newsletter,

            ),

        }

    # ======================================================
    # TODAY'S OVERVIEW
    # ======================================================

    def _parse_overview(

        self,

        newsletter,

    ):

        pattern = (

            r"TODAY'S OVERVIEW"

            r"(.*?)"

            r"NEWS ARTICLE"

        )

        match = re.search(

            pattern,

            newsletter,

            re.DOTALL | re.IGNORECASE,

        )

        if not match:

            return ""

        return match.group(

            1,

        ).strip()

    # ======================================================
    # NEWS ARTICLES
    # ======================================================

    def _parse_articles(

        self,

        newsletter,

    ):

        article_pattern = (

            r"NEWS ARTICLE"

            r"(.*?)"

            r"(?=NEWS ARTICLE|KEY TAKEAWAYS)"

        )

        article_blocks = re.findall(

            article_pattern,

            newsletter,

            re.DOTALL | re.IGNORECASE,

        )

        articles = []

        for block in article_blocks:

            article = {

                "title": self._extract_field(

                    block,

                    "Title",

                ),

                "summary": self._extract_field(

                    block,

                    "Summary",

                ),

                "why_it_matters": self._extract_field(

                    block,

                    "Why it Matters",

                ),

                "source": self._extract_field(

                    block,

                    "Source",

                ),

            }

            articles.append(

                article,

            )

        return articles

    # ======================================================
    # KEY TAKEAWAYS
    # ======================================================

    def _parse_takeaways(

        self,

        newsletter,

    ):

        pattern = (

            r"KEY TAKEAWAYS"

            r"(.*?)"

            r"CONCLUSION"

        )

        match = re.search(

            pattern,

            newsletter,

            re.DOTALL | re.IGNORECASE,

        )

        if not match:

            return []

        section = match.group(

            1,

        ).strip()

        takeaways = []

        for line in section.splitlines():

            line = line.strip()

            if not line:

                continue

            takeaways.append(

                line,

            )

        return takeaways

    # ======================================================
    # CONCLUSION
    # ======================================================

    def _parse_conclusion(

        self,

        newsletter,

    ):

        pattern = (

            r"CONCLUSION"

            r"(.*)"

        )

        match = re.search(

            pattern,

            newsletter,

            re.DOTALL | re.IGNORECASE,

        )

        if not match:

            return ""

        return match.group(

            1,

        ).strip()

    # ======================================================
    # EXTRACT FIELD
    # ======================================================

    def _extract_field(

        self,

        text,

        field_name,

    ):

        fields = [

            "Title",

            "Summary",

            "Why it Matters",

            "Source",

        ]

        current = fields.index(

            field_name,

        )

        if current == len(

            fields,

        ) - 1:

            pattern = (

                rf"{field_name}:"

                rf"(.*)"

            )

        else:

            next_field = fields[

                current + 1

            ]

            pattern = (

                rf"{field_name}:"

                rf"(.*?)"

                rf"{next_field}:"

            )

        match = re.search(

            pattern,

            text,

            re.DOTALL | re.IGNORECASE,

        )

        if not match:

            return ""

        return match.group(

            1,

        ).strip()