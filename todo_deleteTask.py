import boto3, json

dynamo = boto3.client('dynamodb')

def lambda_handler(event, context):
    """
    DELETE /tasks/{taskId}
    Permanently deletes a task from DynamoDB.
    Body: { "taskId": "abc123" }
    """
    body    = json.loads(event['body'])
    task_id = body.get('taskId', '').strip()

    # Validate input
    if not task_id:
        return {
            'statusCode': 400,
            'headers': {'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'error': 'taskId is required'})
        }

    # Check task exists before deleting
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

    # Delete from DynamoDB
    dynamo.delete_item(
        TableName='TodoTasks',
        Key={'taskId': {'S': task_id}}
    )

    return {
        'statusCode': 200,
        'headers': {
            'Access-Control-Allow-Origin':  '*',
            'Access-Control-Allow-Headers': 'Content-Type',
            'Access-Control-Allow-Methods': 'DELETE,OPTIONS'
        },
        'body': json.dumps({
            'message': 'Task deleted successfully',
            'taskId':  task_id
        })
    }
