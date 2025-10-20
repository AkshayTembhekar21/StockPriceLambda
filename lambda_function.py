import json
import boto3

def lambda_handler(event, context):
    print(f"Received event - {event}")
    
    # Initialize SQS client
    sqs = boto3.client('sqs')
    queue_url = 'https://sqs.us-west-1.amazonaws.com/789047009413/stock-requests-queue'
    
    # Get symbol from event
    symbol = event.get('symbol', 'UNKNOWN')
    print(f"Extracted symbol is - : {symbol}")
    
    # Send to SQS
    try:
        response = sqs.send_message(
            QueueUrl=queue_url,
            MessageBody=json.dumps(event)
        )
        
        print(f"Message sent to SQS: {response['MessageId']}")
        
        return {
            'status': 'success',
            'messageId': response['MessageId'],
            'symbol': symbol
        }
        
    except Exception as e:
        print(f"Error: {e}")
        return {
            'status': 'error',
            'message': str(e)
        }
