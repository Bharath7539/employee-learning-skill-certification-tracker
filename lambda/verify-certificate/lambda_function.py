import boto3
from utils import response

dynamodb = boto3.resource('dynamodb')

table = dynamodb.Table('certificates-dev')


def lambda_handler(event, context):

    try:

        certificate_id = event['pathParameters']['certificate_id']

        result = table.get_item(
            Key={
                "certificate_id": certificate_id
            }
        )

        item = result.get('Item')

        if not item:

            return response(404, {
                "valid": False,
                "message": "Certificate not found"
            })

        return response(200, {
            "valid": True,
            "certificate": item
        })

    except Exception as e:

        return response(500, {
            "error": str(e)
        })
