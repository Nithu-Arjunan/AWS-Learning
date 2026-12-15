
from pathlib import Path


class PromptTemplateManager:

    def __init__(self):
        self.prompt_dir = Path(__file__).parent / "prompts"

    def load_template(self, template_name):
        file_path = self.prompt_dir / f"{template_name}.txt"

        if not file_path.exists():
            raise FileNotFoundError(
                f"Prompt template not found: {file_path}"
            )

        return file_path.read_text(encoding="utf-8")

    def get_extraction_prompt(self, claim_document):
        template = self.load_template("extraction")
        return template.format(
            claim_document=claim_document
        )

    def get_summary_prompt(self, claim_info, policy_context):
        template = self.load_template("summary")
        return template.format(
            claim_info=claim_info,
            policy_context=policy_context
        )
