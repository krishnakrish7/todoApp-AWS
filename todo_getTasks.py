import boto3, json

dynamo = boto3.client('dynamodb')

def lambda_handler(event, context):
    """
    GET /tasks
    Returns all tasks from DynamoDB sorted by creation time.
    """
    response = dynamo.scan(TableName='TodoTasks')
    tasks = []

    for item in response['Items']:
        tasks.append({
            'taskId':    item['taskId']['S'],
            'title':     item['title']['S'],
            'completed': item.get('completed', {}).get('BOOL', False),
            'createdAt': item.get('createdAt', {}).get('S', '')
        })

    # Sort by creation time (oldest first)
    tasks.sort(key=lambda x: x['createdAt'])

    return {
        'statusCode': 200,
        'headers': {
            'Access-Control-Allow-Origin':  '*',
            'Access-Control-Allow-Headers': 'Content-Type',
            'Access-Control-Allow-Methods': 'GET,OPTIONS'
        },
        'body': json.dumps(tasks)
    }
