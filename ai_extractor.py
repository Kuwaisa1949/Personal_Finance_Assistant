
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
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    result = response.choices[0].message.content

    return json.loads(result)


def ask_finance_question(
    question,
    transactions,
    monthly_budget,
    currency_code="PKR"
):
    """
    Answer finance questions using transaction data
    and the selected currency.
    """

    if not client:
        raise ValueError("Groq API key is missing. Check your .env file.")

    financial_context = json.dumps(transactions, indent=4)

    prompt = f"""
    You are a helpful Personal Finance Assistant.

    The user's selected currency is {currency_code}.

    Monthly Budget: {monthly_budget} {currency_code}

    Transactions:
    {financial_context}

    User Question:
    {question}

    Instructions:
    - Answer using the provided transaction data.
    - Treat all transaction amounts as {currency_code}.
    - Display all monetary amounts using {currency_code}.
    - Never use a dollar sign unless the selected currency is USD.
    - Give clear and simple explanations.
    - Use calculations when necessary.
    - Show percentages in ordinary text, such as 25%.
    - Do not use LaTeX, mathematical markup, or raw formulas.
    - Do not invent financial information.
    - If information is unavailable, say so.
    - Provide general budgeting suggestions only.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content
