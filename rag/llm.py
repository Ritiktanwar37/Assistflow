import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


class LLMGenerator:
    def __init__(self):
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

    def generate(self, query: str, context: str) -> dict:

        prompt = f"""
You are an intelligent support assistant.

Using the context below, generate:

1. A short internal summary for support agents.
2. A professional response to send to the customer.
3. Suggested technical steps for resolution.

Context:
{context}

Ticket:
{query}

Return ONLY valid JSON in this exact format:

{{
  "summary": "...",
  "customer_response": "...",
  "suggested_solution": "..."
}}

Do NOT include markdown. Do NOT include explanations.
Return only JSON.
"""

        completion = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2
        )

        raw_output = completion.choices[0].message.content.strip()

        try:
            parsed = json.loads(raw_output)
            
            # Ensure valid types (SQLite hates lists/dicts)
            return {
                "summary": str(parsed.get("summary", "")),
                "customer_response": str(parsed.get("customer_response", "")),
                "suggested_solution": str(parsed.get("suggested_solution", ""))
            }

        except Exception:
            # Fallback safety
            return {
                "summary": "LLM output parsing failed.",
                "customer_response": raw_output,
                "suggested_solution": "Parsing error."
            }