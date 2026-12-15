
from pathlib import Path
import re


class SimpleRAG:

    def __init__(self):
        self.policy_file = (
            Path(__file__).parent
            / "knowledge_base"
            / "insurance_policy.txt"
        )

        self.policy_sections = self.load_policy()

    def load_policy(self):
        if not self.policy_file.exists():
            raise FileNotFoundError(
                f"Policy file not found: {self.policy_file}"
            )

        content = self.policy_file.read_text(encoding="utf-8")

        # Split the policy into individual sections
        sections = content.split("\n\n")

        return [section.strip() for section in sections if section.strip()]

    def retrieve(self, query, top_k=3):

        # Convert query into individual words
        query_words = set(re.findall(r"\b\w+\b", query.lower()))

        # Ignore common words that don't help retrieval
        stopwords = {
            "the", "is", "a", "an", "and", "or", "of",
            "to", "for", "in", "on", "with", "what",
            "which", "are", "was", "under", "does"
        }

        query_words = query_words - stopwords

        scored_sections = []

        for section in self.policy_sections:

            section_words = set(
                re.findall(r"\b\w+\b", section.lower())
            )

            # Count matching words
            score = len(query_words.intersection(section_words))

            if score > 0:
                scored_sections.append((score, section))

        # Sort sections by relevance score, highest first
        scored_sections.sort(
            key=lambda item: item[0],
            reverse=True
        )

        # Return the top matching sections
        return [
            section
            for score, section in scored_sections[:top_k]
        ]
