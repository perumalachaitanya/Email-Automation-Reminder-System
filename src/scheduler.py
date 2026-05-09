import pandas as pd
import time
from datetime import datetime
from jinja2 import Template

from src.email_sender import send_email
from src.logger import logger

def check_and_send():

    contacts = pd.read_csv("data/contacts.csv")

    reminders = pd.read_csv("data/reminders.csv")

    with open("templates/reminder_template.txt", "r") as file:
        template_content = file.read()

    template = Template(template_content)

    while True:

        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:00")

        print(f"Checking reminders at {current_time}")

        for index, row in reminders.iterrows():

            reminder_time = row["reminder_date"]

            if reminder_time == current_time:

                contact = contacts[
                    contacts["name"] == row["name"]
                ]

                if not contact.empty:

                    email = contact.iloc[0]["email"]

                    body = template.render(
                        name=row["name"],
                        message_type=row["message_type"],
                        reminder_date=row["reminder_date"]
                    )

                    status = send_email(
                        email,
                        "Scheduled Reminder",
                        body
                    )

                    logger.info(f"{email} -> {status}")

                    print(f"Reminder Sent To {email}")

        time.sleep(60)