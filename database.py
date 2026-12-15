
import sqlite3

DATABASE_NAME = "finance.db"


def create_database():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def add_transaction(date, description, amount, category):
    connection = sqlite3.connect(DATABASE_NAME)

    connection.execute("""
        INSERT INTO transactions
        (date, description, amount, category)
        VALUES (?, ?, ?, ?)
    """, (date, description, amount, category))

    connection.commit()
    connection.close()


def get_transactions():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, date, description, amount, category
        FROM transactions
        ORDER BY date
    """)

    rows = cursor.fetchall()
    connection.close()

    transactions = []

    for row in rows:
        transactions.append({
            "id": row[0],
            "date": row[1],
            "description": row[2],
            "amount": row[3],
            "category": row[4]
        })

    return transactions


def delete_transaction(transaction_id):
    connection = sqlite3.connect(DATABASE_NAME)

    connection.execute(
        "DELETE FROM transactions WHERE id = ?",
        (transaction_id,)
    )

    connection.commit()
    connection.close()


def update_transaction_category(transaction_id, category):
    connection = sqlite3.connect(DATABASE_NAME)

    connection.execute(
        "UPDATE transactions SET category = ? WHERE id = ?",
        (category, transaction_id)
    )

    connection.commit()
    connection.close()


def replace_transactions(transactions):
    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("DELETE FROM transactions")

    cursor.executemany("""
        INSERT INTO transactions
        (date, description, amount, category)
        VALUES (?, ?, ?, ?)
    """, [
        (
            transaction["date"],
            transaction["description"],
            transaction["amount"],
            transaction["category"]
        )
        for transaction in transactions
    ])

    connection.commit()
    connection.close()
