"""
Database operations for the AI Tech News application.
"""

import sqlite3

import pandas as pd

from backend.config import (
    DATABASE_DIR,
    DATABASE_PATH,
    DEFAULT_SUBSCRIBER_STATUS,
)
from backend.utils import (
    get_current_datetime,
)

from backend.utilities.logger import (
    logger,
)

class DatabaseManager:
    """
    Handles all SQLite database operations.
    """

    def __init__(self):
        
        logger.info(
            "Initializing database."
        )

        DATABASE_DIR.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.create_tables()

        self.create_newsletter_table()

        self.create_settings_table()

    # ==========================================================
    # Connection
    # ==========================================================

    def get_connection(self):
        """
        Return a new SQLite connection.
        """

        connection = sqlite3.connect(
            DATABASE_PATH,
            check_same_thread=False,
            timeout=30,
        )

        connection.row_factory = sqlite3.Row
        connection.execute(
            "PRAGMA journal_mode=WAL;"
        )

        return connection

    # ==========================================================
    # Table Creation
    # ==========================================================

    def create_tables(self):
        """
        Create required database tables.
        """

        query = """
        CREATE TABLE IF NOT EXISTS subscribers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            subscribed_at TEXT NOT NULL,
            status TEXT NOT NULL
        );
        """

        with self.get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(query)
            connection.commit()

    # ==========================================================
    # Newsletter History Table
    # ==========================================================

    def create_newsletter_table(self):
        """
        Create newsletter history table.
        """

        query = """
        CREATE TABLE IF NOT EXISTS newsletter_history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT NOT NULL,

            topic TEXT,

            model TEXT,

            article_count INTEGER,

            newsletter TEXT NOT NULL,

            pdf_path TEXT,

            created_at TEXT NOT NULL

        );
        """

        with self.get_connection() as connection:

            cursor = connection.cursor()

            cursor.execute(query)

            connection.commit()



    # ==========================================================
    # Subscriber Operations
    # ==========================================================

    def email_exists(self, email: str) -> bool:
        """
        Check whether an email already exists.
        """

        query = """
        SELECT id
        FROM subscribers
        WHERE email = ?
        """

        with self.get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (email,))
            return cursor.fetchone() is not None

    # ==========================================================
    # Settings Table
    # ==========================================================

    def create_settings_table(self):
        """
        Create application settings table.
        """

        query = """
        CREATE TABLE IF NOT EXISTS app_settings (

            setting_key TEXT PRIMARY KEY,

            setting_value TEXT

        );
        """

        with self.get_connection() as connection:

            cursor = connection.cursor()

            cursor.execute(query)

            connection.commit()


    def add_subscriber(self, full_name: str, email: str):
        """
        Add a new subscriber.
        """

        if self.email_exists(email):
            return False, "You are already subscribed to our newsletter."

        query = """
        INSERT INTO subscribers
        (
            full_name,
            email,
            subscribed_at,
            status
        )
        VALUES (?, ?, ?, ?)
        """

        with self.get_connection() as connection:
            cursor = connection.cursor()

            cursor.execute(
                query,
                (
                    full_name,
                    email,
                    get_current_datetime(),
                    DEFAULT_SUBSCRIBER_STATUS,
                ),
            )

            connection.commit()
            logger.info(
                f"Subscriber added: {email}"
            )
            return True, "Subscription successful."

    def get_all_subscribers(self):
        """
        Return all subscribers.
        """

        query = """
        SELECT *
        FROM subscribers
        ORDER BY id DESC
        """

        with self.get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(query)
            return cursor.fetchall()

    def get_subscriber_by_email(self, email: str):
        """
        Return subscriber by email.
        """

        query = """
        SELECT *
        FROM subscribers
        WHERE email = ?
        """

        with self.get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (email,))
            return cursor.fetchone()

    def search_subscribers(self, keyword: str):
        """
        Search subscribers by name or email.
        """

        keyword = f"%{keyword}%"

        query = """
        SELECT *
        FROM subscribers
        WHERE full_name LIKE ?
        OR email LIKE ?
        ORDER BY id DESC
        """

        with self.get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (keyword, keyword))
            return cursor.fetchall()

    def update_status(self, subscriber_id: int, status: str):
        """
        Update subscriber status.
        """

        query = """
        UPDATE subscribers
        SET status = ?
        WHERE id = ?
        """

        with self.get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (status, subscriber_id))
            connection.commit()

    def delete_subscriber(self, subscriber_id: int):
        """
        Delete subscriber.
        """

        query = """
        DELETE FROM subscribers
        WHERE id = ?
        """

        with self.get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (subscriber_id,))
            connection.commit()
            logger.info(
                f"Subscriber deleted: {subscriber_id}"
            )
            
            return cursor.rowcount > 0

    def count_subscribers(self) -> int:
        """
        Return total number of subscribers.
        """

        query = """
        SELECT COUNT(*) AS total
        FROM subscribers
        """

        with self.get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(query)
            result = cursor.fetchone()

            return result["total"]

    def get_active_subscribers(self):
        """
        Return all active subscribers.
        """

        query = """
        SELECT *
        FROM subscribers
        WHERE status = 'Active'
        ORDER BY id DESC
        """

        with self.get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(query)
            return cursor.fetchall()

    # ==========================================================
    # Newsletter History
    # ==========================================================

    def save_newsletter(
        self,
        title,
        topic,
        model,
        article_count,
        newsletter,
        pdf_path=None,
    ):
        """
        Save generated newsletter.
        """

        query = """
        INSERT INTO newsletter_history
        (
            title,
            topic,
            model,
            article_count,
            newsletter,
            pdf_path,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """

        with self.get_connection() as connection:

            cursor = connection.cursor()

            cursor.execute(
                query,
                (
                    title,
                    topic,
                    model,
                    article_count,
                    newsletter,
                    pdf_path,
                    get_current_datetime(),
                ),
            )

            connection.commit()
            logger.info(
                "Newsletter saved to database."
            )
            return cursor.lastrowid


    def get_all_newsletters(self):
        """
        Return all newsletters.
        """

        query = """
        SELECT *
        FROM newsletter_history
        ORDER BY id DESC
        """

        with self.get_connection() as connection:

            cursor = connection.cursor()

            cursor.execute(query)

            return cursor.fetchall()


    def get_newsletter(
        self,
        newsletter_id,
    ):
        """
        Return one newsletter.
        """

        query = """
        SELECT *
        FROM newsletter_history
        WHERE id = ?
        """

        with self.get_connection() as connection:

            cursor = connection.cursor()

            cursor.execute(
                query,
                (
                    newsletter_id,
                ),
            )

            return cursor.fetchone()


    def delete_newsletter(
        self,
        newsletter_id,
    ):
        """
        Delete newsletter.
        """

        query = """
        DELETE FROM newsletter_history
        WHERE id = ?
        """

        with self.get_connection() as connection:

            cursor = connection.cursor()

            cursor.execute(
                query,
                (
                    newsletter_id,
                ),
            )

            connection.commit()
            logger.info(
                f"Newsletter deleted: {newsletter_id}"
            )
            return cursor.rowcount > 0


    def count_newsletters(self) -> int:
        """
        Return total newsletters.
        """

        query = """
        SELECT COUNT(*) AS total
        FROM newsletter_history
        """

        with self.get_connection() as connection:

            cursor = connection.cursor()

            cursor.execute(query)

            result = cursor.fetchone()

            return result["total"]



    # ==========================================================
    # Export
    # ==========================================================

    def export_dataframe(self):
        """
        Export subscribers as a Pandas DataFrame.
        """

        query = """
        SELECT *
        FROM subscribers
        ORDER BY id DESC
        """

        with self.get_connection() as connection:
            return pd.read_sql_query(query, connection)

    # ==========================================================
    # Application Settings
    # ==========================================================

    def save_setting(
        self,
        key,
        value,
    ):
        """
        Save or update a setting.
        """

        query = """
        INSERT OR REPLACE INTO app_settings
        (
            setting_key,
            setting_value
        )
        VALUES (?, ?)
        """

        with self.get_connection() as connection:

            cursor = connection.cursor()

            cursor.execute(
                query,
                (
                    key,
                    str(value),
                ),
            )

            connection.commit()

    # ==========================================================
    # dashboard refresh
    # ==========================================================
    def trigger_dashboard_refresh(
        self,
        notification="",
        refresh_type="general",
    ):
        """
        Trigger dashboard refresh,
        notification and refresh type.
        """

        self.save_setting(
            "dashboard_refresh",
            "1",
        )

        self.save_setting(
            "dashboard_notification",
            notification,
        )

        self.save_setting(
            "dashboard_refresh_type",
            refresh_type,
        )

    def save_delivery_status(
        self,
        mode,
        status,
        emails_sent,
        emails_failed,
    ):
        """
        Save the latest newsletter
        delivery information.
        """

        self.save_setting(
            "last_delivery_time",
            get_current_datetime(),
        )

        self.save_setting(
            "last_delivery_mode",
            mode,
        )

        self.save_setting(
            "last_delivery_status",
            status,
        )

        self.save_setting(
            "last_delivery_sent",
            emails_sent,
        )

        self.save_setting(
            "last_delivery_failed",
            emails_failed,
        )

    def get_setting(
        self,
        key,
        default=None,
    ):
        """
        Return a saved setting.
        """

        query = """
        SELECT setting_value
        FROM app_settings
        WHERE setting_key = ?
        """

        with self.get_connection() as connection:

            cursor = connection.cursor()

            cursor.execute(
                query,
                (
                    key,
                ),
            )

            result = cursor.fetchone()

            if result:

                return result["setting_value"]

            return default


    # ==========================================================
    # Close
    # ==========================================================

    def close(self):
        """
        No persistent connection to close.
        """

        pass