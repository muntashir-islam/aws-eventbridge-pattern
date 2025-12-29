import boto3
import os
from datetime import datetime

ec2 = boto3.client("ec2")
rds = boto3.client("rds")
sns = boto3.client("sns")

# Environment variables
STOP_HOUR_UTC = int(os.environ.get("STOP_HOUR_UTC", 20))  # default 8 PM UTC
START_HOUR_UTC = int(os.environ.get("START_HOUR_UTC", 8)) # default 8 AM UTC
SNS_TOPIC_ARN = os.environ.get("SNS_TOPIC_ARN", "")
SEND_NOTIFICATION = os.environ.get("SEND_NOTIFICATION", "true").lower() == "true"

def notify(message):
    if SEND_NOTIFICATION and SNS_TOPIC_ARN:
        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject="Dev Environment Scheduler",
            Message=message
        )

def handler(event, context):
    current_hour = datetime.utcnow().hour

    if current_hour == STOP_HOUR_UTC:
        action = "stop"
    elif current_hour == START_HOUR_UTC:
        action = "start"
    else:
        return {"status": "no action", "hour": current_hour}

    # EC2 instances with tag Env=dev
    reservations = ec2.describe_instances(Filters=[{"Name": "tag:Env", "Values": ["dev"]}])["Reservations"]
    ec2_ids = [i["InstanceId"] for r in reservations for i in r["Instances"]]

    if ec2_ids:
        if action == "stop":
            ec2.stop_instances(InstanceIds=ec2_ids)
        else:
            ec2.start_instances(InstanceIds=ec2_ids)
        notify(f"{action.capitalize()}ed EC2 instances: {', '.join(ec2_ids)}")

    # RDS instances with tag Env=dev
    dbs = rds.describe_db_instances()["DBInstances"]
    rds_ids = []
    for db in dbs:
        tags = rds.list_tags_for_resource(ResourceName=db["DBInstanceArn"])["TagList"]
        if any(t["Key"]=="Env" and t["Value"]=="dev" for t in tags):
            rds_ids.append(db["DBInstanceIdentifier"])
            if action == "stop":
                rds.stop_db_instance(DBInstanceIdentifier=db["DBInstanceIdentifier"])
            else:
                rds.start_db_instance(DBInstanceIdentifier=db["DBInstanceIdentifier"])

    if rds_ids:
        notify(f"{action.capitalize()}ed RDS instances: {', '.join(rds_ids)}")

    return {"status": action, "ec2": ec2_ids, "rds": rds_ids}
