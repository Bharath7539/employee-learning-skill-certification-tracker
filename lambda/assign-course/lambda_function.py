import boto3
from boto3.dynamodb.conditions import Key
from utils import response

dynamodb = boto3.resource('dynamodb')

table = dynamodb.Table('assignments-dev')


def lambda_handler(event, context):

    try:

        employee_id = event['pathParameters']['employee_id']

        result = table.query(
            KeyConditionExpression=Key('employee_id').eq(employee_id)
        )

        assignments = result.get('Items', [])

        return response(200, {
            "employee_id": employee_id,
            "assignment_count": len(assignments),
            "assignments": assignments
        })

    except Exception as e:

        return response(500, {
            "error": str(e)
        })
