# Classification with JSON

Classify the message into one category: Billing, Technical, or General.
Set priority to Low, Medium, or High.

Message: [PASTE MESSAGE]

Return valid JSON only, with exactly these keys:
{
  "category": "Billing|Technical|General",
  "priority": "Low|Medium|High",
  "reason": "Short explanation"
}

No Markdown fences or text outside the JSON. Parse and validate the response in application code.
