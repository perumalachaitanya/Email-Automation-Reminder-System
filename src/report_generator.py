import pandas as pd

from datetime import datetime


def generate_report():

    try:

        with open(
            "logs/email_logs.txt",
            "r"
        ) as file:

            lines = file.readlines()

        report_data = []

        for line in lines:

            parts = line.strip().split("|")

            if len(parts) >= 3:

                timestamp = parts[0].strip()
                status = parts[1].strip()
                email = parts[2].strip()

                report_data.append({
                    "Timestamp": timestamp,
                    "Status": status,
                    "Email": email
                })

        df = pd.DataFrame(report_data)

        filename = (
            f"outputs/email_report_"
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )

        df.to_csv(
            filename,
            index=False
        )

        print(
            f"✅ Report Generated: {filename}"
        )

    except Exception as e:

        print(
            f"❌ Failed To Generate Report: {e}"
        )


generate_report()