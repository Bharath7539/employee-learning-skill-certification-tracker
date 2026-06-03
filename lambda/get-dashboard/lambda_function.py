import json
import boto3

dynamodb = boto3.resource('dynamodb')

employees = dynamodb.Table('employees-dev')
courses = dynamodb.Table('courses-dev')
completions = dynamodb.Table('completions-dev')
assignments = dynamodb.Table('assignments-dev')

def lambda_handler(event, context):

    try:

        employee_count = len(
            employees.scan()['Items']
        )

        course_count = len(
            courses.scan()['Items']
        )

        completion_items = completions.scan()['Items']

        assignment_items = assignments.scan()['Items']

        passed = len([
            x for x in completion_items
            if x.get('status') == 'PASSED'
        ])

        failed = len([
            x for x in completion_items
            if x.get('status') == 'FAILED'
        ])

        completion_rate = 0

        if employee_count > 0:
            completion_rate = int(
                (passed / employee_count) * 100
            )

        return {
            "statusCode": 200,
            "headers": {
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({
                "total_employees": employee_count,
                "total_courses": course_count,
                "passed": passed,
                "failed": failed,
                "completion_rate": completion_rate,
                "assignments": assignment_items
            })
        }

    except Exception as e:

        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": str(e)
            })
        }