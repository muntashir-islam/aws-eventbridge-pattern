import boto3
import os

ec2 = boto3.client("ec2")

def handler(event, context):
    instance_id = event["detail"]["instance-id"]
    state = event["detail"]["state"]

    print(f"Instance {instance_id} entered state: {state}")

    if state in ["stopped", "stopping"]:
        print(f"Restarting instance: {instance_id}")
        ec2.start_instances(InstanceIds=[instance_id])

    return {"status": "done"}