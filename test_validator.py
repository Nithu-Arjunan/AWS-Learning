
from content_validator import ContentValidator

validator = ContentValidator()

# Test 1: Valid JSON with all required fields
valid_response = """
{
    "claimant_name": "John Mathew",
    "policy_number": "POL-2026-1001",
    "incident_date": "10 December 2026",
    "claim_amount": "AED 15,000",
    "incident_description": "Vehicle collision",
    "supporting_documents": "Police report",
    "claim_status": "Submitted"
}
"""

result = validator.validate_extraction(valid_response)

print("TEST 1 - VALID RESPONSE")
print(result)


# Test 2: Invalid JSON
invalid_response = """
The claimant is John Mathew.
The claim amount is AED 15,000.
"""

result = validator.validate_extraction(invalid_response)

print("\nTEST 2 - INVALID JSON")
print(result)


# Test 3: Missing required field
missing_field_response = """
{
    "claimant_name": "John Mathew",
    "policy_number": "POL-2026-1001",
    "incident_date": "10 December 2026",
    "claim_amount": "AED 15,000",
    "incident_description": "Vehicle collision",
    "claim_status": "Submitted"
}
"""

result = validator.validate_extraction(missing_field_response)

print("\nTEST 3 - MISSING FIELD")
print(result)
