import os
import smtplib
from email.message import EmailMessage
from pathlib import Path

from dotenv import load_dotenv

from src.core.config import ROOT_DIR, settings


load_dotenv(ROOT_DIR / ".env")


def send_report(report_path=None):
    report_path = Path(report_path or settings.html_report_path)
    if not report_path.exists():
        raise FileNotFoundError(f"Report not found: {report_path}")

    message = EmailMessage()
    message["Subject"] = f"Automation Report - {settings.app_env}"
    message["From"] = os.getenv("EMAIL_FROM")
    message["To"] = os.getenv("EMAIL_TO")
    message.set_content("Automation report is attached.")

    message.add_attachment(
        report_path.read_bytes(),
        maintype="text",
        subtype="html",
        filename=report_path.name,
    )

    host = os.getenv("SMTP_HOST")
    port = int(os.getenv("SMTP_PORT", "587"))
    username = os.getenv("SMTP_USERNAME")
    password = os.getenv("SMTP_PASSWORD")

    with smtplib.SMTP(host, port) as smtp:
        smtp.starttls()
        if username and password:
            smtp.login(username, password)
        smtp.send_message(message)


if __name__ == "__main__":
    send_report()
