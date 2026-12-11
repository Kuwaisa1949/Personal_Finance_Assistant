
import streamlit as st
import pandas as pd
import json

from ai_extractor import extract_transactions, ask_finance_question
from finance_tools import (
    calculate_total,
    category_summary,
    budget_analysis,
    monthly_trends,
    generate_savings_tip
)

# Page configuration
st.set_page_config(
    page_title="Personal Finance Assistant",
    page_icon="💰",
    layout="wide"
)

# Application title
st.title("💰 Personal Finance Assistant")
st.write("Your AI-powered personal finance companion.")

# Sidebar and currency settings
st.sidebar.header("Financial Settings")

currency_options = {
    "Pakistani Rupee (PKR)": {"code": "PKR", "symbol": "Rs."},
    "US Dollar (USD)": {"code": "USD", "symbol": "$"},
    "British Pound (GBP)": {"code": "GBP", "symbol": "\u00A3"},
    "Euro (EUR)": {"code": "EUR", "symbol": "\u20AC"},
    "UAE Dirham (AED)": {"code": "AED", "symbol": "AED"},
    "Saudi Riyal (SAR)": {"code": "SAR", "symbol": "SAR"}
}

selected_currency = st.sidebar.selectbox(
    "Choose your currency",
    list(currency_options.keys())
)

currency_symbol = currency_options[selected_currency]["symbol"]
currency_code = currency_options[selected_currency]["code"]

monthly_budget = st.sidebar.number_input(
    f"Enter your monthly budget ({currency_code})",
    min_value=1.0,
    value=20000.0,
    step=1000.0
)

# Add expenses
st.header("Add Your Expenses")

input_method = st.radio(
    "Choose how you want to add expenses:",
    ["Upload CSV File", "Enter Manually"],
    horizontal=True
)

# Manual expense entry
if input_method == "Enter Manually":

    st.subheader("Manual Expense Entry")

    with st.form("expense_form"):

        expense_date = st.date_input("Expense Date")

        description = st.text_input(
            "Expense Description",
            placeholder="e.g. Grocery Store"
        )

        amount = st.number_input(
            f"Expense Amount ({currency_code})",
            min_value=0.01,
            step=100.0
        )

        category = st.selectbox(
            "Expense Category",
            [
                "Food", "Transport", "Shopping", "Bills",
                "Healthcare", "Education", "Entertainment", "Other"
            ]
        )

        submitted = st.form_submit_button("Add Expense")

        if submitted:
            if description.strip():

                new_transaction = {
                    "date": str(expense_date),
                    "description": description.strip(),
                    "amount": amount,
                    "category": category
                }

                if "transactions" not in st.session_state:
                    st.session_state["transactions"] = []

                st.session_state["transactions"].append(new_transaction)
                st.success("Expense added successfully!")

            else:
                st.warning("Please enter an expense description.")

# CSV upload
elif input_method == "Upload CSV File":

    uploaded_file = st.file_uploader(
        "Upload a CSV file containing financial transactions",
        type=["csv"]
    )

    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)

            st.subheader("Uploaded Data")
            st.dataframe(df)

            if st.button("Extract Transactions with AI"):

                with st.spinner("AI is analyzing your transactions..."):

                    financial_text = df.to_string(index=False)
                    result = extract_transactions(financial_text)

                    st.session_state["transactions"] = result["transactions"]

                    st.success("Transactions extracted successfully!")

        except Exception as error:
            st.error(f"Error processing file: {error}")

# Financial dashboard
if "transactions" in st.session_state:

    transactions = st.session_state["transactions"]

    st.header("Financial Dashboard")

    if transactions:

        total = calculate_total(transactions)

        budget = budget_analysis(
            transactions,
            monthly_budget
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Expenses",
            f"{currency_symbol} {total:,.2f}"
        )

        col2.metric(
            "Remaining Budget",
            f"{currency_symbol} {budget['remaining_budget']:,.2f}"
        )

        col3.metric(
            "Budget Used",
            f"{budget['percentage_used']}%"
        )

        # Transaction details and delete option
        st.subheader("Transaction Details")

        for index, transaction in enumerate(transactions):

            col1, col2, col3, col4 = st.columns([3, 2, 2, 1])

            col1.write(transaction["description"])
            col2.write(f"{currency_symbol} {transaction['amount']:,.2f}")
            col3.write(transaction["category"])

            if col4.button("Delete", key=f"delete_{index}"):
                st.session_state["transactions"].pop(index)
                st.rerun()

        # Category-wise spending
        st.subheader("Category-wise Spending")

        summary = category_summary(transactions)

        category_df = pd.DataFrame(
            list(summary.items()),
            columns=["Category", "Amount"]
        )

        st.bar_chart(category_df.set_index("Category"))

        # Monthly spending trends
        st.subheader("Monthly Spending Trends")

        trends = monthly_trends(transactions)

        if trends:
            trend_df = pd.DataFrame(
                list(trends.items()),
                columns=["Month", "Expenses"]
            )

            st.line_chart(trend_df.set_index("Month"))

        # Savings suggestion
        st.subheader("Savings Suggestion")

        tip = generate_savings_tip(
            transactions,
            monthly_budget
        )

        st.info(tip)

        # Download transactions
        st.subheader("Download Transactions")

        json_data = json.dumps(transactions, indent=4)

        st.download_button(
            label="Download JSON",
            data=json_data,
            file_name="transactions.json",
            mime="application/json"
        )

    else:
        st.info("No transactions available. Add or upload expenses to continue.")

# AI Finance Chat
st.header("Ask Your Finance Assistant")

if "transactions" in st.session_state and st.session_state["transactions"]:

    user_question = st.text_input(
        "Ask a question about your expenses:"
    )

    if st.button("Ask AI"):

        if user_question.strip():

            with st.spinner("AI is preparing your answer..."):

                try:
                    answer = ask_finance_question(
                    user_question,
                    st.session_state["transactions"],
                    monthly_budget,
                    currency_code
                    )

                    st.subheader("AI Response")
                    st.write(answer)

                except Exception as error:
                    st.error(f"Unable to get AI response: {error}")

        else:
            st.warning("Please enter a question first.")

else:
    st.info("Add or upload financial transactions to use AI chat.")
