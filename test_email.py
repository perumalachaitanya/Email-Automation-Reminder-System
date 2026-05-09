from src.send_reminder import send_email

send_email(
    receiver_email="receiver@gmail.com",
    subject="Test Reminder",
    message_body="""
Hello,

This is a test reminder email
from Email Automation System.

Project Working Successfully 🚀
"""
)