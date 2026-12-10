
import os
import json
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Connect to Groq
client = Groq(api_key=api_key) if api_key else None


def extract_transactions(text):
    """
    Extract financial transactions from text
    and return them in JSON format.
    """

    if not client:
        raise ValueError("Groq API key is missing. Check your .env file.")

    prompt = f"""
    You are a financial transaction extraction assistant.

    Extract all transactions from the following text.

    Return ONLY valid JSON in this format:

    {{
        "transactions": [
            {{
                "date": "YYYY-MM-DD",
                "description": "Transaction description",
                "amount": 0.0,
                "category": "Food"
            }}
        ]
    }}

    Use these categories where appropriate:
    Food, Transport, Shopping, Bills, Healthcare,
    Education, Entertainment, Other.

    Important:
    - Do not invent transactions.
    - Keep the original transaction amounts.
    - If information is missing, use null.
    - Return valid JSON only.

    Financial text:
    {text}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    result = response.choices[0].message.content

    return json.loads(result)
