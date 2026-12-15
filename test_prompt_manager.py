
from prompt_manager import PromptTemplateManager

manager = PromptTemplateManager()

claim_document = """
Claimant Name: John Mathew
Policy Number: POL-2026-1001
Incident Date: 10 December 2026
Claim Amount: AED 15,000
Incident Description: Vehicle collision at a traffic signal.
Supporting Documents: Police report and repair estimate.
Claim Status: Submitted
"""

prompt = manager.get_extraction_prompt(claim_document)

print("GENERATED EXTRACTION PROMPT:")
print(prompt)
