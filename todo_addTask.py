import boto3, json, uuid
from datetime import datetime, timezone

dynamo = boto3.client('dynamodb')

def lambda_handler(event, context):
    """
    POST /tasks
    Adds a new task to DynamoDB.
    Body: { "title": "Task title here" }
    """
    body  = json.loads(event['body'])
    title = body.get('title', '').strip()

    # Validate input
    if not title:
        return {
            'statusCode': 400,
            'headers': {'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'error': 'Task title is required'})
        }

    if len(title) > 200:
        return {
            'statusCode': 400,
            'headers': {'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'error': 'Task title must be under 200 characters'})
        }

    task_id = str(uuid.uuid4())
    ts      = datetime.now(timezone.utc).isoformat()

    # Save to DynamoDB
    dynamo.put_item(
        TableName='TodoTasks',
        Item={
            'taskId':    {'S': task_id},
            'title':     {'S': title},
            'completed': {'BOOL': False},
            'createdAt': {'S': ts}
        }
    )

    return {
        'statusCode': 200,
        'headers': {
            'Access-Control-Allow-Origin':  '*',
            'Access-Control-Allow-Headers': 'Content-Type',
            'Access-Control-Allow-Methods': 'POST,OPTIONS'
        },
        'body': json.dumps({
            'taskId':    task_id,
            'title':     title,
            'completed': False,
            'createdAt': ts
        })
    }
