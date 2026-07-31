"""
Application Logger
"""

import logging
from pathlib import Path


# ==========================================================
# Log Directory
# ==========================================================

LOG_DIRECTORY = Path("logs")

LOG_DIRECTORY.mkdir(
    exist_ok=True,
)

LOG_FILE = (
    LOG_DIRECTORY
    / "app.log"
)


# ==========================================================
# Logger
# ==========================================================

logger = logging.getLogger(
    "ai_news_app"
)

logger.setLevel(
    logging.INFO
)


# Avoid duplicate handlers
if not logger.handlers:

    formatter = logging.Formatter(
        (
            "%(asctime)s | "
            "%(levelname)s | "
            "%(filename)s | "
            "%(funcName)s | "
            "%(message)s"
        )
    )

    file_handler = logging.FileHandler(
        LOG_FILE,
        encoding="utf-8",
    )

    file_handler.setFormatter(
        formatter
    )

    logger.addHandler(
        file_handler
    )