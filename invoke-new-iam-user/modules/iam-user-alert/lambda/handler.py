import boto3
import json
import os

sns = boto3.client("sns")

def handler(event, context):
    detail = event["detail"]

    event_name = detail.get("eventName")
    user_name = detail.get("requestParameters", {}).get("userName", "unknown")
    actor = detail.get("userIdentity", {}).get("arn", "unknown")

    message = f"""
🚨 IAM Security Alert 🚨

Event: {event_name}
User: {user_name}
Actor: {actor}
"""

    sns.publish(
        TopicArn=os.environ["SNS_TOPIC_ARN"],
        Subject="IAM Security Alert",
        Message=message
    )

    return {"status": "sent"}
