# Insurance Claims Processing POC

A small Python proof of concept for assisting with insurance claim review using Amazon Bedrock. It includes prompt templates for extracting claim details and summarizing them against policy text, a simple local policy retriever, and a validator for the expected JSON fields.

This repository contains building blocks and example scripts; they are not yet wired into a single end-to-end command or application. Claim decisions must remain with a human reviewer.

## Features

- Invoke an Amazon Bedrock model through the `bedrock-runtime` Converse API.
- Load extraction and summary prompts from the `prompts/` directory.
- Retrieve relevant sections from a local policy file using basic keyword overlap.
- Check model extraction output for valid JSON and required fields.
- Track input, output, and total token usage returned by Bedrock.

## Repository layout

```text
.
├── bedrock_invoker.py           # Bedrock Converse API wrapper
├── config.py                    # AWS region, model ID, and bucket setting
├── content_validator.py         # Extraction JSON validation
├── prompt_manager.py            # Loads and fills prompt templates
├── rag_engine.py                # Basic keyword-based policy retrieval
├── knowledge_base/
│   └── insurance_policy.txt     # Sample motor policy
├── prompts/
│   ├── extraction.txt           # Claim field extraction prompt
│   └── summary.txt              # Claim and policy summary prompt
├── sample_documents/
│   └── claim_001.txt             # Sample claim form
├── test_bedrock.py              # Direct Bedrock Converse example
├── test_invoker.py              # BedrockInvoker example
├── test_prompt_manager.py       # Prompt generation example
├── test_rag.py                  # Policy retrieval example
└── test_validator.py            # Validator examples
```

## Requirements

- Python 3.9 or later
- An AWS account and credentials available to the AWS SDK for Python (boto3)
- Access to the configured Amazon Bedrock model in the selected AWS region

The AWS identity used to run the examples needs permission to invoke the selected Bedrock model (for example, `bedrock:InvokeModel`). Configure credentials using a supported AWS method such as an AWS CLI profile, environment variables, or an attached role. Do not commit credentials to this repository.

## Setup

From the repository root, create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install packages:

```bash
python -m pip install -r requirements.txt
```

The current configuration is in `config.py`:

```python
AWS_REGION = "eu-north-1"
BEDROCK_MODEL_ID = "amazon.nova-lite-v1:0"
S3_BUCKET = "claim-documents-poc-na"
```

Change the region or model ID there if your AWS setup uses different values. `S3_BUCKET` is currently only a configuration value; this POC does not upload or read documents from S3.

## Run the examples

Run commands from the repository root. For example:

```bash
python test_rag.py
python test_prompt_manager.py
python test_validator.py
```

The Bedrock examples make live AWS API calls and require valid credentials, model access, and network connectivity:

```bash
python test_bedrock.py
python test_invoker.py
```

Despite their filenames, the `test_*.py` files are standalone demonstration scripts, not pytest test cases.

## Basic usage

```python
from bedrock_invoker import BedrockInvoker
from content_validator import ContentValidator
from prompt_manager import PromptTemplateManager
from rag_engine import SimpleRAG

claim = "Claimant Name: Jane Doe\nClaim Amount: AED 2,000"
prompts = PromptTemplateManager()

extraction = BedrockInvoker().invoke(
    prompts.get_extraction_prompt(claim)
)
validation = ContentValidator().validate_extraction(extraction["response"])

policy_sections = SimpleRAG().retrieve(
    "accidental damage and claim documents",
    top_k=3,
)

if validation["valid"]:
    summary_prompt = prompts.get_summary_prompt(
        validation["data"],
        "\n\n".join(policy_sections),
    )
    summary = BedrockInvoker().invoke(summary_prompt)
    print(summary["response"])
else:
    print(validation["error"])
```

The retriever uses simple word overlap and is intended only as a demonstration. The validator checks JSON syntax, object type, and presence of required keys; it does not verify the values or their accuracy.

## Limitations

- The policy retriever is a basic keyword matcher, not a vector database or semantic search system.
- The sample policy and claim document are illustrative only.
- There is no document ingestion pipeline, S3 integration, persistence layer, API, or user interface.
- Model output can be incomplete or incorrect; validate it and have a qualified claims professional review any results.

## License

No license is currently specified. Add a `LICENSE` file before granting others permission to use, modify, or distribute this project.
