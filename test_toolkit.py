import json
import unittest
from toolkit import (
    build_prompt, zero_shot_prompt, few_shot_classification_prompt,
    summarization_prompt, validate_classification_json
)

class ToolkitTests(unittest.TestCase):
    def test_prompt_sections(self):
        p = build_prompt("a tutor", "beginner", "explain loops")
        self.assertIn("You are a tutor", p)
        self.assertIn("## Context", p)
        self.assertIn("## Task", p)

    def test_zero_shot_input(self):
        self.assertIn("sample text", zero_shot_prompt("summarise", "sample text"))

    def test_few_shot_examples(self):
        p = few_shot_classification_prompt("It was okay.")
        self.assertIn("I love this helpful application", p)
        self.assertIn("It was okay.", p)

    def test_summary_limit(self):
        self.assertIn("no more than 3 bullet points", summarization_prompt("notes", 3))

    def test_json_validation(self):
        raw = json.dumps({"category": "Technical", "priority": "High", "reason": "Cannot log in"})
        self.assertEqual(validate_classification_json(raw)["category"], "Technical")

    def test_invalid_category(self):
        raw = json.dumps({"category": "Other", "priority": "High", "reason": "bad"})
        with self.assertRaises(ValueError):
            validate_classification_json(raw)

if __name__ == "__main__":
    unittest.main()
