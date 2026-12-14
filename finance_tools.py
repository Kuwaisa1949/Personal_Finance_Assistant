
from collections import defaultdict


def calculate_total(transactions):
    """Calculate total expenses."""

    total = 0

    for transaction in transactions:
        amount = transaction.get("amount")

        if amount is not None:
            total += float(amount)

    return round(total, 2)


def category_summary(transactions):
    """Calculate spending for each category."""

    categories = defaultdict(float)

    for transaction in transactions:
        category = transaction.get("category", "Other")
        amount = transaction.get("amount")

        if amount is not None:
            categories[category] += float(amount)

    return {
        category: round(amount, 2)
        for category, amount in categories.items()
    }


def budget_analysis(transactions, monthly_budget):
    """Compare expenses with the monthly budget."""

    if monthly_budget <= 0:
        raise ValueError("Budget must be greater than zero.")

    total = calculate_total(transactions)
    remaining = monthly_budget - total

    return {
        "monthly_budget": monthly_budget,
        "total_expenses": total,
        "remaining_budget": round(remaining, 2),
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

    return {
        month: round(amount, 2)
        for month, amount in sorted(monthly_expenses.items())
    }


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
        "remaining_budget": round(yearly_budget - total, 2),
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
    """Generate personalized savings suggestions from expenses."""

    if not transactions:
        return "Add transactions to receive personalized savings suggestions."

    if monthly_budget <= 0:
        return "Please enter a valid monthly budget."

    summary = category_summary(transactions)
    total = calculate_total(transactions)

    if not summary:
        return "No spending information is available yet."

    highest_category = max(summary, key=summary.get)
    highest_amount = summary[highest_category]

    second_category = None

    if len(summary) > 1:
        sorted_categories = sorted(
            summary.items(),
            key=lambda item: item[1],
            reverse=True
        )
        second_category = sorted_categories[1]

    percentage = (highest_amount / total * 100) if total > 0 else 0

    # Collect descriptions from the highest spending category
    descriptions = [
        str(transaction.get("description", "")).lower()
        for transaction in transactions
        if transaction.get("category", "Other") == highest_category
    ]

    # Category-specific recommendations
    suggestions = {
        "Food": (
            "Review restaurant, cafe and takeaway purchases. "
            "Planning meals and comparing grocery prices may help."
        ),
        "Transport": (
            "Review your transport expenses. Combining necessary trips "
            "or comparing available travel options may reduce costs."
        ),
        "Shopping": (
            "Review non-essential purchases. Comparing prices and "
            "planning purchases before shopping may help."
        ),
        "Bills": (
            "Review your utility and subscription bills. Check for "
            "unused subscriptions and compare available plans."
        ),
        "Healthcare": (
            "Review your healthcare receipts for duplicate or unexpected "
            "charges. Do not skip necessary treatment or medication."
        ),
        "Education": (
            "Review education-related purchases and compare prices "
            "for books and supplies while keeping essential learning needs."
        ),
        "Entertainment": (
            "Compare paid entertainment options with free or lower-cost "
            "activities that you enjoy."
        ),
        "Other": (
            "Review transactions labelled Other. Identifying their "
            "purpose may help you find areas to manage better."
        )
    }

    suggestion = suggestions.get(
        highest_category,
        "Review this category to identify possible savings."
    )

    # Identify useful details from descriptions
    extra_observation = ""

    if highest_category == "Food":
        if any(
            word in description
            for description in descriptions
            for word in ["restaurant", "cafe", "coffee", "bakery"]
        ):
            extra_observation = (
                "\nYour food transactions include restaurant, cafe, "
                "or bakery purchases. Review these separately from groceries."
            )

    elif highest_category == "Shopping":
        if any(
            word in description
            for description in descriptions
            for word in ["clothes", "shoes", "mall", "garments"]
        ):
            extra_observation = (
                "\nYour descriptions include clothing or shopping purchases. "
                "Consider planning non-essential purchases in advance."
            )

    # Illustrative review target, not guaranteed savings
    review_target = round(highest_amount * 0.10, 2)

    remaining = monthly_budget - total

    # Build the suggestion
    result = (
        "PERSONALIZED SAVINGS ANALYSIS\n\n"
        f"Total Monthly Expenses: Rs. {total:,.2f}\n"
        f"Monthly Budget: Rs. {monthly_budget:,.2f}\n"
    )

    if remaining >= 0:
        result += (
            f"Remaining Budget: Rs. {remaining:,.2f}\n\n"
        )
    else:
        result += (
            f"Amount Over Budget: Rs. {abs(remaining):,.2f}\n\n"
        )

    result += (
        f"HIGHEST SPENDING CATEGORY: {highest_category}\n"
        f"Amount Spent: Rs. {highest_amount:,.2f}\n"
        f"Share of Expenses: {percentage:.1f}%\n\n"
        f"RECOMMENDATION:\n{suggestion}"
        f"{extra_observation}\n\n"
        f"ILLUSTRATIVE REVIEW TARGET:\n"
        f"Reviewing 10% of this category's spending would equal "
        f"Rs. {review_target:,.2f}.\n"
        "This is a planning estimate, not guaranteed savings. "
        "Do not reduce essential expenses just to meet this target."
    )

    if second_category:
        result += (
            f"\n\nSECOND-HIGHEST CATEGORY: {second_category[0]}\n"
            f"Amount Spent: Rs. {second_category[1]:,.2f}"
        )

    return result
