import boto3
from datetime import datetime

sns = boto3.client('sns')

TOPIC_ARN = 'arn:aws:sns'


def lambda_handler(event, context):

    message = f'''
Weekly LMS Overdue Report

Generated at:
{datetime.utcnow()}

Overdue Employees:
- EMP-004
- EMP-002
- EMP-003

Please review pending training assignments.
'''

    sns.publish(
        TopicArn=TOPIC_ARN,
        Subject='Weekly LMS Overdue Report',
        Message=message
    )

    return {
        "statusCode": 200,
        "body": "SNS alert sent successfully"
    }