import boto3
import os
from datetime import datetime, timedelta

ce = boto3.client("ce")
ses = boto3.client("ses")

SENDER = os.environ.get("SENDER_EMAIL")
RECIPIENT = os.environ.get("RECIPIENT_EMAIL")
SEND_NOTIFICATION = os.environ.get("SEND_NOTIFICATION", "true").lower() == "true"

def format_cost_report(cost_data):
    lines = ["AWS Daily Cost Report:\n"]
    for item in cost_data.get("ResultsByTime", []):
        date = item["TimePeriod"]["Start"]
        for group in item.get("Groups", []):
            service = group["Keys"][0]
            amount = group["Metrics"]["UnblendedCost"]["Amount"]
            lines.append(f"{date} | {service}: ${amount}")
    return "\n".join(lines)

def notify(message):
    if SEND_NOTIFICATION and SENDER and RECIPIENT:
        ses.send_email(
            Source=SENDER,
            Destination={"ToAddresses": [RECIPIENT]},
            Message={
                "Subject": {"Data": "Daily AWS Cost Report"},
                "Body": {"Text": {"Data": message}}
            }
        )

def handler(event, context):
    today = datetime.now().date
    yesterday = today - timedelta(days=1)

    response = ce.get_cost_and_usage(
        TimePeriod={
            "Start": str(yesterday),
            "End": str(today)
        },
        Granularity="DAILY",
        Metrics=["UnblendedCost"],
        GroupBy=[{"Type": "DIMENSION", "Key": "SERVICE"}]
    )

    report = format_cost_report(response)
    notify(report)
    return {"status": "sent", "report": report}
