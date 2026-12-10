
from collections import defaultdict


def calculate_total(transactions):
    """Calculate total expenses."""

    total = 0

    for transaction in transactions:
        amount = transaction.get("amount")

        if amount is not None:
            total += float(amount)

    return total


def category_summary(transactions):
    """Calculate spending for each category."""

    categories = defaultdict(float)

    for transaction in transactions:
        category = transaction.get("category", "Other")
        amount = transaction.get("amount")

        if amount is not None:
            categories[category] += float(amount)

    return dict(categories)


def budget_analysis(transactions, monthly_budget):
    """Compare expenses with the monthly budget."""

    total = calculate_total(transactions)

    if monthly_budget <= 0:
        raise ValueError("Budget must be greater than zero.")

    remaining = monthly_budget - total

    return {
        "monthly_budget": monthly_budget,
        "total_expenses": total,
        "remaining_budget": remaining,
        "percentage_used": round((total / monthly_budget) * 100, 2)
    }


def monthly_trends(transactions):
    """Calculate expenses month by month."""

    monthly_expenses = defaultdict(float)

    for transaction in transactions:
        date = transaction.get("date")
        amount = transaction.get("amount")

        if date and amount is not None:
            month = str(date)[:7]
            monthly_expenses[month] += float(amount)

    return dict(sorted(monthly_expenses.items()))


def generate_savings_tip(transactions, monthly_budget):
    """Generate a basic savings suggestion."""

    summary = category_summary(transactions)

    if not summary:
        return "Add transactions to receive savings suggestions."

    highest_category = max(summary, key=summary.get)

    total = calculate_total(transactions)

    if total > monthly_budget:
        return "Your expenses exceed your budget. Review your spending."

    return (
        f"Your highest spending category is {highest_category}. "
        "Review these expenses to identify possible savings."
    )
