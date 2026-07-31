"""
Configuration settings for the AI Tech News application.
"""

from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()
# ==============================
# Project Paths
# ==============================

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "subscribers.db"

GENERATED_DIR = BASE_DIR / "generated"
PDF_DIR = GENERATED_DIR / "pdfs"
NEWSLETTER_DIR = GENERATED_DIR / "newsletters"


# ==============================
# Subscriber Settings
# ==============================

DEFAULT_SUBSCRIBER_STATUS = "Active"


# ==============================
# Date & Time Format
# ==============================

DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"


# ==============================
# Application
# ==============================

APP_NAME = "AI Tech News Daily"



# Default Newsletter Settings
DEFAULT_NEWS_TOPIC = "Artificial Intelligence"
DEFAULT_MAX_RESULTS = 10

# API Keys
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Models
GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "llama-3.3-70b-versatile"
)



SMTP_SERVER = os.getenv(
    "SMTP_SERVER"
)

SMTP_PORT = int(
    os.getenv(
        "SMTP_PORT",
        587,
    )
)

EMAIL_ADDRESS = os.getenv(
    "EMAIL_ADDRESS"
)

EMAIL_PASSWORD = os.getenv(
    "EMAIL_PASSWORD"
)

AUTO_HOUR = int(
    os.getenv(
        "AUTO_HOUR",
        9,
    )
)

AUTO_MINUTE = int(
    os.getenv(
        "AUTO_MINUTE",
        0,
    )
)


