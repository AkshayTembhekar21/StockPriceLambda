# StockPrice Lambda Function

This AWS Lambda function processes stock price requests and sends them to an SQS queue for further processing.

## Overview

The StockPrice Lambda function receives stock symbol requests, extracts the symbol from the event, and sends the complete event data to an SQS queue for asynchronous processing.

## Function Details

- **Function Name**: StockPrice
- **Runtime**: Python 3.x
- **Region**: us-west-1
- **ARN**: `arn:aws:lambda:us-west-1:789047009413:function:StockPrice`

## Input Format

The function expects an event with the following structure:

```json
{
  "symbol": "AAPL",
  "other_data": "any additional data"
}
```

## Output Format

### Success Response
```json
{
  "status": "success",
  "messageId": "12345678-1234-1234-1234-123456789012",
  "symbol": "AAPL"
}
```

### Error Response
```json
{
  "status": "error",
  "message": "Error description"
}
```

## Dependencies

- `boto3`: AWS SDK for Python (version >= 1.26.0)

## SQS Configuration

The function sends messages to the following SQS queue:
- **Queue URL**: `https://sqs.us-west-1.amazonaws.com/789047009413/stock-requests-queue`

## Deployment

This function is automatically deployed using GitHub Actions when code is pushed to the `main` branch.

### Manual Deployment

If you need to deploy manually:

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create a deployment package:
   ```bash
   zip -r deployment-package.zip lambda_function.py
   ```

3. Update the Lambda function using AWS CLI:
   ```bash
   aws lambda update-function-code \
     --function-name StockPrice \
     --zip-file fileb://deployment-package.zip \
     --region us-west-1
   ```

## Testing

You can test the function locally or in AWS:

### Local Testing
```python
import json
from lambda_function import lambda_handler

# Test event
test_event = {
    "symbol": "AAPL",
    "timestamp": "2024-01-01T00:00:00Z"
}

# Test context (mock)
class MockContext:
    def __init__(self):
        self.function_name = "StockPrice"
        self.function_version = "$LATEST"
        self.invoked_function_arn = "arn:aws:lambda:us-west-1:789047009413:function:StockPrice"
        self.memory_limit_in_mb = 128
        self.remaining_time_in_millis = 30000

# Run test
result = lambda_handler(test_event, MockContext())
print(json.dumps(result, indent=2))
```

### AWS Testing
Use the AWS Lambda console test feature with the same event structure.

## Monitoring

Monitor your function using:
- AWS CloudWatch Logs
- AWS CloudWatch Metrics
- AWS X-Ray (if enabled)

## Security

- The function uses IAM roles for AWS service access
- SQS queue access is controlled through IAM permissions
- No sensitive data is logged or exposed

## Contributing

1. Make changes to the code
2. Test locally
3. Commit and push to `main` branch
4. GitHub Actions will automatically deploy the changes

## License

[Add your license information here]
