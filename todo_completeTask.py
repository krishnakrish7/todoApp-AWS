import boto3, json

dynamo = boto3.client('dynamodb')

def lambda_handler(event, context):
    """
    PUT /tasks/{taskId}
    Toggles a task as complete or incomplete.
    Body: { "taskId": "abc123", "completed": true }
    """
    body      = json.loads(event['body'])
    task_id   = body.get('taskId', '').strip()
    completed = body.get('completed', True)

    # Validate input
    if not task_id:
        return {
            'statusCode': 400,
            'headers': {'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'error': 'taskId is required'})
        }

    # Check task exists
    response = dynamo.get_item(
        TableName='TodoTasks',
        Key={'taskId': {'S': task_id}}
    )
    if 'Item' not in response:
        return {
            'statusCode': 404,
            'headers': {'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'error': 'Task not found'})
        }

    # Update completed status
    dynamo.update_item(
        TableName='TodoTasks',
        Key={'taskId': {'S': task_id}},
        UpdateExpression='SET completed = :c',
        ExpressionAttributeValues={':c': {'BOOL': completed}}
    )

    return {
        'statusCode': 200,
        'headers': {
            'Access-Control-Allow-Origin':  '*',
            'Access-Control-Allow-Headers': 'Content-Type',
            'Access-Control-Allow-Methods': 'PUT,OPTIONS'
        },
        'body': json.dumps({
            'message':   'Task updated successfully',
            'taskId':    task_id,
            'completed': completed
        })
    }
