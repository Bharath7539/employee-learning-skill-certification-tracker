import json
import boto3
import hashlib
from utils import response

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('quizzes-dev')


def lambda_handler(event, context):

    try:

        body = json.loads(event.get('body', '{}'))

        item = {
            "course_id": body["course_id"],
            "question_id": body["question_id"],
            "question": body["question"],
            "options": body["options"],
            "correct_answer": hashlib.sha256(
                body["correct_answer"].encode()
            ).hexdigest()
        }

        table.put_item(Item=item)

        return response(201, {
            "message": "Quiz question created",
            "quiz": item
        })

    except Exception as e:

        return response(500, {
            "error": str(e)
        })