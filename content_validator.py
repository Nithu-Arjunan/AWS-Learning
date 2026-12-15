
import json


class ContentValidator:

    REQUIRED_FIELDS = [
        "claimant_name",
        "policy_number",
        "incident_date",
        "claim_amount",
        "incident_description",
        "supporting_documents",
        "claim_status"
    ]

    def validate_extraction(self, model_response):

        try:
            extracted_data = json.loads(model_response)

        except json.JSONDecodeError:
            return {
                "valid": False,
                "error": "Model response is not valid JSON",
                "data": None
            }

        if not isinstance(extracted_data, dict):
            return {
                "valid": False,
                "error": "Expected a JSON object",
                "data": None
            }

        missing_fields = [
            field for field in self.REQUIRED_FIELDS
            if field not in extracted_data
        ]

        if missing_fields:
            return {
                "valid": False,
                "error": f"Missing required fields: {missing_fields}",
                "data": extracted_data
            }

        return {
            "valid": True,
            "error": None,
            "data": extracted_data
        }
