# Personal Finance Assistant

An AI-powered personal finance application built with Python, Streamlit, and Groq LLM. It helps users manage expenses, analyze spending patterns, monitor budgets, and receive AI-powered financial insights.

## Features

- Upload CSV expense files.
- Extract and categorize transactions using AI.
- Add expenses manually.
- Store transactions permanently using SQLite.
- Edit transaction categories.
- Delete transactions.
- View total expenses and remaining budget.
- Analyze monthly and yearly spending.
- Visualize expenses by category and month.
- Get personalized savings suggestions.
- Ask questions through the AI finance chat.
- Select a display currency (PKR, USD, GBP, EUR, AED, SAR).
- Download transaction data as JSON.

## Technologies

- Python
- Streamlit
- Pandas
- SQLite
- Groq LLM API
- JSON
- python-dotenv

## Project Structure

```text
Personal_Finance_Assistant/
│
├── app.py
├── ai_extractor.py
├── finance_tools.py
├── database.py
├── requirements.txt
├── sample_expenses.csv
├── .env
└── README.md
```

*Note: `.env` and `finance.db` are local files and are excluded from Git.*

## Installation

1. Clone this repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_api_key_here
```

5. Run the application:

```bash
streamlit run app.py
```

## Database

The application uses SQLite for permanent transaction storage. Expenses remain saved after refreshing the browser or restarting the application.

## Sample Data

`sample_expenses.csv` is provided for testing.

## Note

The currency selector changes the displayed currency label only. It does not perform exchange-rate conversion.
