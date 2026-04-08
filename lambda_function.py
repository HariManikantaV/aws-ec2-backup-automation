import boto3
from datetime import datetime


def lambda_handler(event, context):
    ec2 = boto3.client('ec2')

    instances = ec2.describe_instances()

    for reservation in instances['Reservations']:
        for instance in reservation['Instances']:
            instance_id = instance['InstanceId']

            for volume in instance.get('BlockDeviceMappings', []):
                volume_id = volume['Ebs']['VolumeId']

                snapshot = ec2.create_snapshot(
                    VolumeId=volume_id,
                    Description=f"Backup-{instance_id}-{datetime.now()}"
                )

                print(f"Snapshot created: {snapshot['SnapshotId']}")

    return {
        'statusCode': 200,
        'body': 'Snapshots created successfully'
    }
