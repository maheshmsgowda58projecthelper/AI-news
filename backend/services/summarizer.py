"""
Generate AI newsletter using Groq.
"""

from pathlib import Path

from groq import Groq

from backend.config import (
    GROQ_API_KEY,
    GROQ_MODEL,
)

from backend.utilities.logger import (
    logger,
)


# ==========================================================
# PROMPT FILE
# ==========================================================

PROMPT_PATH = (
    Path(__file__)
    .resolve()
    .parents[2]
    / "prompts"
    / "newsletter_prompt.txt"
)


# ==========================================================
# NEWSLETTER GENERATOR
# ==========================================================

class NewsletterGenerator:

    def __init__(self):

        if not GROQ_API_KEY:

            raise ValueError(
                "GROQ_API_KEY not found in .env"
            )

        self.client = Groq(

            api_key=GROQ_API_KEY,

        )

        self.system_prompt = (
            PROMPT_PATH.read_text(
                encoding="utf-8",
            )
        )

    # ======================================================
    # FORMAT ARTICLES
    # ======================================================

    def _prepare_articles(

        self,

        news_articles,

    ):

        formatted_articles = []

        for index, article in enumerate(

            news_articles,

            start=1,

        ):

            title = article.get(

                "title",

                "No Title",

            )

            content = article.get(

                "content",

                "",

            )

            url = article.get(

                "url",

                "",

            )

            if not content:

                content = article.get(

                    "description",

                    "",

                )

            content = content[:1200]

            formatted_articles.append(

                f"""
==================================================
ARTICLE {index}
==================================================

Title:
{title}

Content:
{content}

Source:
{url}
"""

            )

        return "\n\n".join(

            formatted_articles,

        )
    # ======================================================
    # GENERATE NEWSLETTER
    # ======================================================

    def generate(

        self,

        news_articles,

    ):

        if not news_articles:

            logger.warning(

                "No news articles received."

            )

            return None

        user_prompt = self._prepare_articles(

            news_articles,

        )

        try:

            logger.info(

                "Generating newsletter using Groq."

            )

            response = (

                self.client.chat.completions.create(

                    model=GROQ_MODEL,

                    messages=[

                        {

                            "role": "system",

                            "content": self.system_prompt,

                        },

                        {

                            "role": "user",

                            "content": user_prompt,

                        },

                    ],

                    temperature=0.3,

                    max_tokens=3000,

                )

            )

            if not response.choices:

                logger.error(

                    "Groq returned no choices."

                )

                return None

            newsletter = (

                response.choices[0]

                .message

                .content

            )

            if newsletter is None:

                logger.error(

                    "Groq returned an empty response."

                )

                return None

            newsletter = newsletter.strip()

            if newsletter == "":

                logger.error(

                    "Newsletter is empty."

                )

                return None

            logger.info(

                "Newsletter generated successfully."

            )

            return self._clean_response(

                newsletter,

            )

        except Exception:

            logger.exception(

                "Newsletter generation failed."

            )

            return None
        
    # ======================================================
    # CLEAN RESPONSE
    # ======================================================

    def _clean_response(

        self,

        newsletter,

    ):

        if not newsletter:

            return ""

        newsletter = newsletter.replace(

            "\r",

            "",

        )

        newsletter = newsletter.replace(

            "### ",

            "",

        )

        newsletter = newsletter.replace(

            "## ",

            "",

        )

        newsletter = newsletter.replace(

            "# ",

            "",

        )

        newsletter = newsletter.replace(

            "**",

            "",

        )

        newsletter = newsletter.replace(

            "__",

            "",

        )

        newsletter = newsletter.replace(

            "`",

            "",

        )

        newsletter = newsletter.replace(

            "\t",

            " ",

        )

        while "\n\n\n" in newsletter:

            newsletter = newsletter.replace(

                "\n\n\n",

                "\n\n",

            )

        newsletter = newsletter.strip()

        logger.info(

            "Newsletter cleaned successfully."

        )

        return newsletter   