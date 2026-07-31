"""
Email newsletter service.
"""

import smtplib
from email.message import EmailMessage
import os
from backend.config import (
    EMAIL_ADDRESS,
    EMAIL_PASSWORD,
    SMTP_SERVER,
    SMTP_PORT,
)

from backend.utilities.logger import (
    logger,
)


class EmailSender:

    def __init__(self):

        self.sender = EMAIL_ADDRESS
        self.password = EMAIL_PASSWORD

    def send_email(
        self,
        receiver_email,
        subject,
        body,
        pdf_path=None,
    ):

        message = EmailMessage()

        message["Subject"] = subject
        message["From"] = self.sender
        message["To"] = receiver_email

        message.set_content(body)

        if pdf_path:
            
            if not os.path.exists(pdf_path):

                logger.error(
                    f"PDF not found: {pdf_path}"
                )

                return False
            try:
                with open(pdf_path, "rb") as file:

                    message.add_attachment(
                        file.read(),
                        maintype="application",
                        subtype="pdf",
                        filename=os.path.basename(pdf_path),
                    )
            except OSError:

                logger.exception(
                    "Unable to attach PDF."
                )

                return False
        try:
            
            logger.info(
                f"Sending email to {receiver_email}"
            )

            with smtplib.SMTP(
                SMTP_SERVER,
                SMTP_PORT,
                timeout=60,
            ) as smtp:

                smtp.ehlo()
                
                smtp.starttls()
                
                smtp.ehlo()

                smtp.login(
                    self.sender,
                    self.password,
                )

                smtp.send_message(
                    message
                )
                
            logger.info(
                f"Email sent successfully to {receiver_email}"
            )

            return True

        except smtplib.SMTPException:

            logger.exception(
                f"Failed to send email to {receiver_email}"
            )

            return False