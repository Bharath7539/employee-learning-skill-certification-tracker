import boto3
from boto3.dynamodb.conditions import Key
from utils import response

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('quizzes-dev')


def lambda_handler(event, context):

    try:

        course_id = event['pathParameters']['course_id']

        result = table.query(
            KeyConditionExpression=Key('course_id').eq(course_id)
        )

        questions = result.get('Items', [])

        return response(200, {
            "course_id": course_id,
            "question_count": len(questions),
            "questions": questions
        })

    except Exception as e:

        return response(500, {
            "error": str(e)
        })