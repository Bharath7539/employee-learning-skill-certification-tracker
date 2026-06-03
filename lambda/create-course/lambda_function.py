import json
import boto3
import uuid
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('courses-dev')


def response(status, body):
    return {
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(body)
    }


def lambda_handler(event, context):

    try:
        body = json.loads(event.get('body', '{}'))

        course_id = str(uuid.uuid4())

        item = {
            "course_id": course_id,
            "title": body["title"],
            "description": body["description"],
            "video_url": body["video_url"],
            "passing_score": body["passing_score"],
            "created_by": body["created_by"],
            "created_at": datetime.utcnow().isoformat()
        }

        table.put_item(Item=item)

        return response(201, {
            "message": "Course created successfully",
            "data": item
        })

    except Exception as e:
        return response(500, {
            "error": str(e)
        })