
import streamlit as st
import pandas as pd
import json

from ai_extractor import extract_transactions, ask_finance_question
from finance_tools import (
    calculate_total,
    category_summary,
    budget_analysis,
    monthly_trends,
    yearly_analysis,
    suggest_category,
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
    "British Pound (GBP)": {"code": "GBP", "symbol": "£"},
    "Euro (EUR)": {"code": "EUR", "symbol": "€"},
    "UAE Dirham (AED)": {"code": "AED", "symbol": "AED"},
    "Saudi Riyal (SAR)": {"code": "SAR", "symbol": "SAR"}
}

selected_currency = st.sidebar.selectbox(
    "Choose your currency",
    list(currency_options.keys())
)

currency_symbol = currency_options[selected_currency]["symbol"]
currency_code = currency_options[selected_currency]["code"]


# Monthly budget
monthly_budget = st.sidebar.number_input(
    f"Enter your monthly budget ({currency_code})",
    min_value=1.0,
    value=20000.0,
    step=1000.0
)


# Yearly budget
yearly_budget = st.sidebar.number_input(
    f"Enter your yearly budget ({currency_code})",
    min_value=1.0,
    value=240000.0,
    step=10000.0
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

            if st.button("Import Transactions"):

                required_columns = ["date", "description", "amount"]

                missing_columns = [
                    column for column in required_columns
                    if column not in df.columns
                ]

                if missing_columns:

                    st.error(
                        f"Missing required columns: {missing_columns}"
                    )

                else:

                    df["amount"] = pd.to_numeric(
                        df["amount"], errors="coerce"
                    )

                    df["date"] = pd.to_datetime(
                        df["date"], errors="coerce"
                    )

                    df = df.dropna(
                        subset=["date", "description", "amount"]
                    )

                    transactions = []

                    for _, row in df.iterrows():

                        description = str(row["description"]).strip()

                        if not description:
                            continue

                        # Automatically suggest a category
                        category = suggest_category(description)

                        # Use the CSV category if one is provided
                        if (
                            "category" in df.columns
                            and pd.notna(row.get("category"))
                            and str(row["category"]).strip()
                        ):
                            category = str(row["category"]).strip()

                        transaction = {
                            "date": row["date"].strftime("%Y-%m-%d"),
                            "description": description,
                            "amount": float(row["amount"]),
                            "category": category
                        }

                        transactions.append(transaction)

                    if transactions:

                        st.session_state["transactions"] = transactions

                        st.success(
                            f"{len(transactions)} transactions imported successfully!"
                        )

                    else:
                        st.warning("No valid transactions found in the CSV.")

        except Exception as error:
            st.error(f"Error processing file: {error}")


# Financial dashboard
if "transactions" in st.session_state:

    transactions = st.session_state["transactions"]

    if transactions:

        st.header("Financial Dashboard")

        # Yearly Financial Analysis
        st.subheader("Yearly Financial Analysis")

        yearly = yearly_analysis(
            transactions,
            yearly_budget
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Yearly Expenses",
            f"{currency_symbol} {yearly['total_expenses']:,.2f}"
        )

        col2.metric(
            "Remaining Yearly Budget",
            f"{currency_symbol} {yearly['remaining_budget']:,.2f}"
        )

        col3.metric(
            "Yearly Budget Used",
            f"{yearly['percentage_used']}%"
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Average Monthly Expenses",
            f"{currency_symbol} {yearly['average_monthly_expenses']:,.2f}"
        )

        col2.metric(
            "Highest Spending Month",
            yearly["highest_spending_month"]
        )

        # Yearly monthly comparison
        st.subheader("Yearly Monthly Comparison")

        if yearly["monthly_trends"]:

            yearly_df = pd.DataFrame(
                list(yearly["monthly_trends"].items()),
                columns=["Month", "Expenses"]
            )

            st.bar_chart(yearly_df.set_index("Month"))

        else:
            st.info("No yearly spending data available.")


        # Monthly Financial Analysis
        st.subheader("Monthly Financial Analysis")

        available_months = list(monthly_trends(transactions).keys())

        if available_months:

            selected_month = st.selectbox(
                "Select Month",
                available_months
            )

            monthly_transactions = [
                transaction
                for transaction in transactions
                if str(transaction.get("date", ""))[:7] == selected_month
            ]

            total = calculate_total(monthly_transactions)

            budget = budget_analysis(
                monthly_transactions,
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


            # Transaction details and category editing
            st.subheader("Transaction Details")

            category_options = [
                "Food", "Transport", "Shopping", "Bills",
                "Healthcare", "Education", "Entertainment", "Other"
            ]

            for index, transaction in enumerate(transactions):

                if str(transaction.get("date", ""))[:7] != selected_month:
                    continue

                col1, col2, col3, col4 = st.columns([3, 2, 2, 1])

                col1.write(transaction["description"])

                col2.write(
                    f"{currency_symbol} {transaction['amount']:,.2f}"
                )

                current_category = transaction.get("category", "Other")

                if current_category not in category_options:
                    current_category = "Other"

                new_category = col3.selectbox(
                    "Category",
                    category_options,
                    index=category_options.index(current_category),
                    key=f"category_{index}"
                )

                transaction["category"] = new_category

                if col4.button("Delete", key=f"delete_{index}"):

                    st.session_state["transactions"].pop(index)
                    st.rerun()


            # Category-wise spending
            st.subheader("Category-wise Spending")

            summary = category_summary(monthly_transactions)

            category_df = pd.DataFrame(
                list(summary.items()),
                columns=["Category", "Amount"]
            )

            if not category_df.empty:
                st.bar_chart(category_df.set_index("Category"))
            else:
                st.info("No category data available.")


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
                monthly_transactions,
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
            st.info("No monthly spending data available.")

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
