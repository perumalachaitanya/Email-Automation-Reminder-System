import smtplib
import os
from datetime import datetime
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")


def send_email(receiver_email, subject, message_body):

    try:

        msg = EmailMessage()

        msg["Subject"] = subject
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = receiver_email

        msg.set_content(message_body)

        server = smtplib.SMTP(
            SMTP_SERVER,
            SMTP_PORT
        )

        server.starttls()

        server.login(
            EMAIL_ADDRESS,
            EMAIL_PASSWORD
        )

        server.send_message(msg)

        server.quit()

        print(
            f"✅ Email Sent To {receiver_email}"
        )
        with open(
          "logs/email_logs.txt",
          "a"
        ) as log_file:

          log_file.write(
              f"{datetime.now()} | SUCCESS | {receiver_email}\n"
          )
        return True

    except Exception as e:

        print(
            f"❌ Failed To Send Email: {e}"
        )
        with open(
          "logs/email_logs.txt",
          "a"
        ) as log_file:

          log_file.write(
             f"{datetime.now()} | FAILED | {receiver_email} | {e}\n"
          )
        return False