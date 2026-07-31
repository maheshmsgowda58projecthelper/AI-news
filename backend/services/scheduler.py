from threading import Lock

from apscheduler.schedulers.background import (
    BackgroundScheduler,
)

from backend.config import (
    AUTO_HOUR,
    AUTO_MINUTE,
    DEFAULT_MAX_RESULTS,
    DEFAULT_NEWS_TOPIC,
    GROQ_MODEL,
)

from backend.services.news_fetcher import (
    NewsFetcher,
)

from backend.services.summarizer import (
    NewsletterGenerator,
)

from backend.services.pdf.pdf_generator import (
    PDFGenerator,
)

from backend.services.pdf.pdf_config import (
    APP_NAME,
)
from backend.services.email_sender import (
    EmailSender,
)



from backend.utilities.logger import (
    logger,
)


class NewsletterScheduler:
    """
    Handles automatic newsletter scheduling.
    """

    def __init__(
        self,
        db,
    ):

        self.db = db

        # --------------------------------------------------
        # Lock used only while updating scheduler/jobs
        # --------------------------------------------------

        self._scheduler_lock = Lock()

        # --------------------------------------------------
        # Lock used only while running newsletter job
        # --------------------------------------------------

        self._job_lock = Lock()

        self.scheduler = (
            BackgroundScheduler()
        )

        self.job_id = "daily_news"

    # ==========================================================
    # Internal Helpers
    # ==========================================================

    def _get_schedule_time(
        self,
    ):
        """
        Return saved schedule time.

        Falls back to config values if no
        schedule has been saved.
        """

        schedule_time = self.db.get_setting(
            "schedule_time",
            f"{AUTO_HOUR:02d}:{AUTO_MINUTE:02d}",
        )

        try:

            hour, minute = map(
                int,
                schedule_time.split(":"),
            )

        except Exception:

            hour = AUTO_HOUR

            minute = AUTO_MINUTE

        return (
            hour,
            minute,
        )

    def _ensure_scheduler(
        self,
    ):
        """
        Ensure APScheduler is running.
        """

        if self.scheduler.running:

            return

        try:

            self.scheduler.start(
                paused=True,
            )

        except RuntimeError:

            self.scheduler = (
                BackgroundScheduler()
            )

            self.scheduler.start(
                paused=True,
            )

    def _remove_existing_job(
        self,
    ):
        """
        Remove existing scheduled job.
        """

        try:

            self.scheduler.remove_job(
                self.job_id,
            )

        except Exception:

            pass

    # ==========================================================
    # Schedule Management
    # ==========================================================

    def update_schedule(
        self,
        hour=None,
        minute=None,
    ):
        """
        Create or update the daily newsletter job.
        """

        with self._scheduler_lock:

            if hour is None or minute is None:

                hour, minute = (
                    self._get_schedule_time()
                )

            self._ensure_scheduler()

            self._remove_existing_job()

            self.scheduler.add_job(
                func=self.send_daily_newsletter,
                trigger="cron",
                hour=hour,
                minute=minute,
                id=self.job_id,
                replace_existing=True,
                max_instances=1,
                coalesce=True,
                misfire_grace_time=300,
            )

            self.scheduler.resume()

            logger.info(
                f"Scheduler updated to {hour:02d}:{minute:02d}."
            )
            
            self.db.save_setting(
                "schedule_time",
                f"{hour:02d}:{minute:02d}",
            )

            self.db.save_setting(
                "scheduler_mode",
                "Automatic",
            )

            print(
                f"""
======================================
Scheduler Updated Successfully
======================================

Time : {hour:02d}:{minute:02d}
Mode : Automatic

======================================
"""
            )        

    # ==========================================================
    # Scheduled Newsletter Job
    # ==========================================================

    def send_daily_newsletter(
        self,
    ):
        """
        Generate and send the daily newsletter.
        """

        if not self._job_lock.acquire(
            blocking=False,
        ):

            logger.warning(
                "Newsletter job is already running."
            )

            return

        try:

            logger.info(
                "Running Scheduled Newsletter Job..."
            )


            fetcher = NewsFetcher()

            article_count = int(
                self.db.get_setting(
                    "article_count",
                    DEFAULT_MAX_RESULTS,
                )
            )

            news_topic = self.db.get_setting(
                "news_topic",
                DEFAULT_NEWS_TOPIC,
            )

            logger.info(
                f"Topic: {news_topic}"
            )

            logger.info(
                f"Articles: {article_count}"
            )

            news = fetcher.fetch_news(
                topic=news_topic,
                max_results=article_count,
            )

            if not news:

                logger.warning(
                    "No news articles found."
                )

                self.db.save_delivery_status(
                    mode="Automatic",
                    status="No Articles",
                    emails_sent=0,
                    emails_failed=0,
                )

                return

            generator = NewsletterGenerator()

            newsletter = generator.generate(
                news,
            )

            if not newsletter:

                logger.error(
                    "Newsletter generation failed."
                )

                self.db.save_delivery_status(
                    mode="Automatic",
                    status="Generation Failed",
                    emails_sent=0,
                    emails_failed=0,
                )

                return

            pdf_generator = PDFGenerator()

            pdf_path = pdf_generator.generate(
                newsletter,
            )

            if not pdf_path:

                logger.error(
                    "PDF generation failed."
                )

                self.db.save_delivery_status(
                    mode="Automatic",
                    status="PDF Failed",
                    emails_sent=0,
                    emails_failed=0,
                )

                return



            self.db.save_newsletter(
                title=APP_NAME,
                topic=news_topic,
                model=GROQ_MODEL,
                article_count=len(news),
                newsletter=newsletter,
                pdf_path=str(pdf_path),
            )

            subscribers = (
                self.db.get_active_subscribers()
            )

            if not subscribers:

                logger.warning(
                    "No active subscribers."
                )

                self.db.save_delivery_status(
                    mode="Automatic",
                    status="No Subscribers",
                    emails_sent=0,
                    emails_failed=0,
                )

                return

            sender = EmailSender()

            emails_sent = 0

            emails_failed = 0

            for subscriber in subscribers:

                success = sender.send_email(
                    receiver_email=subscriber["email"],
                    subject="AI Tech News Daily",
                    body="""
Hello,

Please find today's AI Tech News newsletter attached.

Regards,
AI Tech News Team
""",
                    pdf_path=pdf_path,
                )

                if success:

                    emails_sent += 1

                    logger.info(
                        f"Email Sent : {subscriber['email']}"
                    )

                else:

                    emails_failed += 1

                    logger.error(
                        f"Email Failed : {subscriber['email']}"
                    )

            if emails_sent == 0:

                status = "Failed"

            elif emails_failed == 0:

                status = "Success"

            else:

                status = "Partial Success"

            self.db.save_delivery_status(
                mode="Automatic",
                status=status,
                emails_sent=emails_sent,
                emails_failed=emails_failed,
            )
            
            if emails_sent > 0 and emails_failed == 0:

                self.db.trigger_dashboard_refresh(
                    notification=(
                        f"📧 Newsletter sent to "
                        f"{emails_sent} subscriber(s)."
                    ),
                    refresh_type="newsletter",
                )

            elif emails_sent > 0:

                self.db.trigger_dashboard_refresh(
                    notification=(
                        f"⚠ Newsletter sent to "
                        f"{emails_sent} subscriber(s). "
                        f"{emails_failed} failed."
                    ),
                    refresh_type="newsletter",
                )

            else:

                self.db.trigger_dashboard_refresh(
                    notification="❌ Newsletter delivery failed.",
                    refresh_type="newsletter",
                )


            logger.info(
                f"Scheduler completed. "
                f"Status={status}, "
                f"Sent={emails_sent}, "
                f"Failed={emails_failed}"
            )

        except Exception:


            logger.exception(
                "Scheduled Newsletter job Failed"
            )


            self.db.save_delivery_status(
                mode="Automatic",
                status="Failed",
                emails_sent=0,
                emails_failed=0,
            )

        finally:

            if self._job_lock.locked():

                self._job_lock.release()
                
    # ==========================================================
    # Scheduler Controls
    # ==========================================================

    def start(
        self,
    ):
        """
        Start the automatic scheduler.
        """

        hour, minute = (
            self._get_schedule_time()
        )

        if self.is_running():

            logger.info(
                f"Automatic scheduler already running at "
                f"{hour:02d}:{minute:02d}."
            )

            return

        self.update_schedule(
            hour=hour,
            minute=minute,
        )

        self.db.save_setting(
            "scheduler_mode",
            "Automatic",
        )

        logger.info(
            f"Automatic scheduler started at "
            f"{hour:02d}:{minute:02d}."
        )

    def stop(
        self,
    ):
        """
        Stop automatic scheduling.
        """

        with self._scheduler_lock:

            try:

                if self.scheduler.running:

                    self._remove_existing_job()

                    self.scheduler.pause()

            except Exception:

                pass

            self.db.save_setting(
                "scheduler_mode",
                "Manual",
            )

            logger.info(
                "Automatic Scheduler Stopped. "
            )

    def is_running(
        self,
    ):
        """
        Return scheduler status.
        """

        try:

            if not self.scheduler.running:

                return False

            return (
                self.scheduler.get_job(
                    self.job_id,
                )
                is not None
            )

        except Exception:

            return False

    def get_scheduler_mode(
        self,
    ):
        """
        Return scheduler mode.
        """

        return self.db.get_setting(
            "scheduler_mode",
            "Manual",
        )