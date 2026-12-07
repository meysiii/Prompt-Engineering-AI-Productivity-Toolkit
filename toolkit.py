"""Reusable beginner prompt templates. No external AI API is called."""
import json

def build_prompt(role, context, instruction, constraints=None, output_format="Clear Markdown", examples=None):
    rules = constraints or ["Do not invent facts; ask when information is missing."]
    rules_text = "\n".join("- " + rule for rule in rules)
    example_text = ("\n## Examples\n" + examples + "\n") if examples else ""
    return f"""You are {role}.

## Context
{context}

## Task
{instruction}

## Constraints
{rules_text}
{example_text}
## Output format
{output_format}
"""

def zero_shot_prompt(task, input_text, output_format="A concise answer"):
    return build_prompt("a careful AI assistant", "The user supplied text to process.",
        f"{task}\n\nInput:\n{input_text}",
        ["Follow the task exactly.", "Do not add unsupported information."], output_format)

def few_shot_classification_prompt(text):
    examples = """Input: I love this helpful application.
Output: Positive

Input: The application keeps crashing.
Output: Negative

Input: The application is acceptable.
Output: Neutral"""
    return build_prompt("a sentiment classification assistant",
        "Classify short product reviews by sentiment.",
        f"Classify this review: {text}",
        ["Choose exactly Positive, Negative, or Neutral.", "Do not explain.", "Follow the examples."],
        "One label only: Positive, Negative, or Neutral", examples)

def json_classification_prompt(text):
    return build_prompt("a text classification assistant", "Classify a customer support message.",
        f"Classify this message: {text}",
        ["Category must be Billing, Technical, or General.",
         "Priority must be Low, Medium, or High.",
         "Return valid JSON only, without Markdown fences."],
        '{"category":"Billing|Technical|General","priority":"Low|Medium|High","reason":"short explanation"}')

def summarization_prompt(document, max_bullets=5):
    return build_prompt("a careful document summariser", "The reader needs the key information quickly.",
        f"Summarise this source:\n{document}",
        [f"Use no more than {max_bullets} bullet points.", "Preserve names, dates and numbers.",
         "Do not add facts absent from the source."],
        "A short heading followed by bullet points")

def email_prompt(purpose, recipient_context, tone="professional and polite"):
    return build_prompt("a professional communication assistant", recipient_context,
        f"Draft an email for this purpose: {purpose}",
        [f"Use a {tone} tone.", "Do not invent names, dates or promises.",
         "Use placeholders for missing details."],
        "Subject line followed by an editable email body")

def resume_prompt(experience, target_role):
    return build_prompt("an honest resume writing assistant",
        f"Target role: {target_role}\nActual experience: {experience}",
        "Rewrite the experience as concise, impact-focused resume bullets.",
        ["Never invent skills, metrics, awards or responsibilities.",
         "Use action verbs.", "Keep wording truthful and suitable for an early-career candidate."],
        "Three concise resume bullet points")

def coding_debug_prompt(code, error, language="Python"):
    return build_prompt(f"a patient {language} programming tutor",
        "The learner is a beginner and wants to understand the fix.",
        f"Review the code and diagnose the error.\nCode:\n{code}\nError:\n{error}",
        ["Explain the likely cause first.", "Suggest the smallest safe correction.",
         "Do not claim the code was executed unless it was tested."],
        "Cause, corrected code, explanation, and one test case")

def research_prompt(topic, question):
    return build_prompt("a careful research assistant", f"Research topic: {topic}",
        f"Create a research plan for: {question}",
        ["Separate facts from assumptions.", "Suggest credible source types.",
         "Do not fabricate citations, URLs, authors or dates.", "List claims requiring verification."],
        "Research question, subtopics, search terms, source checklist and limitations")

def validate_classification_json(raw):
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object.")
    if data.get("category") not in {"Billing", "Technical", "General"}:
        raise ValueError("Invalid category.")
    if data.get("priority") not in {"Low", "Medium", "High"}:
        raise ValueError("Invalid priority.")
    if not isinstance(data.get("reason"), str):
        raise ValueError("The reason field must be a string.")
    return data

if __name__ == "__main__":
    print("PROMPT ENGINEERING & AI PRODUCTIVITY TOOLKIT")
    print("\nZERO-SHOT EXAMPLE\n")
    print(zero_shot_prompt("Classify sentiment", "The support team solved my issue.", "One label"))
    print("\nFEW-SHOT EXAMPLE\n")
    print(few_shot_classification_prompt("The service was okay."))
    print("\nJSON EXAMPLE\n")
    print(json_classification_prompt("I cannot log in to my account."))
    print("\nOther reusable workflows are available as functions in toolkit.py.")
