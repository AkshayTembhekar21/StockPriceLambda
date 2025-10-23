import json
import boto3
import logging

# Configure logging for CloudWatch
logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    logger.info(f"Lambda function started. Request ID: {context.aws_request_id}, Event: {json.dumps(event)}")
    
    # Initialize SQS client
    sqs = boto3.client('sqs')
    queue_url = 'https://sqs.us-west-1.amazonaws.com/789047009413/stock-requests-queue'
    
    # Get symbol from event
    symbol = event.get('symbol', 'UNKNOWN')
    logger.info(f"Extracted symbol: {symbol}")
    
    # Send to SQS
    try:
        logger.info(f"Attempting to send message to SQS queue: {queue_url}")
        response = sqs.send_message(
            QueueUrl=queue_url,
            MessageBody=json.dumps(event)
        )
        
        # Check if the response indicates success
        if 'MessageId' in response and response.get('ResponseMetadata', {}).get('HTTPStatusCode') == 200:
            logger.info(f"SQS message sent successfully. MessageId: {response['MessageId']}, MD5: {response.get('MD5OfBody', 'N/A')}")
            return {
                'status': 'success',
                'messageId': response['MessageId'],
                'symbol': symbol,
                'md5OfBody': response.get('MD5OfBody', 'N/A'),
                'sequenceNumber': response.get('SequenceNumber', 'N/A'),  # For FIFO queues
                'requestId': response.get('ResponseMetadata', {}).get('RequestId', 'N/A')
            }
        else:
            logger.error(f"SQS operation failed. Response: {json.dumps(response)}")
            return {
                'status': 'error',
                'message': 'SQS operation failed - invalid response structure',
                'symbol': symbol,
                'response': response
            }
        
    except Exception as e:
        logger.error(f"Exception occurred while sending message to SQS: {str(e)}", exc_info=True)
        return {
            'status': 'error',
            'message': str(e),
            'symbol': symbol
        }
