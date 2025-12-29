import boto3
import os
import json

sns = boto3.client("sns")
ec2 = boto3.client("ec2")
rds = boto3.client("rds")

SNS_TOPIC_ARN = os.environ.get("SNS_TOPIC_ARN", "")
REQUIRED_TAGS = os.environ.get("REQUIRED_TAGS", "Owner,Env").split(",")
AUTO_TAG = os.environ.get("AUTO_TAG", "false").lower() == "true"
SEND_NOTIFICATION = os.environ.get("SEND_NOTIFICATION", "true").lower() == "true"

def notify(message):
    if SEND_NOTIFICATION and SNS_TOPIC_ARN:
        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject="AWS Resource Tagging Alert",
            Message=message
        )

def handler(event, context):
    # EventBridge from AWS Config
    detail = event.get("detail", {})
    resource_type = detail.get("resourceType")
    resource_id = detail.get("resourceId")
    missing_tags = detail.get("missingTags", REQUIRED_TAGS)

    message = f"Resource {resource_id} of type {resource_type} is missing tags: {', '.join(missing_tags)}"

    if AUTO_TAG:
        tags_to_add = [{ "Key": tag, "Value": "UNKNOWN" } for tag in missing_tags]

        if resource_type.startswith("AWS::EC2::Instance"):
            ec2.create_tags(Resources=[resource_id], Tags=tags_to_add)
            message += "\nAuto-tagged missing tags with value 'UNKNOWN'"
        elif resource_type.startswith("AWS::RDS::DBInstance"):
            rds.add_tags_to_resource(
                ResourceName=resource_id,
                Tags=tags_to_add
            )
            message += "\nAuto-tagged missing tags with value 'UNKNOWN'"
        # Add more resource types as needed

    notify(message)
    return {"status": "completed", "resource_id": resource_id, "missing_tags": missing_tags}
