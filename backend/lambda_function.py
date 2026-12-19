import json
import os
import uuid
import logging

import boto3
from botocore.exceptions import ClientError

from analyzer import analyze_lead


def create_response(status_code, data):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(data)
    }


def lambda_handler(event, context):

    try:
        body = json.loads(event.get("body") or "{}")
    except (ValueError, TypeError):
        return create_response(400, {
            "error": "Invalid JSON"
        })

    if not isinstance(body, dict):
        return create_response(400, {
            "error": "Invalid request body"
        })

    inquiry = body.get("inquiry")

    if (
        not isinstance(inquiry, str)
        or not inquiry.strip()
        or len(inquiry) > 2000
    ):
        return create_response(400, {
            "error": "Invalid inquiry"
        })

    result = analyze_lead(inquiry)

    result["lead_id"] = str(uuid.uuid4())

    dynamodb = boto3.resource("dynamodb")
    table = dynamodb.Table(os.environ["TABLE_NAME"])

    try:
        table.put_item(Item=result)
    except ClientError:
        logging.error("Failed to store lead")

        return create_response(500, {
            "error": "Failed to store lead"
        })

    return create_response(200, result)