
from finance_tools import (
    calculate_total,
    category_summary,
    budget_analysis,
    monthly_trends,
    generate_savings_tip
)


transactions = [
    {
        "date": "2026-12-01",
        "description": "Grocery Store",
        "amount": 2500,
        "category": "Food"
    },
    {
        "date": "2026-12-02",
        "description": "Fuel Station",
        "amount": 4000,
        "category": "Transport"
    },
    {
        "date": "2026-12-03",
        "description": "Restaurant",
        "amount": 1800,
        "category": "Food"
    },
    {
        "date": "2026-12-04",
        "description": "Internet Bill",
        "amount": 3000,
        "category": "Bills"
    }
]


print("Total Expenses:")
print(calculate_total(transactions))

print("\nCategory Summary:")
print(category_summary(transactions))

print("\nBudget Analysis:")
print(budget_analysis(transactions, 20000))

print("\nMonthly Trends:")
print(monthly_trends(transactions))

print("\nSavings Suggestion:")
print(generate_savings_tip(transactions, 20000))
