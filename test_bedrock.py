import boto3

from config import AWS_REGION, BEDROCK_MODEL_ID

bedrock = boto3.client(
    "bedrock-runtime",
    region_name=AWS_REGION
)

response = bedrock.converse(
    modelId=BEDROCK_MODEL_ID,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "text": "Explain in one sentence how AI can help process insurance claims."
                }
            ]
        }
    ],
    inferenceConfig={
        "temperature": 0,
        "maxTokens": 200
    }
)

print(response["output"]["message"]["content"][0]["text"])
