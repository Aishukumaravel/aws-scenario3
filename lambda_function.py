import json

def lambda_handler(event, context):
    print("Triggered by S3 event:", event)
    return {
        'statusCode': 200,
        'body': json.dumps('Lambda executed successfully!')
    }
