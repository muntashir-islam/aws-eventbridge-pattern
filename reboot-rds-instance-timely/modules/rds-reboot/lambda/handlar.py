import boto3
import os

rds = boto3.client("rds")
sns = boto3.client("sns")

RDS_INSTANCES = os.environ.get("RDS_INSTANCES", "").split(",")
SNS_TOPIC_ARN = os.environ.get("SNS_TOPIC_ARN", "")
SEND_NOTIFICATION = os.environ.get("SEND_NOTIFICATION", "true").lower() == "true"

def notify(message):
    if SEND_NOTIFICATION and SNS_TOPIC_ARN:
        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject="RDS Reboot Notification",
            Message=message
        )

def handler(event, context):
    rebooted_instances = []

    for db_id in RDS_INSTANCES:
        try:
            rds.reboot_db_instance(DBInstanceIdentifier=db_id)
            rebooted_instances.append(db_id)
        except Exception as e:
            notify(f"❌ Failed to reboot RDS instance {db_id}: {e}")

    if rebooted_instances:
        notify(f"✅ Rebooted RDS instances: {', '.join(rebooted_instances)}")

    return {"rebooted": rebooted_instances}
