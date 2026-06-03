import json
import boto3
from decimal import Decimal

dynamodb = boto3.resource('dynamodb')

table = dynamodb.Table('completions-dev')


class DecimalEncoder(json.JSONEncoder):
    def default(self, obj):

        if isinstance(obj, Decimal):
            return float(obj)

        return super(
            DecimalEncoder,
            self
        ).default(obj)


def lambda_handler(event, context):

    try:

        items = table.scan()['Items']

        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps(
                items,
                cls=DecimalEncoder
            )
        }

    except Exception as e:

        return {
            'statusCode': 500,
            'body': json.dumps({
                'error': str(e)
            })
        }