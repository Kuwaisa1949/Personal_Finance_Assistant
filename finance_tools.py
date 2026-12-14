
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


def yearly_analysis(transactions, yearly_budget):
    """Calculate yearly financial statistics."""

    if yearly_budget <= 0:
        raise ValueError("Yearly budget must be greater than zero.")

    trends = monthly_trends(transactions)
    total = calculate_total(transactions)

    highest_month = max(trends, key=trends.get) if trends else "N/A"

    return {
        "yearly_budget": yearly_budget,
        "total_expenses": total,
        "remaining_budget": yearly_budget - total,
        "percentage_used": round((total / yearly_budget) * 100, 2),
        "average_monthly_expenses": round(total / 12, 2),
        "highest_spending_month": highest_month,
        "monthly_trends": trends
    }


def suggest_category(description):
    """Suggest an expense category using its description."""

    description = str(description).lower()

    categories = {
        "Food": [
            "grocery", "groceries", "supermarket", "restaurant",
            "food", "bakery", "cafe", "coffee"
        ],
        "Transport": [
            "fuel", "petrol", "diesel", "transport", "uber",
            "careem", "bus", "taxi", "rickshaw"
        ],
        "Bills": [
            "electricity", "internet", "water bill", "gas bill",
            "utility", "mobile bill", "phone bill"
        ],
        "Healthcare": [
            "pharmacy", "medicine", "hospital", "doctor",
            "clinic", "medical"
        ],
        "Education": [
            "bookstore", "books", "school", "college",
            "university", "tuition", "course"
        ],
        "Shopping": [
            "clothing", "clothes", "shoes", "shopping",
            "mall", "garments"
        ],
        "Entertainment": [
            "movie", "cinema", "gaming", "concert",
            "entertainment"
        ]
    }

    for category, keywords in categories.items():
        if any(keyword in description for keyword in keywords):
            return category

    return "Other"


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
