# Personal Finance Assistant

An AI-powered personal finance application built with Python, Streamlit, and Groq LLM.

## Features
- Upload CSV expense files.
- Extract and categorize transactions using AI.
- Add expenses manually.
- View total expenses and remaining budget.
- Analyze spending by category and month.
- Get savings suggestions.
- Ask questions through the AI finance chat.
- Select a display currency.
- Download transaction data as JSON.

## Technologies
- Python
- Streamlit
- Pandas
- Groq LLM API
- JSON
- python-dotenv


## Installation
1. Clone this repository.
2. Create and activate a virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Create a .env file and add your Groq API key:

   GROQ_API_KEY=your_api_key_here

5. Run the application:

   streamlit run app.py

## Sample Data
sample_expenses.csv is provided for testing.

## Note
The currency selector changes the displayed currency label only. It does not perform exchange-rate conversion.
