import json
import boto3
import hashlib
from boto3.dynamodb.conditions import Key
from utils import response

dynamodb = boto3.resource('dynamodb')

quiz_table = dynamodb.Table('quizzes-dev')
completion_table = dynamodb.Table('completions-dev')
assignment_table = dynamodb.Table('assignments-dev')


def lambda_handler(event, context):

    try:

        body = json.loads(event.get('body', '{}'))

        employee_id = body['employee_id']
        course_id = body['course_id']
        submitted_answers = body['answers']

        # Check existing attempts
        existing_result = completion_table.get_item(
            Key={
                "employee_id": employee_id,
                "course_id": course_id
            }
        )

        existing_item = existing_result.get('Item')

        attempt_count = 0

        if existing_item:
            attempt_count = existing_item.get(
                'attempt_count',
                0
            )

        if attempt_count >= 3:

            return response(403, {
                "message": "Maximum quiz attempts reached"
            })

        # Get quiz questions
        result = quiz_table.query(
            KeyConditionExpression=Key('course_id').eq(course_id)
        )

        questions = result.get('Items', [])

        total_questions = len(questions)

        if total_questions == 0:

            return response(404, {
                "message": "No quiz found for this course"
            })

        correct_count = 0

        answer_map = {
            ans['question_id']: ans['answer']
            for ans in submitted_answers
        }

        # Grade quiz
        for question in questions:

            qid = question['question_id']

            correct_answer = question['correct_answer']

            submitted_answer = answer_map.get(qid)

            if submitted_answer:

                submitted_hash = hashlib.sha256(
                    submitted_answer.encode()
                ).hexdigest()

                if submitted_hash == correct_answer:
                    correct_count += 1

        score = int(
            (correct_count / total_questions) * 100
        )

        status = (
            "PASSED"
            if score >= 70
            else "FAILED"
        )

        # Save completion
        completion_item = {
            "employee_id": employee_id,
            "course_id": course_id,
            "attempt_count": attempt_count + 1,
            "score": score,
            "correct_answers": correct_count,
            "total_questions": total_questions,
            "status": status
        }

        completion_table.put_item(
            Item=completion_item
        )

        # Update assignment status
        assignment_table.update_item(
            Key={
                "employee_id": employee_id,
                "course_id": course_id
            },
            UpdateExpression="SET #s = :status",
            ExpressionAttributeNames={
                "#s": "status"
            },
            ExpressionAttributeValues={
                ":status": status
            }
        )

        return response(200, {
            "message": "Quiz submitted successfully",
            "result": completion_item
        })

    except Exception as e:

        return response(500, {
            "error": str(e)
        })