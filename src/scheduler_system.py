import pandas as pd
import schedule
import time
from datetime import datetime

from src.send_reminder import send_email


def check_reminders():

    reminders = pd.read_csv(
        "data/reminders.csv"
    )

    current_date = datetime.now().strftime(
        "%Y-%m-%d"
    )

    current_time = datetime.now().strftime(
        "%H:%M"
    )

    print(
        f"\nChecking reminders at {current_date} {current_time}"
    )

    for index, row in reminders.iterrows():

        reminder_date = row["date"]
        reminder_time = row["time"]

        if (
            reminder_date == current_date
            and
            reminder_time == current_time
        ):

            subject = f"Reminder: {row['title']}"

            message = f"""
Hello {row['name']},

This is your automated reminder.

Reminder:
{row['title']}

Date:
{row['date']}

Time:
{row['time']}

Sent from Email Automation System 🚀
"""

            send_email(
                row["email"],
                subject,
                message
            )


schedule.every(1).minutes.do(
    check_reminders
)

print(
    "🚀 Reminder Scheduler Started..."
)

while True:

    schedule.run_pending()

    time.sleep(1)