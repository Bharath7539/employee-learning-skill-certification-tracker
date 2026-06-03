import json
import boto3
from decimal import Decimal

dynamodb = boto3.resource('dynamodb')

table = dynamodb.Table(
    'certificates-dev'
)

class DecimalEncoder(json.JSONEncoder):
    def default(self, obj):

        if isinstance(obj, Decimal):
            return int(obj)

        return super().default(obj)

def lambda_handler(event, context):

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