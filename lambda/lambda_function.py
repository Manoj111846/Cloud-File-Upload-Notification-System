import os
from urllib.parse import unquote_plus

import boto3

sns = boto3.client("sns")


def lambda_handler(event, context):
    topic_arn = os.environ["TOPIC_ARN"]

    for record in event.get("Records", []):
        bucket = record["s3"]["bucket"]["name"]
        key = unquote_plus(record["s3"]["object"]["key"])
        size = record["s3"]["object"].get("size", 0)
        event_name = record.get("eventName", "ObjectCreated")

        message = (
            "FILE UPLOAD NOTIFICATION\\n"
            "A new file was uploaded successfully.\\n\\n"
            f"Bucket: {bucket}\\n"
            f"File: {key}\\n"
            f"Size: {size} bytes\\n"
            f"Event: {event_name}\\n"
        )

        sns.publish(
            TopicArn=topic_arn,
            Subject="New File Uploaded",
            Message=message
        )

    return {
        "statusCode": 200,
        "body": "Plain-text notification sent successfully"
    }
