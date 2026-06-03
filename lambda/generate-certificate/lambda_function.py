import json
import boto3
import uuid
from datetime import datetime

s3 = boto3.client('s3')
ses = boto3.client('ses')
dynamodb = boto3.resource('dynamodb')

certificate_table = dynamodb.Table('certificates-dev')

BUCKET_NAME = 'employee-learning-platform-dev'


def response(status, body):

    return {
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(body)
    }


def generate_certificate_html(
    employee_name,
    course_name,
    certificate_id
):

    issued_date = datetime.utcnow().strftime('%Y-%m-%d')

    html = f"""
    <html>
    <head>
        <title>Certificate of Completion</title>

        <style>

            body {{
                font-family: Arial;
                text-align: center;
                padding-top: 100px;
                background-color: #f4f4f4;
            }}

            .certificate {{
                background: white;
                width: 800px;
                margin: auto;
                padding: 50px;
                border: 10px solid #2c3e50;
                border-radius: 10px;
            }}

            h1 {{
                color: #2c3e50;
                font-size: 40px;
            }}

            h2 {{
                margin-top: 40px;
            }}

            .id {{
                margin-top: 40px;
                color: gray;
            }}

        </style>

    </head>

    <body>

        <div class="certificate">

            <h1>Certificate of Completion</h1>

            <h2>This certifies that</h2>

            <h1>{employee_name}</h1>

            <h2>has successfully completed</h2>

            <h1>{course_name}</h1>

            <p>Issued on: {issued_date}</p>

            <p class="id">
                Certificate ID: {certificate_id}
            </p>

        </div>

    </body>

    </html>
    """

    return html


def lambda_handler(event, context):

    try:

        body = json.loads(event.get('body', '{}'))

        employee_id = body['employee_id']
        employee_name = body['employee_name']
        employee_email = body['employee_email']
        course_id = body['course_id']
        course_name = body['course_name']

        certificate_id = str(uuid.uuid4())

        html_content = generate_certificate_html(
            employee_name,
            course_name,
            certificate_id
        )

        s3_key = f"certificates/{employee_id}/{course_id}.html"

        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=s3_key,
            Body=html_content,
            ContentType='text/html'
        )

        certificate_url = f"https://{BUCKET_NAME}.s3.amazonaws.com/{s3_key}"

        item = {
            "certificate_id": certificate_id,
            "employee_id": employee_id,
            "course_id": course_id,
            "certificate_url": certificate_url,
            "issued_at": datetime.utcnow().isoformat()
        }

        certificate_table.put_item(Item=item)

        ses.send_email(
            Source='sbharathg42@gmail.com',
        Destination={
            'ToAddresses': [employee_email]
        },
        Message={
            'Subject': {
            'Data': 'Your Course Completion Certificate'
            },
            'Body': {
                'Text': {
                    'Data': f'''
            Congratulations {employee_name}!

            You have successfully completed the course:

            {course_name}

            Your certificate is available here:

            {certificate_url}

            Certificate ID:
            {certificate_id}
            '''
            }
        }
    }
)

        return response(200, {
            "message": "Certificate generated successfully",
            "certificate": item
        })

    except Exception as e:

        return response(500, {
            "error": str(e)
        })
