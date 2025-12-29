import json
import os
import boto3
import requests

sns = boto3.client("sns")

SNS_TOPIC_ARN = os.environ.get("SNS_TOPIC_ARN", "")
SLACK_WEBHOOK_URL = os.environ.get("SLACK_WEBHOOK_URL", "")
SEND_NOTIFICATION = os.environ.get("SEND_NOTIFICATION", "true").lower() == "true"

def notify_sns(message):
    if SEND_NOTIFICATION and SNS_TOPIC_ARN:
        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject="AWS Health Event Alert",
            Message=message
        )

def notify_slack(message):
    if SEND_NOTIFICATION and SLACK_WEBHOOK_URL:
        payload = {"text": message}
        requests.post(SLACK_WEBHOOK_URL, json=payload)

def handler(event, context):
    message = json.dumps(event, indent=2)
    
    # Send notifications
    notify_sns(message)
    notify_slack(message)
    
    return {"status": "notified", "event": event}
