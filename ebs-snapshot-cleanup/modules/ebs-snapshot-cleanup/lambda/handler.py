import boto3
import os
from datetime import datetime, timezone, timedelta

ec2 = boto3.client("ec2")
sns = boto3.client("sns")

RETENTION_DAYS = int(os.environ["RETENTION_DAYS"])
ACTION = os.environ["ACTION"]  # delete | archive
SNS_TOPIC_ARN = os.environ["SNS_TOPIC_ARN"]

def is_volume_attached_to_running_instance(volume_id):
    if not volume_id:
        return False

    response = ec2.describe_volumes(VolumeIds=[volume_id])

    for vol in response["Volumes"]:
        for attachment in vol.get("Attachments", []):
            instance_id = attachment.get("InstanceId")
            if instance_id:
                instance = ec2.describe_instances(InstanceIds=[instance_id])
                state = instance["Reservations"][0]["Instances"][0]["State"]["Name"]

                if state == "running":
                    return True

    return False


def notify(message):
    sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject="EBS Snapshot Cleanup",
        Message=message
    )


def handler(event, context):
    cutoff_date = datetime.now(timezone.utc) - timedelta(days=RETENTION_DAYS)
    snapshots = ec2.describe_snapshots(OwnerIds=["self"])["Snapshots"]

    for snap in snapshots:
        snapshot_id = snap["SnapshotId"]
        start_time = snap["StartTime"]
        volume_id = snap.get("VolumeId")

        if start_time > cutoff_date:
            continue

        if is_volume_attached_to_running_instance(volume_id):
            notify(f"⏭️ Skipped snapshot {snapshot_id} (volume in use)")
            continue

        if ACTION == "delete":
            ec2.delete_snapshot(SnapshotId=snapshot_id)
            notify(f"🗑️ Deleted snapshot {snapshot_id}")

        elif ACTION == "archive":
            ec2.modify_snapshot_tier(
                SnapshotId=snapshot_id,
                StorageTier="archive"
            )
            notify(f"🧊 Archived snapshot {snapshot_id}")

    return {"status": "completed"}
