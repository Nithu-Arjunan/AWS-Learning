
import boto3

from config import AWS_REGION, BEDROCK_MODEL_ID


class BedrockInvoker:

    def __init__(self):
        self.client = boto3.client(
            "bedrock-runtime",
            region_name=AWS_REGION
        )

        self.model_id = BEDROCK_MODEL_ID

    def invoke(self, prompt, max_tokens=1000, temperature=0):

        response = self.client.converse(
            modelId=self.model_id,
            messages=[
                {
                    "role": "user",
                    "content": [{"text": prompt}]
                }
            ],
            inferenceConfig={
                "temperature": temperature,
                "maxTokens": max_tokens
            }
        )

        answer = response["output"]["message"]["content"][0]["text"]

        usage = response.get("usage", {})

        return {
            "response": answer,
            "input_tokens": usage.get("inputTokens", 0),
            "output_tokens": usage.get("outputTokens", 0),
            "total_tokens": usage.get("totalTokens", 0)
        }
