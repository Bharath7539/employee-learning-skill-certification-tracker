import boto3
from utils import response

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('courses-dev')


def lambda_handler(event, context):

    try:

        result = table.scan()

        courses = result.get('Items', [])

        return response(200, {
            "count": len(courses),
            "courses": courses
        })

    except Exception as e:

        return response(500, {
            "error": str(e)
        })