
from bedrock_invoker import BedrockInvoker

model = BedrockInvoker()

result = model.invoke(
    prompt="""
    You are an insurance claims processing assistant.

    Explain three important pieces of information
    that should be extracted from an insurance claim form.
    """,
    max_tokens=300
)

print("\nMODEL RESPONSE:")
print(result["response"])

print("\nTOKEN USAGE:")
print("Input tokens:", result["input_tokens"])
print("Output tokens:", result["output_tokens"])
print("Total tokens:", result["total_tokens"])
