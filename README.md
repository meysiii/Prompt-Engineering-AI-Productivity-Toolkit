# Prompt Engineering & AI Productivity Toolkit

Beginner internship project (06–10 December 2026).

## What this project demonstrates
- Zero-shot and few-shot prompting.
- Role, context, instructions, constraints and output formats.
- Structured JSON output.
- Summarisation, classification and content generation.
- AI-assisted coding/debugging.
- Reusable workflows for email, resume and research assistance.
- Prompt evaluation and basic unit tests.

## Run
Requires Python 3.9+. No third-party packages or API key are required.

```bash
python toolkit.py
python -m unittest test_toolkit.py -v
```

This toolkit builds reusable prompts; it does not call an AI model automatically. Copy a prompt into an approved AI assistant, test it, and record actual results in `evaluation_report.md`.

## Prompt design pattern
A strong prompt states the role, context, task, constraints and output format. Few-shot prompts additionally include examples. For JSON responses, always parse and validate the returned data because a prompt alone cannot guarantee valid JSON.

## Responsible AI
Do not enter passwords, private keys, confidential information or unnecessary personal data into public AI tools. Verify factual claims and research sources. Review generated code before running it. Never invent resume qualifications or achievements. Keep human oversight for important decisions.

## References
- https://developers.openai.com/api/docs/guides/prompt-engineering
- https://developers.openai.com/api/docs/guides/prompting
- https://huggingface.co/docs/transformers

## Submission checklist
- [ ] Upload these files to a GitHub repository.
- [ ] Run the unit tests.
- [ ] Test prompts and complete the evaluation report using real outputs.
- [ ] Publish a LinkedIn post and tag Codomax Digital Solutions.
