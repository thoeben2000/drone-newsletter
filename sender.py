import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from datetime import datetime
from config import EMAIL_SETTINGS
import logging

log = logging.getLogger(__name__)


def send_newsletter(html: str) -> bool:
    sender     = os.getenv("SENDER_EMAIL", EMAIL_SETTINGS["sender"])
    password   = os.getenv("SENDER_PASSWORD", EMAIL_SETTINGS["password"])
    recipients = os.getenv("RECIPIENTS", "").split(",") if os.getenv("RECIPIENTS") else EMAIL_SETTINGS["recipients"]

    if not sender or not password or not recipients:
        log.error("Email not configured. Set SENDER_EMAIL, SENDER_PASSWORD, RECIPIENTS in .env")
        return False

    subject = EMAIL_SETTINGS["subject"].format(date=datetime.now().strftime("%B %d, %Y"))

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"]    = sender
    msg["To"]      = ", ".join(recipients)
    msg.attach(MIMEText(html, "html"))

    try:
        with smtplib.SMTP(EMAIL_SETTINGS["smtp_host"], EMAIL_SETTINGS["smtp_port"]) as server:
            server.starttls()
            server.login(sender, password)
            server.sendmail(sender, recipients, msg.as_string())
        log.info(f"Newsletter sent to {recipients}")
        return True
    except Exception as e:
        log.error(f"Failed to send email: {e}")
        return False
